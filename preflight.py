"""Print JSON measurements for one local short-form MP4. No uploads or generation."""
from argparse import ArgumentParser
from fractions import Fraction
import json
from pathlib import Path
import subprocess

def ratio(text):
    try:
        w, h = map(int, text.split(':'))
        if min(w, h)>0:
            return w, h
    except ValueError:
        pass
    raise ValueError("Pass a width:height ratio using positive integers")

def crop(width, height, aspect):
    """Largest centered, even-dimension crop in encoded pixels."""
    a,b = aspect
    w = min(width, height*a//b)//2*2
    h = min(height, width*b//a)//2*2
    if min(w,h)<2:
        raise ValueError("Crop is smaller than two pixels")
    return dict(width=w, height=h, left=(width-w)//2, top=(height-h)//2,
                area_retained_pct=round(100*w*h/(width*height),2))

def measure(stream, packets, file_size, target, assume_square=False):
    if not packets:
        raise ValueError("No video packets")
    w,h=stream['width'],stream['height']
    timescale=Fraction(stream['time_base'])
    timeline=sorted((int(p['pts']),int(p['duration'])) for p in packets)
    if any(d<=0 for _,d in timeline):
        raise ValueError("At least one packet has no positive duration")
    uniform=len({d for _,d in timeline})==1
    continuous=all(a+d==b for (a,d),(b,_) in zip(timeline,timeline[1:]))
    duration=(max(t+d for t,d in timeline)-timeline[0][0])*timescale
    end=round(1000*duration)
    rounded=sum(round(1000*d*timescale) for t,d in timeline)
    first=next((p for p in packets if 'K' in p.get('flags','')),None)
    first_end=(int(first['pos'])+int(first['size'])) if first else None
    result=dict(bytes=file_size,codec=stream['codec_name'],encoded_pixels=[w,h],
                video_packets=len(packets),video_timeline_ms=end,uniform_packet_duration=uniform,
                continuous_pts=continuous,round_each_duration_drift_ms=rounded-end if continuous else None,
                first_key_packet_end_exclusive=first_end,requested_crop=target)
    rotation=sum(int(item.get('rotation',0)) for item in stream.get('side_data_list',[]))
    sar=stream.get('sample_aspect_ratio')
    if rotation%360 or (sar!='1:1' and not (sar in (None,'N/A') and assume_square)):
        result['crop_skipped']='Inspect rotation or missing/non-square pixel metadata first.'
    else:
        result['pixel_aspect']='square' if sar=='1:1' else 'assumed square'
        result['center_crop']=crop(w,h,ratio(target))
    return result

def probe(path,target,assume_square=False):
    if not path.is_file() or path.suffix.lower()!='.mp4':
        raise ValueError("Supply a local .mp4 file")
    if path.stat().st_size>200*1024**2:
        raise ValueError("This short-clip check is limited to 200 MiB")
    fields=('stream=codec_name,width,height,sample_aspect_ratio,time_base'
            ':stream_side_data=rotation:packet=pts,duration,pos,size,flags')
    data=json.loads(subprocess.check_output([
        'ffprobe','-v','error','-protocol_whitelist','file','-f','mov',
        '-select_streams','v:0','-show_entries',fields,'-of','json',
        str(path.resolve())],timeout=40))
    return measure(data['streams'][0],data['packets'],path.stat().st_size,target,assume_square)

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('mp4',type=Path)
    parser.add_argument('--crop',default='4:5',help='Target aspect ratio, e.g. 1:1')
    parser.add_argument('--assume-square',action='store_true',help='Treat missing pixel aspect as square')
    args=parser.parse_args()
    try:
        report=probe(args.mp4,args.crop,args.assume_square)
    except (OSError,ValueError,IndexError,KeyError,ZeroDivisionError,subprocess.SubprocessError) as exc:
        parser.exit(2,'Cannot measure this file. Check ffprobe, video stream and packet timing. '+str(exc)+'\n')
    print(json.dumps(report,indent=2))

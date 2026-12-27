const input=document.querySelector('#find')
if(input){
  const rows=Array.from(document.querySelectorAll('.row'))
  const tabs=Array.from(document.querySelectorAll('.filters button'))
  let group=location.hash.slice(1)
  if(!tabs.some(t=>t.dataset.group===group))group=''
  const update=()=>{
    const words=input.value.toLowerCase().trim().split(/\s+/)
    let count=0
    for(const row of rows){
      row.hidden=(group!==''&&row.dataset.group!==group)||!words.every(w=>row.textContent.toLowerCase().includes(w))
      if(!row.hidden)count++
    }
    for(const t of tabs)t.setAttribute('aria-pressed',String(t.dataset.group===group))
    document.querySelector('#count').textContent=count===1?'1 result':count+' results'
  }
  for(const t of tabs)t.onclick=()=>{group=t.dataset.group;history.replaceState(null,'',location.pathname+(group?'#'+group:''));update()}
  input.addEventListener('input',update)
  update()
}
for(const block of document.querySelectorAll('pre code.language-python,html[lang=ko] pre code.language-text')){
  const ko=document.documentElement.lang==='ko'
  const btn=document.createElement('button')
  btn.className='copy'
  const label=ko?'작업 지시문 복사':'Copy Python'
  btn.textContent=label
  btn.onclick=async()=>{
    try{await navigator.clipboard.writeText(block.textContent);btn.textContent=ko?'복사했습니다':'Copied'}
    catch{const r=document.createRange();r.selectNodeContents(block);const sel=getSelection();sel.removeAllRanges();sel.addRange(r);btn.textContent=ko?'직접 복사하세요':'Press Ctrl/Cmd + C'}
    setTimeout(()=>btn.textContent=label,2300)
  }
  block.parentElement.before(btn)
}

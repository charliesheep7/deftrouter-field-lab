# Deftrouter Field Lab

[Browse and search the field notes](https://charliesheep7.github.io/deftrouter-field-lab/) · [Try the free photo draft](https://deftrouter.com/tools/product-photo-video-ad) · [Read the API guide](https://deftrouter.com/help)

We built these checks at Deftrouter to answer three questions before spending another credit. Does a different reference change the quote? Did a disconnected job finish? Will the delivered frame still show the offer?

## Run a local check

[MP4 preflight](preflight.md) reads a local file and writes a compact JSON report with caption drift, key packet offset and crop geometry. Python and ffprobe are required.

## Three places to start

* [Compare the cost of adding a five or six second reference](diagnostics/reference-crossover.md). A lower price per second can produce a higher total.
* [Test a square or 4:5 crop](picture/center-crop-offer-loss.md) against an actual closing frame.
* [꽃다발을 판매할 때 대체 가능한 꽃을 먼저 알리는 방법](commerce/flower-substitution.md). 세 가지 오프닝과 복사 가능한 작업 지시문을 제공합니다.

## Run a decision with your own numbers

| Decision | Interactive resource | Evidence |
| --- | --- | --- |
| How many model approvals would protect a batch of 224 shots? | [Open the notebook in Google Colab](https://colab.research.google.com/github/charliesheep7/deftrouter-field-lab/blob/main/video-approval-budget.ipynb) · [Review the executed notebook](video-approval-budget.ipynb) | [32 archived rates](https://huggingface.co/datasets/SihanCh/deftrouter-video-budget-frontier) |
| Can a different model still meet the budget after an editor changes the duration? | [Video Budget](https://huggingface.co/spaces/SihanCh/Deftrouter-Video-Budget) | [Why an extra second can cost less](https://dev.to/hans_c/why-an-eight-second-ai-video-can-cost-less-than-a-seven-second-one-4c3l) |
| Will the offer survive a new aspect ratio? | [Crop Inspector](https://huggingface.co/spaces/SihanCh/Deftrouter-Crop-Inspector) | [942 measured placements](https://huggingface.co/datasets/SihanCh/deftrouter-vertical-ad-crop-audit) |

The notebook uses an embedded snapshot and a fictional order. No live generation, credentials or uploads are required. Both interactive calculators run in the browser.

## Reproduce the results

The Deftrouter team used AI to prepare code and text and ran the examples against their stated inputs. The 25 job-recovery exercises simulate failure modes. They are not production incident reports. The 25 pricing and model examples use public snapshots or labeled assumptions. Two of them now accept saved API responses for independent checks. The 26 visual and media probes use the [same public nine-second MP4](https://deftrouter.com/tools/product-photo-video-ad/review/Deft-Muse2.mp4). Save it as `Deft-Muse2.mp4` in a working folder. Its SHA-256 is `69f3014e90233bce59a1d3b8e3bb5ff43189020321fccc802af45ef0053e9f16`. Follow each article's dependencies. The media probes use FFmpeg or Python with OpenCV and NumPy. None of the checks needs a paid generation. Prices, HTTP behavior, fonts and decoder results can change.

The 25 Korean guides each include a shot plan, measured hook widths and a brief for Claude or ChatGPT. These are creative tests. We have no sales lift measurements.

For a review agent, give it a single linked Markdown file, the local filename and the output you observed. Ask it to explain differences before authorizing a paid retry. Keep credentials out of chat. [ToolIndex](https://toolindex.org/) is a directory for finding complementary agent workflows.


## Pricing & models

- [A toggle, a default and an audio upload answer three different questions](diagnostics/audio-tristate.md)
- [How many successful prefix reads repay a cache write?](diagnostics/cache-reuse.md)
- [Which shots deserve the limited 720p upgrade budget?](diagnostics/choose-upgrades.md)
- [A product label must land on the approved end card. Which 720p requests can take both frames?](diagnostics/closing-frame.md)
- [Choose an output budget that leaves room for a video run](diagnostics/completion-envelope.md)
- [The cost of one extra input token at a long-context boundary](diagnostics/context-threshold.md)
- [Thirty-six ad exports from eight products. Which edits actually need generation?](diagnostics/creative-change-graph.md)
- [What should a resolution picker show for a model with an empty list?](diagnostics/default-is-not-a-resolution.md)
- [Can three fixed-duration clips fill a 23-second slot exactly?](diagnostics/exact-length-cut.md)
- [A missing 4 MP fast price can silently break an image configurator](diagnostics/flux-missing-tier.md)
- [Can a 12-panel strip fit into one Seedream canvas?](diagnostics/image-canvas-test.md)
- [Why accepting a video input can mislead an editor](diagnostics/input-vs-task.md)
- [How many matched image and video pairs fit a shared wallet?](diagnostics/key-headroom.md)
- [Which models survive a 32-second single-take brief at 1080p?](diagnostics/long-take-shortlist.md)
- [Can you recover an image model ID from three price points?](diagnostics/output-fingerprints.md)
- [Why sixteen extra rows can double an image estimate](diagnostics/pixel-cliff.md)
- [A $0.009 gap between a Muse 2 quote and a nine-second rate estimate](diagnostics/quote-drift.md)
- [Why a seven-row video price widget misses ten models](diagnostics/quote-join.md)
- [Can an example total recover the original video rate?](diagnostics/rate-precision.md)
- [When do reused Seedream references cost more than the output?](diagnostics/reference-budget.md)
- [When the lower Seedance unit rate produces the higher estimate](diagnostics/reference-crossover.md)
- [Which Seedance reference boards need a recut before a 2.5 trial?](diagnostics/seedance-migration.md)
- [Can a client switch Seedance variants and preserve the selected resolution?](diagnostics/tier-swap.md)
- [Two short references can consume a second that your Wan calculator missed](diagnostics/wan-round-once.md)
- [How much retake capacity buys a 90% planning target?](diagnostics/yield-risk.md)

## Job recovery

- [The archive saved a video but its acknowledgment was lost](reliability/acknowledgment-lost-after-delivery.md)
- [How to leave a serverless worker before its timeout](reliability/bounded-polling-handoff.md)
- [How much of the download window did an outage consume?](reliability/completion-window-bounds.md)
- [Keep old video jobs reachable during a planned key rotation](reliability/credential-rotation-handoff.md)
- [What should survive a crash between sending a render and saving its ID?](reliability/durable-dispatch-journal.md)
- [Which Muse 2 extensions are ready after an overnight restart?](reliability/extension-dependency-graph.md)
- [Share six polling slots between three video editors](reliability/fair-polling-across-editors.md)
- [What if the server answers a range request with the whole file?](reliability/full-response-atomic-replacement.md)
- [Three nearly identical tasks appeared after a lost response](reliability/lost-id-reconciliation.md)
- [Detect a truncated video before sending it to an editor](reliability/mp4-box-boundaries.md)
- [Two queue consumers picked up the same approved video](reliability/one-render-two-consumers.md)
- [Three clips are ready and the archive worker has one transfer slot](reliability/order-downloads-by-slack.md)
- [Keep a late poll from reopening a completed video](reliability/out-of-order-video-polls.md)
- [Can a batch worker resubmit a timed-out generation?](reliability/paid-retry-evidence.md)
- [A partial MP4 survived a reboot. Which bytes should the client request?](reliability/plan-a-range-request.md)
- [Prove that a retry path cannot start another generation](reliability/prove-recovery-read-only.md)
- [Will both reference frames still exist when the render starts?](reliability/queue-time-vs-reference-lifetime.md)
- [Which line in a Muse 2 receipt lets me recover my video?](reliability/recover-muse-receipt.md)
- [Convert Retry-After into one deadline for a video status read](reliability/retry-after-poll-clock.md)
- [A JSON formatter changed the request after a disconnect](reliability/same-json-different-bytes.md)
- [Stop an old downloader from overwriting a newer worker’s result](reliability/stale-worker-fencing.md)
- [Turn a failed status check into a shareable support note](reliability/support-card-without-prompts.md)
- [Archive one Muse render and three exports without losing their lineage](reliability/three-openings-one-source.md)
- [Why did a short upload stall while a longer one finished?](reliability/upload-silence-audit.md)
- [A 206 response can still corrupt the end of an MP4](reliability/validate-a-206-body.md)

## Visual QA

- [Nine frames to avoid when selecting a product thumbnail](picture/avoid-soft-thumbnail-frames.md)
- [Are thin black bars hiding inside a vertical product ad?](picture/black-border-detector.md)
- [Did the product straighten between the splash and the offer?](picture/can-rim-angle.md)
- [A centered 4:5 crop keeps the button and loses most of the headline](picture/center-crop-offer-loss.md)
- [The last 54 frames hold the offer. Has the can stopped moving?](picture/end-card-registration.md)
- [Where is there room for light captions across three product shots?](picture/find-a-caption-backdrop.md)
- [Will the last frame jump when the ad repeats?](picture/loop-seam-check.md)
- [Are the orange highlights actually blowing out to white?](picture/red-channel-ceiling.md)
- [How quickly does the Shop now button become distinct?](picture/shop-button-contrast.md)
- [Where did the two transitions actually land in a nine-second Muse ad?](picture/shot-change-candidates.md)
- [What happens to the button lettering in a 180-pixel preview?](picture/small-screen-cta-type.md)
- [Does the orange palette survive the macro shot?](picture/warm-palette-drift.md)
- [Can a splash carry the motion while the label stays relatively calm?](picture/where-the-splash-moves.md)

## Media delivery

- [Will an ad loop click or simply restart too abruptly?](video/audio-cut-edges.md)
- [Can a simple gain change meet this ad’s loudness brief?](video/audio-loudness-margin.md)
- [Where does a one-second mono check miss the biggest drop?](video/audio-mono-check.md)
- [Why 423 AAC packets still fit exactly nine seconds](video/audio-priming.md)
- [How far into an MP4 is the first complete video packet?](video/container-startup-prefix.md)
- [What happens when a preview requests only 1 KiB of a video?](video/delivery-byte-range.md)
- [How to check a downloaded MP4 against an approved copy](video/delivery-checksum.md)
- [Which codec string should a web player test for this MP4?](video/encoding-browser-codecs.md)
- [Would dropping audio fit a nine-second ad under 7 MB?](video/encoding-size-ceiling.md)
- [Why a 7 Mb/s connection can stall on a 6.83 Mb/s MP4](video/streaming-start-delay.md)
- [Does a four-second cut land on both compressed packet grids?](video/timeline-aac-cut-grid.md)
- [How rounding frame durations can add 72 ms of caption drift](video/timeline-frame-rounding.md)
- [How much work does a thumbnail seek require?](video/timeline-seek-preroll.md)

## 판매자 가이드

- [액자에 넣으면 가려지는 그림 가장자리를 광고에서 미리 보여 주기](commerce/art-print-mat.md)
- [에코백 입구에 A4 파일이 걸릴까? 가방 폭을 보여 주는 9초 광고](commerce/canvas-bag-folder.md)
- [수제 머그의 유약 무늬가 매번 다를 때 대표 사진 고르기](commerce/ceramic-glaze.md)
- [드립백과 분쇄 원두를 헷갈리지 않게 하는 커피 광고](commerce/coffee-grind.md)
- [쿠키 선물 상자에 몇 개가 들었는지 첫 화면에서 알려 주는 법](commerce/cookies-count.md)
- [속커튼 비침을 비교할 때 창밖 밝기부터 고정하는 이유](commerce/curtain-light.md)
- [서랍 정리함 광고에서 폭보다 먼저 보여 줄 돌출부](commerce/drawer-organizer.md)
- [자수 키트 광고에서 완성품 배송으로 오해하는 순간 없애기](commerce/embroidery-kit.md)
- [한글 각인 키링 광고에서 주문 글자가 잘리지 않게 확인하기](commerce/engraved-name-tag.md)
- [패턴 원단을 반 마만 주문하면 큰 꽃이 온전히 들어올까?](commerce/fabric-pattern-repeat.md)
- [계절 꽃다발 광고에 오늘 바뀔 수 있는 꽃을 표시하는 방법](commerce/flower-substitution.md)
- [접이식 우산을 가방에 넣을 때 손잡이까지 재야 하는 이유](commerce/folding-umbrella.md)
- [리본이 기본 구성으로 보이지 않게 만드는 선물 포장 광고](commerce/gift-wrap-option.md)
- [유리잔의 가득 채운 용량과 평소 따르는 양을 구별하는 광고](commerce/glass-capacity.md)
- [청바지 숏·롱 옵션을 고르는 사람에게 밑단 차이 보여 주기](commerce/jeans-inseam.md)
- [한글 키캡 광고에서 각인 위치와 배열을 한 번에 보여 주기](commerce/keyboard-legends.md)
- [캠핑 랜턴 광고에서 불빛이 얼마나 퍼지는지 보여 주는 구도](commerce/lantern-exposure.md)
- [휴대폰 케이스 광고의 좌우 반전 오류를 찾는 세 지점](commerce/phone-case-orientation.md)
- [직소 퍼즐 광고에서 한 조각과 완성 크기를 함께 설명하기](commerce/puzzle-piece-scale.md)
- [리필 파우치의 가격을 비교할 때 용기 포함 여부부터 밝히기](commerce/refill-unit-price.md)
- [이어커프 한 개를 팔 때 쌍으로 보이지 않게 찍는 법](commerce/single-ear-cuff.md)
- [그릇 네 개를 포갰을 때 필요한 선반 높이 보여 주기](commerce/stackable-bowls.md)
- [스티커 2매와 24개, 고객이 헷갈리지 않게 쓰는 법](commerce/sticker-sheet.md)
- [아이보리와 오트밀 수건의 색 차이를 한 화면에 담는 방법](commerce/towel-color.md)
- [주간 다이어리 첫 요일을 3초 안에 찾게 하는 광고](commerce/weekly-planner.md)

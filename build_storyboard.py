from pathlib import Path
import bisect
import re

ROOT = Path(__file__).parent
SRT = ROOT / 'lyrics.srt'
SONG = ROOT / 'Song.MD'
OUT = ROOT / 'Storyboard.md'
TRANSITIONS = ROOT / 'storyboard_transitions.tsv'

# One scene, one focal on-screen action, and one camera instruction per cue.
PLAN = '''门口走廊|橘蟹走到702号门前|低机位跟拍
门口走廊|蓝影缓缓放下贴在玻璃上的钳，橘蟹仍站着|固定双景
门口走廊|橘蟹把有心形封印的折信举向门缝|推近信封
门口走廊|墙上钟针跨过一格，橘蟹仍在原地|钟面特写
门口走廊|蓝影拉开房门，露出身后的粉影|门窗固定近景
门槛|蓝影仍握住橘蟹的钳尖|手部特写
门槛|蓝影把视线移向粉影|橘蟹肩后固定景
门槛|橘蟹低头看两只相连的钳|缓推近
回忆房间|蓝影把一杯热茶推向空椅|双人桌固定景
回忆房间|橘蟹的影子从双人桌旁走出画框|横移跟影
回忆街口|橘蟹从蓝影亮着的窗前走过|远景横移
回忆房间|午夜钟针越过十二点，蓝影仍独坐|钟与空椅同框
门槛|橘蟹把脸转离蓝影|正面近景
门缝|蓝影把旧合照举到橘蟹面前|门缝近景
门槛|橘蟹轻轻压低蓝影伸出的钳|手部特写
门口走廊|橘蟹挤出一个勉强的笑|脸部特写
门口走廊|橘蟹挺直蜷缩的身子|固定中景
门口水洼|一颗泪落入水洼|极近俯拍
门口水洼|橘蟹的眼睛跟着泪圈移动|脸与倒影同框
门口走廊|橘蟹迈出离门的第一步|侧面固定景
楼道出口|橘蟹跨过门槛进入雨巷|背后跟拍
雨巷水洼|橘蟹伸钳触碰水中两蟹并肩的旧影|俯拍缓推
雨巷|橘蟹走过一排映出蓝影的橱窗|侧向跟拍
雨巷|橘蟹张开原本紧攥的两钳|正面近景
门窗远景|蓝影把钳贴在起雾的玻璃上|固定远景
雨巷长椅|橘蟹在空着的双人椅旁放慢脚步|侧向缓跟
雨巷|橘蟹把信贴到胸前|胸部近景
雨巷|橘蟹放松攥着信的钳|手部特写
水洼倒影|倒影中的蓝影再度拉开门，露出粉影|俯拍固定景
回忆门槛|蓝影把与橘蟹相握的钳握得更紧|手部特写
回忆门窗|蓝影在相握时转头望向粉影|橘蟹肩后景
雨巷水洼|橘蟹从倒影前直起身|低机位上摇
回忆房间|蓝影把已经凉掉的茶端回自己面前|桌面固定景
回忆工作台|远处的橘蟹关掉工作台灯|隔窗远景
回忆街口|橘蟹走到已经熄灯的蓝影窗下|仰角跟拍
回忆房间|蓝影在空椅旁蜷起身体|固定中景
雨巷|橘蟹移开看向门窗倒影的目光|脸部近景
水洼倒影|蓝影的钳在倒影中伸向橘蟹|俯拍固定景
雨巷|橘蟹把纸船上“错”字的一面翻向自己|手部近景
雨巷|橘蟹再次露出短暂的逞强笑|正面特写
雨巷|橘蟹用一只钳按住自己的壳|胸部近景
纸船近景|泪滴晕开纸船上的旧墨迹|极近俯拍
纸船近景|橘蟹盯着扩散的墨迹|由船缓抬到眼
雨巷路口|橘蟹把身体转向空旷的街|背后中景
空街斑马线|橘蟹走过无人的斑马线|侧向跟拍
雨巷橱窗|橘蟹在两只并排的小蟹玩偶前停下|橱窗固定景
雨巷橱窗|橘蟹经过映出蓝影的最后一扇窗|侧向跟拍
风口|橘蟹顶着风稳住身体|低机位固定景
门窗远景|蓝影在窗内看着橘蟹的背影|长焦式像素裁切
街灯下|橘蟹在只有一个影子的灯下停住|高位俯拍
街灯下|橘蟹把纸船按在胸前|固定近景
街灯下|橘蟹慢慢松开包住纸船的钳|手部特写
桥边|橘蟹把纸船抱在胸前|正面近景
桥边|橘蟹将纸船抱得更紧|固定特写
纸船近景|橘蟹轻触船上褪色的心形印记|极近俯拍
桥边|橘蟹把纸船收在围巾旁|侧面中景
桥边望门|橘蟹朝远处门窗轻轻摇头|肩后固定景
桥下水面|一道水波把两只蟹的倒影分开|俯拍固定景
纸船近景|雨水洗淡纸船上的“错”字|极近俯拍
桥下水面|淡去的墨色随水流散开|顺流缓移
桥边|橘蟹转离水中的门窗倒影|背后中景
桥边水洼|橘蟹轻轻跳过一小片积水|侧面固定景
桥上|橘蟹抬眼看远处的702号窗|缓推近
门窗远景|蓝影在窗内放下贴玻璃的钳|固定远景
桥上倒影|水中的空椅影像逐渐淡去|俯拍固定景
桥上|橘蟹把钳放在自己的围巾上|胸部近景
门窗远景|蓝影隐入屋内的暖光|固定远景
桥上|橘蟹把脸转离那扇窗|正面近景
桥上倒影|水中橘蟹与蓝影并肩的旧影随雨变淡|倒影固定景
桥上|橘蟹放低原本抬起的钳|手部近景
桥上|橘蟹让眼角的一滴泪留在脸上|脸部特写
桥边水线|橘蟹把纸船放到水面边缘|低机位近景
纸船近景|最后一滴泪落在船头|极近俯拍
桥下水面|橘蟹看见水里只剩自己的倒影|俯拍近景
桥边|橘蟹抬钳示意远处的蓝影不必再说|肩后中景
桥边水线|橘蟹把船头指向下游|手部近景
桥边水线|橘蟹让纸船进入水流，钳仍扶着船尾|侧面近景
桥下水面|水流轻轻牵动被扶住的船|俯拍固定景
桥边水线|橘蟹张开钳，放开船尾|手部特写
桥下水面|纸船顺水离开橘蟹身旁|跟船低机位
桥上|橘蟹向晨光方向走去|背后跟拍
桥顶|橘蟹停在第一束晨光里|背后固定景
桥顶|橘蟹迈进暖色晨光|背后缓拉远'''.splitlines()

def sec(t):
    return f'{int(t//60):02}:{t%60:06.3f}'

def srt_time(t):
    hh, mm, ss, ms = map(int, re.match(r'(\d\d):(\d\d):(\d\d),(\d{3})', t).groups())
    return hh*3600 + mm*60 + ss + ms/1000

entries=[]
raw=SRT.read_text(encoding='utf-8-sig').replace('\r\n','\n')
for block in re.split(r'\n\s*\n',raw.strip()):
    lines=block.splitlines()
    if len(lines)<3: continue
    start,end=lines[1].split(' --> ')
    entries.append((int(lines[0]),srt_time(start),srt_time(end),''.join(lines[2:])))
assert len(entries)==len(PLAN)==83, (len(entries),len(PLAN))
beats=[]
section=SONG.read_text(encoding='utf-8').split('## 完整节拍点',1)[1]
for line in section.splitlines():
    if re.match(r'^\d+\.\d{3}(?:, \d+\.\d{3})*$',line.strip()):
        beats += [float(x) for x in line.split(', ')]
assert len(beats)==678, len(beats)
def before(t):
    return beats[max(0,bisect.bisect_right(beats,t)-1)]
def after(t):
    return beats[min(len(beats)-1,bisect.bisect_left(beats,t))]
def nearest(t):
    i=bisect.bisect_left(beats,t)
    choices=beats[max(0,i-1):min(len(beats),i+1)]
    return min(choices,key=lambda b:(abs(b-t),b))

cuts=[nearest(start) for _,start,_,_ in entries]
assert len(cuts)==len(set(cuts)) and all(a<b for a,b in zip(cuts,cuts[1:]))
interlude=after(entries[27][2])
outro=after(entries[-1][2])
assert cuts[27]<interlude<cuts[28] and cuts[-1]<outro<320.44
scenes=[]
for i,(idx,start,end,text) in enumerate(entries):
    scene,action,camera=PLAN[i].split('|')
    stop=interlude if i==27 else outro if i==82 else cuts[i+1]
    scenes.append((idx,cuts[i],stop,start,end,text,scene,action,camera))

groups=[('主歌一：门口的事实',0,7),('预副歌一：理解与缺席',7,12),
        ('副歌一：逞强与第一步',12,28),('主歌二：回忆把原因讲清',28,31),
        ('预副歌二：承认自己缺席',31,36),('副歌二：情绪再次升高',36,52),
        ('桥段：保存感动，放下对错',52,62),('最终副歌：决定离开',62,74),
        ('尾段：把放手变成可见动作',74,83)]

out=['# 《我不难过》MV 分镜表','',
     '## 核心叙事与视觉语法','',
     '橘色小螃蟹拿着一封未送出的信，来到前任住处。门后暖光里有蓝色旧伴侣与粉色新伴侣的身影。它试图体面地理解，却在雨巷里承认自己也难过，并从回忆中看见长期缺席造成的距离。信在间奏中被折成纸船；最后它在桥边松开船，独自走进晨光。结尾留给仍在漂流的纸船。',
     '',
     '- **角色**：橘蟹只由 `art/characters/Character.js` 绘制；固定橘壳、奶油腹部、眼柄和紫粉围巾。蓝影是前任、粉影是新伴侣，始终只透过玻璃或回忆出现，不引入未设定的完整角色。纸信和纸船为独立道具层，持物时绘在钳前。',
     '- **时间语法**：紫黑霓虹是现在；带一像素冷青边框的画面是回忆；暖黄门内代表已经与橘蟹分开的生活。回忆只由纸信、水洼或玻璃倒影触发，观众可辨认时间切换。',
     '- **情绪线**：期待守候 → 看见事实 → 逞强落泪 → 承认彼此的缺席 → 保存最后的温柔 → 主动松手。第二遍副歌不重复第一遍画面，而让橘蟹走得更远。',
     '- **节奏规则**：字幕起止严格沿用 `lyrics.srt`；镜头切点采用 `Song.MD` 中最接近该句起点的 Librosa 拍点。拍点与字幕边界并非总重合，实测最大偏差 0.241 秒，因此部分首尾字会短暂跨镜；每句只有一个承载该句含义的主镜头，主动作对准原字幕起点。前奏、间奏、尾奏与文件边界是例外。快速短句不额外塞动作。',
     '- **画面规格**：成片场景沿用选定的像素游戏风，在 320×180 Canvas 2D 逻辑画布绘制，以整数倍放大到 1920×1080；限定 16–32 色，紫色过渡用点阵抖动，角色只换离散帧。',
     '- **输出帧率**：MP4 为 24 fps；像素角色姿态与雨水动画按 12 fps 逐帧更新，每张绘制帧保持两帧。歌词时间取自 `lyrics.srt`，按 12 fps 画布帧网格显示，最大量化误差小于 0.084 秒。',
     '- **文字**：城市霓虹和像素 UI 可以出现少量“WAIT / LEAVE”等词，叙事信息靠角色和道具动作传达；歌词字幕保持独立，避免同画面文字抢读。',
     '',
     '## 前奏', '',
     '| 镜头起止 | 场景 | 单一画面动作 | 运镜 |',
     '| --- | --- | --- | --- |',
     f'| {sec(0)}–{sec(cuts[0])} | 雨夜楼道 | 橘蟹拿着折信，持续走向702号门；暖光中的两道身影进入画框，蓝影的钳贴着玻璃。 | 低机位持续跟拍 |',
     '',
     '## 歌词镜头', '',
     '表中“字幕”一栏记录 `lyrics.srt` 原始起止；镜头起止已贴到实测拍点。每条字幕恰对应一镜，动作栏只设一个主动作。','']
for title,a,b in groups:
    if a==28:
        out += ['## 间奏：信变成船','',
                '| 镜头起止 | 场景 | 单一画面动作 | 运镜 |',
                '| --- | --- | --- | --- |',
                f'| {sec(interlude)}–{sec(cuts[28])} | 雨巷路缘 | 橘蟹缓慢把未送出的信折成纸船；这个连续动作占满人声停顿，之后所有镜头都沿用同一只船。 | 手部固定特写 |','']
    out += [f'### {title}','',
            '| # | 镜头起止 | 字幕起止与歌词 | 场景 | 单一画面动作 | 运镜 |',
            '| ---: | --- | --- | --- | --- | --- |']
    for idx,cs,ce,ls,le,text,scene,action,camera in scenes[a:b]:
        out.append(f'| {idx:02} | {sec(cs)}–{sec(ce)} | {sec(ls)}–{sec(le)}　{text} | {scene} | {action} | {camera} |')
    out.append('')
out += ['## 尾奏与余味','',
        '| 镜头起止 | 场景 | 单一画面动作 | 运镜 |',
        '| --- | --- | --- | --- |',
        f'| {sec(outro)}–05:20.444 | 桥下水面 | 纸船持续漂远，在 05:02.58 的尾奏重音处经过一块暖色倒影，最后留在很小的画面一角；空桥与水声占据余白。 | 极慢拉远，末帧停住 |',
        '',
        '## 制作边界与歌词校对','',
        '- 用户确认按 `Song.MD` 的理解表现；本分镜以其“逞强落泪、理解对方、最后主动放手”的情绪线为准。',
        '- `Song.MD` 标出的 03:29–03:38 与 04:22–04:49 歌词识别置信度较低。本稿按现有 `lyrics.srt` 分镜，进入动画制作前请核对这些句子。',
        '- 纸船是折信的同一道具，动画制作时需在角色模块的独立道具层增加纸船形态；蓝影与粉影只作远景或玻璃后的固定剪影，不另设未确认的角色造型。',
        '- 本文件是待审分镜，不启动镜头绘制或完整视频渲染。']

# One beat-aligned transition for every adjacent pair, including instrumental shots.
sequence = ['前奏'] + [f'{i:02}' for i in range(1, 29)] + ['间奏'] + [f'{i:02}' for i in range(29, 84)] + ['尾奏']
starts = {'前奏': 0.0, '间奏': interlude, '尾奏': outro}
starts.update({f'{i:02}': cuts[i-1] for i in range(1, 84)})
rows = [line.split('|') for line in TRANSITIONS.read_text(encoding='utf-8').splitlines() if line.strip()]
assert len(rows) == len(sequence)-1 == 85, len(rows)
transition_table = [
    '## 转场方案：2. 卡点切换', '',
    '推荐卡点切换：约 129 BPM 的中速歌曲需要让每句歌词的单一动作看清，逐拍换景能承接情绪起伏。全片一镜到底会迫使多个场景连续穿行；每 0.5–1 秒拼贴快切会打断纸船与橘蟹的情绪动作。这里以门框、桥栏、窗棂、围巾等画内物体局部遮挡，或信封、钳、倒影的形状保位接棒。', '',
    '- **切点**：下表拍点均取自 `Song.MD` 的 Librosa 节拍序列。转场在所列拍点起动，遮挡或揭示持续 3–6 个离散动画帧；每句歌词仍只有一镜、一个主动作。',
    '- **角色连续性**：橘蟹同时出现在两镜时，切点前后复用 `Character.js` 完全相同的逻辑像素坐标、比例、朝向、表情、动作帧和摄像机变换。景别、视角或背景改变须先由画内实体遮全角色，揭开后再出现；道具独立层沿用同一锚点、朝向与运动速度。',
    '- **画面连续性**：使用 320×180 整数像素位移及整倍数放大，局部前景扫过或匹配形状带出新场景。推拉时门框、桥栏、地砖等物体持续留在画面里，出画须经过边界或被前景遮挡；不叠整屏画、不无依据硬切，也不反复推拉和晃镜。', '',
    '| 起点拍点 | 相邻镜头 | 衔接方式 | 对齐元素与连续性 |',
    '| --- | --- | --- | --- |',
]
for (source, target), (label, method, continuity) in zip(zip(sequence, sequence[1:]), rows):
    assert label == f'{source}→{target}', (label, source, target)
    beat = starts[target]
    assert beat in beats, (label, beat)
    transition_table.append(f'| {sec(beat)} | {label} | {method} | {continuity} |')
transition_table.append('')
boundary_index = out.index('## 制作边界与歌词校对')
out[boundary_index:boundary_index] = transition_table
OUT.write_text('\n'.join(out)+'\n',encoding='utf-8')
max_delta=max(abs(cut-start) for cut,(_,start,_,_) in zip(cuts,entries))
crossed=sum(1 for i in range(len(entries)-1) if entries[i][2]>cuts[i+1])
print(f'{len(entries)} lyric shots, {len(beats)} measured beats, interlude {sec(interlude)}, outro {sec(outro)}')
print(f'max cut-to-cue delta {max_delta:.3f}s; {crossed} subtitle tails cross a beat cut')
print(f'{len(rows)} beat-aligned transitions validated')

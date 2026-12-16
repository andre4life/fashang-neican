# -*- coding: utf-8 -*-
import json, re, shutil, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = 'D:/WorkBuddy输出/法商知识内参/output'
TODAY = '2026-12-16'
YESTERDAY = '2026-12-15'
TITLE_TOPIC = "「被逼着结的婚，能撤销吗？」——民法典第1052条：受胁迫结婚的那道「一年」门，和保单受益人身上那个身份坑"

SEC1 = (
"结婚要你情我愿，被逼着领的证，法律给了一颗「后悔药」——但得吃对、吃及时。<br><br>"
"<span class=\"highlight\">《民法典》第1052条</span>三款写得很清楚："
"<span class=\"highlight\">①因胁迫结婚的，受胁迫的一方可以向人民法院请求撤销婚姻</span>；"
"<span class=\"highlight\">②请求撤销婚姻的，应当自胁迫行为终止之日起一年内提出</span>；"
"<span class=\"highlight\">③被非法限制人身自由的当事人请求撤销婚姻的，应当自恢复人身自由之日起一年内提出</span>。注意机关变了：<span class=\"highlight\">民法典把撤销权只交给人民法院</span>，婚姻登记机关不再有权撤销。<br><br>"
"什么叫「胁迫」？<span class=\"highlight\">《婚姻家庭编解释（一）》第18条</span>：以给另一方当事人或其近亲属的<span class=\"highlight\">生命、身体、健康、名誉、财产</span>等方面造成损害为要挟，迫使对方违背真实意愿结婚的，即可认定。而且<span class=\"highlight\">只能受胁迫的婚姻当事人本人请求</span>——父母、亲友都替不了。<br><br>"
"这一年的门怎么算？<span class=\"highlight\">解释（一）第19条</span>：这个「一年」<span class=\"highlight\">不适用诉讼时效中止、中断或者延长的规定</span>，法院实务普遍按<span class=\"highlight\">除斥期间</span>理解（此为实务口径，非条文原词）。对比旧法最值钱的一处改动：旧婚姻法从<span class=\"highlight\">结婚登记之日</span>起算，民法典改成从<span class=\"highlight\">胁迫行为终止之日</span>起算——被威胁的那段日子不该算到受害者头上。<br><br>"
"撤销的后果看<span class=\"highlight\">第1054条</span>：无效的或者被撤销的婚姻<span class=\"highlight\">自始没有法律约束力，当事人不具有夫妻的权利和义务</span>；同居期间所得财产由当事人协议处理，协议不成由法院按<span class=\"highlight\">照顾无过错方</span>原则判决；<span class=\"highlight\">无过错方有权请求损害赔偿</span>；所生子女适用父母子女的规定。"
"配合<span class=\"highlight\">解释（一）第22条</span>：同居期间所得财产，除有证据证明为一方所有的以外，<span class=\"highlight\">按共同共有处理</span>——注意，是「共同共有」，不是离婚时的「夫妻共同财产分割」。<br><br>"
"另一种撤销事由顺带区分：<span class=\"highlight\">第1053条</span>隐瞒重大疾病的，从<span class=\"highlight\">知道或者应当知道撤销事由之日</span>起一年内提出（此前已专篇讲过，本篇不展开）。"
)

SEC2 = (
"看两个法院官网登的真实案子，只述案情与裁判口径、不引案号。<br><br>"
"<span class=\"highlight\">案例一（北京密云法院，人民日报客户端报道，该院民法典实施后首例撤销婚姻案）</span>：李某与王某经人介绍相识，王某提出分手遭拒；2020年11月李某多次到王某家和单位，以「不结婚就让王某不能正常工作」等言论相逼，2021年1月18日王某被迫登记结婚。婚后王某拒绝共同生活，李某拉拽推搡致其身体局部淤青。王某起诉撤销，庭审中李某承认胁迫事实。法院认为：李某以对王某的生命及名誉为要挟，迫使其违背真实意愿登记，构成胁迫，且<span class=\"highlight\">未超过一年除斥期间</span>，判决撤销婚姻关系。<br><br>"
"<span class=\"highlight\">案例二（北京西城区法院，中国妇女杂志报道）</span>：李宝柱多次到袁安瑜的工作单位，当众扬言不结婚就胁迫其一起自杀，又以其名誉要挟其父母。幸好单位<span class=\"highlight\">监控录像</span>录下了过激行为，事后又有<span class=\"highlight\">派出所出警记录</span>。法院凭这些证据认定构成胁迫，判决撤销婚姻。<br><br>"
"两个案子给展业的翻译只有一句：<span class=\"highlight\">胁迫靠证据说话</span>——监控、报警记录、录音、聊天记录，比当事人自己说一百遍「我不情愿」都管用。客户若是欲言又止地说「这婚结得憋屈」，别评判、别追问隐私，先把这句专业事实递过去。<br><br>"
"再往下，是<span class=\"highlight\">保单受益人那个最容易踩的坑</span>：很多人受益人栏写「配偶某某」。婚姻一旦被撤销，这个「配偶」身份就变了。按<span class=\"highlight\">《保险法解释（三）》第9条</span>：受益人的约定<span class=\"highlight\">包括姓名和身份关系，保险事故发生时身份关系发生变化的，认定为未指定受益人</span>。后果是什么？<span class=\"highlight\">《保险法》第42条</span>——没有指定受益人、指定不明无法确定的，身故保险金<span class=\"highlight\">作为遗产</span>处理，先清偿被继承人的税款和债务，再按继承分。<span class=\"highlight\">你想给的人，未必拿得到你想给的钱</span>。"
)

SEC3 = (
"① <span class=\"highlight\">起算点是「胁迫行为终止之日」，不是领证那天</span>——这一点旧法正好搞反。被威胁的状态持续多久，时钟就可能往后推多久，别拿结婚证的日期去硬套一年。<br><br>"
"② <span class=\"highlight\">只能本人诉，法院不依职权</span>——解释（一）第18条限定为受胁迫方本人；即便法官审理中发现一方系被胁迫结婚，当事人不提撤销请求的，法院也不能主动撤销。<br><br>"
"③ <span class=\"highlight\">撤销 ≠ 离婚，两条路别混</span>——撤销依第1054条是「自始没有夫妻权利义务」，同居财产按解释（一）第22条共同共有、照顾无过错方；离婚是解除现存婚姻，财产分割走第1087条的照顾原则。后果不同、主张路径也不同，说错结论就全反了。<br><br>"
"④ <span class=\"highlight\">受益人别只写身份关系</span>——写「配偶张三」，不如写「张三＋身份证号」。婚姻被撤销、离婚、再婚，身份一变就可能被依解释（三）第9条认定为未指定受益人，身故金掉进第42条的遗产池。<span class=\"highlight\">这种「身份一变就失灵」的保单，趁早做保全变更</span>（变更受益人须书面通知保险人并批注，保险法第41条）。<br><br>"
"⑤ <span class=\"highlight\">两处「损害赔偿」别张冠李戴</span>——第1054条第2款管的是<span class=\"highlight\">婚姻被撤销或无效时</span>无过错方的赔偿；第1091条管的是<span class=\"highlight\">离婚时</span>五种法定过错（重婚、同居、家暴、遗弃、其他重大过错）的赔偿。场景不同，别拿错条文。另外被撤销婚姻的财产是「共同共有」而非「夫妻共同财产」，讲给客户听时也别用「离婚分财产」那套话术。"
)

SUMMARY = (
"一句话记住：<span class=\"highlight\">被逼着结的婚，能撤销——但只有受胁迫方本人、在胁迫行为终止之日起一年内、向人民法院提出</span>（民法典第1052条＋婚姻家庭编解释（一）第18、19条）。这个「一年」不适用中止、中断、延长，法院实务按除斥期间理解；撤销后婚姻自始没有夫妻权利义务，同居财产按共同共有＋照顾无过错方处理（第1054条、解释（一）第22条）。<br><br>"
"最能打展业的一句话：<span class=\"highlight\">受益人别只写「配偶」——婚姻一旦被撤销，身份关系变化就可能被认定为未指定受益人（保险法解释（三）第9条），身故金变遗产、先还债（保险法第42条）</span>。写清姓名＋身份证号，才是把钱真正给到想给的人。<span class=\"highlight\">讲清边界，才显专业</span>。"
)

# ---------- 读取模板 ----------
tpl = open(f'{BASE}/fs_{YESTERDAY}.html', encoding='utf-8').read()

# ---------- 替换 title ----------
html = tpl.replace(f'<title>法商小知识 - {YESTERDAY}</title>',
                   f'<title>法商小知识 - {TODAY}</title>')
assert f'<title>法商小知识 - {TODAY}</title>' in html, 'title 替换失败'

# ---------- 替换 topic ----------
html, n = re.subn(r'<div class="topic">.*?</div>',
                  '<div class="topic">' + TITLE_TOPIC + '</div>', html, count=1)
assert n == 1 and TITLE_TOPIC in html, 'topic 替换失败'

# ---------- 替换 3 个 section-content ----------
secs = [SEC1, SEC2, SEC3]
parts = list(re.finditer(r'<div class="section-content">.*?</div>', html, re.S))
assert len(parts) == 3, f'section-content 数量异常: {len(parts)}'
for idx in reversed(range(3)):
    m = parts[idx]
    html = html[:m.start()] + '<div class="section-content">' + secs[idx] + '</div>' + html[m.end():]

# ---------- 替换 summary-content ----------
html, n = re.subn(r'<div class="summary-content">.*?</div>',
                  '<div class="summary-content">' + SUMMARY + '</div>', html, count=1, flags=re.S)
assert n == 1, 'summary-content 替换失败'

# ---------- 自检五项 ----------
# 断言1：剥标签后正文与 summary 无 ASCII 双引号
def strip_tags(s): return re.sub(r'<[^>]+>', '', s)
body_secs = re.findall(r'<div class="section-content">(.*?)</div>', html, re.S)
summaries = re.findall(r'<div class="summary-content">(.*?)</div>', html, re.S)
assert len(body_secs) == 3 and len(summaries) == 1, '段落数量异常'
for s in body_secs + summaries:
    assert '"' not in strip_tags(s), '正文/摘要剥标签后含 ASCII 双引号'
# 断言2：topic 无 ASCII 双引号
assert '"' not in TITLE_TOPIC, 'topic 含 ASCII 双引号'
# 断言3：div 平衡
assert html.count('<div') == html.count('</div>'), f'div 不平衡 {html.count("<div")}/{html.count("</div>")}'
# 断言4：3 section 齐全
assert html.count('class="section-title"') == 3, 'section-title 数量异常'

open(f'{BASE}/fs_{TODAY}.html', 'w', encoding='utf-8').write(html)

# 断言5：index 逐字节复制当日卡片
shutil.copyfile(f'{BASE}/fs_{TODAY}.html', f'{BASE}/index.html')
assert open(f'{BASE}/index.html','rb').read() == open(f'{BASE}/fs_{TODAY}.html','rb').read(), 'index 复制不一致'

# ---------- 追加 data.json ----------
data = json.load(open(f'{BASE}/data.json', encoding='utf-8'))
assert data[-1]['date'] != TODAY, '幂等冲突：今日已存在'
plain_summary = strip_tags(SUMMARY)
assert '"' not in plain_summary, 'summary 含 ASCII 双引号'
rec = {'date': TODAY, 'topic': TITLE_TOPIC, 'summary': plain_summary, 'file': f'fs_{TODAY}.html'}
data.append(rec)
with open(f'{BASE}/data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write('\n')

# 复读验证
d2 = json.load(open(f'{BASE}/data.json', encoding='utf-8'))
assert d2[-1]['date'] == TODAY and d2[-1]['file'] == f'fs_{TODAY}.html', 'data.json 末条错误'
assert sum(1 for x in d2 if x['date'] == TODAY) == 1, '今日记录重复'

# ---------- 回填 content_bank.json ----------
bank = json.load(open(f'{BASE}/content_bank.json', encoding='utf-8'))
new_entry = {
    'topic': TITLE_TOPIC,
    'law_points': SEC1,
    'practice_scene': SEC2,
    'risk_alert': SEC3,
    'summary': plain_summary,
}
bank.append(new_entry)
with open(f'{BASE}/content_bank.json', 'w', encoding='utf-8') as f:
    json.dump(bank, f, ensure_ascii=False, indent=2)
    f.write('\n')

print('OK 全部自检通过')
print('data 条数:', len(d2), '末条:', d2[-1]['date'])
print('content_bank 条数:', len(bank))
print('卡片字节:', len(html.encode('utf-8')))
print('div:', html.count('<div'), '/', html.count('</div>'))

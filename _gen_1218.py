# -*- coding: utf-8 -*-
import json, re, shutil, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = 'D:/WorkBuddy输出/法商知识内参/output'
TODAY = '2026-12-18'
YESTERDAY = '2026-12-16'
TITLE_TOPIC = "「养了十几年的孩子，能继承我的财产吗？」——民法典收养编：一张登记定终身，和保单受益人里那个「子女」的坑"

SEC1 = (
"养子女算不算继承人？先给结论：「只要收养关系依法成立，养子女和亲生子女在继承上一模一样」。但「养了十几年」这四个字，法律未必认——关键就卡在一张登记上。<br><br>"
"<span class=\"highlight\">《民法典》第1105条</span>写得很硬：收养应当向县级以上人民政府民政部门登记，<span class=\"highlight\">收养关系自登记之日起成立</span>。注意是「成立」不是「生效」——没登记，法律上就没有收养关系。第1098条给收养人设了五道门槛：<span class=\"highlight\">无子女或者只有一名子女、有抚养教育保护能力、未患医学上不宜收养的疾病、无不利违法犯罪记录、年满三十周岁</span>。第1100条再加一句：无子女的可收养两名，<span class=\"highlight\">有子女的只能收养一名</span>（孤儿、残疾未成年人等除外）。<br><br>"
"<span class=\"highlight\">一个高频误传必须纠正</span>：很多人以为「单身收养一定要比孩子大40岁」。错。<span class=\"highlight\">第1102条</span>的原文是「无配偶者收养<span class=\"highlight\">异性</span>子女，年龄相差四十周岁以上」——只管「无配偶＋异性」这一种；收养同性别子女、或夫妻共同收养，都没有这条40岁限制。<br><br>"
"登记完之后的法律效果看<span class=\"highlight\">第1111条</span>：自收养关系成立之日起，<span class=\"highlight\">养父母与养子女间的权利义务，适用父母子女关系的规定</span>；而<span class=\"highlight\">养子女与生父母以及其他近亲属间的权利义务，因收养关系的成立而消除</span>。继承编<span class=\"highlight\">第1127条</span>把「子女」定义为含婚生、非婚生、<span class=\"highlight\">养子女</span>和有扶养关系的继子女，并列为第一顺序继承人。<span class=\"highlight\">一句话：登记一落地，养子女进养家继承圈、出生家继承圈同时关门</span>。<br><br>"
"反过来也别忘：<span class=\"highlight\">第1117条</span>规定收养关系解除后，<span class=\"highlight\">养子女与养父母的义务即行消除，与生父母的权利义务自行恢复</span>（成年养子女是否恢复可协商）。继承资格跟着身份走，身份一变，资格就变。"
)

SEC2 = (
"看两个法院公开的真实案子，只述案情与裁判口径、不引案号。<br><br>"
"<span class=\"highlight\">案例一（陕西安康汉滨区法院，2026年11月公开）</span>：张小丽自幼由张强收养、随其共同生活，但<span class=\"highlight\">一直没办收养登记</span>。张强去世后，张小丽以「养女」名义支取其存款、处置车辆。法院认定：<span class=\"highlight\">收养关系自办理登记时成立，仅有事实收养行为，不产生法定收养、继承的效力</span>——没有法律上的养子女身份，就无权处置遗产。虽经调解返还部分财产了事，但结论很清楚：<span class=\"highlight\">养了再多年，不登记＝没有继承权</span>。<br><br>"
"<span class=\"highlight\">案例二（北京延庆区法院，《四喜》普法文章）</span>：剧中沈明珠是养女。法官释法：<span class=\"highlight\">养子女对养父母适用父母子女规定，要尽法定赡养义务</span>；因收养成立，<span class=\"highlight\">与生父母的权利义务消除，对生父母的赡养义务也一同消除</span>。这就把第1111条讲透了——权利义务是一对，进哪家门就对哪家负责。<br><br>"
"这两个案子翻译成展业动作，就落到<span class=\"highlight\">保单受益人那一栏</span>：很多人受益人写「子女」「儿子女儿」，或者干脆写「法定」。按<span class=\"highlight\">《保险法解释（三）》第9条第（一）项</span>，受益人约定为「法定」或「法定继承人」的，<span class=\"highlight\">以法定继承人为受益人</span>——而第一顺序法定继承人里的「子女」，<span class=\"highlight\">就包含依法成立的养子女</span>。也就是说：<span class=\"highlight\">你写「法定」，法律替你把养子女算进去</span>；你要是不想给养子女、只想给亲生孩子，光写「子女」两个字是不够的，必须写清姓名＋身份证号。反过来，若想定向给养子女，也<span class=\"highlight\">别只写「养子某某」这种身份关系</span>——一旦将来收养关系解除、身份变化，按<span class=\"highlight\">解释（三）第9条第（三）项</span>，姓名＋身份关系的约定在出险时身份变了，会被认定为未指定受益人，钱掉进<span class=\"highlight\">《保险法》第42条</span>的遗产池。<span class=\"highlight\">想给谁、不想给谁，都要落到姓名＋证件号，别让身份关系替你做主</span>。"
)

SEC3 = (
"① <span class=\"highlight\">「养了十几年」不是法律身份，登记才是</span>——第1105条：收养关系自登记之日起成立。事实收养、口头说好、办了酒席都不算。案例一里的张小丽就是血泪教训：共同生活十几年，没有登记，法院照样不认继承权。<br><br>"
"② <span class=\"highlight\">40周岁年龄差只针对「无配偶＋收养异性」</span>——第1102条。别把这条套到所有收养上，夫妻共同收养、收养同性子女都不受此限；同样别把第1098条的「30周岁」和它混为一谈，一个是收养人年龄下限，一个是特定情形的年龄差。<br><br>"
"③ <span class=\"highlight\">收养成立＝两头切换</span>——进养家、出生家。第1111条：对养父母适用父母子女规定、对生父母权利义务消除；继承上养子女是养家第一顺序继承人（第1127条），<span class=\"highlight\">对生父母则不再享有法定继承权</span>（解释三第9条「法定继承人」口径同此）。讲客户听时别说「两头都能继承」，那是错的。<br><br>"
"④ <span class=\"highlight\">受益人写「法定」，养子女自动进来</span>——解释（三）第9条第（一）项，「法定/法定继承人」以法定继承人为受益人，其中「子女」含养子女。想排除或想指定，都要写姓名＋身份证号，别用「子女」「养子」这种身份标签。<span class=\"highlight\">身份标签在出险时一旦和现实对不上，第9条第（三）项直接认定未指定</span>，身故金转遗产、先清税债（保险法第42条）。<br><br>"
"⑤ <span class=\"highlight\">收养关系解除后要回头改受益人</span>——第1117条身份一变，继承圈跟着变；此时保单里按旧身份写的受益人可能失灵。<span class=\"highlight\">凡是家庭身份发生重大变化（结婚、离婚、收养、解除收养），都该顺手做一次受益人保全</span>（变更受益人须书面通知保险人并批注，保险法第41条）。"
)

SUMMARY = (
"一句话记住：<span class=\"highlight\">养子女能不能继承，就看收养关系有没有依法登记——登记之日起成立（第1105条），成立后养子女进养家第一顺序继承圈、对生父母的权利义务同时消除（第1111条、第1127条）</span>。没登记，养了十几年也白养（汉滨区法院案例）。<br><br>"
"最能打展业的一句话：<span class=\"highlight\">受益人写「法定」，法律自动把养子女算进「子女」里（解释三第9条第（一）项）；想定向给谁、不给谁，都要写姓名＋身份证号，别用身份关系——身份一变就可能被认定未指定（第9条第（三）项），钱掉进第42条遗产池</span>。<span class=\"highlight\">身份变了就改受益人，才显专业</span>。"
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
def strip_tags(s): return re.sub(r'<[^>]+>', '', s)
body_secs = re.findall(r'<div class="section-content">(.*?)</div>', html, re.S)
summaries = re.findall(r'<div class="summary-content">(.*?)</div>', html, re.S)
assert len(body_secs) == 3 and len(summaries) == 1, '段落数量异常'
for s in body_secs + summaries:
    assert '"' not in strip_tags(s), '正文/摘要剥标签后含 ASCII 双引号'
assert '"' not in TITLE_TOPIC, 'topic 含 ASCII 双引号'
assert html.count('<div') == html.count('</div>'), f'div 不平衡 {html.count("<div")}/{html.count("</div>")}'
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

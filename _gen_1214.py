#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-14 法商卡片：婚内赠与第三者财产（婚姻家庭编解释二第7条 + 检例225号）"""
import json, re, os

BASE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-14"
FILE = f"fs_{DATE}.html"
TPL = os.path.join(BASE, "fs_2026-12-09.html")  # 复用最新卡片样式

TOPIC = "「给小三转的钱，能全要回来吗？」——婚姻家庭编解释（二）第7条＋检例225号：赠与无效，是全额返还，不是退一半"

LAW = (
    "先把结论摆出来：<span class=\"highlight\">婚内背着配偶给第三者转的钱、送的礼，原配方能全要回来，不是只退一半</span>。这不是鸡汤，是2025年新规＋最高检指导案例讲死的规则。<br><br>"
    "第一层，行为为什么无效。<span class=\"highlight\">《民法典》第153条第2款</span>写着「违背公序良俗的民事法律行为无效」；<span class=\"highlight\">第1043条</span>把「夫妻应当互相忠实」写成法定义务。<span class=\"highlight\">第1062条</span>规定婚内所得一般是夫妻共同财产，双方平等处理，共同共有不分份额——一方非因日常生活需要擅自处分大额财产，本来就无权单方做主。<br><br>"
    "第二层，也是这次的新规矩：<span class=\"highlight\">《最高人民法院关于适用〈民法典〉婚姻家庭编的解释（二）》（法释〔2025〕1号，2025年2月1日起施行）第7条</span>第一次用条文把这事钉死——<span class=\"highlight\">夫妻一方为重婚、与他人同居以及其他违反夫妻忠实义务等目的，把共同财产赠与他人、或以明显不合理的价格处分，另一方主张违背公序良俗无效的，法院应予支持，并依照民法典第157条处理</span>（第157条：行为无效后取得的财产应当返还）。第7条第二款还留了后手：无过错方既能婚内请求分割共同财产（第1066条），也能离婚时请求对过错方<span class=\"highlight\">少分或不分</span>（第1092条）。<br><br>"
    "第三层，退多少。这是最容易讲错的地方。<span class=\"highlight\">最高人民检察院第五十六批指导性案例、检例第225号「冯某慧与李某赠与合同纠纷抗诉案」</span>明确：二审曾判「部分返还」，检察院抗诉，四川高院再审改判<span class=\"highlight\">全额返还</span>。法理是——共同共有是不可分割的整体，配偶只要回被擅自处分的财产，法院不能在当事人没提析产诉讼时，径自把钱劈成两半。一句话：<span class=\"highlight\">退全额，恢复共同共有状态</span>。"
)

PRACTICE = (
    "看两个公开案例，都是法院官网登的。<br><br>"
    "<span class=\"highlight\">案例一（检例225号原型）</span>：何某在婚内违背忠实义务，频繁给婚外第三者李某转账，里面还有「520」「1314」这种带特殊含义的金额。一审判、二审改「部分返还」，无过错的冯某慧申请监督，检察机关抗诉，四川高院再审撤销原判、<span class=\"highlight\">改判全额返还</span>。这个案子还上榜了最高检指导性案例，等于给全国法院立了标尺。<br><br>"
    "<span class=\"highlight\">案例二（北京房山法院，解释二施行后）</span>：贾某婚内和杨某不正当交往，未经妻子同意把夫妻共同财产私自赠与杨某，法院认定违反忠实义务、违背公序良俗，判<span class=\"highlight\">赠与无效，杨某退还268万余元</span>。一分不少。<br><br>"
    "展业怎么接这个话头？客户尤其是女性客户，对「另一半偷偷给外面转钱」这事特别敏感。别去评判人家对错，就顺着讲一个专业事实：<span class=\"highlight\">共同财产是「一整块」，谁也不能背着你切一半送人；真送了，法律站你这边，能全额追回</span>。再顺势点一句保险的定位——<span class=\"highlight\">保险金能不能定向给到想给的人，靠的是受益人写清姓名和份额</span>：写清楚了，身故金直接给付、不进遗产、不参与离婚分割；写成「法定」或只写身份，就可能按遗产分。把「钱的去向写得明明白白」这件事，和婚内那些说不清的转账一对比，客户自己就懂了。"
)

RISK = (
    "① <span class=\"highlight\">「退一半」是老说法，别再讲</span>——2025年2月1日解释（二）施行＋检例225号之后，实务口径是全额返还。谁还跟客户说「只能追回一半」，一开口就露怯。<br><br>"
    "② <span class=\"highlight\">追回的前提是「夫妻共同财产」</span>——如果对方能举证证明用的是他的婚前个人财产、或有正常交易往来做底，那笔钱未必能追。展业别把话说满成「转出去的都能要回」。<br><br>"
    "③ <span class=\"highlight\">「重婚、同居」之外的「其他违反忠实义务」是兜底</span>——不一定非要同居，长期不正当关系、频繁特殊金额转账，法院都可能认定。但个案认定尺度有差异，别给客户拍胸脯保证结果。<br><br>"
    "④ <span class=\"highlight\">无过错方还能「多分」</span>——除了追回赠与，依据第1092条，离婚分割时可以请求对隐藏、转移一方少分或不分。这是两条不同的路，讲清楚别混成一条。<br><br>"
    "⑤ <span class=\"highlight\">保险对照别讲串</span>：这里说的是「赠与被判无效、钱退回来」；保险上定向给付靠的是受益人指定——<span class=\"highlight\">姓名写实、份额写清</span>，身故金才不进遗产、不参与分割。但要如实提醒：婚内用共同财产交的保费，保单现金价值离婚时仍可能被作为共同财产分割；另有保险法解释（三）第9条，受益人只写「配偶」这类身份、出险时身份变了视为未指定——别把保险说成「谁也动不了」的东西。"
)

SUMMARY_TEXT = (
    "一句话记住：给小三的钱能全要回来，不是退一半。民法典第153条第2款＋第1062条定「赠与无效」，婚姻家庭编解释（二）第7条（法释〔2025〕1号，2025-2-1施行）把这条写成明文，最高检检例225号（四川高院再审）更是改判全额返还——共同共有不可分割，法院不能擅自劈两半。无过错方还能依第1092条请求对过错方少分或不分。"
    "展业上：客户最怕「钱悄悄流走」，顺着讲共同财产的完整性，不评判、只给专业事实；保险这边对应的是把钱去向写死——受益人写清姓名份额，身故金定向给付、不进遗产；同时如实提醒，婚内共同财产交的保费现金价值离婚时仍可能被分。讲清边界，才显专业。"
)
SUMMARY_HTML = (
    "一句话记住：<span class=\"highlight\">给小三的钱能全要回来，不是退一半</span>。民法典第153条第2款＋第1062条定「赠与无效」，婚姻家庭编解释（二）第7条（法释〔2025〕1号，2025-2-1施行）把这条写成明文，最高检<span class=\"highlight\">检例225号（四川高院再审）更是改判全额返还</span>——共同共有不可分割，法院不能擅自劈两半。无过错方还能依第1092条请求对过错方少分或不分。<br><br>"
    "展业怎么用：客户最怕「钱悄悄流走」，顺着讲共同财产的完整性，<span class=\"highlight\">不评判、只给专业事实</span>；保险这边对应的是把钱去向写死——受益人写清姓名份额，身故金定向给付、不进遗产；同时如实提醒：婚内共同财产交的保费，现金价值离婚时仍可能被分。讲清边界，才显专业。"
)

# ---------- 1. 生成卡片 HTML ----------
with open(TPL, encoding="utf-8") as f:
    html = f.read()

html = html.replace("<title>法商小知识 - 2026-12-09</title>", f"<title>法商小知识 - {DATE}</title>")

html, n = re.subn(r'<div class="topic">.*?</div>', f'<div class="topic">{TOPIC}</div>', html, count=1, flags=re.S)
assert n == 1, f"topic 替换失败 {n}"

sec = [LAW, PRACTICE, RISK]
def repl_sec(m):
    return '<div class="section-content">' + sec.pop(0) + '</div>'
html, n = re.subn(r'<div class="section-content">.*?</div>', repl_sec, html, count=3, flags=re.S)
assert n == 3 and not sec, f"section-content 替换失败 {n}, 剩余 {len(sec)}"

html, n = re.subn(r'<div class="summary-content">.*?</div>',
                  '<div class="summary-content">' + SUMMARY_HTML + '</div>', html, count=1, flags=re.S)
assert n == 1, f"summary-content 替换失败 {n}"

with open(os.path.join(BASE, FILE), "w", encoding="utf-8") as f:
    f.write(html)
print(f"✅ 生成 {FILE}")

# ---------- 2. 回填 content_bank.json ----------
bank_path = os.path.join(BASE, "content_bank.json")
with open(bank_path, encoding="utf-8") as f:
    bank = json.load(f)
if not any(r.get("date") == DATE or r.get("file") == FILE or TOPIC[:12] in r.get("topic", "") for r in bank):
    bank.append({
        "topic": TOPIC,
        "law_points": LAW,
        "practice_scene": PRACTICE,
        "risk_alert": RISK,
        "summary": SUMMARY_TEXT,
    })
    with open(bank_path, "w", encoding="utf-8") as f:
        json.dump(bank, f, ensure_ascii=False, indent=2)
    print(f"✅ content_bank.json 回填，共 {len(bank)} 条")
else:
    print("ℹ️ content_bank 已存在该话题，跳过回填")

# ---------- 3. 追加 data.json ----------
data_path = os.path.join(BASE, "data.json")
with open(data_path, encoding="utf-8") as f:
    data = json.load(f)
assert data[-1]["date"] != DATE, "今日记录已存在，拒绝重复追加"
data.append({
    "date": DATE,
    "topic": TOPIC,
    "summary": SUMMARY_TEXT,
    "file": FILE,
})
with open(data_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"✅ data.json 追加，共 {len(data)} 条，末条 {data[-1]['date']}")

# ---------- 4. 覆盖 index.html ----------
with open(os.path.join(BASE, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("✅ index.html 已覆盖为最新卡片")

# ---------- 自检 ----------
print("--- 自检 ---")
def strip_tags(s):
    return re.sub(r'<[^>]+>', '', s)
print("末条 summary 剥标签后 ASCII 双引号数:", strip_tags(SUMMARY_TEXT).count('"'))
print("topic ASCII 双引号数:", TOPIC.count('"'))
print("卡片字节数:", len(html.encode('utf-8')))
print("div 开/闭:", html.count('<div'), html.count('</div>'))
assert strip_tags(SUMMARY_TEXT).count('"') == 0, "summary 有裸双引号"
assert TOPIC.count('"') == 0, "topic 有双引号"
assert html.count('<div') == html.count('</div>'), "div 不平衡"
print("✅ 自检全过")

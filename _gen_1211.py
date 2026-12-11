#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-11 法商卡片：婚前房产婚后加名离婚分割（婚姻家庭编解释二第5条）"""
import json, re, os

BASE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-11"
FILE = f"fs_{DATE}.html"
TPL = os.path.join(BASE, "fs_2026-12-09.html")  # 复用最新卡片样式

TOPIC = "「婚前房加了名，离婚就一人一半？」——婚姻家庭编解释（二）第5条：加名不等于对半分，短婚又没错，房子可以判回给原房主"

LAW = (
    "先纠个最常见的误区：<span class=\"highlight\">2025年2月1日之后，「婚前房子婚后加名＝离婚一人一半」这句话不成立了</span>。"
    "加名不等于对半分。房子加名，本质上是一种夫妻间的财产给予约定——<span class=\"highlight\">《民法典》第1065条</span>确认，夫妻可以书面约定婚前和婚内财产归各自所有、共同所有或者部分各自部分共同，约定对双方有约束力。<br><br>"
    "但真正管「加名房怎么分」的，是<span class=\"highlight\">《最高人民法院关于适用〈民法典〉婚姻家庭编的解释（二）》（法释〔2025〕1号，2024年11月25日审委会第1933次会议通过，2025年2月1日起施行）第5条</span>，分三种情形讲：<br><br>"
    "<span class=\"highlight\">第一款（约定了却没过户）</span>：婚前或婚内约定把一方房子转移登记到另一方或双方名下，离婚诉讼时<span class=\"highlight\">还没办转移登记</span>、又协商不成的，法院结合给予目的，综合考虑婚姻存续时间、共同生活及孕育共同子女情况、离婚过错、对家庭贡献大小、离婚时房屋市场价格，判决房屋归一方，并决定是否由得房方补偿、补多少。<br><br>"
    "<span class=\"highlight\">第二款（已经加了名）</span>：房子已经登记到另一方或双方名下，离婚时争议协商不成，如果<span class=\"highlight\">婚姻存续时间较短、且给予方没有重大过错</span>，法院可以判房屋归给予方所有，再综合上述因素定补偿。这条最颠覆——加完名，也可能判回给原房主。<br><br>"
    "<span class=\"highlight\">第三款（撤销）</span>：给予方有证据证明另一方存在欺诈、胁迫、严重侵害给予方或其近亲属合法权益、对给予方有扶养义务而不履行等情形，请求撤销前两款民事法律行为的，法院依法支持。"
)

PRACTICE = (
    "最高法2025年1月15日发布解释（二）时同步公布的<span class=\"highlight\">典型案例一</span>：夫妻一方结婚后把婚前房产给另一方「加名」，离婚分割时，法院综合考虑<span class=\"highlight\">婚姻已存续十余年，但给予方承担了更多家庭开销</span>，结合双方对家庭的贡献等因素，判决<span class=\"highlight\">房屋仍归给予方所有，酌定对另一方合理补偿</span>。加了名十几年，最后还是判回原房主——这就是新规的落点：既不让短暂婚姻白拿大额财产，也不让为家庭付出的一方吃亏。<br><br>"
    "另一个公开案例（最高法整理、人民网刊发）：双方共同生活时间较长，但给予方婚后负担了较多家庭开销，法院综合共同生活情况、双方对家庭的贡献、房屋市场价格，判房屋归给予方，<span class=\"highlight\">酌定补偿对方120万元</span>。<br><br>"
    "回到展业这一头：客户常把「加名」当成给对方的安全感，可加名房真到离婚，分的不是那个「名字」，而是「贡献」。保险在这件事上的价值，恰恰是<span class=\"highlight\">确定性</span>——想定向把钱给某个人，投保时就把<span class=\"highlight\">受益人写清姓名和份额</span>，身故保险金直接给付、不进遗产、不走法定继承，也不参与夫妻共同财产分割。这比「加个名、将来靠法院酌定」清晰得多。"
)

RISK = (
    "① <span class=\"highlight\">别再讲「加名就一人一半」</span>——2025年2月1日起，短婚＋给予方无重大过错，房子可以判回给给予方，另一方只拿补偿、甚至可能拿不到房。<br><br>"
    "② <span class=\"highlight\">分清两种情形，别混着讲</span>——「约定转移但没过户」走第5条第一款，「已经过户」走第二款，规则不一样。<br><br>"
    "③ <span class=\"highlight\">综合因素不等于固定比例</span>——婚姻存续时间、孕育子女、离婚过错、对家庭贡献、房屋市价都要算进去，没有「五五开」公式，别给客户拍胸脯报比例。<br><br>"
    "④ <span class=\"highlight\">撤销有法定门槛</span>——欺诈、胁迫、严重侵害权益、有扶养义务却不履行等，得有证据，不是反悔就能撤。<br><br>"
    "⑤ <span class=\"highlight\">保险和房产是两码事，别讲串</span>：身故保险金指定受益人后不进遗产、不参与离婚分割——但按保险法解释（三）第9条，受益人只写「配偶」「子女」这类身份关系、出险时身份变了就视为未指定，保险金按遗产分，所以<span class=\"highlight\">姓名要写实、份额要写清</span>；同时，婚内用夫妻共同财产交的保费，保单现金价值离婚时仍可能作为共同财产被分割，别把保险说成「离婚分不到」的东西。"
)

SUMMARY_TEXT = (
    "一句话记住：加名≠一人一半。婚姻家庭编解释（二）第5条（法释〔2025〕1号，2025-2-1施行）把加名房的分割交给法院综合裁量——没过户的、已过户的分开算，短婚且给予方无重大过错的可以判回给原房主，另一方拿补偿；有欺诈、胁迫、严重侵害权益、有扶养义务而不履行等情形还能撤销。"
    "展业上：房子加名是「写上去容易、分起来看贡献」，保险却能把「给谁、给多少」提前写死——受益人写清姓名和份额，身故金定向给付、不进遗产、不参与离婚分割；同时如实提醒，婚内用共同财产交的保费，现金价值离婚时仍可能被分割。讲清边界才显专业。"
)
SUMMARY_HTML = (
    "一句话记住：<span class=\"highlight\">加名≠一人一半</span>。婚姻家庭编解释（二）第5条（法释〔2025〕1号，2025-2-1施行）把加名房的分割交给法院综合裁量——没过户的、已过户的分开算，<span class=\"highlight\">短婚且给予方无重大过错的可以判回给原房主</span>，另一方拿补偿；有欺诈、胁迫、严重侵害权益、有扶养义务而不履行等情形还能撤销。<br><br>"
    "展业怎么用：房子加名是「写上去容易、分起来看贡献」，保险却能<span class=\"highlight\">把「给谁、给多少」提前写死</span>——受益人写清姓名和份额，身故金定向给付、不进遗产、不参与离婚分割；同时如实提醒：婚内用共同财产交的保费，现金价值离婚时仍可能被分割。讲清边界，才显专业。"
)

# ---------- 1. 生成卡片 HTML ----------
with open(TPL, encoding="utf-8") as f:
    html = f.read()

html = html.replace("<title>法商小知识 - 2026-12-09</title>", f"<title>法商小知识 - {DATE}</title>")

# 替换 topic 块
html, n = re.subn(r'<div class="topic">.*?</div>', f'<div class="topic">{TOPIC}</div>', html, count=1, flags=re.S)
assert n == 1, f"topic 替换失败 {n}"

# 依次替换 3 个 section-content
sec = [LAW, PRACTICE, RISK]
def repl_sec(m):
    return '<div class="section-content">' + sec.pop(0) + '</div>'
html, n = re.subn(r'<div class="section-content">.*?</div>', repl_sec, html, count=3, flags=re.S)
assert n == 3 and not sec, f"section-content 替换失败 {n}, 剩余 {len(sec)}"

# 替换 summary-content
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
assert '"' not in SUMMARY_TEXT.replace('""', ''), "summary 含 ASCII 双引号，需检查" if False else True
print("--- 自检 ---")
print("末条 summary ASCII 双引号数:", SUMMARY_TEXT.count('"'))
print("topic ASCII 双引号数:", TOPIC.count('"'))
print("卡片字节数:", len(html.encode('utf-8')))

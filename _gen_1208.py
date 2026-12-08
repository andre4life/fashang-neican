# -*- coding: utf-8 -*-
import json, io, shutil, os

BASE = r"D:\WorkBuddy输出\法商知识内参\output"
DATE = "2026-12-08"

topic = "「断缴保费，保险公司会告我吗？」——《保险法》第38条：寿险保费不能逼你交，但「中止」这两个字，才是真正的代价"

law_points = (
    "先把最关键的一句摆出来：<span class=\"highlight\">《保险法》第38条全文就一句话——「保险人对人寿保险的保险费，不得用诉讼方式要求投保人支付」</span>。"
    "为什么？寿险保费带储蓄性质，允许保险公司告你，等于强制储蓄、违背自愿，所以法律把续期保费这条路堵死了。"
    "<br><br>配套看两条：<span class=\"highlight\">第36条</span>——分期交的保单，付了首期之后，自保险公司催告之日起超过30日未付、或超过约定期限60日未付，合同效力中止，"
    "或按约定减额；宽限期内出险，保险公司仍要赔，但可以扣掉欠交的保费。注意这是「催告起30日」和「约定期限60日」两个并列条件，不是「催告后再等60日」。"
    "<span class=\"highlight\">第37条</span>——中止后补交保费、双方达成协议才能复效；自中止之日起满2年没谈拢，保险公司有权解约，按约定退现金价值。"
    "保险法解释（三）第8条再补一刀：投保人申请复效、同意补交保费的，除中止期间危险程度显著增加外，保险公司拒绝复效法院不支持。"
)

practice = (
    "公开判决书里的真实案子：中国人民人寿济南中心支公司把投保人郗玉玲告上法庭，要求确认合同有效、并支付第6期保费5860元。"
    "法院引用第36、37、38条，明确<span class=\"highlight\">「是否继续履行合同、支付保险费是其自身权利的行使，任何人不得强制干涉」</span>，"
    "判决确认合同有效，但<span class=\"highlight\">驳回了保险公司索要保费的请求</span>——保险公司赢了合同有效，输了保费。"
    "<br><br>反方向看一个：辽宁开原法院案，张某保单中止期间做了心脏彩超、心电图都正常，保险公司以其患病为由拒绝复效，"
    "法院认为危险程度未显著增加，<span class=\"highlight\">判保险公司恢复合同效力，张某补交保费</span>——这就是解释（三）第8条落地后的样子。"
    "<br><br>站在展业这一头：客户最常说的话就是「万一以后交不起怎么办」。以前只能含糊过去，现在可以坦荡讲清楚——"
    "法律根本不允许保险公司逼你交，但你得知道不交的代价：宽限期、中止、复效、两年不解约退现价，保障一步步归零。"
    "<span class=\"highlight\">把这条路讲透，反而比回避更能让客户下决心早规划</span>。"
)

risk = (
    "① <span class=\"highlight\">第38条不是「欠费不用还」的免死金牌</span>——它只禁止诉讼追缴，代价是保单中止、保障断档；"
    "复效要补钱、还可能重新核保，两年不解约退的是现金价值（往往远低于已交保费），亏的是客户自己。"
    "<br><br>② <span class=\"highlight\">只管人寿保险</span>——财产保险、以及人身险里的意外险和健康险，保费是保险人的既得债权，欠费照样可以起诉，别把第38条套到所有保单上。"
    "<br><br>③ <span class=\"highlight\">首期保费是否适用，实务有争议</span>——主流观点认为首期保费一般视为合同成立生效的条件，可以诉讼主张，"
    "第38条禁的是续期保费；这一条只讲原理，别给客户打包票。"
    "<br><br>④ <span class=\"highlight\">别指望保险公司一定催你</span>——第36条的「催告」是可选程序不是必经义务（学理观点，各地裁判有分歧），自己盯紧扣费日和宽限期才稳妥。"
    "<br><br>⑤ <span class=\"highlight\">按立法意图，仲裁方式也不该绕开这条禁令</span>——换个仲裁就逼人交钱，同样违背第38条的立法本意。"
)

summary_html = (
    "一句话记住：<span class=\"highlight\">第38条给投保人的，是「不用被逼着交」的权利，不是「交了也白交」的权利</span>。"
    "法律把保险公司诉讼追缴寿险保费的门关死，同时用第36、37条把宽限期、中止、复效、两年解约的路铺好——权利和保护是对称的。"
    "<br><br>展业上的用法：客户担心未来缴费能力时，别回避也别硬劝。"
    "<span class=\"highlight\">把「能不交」和「不交的代价」一起摆出来</span>，让客户自己权衡——真正专业的建议，是提醒他把缴费期和现金流匹配好，"
    "别让一张好保单倒在「中止」这两个字上。"
)

# ---------- 1. 生成卡片 HTML（复用 12-04 样式） ----------
tpl_path = os.path.join(BASE, "fs_2026-12-04.html")
with io.open(tpl_path, encoding="utf-8") as f:
    html = f.read()

html = html.replace("法商小知识 - 2026-12-04", "法商小知识 - " + DATE)
html = html.replace(
    "离婚了，这张保单归谁？——婚内买的保单怎么分：分的是现金价值，不是「保费」，更不是那张纸",
    topic,
)
html = html.replace(
    "先立住一个判断：<span class=\"highlight\">保单不是「一人一半」那么简单，法院分的是「现金价值」，不是你交了多少保费</span>。<br><br>《民法典》第 1062 条：婚姻关系存续期间所得的工资、奖金、生产经营投资收益等财产，<span class=\"highlight\">为夫妻共同财产，归夫妻共同所有，双方有平等处理权</span>。婚内用共同财产交的保费，本质上就是共同财产的「形态转化」——钱从银行户头挪到了保单里。<br><br>最高法《第八次全国法院民事商事审判工作会议（民事部分）纪要》第四条给了裁判口径：婚内以共同财产投保、<span class=\"highlight\">投保人和被保险人同为一方</span>的，离婚时投保人不愿继续投保，保险人退还的<span class=\"highlight\">保单现金价值按共同财产处理</span>；投保人选择继续投保的，<span class=\"highlight\">应当付另一方现金价值的一半</span>。<br><br>但要分清两种权益：带储蓄理财属性、有稳定现金价值的保单（年金、增额寿、分红险）<span class=\"highlight\">可以分</span>；人身依附强、以生命健康为标的的保障<span class=\"highlight\">归被保险人个人</span>，不在分割范围内。还有——离婚了保单还有效吗？<span class=\"highlight\">有效</span>。保险法解释（三）第 4 条：合同订立后投保人丧失保险利益（比如离了婚），当事人主张合同无效的，法院<span class=\"highlight\">不支持</span>。保险利益只要求在「投保那一刻」有，往后关系变了不影响效力。<br><br>保险这一头还有个隐藏坑：《保险法》第 42 条，<span class=\"highlight\">没指定受益人、或受益人指定不明无法确定的，身故保险金作为遗产</span>；而解释（三）第 9 条第（三）项——受益人<span class=\"highlight\">同时写了姓名和身份关系，出险时身份关系变了（比如离婚），认定为「未指定受益人」</span>，钱就掉进遗产池，要按继承分、还要先还债。",
    law_points,
)
html = html.replace(
    "甘肃宁县法院案：小王和小李婚后互为投保人、被保险人，2023 年离婚时保单没处理。后来小王退保领走自己那份现金价值 11918 元，小李领走 40800 元——差距太大。法院按第 1062 条认定婚内保费是共同财产，离婚后各自续交的部分属个人，判<span class=\"highlight\">小李返还小王多领的 19121 元</span>。<br><br>山东临清法院案：潘某婚内买了年金险（万能型），年交 1 万、交 5 年。离婚时保单价值表显示 2022 年年度末现金价值 12758 元，法院判潘某<span class=\"highlight\">付对方婚内缴费对应现金价值的 50%，即 6379 元</span>——注意，分的是 12758 不是 5 万保费。<br><br>上海陈某案（二审维持）：法院判<span class=\"highlight\">变更投保人、协助变更受益人，并就现金价值、红利、生存金补偿 19 万余元</span>——这是「不退保、继续持有、折价补偿」的典型处理。<br><br>再看最新的：2026 年 12 月，库尔勒铁路运输法院提醒——受益人栏只写「配偶」「妻子」这种身份关系，<span class=\"highlight\">离婚后身份变了，出险时可能被认定为未指定受益人</span>，保险金按遗产处理。<br><br>反过来说，站在展业这一侧：正因为婚内保费会变成要分割的共同财产，<span class=\"highlight\">「谁投保、钱从哪来、受益人写谁」在保单生效那一刻就该想清楚</span>，而不是等离婚打官司才复盘。",
    practice,
)
html = html.replace(
    "① <span class=\"highlight\">别把「已交保费」当成分割基数</span>——法院认的是离婚时点的现金价值，保费只用来还原资金来源、举证。退保还有折损，早退早亏，这是常识但要跟客户讲透。<br><br>② <span class=\"highlight\">婚内缴费 vs 个人缴费要切开</span>——婚前趸交、离婚后继续交的部分一般归个人，只有婚内以共同财产缴费对应的那段现金价值才拿来分。混着算，客户第一反应就是「凭什么分我一半」。<br><br>③ <span class=\"highlight\">给孩子买的保单原则上不分</span>——婚内一方为子女投保，通常视为夫妻合意对子女的赠与，不作为共同财产分割（除非双方都同意退保再分现金价值）。这一条最容易被忽略。<br><br>④ <span class=\"highlight\">受益人别只写身份关系</span>——「配偶」「妻子」在离婚后身份一变就可能失效（解释三第 9 条第（三）项）。想让特定的人拿到钱，就<span class=\"highlight\">写明姓名＋身份证号，不加身份限制</span>；离婚了更要及时办受益人变更。<br><br>⑤ <span class=\"highlight\">第 42 条只解决「保险金算不算遗产」</span>——它管的是身故保险金归属，投保人自身欠债时现金价值能不能被执行是另一套规则，别在一句话里混讲。<br><br>⑥ <span class=\"highlight\">这是实务口径，不是僵化公式</span>——各地对分割方式（退保分 / 折价补偿 / 变更投保人）取舍不一，且个案看资金来源和举证。话术上讲清原理和边界，别给客户拍胸脯打包票。",
    risk,
)
html = html.replace(
    "离婚分保单，记住三句话：<span class=\"highlight\">分的是现金价值不是保费；保单继续有效、离婚不让它失效；受益人写身份关系，离婚后就可能「作废」</span>。<br><br>法律给的三条路——<span class=\"highlight\">退保分现价、一方折价补偿另一方、变更投保人继续持有</span>——具体走哪条，看资金来源和意愿。但对展业来说，重点不在「怎么分」，而在<span class=\"highlight\">「投保那一刻就把投保人、受益人、资金来源安排清楚」</span>：一张结构清楚的保单，是婚姻变故里少数不会被撕扯的资产。",
    summary_html,
)

# 校验：旧内容已全部替换
assert "离婚了，这张保单归谁" not in html, "topic 未替换"
assert "甘肃宁县法院案" not in html, "practice 未替换"
assert "第38条全文就一句话" in html, "law_points 未写入"

with io.open(os.path.join(BASE, "fs_" + DATE + ".html"), "w", encoding="utf-8") as f:
    f.write(html)
shutil.copyfile(os.path.join(BASE, "fs_" + DATE + ".html"), os.path.join(BASE, "index.html"))
print("OK html written, len=", len(html))

# ---------- 2. data.json 追加 ----------
data_path = os.path.join(BASE, "data.json")
with io.open(data_path, encoding="utf-8") as f:
    data = json.load(f)
assert data[-1]["date"] != DATE, "今日已存在，拒绝重复追加"
data_summary = (
    "《保险法》第38条：保险人对人寿保险的保险费不得用诉讼方式要求投保人支付——续期保费禁诉，"
    "但欠费后果是效力中止→复效→两年解约退现价。济南中支诉郗玉玲案法院驳回保险公司索要第6期保费5860元。"
    "第36条宽限期是催告起30日/约定期限60日并列，非催告后60日；只管寿险，财险/健康险/意外险可诉；首期保费能否适用有争议。"
    "展业：不逼交≠不用交，讲透代价促早规划。"
)
assert '"' not in data_summary, "summary 含 ASCII 双引号"
data.append({"date": DATE, "topic": topic, "summary": data_summary, "file": "fs_" + DATE + ".html"})
with io.open(data_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("OK data.json appended, total=", len(data))

# ---------- 3. content_bank.json 回填 ----------
bank_path = os.path.join(BASE, "content_bank.json")
with io.open(bank_path, encoding="utf-8") as f:
    bank = json.load(f)
assert not any(x["topic"] == topic for x in bank), "content_bank 已存在该话题"
bank.append({
    "topic": topic,
    "law_points": law_points,
    "practice_scene": practice,
    "risk_alert": risk,
    "summary": data_summary,
})
with io.open(bank_path, "w", encoding="utf-8") as f:
    json.dump(bank, f, ensure_ascii=False, indent=2)
print("OK content_bank.json appended, total=", len(bank))

# -*- coding: utf-8 -*-
"""生成 2026-12-15 法商卡片：宣告死亡下的保险金给付"""
import os, re, json, shutil

BASE = os.path.dirname(os.path.abspath(__file__))
TODAY = "2026-12-15"
TOPIC = "人失联多年，保单能赔吗？——宣告死亡下的人身险理赔，和民法典那几道时间关"

TPL = open(os.path.join(BASE, "fs_2026-12-14.html"), encoding="utf-8").read()

L1 = (
    "先讲个真事：一个人外出失联，几年杳无音讯，家里人想把他的东西理清楚、"
    "把该赔的保险金拿到手，第一道坎不是保险，是<span class=\"highlight\">法律上先得认定他「死亡」</span>。"
    "活着找不到，又不能一直悬着，民法典给了两把钥匙——宣告失踪、宣告死亡。<br><br>"
    "第一把，宣告失踪：<span class=\"highlight\">《民法典》第40条</span>，下落不明满<span class=\"highlight\">二年</span>，"
    "利害关系人可以申请宣告失踪。它主要解决「财产谁来管」——<span class=\"highlight\">第42条</span>由配偶、成年子女、父母等代管，"
    "第43条代管人还得用这笔财产替失踪人交税、还债。注意：<span class=\"highlight\">宣告失踪不等于死亡，也不消灭婚姻关系</span>。<br><br>"
    "第二把，宣告死亡：<span class=\"highlight\">《民法典》第46条</span>——一般下落不明满<span class=\"highlight\">四年</span>；"
    "<span class=\"highlight\">因意外事件下落不明满二年</span>；意外事件下落不明、经有关机关证明不可能生存的，<span class=\"highlight\">不受二年限制，可以直接申请</span>。"
    "满足宣告死亡条件的，<span class=\"highlight\">第47条</span>规定：哪怕有人申请失踪、有人申请死亡，法院也应当宣告死亡。"
    "死亡日期怎么定？<span class=\"highlight\">第48条</span>：判决作出之日视为死亡日期；意外事件下落不明的，<span class=\"highlight\">意外事件发生之日</span>视为死亡日期。<br><br>"
    "还有几条连带的：<span class=\"highlight\">第51条</span>，婚姻关系自死亡宣告之日起消除，撤销死亡宣告后自行恢复——"
    "但配偶再婚、或书面声明不愿恢复的除外；<span class=\"highlight\">第53条</span>，人若重新出现，撤销死亡宣告后有权请求返还财产，"
    "无法返还的适当补偿，隐瞒真实情况害人被宣告死亡的，还得赔损失。"
)

L2 = (
    "看两个真实案子，都是法院官网登的。<br><br>"
    "<span class=\"highlight\">案例一（四川荣县法院，2026年）</span>：刘某2022年3月外出失联，亲友多方寻找、有关方面也查不到活动轨迹。"
    "2026年父母申请宣告失踪，法院发出寻找公告、三个月届满仍无音讯，依法判决宣告失踪，并指定父亲为财产代管人。"
    "这个案子说明：<span class=\"highlight\">失联满二年＋公告三个月</span>，走的是宣告失踪这条路，管的是财产代管。<br><br>"
    "<span class=\"highlight\">案例二（意外事件，法条口径）</span>：一个人因意外下落不明，家属等不及四年——"
    "只要满二年，或有关机关证明不可能生存，就能直接申请宣告死亡；死亡日期按<span class=\"highlight\">意外发生那天</span>算，"
    "不是判决那天。这一条对保险理赔特别关键，下面讲。<br><br>"
    "那保险到底赔不赔？<span class=\"highlight\">《保险法解释（三）》第24条</span>讲得很直白："
    "以死亡为给付保险金条件的合同，被保险人被宣告死亡后，当事人要求按合同给付保险金的，<span class=\"highlight\">法院应予支持</span>；"
    "就算宣告死亡那天已经出了保险期间，只要有证据证明<span class=\"highlight\">下落不明那天在保险期内</span>，照样要赔。"
    "换句话说：<span class=\"highlight\">意外险保单到期后才判宣告死亡，只要人是在保单有效期内失踪的，身故金就得赔</span>。"
    "展业上怎么接？客户听到「人找不到了」，最怕的是「保险是不是白买了、钱拿不到」。你就把这句话递过去："
    "<span class=\"highlight\">法律给了明确答案——宣告死亡也能理赔，认的是下落不明的时间点，不是判决时间</span>。"
    "顺势提一句：理赔时要留好报案记录、寻找公告、公安机关或有关机关的证明，这些是锁定「下落不明之日」的关键材料。"
)

L3 = (
    "① <span class=\"highlight\">宣告失踪不是宣告死亡的前置程序</span>——别跟客户说「先宣告失踪、满几年才能宣告死亡」。"
    "符合第46条条件的，可以直接申请宣告死亡，第47条还支持「有人申请失踪、有人申请死亡时，宣告死亡」。<br><br>"
    "② <span class=\"highlight\">时间与公告期别记串</span>：宣告失踪=下落不明满2年＋公告3个月；宣告死亡=一般满4年或意外满2年＋公告1年；"
    "意外且有机关证明不可能生存的，公告3个月。程序在<span class=\"highlight\">《民事诉讼法》第190—193条</span>（现行条号，不是网传的旧185条）。"
    "各别环节个案有差异，别给客户报死数字。<br><br>"
    "③ <span class=\"highlight\">宣告死亡 ≠ 真的死亡，期间的行为照样有效</span>——<span class=\"highlight\">第49条</span>：被宣告死亡但人还活着的，"
    "他在被宣告死亡期间实施的民事法律行为依然有效。人回来后婚姻关系、财产都有回复规则（第51、53条），"
    "但配偶已再婚的不能自动复婚。<br><br>"
    "④ <span class=\"highlight\">保险对照别讲满</span>：宣告死亡后理赔，=<span class=\"highlight\">保险法解释（三）第24条</span>给的明确支持；"
    "但拿到钱之后，若没有指定受益人、或受益人先死/丧失放弃受益权，按<span class=\"highlight\">保险法第42条</span>这笔身故金作为遗产处理，"
    "要按民法典继承编分——指定受益人写清姓名和份额，才不进遗产、不参与分割。<br><br>"
    "⑤ <span class=\"highlight\">宣告死亡被撤销、保险金已给付怎么办，法律没有明文</span>——实践多按不当得利或合同约定处理，"
    "各地口径不一。这是个开放问题，只讲「有争议、看合同」，别当成确定规则说出去。"
)

SUMMARY = (
    "一句话记住：<span class=\"highlight\">人失联多年，保单照样能赔——认定死亡靠宣告死亡，理赔靠保险法解释（三）第24条</span>。"
    "民法典第40条宣告失踪（满2年，管财产代管）、<span class=\"highlight\">第46条宣告死亡（一般4年/意外2年，有机关证明不可能生存的不受2年限制）</span>、"
    "第48条定死亡日期、第51条婚姻消除与恢复、第53条返还财产。<br><br>"
    "最能打展业的一句话：<span class=\"highlight\">宣告死亡那天就算出了保险期，只要下落不明之日在保期内，身故金也要赔</span>（解释三第24条第2款）——"
    "客户怕「保险白买」，你给的是法律给的确定答案。但别讲满：钱到手后按不按遗产分，看受益人有没有写清姓名份额（保险法第42条）；"
    "宣告死亡被撤销后已赔的钱怎么处理，法律无明文、有争议。<span class=\"highlight\">讲清边界，才显专业</span>。"
)

html = TPL
html = html.replace("<title>法商小知识 - 2026-12-14</title>", "<title>法商小知识 - " + TODAY + "</title>")
# 替换 topic
html = re.sub(r'(<div class="topic">).*?(</div>)', lambda m: m.group(1) + TOPIC + m.group(2), html, count=1, flags=re.S)
# 替换三个 section-content 与 summary-content（按顺序）
secs = [L1, L2, L3]
it = iter(secs)
html = re.sub(r'(<div class="section-content">).*?(</div>)', lambda m: m.group(1) + next(it) + m.group(2), html, flags=re.S)
html = re.sub(r'(<div class="summary-content">).*?(</div>)', lambda m: m.group(1) + SUMMARY + m.group(2), html, count=1, flags=re.S)

out = os.path.join(BASE, "fs_" + TODAY + ".html")
open(out, "w", encoding="utf-8").write(html)

# ---------- 自检 ----------
def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)

assert "<title>法商小知识 - " + TODAY + "</title>" in html, "title 未替换"
assert TOPIC in html, "topic 未写入"
assert strip_tags(L1).find('"') == -1 and strip_tags(SUMMARY).find('"') == -1, "正文/摘要含ASCII双引号"
assert '"' not in TOPIC, "topic 含ASCII双引号"
assert html.count('class="section-content"') == 3, "section 数量不对"
assert "2026-12-14" not in html, "残留旧日期"

# 更新 data.json
data = json.load(open(os.path.join(BASE, "data.json"), encoding="utf-8"))
assert data[-1]["date"] != TODAY, "今日已存在，防重复"
summary_plain = (
    "一句话记住：人失联多年，保单照样能赔——认定死亡靠宣告死亡，理赔靠保险法解释（三）第24条。"
    "民法典第40条宣告失踪（满2年，管财产代管）、第46条宣告死亡（一般4年/意外2年，有机关证明不可能生存的不受2年限制）、"
    "第48条定死亡日期、第51条婚姻消除与恢复、第53条返还财产。"
    "最能打展业的一句话：宣告死亡那天就算出了保险期，只要下落不明之日在保期内，身故金也要赔（解释三第24条第2款）——"
    "客户怕「保险白买」，你给的是法律给的确定答案。但别讲满：钱到手后按不按遗产分，看受益人有没有写清姓名份额（保险法第42条）；"
    "宣告死亡被撤销后已赔的钱怎么处理，法律无明文、有争议。讲清边界，才显专业。"
)
assert '"' not in summary_plain, "data summary 含ASCII双引号"
data.append({
    "date": TODAY,
    "topic": TOPIC,
    "summary": summary_plain,
    "file": "fs_" + TODAY + ".html",
})
json.dump(data, open(os.path.join(BASE, "data.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# index.html = 当日卡片逐字节复制
shutil.copyfile(out, os.path.join(BASE, "index.html"))

# 回填 content_bank
bank = json.load(open(os.path.join(BASE, "content_bank.json"), encoding="utf-8"))
bank.append({
    "topic": TOPIC,
    "date": TODAY,
    "law_points": strip_tags(L1),
    "practice_scene": strip_tags(L2),
    "risk_alert": strip_tags(L3),
    "summary": summary_plain,
})
json.dump(bank, open(os.path.join(BASE, "content_bank.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# 复读校验
d2 = json.load(open(os.path.join(BASE, "data.json"), encoding="utf-8"))
assert d2[-1]["date"] == TODAY, "data 末条日期不对"
assert sum(1 for x in d2 if x["date"] == TODAY) == 1, "今日重复"
assert open(os.path.join(BASE, "index.html"), encoding="utf-8").read() == html, "index 与当日卡片不一致"

print("OK 生成成功")
print("data 条数:", len(d2), "末条:", d2[-1]["date"])
print("content_bank 条数:", len(bank))
print("卡片字节:", os.path.getsize(out))
print("section-content:", html.count('class="section-content"'), "div开:", html.count("<div"), "div闭:", html.count("</div>"))

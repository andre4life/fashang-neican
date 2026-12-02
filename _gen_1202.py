#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-02 法商卡片 + 维护 data.json + 覆盖 index.html + content_bank 回填"""
import json, os, shutil

D = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-02"
TOPIC = "孤身一人走了，房子存款归谁？——民法典第 1160 条「无人继承遗产归国家」，和一张保单为什么能绕开它"

LAW = '''《民法典》第 1160 条：「<span class="highlight">无人继承又无人受遗赠的遗产，归国家所有，用于公益事业</span>；死者生前是集体所有制组织成员的，归所在集体所有制组织所有。」<br><br>谁来判断「没人继承」？第 1145 条给了四层顺位：①遗嘱执行人 → ②继承人推选 → ③继承人共同担任 → ④<span class="highlight">没有继承人或者继承人均放弃继承的，由被继承人生前住所地的民政部门或者村民委员会担任</span>。对遗产管理人的确定有争议，第 1146 条允许利害关系人申请法院指定；第 1147 条列了六项职责——清理遗产制作清单、报告情况、防止毁损灭失、处理债权债务、按遗嘱或法律分割遗产等。<br><br>所以「归国家」不是人一走就充公：民政部门接手后，要先公告查找继承人、排查债权债务，走「<span class="highlight">认定财产无主</span>」特别程序由法院发布为期一年的认领公告；公告期满仍无人主张，才由法院判决收归国有、用于公益事业。<br><br>而且先还债、后归国家。第 1159 条：分割遗产应当清偿被继承人依法应缴的税款和债务；第 1161 条：继承人以所得遗产实际价值为限清偿。<span class="highlight">资不抵债时，国家接管的可能只是一个负数</span>。<br><br>保险这一头，是另一套规则。《保险法》第 42 条：被保险人死亡后有三种情形，<span class="highlight">保险金作为遗产</span>——①没有指定受益人，或者受益人指定不明无法确定的；②受益人先于被保险人死亡，没有其他受益人的；③受益人依法丧失受益权或者放弃受益权，没有其他受益人的。受益人与被保险人在同一事件中死亡、不能确定先后顺序的，<span class="highlight">推定受益人死亡在先</span>。<br><br>⚠️ 版本提示：第 42 条原文写的是「依照《中华人民共和国继承法》的规定」，继承法已随民法典施行废止，现在由<span class="highlight">民法典继承编</span>承继，引用时要说清这一点。'''

SCENE = '''上海一位美籍华人刘老先生，1930 年生，1948 年赴美留学后入美籍，上世纪 80 年代捐 100 万以父亲名义创办上海「刘湖涵教育基金会」，还在故乡南浔设慈善教育基金、向湖州图书馆捐古籍。晚年回上海定居，2023 年初病逝。终身未婚、无子女、没留遗嘱，境内几家外资银行的<span class="highlight">几百万存款成了「无人认领」的遗产</span>。唯一关联人是垫付后事的堂侄孙，但他没有继承人身份，既查不了老人的全部财产，也找不到还钱的对象。<br><br>2025 年，上海浦东新区人民法院判决：由老人生前居住地、逝世地的区民政部门担任遗产管理人（依据第 1145 条）。律师说，接下来先公告排查债务、用遗产优先清偿，再启动「认定财产无主」程序——法院发布<span class="highlight">一年认领公告</span>，期满仍无人认领，就按第 1160 条收归国家所有、用于公益事业。<br><br>另一桩是上海徐汇区的葛老伯案：终身未婚无子女，堂弟主张照顾多年要求继承。法院酌情判堂弟分得部分存款，房产由民政部门任遗产管理人，经一年无主财产公示期和第三方评估后收归国有——这是<span class="highlight">上海首例由民政部门申请的无主财产收归国有案</span>。<br><br>同样是无儿无女、孤身一人，如果生前买了一份写明「女儿某某 100%」的人寿保险，结局完全不同：身故保险金<span class="highlight">不属于遗产</span>，直接给付受益人，既不进公告程序、不用来还被保险人的债，也不存在「归国家」。这张保单靠的不是运气，就是第 42 条的反面——<span class="highlight">指定了明确的受益人，保险金就不走遗产那条路</span>。'''

RISK = '''① <span class="highlight">「归国家」不等于「立刻充公」，程序很长</span>——遗产管理人 → 公告查找继承人 → 认定财产无主一年公告 → 判决收归国有，中间还可能要先清偿债务税款。跟客户讲这条，别渲染成「国家来抢钱」。<br><br>② <span class="highlight">受益人写「法定」，不是最保险的做法</span>——按《保险法解释（三）》第 9 条（2020 修正），受益人约定为「法定」或「法定继承人」的，<span class="highlight">以民法典规定的法定继承人为受益人</span>。看着像指定了，但孤身一人、没有法定继承人时，这条就悬空了。真正能确定绕开遗产程序的，是写<span class="highlight">具体姓名＋身份证号＋份额比例</span>。<br><br>③ <span class="highlight">第 42 条只管「保险金算不算遗产」，不管「保单会不会被执行」</span>——它解决的是身故保险金的归属；投保人自己欠债时，保单现金价值能不能被执行，是另一套规则，别混为一谈。<br><br>④ <span class="highlight">指定受益人不是逃债工具</span>——明知有债务还转移财产、规避执行，债权人可依第 538、539 条行使撤销权。保险法商讲的是提前、合法、清晰的安排，不是事后藏钱。<br><br>⑤ <span class="highlight">法条引用带上版本</span>——第 42 条原文写「继承法」，早已随民法典施行废止；讲的时候补一句「现由民法典继承编承继」，专业度就在这儿。'''

SUMMARY = '''孤身一人走了，房子存款不会「谁住谁要」，法律给的是一条完整链条：<span class="highlight">民政部门或村委会当遗产管理人 → 公告找人 → 认定财产无主 → 先还债 → 收归国有用于公益</span>。<br><br>但保险金是另一条道：<span class="highlight">只要明确指定了受益人，它就不是遗产</span>，直接给到人，不走继承、不用来还债、也不存在归国家。这就是「指定受益人」真正的意义——不是省一道手续，是换了一条完全不同的法律路径。而写「法定」看着省事，在孤身场景下恰恰最不保险。'''

html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>法商小知识 - {DATE}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ background: #0a0a0a; min-height: 100vh; display: flex; justify-content: center; align-items: center; padding: 20px; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; }}
        .card {{ width: 375px; background: linear-gradient(180deg, #1a1a1a 0%, #0d0d0d 100%); border-radius: 16px; overflow: hidden; box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.8); }}
        .header {{ background: linear-gradient(135deg, #2d2d2d 0%, #1a1a1a 100%); padding: 24px 20px; text-align: center; border-bottom: 1px solid rgba(255, 255, 255, 0.05); }}
        .tag {{ font-size: 10px; color: rgba(255, 255, 255, 0.4); letter-spacing: 2px; text-transform: uppercase; margin-bottom: 8px; }}
        .title {{ font-size: 32px; font-weight: 700; color: #ffffff; letter-spacing: 4px; margin-bottom: 4px; }}
        .subtitle {{ font-size: 12px; color: rgba(255, 255, 255, 0.5); letter-spacing: 1px; }}
        .content {{ padding: 24px 20px; }}
        .topic {{ font-size: 16px; font-weight: 600; color: #ffffff; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 2px solid rgba(255, 255, 255, 0.1); }}
        .section {{ margin-bottom: 20px; }}
        .section-title {{ font-size: 14px; font-weight: 600; color: #e8e8e8; margin-bottom: 8px; display: flex; align-items: center; }}
        .section-title::before {{ content: ""; width: 4px; height: 16px; background: linear-gradient(180deg, #c9a96e 0%, #8b7355 100%); margin-right: 10px; border-radius: 2px; }}
        .section-content {{ font-size: 13px; line-height: 1.8; color: rgba(255, 255, 255, 0.7); padding-left: 14px; }}
        .highlight {{ color: #c9a96e; font-weight: 500; }}
        .summary {{ background: rgba(201, 169, 110, 0.1); border-left: 3px solid #c9a96e; padding: 16px; margin-top: 24px; border-radius: 0 8px 8px 0; }}
        .summary-title {{ font-size: 12px; color: #c9a96e; font-weight: 600; margin-bottom: 8px; }}
        .summary-content {{ font-size: 13px; color: rgba(255, 255, 255, 0.8); line-height: 1.6; }}
        .archive-banner {{ display: flex; align-items: center; gap: 8px; background: rgba(201,169,110,0.15); border-left: 4px solid #c9a96e; padding: 10px 20px; margin: 0 20px; border-radius: 0 8px 8px 0; }}
        .archive-banner .ab-icon {{ font-size: 18px; }}
        .archive-banner .ab-text {{ font-size: 12px; color: #c9a96e; font-weight: 600; }}
        .archive-banner .ab-link {{ font-size: 12px; color: #c9a96e; font-weight: 700; text-decoration: underline; text-underline-offset: 3px; }}
        .archive-banner .ab-link:hover {{ color: #fff; }}
        .disclaimer {{ font-size: 9px; color: rgba(255, 255, 255, 0.3); padding: 12px 20px; line-height: 1.5; border-top: 1px solid rgba(255, 255, 255, 0.03); }}
        @media print {{ body {{ background: #0a0a0a; }} }}
    </style>
</head>
<body>
    <div class="card">
        <div class="header">
            <div class="tag">JUST INTERNAL INFORMATION</div>
            <div class="title">每日一条法商小知识</div>
        </div>
        <div class="content">
            <div class="archive-banner">
                <span class="ab-icon">📋</span>
                <span class="ab-text">往期回顾</span>
                <a class="ab-link" href="archive.html">点击查看全部历史 →</a>
            </div>
            <div class="topic">{TOPIC}</div>
            <div class="section">
                <div class="section-title">法条要点</div>
                <div class="section-content">{LAW}</div>
            </div>
            <div class="section">
                <div class="section-title">实务场景</div>
                <div class="section-content">{SCENE}</div>
            </div>
            <div class="section">
                <div class="section-title">风险提示</div>
                <div class="section-content">{RISK}</div>
            </div>
            <div class="summary">
                <div class="summary-title">核心要点</div>
                <div class="summary-content">{SUMMARY}</div>
            </div>
        </div>
        <div class="disclaimer">
            声明：本资讯内容仅供内部学习交流参考，不构成任何法律建议或投资建议。所涉观点或点评如非事实陈述，均为知识分享，不代表任何机构立场。任何决策请基于个人独立判断，并谨慎考虑自身实际情况。
            <br><br><a href="archive.html" style="color:rgba(255,255,255,0.2);text-decoration:none;font-size:10px;">历史回顾 →</a>
        </div>
    </div>
</body>
</html>'''

card = os.path.join(D, f"fs_{DATE}.html")
with open(card, "w", encoding="utf-8") as f:
    f.write(html)
print(f"✅ {os.path.basename(card)} 生成，{len(html)} 字符")

# index.html 始终最新
shutil.copyfile(card, os.path.join(D, "index.html"))
print("✅ index.html 已覆盖为今日卡片")

# data.json 追加
dp = os.path.join(D, "data.json")
data = json.load(open(dp, encoding="utf-8"))
summary = (
    "民法典第1160条：无人继承又无人受遗赠的遗产归国家所有、用于公益事业；集体成员归所在集体所有制组织。"
    "第1145条四层顺位确定遗产管理人，无继承人/均放弃时由生前住所地民政部门或村委会担任；第1146条法院指定，第1147条六项职责。"
    "程序不是立刻充公：公告找继承人→认定财产无主一年认领公告→判决收归国有；第1159/1161条先以遗产实际价值为限清偿税款债务。"
    "案例：上海浦东法院2025年判美籍华人刘老先生（1930年生、终身未婚无子女、2023病逝、几百万存款）由民政部门任遗产管理人，走完一年公告后按1160条收归国有；上海徐汇葛老伯案堂弟分得部分存款、房产收归国有（上海首例民政部门申请的无主财产收归国有案）；浦东2022方先生买房未过户、原房主一家离世无继承人，指定民政局任管理人协助过户。"
    "保险衔接：保险法第42条三种情形（没指定受益人或指定不明/受益人先死无其他/受益人丧失放弃受益权无其他）保险金作为遗产，同事件死亡推定受益人先死；原文写「依照继承法」须注明现由民法典继承编承继。"
    "关键辨析：按保险法解释三第9条（2020修正），受益人写「法定」或「法定继承人」=以民法典规定的法定继承人为受益人，不能简单等同「没指定受益人」；但孤身无继承人时这条悬空，最稳妥写具体姓名+身份证号+份额。"
    "边界：第42条只解决保险金算不算遗产，不解决投保人负债时保单现金价值被执行；指定受益人非逃债工具（第538/539条撤销权）"
)
assert '"' not in summary, "summary 含 ASCII 双引号！"
rec = {"date": DATE, "topic": TOPIC, "summary": summary, "file": f"fs_{DATE}.html"}
data.append(rec)
with open(dp, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"✅ data.json 追加至 {len(data)} 条")

# content_bank 回填
bp = os.path.join(D, "content_bank.json")
bank = json.load(open(bp, encoding="utf-8"))
bank.append({
    "topic": TOPIC,
    "law_points": (
        "《民法典》第1160条：无人继承又无人受遗赠的遗产，归国家所有，用于公益事业；死者生前是集体所有制组织成员的，归所在集体所有制组织所有。"
        "第1145条四层顺位（遗嘱执行人→继承人推选→继承人共同担任→无继承人/均放弃时民政部门或村委会），第1146条法院指定，第1147条六项职责。"
        "第1159/1161条先清偿税款债务（以遗产实际价值为限）。程序：公告找人→认定财产无主一年认领公告→判决收归国有。"
        "《保险法》第42条三种情形保险金作为遗产（没指定/指定不明、受益人先死无其他、丧失或放弃受益权无其他），同事件死亡推定受益人先死；原文「继承法」须注明现由民法典继承编承继。"
        "《保险法解释三》第9条（2020修正）：受益人写「法定」或「法定继承人」=以民法典规定的法定继承人为受益人，不能简单等同没指定。"
    )
})
with open(bp, "w", encoding="utf-8") as f:
    json.dump(bank, f, ensure_ascii=False, indent=2)
print(f"✅ content_bank.json 回填至 {len(bank)} 条")

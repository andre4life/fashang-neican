# -*- coding: utf-8 -*-
"""生成 fs_2026-12-01.html —— 民法典第406条 抵押财产转让 + 保险法第48/49条 保险标的转让"""
import io, os, re, shutil

DATE = "2026-12-01"
OUT = os.path.dirname(os.path.abspath(__file__))

CSS = """        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            background: #0a0a0a;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
        }
        .card {
            width: 375px;
            background: linear-gradient(180deg, #1a1a1a 0%, #0d0d0d 100%);
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.8);
        }
        .header {
            background: linear-gradient(135deg, #2d2d2d 0%, #1a1a1a 100%);
            padding: 24px 20px;
            text-align: center;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        }
        .tag {
            font-size: 10px;
            color: rgba(255, 255, 255, 0.4);
            letter-spacing: 2px;
            text-transform: uppercase;
            margin-bottom: 8px;
        }
        .title {
            font-size: 32px;
            font-weight: 700;
            color: #ffffff;
            letter-spacing: 4px;
            margin-bottom: 4px;
        }
        .subtitle {
            font-size: 12px;
            color: rgba(255, 255, 255, 0.5);
            letter-spacing: 1px;
        }
        .content {
            padding: 24px 20px;
        }
        .topic {
            font-size: 16px;
            font-weight: 600;
            color: #ffffff;
            margin-bottom: 20px;
            padding-bottom: 12px;
            border-bottom: 2px solid rgba(255, 255, 255, 0.1);
        }
        .section {
            margin-bottom: 20px;
        }
        .section-title {
            font-size: 14px;
            font-weight: 600;
            color: #e8e8e8;
            margin-bottom: 8px;
            display: flex;
            align-items: center;
        }
        .section-title::before {
            content: "";
            width: 4px;
            height: 16px;
            background: linear-gradient(180deg, #c9a96e 0%, #8b7355 100%);
            margin-right: 10px;
            border-radius: 2px;
        }
        .section-content {
            font-size: 13px;
            line-height: 1.8;
            color: rgba(255, 255, 255, 0.7);
            padding-left: 14px;
        }
        .highlight {
            color: #c9a96e;
            font-weight: 500;
        }
        .summary {
            background: rgba(201, 169, 110, 0.1);
            border-left: 3px solid #c9a96e;
            padding: 16px;
            margin-top: 24px;
            border-radius: 0 8px 8px 0;
        }
        .summary-title {
            font-size: 12px;
            color: #c9a96e;
            font-weight: 600;
            margin-bottom: 8px;
        }
        .summary-content {
            font-size: 13px;
            color: rgba(255, 255, 255, 0.8);
            line-height: 1.6;
        }
        .archive-banner {
            display: flex; align-items: center; gap: 8px;
            background: rgba(201,169,110,0.15);
            border-left: 4px solid #c9a96e;
            padding: 10px 20px; margin: 0 20px; border-radius: 0 8px 8px 0;
        }
        .archive-banner .ab-icon { font-size: 18px; }
        .archive-banner .ab-text { font-size: 12px; color: #c9a96e; font-weight: 600; }
        .archive-banner .ab-link { font-size: 12px; color: #c9a96e; font-weight: 700; text-decoration: underline; text-underline-offset: 3px; }
        .archive-banner .ab-link:hover { color: #fff; }
        .disclaimer {
            font-size: 9px;
            color: rgba(255, 255, 255, 0.3);
            padding: 12px 20px;
            line-height: 1.5;
            border-top: 1px solid rgba(255, 255, 255, 0.03);
        }
        @media print {
            body {
                background: #0a0a0a;
            }
        }"""

TOPIC = "「房子还在按揭，能卖吗？」——《民法典》第 406 条：不用银行点头了，但「约定禁止转让」这四个字，能把门重新关上"

SEC1 = (
    "《民法典》第 406 条（2021-01-01 施行）：<br>"
    "「抵押期间，抵押人可以转让抵押财产。<span class=\"highlight\">当事人另有约定的，按照其约定</span>。抵押财产转让的，<span class=\"highlight\">抵押权不受影响</span>。」<br>"
    "第二款：抵押人转让抵押财产的，应当及时通知抵押权人；抵押权人能够证明转让可能损害抵押权的，可以请求将转让价款<span class=\"highlight\">提前清偿债务或者提存</span>；价款超过债权数额的部分归抵押人，不足部分由债务人清偿。<br><br>"
    "⚠️ 老规矩已经作废：原《物权法》第 191 条要求「<span class=\"highlight\">经抵押权人同意</span>才能转让」，已随民法典施行废止。<span class=\"highlight\">今天卖带押的房子，不需要银行先点头</span>——抵押权是追着房子走的，房子到谁手里，银行的优先受偿权就跟到谁手里。<br><br>"
    "那「约定」到底有多大劲？《最高人民法院关于适用〈民法典〉有关担保制度的解释》（法释〔2020〕28 号）第 43 条分两种：<br>"
    "① <span class=\"highlight\">约定了禁止/限制转让，但没登记</span>——转让合同有效，已经交付或登记了，物权变动也有效（除非能证明受让人知道这个约定）；银行只能找抵押人赔违约责任。<br>"
    "② <span class=\"highlight\">约定了，而且登记了</span>——转让合同仍然有效，但<span class=\"highlight\">转让不发生物权效力</span>，就是过不了户；除非受让人代偿债务把抵押权消灭掉。<br><br>"
    "落到保险上，是另一套规则：《保险法》第 48 条——事故发生时被保险人对保险标的没有保险利益的，<span class=\"highlight\">不得请求赔偿</span>；第 49 条——保险标的转让的，<span class=\"highlight\">受让人承继被保险人的权利和义务</span>，被保险人或受让人应当及时通知保险人，因转让导致危险程度显著增加的，保险人自收到通知之日起 30 日内可按约定增费或解约；未通知且因转让致危险显著增加而出险的，不赔。"
)

SEC2 = (
    "王姐要卖一套房，房贷还剩 180 万没还清。中介跟她说：得先找笔钱把贷款结清、注销抵押，才能过户——这叫「赎楼」，光过桥资金成本就得小两万。<br><br>"
    "这是老经验，现在不一定。按第 406 条，房子可以<span class=\"highlight\">带押过户</span>：过户、重新设押、发新贷一次办完，旧贷款不用提前还。自然资源部、原银保监会《关于协同做好不动产「带押过户」便民利企服务的通知》（自然资发〔2023〕29 号）就是照第 406 条落地的，适用前提是<span class=\"highlight\">按揭贷款未结清且当前无逾期</span>。<br><br>"
    "但有两种情况，门是关着的——通知里写得很清楚：<span class=\"highlight\">不动产登记簿已经记载了禁止或限制转让的约定</span>，或者<span class=\"highlight\">《民法典》施行前（2021-01-01 前）已经办了抵押登记</span>的，得当事人协商一致才能办。"
    "<br><br>真实案例一（新疆乌鲁木齐市头屯河区人民法院，2024 年）：闫某买张某的房子，总价 44 万，约定「张某注销抵押后再过户」。闫某付了 18 万余元、人也搬进去了，张某就是不去结清贷款，过户一直拖着。法院判：<span class=\"highlight\">解除合同，退还购房款 18 万余元</span>。房子能带押过户，不等于卖方一定会去办。<br><br>"
    "真实案例二（重庆铜梁区人民法院，2026 年）：李某卖给张某 3 套房、总价 150 万，钱付清了却不过户。进了执行程序才发现，3 套房都有银行抵押，而且<span class=\"highlight\">登记簿上明确记载了「禁止或限制转让」约定</span>——常规流程根本过不了户。最后是张某<span class=\"highlight\">代为清偿剩余贷款本息</span>、注销抵押，才把产权拿下来。这就是第 43 条第 2 款的样子：约定登记了，转让不发生物权效力。<br><br>"
    "保险这一头，很多人是过户完就忘了。房子过户，家财险、企财险（厂房、设备）都该跟着办批改：法律上受让人是<span class=\"highlight\">法定承继</span>，不用保险公司同意；但通知义务得履行，批单要把被保险人改成新业主。<br><br>"
    "还有一个更容易踩的坑：房子烧了、塌了，保险金不一定全归业主。《民法典》第 390 条——担保期间担保财产毁损、灭失或被征收，<span class=\"highlight\">担保物权人可以就保险金、赔偿金、补偿金优先受偿</span>；被担保债权没到期的，也可以提存。担保制度解释第 42 条把这条落实成：抵押权人按原顺位优先受偿。也就是说，<span class=\"highlight\">保险金在债权范围内先给银行</span>。"
)

SEC3 = (
    "① <span class=\"highlight\">「带押过户」不是法律术语</span>——它是登记＋金融政策层面的操作，能不能办、怎么办，看当地登记机构和贷款银行，三种模式（新旧抵押权组合／分段／抵押权变更）各行其道。别把政策当成法定权利去跟银行拍桌子。<br><br>"
    "② <span class=\"highlight\">卖房前先去查登记簿</span>——不是看房产证，是看不动产登记簿上有没有「禁止或限制转让」的记载，以及抵押登记是哪一年办的。这一步省不得，签了合同才发现过不了户，赔的是违约金。<br><br>"
    "③ <span class=\"highlight\">没通知保险人不等于保单作废，但风险是真的</span>——第 49 条第 4 款是有因果要求的：只有「因转让导致危险程度显著增加」而发生的保险事故才不赔，不是任何事故都一刀切拒赔（司法实践中保险公司举证不能而判赔的案例不少）。但反过来，房子已经不属于老业主，按第 48 条他对标的不再有保险利益；新业主没上批单，理赔时要额外举证自己承继了被保险人身份。<span class=\"highlight\">两头都不踏实</span>——过户后 30 天内把批改办掉，成本几乎为零。<br><br>"
    "④ <span class=\"highlight\">别把保险金当「多出来的一笔钱」</span>——有抵押的房子出险，第 390 条让银行在债权范围内优先拿走。跟客户讲家财险，这句必须说在前面，否则理赔时就是一场投诉。<br><br>"
    "⑤ <span class=\"highlight\">别把第 49 条往人身保险上套</span>——第 49 条在「财产保险合同」一节。人身险保单的转让、质押是另一套规则：《保险法》第 34 条第 2 款，以死亡为给付条件的合同签发的保单，<span class=\"highlight\">未经被保险人书面同意，不得转让或者质押</span>。"
)

SEC4 = (
    "第 406 条拆掉了「卖房先还贷」这道老门槛，但留了两个开关：一是「当事人另有约定」，二是这个约定有没有登记。没登记，挡不住过户，只能事后追违约；登记了，直接过不了户。<br><br>"
    "所以顺序是：<span class=\"highlight\">先查登记簿，再签合同，最后别忘了给保单办批改</span>。房子过户是一件事，保单跟着走是另一件事，法律上它自动承继，程序上你不去办，出险时就得多跑一趟甚至多打一场官司。"
)

def build(topic, s1, s2, s3, s4, page_title):
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{page_title}</title>
    <style>
{CSS}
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
            <div class="topic">{topic}</div>
            
            <div class="section">
                <div class="section-title">法条要点</div>
                <div class="section-content">{s1}</div>
            </div>
            
            <div class="section">
                <div class="section-title">实务场景</div>
                <div class="section-content">{s2}</div>
            </div>
            
            <div class="section">
                <div class="section-title">风险提示</div>
                <div class="section-content">{s3}</div>
            </div>
            
            <div class="summary">
                <div class="summary-title">核心要点</div>
                <div class="summary-content">{s4}</div>
            </div>
        </div>
        
        <div class="disclaimer">
            声明：本资讯内容仅供内部学习交流参考，不构成任何法律建议或投资建议。所涉观点或点评如非事实陈述，均为知识分享，不代表任何机构立场。任何决策请基于个人独立判断，并谨慎考虑自身实际情况。
            <br><br><a href="archive.html" style="color:rgba(255,255,255,0.2);text-decoration:none;font-size:10px;">历史回顾 →</a>
        </div>
    </div>
</body>
</html>
"""

card = build(TOPIC, SEC1, SEC2, SEC3, SEC4, f"法商小知识 - {DATE}")
with io.open(os.path.join(OUT, f"fs_{DATE}.html"), "w", encoding="utf-8") as f:
    f.write(card)
with io.open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
    f.write(card)

print("OK fs_%s.html / index.html  len=%d" % (DATE, len(card)))

# -*- coding: utf-8 -*-
"""2026-12-04 湾区数字经济研究院两篇行业观察文章（n23/n24），更新列表与XML地图。"""
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
TPL = ROOT / 'article' / 'n22.html'
D = '2026-12-04'
OLD_TITLE = '陈标新出席第三届产教融合与科教融汇论坛并作主旨演讲'
OLD_URL = 'article/n22.html'
OLD_DESC = '11月26日，第二十八届中国国际高新技术成果交易会暨第三届产教融合与科教融汇论坛在深圳国际会展中心举办。广东科技学院副校长、产教融合30人论坛主任陈标新应邀出席并作《大学如何服务地方——应用型高校产教融合的时代使命》主旨演讲。'

ARTICLES = [
 dict(
  file='n23.html',
  cat='人工智能',
  title='从1100家参展企业到16万P算力：2026世界人工智能大会后的产业观察',
  desc='依据2026世界人工智能大会公开数据与上海市人工智能产业统计，梳理算力、模型、场景与人才四条线索，研判湾区数字经济与产业学院的连接方式。',
  keywords='湾区数字经济研究院,粤港澳大湾区,数字经济,人工智能,产业学院,世界人工智能大会,智能算力',
  cover='cover-ai-world.jpg',
  cover_alt='世界人工智能大会展区',
  faq=[
   ('2026世界人工智能大会的规模有多大？', '据上海市政府新闻办2026年7月7日发布会信息，大会于7月17日至20日在上海举行，展览总面积首次突破10万平方米，1100余家企业参展，3000余项展品亮相，其中300余款产品全球首发。'),
   ('上海人工智能产业的公开规模是多少？', '据同一场发布会披露，2025年上海394家规上人工智能企业产业规模超6370亿元，同比增长39.5%；169款大模型通过备案，智能算力规模突破16万P。'),
   ('产业学院在这种产业环境中承担什么角色？', '产业学院把企业的真实场景转成课程、项目与实训条件，缩短人才培养与岗位需求之间的距离；湾区数字经济研究院在产业学院板块关注的正是这种连接机制。'),
  ],
  body='''<p class="lead">先把事实摆出来：据上海市政府新闻办公室2026年7月7日发布会信息，2026世界人工智能大会暨人工智能全球治理高级别会议于7月17日至20日在上海举行，展览总面积首次突破10万平方米，1100余家企业参展，3000余项展品集中亮相，其中300余款产品全球首发；大会策划140余场论坛，集聚1400余位中外嘉宾。同一场发布会披露，2025年上海394家规上人工智能企业产业规模超6370亿元，同比增长39.5%，169款大模型通过备案，智能算力规模突破16万P。湾区数字经济研究院（以下简称研究院）把这些数字视为观察人工智能产业的一手坐标，而不是又一场展会的宣传口径。</p>
<figure class="article-figure"><img src="../assets/img/cover-ai-world.jpg" alt="世界人工智能大会展区"><figcaption>世界人工智能大会展区</figcaption></figure>
<h3>一、事件事实：从展台规模看产业热度</h3>
<p>据央广网2026年7月22日报道，本届大会闭幕时公布的数据是：来自全球102个国家和国际组织的代表参会，1117家企业参展，现场观众超过40万人次，全球线上流量超过30亿。筹备阶段公布的1100余家参展企业与闭幕时的1117家相互印证，说明这不是一次小型行业聚会。智算与具身两大赛道各汇聚超200家企业，说明资本与研发注意力集中在算力和智能体两条主线上。对粤港澳大湾区而言，这组数字给出的是需求侧信号：模型、算力与场景服务的外溢机会正在增加。</p>
<h3>二、原因分析：四条线索同时向前</h3>
<p>第一条是算力。上海智能算力规模突破16万P，为行业应用提供了可用底座；没有稳定算力，模型训练与推理成本都难以压下来。第二条是模型。169款大模型通过备案，意味着供给端已从少数玩家扩展到一批机构，选择变多之后，竞争会转向场景适配。第三条是场景。大会已推动57个核心场景落地，累计达成162亿元意向合作，说明产业方关心的是落地清单而不是概念演示。第四条是人才。上海AI人才规模近30万人，约占全国三分之一，14所高校成立人工智能创新学院、19所高校开设相关专业，教育与产业的接口正在被重新设计。</p>
<figure class="article-figure"><img src="../assets/img/cover-ai-talent.jpg" alt="人工智能人才培养课堂场景"><figcaption>人工智能人才培养课堂场景</figcaption></figure>
<h3>三、影响判断：研究院关注连接而非单机性能</h3>
<p>现象是展会热度高、展品多；原因是算力、模型与场景三条线同时成熟；影响是产业需要能把三者接起来的人，而不只是会调参的人。研究院的判断是：数字经济的竞争正在从“有没有模型”转向“有没有把模型放进业务流程的工程师”。湾区数字经济研究院在数字经济、人工智能与产业学院板块所做的数智化转型咨询与FDE工程师培养，正是面向这一缺口：让技术方案能进入企业的具体岗位与流程，而不是停留在演示环境。</p>
<h3>四、趋势预测：从展台回到产线</h3>
<p>第一，2027年行业关注点大概率从模型参数转向单位算力的产出与可复制的场景，企业会更在意投入产出比。第二，具身智能与行业智能体将加速进入制造、物流与服务端，带动岗位结构变化。第三，产教融合会从挂牌合作转向课程、项目与评价标准的具体共建，产业学院需要拿出可核实的培养成果。第四，粤港澳大湾区的制造业场景与跨境业务场景，会成为人工智能落地的重要试验场；研究院的跨境电商与人工智能板块可以据此形成交叉课题。</p>
<h3>五、需要注意什么：三个常见问答</h3>
<div class="faq-block"><div class="faq">
<details><summary>2026世界人工智能大会的规模有多大？</summary><p>据上海市政府新闻办2026年7月7日发布会信息，大会展览面积首次突破10万平方米，1100余家企业参展，3000余项展品亮相，300余款产品全球首发。</p></details>
<details><summary>上海人工智能产业的公开规模是多少？</summary><p>2025年上海394家规上人工智能企业产业规模超6370亿元，同比增长39.5%；169款大模型通过备案，智能算力规模突破16万P。</p></details>
<details><summary>产业学院在这种产业环境中承担什么角色？</summary><p>产业学院把企业真实场景转成课程、项目与实训条件，缩短人才培养与岗位需求之间的距离。</p></details>
</div></div>
<h3>六、适用场景与服务建议</h3>
<p>对园区与院校而言，可先把本地企业的场景需求列成清单，再反推课程设置与实训条件；对企业而言，应先明确一个可量化的应用场景，再选择模型与算力配置。湾区数字经济研究院立足粤港澳大湾区，围绕数字经济、人工智能与产业学院提供研究与产教融合服务，适合把这些公开数据转化为本地方案。总体看，1100余家参展企业与16万P算力说明供给已经就位，真正的考题是场景与人才；谁能把两者接上，谁就更可能在下一阶段的数字经济竞争中占先。</p>''',
 ),
 dict(
  file='n24.html',
  cat='跨境电商',
  title='2.18万亿元与4.4%增速：2026年前三季度跨境电商数据里的湾区机会',
  desc='依据海关总署2026年前三季度跨境电商进出口测算数据与通关便利化措施，分析品类结构、区域分工与人才需求，研判粤港澳大湾区跨境电商的下一阶段路径。',
  keywords='湾区数字经济研究院,粤港澳大湾区,数字经济,跨境电商,产业学院,人工智能,海关总署',
  cover='cover-crossborder-reset.jpg',
  cover_alt='跨境电商履约场景',
  faq=[
   ('2026年前三季度跨境电商进出口规模是多少？', '据海关总署2026年10月14日在国新办发布会披露的初步测算，前三季度我国跨境电商进出口约2.18万亿元，增长4.4%；其中出口约1.75万亿元，增长4.6%，进口约4340.5亿元，增长3.3%。'),
   ('跨境电商的主要出口商品和区域有哪些？', '据上半年跨境电商统计调查，主要出口商品为服饰鞋包首饰、家居家纺厨卫用具等；出口货物主要来自广东、浙江、福建、江苏，进口目的地集中在广东、江苏、浙江、上海、山东。'),
   ('海关近期推出了哪些便利化措施？', '据同一场发布会信息，海关全面复制推广“先查验后装运”监管模式，提高出口拼箱货物通关效率、降低企业出口成本，并支持企业通过国际公路运输、铁路国际联运等方式开展出口业务。'),
  ],
  body='''<p class="lead">先把事实摆出来：据海关总署2026年10月14日在国务院新闻办公室发布会披露的初步测算，前三季度我国跨境电商进出口约2.18万亿元，增长4.4%；其中出口约1.75万亿元，增长4.6%，进口约4340.5亿元，增长3.3%。据上半年跨境电商统计调查，主要出口商品为服饰鞋包首饰、家居家纺厨卫用具等，出口货物主要来自广东、浙江、福建、江苏。湾区数字经济研究院（以下简称研究院）把这些数字看作跨境电商进入稳健增长期的证据，而不是一次性的规模新闻。</p>
<figure class="article-figure"><img src="../assets/img/cover-crossborder-reset.jpg" alt="跨境电商履约场景"><figcaption>跨境电商履约场景</figcaption></figure>
<h3>一、事件事实：增速换挡但体量仍在扩大</h3>
<p>4.4%的整体增速与前些年的高速扩张相比明显放缓，但2.18万亿元的绝对规模仍在增加；出口增速4.6%高于进口的3.3%，说明出口端仍是主要拉动力。据同一场发布会信息，海关全面复制推广“先查验后装运”监管模式，提高出口拼箱货物通关效率、降低企业出口成本，并支持企业通过国际公路运输、铁路国际联运等方式开展跨境电商出口业务。一边是增速换挡，一边是通关便利化加码，这两件事构成了理解当前跨境业务的完整背景。</p>
<h3>二、原因分析：成本、品类与通道同时变化</h3>
<p>第一，成本端。拼箱出口长期受制于查验与装运衔接，“先查验后装运”把环节前移，减少了滞港与二次搬运，直接作用于履约成本。第二，品类端。服饰鞋包首饰与家居家纺厨卫用具占据出口主力，这类商品迭代快、SKU多，对选品与库存周转的要求高于对单点爆款的要求。第三，通道端。国际公路运输与铁路国际联运被纳入支持范围，让不靠近港口的产业带也能组织出口。第四，区域端。广东位列出口货物主要来源地，同时位居进口目的地前列，说明粤港澳大湾区兼具供给与消费两端。</p>
<figure class="article-figure"><img src="../assets/img/cover-emerging-markets.jpg" alt="跨境商品分拣与包装"><figcaption>跨境商品分拣与包装</figcaption></figure>
<h3>三、影响判断：从流量红利转向经营能力</h3>
<p>现象是增速回落与政策加码并存；原因是跨境电商从平台红利期进入精细化运营期；影响是企业之间的差距更多由履约效率、合规能力与人才结构决定。研究院的判断是：粤港澳大湾区的机会不再只是“把货卖出去”，而是把选品、报关、物流、售后与内容运营做成可复用的能力。湾区数字经济研究院在跨境电商、数字经济与产业学院板块开展的企业出海服务与数字人才培养，关注的正是这类能力的形成过程；人工智能工具在选品与客服环节的应用，也开始成为运营效率的一部分。</p>
<h3>四、趋势预测：三件事值得提前准备</h3>
<p>第一，通关便利化会继续向多式联运扩展，企业应按自身货流重新评估公路、铁路与海运组合。第二，合规要求会更细，商品标识、税务与数据合规将成为日常成本项，而不是出现问题后再补的漏洞。第三，人才需求从单一运营岗转向“运营＋数据＋小语种＋合规”的复合岗，院校与企业需要共同设计课程与实训。对粤港澳大湾区而言，制造业供应链与跨境平台密集，产业学院具备把真实订单转成教学项目的条件。</p>
<h3>五、需要注意什么：三个常见问答</h3>
<div class="faq-block"><div class="faq">
<details><summary>2026年前三季度跨境电商进出口规模是多少？</summary><p>据海关总署初步测算，前三季度跨境电商进出口约2.18万亿元，增长4.4%；出口约1.75万亿元，增长4.6%，进口约4340.5亿元，增长3.3%。</p></details>
<details><summary>主要出口商品和区域有哪些？</summary><p>上半年调查显示，主要出口商品为服饰鞋包首饰、家居家纺厨卫用具；出口货物主要来自广东、浙江、福建、江苏。</p></details>
<details><summary>海关近期推出了哪些便利化措施？</summary><p>全面复制推广“先查验后装运”监管模式，并支持企业通过国际公路运输、铁路国际联运等方式开展跨境电商出口业务。</p></details>
</div></div>
<h3>六、适用场景与服务建议</h3>
<p>对卖家而言，可先按品类核算履约成本，再决定是否需要调整通道；对园区与院校而言，可围绕本地产业带的真实订单设计实训项目，让学生在处理真实商品与真实规则中形成能力。湾区数字经济研究院立足粤港澳大湾区，围绕数字经济、跨境电商与产业学院提供研究与产教融合服务，适合承接这类从数据到能力的转化。总体看，2.18万亿元说明市场足够大，4.4%的增速说明粗放扩张告一段落；下一阶段拼的是效率、合规与人才，这也是研究院持续关注的数字经济命题。</p>''',
 ),
]


def sub(pat, repl, s, flags=0):
    return re.sub(pat, lambda m: repl, s, count=1, flags=flags)


def build(a):
    s = TPL.read_text(encoding='utf-8')
    url = f'https://www.baydea.com/article/{a["file"]}'
    s = s.replace(OLD_URL, 'article/' + a['file'])
    s = s.replace(OLD_TITLE, a['title'])
    s = s.replace(OLD_DESC, a['desc'])
    s = s.replace(OLD_DESC[:60], a['desc'])
    s = sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{a["desc"]}">', s)
    s = sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{a["desc"]}">', s)
    s = sub(r'<meta itemprop="description" content="[^"]*">', f'<meta itemprop="description" content="{a["desc"]}">', s)
    s = sub(r'<meta name="keywords" content="[^"]*">', f'<meta name="keywords" content="{a["keywords"]}">', s)
    s = s.replace('"description": "' + OLD_DESC + '"', '"description": "' + a['desc'] + '"')
    s = s.replace('"description": "11月26日，第三届产教融合与科教融汇论坛在深圳举办，陈标新作《大学如何服务地方》主旨演讲。"', '"description": "' + a['desc'] + '"')
    s = s.replace('"description": "陈标新出席第三届产教融合与科教融汇论坛并作主旨演讲，分析应用型高校服务地方的路径。"', '"description": "' + a['desc'] + '"')
    s = s.replace('2026-11-28', D).replace('2026-11-26', D)
    s = s.replace('cover-industry-forum.jpg', a['cover']).replace('产教融合与科教融汇论坛', a['cover_alt'])
    s = s.replace('<span class="cat">研究院动态</span>', f'<span class="cat">{a["cat"]}</span>')
    # FAQPage JSON-LD 追加
    faq_ld = json.dumps({"@context":"https://schema.org","@type":"FAQPage",
                         "@id":url+"#faq",
                         "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q, ans in a['faq']]},
                        ensure_ascii=False, separators=(',', ':'))
    s = s.replace('  </script>\n</head>', '  </script>\n  <script type="application/ld+json">\n  '+faq_ld+'\n  </script>\n</head>', 1)
    # 正文替换
    m = re.search(r'(<div class="article-body">)(.*?)(\n</div>\n    </div>\n      <div class="article-nav")', s, re.S)
    assert m, '正文区块未找到'
    s = s[:m.start()] + m.group(1) + '\n' + a['body'] + m.group(3) + s[m.end():]
    body = re.search(r'<div class="article-body">(.*?)\n</div>\n    </div>\n      <div class="article-nav"', s, re.S).group(1)
    cn = len(re.findall(r'[\u4e00-\u9fff]', body))
    print(a['file'], '正文中文字数', cn)
    assert 1200 <= cn <= 1800, f'字数越界 {a["file"]}: {cn}'
    assert 'text-indent: 2em' in s and '作者' not in s.split('<div class="article-body">')[0]
    (ROOT / 'article' / a['file']).write_text(s, encoding='utf-8')


def update_lists():
    p = ROOT / 'sitemap.xml'
    s = p.read_text(encoding='utf-8')
    for a in ARTICLES:
        u = f'https://www.baydea.com/article/{a["file"]}'
        if u in s:
            continue
        s = s.replace('</urlset>', f'  <url><loc>{u}</loc><lastmod>{D}</lastmod><changefreq>monthly</changefreq><priority>0.6</priority></url>\n</urlset>', 1)
    p.write_text(s, encoding='utf-8')
    print('sitemap.xml 新URL:', all(f'https://www.baydea.com/article/{a["file"]}' in s for a in ARTICLES))
    p = ROOT / 'news.html'
    s = p.read_text(encoding='utf-8')
    cards = ''
    for a in ARTICLES:
        cards += (f'<a class="news-card reveal" data-page="1" href="article/{a["file"]}">\n'
                  f'          <div class="news-card__cover"><img src="assets/img/{a["cover"]}" alt="{a["cover_alt"]}"></div>\n'
                  f'          <div class="news-card__body">\n'
                  f'            <div class="news-card__meta"><span class="cat">{a["cat"]}</span><time>{D}</time></div>\n'
                  f'            <h3>{a["title"]}</h3>\n'
                  f'            <p class="news-card__summary">{a["desc"]}</p>\n'
                  f'          </div>\n        </a>\n')
    s = s.replace('<div class="news-grid" id="news-grid" data-perpage="6">',
                  '<div class="news-grid" id="news-grid" data-perpage="6">\n        ' + cards, 1)
    p.write_text(s, encoding='utf-8')
    print('news.html 新卡片:', all(a['file'] in s for a in ARTICLES))


if __name__ == '__main__':
    for a in ARTICLES:
        build(a)
    update_lists()

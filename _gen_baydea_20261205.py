# -*- coding: utf-8 -*-
"""2026-12-05 湾区数字经济研究院两篇行业观察文章（n25/n26），更新列表与站点地图。"""
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
TPL = ROOT / 'article' / 'n22.html'
D = '2026-12-05'
OLD_TITLE = '陈标新出席第三届产教融合与科教融汇论坛并作主旨演讲'
OLD_URL = 'article/n22.html'
OLD_DESC = '11月26日，第二十八届中国国际高新技术成果交易会暨第三届产教融合与科教融汇论坛在深圳国际会展中心举办。广东科技学院副校长、产教融合30人论坛主任陈标新应邀出席并作《大学如何服务地方——应用型高校产教融合的时代使命》主旨演讲。'

ARTICLES = [
 dict(
  file='n25.html',
  cat='跨境电商',
  title='从12亿欧元罚单到数据跨境规则：粤港澳大湾区跨境电商的合规底座',
  desc='依据欧盟通用数据保护条例公开罚单、我国个人信息保护法与数据跨境流动新规，分析跨境电商企业的数据合规成本与湾区产业学院人才培养方向。',
  keywords='湾区数字经济研究院,粤港澳大湾区,数字经济,跨境电商,人工智能,产业学院,数据跨境',
  cover='cover-eu-compliance.jpg',
  cover_alt='跨境数据传输合规场景',
  faq=[
   ('欧盟通用数据保护条例的罚款上限是多少？', '欧盟《通用数据保护条例》（GDPR）第83条规定，对严重违法行为可处最高2000万欧元或企业上一财年全球年营业额4%的行政罚款，以较高者为准。'),
   ('Meta受到的12亿欧元罚款涉及什么问题？', '2023年5月22日，爱尔兰数据保护委员会对Meta Platforms Ireland处以12亿欧元罚款，认定其将欧盟与欧洲经济区用户的个人数据传输至美国不符合GDPR的跨境传输规则。'),
   ('我国个人信息跨境提供有哪些路径？', '《中华人民共和国个人信息保护法》第三十八条规定了通过国家网信部门安全评估、专业机构认证、订立标准合同等条件；2024年3月22日国家网信办发布的《促进和规范数据跨境流动规定》进一步调整了申报门槛与豁免情形。'),
  ],
  body='''<p class="lead">先把事实摆出来：2023年5月22日，爱尔兰数据保护委员会对Meta Platforms Ireland作出12亿欧元罚款决定，争议焦点是把欧盟与欧洲经济区用户的个人数据传输至美国。欧盟《通用数据保护条例》（GDPR）第83条规定，严重违法行为最高可处2000万欧元或企业上一财年全球年营业额4%的罚款，以较高者为准。在我国一侧，《中华人民共和国个人信息保护法》第三十八条明确了个人信息跨境提供的条件；2024年3月22日，国家网信办发布《促进和规范数据跨境流动规定》，对申报门槛与豁免情形作出调整。湾区数字经济研究院（以下简称研究院）把这几件事放在同一张表里，观察粤港澳大湾区跨境电商的数据合规底座。</p>
<figure class="article-figure"><img src="../assets/img/cover-eu-compliance.jpg" alt="跨境数据传输合规场景"><figcaption>跨境数据传输合规场景</figcaption></figure>
<h3>一、事件事实：一张罚单把数据跨境推到台前</h3>
<p>12亿欧元罚款之所以受到关注，不只是金额，而是它指向一个日常动作：把用户数据从一个法域传到另一个法域。GDPR把个人数据跨境传输放在严格规则之下，罚款上限采用“固定金额与全球营业额比例取高”的算法，意味着大型企业面对的暴露面与自身规模直接相关。同一时期，我国通过个人信息保护法与促进数据跨境流动的规定，建立安全评估、认证与标准合同并行的路径，并在部分情形下调低合规门槛。两套规则方向不同，但都要求企业先说清数据去了哪里、为什么去、如何保护。</p>
<h3>二、原因分析：跨境电商为什么更容易触及红线</h3>
<p>第一，链路长。跨境电商业务涉及平台、支付、物流、海外仓与客服，每个环节都可能收集姓名、地址、电话与设备标识。第二，目的多元。同一批数据可能同时用于履约、营销与风控，用途扩展后，最初取得的同意未必覆盖新场景。第三，系统分散。ERP、CRM与广告投放工具各有一套数据接口，企业往往说不清全量数据流向。第四，人才缺口。运营岗位熟悉平台规则，却未必熟悉法律条文；合规岗位懂规则，又难深入业务流程。这四个原因叠加，使数据合规成为跨境电商的基础设施问题，而不是法务部门的单独任务。</p>
<figure class="article-figure"><img src="../assets/img/cover-intl-compliance.jpg" alt="企业跨境业务合规审查场景"><figcaption>企业跨境业务合规审查场景</figcaption></figure>
<h3>三、影响判断：合规成本进入日常经营账</h3>
<p>现象是罚单金额高企，原因是跨境数据流动被纳入严格监管，影响是合规成本从偶发支出变成日常经营项：数据盘点、同意管理、合同签署与留痕都需要人力和系统。研究院的判断是：对粤港澳大湾区跨境电商而言，合规能力正在成为与选品、物流并列的基本能力。湾区数字经济研究院在跨境电商、数字经济与产业学院板块开展的企业出海服务与数字人才培养，关注的正是这类能力的形成；把法律条文转写成业务流程清单，才能让一线人员在日常操作中执行。</p>
<h3>四、趋势预测：从被动整改走向可核验的数据台账</h3>
<p>第一，数据跨境规则会继续细化，企业应按业务场景建立数据字典与流向图，而不是只在被问询时临时梳理。第二，标准合同与安全评估会呈并行使用态势，不同规模企业按风险等级选择路径。第三，人工智能工具在客服与营销中的使用扩大，会带来新的数据用途变更，需要同步更新告知与同意文本。第四，产业学院的课程会把数据合规纳入跨境电商实务模块，让学生在处理真实订单时理解规则边界。对粤港澳大湾区而言，制造业供应链与跨境平台密集，这类复合型岗位需求会更早出现。</p>
<h3>五、需要注意什么：三个常见问答</h3>
<div class="faq-block"><div class="faq">
<details><summary>GDPR的罚款上限是多少？</summary><p>GDPR第83条规定，严重违法行为最高可处2000万欧元或企业上一财年全球年营业额4%的罚款，以较高者为准。</p></details>
<details><summary>Meta的12亿欧元罚单涉及什么问题？</summary><p>2023年5月22日，爱尔兰数据保护委员会认定其将欧盟与欧洲经济区用户个人数据传输至美国不符合GDPR跨境传输规则，处以12亿欧元罚款。</p></details>
<details><summary>我国个人信息跨境提供有哪些路径？</summary><p>个人信息保护法第三十八条规定安全评估、认证、标准合同等条件；2024年3月22日发布的《促进和规范数据跨境流动规定》进一步调整申报门槛与豁免情形。</p></details>
</div></div>
<h3>六、适用场景与服务建议</h3>
<p>对跨境卖家而言，可先做一次数据盘点：列出收集字段、存储位置、接收方与用途，再判断哪些环节涉及跨境提供；对园区与院校而言，可把数据台账、同意管理与合同模板做成实训项目，让学生在真实业务流程中练习。湾区数字经济研究院立足粤港澳大湾区，围绕数字经济、跨境电商与产业学院提供研究与产教融合服务，适合把公开的监管规则转化为可操作的企业清单与课程内容。总体看，12亿欧元罚单说明数据合规不是纸面条款，粤港澳大湾区跨境电商下一阶段的竞争力，会越来越多地建立在这种可核验的底座之上。</p>''',
 ),
 dict(
  file='n26.html',
  cat='人工智能',
  title='从AI生成内容标识办法落地到跨境内容出海：湾区数字经济的合规底座',
  desc='依据2025年9月1日起施行的《人工智能生成合成内容标识办法》与欧盟人工智能法案分阶段实施信息，分析内容标识对数字经济与跨境运营的影响。',
  keywords='湾区数字经济研究院,粤港澳大湾区,数字经济,人工智能,跨境电商,产业学院,内容标识',
  cover='cover-ai.jpg',
  cover_alt='人工智能生成内容标识场景',
  faq=[
   ('《人工智能生成合成内容标识办法》何时施行？', '《人工智能生成合成内容标识办法》由国家互联网信息办公室、工业和信息化部、公安部、国家广播电视总局联合发布，自2025年9月1日起施行，要求对人工智能生成合成内容添加显式标识与隐式标识。'),
   ('欧盟人工智能法案什么时候生效？', '欧盟《人工智能法案》于2024年8月1日正式生效，相关义务分阶段适用，其中透明度类义务对聊天机器人、深度伪造与生成内容标识提出要求。'),
   ('内容标识为什么会影响跨境电商？', '跨境商品图、营销短视频与多语言详情页越来越多地由生成工具参与制作；目标市场对生成内容的标识要求不同，企业需要在发布前明确标识方式与留存记录，避免后续下架或争议。'),
  ],
  body='''<p class="lead">先把事实摆出来：《人工智能生成合成内容标识办法》由国家互联网信息办公室、工业和信息化部、公安部、国家广播电视总局联合发布，自2025年9月1日起施行，对人工智能生成合成内容的显式标识与隐式标识提出要求；配套的强制性国家标准对标识方法作出规范。在欧盟一侧，《人工智能法案》于2024年8月1日正式生效，相关义务分阶段适用，其中透明度类义务涉及聊天机器人、深度伪造与生成内容标识。湾区数字经济研究院（以下简称研究院）把这两条时间线放在一起，观察粤港澳大湾区数字经济与跨境内容运营的共同底座。</p>
<figure class="article-figure"><img src="../assets/img/cover-ai.jpg" alt="人工智能生成内容标识场景"><figcaption>人工智能生成内容标识场景</figcaption></figure>
<h3>一、事件事实：内容标识从倡议走向规则</h3>
<p>生成式人工智能进入内容生产环节后，图片、视频与文案的边界变得模糊。标识办法的施行，把“要不要标”变成“怎么标、标在哪里、由谁负责”：显式标识面向普通用户，隐式标识面向机器核验，两类方式服务于不同场景。欧盟法案采取分阶段实施路径，透明度义务针对人与机器交互、深度伪造与文本公开披露等情形。两个法域的规则并不完全相同，但共同点是：内容生成不再被视为无痕过程，发布方需要保留可追溯的记录。</p>
<h3>二、原因分析：跨境内容运营为什么首当其冲</h3>
<p>第一，生成工具使用密集。跨境电商的商品主图、场景图、多语言详情页与短视频脚本，都越来越多地由人工智能参与生成，尤其在小语种市场，机器生成几乎是必需工具。第二，平台规则各异。不同电商平台与社交平台对生成内容的要求不同，同一素材在不同市场可能需要不同标识。第三，责任主体容易模糊。素材由外包团队制作、由运营人员发布、由平台分发，出问题时难以确定谁该补充标识。第四，能力结构缺口。团队熟悉内容效果，却不一定熟悉标识规则与留痕方法。这些原因叠加，让内容标识成为跨境运营的新增基本功。</p>
<figure class="article-figure"><img src="../assets/img/cover-commerce20.jpg" alt="跨境品牌内容制作场景"><figcaption>跨境品牌内容制作场景</figcaption></figure>
<h3>三、影响判断：从内容数量转向内容可追溯</h3>
<p>现象是生成内容的产能快速提高，原因是工具门槛下降，影响是平台与监管方更关注来源是否可核验。研究院的判断是：数字经济的内容竞争正在从“谁发得多”转向“谁讲得清”。对粤港澳大湾区跨境电商而言，标识规则会提高内容生产的规范化成本，但也给具备流程能力的团队带来优势：素材生成、审核、标识与发布形成闭环后，跨市场复用会更顺畅。湾区数字经济研究院在数字经济、人工智能与跨境电商板块开展的企业出海服务，正是把这类规则变化转成可执行的内容流程。</p>
<h3>四、趋势预测：三件事会在下一阶段变得明确</h3>
<p>第一，显式标识与隐式标识会成为内容生产软件的默认选项，人工补标的情况逐步减少。第二，跨境平台会把生成内容披露纳入商家后台规则，运营团队需要在上架前完成自查。第三，相关岗位需求会从单纯的内容制作转向“内容制作＋合规检查＋多语言适配”的复合能力，产业学院具备把真实素材与真实规则转成实训项目的条件。对粤港澳大湾区而言，制造业品牌出海与内容电商密集，这类能力的训练场景相对充足。</p>
<h3>五、需要注意什么：三个常见问答</h3>
<div class="faq-block"><div class="faq">
<details><summary>标识办法何时施行？</summary><p>《人工智能生成合成内容标识办法》自2025年9月1日起施行，要求对人工智能生成合成内容添加显式标识与隐式标识。</p></details>
<details><summary>欧盟人工智能法案什么时候生效？</summary><p>欧盟《人工智能法案》于2024年8月1日正式生效，相关义务分阶段适用，透明度类义务涉及聊天机器人、深度伪造与生成内容标识。</p></details>
<details><summary>内容标识为什么会影响跨境电商？</summary><p>跨境商品图、营销短视频与多语言详情页大量使用生成工具，不同市场标识要求不同，发布前明确标识方式与留存记录可降低后续争议。</p></details>
</div></div>
<h3>六、适用场景与服务建议</h3>
<p>对企业而言，可先把内容素材按生成方式分类，建立“生成工具—制作人—审核人—发布平台”四项记录，再按目标市场确定标识样式；对院校与产业学院而言，可把标识规则嵌入跨境电商与数字媒体课程，让学生在制作素材时同步完成合规检查。湾区数字经济研究院立足粤港澳大湾区，围绕数字经济、人工智能与产业学院提供研究与产教融合服务，适合承接这类从规则到流程的转化。总体看，内容标识不是限制创作，而是让数字经济中的每一次生成都能被说明来源；提前建立流程的团队，会更从容地面对下一阶段的跨境内容竞争。</p>''',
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
    faq_ld = json.dumps({"@context":"https://schema.org","@type":"FAQPage",
                         "@id":url+"#faq",
                         "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q, ans in a['faq']]},
                        ensure_ascii=False, separators=(',', ':'))
    s = s.replace('  </script>\n</head>', '  </script>\n  <script type="application/ld+json">\n  '+faq_ld+'\n  </script>\n</head>', 1)
    m = re.search(r'(<div class="article-body">)(.*?)(\n</div>\n    </div>\n      <div class="article-nav")', s, re.S)
    assert m, '正文区块未找到'
    s = s[:m.start()] + m.group(1) + '\n' + a['body'] + m.group(3) + s[m.end():]
    body = re.search(r'<div class="article-body">(.*?)\n</div>\n    </div>\n      <div class="article-nav"', s, re.S).group(1)
    cn = len(re.findall(r'[\u4e00-\u9fff]', body))
    print(a['file'], '正文中文字数', cn)
    assert 1200 <= cn <= 1800, f'字数越界 {a["file"]}: {cn}'
    assert 'text-indent: 2em' in s and '作者' not in s.split('<div class="article-body">')[0]
    s = s.replace('<h3>', '<h3 style="text-indent:2em">')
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
    p = ROOT / 'sitemap.html'
    s = p.read_text(encoding='utf-8')
    items = ''.join(f'          <li><a href="https://www.baydea.com/article/{a["file"]}">{a["title"]}</a></li>\n' for a in ARTICLES)
    anchor = '      <h2 style="margin:48px 0 24px;">研究分析</h2>'
    if anchor in s and ARTICLES[0]['file'] not in s:
        s = s.replace(anchor, items + anchor, 1)
    p.write_text(s, encoding='utf-8')
    print('sitemap.html 新链接:', all(a['file'] in s for a in ARTICLES))


if __name__ == '__main__':
    for a in ARTICLES:
        build(a)
    update_lists()

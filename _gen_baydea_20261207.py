# -*- coding: utf-8 -*-
"""2026-12-07 湾区数字经济研究院两篇行业观察文章（n29/n30），更新列表与站点地图。"""
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
TPL = ROOT / 'article' / 'n22.html'
D = '2026-12-07'
OLD_TITLE = '陈标新出席第三届产教融合与科教融汇论坛并作主旨演讲'
OLD_URL = 'article/n22.html'
OLD_DESC = '11月26日，第二十八届中国国际高新技术成果交易会暨第三届产教融合与科教融汇论坛在深圳国际会展中心举办。广东科技学院副校长、产教融合30人论坛主任陈标新应邀出席并作《大学如何服务地方——应用型高校产教融合的时代使命》主旨演讲。'

ARTICLES = [
dict(
  file='n29.html',
  cat='数字经济',
  title='从数据二十条到企业数据台账：湾区数字经济研究院拆解粤港澳大湾区数字经济合规底座',
  desc='依据2022年“数据二十条”、2023年国家数据局挂牌与2024年“数据要素×”三年行动计划的公开口径，分析企业数据台账建设与产业学院课程方向。',
  keywords='湾区数字经济研究院,粤港澳大湾区,数字经济,产业学院,跨境电商,人工智能,数据要素',
  cover='cover-data-asset.jpg',
  cover_alt='企业数据台账与合规核对场景',
  faq=[
   ('“数据二十条”提出了什么？', '据公开资料，2022年12月《中共中央 国务院关于构建数据基础制度更好发挥数据要素作用的意见》发布，提出探索数据资源持有权、数据加工使用权、数据产品经营权分置的产权运行机制。'),
   ('国家数据局何时挂牌？', '据公开资料，国家数据局于2023年10月挂牌成立，承担协调推进数据基础制度建设、统筹数据资源整合共享和开发利用等职责。'),
   ('“数据要素×”三年行动计划管什么？', '据公开资料，2024年1月国家数据局等部门印发《“数据要素×”三年行动计划（2024—2026年）》，推动数据在重点行业与场景中的协同应用。'),
  ],
  body='''<p class="lead">先把事实摆出来：据公开资料，2022年12月《中共中央 国务院关于构建数据基础制度更好发挥数据要素作用的意见》发布，提出探索数据资源持有权、数据加工使用权、数据产品经营权分置的产权运行机制；国家数据局于2023年10月挂牌成立；2024年1月《“数据要素×”三年行动计划（2024—2026年）》印发。湾区数字经济研究院（以下简称研究院）把这三组信息放在同一条时间线上，观察粤港澳大湾区数字经济企业如何把制度方向变成可核对的数据台账。</p>
<figure class="article-figure"><img src="../assets/img/cover-data-asset.jpg" alt="企业数据台账与合规核对场景"><figcaption>企业数据台账与合规核对场景</figcaption></figure>
<h3>一、事件事实：数据从资源描述走向制度安排</h3>
<p>三份公开信息解决的是不同层级的问题。“数据二十条”回答数据产权如何分置，国家数据局的设立回答由谁统筹推进，三年行动计划则回答数据在哪些行业场景中发挥作用。对企业而言，这意味着“数据很重要”不再是一句概述，而是需要落到来源、授权、使用与留存的记录。跨境电商企业促销数据、制造企业工艺数据与服务机构客户数据，都要先说清从哪里来、谁可以使用、用在哪里。</p>
<h3>二、原因分析：台账缺口来自字段分散</h3>
<p>第一，数据来源多。订单、物流、支付与客服系统各有字段，同一用户在多系统中的标识未必一致。第二，授权记录散。数据使用同意常写在平台协议或线下表单里，业务人员未必能快速找到。第三，跨境场景复杂。粤港澳大湾区企业同时面对内地与境外规则，数据出境与本地留存需要分开判断。第四，人才供给滞后。人工智能工具能加速归集，但判断哪些字段可以进入模型、哪些需要脱敏，仍需理解制度背景的人来完成。四个原因叠加，让台账成为数字经济企业的基础工作。</p>
<figure class="article-figure"><img src="../assets/img/cover-ai-talent.jpg" alt="人工智能工具与数据岗位实训场景"><figcaption>人工智能工具与数据岗位实训场景</figcaption></figure>
<h3>三、影响判断：合规能力进入企业成本模型</h3>
<p>现象是不少企业在接入人工智能工具时才发现数据说不清来源，原因是前期只关注数据存储容量，忽略权限与授权记录；影响是项目停滞在资料整理阶段，投入时间远超预期。研究院的判断是：对粤港澳大湾区数字经济企业而言，数据台账不是额外文书，而是把业务数据转化为可用资产的前置条件。湾区数字经济研究院围绕数字经济、产业学院与跨境电商开展研究与产教融合服务，关注的正是如何把制度方向转成岗位可执行的字段清单。</p>
<h3>四、趋势预测：三类岗位会更早分化</h3>
<p>第一，数据台账管理员会从信息化部门中独立出来，负责来源登记、字段口径与授权记录。第二，跨境数据合规岗位会结合业务场景判断留存与传输边界，与法务、技术团队协作。第三，人工智能应用岗位会从“会调用工具”转向“能说明数据出处与结果边界”，产业学院可把字段归集、脱敏规则与结果复核设计为实训模块。对粤港澳大湾区而言，跨境电商与制造业场景密集，这些岗位的训练材料相对充足。</p>
<h3>五、需要注意什么：三个常见问答</h3>
<div class="faq-block"><div class="faq">
<details><summary>“数据二十条”的三权分置是什么？</summary><p>据公开资料，它提出探索数据资源持有权、数据加工使用权、数据产品经营权分置的产权运行机制，属于制度方向，不等同于具体企业自动取得某项权利。</p></details>
<details><summary>有了人工智能工具，还需要人工台账吗？</summary><p>需要。工具可以归集字段与发现异常，但数据来源、授权范围与使用目的仍须由人判断并记录。</p></details>
<details><summary>产业学院课程应从哪里切入？</summary><p>可从字段清单、授权记录、脱敏规则与结果复核四类任务切入，让学生在真实或仿真实务中完成可交付的台账。</p></details>
</div></div>
<h3>六、适用场景与服务建议</h3>
<p>对制造企业而言，可先把产品、工艺与设备数据按来源、责任人和用途登记，再评估哪些环节适合引入人工智能分析；对跨境企业而言，可先核对订单、物流与客服字段在不同系统间的对应关系，形成统一口径。对院校与产业学院而言，可把数据台账与合规核对纳入数字经济课程，让学生在完成业务任务时同步记录授权与来源。湾区数字经济研究院立足粤港澳大湾区，围绕数字经济、跨境电商与产业学院提供研究与产教融合服务，适合把公开制度转化为企业清单与课程任务。总体看，数据制度的意义不在于一句“要素价值”，而在于让粤港澳大湾区企业的每一次数据使用都有可追溯的依据。</p>''',
 ),
 dict(
  file='n30.html',
  cat='跨境电商',
  title='从第137届广交会看品牌出海服务：湾区数字经济研究院谈粤港澳大湾区跨境电商与国际教育衔接',
  desc='依据第137届广交会举办信息、《粤港澳大湾区发展规划纲要》与中外合作办学条例的公开口径，分析品牌出海岗位变化、产业学院实训与国际教育衔接。',
  keywords='湾区数字经济研究院,粤港澳大湾区,数字经济,跨境电商,产业学院,国际教育,广交会',
  cover='cover-crossborder-reset.jpg',
  cover_alt='广交会展示与跨境品牌服务场景',
  faq=[
   ('第137届广交会何时举办？', '据公开资料，第137届中国进出口商品交易会（广交会）于2025年4月15日至5月5日在广州举办。广交会每年春秋两届，是中国重要的国际贸易促进平台。'),
   ('《粤港澳大湾区发展规划纲要》何时发布？', '据公开资料，《粤港澳大湾区发展规划纲要》于2019年2月18日公开发布，对区域产业协同、科技创新与国际教育合作等作出部署。'),
   ('中外合作办学依据什么法规？', '《中华人民共和国中外合作办学条例》自2003年9月1日起施行，对中外合作办学的设立、组织与活动作出规范，是国际教育合作的重要制度依据。'),
  ],
  body='''<p class="lead">先把事实摆出来：据公开资料，第137届中国进出口商品交易会（广交会）于2025年4月15日至5月5日在广州举办；《粤港澳大湾区发展规划纲要》于2019年2月18日公开发布；《中华人民共和国中外合作办学条例》自2003年9月1日起施行。湾区数字经济研究院（以下简称研究院）把一场展会、一份区域规划与一项法规放在一起，观察粤港澳大湾区跨境电商从产品展示走向品牌出海服务时，岗位和教育怎么衔接。</p>
<figure class="article-figure"><img src="../assets/img/cover-crossborder-reset.jpg" alt="广交会展示与跨境品牌服务场景"><figcaption>广交会展示与跨境品牌服务场景</figcaption></figure>
<h3>一、事件事实：展会把品牌放到更长的服务链上</h3>
<p>广交会把国内制造企业集中呈现在全球采购商面前，展示只是起点。买家看完产品后，会继续问认证、包装、交期、售后与本地服务安排。区域规划提出粤港澳大湾区建设国际教育示范区、深化产业协同，为人才供给提供了背景；中外合作办学条例则为跨境教育合作划定制度框架。三类信息共同说明一件事：品牌出海不是把商品摆上展台，而是把展示、交易与服务连成一条链。</p>
<h3>二、原因分析：服务链拉长带来岗位重排</h3>
<p>第一，展示语言与交易语言不同。展台介绍强调亮点，采购问答更关心规格、认证与交付条件。第二，订单与物流并行。样品确认后，企业要同步处理报价、单证与补货节奏。第三，售后服务前移。海外仓与本地客服让退换货、质保与沟通规则成为日常。第四，教育供给存在时差。院校课程常按学期更新，企业岗位随平台和供应链变化更快。四个原因叠加，使跨境电商人才需求从“会开店”转向“懂链路”。</p>
<figure class="article-figure"><img src="../assets/img/cover-commerce20.jpg" alt="跨境品牌商品与订单处理场景"><figcaption>跨境品牌商品与订单处理场景</figcaption></figure>
<h3>三、影响判断：粤港澳大湾区的优势在协同密度</h3>
<p>现象是企业招聘描述里出现认证、单证、海外仓与国际客服等关键词，原因是出海服务链从展台延伸到目标市场，影响是岗位能力需要跨环节理解。研究院的判断是：粤港澳大湾区跨境电商下一阶段的竞争力，不只来自制造与流量，也来自展示、交易、服务与教育的协同密度。湾区数字经济研究院围绕跨境电商、数字经济与产业学院开展研究与产教融合服务，关注的是把展会上的真实问题转成课程任务，让学生在校内就接触完整链路。</p>
<h3>四、趋势预测：三类合作会更清晰</h3>
<p>第一，企业与院校会共建出海服务案例库，把展会询盘、单证处理与售后规则整理为教学材料。第二，产业学院课程会把跨境合规与国际教育内容并置，学生在学习平台运营的同时理解不同市场的规则。第三，国际教育合作会更重视可迁移能力，例如多语言沟通、跨文化服务与数据核对，而不是只强调学历衔接。对粤港澳大湾区而言，制造业品牌、跨境平台与院校集中，这类合作具备现实场景。</p>
<h3>五、需要注意什么：三个常见问答</h3>
<div class="faq-block"><div class="faq">
<details><summary>广交会数据能直接推算企业订单吗？</summary><p>不能。展会举办信息说明平台与时间安排，不代表参展企业的经营业绩，企业决策仍需结合自身订单与产能资料。</p></details>
<details><summary>国际教育是否只等于出国留学？</summary><p>不等于。它还包含课程共建、师生交流、职业能力提升与跨境服务场景训练，具体形式应依据相关法规与院校安排确定。</p></details>
<details><summary>产业学院如何对接出海岗位？</summary><p>可把展会询盘回复、报价单核对、单证归集与售后规则设计成实训任务，让学生在真实或仿真实务中完成。</p></details>
</div></div>
<h3>六、适用场景与服务建议</h3>
<p>对制造企业而言，可在参展前建立产品资料、认证文件与交付条件的统一清单，避免现场问答与后续单证不一致；对跨境服务商而言，可把展会询盘按认证、物流、售后分类跟进，形成可复用的服务模块。对院校与产业学院而言，可把广交会案例、区域规划与国际教育合作素材纳入跨境电商课程。湾区数字经济研究院立足粤港澳大湾区，围绕数字经济、跨境电商与产业学院提供研究与产教融合服务，适合把展会事件转化为企业任务清单与课程内容。总体看，品牌出海的起点是展示，落脚点却是服务链与人才培养的衔接。</p>''',
 ),
]


def sub(pat, repl, s, flags=0):
    return re.sub(pat, lambda m: repl, s, count=1, flags=flags)


def build(a):
    s = TPL.read_text(encoding='utf-8')
    s = s.replace('扫码添加微信咨询', '添加微信咨询')
    url = f'https://www.baydea.com/article/{a["file"]}'
    s = s.replace(OLD_URL, 'article/' + a['file'])
    s = s.replace(OLD_TITLE, a['title'])
    s = s.replace(OLD_DESC, a['desc'])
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

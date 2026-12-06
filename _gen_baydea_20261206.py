# -*- coding: utf-8 -*-
"""2026-12-06 湾区数字经济研究院两篇行业观察文章（n27/n28），更新列表与站点地图。"""
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
TPL = ROOT / 'article' / 'n22.html'
D = '2026-12-06'
OLD_TITLE = '陈标新出席第三届产教融合与科教融汇论坛并作主旨演讲'
OLD_URL = 'article/n22.html'
OLD_DESC = '11月26日，第二十八届中国国际高新技术成果交易会暨第三届产教融合与科教融汇论坛在深圳国际会展中心举办。广东科技学院副校长、产教融合30人论坛主任陈标新应邀出席并作《大学如何服务地方——应用型高校产教融合的时代使命》主旨演讲。'

ARTICLES = [
 dict(
  file='n27.html',
  cat='跨境电商',
  title='从2.63万亿元跨境电商进出口到海外仓：湾区数字经济研究院拆解粤港澳大湾区三类岗位',
  desc='依据公开海关统计的2024年跨境电商进出口规模、2024年海外仓建设政策与新修订职业教育法，分析粤港澳大湾区跨境电商岗位变化与产业学院课程方向。',
  keywords='湾区数字经济研究院,粤港澳大湾区,数字经济,跨境电商,人工智能,产业学院,海外仓',
  cover='cover-ai-talent.jpg',
  cover_alt='跨境电商岗位与人才实训场景',
  faq=[
   ('2024年跨境电商进出口规模是多少？', '据公开海关统计，2024年我国跨境电商进出口2.63万亿元，同比增长10.8%。这一口径反映跨境电商作为外贸新业态的规模，不等同于单一平台或单一企业的经营数据。'),
   ('海外仓建设政策释放了什么信号？', '2024年6月，商务部等部门印发关于拓展跨境电商出口推进海外仓建设的意见，强调优化海外仓布局与服务能力。海外仓把物流、退换货与本地售后前移，岗位需求随之改变。'),
   ('新修订职业教育法对产业学院有什么意义？', '新修订的《中华人民共和国职业教育法》自2022年5月1日起施行，明确职业教育与普通教育具有同等重要地位，并强调产教融合、校企合作，为产业学院承接真实业务实训提供了制度背景。'),
  ],
  body='''<p class="lead">先把事实摆出来：据公开海关统计，2024年我国跨境电商进出口2.63万亿元，同比增长10.8%；2024年6月，商务部等部门印发关于拓展跨境电商出口推进海外仓建设的意见，强调优化海外仓布局与服务能力；新修订的《中华人民共和国职业教育法》自2022年5月1日起施行，明确职业教育与普通教育具有同等重要地位，并强调产教融合、校企合作。湾区数字经济研究院（以下简称研究院）把这三组信息放在同一张表里，观察粤港澳大湾区跨境电商岗位结构的变化。</p>
<figure class="article-figure"><img src="../assets/img/cover-ai-talent.jpg" alt="跨境电商岗位与人才实训场景"><figcaption>跨境电商岗位与人才实训场景</figcaption></figure>
<h3>一、事件事实：规模增长把服务链拉长</h3>
<p>2.63万亿元是总额口径，背后是大量中小商家、平台服务商与制造企业参与。海外仓政策把关注点从“把货发出去”延伸到“货到当地以后怎样管理”：入库上架、库存周转、退换货检测、本地客服与合规标签，都成为订单履约的一部分。过去企业招聘时最看重运营与投放，现在还需补齐仓储数据、售后流程与跨文化沟通岗位。规模数据本身不说明岗位比例，但它解释了为什么岗位清单会变长。</p>
<h3>二、原因分析：岗位变化来自链路重构</h3>
<p>第一，履约节点前移。海外仓把部分库存放在目标市场附近，企业需要在销售预测、补货节奏与滞销处理上投入更多判断。第二，服务责任后移。退换货与质保从跨境寄回转为本地处理，客服话术、检测标准与责任划分必须写清楚。第三，数据口径分裂。平台订单、海外仓库存与财务结算各有一套字段，运营人员若不理解数据关系，就难以发现缺货与积压。第四，人才供给滞后。职业教育法强调产教融合，但课程从理论到真实业务的转化仍需场景。四个原因叠加，使岗位需求从单点技能转向链路协同。</p>
<figure class="article-figure"><img src="../assets/img/cover-commerce20.jpg" alt="跨境品牌商品与订单处理场景"><figcaption>跨境品牌商品与订单处理场景</figcaption></figure>
<h3>三、影响判断：粤港澳大湾区的优势在供应链密度</h3>
<p>现象是跨境电商岗位描述越来越长，原因是服务链从国内延伸到海外节点，影响是企业更看重能把订单、库存与售后连起来的人。研究院的判断是：粤港澳大湾区跨境电商的下一阶段竞争力，不只来自选品与流量，也来自供应链协同能力。湾区数字经济研究院围绕数字经济、跨境电商与产业学院开展研究与产教融合服务，关注的正是这类能力如何在真实业务中形成；把岗位清单转成课程任务，学生才可能在毕业前接触完整链路。</p>
<h3>四、趋势预测：三类岗位会更早分化</h3>
<p>第一，海外仓运营与库存计划岗位会从物流部门中独立出来，承担补货预测与滞销处置。第二，跨境售后与合规客服岗位需求上升，工作要求包含多语言沟通与退换货规则理解。第三，数据运营岗位会把平台数据、仓储数据与财务数据放在同一口径下检查，人工智能工具常用于草稿生成与异常提示，但判断仍由人完成。对粤港澳大湾区而言，制造业品牌出海与跨境平台密集，这三类岗位的训练场景相对充足，产业学院可据此调整课程模块。</p>
<h3>五、需要注意什么：三个常见问答</h3>
<div class="faq-block"><div class="faq">
<details><summary>2.63万亿元是不是某一家平台的交易额？</summary><p>不是。该数字是公开海关统计中的全国跨境电商进出口总额口径，反映行业规模，不能直接推算单一平台、单一区域或单一商家的业绩。</p></details>
<details><summary>海外仓是否适合所有跨境卖家？</summary><p>不一定。它更适合销量相对稳定、退换货率较高或重视本地交付体验的品类；需求波动大、库存周转慢的商品需要先测算持有成本。</p></details>
<details><summary>产业学院课程该如何对应新岗位？</summary><p>可把补货计划、退换货流程与多系统数据核对设计成实训任务，让学生在真实或仿真实务中完成，而不是只讲平台操作。</p></details>
</div></div>
<h3>六、适用场景与服务建议</h3>
<p>对跨境企业而言，可先建立一张岗位任务表：把订单、仓储、售后、数据与合规分别对应到责任人和可核对指标，再判断哪些环节适合引入人工智能工具；对院校与产业学院而言，可把海外仓补货、退换货规则与多语言客服纳入跨境电商实务课程。湾区数字经济研究院立足粤港澳大湾区，围绕数字经济、跨境电商与产业学院提供研究与产教融合服务，适合把行业事件转化为企业清单与课程内容。总体看，规模增长只是起点，粤港澳大湾区跨境电商能否把服务链做扎实，取决于岗位能力能否跟上链路变化。</p>''',
 ),
 dict(
  file='n28.html',
  cat='数字经济',
  title='从RCEP原产地累积规则到报关资料：湾区数字经济研究院谈粤港澳大湾区企业的合规底座',
  desc='依据2022年生效的RCEP协定、区域原产地累积规则与我国进出口货物原产地管理口径，分析跨境电商企业如何把规则转化为报关资料与产业学院课程。',
  keywords='湾区数字经济研究院,粤港澳大湾区,数字经济,跨境电商,产业学院,RCEP,原产地累积规则',
  cover='cover-intl-compliance.jpg',
  cover_alt='跨境原产地规则与单证核对场景',
  faq=[
   ('RCEP什么时候生效？', '《区域全面经济伙伴关系协定》（RCEP）于2022年1月1日生效，成员包括东盟十国以及中国、日本、韩国、澳大利亚、新西兰，共15个缔约方。'),
   ('什么是原产地累积规则？', '原产地累积规则允许把区域内多个成员的原产成分累积计算，用于判断产品是否获得协定项下原产资格。它降低了区域分工下的门槛，但企业仍需按协定规定的标准与单证要求留存证据。'),
   ('跨境电商企业为什么也要看原产地？', '跨境电商零售出口同样涉及目的市场海关申报与税收待遇判断。若把平台页面上的“产地”当成法律意义上的原产地，容易出现申报资料与成本核算脱节。'),
  ],
  body='''<p class="lead">先把事实摆出来：《区域全面经济伙伴关系协定》（RCEP）于2022年1月1日生效，成员包括东盟十国以及中国、日本、韩国、澳大利亚、新西兰，共15个缔约方；协定中的原产地累积规则允许把区域内多个成员的原产成分累积计算；我国进出口货物原产地管理亦有相应法规与海关执行口径。湾区数字经济研究院（以下简称研究院）从这些公开规则出发，观察粤港澳大湾区跨境电商与数字经济企业在区域供应链中的合规底座。</p>
<figure class="article-figure"><img src="../assets/img/cover-intl-compliance.jpg" alt="跨境原产地规则与单证核对场景"><figcaption>跨境原产地规则与单证核对场景</figcaption></figure>
<h3>一、事件事实：规则把区域分工写进单证</h3>
<p>RCEP生效后，区域内零部件与原料的流动更容易形成累积原产资格。对制造企业而言，这意味着一份报关资料背后可能涉及多个成员的采购与加工记录；对跨境电商企业而言，商品详情页上的“产地”与海关申报中的“原产地”并不总是同一个概念。规则提供的是判断方法，企业仍要建立BOM清单、采购凭证与加工记录之间的对应关系。</p>
<h3>二、原因分析：跨境电商容易忽略原产地</h3>
<p>第一，页面语言与法律语言不同。营销中的“设计地”“发货地”常用于表达品牌故事，原产地判断则依据协定规则与海关要求。第二，供应链信息分散。采购、生产、仓储与报关由不同团队掌握，单证生成时容易只填最低限度内容。第三，小批量多批次增加核对成本。跨境电商订单碎片化，若每批都临时找资料，错误率会随订单量上升。第四，人才知识结构存在缺口。运营熟悉平台规则，未必熟悉区域贸易协定；产业学院若只教店铺操作，学生很难处理这类问题。</p>
<figure class="article-figure"><img src="../assets/img/cover-eu-compliance.jpg" alt="国际贸易单证与合规审查场景"><figcaption>国际贸易单证与合规审查场景</figcaption></figure>
<h3>三、影响判断：合规能力进入成本模型</h3>
<p>现象是越来越多企业把“能不能享受协定待遇”纳入报价讨论，原因是区域供应链让成本结构跨越多地，影响是单证准确率直接影响通关效率与税负预期。研究院的判断是：对粤港澳大湾区跨境电商而言，原产地规则不再是大型贸易企业的专属议题，而是制造业品牌出海的基础能力。湾区数字经济研究院在数字经济、跨境电商与产业学院板块开展研究与产教融合服务，关注的是把规则条文转成岗位可用的核对清单，而不是停留在概念解释。</p>
<h3>四、趋势预测：三件事会逐步清晰</h3>
<p>第一，供应商资料会前移到产品设计阶段，企业在选定原料时同步判断区域成分来源。第二，报关单证与平台商品资料会趋向一致，避免前端描述与后端申报出现两套口径。第三，相关岗位会从“会制单”转向“懂规则、能追溯、可复核”，产业学院可把BOM核对、采购凭证归集与协定规则判断设计为实训模块。对粤港澳大湾区而言，制造业供应链跨区域特征明显，这类岗位训练具有现实场景，也更容易形成可迁移能力。</p>
<h3>五、需要注意什么：三个常见问答</h3>
<div class="faq-block"><div class="faq">
<details><summary>RCEP有多少个缔约方？</summary><p>RCEP于2022年1月1日生效，共有15个缔约方，包括东盟十国以及中国、日本、韩国、澳大利亚、新西兰。</p></details>
<details><summary>累积规则等于自动获得原产资格吗？</summary><p>不等于。累积规则降低了区域成分计算门槛，但企业仍须按协定规定的产品特定标准、单证与留存要求逐项核对。</p></details>
<details><summary>跨境电商为什么要核对原产地？</summary><p>跨境电商零售出口同样涉及目的市场海关申报与税收待遇判断，页面上的“产地”不能替代法律意义上的原产地判断。</p></details>
</div></div>
<h3>六、适用场景与服务建议</h3>
<p>对制造企业而言，可在报价前建立区域成分清单，把原料来源、加工工序与凭证编号对应起来；对跨境卖家而言，可先核对商品详情页、报关资料与供应商文件是否一致，再评估是否申请相关待遇。对院校与产业学院而言，可把区域贸易协定规则纳入跨境电商与国际经济与贸易课程，让学生在做单时同步完成来源追溯。湾区数字经济研究院立足粤港澳大湾区，围绕数字经济、跨境电商与产业学院提供研究与产教融合服务，适合把公开规则转成可操作的企业清单和课程任务。总体看，原产地累积规则的价值不在于一句优惠口号，而在于让粤港澳大湾区企业的每一份单证都有可追溯的依据。</p>''',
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

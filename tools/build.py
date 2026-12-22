#!/usr/bin/env python3
"""竑記企業官網產生器。

改網站內容：改這個檔案裡的資料，然後在 repo 根目錄執行
    python3 tools/build.py
會重新產生所有 .html、sitemap.xml 和 llms.txt。
"""
import html, json, os, pathlib

# PREVIEW_DIR 有設定時，輸出到那個資料夾，連結寫成 index.html（給預覽頁用）
ROOT = pathlib.Path(os.environ.get("PREVIEW_DIR") or pathlib.Path(__file__).resolve().parent.parent)
PREVIEW = bool(os.environ.get("PREVIEW_DIR"))
SITE = "https://hogin.com.tw"

CO = {
    "name": "竑記企業有限公司",
    "short": "竑記",
    "en": "HOGIN ENTERPRISES CO., LTD",
    "abbr": "HEC",
    "founded": "1985",
    "address": "彰化縣大村鄉擺塘村擺塘巷17-60號",
    "zip": "515",
    "tel": "04-852-1232",
    "fax": "04-852-1391",
    "mobile": "0911-759-936",
    "email": "service@hogin.com.tw",
    "line": "https://line.me/R/ti/p/@145nbpvo",
    "line_id": "@145nbpvo",
    "line_name": "竑記企業|自動化控制",
    "hours": "週一至週五 08:00–12:00、13:10–17:10",
    "hours_note": "週六、日及國定假日休息",
}

GSC = ('<meta name="google-site-verification" content="jKNwsRdk300OX5b8p4Gjp39SXgav39hesCWE8B9bj1E">\n'
       '<meta name="google-site-verification" content="j9-CY_lgwDF7T99LRwdA1so8-AtzDo_uzQRHjnWEXFo">')
BEACON = ("<!-- Cloudflare Web Analytics --><script defer src='https://static.cloudflareinsights.com/beacon.min.js' "
          "data-cf-beacon='{\"token\": \"46d110fa4f3a4c4884467b8abd5f4556\"}'></script><!-- End Cloudflare Web Analytics -->")

# ---------- 服務 ----------
SERVICES = [
    {
        "slug": "control-panels", "name": "控制箱製作", "icon": "box",
        "short": "依電壓、負載和動作需求設計配盤。可以只交箱體，也可以到現場配線、試車到好。",
        "title": "控制箱製作｜配盤設計、現場配線與試車",
        "desc": "竑記企業在彰化製作各式控制箱：依電壓、負載與動作需求設計電路與配盤，可只交箱體，也可到現場配線、測試到正常運轉。",
        "intro": [
            "控制箱是竑記最主要的工程項目。我們依照您的電壓、負載、動作說明和箱體材質規格，從電路設計、配盤、接線到通電測試一手包辦。",
            "交付方式有兩種：只做控制箱、交箱給您的師傅安裝；或由竑記的師傅到現場配線、試車，確認設備正常運轉才算完成。",
        ],
        "do": ["電路設計與元件選型", "箱內配盤、配線、線號標示", "PLC、變頻器、伺服等控制元件整合", "出廠前通電測試", "到現場配線與試車（依需求）", "舊控制箱改造、擴充"],
        "need": ["使用電壓（單相／三相、220V／380V 等）", "要控制的馬達或負載：數量、功率", "動作說明：機器要怎麼動、怎麼停", "安裝環境與箱體材質規格", "只交箱，或需要現場施工"],
        "faq": [
            ("可以只做控制箱，我們自己安裝嗎？", "可以。我們可以只製作並測試好控制箱交給您，也可以由竑記的師傅到現場配線和試車。"),
            ("詢價要提供哪些資料？", "使用電壓、要控制的馬達或負載（數量和功率）、動作說明、箱體材質規格，以及需不需要現場施工。有現場照片或舊箱體照片會更快。"),
        ],
    },
    {
        "slug": "plc-hmi", "name": "PLC 與人機程式設計", "icon": "plc",
        "short": "專用機的 PLC 控制程式和觸控人機畫面，新機設計和舊機改造都接。",
        "title": "PLC 與人機程式設計｜專用機控制、舊機改造",
        "desc": "竑記企業承接專用機 PLC 控制程式與 HMI 人機介面設計，從單機控制到整線連動，新機設計與舊機改造皆可承接。",
        "intro": [
            "從單機控制到整條產線連動，我們為各種專用機撰寫 PLC 控制程式，並規劃操作人員好上手的人機（HMI）畫面。",
            "做過的機械包括升降機、熱壓機、製管機、食品機械等。舊機台程式遺失、沒有圖面，也可以重新分析動作、重寫控制程式。",
        ],
        "do": ["PLC 控制程式設計", "HMI 觸控人機畫面規劃", "單機控制到整線連動", "舊機台程式重建、改造升級", "PLC 與機械手臂、周邊設備的資料串接", "現場除錯與調機"],
        "need": ["機器的動作流程（有影片最好）", "目前使用的 PLC、人機型號（舊機改造時）", "希望增加或修改的功能"],
        "faq": [
            ("舊機台沒有程式備份也能改嗎？", "可以。我們會到現場分析機台動作和配線，重新撰寫控制程式。"),
        ],
    },
    {
        "slug": "servo-vfd", "name": "伺服與變頻器整合", "icon": "motor",
        "short": "變頻器調速、伺服和步進定位，接上 PLC 一起控制。",
        "title": "伺服與變頻器整合｜馬達調速、定位控制",
        "desc": "竑記企業提供變頻器、伺服與步進馬達的選型、配線、參數設定與 PLC 整合，用於輸送調速、定位與定量控制。",
        "intro": [
            "馬達要調速、要準確停在定點、要定量出料，靠的是變頻器、伺服或步進系統和 PLC 的配合。",
            "我們負責選型、配線、參數設定和程式整合，讓馬達照著製程需求穩定運轉。",
        ],
        "do": ["變頻器選型、配線與參數設定", "伺服、步進馬達定位控制", "多軸控制與 PLC 整合", "輸送帶調速、定量出料等應用", "既有驅動器故障更換與調機"],
        "need": ["馬達功率、電壓", "需要的動作：調速、定位或定量", "目前使用的驅動器型號（更換時）"],
        "faq": [],
    },
    {
        "slug": "repair", "name": "設備維修與代客送修", "icon": "wrench",
        "short": "控制系統故障排除、無圖面老機台重建控制，也能幫您把設備送原廠修。",
        "title": "設備維修與代客送修｜控制系統故障排除",
        "desc": "竑記企業承接各廠牌 PLC、變頻器、伺服驅動、感測器與控制箱的故障排除與維修，可到廠檢修，也可代客送原廠或代理商維修。",
        "intro": [
            "機台突然停擺、控制元件故障、原廠不再支援，都可以找我們。我們處理各廠牌 PLC、變頻器、伺服驅動、感測器和控制箱的故障，連沒有圖面的老機台也能拆解分析、重建控制。",
            "可以請師傅到廠檢修，也可以把設備送來竑記。需要送原廠或代理商維修的零件，我們可以代為送修、追蹤進度，修好後一起處理。",
        ],
        "do": ["各廠牌 PLC、變頻器、伺服驅動故障排除", "無圖面老機台重建控制", "控制箱檢修與更換元件", "到廠維修，快速恢復生產", "代客送原廠或代理商維修"],
        "need": ["設備名稱、廠牌、型號", "故障情形（有照片或影片更好）", "到廠維修或送來竑記"],
        "process": [("報修", "LINE、電話或傳真告訴我們故障情形"), ("安排師傅", "排定到廠時間，或請您把設備送來"), ("維修與確認", "修好後請您在工單上簽名確認"), ("請款", "依工單的材料、工時開立請款")],
        "faq": [
            ("可以把壞掉的設備直接送過去嗎？", "可以。設備送來竑記，我們檢修；需要送原廠的，也可以由我們代為送修。"),
        ],
    },
    {
        "slug": "livestock", "name": "農畜牧環境控制", "icon": "fan",
        "short": "禽畜舍溫度控制、風扇群控與警報通知，並供應 54 吋風扇和溫控器。",
        "title": "農畜牧環境控制｜禽畜舍溫控、風扇群控",
        "desc": "竑記企業為禽畜舍規劃溫度控制、風扇群控與高溫警報系統，可用手機遠端查看，並供應 54 吋風扇、溫度控制器。",
        "intro": [
            "把多年的溫控經驗用在禽畜舍：溫度感測、風扇依溫度分段啟動、高溫警報，整合在一個控制系統裡。",
            "搭配遠端監控，人不在場也能用手機看舍內溫度、收到警報。風扇、溫控器等設備也可以由我們供應、安裝。",
        ],
        "do": ["禽畜舍溫控系統設計", "風扇群控與依溫度自動調節", "高溫警報與遠端通知", "54 吋風扇、溫度控制器供應與安裝"],
        "need": ["舍別與大小、風扇數量", "目前的控制方式", "需要的警報或遠端功能"],
        "faq": [],
    },
    {
        "slug": "iot-monitoring", "name": "遠端監控與設備聯網", "icon": "screen",
        "short": "把機台資料接到電腦、手機或戰情畫面，舊設備不換機也能聯網。",
        "title": "遠端監控與設備聯網｜工業 IoT、戰情畫面",
        "desc": "竑記企業將 PLC 與機台資料收集到電腦、手機或工廠戰情畫面，即時查看溫度、產量、稼動狀態與異常通知，舊設備不換機也能聯網。",
        "intro": [
            "把現場 PLC 和機台的資料收集起來，用電腦、手機或工廠的戰情畫面即時查看：溫度、產量、運轉狀態一目瞭然，異常時馬上通知。",
            "舊設備通常不必換機，加裝資料收集就能聯網。收集到的資料也能作為生產紀錄和分析使用。",
        ],
        "do": ["PLC、機台資料收集與點位規劃", "遠端監控畫面（電腦、手機）", "工廠戰情室畫面規劃與螢幕選型", "異常通知", "生產數據紀錄與趨勢"],
        "need": ["要看哪些機台、哪些數據", "機台上的 PLC 型號", "要在哪裡看：電腦、手機或現場大螢幕"],
        "faq": [
            ("舊機台也能聯網嗎？", "大多可以。只要機台有 PLC 或可加裝感測器，就能把資料接出來，不必換機。"),
        ],
    },
]

PRODUCTS = [
    ("變頻器", "依馬達功率與用途選型，可配合安裝、參數設定。"),
    ("PLC 可程式控制器", "依點數與控制需求選型，可一併撰寫程式。"),
    ("感測器", "近接開關、光電、溫度、液位等，依現場條件選用。"),
    ("54 吋風扇", "禽畜舍、廠房通風用，可搭配風扇群控。"),
    ("溫度控制器", "環境與製程溫控用，可整合進控制箱。"),
]

FAQ = [
    ("竑記企業是做什麼的？", "竑記企業有限公司是彰化大村的自動控制公司，1985 年創立，現由第二代經營。主要做控制箱製作、PLC 與人機程式、伺服與變頻器整合、設備維修、農畜牧環控和遠端監控，也銷售變頻器、PLC、感測器等設備。"),
    ("服務範圍在哪裡？", "公司在彰化縣大村鄉，以彰化和中部為主，其他地區歡迎來電討論。"),
    ("營業時間？", f"{CO['hours']}，{CO['hours_note']}。"),
    ("怎麼詢價最快？", "用 LINE 傳設備照片、型號和需求最快，也可以打電話或寄 Email。控制箱詢價請附上電壓、負載、動作說明和是否需要現場施工。"),
    ("控制箱可以只做箱體，不到現場施工嗎？", "可以。可以只交測試好的控制箱，也可以由我們到現場配線、試車。"),
    ("沒有圖面的老機台可以修嗎？", "可以。我們會到現場分析機台動作和配線，必要時重建控制程式。"),
    ("可以幫忙把設備送原廠維修嗎？", "可以。設備交給我們，需要送原廠或代理商維修的，由我們代為送修、追蹤，修好再交回。"),
    ("有在賣零件嗎？", "有。變頻器、PLC、感測器、54 吋風扇、溫度控制器等都可以詢價，也可以搭配安裝。"),
]

# ---------- 新版加入的內容 ----------
# 首頁三個入口：客人來的時候，通常是這三種狀況之一
ENTRIES = [
    ("red", "機器壞了", "故障排除、到廠維修，也能幫您送原廠修。", "services/repair.html", "看維修怎麼做"),
    ("green", "要做新的控制", "控制箱、PLC 與人機程式、伺服變頻器整合。", "services/index.html", "看服務項目"),
    ("amber", "要買料", "變頻器、PLC、感測器、風扇、溫控器。", "products.html", "看產品"),
]

# 銘牌：公司基本資料
PLATE = [("公司", "竑記企業有限公司"), ("創立", "1985 年・彰化"), ("經營", "第二代"),
         ("現場", "4 位師傅"), ("地點", "彰化縣大村鄉"), ("營業", "週一至週五")]

# 技術範例：只寫做法，不寫客戶名稱
CASES = [
    ("機械手臂資料接到人機和 PLC", "安川 YRC1000・威綸 cMT2078X・三菱 FX5U",
     "手臂控制器沒有開 Modbus，我們用樹莓派做閘道，把手臂的運轉、伺服、警報和模式狀態轉成 Modbus TCP，給人機顯示、PLC 使用。整套只走廠內網路，不上雲。"),
    ("軟管充填機對準印刷標記", "三菱 FX2N-1PG・台達 ASDA-A2 伺服",
     "旋轉軸沒有極限開關，用定位模組的原點復歸，讓感測器抓到標記後停在同一個位置，每支軟管都對準再充填。"),
    ("蠕動泵定量出料", "三菱 FX5U・力夫 LEFOO 403ST",
     "PLC 直接送脈波驅動步進式蠕動泵，依設定的量出料。"),
]

FLOW_BOX = [("告訴我們需求", "電壓、負載、動作說明、箱體規格"), ("設計與配盤", "畫電路、選元件、箱內配線與線號"),
            ("出廠前測試", "通電測試，確認每個動作"), ("現場配線試車", "需要的話，師傅到現場接線試到好")]
FLOW_REPAIR = [("報修", "LINE、電話或傳真告訴我們狀況"), ("安排師傅", "排到廠時間，或您把設備送來"),
               ("維修與確認", "修好後請您在工單上簽名"), ("請款", "依工單的材料和工時請款")]

# ---------- 圖示（線條風格） ----------
def icon(kind):
    s = 'fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
    body = {
        "box": '<rect x="9" y="5" width="30" height="38" rx="2"/><path d="M14 12h20M15 19v8M21 19v8M27 19v8M33 19v8"/><circle cx="18" cy="35" r="2.2" class="i-g"/><circle cx="24" cy="35" r="2.2" class="i-r"/><circle cx="30" cy="35" r="2.2"/>',
        "plc": '<rect x="5" y="10" width="38" height="28" rx="2"/><rect x="10" y="15" width="16" height="10" rx="1"/><path d="M12 22l4-3 3 2 5-4"/><circle cx="33" cy="17" r="1.6" class="i-g"/><circle cx="38" cy="17" r="1.6" class="i-g"/><circle cx="33" cy="23" r="1.6" class="i-r"/><path d="M10 32h28"/>',
        "motor": '<rect x="6" y="14" width="26" height="22" rx="3"/><path d="M11 14v22M16 14v22M21 14v22M26 14v22M32 21h10v8H32M12 41h16"/><circle cx="20" cy="8" r="3" class="i-r"/>',
        "wrench": '<path d="M30 6a9 9 0 0 0-8.4 12.3L7 33l7 7 14.7-14.6A9 9 0 0 0 41 17l-6 6-6-2-2-6 6-6a9 9 0 0 0-3-3z"/><circle cx="12" cy="35" r="1.5" class="i-r"/>',
        "fan": '<rect x="5" y="5" width="38" height="38" rx="3"/><circle cx="24" cy="24" r="14"/><path d="M24 24c0-7 4-10 7-7s-3 7-7 7zm0 0c6 3 6 8 2 9s-3-6-2-9zm0 0c-6 4-10 2-9-2s7-1 9 2z" class="i-gs"/>',
        "screen": '<rect x="4" y="7" width="40" height="27" rx="2"/><path d="M9 27l7-7 6 4 7-9 6 5 5-4M18 34l-2 7h16l-2-7"/><circle cx="39" cy="12" r="1.8" class="i-r"/>',
    }[kind]
    return f'<svg class="ico" viewBox="0 0 48 48" aria-hidden="true" {s}>{body}</svg>'


# 首頁主圖：階梯圖，每一條是一件事情從開始到完成
def ladder():
    rungs = [("X0", "機器故障", "X1", "師傅到廠", "Y0", "恢復運轉", 70),
             ("X2", "控制需求", "X3", "設計配盤", "Y1", "控制箱完成", 175),
             ("X4", "詢價", "X5", "選型報價", "Y2", "交貨", 280)]
    g = []
    for a, at, b, bt, c, ct, y in rungs:
        g.append(f'<path d="M40 {y}H118M152 {y}H228M262 {y}H372M418 {y}H480" class="w"/>')
        for x, addr, lab in ((118, a, at), (228, b, bt)):
            g.append(f'<path d="M{x} {y-16}v32M{x+34} {y-16}v32" class="ct"/><text x="{x+17}" y="{y-24}" class="ad">{addr}</text>'
                     f'<text x="{x+17}" y="{y+40}" class="lb">{lab}</text>')
        g.append(f'<circle cx="395" cy="{y}" r="22" class="coil"/><text x="395" y="{y+6}" class="cn">{c}</text>'
                 f'<text x="395" y="{y+48}" class="lb">{ct}</text>')
    return f"""<svg class="ladder" viewBox="0 0 520 345" role="img" aria-label="階梯圖：機器故障到恢復運轉、控制需求到控制箱完成、詢價到交貨">
<path d="M40 30V320M480 30V320" class="rail"/>
<text x="40" y="20" class="ad" text-anchor="middle">24V</text><text x="480" y="20" class="ad" text-anchor="middle">0V</text>
{''.join(g)}
</svg>"""


# ---------- 共用版面 ----------
NAV = [("services", "服務項目", "services/"), ("products", "產品", "products.html"),
       ("about", "關於竑記", "about.html"), ("faq", "常見問答", "faq.html")]


def e(s):
    return html.escape(s, quote=True)


def tel(n):
    return n.replace("-", "")


def org_ld():
    return {
        "@context": "https://schema.org", "@type": "LocalBusiness", "@id": SITE + "/#org",
        "name": CO["name"], "alternateName": [CO["short"], CO["en"], CO["abbr"]],
        "url": SITE + "/", "foundingDate": CO["founded"],
        "telephone": "+886-4-852-1232", "faxNumber": "+886-4-852-1391", "email": CO["email"],
        "address": {"@type": "PostalAddress", "streetAddress": "擺塘村擺塘巷17-60號", "addressLocality": "大村鄉",
                    "addressRegion": "彰化縣", "postalCode": CO["zip"], "addressCountry": "TW"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "12:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "13:10", "closes": "17:10"},
        ],
        "areaServed": "台灣", "sameAs": [CO["line"]],
        "knowsAbout": [s["name"] for s in SERVICES],
    }


def page(path, key, title, desc, body, ld=None):
    depth = path.count("/")
    up = "../" * depth
    canon = SITE + "/" + (path[:-10] if path.endswith("index.html") else path)
    home = up or "./"
    nav = "".join(
        f'<a href="{up + h}"{" aria-current=page" if k == key else ""}>{t}</a>' for k, t, h in NAV)
    nav += f'<a class="nav-cta" href="{up}contact.html"{" aria-current=page" if key == "contact" else ""}>聯絡我們</a>'
    lds = [org_ld()] + (ld or [])
    ldtxt = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    svc = "".join(f'<li><a href="{up}services/{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    full_title = title if key == "index" else f"{title}｜{CO['name']}"
    out = f"""<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="claude:search" content="竑記企業有限公司的公司官網，介紹控制箱製作、PLC 程式、伺服變頻器、設備維修、農畜牧環控與遠端監控。米白圖紙底、黑色銘牌標誌、紅綠黃指示燈色，首頁有 PLC 階梯圖。">
<link rel="canonical" href="{canon}">
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#15181b">
{GSC}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{CO['name']}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="zh_TW">
<link rel="icon" href="{up}images/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700;900&family=IBM+Plex+Mono:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}css/site.css">
{ldtxt}
</head>
<body>
<header class="top"><div class="wrap">
<a class="plate" href="{home}" aria-label="{CO['name']} 首頁"><span class="plate-zh">竑記企業</span><span class="plate-en">HEC・HOGIN</span></a>
<button class="menu" id="menu" aria-expanded="false" aria-controls="nav">選單</button>
<nav class="nav" id="nav" aria-label="主選單">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="foot-a"><a class="plate plate-sm" href="{home}"><span class="plate-zh">竑記企業</span><span class="plate-en">HEC・HOGIN</span></a>
<p>{CO['name']}<br>{CO['en']}<br>1985 年創立於彰化，第二代經營。</p></div>
<div><h3>服務項目</h3><ul>{svc}</ul></div>
<div><h3>聯絡</h3><ul>
<li><a href="tel:{tel(CO['tel'])}">{CO['tel']}</a>（公司）</li>
<li><a href="tel:{tel(CO['mobile'])}">{CO['mobile']}</a>（手機）</li>
<li>傳真 {CO['fax']}</li>
<li><a href="mailto:{CO['email']}">{CO['email']}</a></li>
<li><a href="{CO['line']}" target="_blank" rel="noopener">LINE {CO['line_id']}</a></li>
<li>{CO['address']}</li>
<li>{CO['hours']}</li>
</ul></div>
<p class="copy">© {CO['name']}</p>
</div></footer>
<div class="dock" aria-label="快速聯絡"><a class="d-tel" href="tel:{tel(CO['tel'])}">打電話</a><a class="d-line" href="{CO['line']}" target="_blank" rel="noopener">LINE 詢問</a></div>
<script>{{const b=document.getElementById('menu'),n=document.getElementById('nav');b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}})}}</script>
{BEACON}
</body>
</html>
"""
    if PREVIEW:
        for a, b in (('href="./"', 'href="index.html"'), ('href="../"', 'href="../index.html"'),
                     ('href="services/"', 'href="services/index.html"'), ('href="/"', 'href="index.html"'),
                     ('href="/services/"', 'href="services/index.html"'),
                     ('href="../services/"', 'href="../services/index.html"')):
            out = out.replace(a, b)
        out = out.replace(BEACON, "")
    f = ROOT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(out, encoding="utf-8")
    return canon


def head(title, lead, crumbs, tag=""):
    c = '<span aria-hidden="true">／</span>'.join(f'<a href="{h}">{t}</a>' if h else f"<span>{t}</span>" for t, h in crumbs)
    t = f'<p class="tag">{tag}</p>' if tag else ""
    return f'<section class="phead"><div class="wrap"><nav class="crumb" aria-label="目前位置">{c}</nav>{t}<h1>{title}</h1><p class="lead">{lead}</p></div></section>'


def cta(up):
    return (f'<section class="cta"><div class="wrap cta-in"><div><p class="tag">詢價・報修</p><h2>拍照傳 LINE，師傅看過就回您</h2>'
            f'<p>傳設備照片、銘牌型號和需求。上班時間（{CO["hours"]}）會回覆。</p></div>'
            f'<div class="cta-btns"><a class="btn btn-line" href="{CO["line"]}" target="_blank" rel="noopener">加 LINE 詢問</a>'
            f'<a class="btn btn-ghost" href="tel:{tel(CO["tel"])}">{CO["tel"]}</a></div></div></section>')


def svc_rows(up):
    return '<ol class="rows">' + "".join(
        f'<li><a class="row" href="{up}services/{s["slug"]}.html"><span class="no">{i:02d}</span>{icon(s["icon"])}'
        f'<span class="row-t"><b>{s["name"]}</b><span>{s["short"]}</span></span><span class="arr" aria-hidden="true">→</span></a></li>'
        for i, s in enumerate(SERVICES, 1)) + "</ol>"


def flow(steps, cls=""):
    return f'<ol class="flow {cls}">' + "".join(
        f'<li><span class="fn">{i}</span><b>{a}</b><span>{b}</span></li>' for i, (a, b) in enumerate(steps, 1)) + "</ol>"


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def faq_html(items):
    return '<div class="faq">' + "".join(
        f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items) + "</div>"


def plate_table():
    return '<dl class="spec">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in PLATE) + "</dl>"


def build():
    urls = []
    # ----- 首頁 -----
    entries = "".join(
        f'<a class="entry e-{c}" href="{h}"><span class="lamp" aria-hidden="true"></span><b>{t}</b><span>{d}</span><span class="go">{g} →</span></a>'
        for c, t, d, h, g in ENTRIES)
    cases = "".join(f'<article class="case"><p class="tag">{m}</p><h3>{t}</h3><p>{d}</p></article>' for t, m, d in CASES)
    body = f"""<section class="hero"><div class="wrap hero-in">
<div class="hero-t">
<p class="tag">彰化大村・1985 年創立・第二代經營</p>
<h1>機器要動，<br>壞了要修，<br><em>找竑記。</em></h1>
<p class="lead">控制箱、PLC 程式、伺服變頻器整合和設備維修。自己的師傅施工，做到機器能運轉才算完成。</p>
</div>
<div class="hero-art">{ladder()}</div>
<div class="hero-e"><p class="ask">您現在是哪一種狀況？</p><div class="entries">{entries}</div></div>
</div>
</section>
<section class="band"><div class="wrap split">
<div class="split-h"><p class="tag">01–06</p><h2>竑記做這六件事</h2><p>每一項都可以單獨找我們，也可以從設計、配盤、程式到現場試車一次交給竑記。</p></div>
{svc_rows('')}
</div></section>
<section class="band band-ink"><div class="wrap split">
<div class="split-h"><p class="tag">怎麼合作</p><h2>兩種最常見的流程</h2><p>做新的控制箱和報修，各自這樣走。</p></div>
<div class="flows"><div><h3>做控制箱</h3>{flow(FLOW_BOX)}</div><div><h3>機器報修</h3>{flow(FLOW_REPAIR)}</div></div>
</div></section>
<section class="band"><div class="wrap split">
<div class="split-h"><p class="tag">最近做的技術</p><h2>現場碰到的問題，這樣解決</h2><p>不寫客戶名稱，只寫做法和用的設備。</p></div>
<div class="cases">{cases}</div>
</div></section>
<section class="band band-paper"><div class="wrap split">
<div class="split-h"><p class="tag">關於竑記</p><h2>從專用機控制起家</h2>
<p>竑記 1985 年在彰化創立，替在地機械廠做專用機的自動控制，做過升降機、熱壓機、製管機、食品機械等。現在由第二代經營，也把設備聯網和遠端監控帶進工廠。</p>
<p><a class="more" href="about.html">認識竑記 →</a></p></div>
{plate_table()}
</div></section>
<section class="band"><div class="wrap split">
<div class="split-h"><p class="tag">常見問答</p><h2>客人最常問</h2><p><a class="more" href="faq.html">看全部問答 →</a></p></div>
{faq_html(FAQ[:4])}
</div></section>
{cta('')}"""
    urls.append(page("index.html", "index", f"{CO['name']}｜控制箱製作・PLC 程式・設備維修｜彰化大村",
                     "竑記企業有限公司（HOGIN、HEC）1985 年創立於彰化大村，承接控制箱製作、PLC 與人機程式設計、伺服變頻器整合、設備維修與代客送修、農畜牧環控、遠端監控，並銷售變頻器、PLC、感測器。",
                     body))

    # ----- 服務總覽 -----
    body = head("服務項目", "點進每一項，看做什麼、詢價要準備哪些資料。", [("首頁", "../"), ("服務項目", "")], "01–06") + \
        f'<section class="band"><div class="wrap">{svc_rows("../")}</div></section>' + cta("../")
    urls.append(page("services/index.html", "services", "服務項目",
                     "竑記企業的服務：控制箱製作、PLC 與人機程式設計、伺服與變頻器整合、設備維修與代客送修、農畜牧環境控制、遠端監控與設備聯網。", body))

    # ----- 各服務頁 -----
    for i, s in enumerate(SERVICES, 1):
        intro = "".join(f"<p>{p}</p>" for p in s["intro"])
        do = "".join(f"<li>{x}</li>" for x in s["do"])
        need = "".join(f"<li>{x}</li>" for x in s["need"])
        proc = ""
        if s.get("process"):
            proc = '<h2>維修流程</h2>' + flow(s["process"], "flow-light")
        elif s["slug"] == "control-panels":
            proc = '<h2>製作流程</h2>' + flow(FLOW_BOX, "flow-light")
        fq = ""
        if s["faq"]:
            fq = f'<h2>常見問題</h2>{faq_html(s["faq"])}'
        others = "".join(f'<li><a href="{o["slug"]}.html">{o["name"]}</a></li>' for o in SERVICES if o is not s)
        body = head(s["name"], s["short"], [("首頁", "../"), ("服務項目", "./"), (s["name"], "")], f"{i:02d} / 06") + f"""
<section class="band"><div class="wrap doc">
<div class="doc-main">{intro}<h2>服務內容</h2><ul class="ticks">{do}</ul>{proc}{fq}</div>
<aside class="doc-side"><div class="note"><h3>{"報修" if s["slug"]=="repair" else "詢價"}請準備</h3><ul class="checks">{need}</ul>
<a class="btn btn-line btn-block" href="{CO['line']}" target="_blank" rel="noopener">LINE 傳資料詢價</a>
<a class="btn btn-ghost-ink btn-block" href="tel:{tel(CO['tel'])}">打電話 {CO['tel']}</a></div>
<div class="others"><h3>其他服務</h3><ul>{others}</ul></div></aside>
</div></section>{cta('../')}"""
        ld = [{"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["desc"],
               "provider": {"@id": SITE + "/#org"}, "areaServed": "台灣", "url": f"{SITE}/services/{s['slug']}.html"}]
        if s["faq"]:
            ld.append(faq_ld(s["faq"]))
        urls.append(page(f"services/{s['slug']}.html", "services", s["title"], s["desc"], body, ld))

    # ----- 產品 -----
    plist = "".join(f'<li><b>{n}</b><span>{d}</span></li>' for n, d in PRODUCTS)
    body = head("產品", "控制用的設備和零件可以向竑記購買，也可以請我們搭配安裝、設定。", [("首頁", "./"), ("產品", "")], "買料") + f"""
<section class="band"><div class="wrap split">
<div class="split-h"><h2>可以詢價的品項</h2><p>傳型號、數量給我們，會回覆報價和交期。不確定選哪一型，告訴我們用途和現場條件，我們幫您選。</p></div>
<ul class="plist">{plist}</ul></div></section>{cta('')}"""
    urls.append(page("products.html", "products", "產品銷售：變頻器、PLC、感測器、風扇、溫控器",
                     "竑記企業銷售變頻器、PLC 可程式控制器、感測器、54 吋風扇與溫度控制器，可協助選型並搭配安裝、參數設定。", body))

    # ----- 關於 -----
    hist = [("1985", "於彰化創立，以專用機自動控制起家，服務在地的機械廠。"),
            ("累積經驗", "做過升降機、熱壓機、製管機、食品機械等專用機控制，也長期處理各廠牌控制系統維修。"),
            ("第二代", "第二代接手經營，把設備聯網、遠端監控帶進傳統產業。"),
            ("現在", "延伸到禽畜舍環境控制，並銷售變頻器、PLC、感測器、風扇與溫控器。")]
    body = head("關於竑記", f"{CO['name']}（{CO['en']}，{CO['abbr']}），1985 年創立於彰化大村，現由第二代經營。", [("首頁", "./"), ("關於竑記", "")], "1985–") + f"""
<section class="band"><div class="wrap doc">
<div class="doc-main">
<h2>從專用機控制起家</h2>
<p>竑記 1985 年在彰化創立，一開始替在地機械廠做專用機的自動控制，後來服務範圍慢慢擴大到控制箱製作、各廠牌控制系統維修和設備銷售。</p>
<p>現在由第二代經營。除了原本的控制箱、PLC 程式和維修，也把設備聯網、遠端監控和戰情畫面帶進工廠，並把溫控經驗用在禽畜舍。</p>
<p>竑記的工程由自己的 4 位師傅施工，從配盤、接線到現場試車都自己來。</p>
<h2>沿革</h2>{flow(hist, "flow-light flow-years")}
</div>
<aside class="doc-side">{plate_table()}</aside>
</div></section>{cta('')}"""
    urls.append(page("about.html", "about", "關於竑記：1985 年彰化創立的自動控制公司",
                     "竑記企業有限公司 1985 年創立於彰化大村，從專用機自動控制起家，現由第二代經營，承接控制箱、PLC 程式、設備維修、遠端監控與農畜牧環控。", body))

    # ----- 問答 -----
    body = head("常見問答", "詢價、服務範圍、維修和營業時間。", [("首頁", "./"), ("常見問答", "")], "Q&amp;A") + \
        f'<section class="band"><div class="wrap narrow">{faq_html(FAQ)}</div></section>' + cta("")
    urls.append(page("faq.html", "faq", "常見問答", "竑記企業常見問答：服務範圍、詢價方式、控制箱是否含施工、老機台維修、代客送修與營業時間。",
                     body, [faq_ld(FAQ)]))

    # ----- 聯絡 -----
    maps = "https://www.google.com/maps/search/?api=1&amp;query=" + html.escape(CO["address"])
    body = head("聯絡我們", "LINE 傳照片和需求最快，也歡迎來電或寄 Email。", [("首頁", "./"), ("聯絡我們", "")], "聯絡") + f"""
<section class="band"><div class="wrap contact">
<div class="c-line"><p class="tag">最快</p><h2>LINE 官方帳號</h2><p class="c-id">{CO['line_name']}<br><b>{CO['line_id']}</b></p>
<img class="qr" src="images/line-qr.png" alt="竑記企業 LINE 官方帳號 QR Code" width="180" height="180">
<a class="btn btn-line" href="{CO['line']}" target="_blank" rel="noopener">加入 LINE 好友</a></div>
<dl class="c-list">
<div><dt>公司電話</dt><dd><a href="tel:{tel(CO['tel'])}">{CO['tel']}</a></dd></div>
<div><dt>手機</dt><dd><a href="tel:{tel(CO['mobile'])}">{CO['mobile']}</a></dd></div>
<div><dt>傳真</dt><dd>{CO['fax']}</dd></div>
<div><dt>Email</dt><dd><a href="mailto:{CO['email']}">{CO['email']}</a></dd></div>
<div><dt>地址</dt><dd>{CO['address']}<br><a class="more" href="{maps}" target="_blank" rel="noopener">在 Google 地圖開啟 →</a></dd></div>
<div><dt>營業時間</dt><dd>{CO['hours']}<br><small>{CO['hours_note']}</small></dd></div>
</dl>
</div></section>"""
    urls.append(page("contact.html", "contact", "聯絡我們",
                     f"竑記企業聯絡方式：電話 {CO['tel']}、手機 {CO['mobile']}、傳真 {CO['fax']}、Email {CO['email']}、LINE，地址{CO['address']}，{CO['hours']}。",
                     body))

    # ----- 404 -----
    page("404.html", "", "找不到這個頁面", "找不到這個頁面。",
         head("找不到這個頁面", "這個網址可能已經移除。可以回到首頁或服務項目。", [("首頁", "/"), ("找不到頁面", "")], "404") +
         f'<section class="band"><div class="wrap"><a class="btn btn-red" href="/">回首頁</a> <a class="btn btn-ghost-ink" href="/services/">服務項目</a></div></section>')

    # sitemap
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"  <url><loc>{u}</loc></url>" for u in urls]
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")

    # llms.txt：給 AI 搜尋讀的公司摘要
    L = [f"# {CO['name']}（{CO['en']}，{CO['abbr']}）", "",
         f"> 彰化縣大村鄉的工業自動控制公司，{CO['founded']} 年創立，現由第二代經營。承接控制箱製作、PLC 與人機程式設計、伺服與變頻器整合、設備維修與代客送修、農畜牧環境控制、遠端監控與設備聯網，並銷售變頻器、PLC、感測器、54 吋風扇與溫度控制器。", "",
         "## 聯絡", f"- 地址：{CO['address']}", f"- 電話：{CO['tel']}", f"- 傳真：{CO['fax']}", f"- 手機：{CO['mobile']}",
         f"- Email：{CO['email']}", f"- LINE 官方帳號：{CO['line_name']}（{CO['line_id']}）{CO['line']}", f"- 營業時間：{CO['hours']}（{CO['hours_note']}）", "",
         "## 服務"] + [f"- [{s['name']}]({SITE}/services/{s['slug']}.html)：{s['desc']}" for s in SERVICES] + [
         "", "## 技術範例"] + [f"- {t}（{m}）：{d}" for t, m, d in CASES] + [
         "", "## 其他頁面", f"- [產品銷售]({SITE}/products.html)", f"- [關於竑記]({SITE}/about.html)",
         f"- [常見問答]({SITE}/faq.html)", f"- [聯絡我們]({SITE}/contact.html)", ""]
    (ROOT / "llms.txt").write_text("\n".join(L), encoding="utf-8")
    print("built", len(urls), "pages")


if __name__ == "__main__":
    build()

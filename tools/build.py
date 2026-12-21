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

# ---------- 圖示 ----------
ICONS = {
    "box": '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="8" y="4" width="32" height="40" rx="3" fill="#d9dad4" stroke="#1d2226" stroke-width="2.5"/><rect x="13" y="10" width="22" height="5" fill="#8b9196"/><rect x="14" y="20" width="5" height="9" fill="#fff" stroke="#1d2226" stroke-width="1.5"/><rect x="21.5" y="20" width="5" height="9" fill="#fff" stroke="#1d2226" stroke-width="1.5"/><rect x="29" y="20" width="5" height="9" fill="#fff" stroke="#1d2226" stroke-width="1.5"/><circle cx="17" cy="37" r="2.6" fill="#2fa84f"/><circle cx="24" cy="37" r="2.6" fill="#cf2a1f"/><circle cx="31" cy="37" r="2.6" fill="#e8b10c"/></svg>',
    "plc": '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="4" y="10" width="40" height="28" rx="3" fill="#2b3237" stroke="#1d2226" stroke-width="2.5"/><rect x="9" y="15" width="18" height="11" rx="1.5" fill="#4fb3d9"/><path d="M11 23l4-4 3 3 5-5" fill="none" stroke="#fff" stroke-width="1.8"/><circle cx="33" cy="17" r="1.8" fill="#2fa84f"/><circle cx="38" cy="17" r="1.8" fill="#2fa84f"/><circle cx="33" cy="23" r="1.8" fill="#cf2a1f"/><circle cx="38" cy="23" r="1.8" fill="#e8b10c"/><rect x="9" y="30" width="30" height="4" fill="#8b9196"/></svg>',
    "motor": '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="6" y="14" width="28" height="22" rx="4" fill="#8b9196" stroke="#1d2226" stroke-width="2.5"/><path d="M10 14v22M15 14v22M20 14v22M25 14v22" stroke="#6a7075" stroke-width="2"/><rect x="34" y="21" width="10" height="8" fill="#cfd1cc" stroke="#1d2226" stroke-width="2"/><rect x="10" y="36" width="20" height="5" fill="#1d2226"/><circle cx="20" cy="9" r="4" fill="#cf2a1f"/></svg>',
    "wrench": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M30 6a10 10 0 0 0-9 14L6 35l7 7 15-15a10 10 0 0 0 14-9l-6 6-6-2-2-6z" fill="#8b9196" stroke="#1d2226" stroke-width="2.5" stroke-linejoin="round"/><circle cx="11" cy="37" r="2" fill="#1d2226"/><circle cx="38" cy="38" r="6" fill="#cf2a1f"/><path d="M35 38h6M38 35v6" stroke="#fff" stroke-width="2"/></svg>',
    "fan": '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="4" y="4" width="40" height="40" rx="4" fill="#d9dad4" stroke="#1d2226" stroke-width="2.5"/><circle cx="24" cy="24" r="15" fill="#fff" stroke="#1d2226" stroke-width="2"/><path d="M24 24c0-8 4-11 8-8s-4 8-8 8zm0 0c7 4 7 9 2 10s-3-7-2-10zm0 0c-7 4-11 2-10-3s8-1 10 3z" fill="#4f8f3a"/><circle cx="24" cy="24" r="2.5" fill="#1d2226"/></svg>',
    "screen": '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="3" y="7" width="42" height="28" rx="3" fill="#2b3237" stroke="#1d2226" stroke-width="2.5"/><path d="M8 28l7-8 6 5 7-10 6 6 6-5" fill="none" stroke="#4fb3d9" stroke-width="2.2"/><circle cx="40" cy="12" r="2.4" fill="#cf2a1f"/><path d="M18 35l-3 7h18l-3-7" fill="#8b9196" stroke="#1d2226" stroke-width="2"/></svg>',
}

# 首頁主視覺：打開門的控制箱
HERO = """<svg viewBox="0 0 560 600" role="img" aria-label="打開門的控制箱，箱內有斷路器、電磁接觸器、PLC、變頻器和端子台">
<defs>
<linearGradient id="cab" x1="0" x2="1"><stop offset="0" stop-color="#d4d5cf"/><stop offset="1" stop-color="#bfc1bb"/></linearGradient>
<linearGradient id="plate" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2efe6"/><stop offset="1" stop-color="#dcd7c9"/></linearGradient>
<linearGradient id="door" x1="0" x2="1"><stop offset="0" stop-color="#a9aba5"/><stop offset="1" stop-color="#cfd0ca"/></linearGradient>
</defs>
<ellipse cx="300" cy="582" rx="250" ry="14" fill="#0e1113"/>
<rect x="150" y="20" width="380" height="555" rx="8" fill="url(#cab)"/>
<rect x="150" y="20" width="380" height="555" rx="8" fill="none" stroke="#8d908a" stroke-width="3"/>
<rect x="172" y="42" width="336" height="510" rx="3" fill="url(#plate)"/>
<rect x="172" y="42" width="336" height="510" rx="3" fill="none" stroke="#b5b1a3" stroke-width="2"/>
<g fill="#9aa0a4" stroke="#7d8387" stroke-width="2">
<rect x="186" y="56" width="308" height="20" rx="2"/><rect x="186" y="186" width="308" height="20" rx="2"/><rect x="186" y="330" width="308" height="20" rx="2"/><rect x="186" y="472" width="308" height="20" rx="2"/>
<rect x="186" y="76" width="18" height="396"/><rect x="476" y="76" width="18" height="396"/>
</g>
<g stroke="#5e6468" stroke-width="1"><path d="M196 60v12M216 60v12M236 60v12M256 60v12M276 60v12M296 60v12M316 60v12M336 60v12M356 60v12M376 60v12M396 60v12M416 60v12M436 60v12M456 60v12M476 60v12"/></g>
<rect x="210" y="122" width="262" height="8" fill="#b6b9b4"/>
<g>
<rect x="220" y="94" width="26" height="62" rx="2" fill="#fafaf7" stroke="#6f7470" stroke-width="2"/><rect x="226" y="114" width="14" height="18" fill="#1d2226"/>
<rect x="250" y="94" width="26" height="62" rx="2" fill="#fafaf7" stroke="#6f7470" stroke-width="2"/><rect x="256" y="114" width="14" height="18" fill="#1d2226"/>
<rect x="280" y="94" width="26" height="62" rx="2" fill="#fafaf7" stroke="#6f7470" stroke-width="2"/><rect x="286" y="114" width="14" height="18" fill="#1d2226"/>
<rect x="310" y="94" width="40" height="62" rx="2" fill="#fafaf7" stroke="#6f7470" stroke-width="2"/><rect x="320" y="112" width="20" height="22" fill="#cf2a1f"/>
</g>
<g>
<rect x="364" y="92" width="44" height="66" rx="3" fill="#8f9592" stroke="#5f6562" stroke-width="2"/><rect x="372" y="100" width="28" height="16" fill="#3f8f4f"/><rect x="374" y="124" width="24" height="26" fill="#6f7572"/>
<rect x="416" y="92" width="44" height="66" rx="3" fill="#8f9592" stroke="#5f6562" stroke-width="2"/><rect x="424" y="100" width="28" height="16" fill="#3f8f4f"/><rect x="426" y="124" width="24" height="26" fill="#6f7572"/>
</g>
<rect x="210" y="262" width="262" height="8" fill="#b6b9b4"/>
<g>
<rect x="216" y="220" width="150" height="96" rx="4" fill="#2b3237" stroke="#14181b" stroke-width="2"/>
<rect x="226" y="230" width="44" height="76" rx="2" fill="#3a4248"/>
<g fill="#2fd16a"><circle cx="284" cy="238" r="3"/><circle cx="294" cy="238" r="3"/><circle cx="304" cy="238" r="3"/><circle cx="314" cy="238" r="3"/></g>
<g fill="#ff9d2e"><circle cx="284" cy="252" r="3"/><circle cx="304" cy="252" r="3"/><circle cx="334" cy="252" r="3"/></g>
<rect x="280" y="268" width="76" height="38" rx="2" fill="#20262a"/>
<g stroke="#8b9196" stroke-width="2"><path d="M286 268v-6M296 268v-6M306 268v-6M316 268v-6M326 268v-6M336 268v-6M346 268v-6"/></g>
</g>
<g>
<rect x="384" y="216" width="80" height="104" rx="5" fill="#3d4449" stroke="#14181b" stroke-width="2"/>
<rect x="394" y="228" width="60" height="22" rx="2" fill="#0d2a1f"/>
<text x="424" y="244" text-anchor="middle" font-family="monospace" font-size="15" fill="#47f08a">60.0</text>
<g fill="#5d656b"><rect x="396" y="260" width="16" height="10" rx="2"/><rect x="416" y="260" width="16" height="10" rx="2"/><rect x="436" y="260" width="16" height="10" rx="2"/></g>
<circle cx="424" cy="294" r="12" fill="#5d656b" stroke="#22282c" stroke-width="2"/>
</g>
<rect x="210" y="410" width="262" height="8" fill="#b6b9b4"/>
<g>
<rect x="216" y="372" width="46" height="70" rx="3" fill="#8f9592" stroke="#5f6562" stroke-width="2"/><rect x="224" y="380" width="30" height="16" fill="#3f8f4f"/>
<rect x="268" y="372" width="46" height="70" rx="3" fill="#8f9592" stroke="#5f6562" stroke-width="2"/><rect x="276" y="380" width="30" height="16" fill="#3f8f4f"/>
</g>
<g>
<rect x="326" y="388" width="148" height="44" fill="#c5c8c4"/>
<g fill="#7f868b"><rect x="330" y="392" width="8" height="36"/><rect x="342" y="392" width="8" height="36"/><rect x="354" y="392" width="8" height="36"/><rect x="366" y="392" width="8" height="36"/></g>
<g fill="#3c6fc0"><rect x="378" y="392" width="8" height="36"/><rect x="390" y="392" width="8" height="36"/><rect x="402" y="392" width="8" height="36"/></g>
<g fill="#7f868b"><rect x="414" y="392" width="8" height="36"/><rect x="426" y="392" width="8" height="36"/><rect x="438" y="392" width="8" height="36"/><rect x="450" y="392" width="8" height="36"/><rect x="462" y="392" width="8" height="36"/></g>
</g>
<g fill="none" stroke-width="3" stroke-linecap="round">
<path d="M233 156v30" stroke="#1d2226"/><path d="M263 156v30" stroke="#1d2226"/><path d="M293 156v30" stroke="#1d2226"/>
<path d="M386 158v28" stroke="#2c62c4"/><path d="M438 158v28" stroke="#2c62c4"/>
<path d="M290 316v14" stroke="#cf2a1f"/><path d="M320 316v14" stroke="#2c62c4"/>
<path d="M424 320v10" stroke="#1d2226"/>
<path d="M239 442v30" stroke="#1d2226"/><path d="M291 442v30" stroke="#1d2226"/>
<path d="M382 432v40" stroke="#2c62c4"/><path d="M406 432v40" stroke="#2c62c4"/><path d="M346 432v40" stroke="#1d2226"/>
</g>
<g font-family="Noto Sans TC,sans-serif" font-size="15" font-weight="700" fill="#1d2226">
<text x="250" y="174" text-anchor="middle" paint-order="stroke" stroke="#f2efe6" stroke-width="5">斷路器</text>
<text x="412" y="178" text-anchor="middle" paint-order="stroke" stroke="#f2efe6" stroke-width="5">電磁接觸器</text>
<text x="291" y="306" text-anchor="middle" fill="#fff">PLC</text>
<text x="424" y="342" text-anchor="middle" paint-order="stroke" stroke="#f2efe6" stroke-width="5">變頻器</text>
<text x="400" y="458" text-anchor="middle" paint-order="stroke" stroke="#f2efe6" stroke-width="5">端子台</text>
</g>
<path d="M150 30 L40 70 L40 545 L150 565 Z" fill="url(#door)" stroke="#8d908a" stroke-width="3" stroke-linejoin="round"/>
<path d="M58 88 L136 62 L136 530 L58 516 Z" fill="#b8bab4" opacity=".55"/>
<g>
<ellipse cx="80" cy="150" rx="11" ry="13" fill="#2fa84f" stroke="#1d2226" stroke-width="2"/>
<ellipse cx="110" cy="141" rx="11" ry="13" fill="#cf2a1f" stroke="#1d2226" stroke-width="2"/>
<ellipse cx="80" cy="200" rx="11" ry="13" fill="#e8b10c" stroke="#1d2226" stroke-width="2"/>
<ellipse cx="110" cy="193" rx="13" ry="15" fill="#3a4248" stroke="#1d2226" stroke-width="2"/><path d="M110 182v22" stroke="#fff" stroke-width="3"/>
<ellipse cx="95" cy="290" rx="24" ry="27" fill="#e8b10c" stroke="#1d2226" stroke-width="2"/><ellipse cx="95" cy="290" rx="15" ry="17" fill="#cf2a1f" stroke="#7c1611" stroke-width="2"/>
<rect x="66" y="356" width="58" height="40" rx="3" fill="#f3f3ef" stroke="#6f7470" stroke-width="2"/>
<path d="M72 368h46M72 378h34M72 388h40" stroke="#9aa0a4" stroke-width="2"/>
</g>
<g font-family="Noto Sans TC,sans-serif" font-size="13" font-weight="700" fill="#1d2226"><text x="95" y="334" text-anchor="middle">緊急停止</text></g>
<rect x="138" y="270" width="8" height="46" rx="3" fill="#5c6166"/>
</svg>"""

# ---------- 共用版面 ----------
NAV = [("index", "首頁", ""), ("services", "服務項目", "services/"), ("products", "產品銷售", "products.html"),
       ("about", "關於竑記", "about.html"), ("faq", "常見問答", "faq.html")]


def e(s):
    return html.escape(s, quote=True)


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
        f'<a href="{home if k == "index" else up + h}"{" aria-current=page" if k == key else ""}>{t}</a>'
        for k, t, h in NAV)
    nav += f'<a class="cta" href="{up}contact.html"{" aria-current=page" if key == "contact" else ""}>聯絡我們</a>'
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
<meta name="claude:search" content="竑記企業有限公司的公司官網，介紹控制箱製作、PLC 程式、伺服變頻器、設備維修、農畜牧環控與遠端監控等服務。深灰頁首、紅色重點色，首頁有打開門的控制箱插圖。">
<link rel="canonical" href="{canon}">
<meta name="description" content="{e(desc)}">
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
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;700;800&family=Red+Hat+Display:wght@500;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}css/site.css">
{ldtxt}
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{home}"><span class="mark">{CO['abbr']}</span><span><b>{CO['name']}</b><small>{CO['en']}</small></span></a>
<button class="menu" id="menu" aria-expanded="false" aria-controls="nav">選單</button>
<nav class="nav" id="nav" aria-label="主選單">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="foot"><div class="wrap">
<div><h3>{CO['name']}</h3><p>{CO['en']}<br>1985 年創立於彰化，第二代經營。控制箱、PLC 程式、伺服變頻器整合、設備維修、農畜牧環控與遠端監控。</p></div>
<div><h3>服務項目</h3><ul>{svc}</ul></div>
<div><h3>聯絡資訊</h3><ul>
<li>地址：{CO['address']}</li>
<li>電話：<a href="tel:{CO['tel'].replace('-', '')}">{CO['tel']}</a></li>
<li>傳真：{CO['fax']}</li>
<li>手機：<a href="tel:{CO['mobile'].replace('-', '')}">{CO['mobile']}</a></li>
<li>Email：<a href="mailto:{CO['email']}">{CO['email']}</a></li>
<li><a href="{CO['line']}" target="_blank" rel="noopener">LINE 線上詢問</a></li>
<li>營業時間：{CO['hours']}</li>
</ul></div>
<p class="copy">© {CO['name']} {CO['en']}</p>
</div></footer>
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
    f = ROOT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(out, encoding="utf-8")
    return canon


def head(title, lead, crumbs, up):
    c = " › ".join(f'<a href="{h}">{t}</a>' if h else t for t, h in crumbs)
    return f'<section class="head"><div class="wrap"><div class="crumb">{c}</div><h1>{title}</h1><p class="lead">{lead}</p></div></section>'


def cta(up):
    return (f'<section class="band dark"><div class="wrap"><h2>有設備要做、要修，先傳 LINE 給我們</h2>'
            f'<p class="lead">傳設備照片、型號和需求，師傅看過後回覆您。也可以直接來電 {CO["tel"]}。</p>'
            f'<div class="btns"><a class="btn red" href="{CO["line"]}" target="_blank" rel="noopener">LINE 線上詢問</a>'
            f'<a class="btn line" href="{up}contact.html">所有聯絡方式</a></div></div></section>')


def cards(up):
    return '<div class="grid">' + "".join(
        f'<a class="card" href="{up}services/{s["slug"]}.html">{ICONS[s["icon"]]}<h3>{s["name"]}</h3><p>{s["short"]}</p><span class="more">了解{s["name"]} →</span></a>'
        for s in SERVICES) + "</div>"


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def faq_html(items):
    return "".join(f'<details><summary>{e(q)}</summary><div class="a"><p>{e(a)}</p></div></details>' for q, a in items)


def build():
    urls = []
    # 首頁
    body = f"""<section class="hero"><div class="wrap">
<div>
<p class="kicker">彰化大村・1985 年創立・第二代經營</p>
<h1>控制箱、PLC 程式、設備維修，交給竑記</h1>
<p class="lead">竑記企業有限公司做工業自動控制：從控制箱配盤、PLC 與人機程式、伺服變頻器整合，到機台故障維修、農畜牧環控和遠端監控，自己的師傅做到現場可以運轉。</p>
<div class="btns"><a class="btn red" href="{CO['line']}" target="_blank" rel="noopener">LINE 線上詢問</a><a class="btn line" href="services/">看服務項目</a></div>
<div class="facts"><span><b>1985</b>彰化創立</span><span><b>{CO['tel']}</b>公司電話</span><span><b>08:00–17:10</b>週一至週五</span></div>
</div>
{HERO}
</div></section>
<section class="band"><div class="wrap">
<h2>竑記做這六件事</h2>
<p class="lead">每一項都可以單獨找我們，也可以從設計、配盤、程式到現場試車一次交給竑記。</p>
{cards('')}
</div></section>
<section class="band grey"><div class="wrap cols">
<div>
<h2>自己的師傅，做到能運轉才算完成</h2>
<p>竑記 1985 年在彰化創立，從專用機的自動控制起家，現在由第二代經營。我們做過升降機、熱壓機、製管機、食品機械等各種專用機的控制，也長期替工廠處理機台故障。</p>
<p>近年把設備聯網、遠端監控帶進傳統產業，並把溫控經驗延伸到禽畜舍環境控制。</p>
<p><a href="about.html">認識竑記 →</a></p>
</div>
<div class="side"><h3>也有在賣設備</h3><ul class="ticks">{''.join(f'<li>{n}</li>' for n, _ in PRODUCTS)}</ul><a href="products.html">產品銷售 →</a></div>
</div></section>
<section class="band"><div class="wrap"><h2>常見問題</h2>{faq_html(FAQ[:4])}<p><a href="faq.html">看全部問答 →</a></p></div></section>
{cta('')}"""
    urls.append(page("index.html", "index", f"{CO['name']}｜控制箱製作・PLC 程式・設備維修｜彰化大村",
                     "竑記企業有限公司（HOGIN、HEC）1985 年創立於彰化大村，承接控制箱製作、PLC 與人機程式設計、伺服變頻器整合、設備維修與代客送修、農畜牧環控、遠端監控，並銷售變頻器、PLC、感測器。",
                     body))

    # 服務總覽
    body = head("服務項目", "竑記提供的六項服務。點進去看每一項做什麼、詢價要準備哪些資料。", [("首頁", "../"), ("服務項目", "")], "../") + \
        f'<section class="band"><div class="wrap">{cards("../")}</div></section>' + cta("../")
    urls.append(page("services/index.html", "services", "服務項目",
                     "竑記企業的服務：控制箱製作、PLC 與人機程式設計、伺服與變頻器整合、設備維修與代客送修、農畜牧環境控制、遠端監控與設備聯網。", body))

    # 各服務頁
    for s in SERVICES:
        intro = "".join(f"<p>{p}</p>" for p in s["intro"])
        do = "".join(f"<li>{x}</li>" for x in s["do"])
        need = "".join(f"<li>{x}</li>" for x in s["need"])
        proc = ""
        if s.get("process"):
            proc = '<h2>維修流程</h2><ol class="steps">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in s["process"]) + "</ol>"
        fq = ""
        if s["faq"]:
            fq = f'<section class="band grey"><div class="wrap"><h2>{s["name"]}常見問題</h2>{faq_html(s["faq"])}</div></section>'
        others = "".join(f'<li><a href="{o["slug"]}.html">{o["name"]}</a></li>' for o in SERVICES if o is not s)
        body = head(s["name"], s["short"], [("首頁", "../"), ("服務項目", "./"), (s["name"], "")], "../") + f"""
<section class="band"><div class="wrap cols">
<div>{intro}<h2>服務內容</h2><ul class="ticks">{do}</ul>{proc}</div>
<aside class="side"><h3>詢價請準備</h3><ul class="ticks">{need}</ul>
<div class="btns"><a class="btn red" href="{CO['line']}" target="_blank" rel="noopener">LINE 傳資料詢價</a></div>
<p style="margin-top:14px">電話 <a href="tel:{CO['tel'].replace('-', '')}">{CO['tel']}</a></p>
<h3>其他服務</h3><ul>{others}</ul></aside>
</div></section>{fq}{cta('../')}"""
        ld = [{"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["desc"],
               "provider": {"@id": SITE + "/#org"}, "areaServed": "台灣", "url": f"{SITE}/services/{s['slug']}.html"}]
        if s["faq"]:
            ld.append(faq_ld(s["faq"]))
        urls.append(page(f"services/{s['slug']}.html", "services", s["title"], s["desc"], body, ld))

    # 產品
    plist = "".join(f'<div class="card"><h3>{n}</h3><p>{d}</p></div>' for n, d in PRODUCTS)
    body = head("產品銷售", "控制用的設備和零件可以向竑記購買，也可以請我們搭配安裝、設定。", [("首頁", "./"), ("產品銷售", "")], "") + f"""
<section class="band"><div class="wrap"><div class="grid">{plist}</div>
<p style="margin-top:24px">需要的型號、數量傳給我們，會回覆報價和交期。不確定要選哪一型，告訴我們用途和現場條件，我們幫您選。</p></div></section>{cta('')}"""
    urls.append(page("products.html", "products", "產品銷售：變頻器、PLC、感測器、風扇、溫控器",
                     "竑記企業銷售變頻器、PLC 可程式控制器、感測器、54 吋風扇與溫度控制器，可協助選型並搭配安裝、參數設定。", body))

    # 關於
    hist = [("1985", "於彰化創立，以專用機自動控制起家，服務在地的機械廠。"),
            ("累積經驗", "做過升降機、熱壓機、製管機、食品機械等專用機控制，也長期處理各廠牌控制系統維修。"),
            ("第二代", "第二代接手經營，把設備聯網、遠端監控帶進傳統產業。"),
            ("現在", "延伸到禽畜舍環境控制，並銷售變頻器、PLC、感測器、風扇與溫控器。")]
    body = head("關於竑記", f"{CO['name']}（{CO['en']}，{CO['abbr']}），1985 年創立於彰化大村，現由第二代經營。", [("首頁", "./"), ("關於竑記", "")], "") + f"""
<section class="band"><div class="wrap cols">
<div>
<h2>從專用機控制起家</h2>
<p>竑記 1985 年在彰化創立，一開始替在地機械廠做專用機的自動控制，後來服務範圍慢慢擴大到控制箱製作、各廠牌控制系統維修和設備銷售。</p>
<p>現在由第二代經營。除了原本的控制箱、PLC 程式和維修，也把設備聯網、遠端監控和戰情畫面帶進工廠，並把溫控經驗用在禽畜舍。</p>
<p>竑記的工程由自己的師傅施工，從配盤、接線到現場試車都自己來。</p>
<h2>沿革</h2>
<ol class="steps">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in hist)}</ol>
</div>
<aside class="side"><h3>公司資料</h3><dl class="contact" style="display:block">
<dt>公司名稱</dt><dd>{CO['name']}</dd><dt>英文名稱</dt><dd>{CO['en']}</dd><dt>創立</dt><dd>1985 年</dd>
<dt>地址</dt><dd>{CO['address']}</dd><dt>營業時間</dt><dd>{CO['hours']}</dd></dl></aside>
</div></section>{cta('')}"""
    urls.append(page("about.html", "about", "關於竑記：1985 年彰化創立的自動控制公司",
                     "竑記企業有限公司 1985 年創立於彰化大村，從專用機自動控制起家，現由第二代經營，承接控制箱、PLC 程式、設備維修、遠端監控與農畜牧環控。", body))

    # 問答
    body = head("常見問答", "詢價、服務範圍、維修和營業時間的常見問題。", [("首頁", "./"), ("常見問答", "")], "") + \
        f'<section class="band"><div class="wrap">{faq_html(FAQ)}</div></section>' + cta("")
    urls.append(page("faq.html", "faq", "常見問答", "竑記企業常見問答：服務範圍、詢價方式、控制箱是否含施工、老機台維修、代客送修與營業時間。",
                     body, [faq_ld(FAQ)]))

    # 聯絡
    body = head("聯絡我們", "LINE 傳照片和需求最快，也歡迎來電或寄 Email。", [("首頁", "./"), ("聯絡我們", "")], "") + f"""
<section class="band"><div class="wrap contact">
<div class="side" style="position:static"><dl>
<dt>公司電話</dt><dd><a href="tel:{CO['tel'].replace('-', '')}">{CO['tel']}</a></dd>
<dt>手機</dt><dd><a href="tel:{CO['mobile'].replace('-', '')}">{CO['mobile']}</a></dd>
<dt>傳真</dt><dd>{CO['fax']}</dd>
<dt>Email</dt><dd><a href="mailto:{CO['email']}">{CO['email']}</a></dd>
</dl></div>
<div class="side" style="position:static"><dl>
<dt>地址</dt><dd>{CO['address']}</dd>
<dt>營業時間</dt><dd>{CO['hours']}<br><span style="font-weight:400;font-size:15px">{CO['hours_note']}</span></dd>
</dl><a class="btn line" style="color:var(--ink)" href="https://www.google.com/maps/search/?api=1&amp;query={html.escape(CO['address'])}" target="_blank" rel="noopener">在 Google 地圖開啟</a></div>
<div class="side" style="position:static"><h3>LINE 線上詢問</h3><p>{CO['line_name']}　{CO['line_id']}</p><img class="qr" src="images/line-qr.png" alt="竑記企業 LINE 官方帳號 QR Code" width="180" height="180"><div class="btns"><a class="btn red" href="{CO['line']}" target="_blank" rel="noopener">加入 LINE 好友</a></div></div>
</div></section>"""
    urls.append(page("contact.html", "contact", "聯絡我們",
                     f"竑記企業聯絡方式：電話 {CO['tel']}、手機 {CO['mobile']}、傳真 {CO['fax']}、Email {CO['email']}、LINE，地址{CO['address']}，{CO['hours']}。",
                     body))

    # 404
    page("404.html", "", "找不到這個頁面", "找不到這個頁面。",
         head("找不到這個頁面", "這個網址可能已經移除。可以從下面回到首頁或服務項目。", [("首頁", "/"), ("找不到頁面", "")], "/") +
         f'<section class="band"><div class="wrap"><div class="btns"><a class="btn red" href="/">回首頁</a><a class="btn line" href="/services/">服務項目</a></div></div></section>')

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
         "", "## 其他頁面", f"- [產品銷售]({SITE}/products.html)", f"- [關於竑記]({SITE}/about.html)",
         f"- [常見問答]({SITE}/faq.html)", f"- [聯絡我們]({SITE}/contact.html)", ""]
    (ROOT / "llms.txt").write_text("\n".join(L), encoding="utf-8")
    print("built", len(urls), "pages")


if __name__ == "__main__":
    build()

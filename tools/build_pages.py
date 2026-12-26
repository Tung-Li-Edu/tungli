#!/usr/bin/env python3
"""
東立官網：產生課程頁、文章頁和 sitemap.xml

用法：在 repo 根目錄執行  python3 tools/build_pages.py
要改內容：改下面 COURSES / ARTICLES 的文字，再執行一次。
之後如果綁了自己的網域，只要改 SITE 再執行一次。
"""
import json, os, html, datetime

SITE = "https://tung-li-edu.github.io/tungli/"   # 綁自己網域後改這裡，例如 "https://www.tungli.com.tw/"
LINE = "https://lin.ee/MQ1MJJx"
TEL = "02-2627-1757"
TEL_URI = "tel:0226271757"
FB = "https://www.facebook.com/ToriLiberalArts/"
YT = "https://www.youtube.com/@donglicramscool"
ADDRESS = "臺北市內湖區文德路240號2樓"
PLACE = "霸味薑母鴨內湖旗艦店樓上・捷運文德站約 450 公尺・內湖國中約 290 公尺"
TODAY = datetime.date.today().isoformat()

ORG = {
    "@type": ["EducationalOrganization", "LocalBusiness"],
    "@id": SITE + "#org",
    "name": "東立文理短期補習班",
    "alternateName": ["東立文理補習班", "東立補習班"],
    "url": SITE,
    "logo": SITE + "assets/logo-big.png",
    "image": SITE + "assets/logo-big.png",
    "description": "內湖文德路的補習班（霸味薑母鴨內湖旗艦店樓上，近捷運文德站），2014 年立案。薇閣專班、小六升私中課程、匡衡計畫夜自習、家教班。",
    "telephone": "+886-2-2627-1757",
    "email": "th26271757@gmail.com",
    "foundingDate": "2014",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "文德路240號2樓",
        "addressLocality": "內湖區",
        "addressRegion": "臺北市",
        "postalCode": "114",
        "addressCountry": "TW",
    },
    "areaServed": "臺北市內湖區",
    "geo": {"@type": "GeoCoordinates", "latitude": 25.0787975, "longitude": 121.5887115},
    "hasMap": "https://www.google.com/maps/place/?q=place_id:ChIJ0X_N7lmrQjQRIAj0uYxi5Dg",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday"], "opens": "14:00", "closes": "21:30"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:30", "closes": "22:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "08:30", "closes": "19:30"},
    ],
    "sameAs": [FB, LINE, YT],
    "employee": [
        {"@type": "Person", "name": "姜主任", "jobTitle": "數學主任", "alumniOf": "國立臺灣師範大學（數學碩士）"},
        {"@type": "Person", "name": "胡主任", "jobTitle": "數學主任", "alumniOf": "國立成功大學（數學碩士）"},
        {"@type": "Person", "name": "Rich 主任", "jobTitle": "數學・社會科主任", "alumniOf": "國立政治大學（會計、風管雙學士）"},
    ],
}

# ---------------------------------------------------------------- 課程頁
COURSES = [
    dict(
        slug="wego", name="薇閣專班", en="WEGO",
        color="#C8643B,#D9824F",
        title="薇閣專班｜內湖東立文理補習班・薇閣國中高中段考複習",
        desc="東立薇閣專班：給薇閣國中、高中學生，進度跟著學校走，照薇閣段考出題方式複習。國中數學、理化、社會，高中數學、物理、化學，九年級直升與段考考前衝刺班。",
        lead="給薇閣國中、高中的學生。進度跟著學校走，複習照薇閣段考的出題方式準備。達人中學另有<a href=\"talent.html\" style=\"color:#fff;text-decoration:underline\">達人專班</a>。",
        cards="wego",
        honor=[dict(h="115-1 薇閣第二次段考榮譽榜",
                   imgs=[("assets/results/wego-115-1-2-junior.jpg", 1302, 1844, "115-1 薇閣第二次段考國中榮譽榜：校排第 4 名，單科滿分 3 位", "國中榮譽榜"),
                         ("assets/results/wego-115-1-2-senior.jpg", 1302, 1844, "115-1 薇閣第二次段考高中榮譽榜：高一校排第 15 名，物理兩位滿分", "高中榮譽榜")],
                   p="國中<b>校排第 4 名</b>、高中<b>校排第 15 名</b>，單科滿分 100 分<b>高達 5 位</b>，恭喜！"),
               dict(h="115-1 薇閣第一次段考榮譽榜",
                   imgs=[("assets/results/wego-115-1-1-rank.jpg", 1302, 1846, "115-1 薇閣第一次段考國中榮譽榜：校排榜前 100 名", "校排前 100 名"),
                         ("assets/results/wego-115-1-1-subjects.jpg", 1302, 1846, "115-1 薇閣第一次段考國中榮譽榜：國文、英文、數學、自然科高分名單", "國英數・自然"),
                         ("assets/results/wego-115-1-1-social.jpg", 1302, 1846, "115-1 薇閣第一次段考國中榮譽榜：社會科高分名單", "社會科")],
                   p="<b>13 位同學校排前 100 名</b>，其中九年級 <b>3 位校排前 10</b>，恭喜！")],
        sections=[
            ("上課內容", "ul", [
                "國中數學、理化、社會段考複習",
                "高中數學、物理、化學",
                "九年級直升／升高一先修",
                "段考考前衝刺班（含社會、地科）",
                "班級專屬群組，回家寫作業卡關可以直接問老師",
            ]),
            ("段考考前衝刺班", "p", [
                "每次薇閣段考前開課，重點放在社會科：考前把重點統整成筆記講義，用薇閣歷屆試題實戰演練，課後在專屬群組解題。社會科拿穩了，校排就有進步空間。",
            ]),
            ("主任團隊", "ul", [
                "<b>姜主任</b>（數學）國立臺灣師範大學數學碩士：「把數學教簡單，讓學生不害怕數學！」",
                "<b>胡主任</b>（數學）國立成功大學數學碩士：「我是東立最資深的數學老師，大學微積分也難不倒我！」",
                "<b>Rich 主任</b>（社會）國立政治大學 會計、風管雙學士：「文科是我的強項，給我六小時，幫你拿到段考社會科 300 分！」",
            ]),
            ("115 年九年級第一次模擬考", "p", [
                "暑假的努力有了回報：<b>20 位同學達 28 級分以上</b>。各科拿到 A 以上的比例：國文 93.8%、社會 91.3%、自然 84.2%、數學 83.3%、英文 83.3%。",
                "九年級上學期是薇閣直升成績採計的最後一個學期，也是比重最高的一學期，段考、模擬考都會列入。東立配合薇閣進度安排九年級課程，模擬考前整理重點、考後檢討錯題。",
            ]),
        ],
        audience="薇閣國中、高中學生（達人中學另有達人專班）",
        related=["wego-exam-tips"],
    ),
    dict(
        slug="talent", name="達人專班", en="TALENT",
        color="#5B3E94,#7A5BB3",
        title="達人專班｜內湖東立文理補習班・達人中學數學理化英文",
        desc="東立達人專班：給達人中學七、八年級學生。七年級數學週二 18:00～21:00；八年級數學週三、理化週四 18:00～21:00，英文週六 19:00～21:30。跟著學校進度，段考前加強複習，三位主任領軍。",
        lead="給達人中學的國中生。平日晚上上課，跟著學校進度，段考前加強複習。三位主任領軍，小班制照顧每一個孩子。",
        cards="talent",
        shout=("狂賀！達人中學", "傅○晴", "全校校排", "第 4 名"),   # 分頁最上方紅底喜報；不要時整行刪掉
        honor=dict(h="115-1 第二次段考榮譽榜",
                   imgs=[("assets/results/talent-115-1-2.jpg", 1080, 1080, "115-1 第二次段考 達人中學榮譽榜：三位同學班排前四，數學、理化最高 91、92 分", "")],
                   p="三位同學班排前四，數學 91 分、理化 92 分都是班上最高，恭喜！"),
        sections=[
            ("主任團隊", "ul", [
                "<b>姜主任</b>（數學）國立臺灣師範大學數學碩士：「把數學教簡單，讓學生不害怕數學！」",
                "<b>胡主任</b>（數學）國立成功大學數學碩士：「我是東立最資深的數學老師，大學微積分也難不倒我！」",
                "<b>Rich 主任</b>（數學）國立政治大學 會計、風管雙學士：達人七年級數學由 Rich 主任親自授課。「給你最清楚的觀念，最扎實的訓練！」",
            ]),
        ],
        audience="達人中學七、八年級學生",
        related=["wego-exam-tips"],
    ),
    dict(
        slug="private-school", name="小六升私中課程", en="PRIVATE SCHOOL PREP",
        color="#7E9A7A,#97B293",
        title="小六升私中課程｜內湖東立文理補習班・薇閣延平達人東山華興入學考",
        desc="東立小六升私中課程：小五、小六準備薇閣、延平、達人、東山、華興等私中入學考。國文、數學、英文，週六上正課，週二數學輔導、週四國文輔導（17:00～19:00），搭配升私中模擬測驗與寒假七天特訓班。",
        lead="小五、小六準備考私中，像是薇閣、延平、達人、東山、華興的入學考。私中考題範圍廣、題型靈活，孩子需要有系統地理解和應用。週六上正課，週二數學輔導、週四國文輔導（17:00～19:00），一步一步累積實力。",
        cards="prep",
        sections=[
            ("三科怎麼準備", "ul", [
                "數學：系統整理常考題型，練習看出題目從哪裡下手",
                "國文：加強閱讀理解和國學常識，提升素養",
                "英文：私中常考的單字、文法，打好基礎",
            ]),
            ("升私中模擬測驗", "p", [
                "照私中入學考的題型、難度和作答時間出題，考完當天就檢討。每位孩子都會拿到一份個人成績報告書，清楚看到落點和下一步要加強的地方。",
                "每場 09:00～15:10（含試題檢討），在東立班本部。班外生單場 800 元（含午餐），東立班內生享優惠價。",
            ]),
            ("寒假七天特訓班", "p", [
                "考前最完整的一段時間，連續七天進入考場節奏：上午、下午分別寫國文、數學、英文，寫完馬上檢討，最後統整當天重點。私中上榜，東立頒發獎學金 3,000 元。",
            ]),
        ],
        audience="小五、小六",
        related=["private-school-math", "winter-camp"],
    ),
    dict(
        slug="public-school", name="公立國高中", en="PUBLIC SCHOOL",
        color="#2F4A7E,#3E5A94",
        title="公立國中・高中班｜內湖東立文理補習班・麗山國中內湖國中數學理化英文",
        desc="東立公立國高中課程：公立七年級數學、八年級數學理化英文平日班，九年級會考衝刺菁英班，公立高一菁英班。給麗山國中、內湖國中等公立學校學生，跟著學校進度，段考前加強複習，三位主任領軍。",
        lead="給麗山國中、內湖國中等公立國中，以及公立高一的學生。跟著學校進度上課，段考前加強複習。三位主任領軍，小班制照顧每一個孩子。",
        cards="pub",
        honor=dict(h="115-1 公立國中榮譽榜",
                   imgs=[("assets/results/public-115-1.jpg", 1620, 1620, "115-1 公立國中榮譽榜：內湖國中、三民國中、木柵國中同學第一次、第二次段考班排前五", "")],
                   p="內湖國中、三民國中、木柵國中的同學，段考班排都在前五名，恭喜！"),
        sections=[
            ("主任團隊", "ul", [
                "<b>姜主任</b>（數學）國立臺灣師範大學數學碩士：「把數學教簡單，讓學生不害怕數學！」",
                "<b>胡主任</b>（數學）國立成功大學數學碩士：「我是東立最資深的數學老師，大學微積分也難不倒我！」",
                "<b>Rich 主任</b>（數學・社會）國立政治大學 會計、風管雙學士：「給你最清楚的觀念，最扎實的訓練！」",
            ]),
        ],
        audience="公立國中七到九年級、公立高一學生",
        related=["night-study", "talent"],
    ),
    dict(
        slug="night-study", name="匡衡計畫・夜自習", en="NIGHT STUDY",
        color="#B8862F,#E0A94A",
        title="匡衡計畫夜自習｜內湖東立文理補習班・國高中晚自習",
        desc="東立匡衡計畫夜自習：每週二、三、四 18:00～21:00 開放安靜的自習教室，線上預約座位，讓國高中生有固定的讀書時段。",
        lead="名字取自「鑿壁偷光」的匡衡。晚上留一間安靜的教室，讓孩子有一個固定的讀書時段，把讀書習慣穩穩養起來。",
        sections=[
            ("開放方式", "ul", [
                "每週二、三、四 18:00～21:00 開放",
                "線上預約座位",
                "段考後那一週休息",
            ]),
        ],
        audience="國中、高中學生",
        related=["wego-exam-tips"],
    ),
    dict(
        slug="winter-camp", name="2027 小六升私中寒假特訓班", en="WINTER CAMP",
        color="#C8643B,#E8A94A",
        title="2027 小六升私中寒假特訓班｜內湖東立文理補習班",
        desc="東立 2027 小六升私中寒假特訓班：1/21～1/22、1/25～1/29 共七天，每日 09:00～17:40，國文、數學、英文實戰演練與檢討。私中上榜頒發獎學金 3,000 元。",
        lead="私中入學考的題目範圍廣、題型靈活，孩子需要在考試時間內穩穩寫完、寫對。寒假是考前最完整的一段時間，東立帶孩子連續七天進入考場節奏。",
        sections=[
            ("日期與時間", "ul", [
                "1/21（四）～1/22（五）、1/25（一）～1/29（五），共七天",
                "每日 09:00～17:40",
                "報名期間：即日起至 116/01/11",
                "對象：應屆小六生　科目：國文、數學、英文",
            ]),
            ("每天的流程", "ul", [
                "上午、下午分別進行數學、英文、國文的實戰演練",
                "寫完立刻檢討試卷，針對錯題補充觀念、整理破題技巧",
                "每天最後統整當日重點，把當天學到的帶回家",
            ]),
            ("東立獎學金", "p", ["私中上榜，頒發東立獎學金 3,000 元。"]),
        ],
        audience="應屆小六生",
        signup="winter-camp-signup.html",
        related=["private-school", "private-school-math"],
    ),
]

# ---------------------------------------------------------------- 文章頁
ARTICLES = [
    dict(
        slug="wego-exam-tips", cat="薇閣專班", date="2026-11-18",
        title="薇閣段考怎麼準備？給國中家長的 5 個提醒",
        desc="從國小升上薇閣國中，段考節奏完全不同。東立陪伴薇閣學生多年，整理出家長最需要知道的五個段考準備提醒。",
        body="""
<p>很多孩子從國小進到薇閣國中，第一次段考會發現和國小很不一樣：私中進度快、一次考的範圍大，題目也更強調理解和變化。以下是我們陪伴薇閣學生多年，最常和家長分享的五件事。</p>
<h2>1. 平常就開始複習</h2>
<p>薇閣的進度快，一次段考的範圍往往比國小多上許多。考前一週才開始讀，通常只來得及「看過」，來不及「練熟」。比較好的節奏是：每週把當週上的內容消化完，考前兩週開始整理、做綜合題。</p>
<h2>2. 作業寫完，再確認學會了沒</h2>
<p>作業是練習，不是目的。請孩子寫完後問自己：這題換個數字、換個問法，我還會嗎？東立的聯絡本會記錄每週作業完成情形和小考成績，家長可以從小考分數看出孩子是真的學會了。</p>
<h2>3. 錯題是最好的複習材料</h2>
<p>每次小考、段考後，把錯的題目留下來，寫清楚原因：觀念還要釐清、讀題要更仔細，還是計算要更細心。考前回頭看錯題，比再寫十張新考卷更有效。</p>
<h2>4. 熟悉學校的命題風格</h2>
<p>每間學校出題都有自己的習慣。東立整理了多年的薇閣歷屆段考試卷，老師會依各年段的命題方向安排複習，讓孩子上考場時對題型很熟悉。</p>
<h2>5. 讀書時間要穩定</h2>
<p>國中生最重要的是規律作息。與其考前熬夜，不如平常固定時間讀書。東立的<a href="../night-study.html">匡衡計畫夜自習</a>在每週二到四晚上開放，讓孩子有一個安靜、固定的讀書時段。</p>
<p>段考成績有起伏是正常的，重要的是每一次都知道自己下一步要加強哪裡。如果孩子剛升上薇閣、還在適應，歡迎帶孩子來試聽，我們會先了解孩子的狀況再給建議。</p>
""",
        related=["wego"],
    ),
    dict(
        slug="private-school-math", cat="升私中", date="2026-11-18",
        title="小六升私中數學：比起刷題，更要練「切入點」",
        desc="準備私中入學考數學，拉開差距的往往是看到新題目時知不知道從哪裡下手。東立分享小五到考前的準備節奏，以及家長在家可以怎麼幫忙。",
        body="""
<p>準備私中入學考，很多家長的第一個念頭是「多寫題目」。題目當然要寫，但我們在教學上發現：真正拉開差距的，往往是孩子看到一道沒見過的題目時，知道從哪裡下手。我們把這叫做「切入點」。</p>
<h2>什麼是切入點？</h2>
<p>同一道題，抓到切入點的孩子可能三行就解完。關鍵在於能不能看出：這題可以換一個角度想、題目裡藏了什麼條件、圖形或數字有沒有對稱可以利用。這些能力需要在老師引導下一題一題練出來。</p>
<h2>為什麼重點放在「怎麼想」？</h2>
<p>入學考不能使用計算機，題目也很少考繁重的計算，而是用巧思拉開鑑別度。所以東立出題時，讓計算量維持在合理範圍，把難度放在「怎麼想」上，孩子遇到需要轉個彎的題目也能從容應對。</p>
<h2>建議的準備節奏</h2>
<ol>
<li><b>小五：</b>把高年級數學觀念整理清楚，養成讀完題目先畫圖、先整理條件的習慣。</li>
<li><b>小六上：</b>進入私中題型專項訓練，每個主題練到能說出「為什麼這樣想」。</li>
<li><b>寒假到考前：</b>綜合題與模擬測驗，練習時間分配和臨場判斷。</li>
</ol>
<h2>家長可以怎麼幫忙？</h2>
<p>孩子寫題目時，可以問他：「你一開始是怎麼想的？」能把想法說出來，就是在練切入點。另外，近年不少私中把入學考排在同一天，報考前要先和孩子討論好目標學校。</p>
<p>東立的<a href="../private-school.html">小六升私中課程</a>，帶小五、小六準備私中入學考。如果想了解孩子目前的程度，歡迎預約試聽。</p>
""",
        related=["private-school", "winter-camp"],
    ),
    dict(
        slug="line-contact-book", cat="家長專區", date="2026-11-18",
        title="三分鐘上手：東立 LINE 電子聯絡本怎麼看？",
        desc="東立用 LINE 電子聯絡本取代紙本，家長打開 LINE 就能看到教學進度、作業、小考分數和老師的話。三個步驟完成綁定。",
        body="""
<p>東立用 LINE 電子聯絡本取代紙本，家長打開 LINE 就能看到孩子這一週的學習狀況。第一次使用只要三個步驟：</p>
<h2>步驟一：加入東立 LINE 官方帳號</h2>
<p>在 LINE 搜尋 ID <b>@663otgez</b>，或點這個連結：<a href="https://lin.ee/MQ1MJJx">加入東立 LINE 官方帳號</a>。</p>
<h2>步驟二：傳送六位數綁定碼</h2>
<p>主任會提供每位學生專屬的六位數綁定碼，直接在聊天室傳送這組數字即可。綁定成功後會收到通知。同一組綁定碼最多可以給 6 個 LINE 帳號使用，爸爸、媽媽、阿公阿嬤都能一起看。</p>
<h2>步驟三：傳送「聯絡本」</h2>
<p>之後只要傳「聯絡本」或「聯絡簿」，就會收到孩子本週的聯絡本卡片。</p>
<h2>聯絡本上有什麼？</h2>
<ul>
<li><b>教學進度：</b>這週上到哪裡。</li>
<li><b>本週作業、下週考試範圍：</b>回家可以提醒孩子。</li>
<li><b>上週作業：</b>完成情形。</li>
<li><b>小考分數與級距：</b>除了孩子的分數，還能看到全班的分數分布。</li>
<li><b>老師的話：</b>老師想特別分享的事。</li>
</ul>
<p>卡片上也有「上週」「上上週」的按鈕，可以往回查看。孩子請假時，聯絡本會附上補課連結，在家就能把進度補上。</p>
<p>有任何使用上的問題，直接在 LINE 留言給我們，主任會回覆您。</p>
""",
        related=["wego"],
    ),
]

# ---------------------------------------------------------------- 版型
CSS = """
:root{--cream:#FBF6EE;--paper:#FFFDF9;--sand:#F3E7D6;--ink:#3B2A20;--ink2:#6B5747;--muted:#9A8573;--terra:#C8643B;--terra-d:#A84E2A;--honey:#E8A94A;--sage:#7E9A7A;--line:#E7D8C3;--r:18px}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Noto Sans TC",system-ui,sans-serif;background:var(--cream);color:var(--ink);line-height:1.8;font-size:16px}
a{color:inherit;text-decoration:none}
.serif,h1,h2{font-family:"Noto Serif TC",serif}
.wrap{max-width:860px;margin:0 auto;padding:0 22px}
header{position:sticky;top:0;z-index:50;background:rgba(251,246,238,.95);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;height:64px;gap:18px;max-width:1100px}
.brand{display:flex;align-items:center;gap:10px}
.brand img{width:44px}
.brand b{font-family:"Noto Serif TC",serif;font-size:19px;color:#233B6E;display:block;line-height:1.2}
.brand small{font-size:11px;color:var(--muted);letter-spacing:.1em}
.nav nav{margin-left:auto;display:flex;gap:18px;font-size:15px;color:var(--ink2)}
.nav nav a:hover{color:var(--terra)}
.nav .btn{background:var(--terra);color:#fff;padding:8px 18px;border-radius:999px;font-weight:500;font-size:15px}
.crumb{font-size:13px;color:var(--muted);padding:22px 0 0}
.crumb a{color:var(--terra)}
.shout{margin:18px 0 0;border-radius:var(--r);padding:24px 28px;color:#fff;background:linear-gradient(135deg,#B3121D,#D9232E);border:3px solid #F6CF6B;display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:6px 26px;text-align:center;font-family:"Noto Serif TC",serif;font-weight:900}
.shout small{font-size:20px;color:#FFE08A;letter-spacing:.08em}
.shout b{font-size:42px;line-height:1.3;letter-spacing:.06em}
.shout span{font-size:26px;white-space:nowrap}
.shout em{font-style:normal;font-size:44px;color:#FFE08A;margin-left:10px}
@media (max-width:760px){.shout{flex-direction:column;padding:20px 14px;gap:2px}.shout b{font-size:38px}.shout span{font-size:23px}.shout em{font-size:40px}}
.hero{margin:18px 0 8px;border-radius:var(--r);padding:34px 30px;color:#fff}
.hero .lv{font-size:13px;letter-spacing:.2em;opacity:.9}
.hero h1{font-size:32px;line-height:1.35;margin:6px 0 10px}
.hero p{opacity:.95;font-size:16px}
main section{background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:26px 28px;margin:18px 0}
main section h2{font-size:22px;margin-bottom:10px;color:var(--ink)}
main section p+p{margin-top:10px}
main ul,main ol{padding-left:1.3em}
main li{margin:4px 0}
main li::marker{color:var(--terra)}
.meta{font-size:14px;color:var(--ink2)}
.meta b{color:var(--ink)}
article.post{background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:34px 32px;margin:18px 0}
article.post .cat{color:var(--terra);font-weight:700;font-size:13px;letter-spacing:.15em}
article.post h1{font-size:30px;line-height:1.4;margin:6px 0 4px}
article.post .date{font-size:13px;color:var(--muted);margin-bottom:18px}
article.post h2{font-size:21px;margin:26px 0 8px}
article.post p{margin:10px 0}
article.post a{color:var(--terra);text-decoration:underline}
.posters{display:grid;gap:14px;margin:14px 0 6px}
.posters.n1{max-width:640px;margin:14px auto 6px}
.posters.n2{grid-template-columns:1fr 1fr}
.posters.n3{grid-template-columns:repeat(3,1fr)}
.posters img{display:block;width:100%;height:auto;border-radius:12px}
.posters span{display:block;text-align:center;font-weight:700;font-size:14px;color:var(--terra);margin-top:6px}
main section.cwrap{background:none;border:0;padding:8px 0}
.courses{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.course{background:var(--paper);border:1px solid var(--line);border-radius:20px;overflow:hidden;display:flex;flex-direction:column}
.course-top{padding:24px 24px 18px;color:#fff}
.course-top .lv{font-size:13px;opacity:.9;letter-spacing:.1em}
.course-top h3{font-family:"Noto Serif TC",serif;font-size:23px;line-height:1.4}
.gbadge{display:inline-block;background:#fff;font-weight:900;font-size:14px;padding:3px 14px;border-radius:999px;margin-bottom:8px;letter-spacing:.08em}
.course-body{padding:20px 22px 24px;flex:1;display:flex;flex-direction:column;font-size:15px}
.course-body p{color:var(--ink2);margin-bottom:12px}
.course-body ul{margin-bottom:14px;flex:1}
.course-meta{font-size:14px;color:var(--muted);border-top:1px dashed var(--line);padding-top:12px}
.linetxt{color:#06A04A;font-weight:500;text-decoration:underline;text-underline-offset:3px}
.fit{font-size:14px;color:var(--terra-d);background:var(--sand);border-radius:10px;padding:8px 12px;margin-bottom:12px}
.gold{background:#FDF3DC;color:#8A5A12;font-weight:700;border-radius:12px;padding:12px 14px;margin:0 0 14px;font-size:15px;line-height:1.6}
.cbtn{margin-top:14px;align-self:flex-start;background:var(--terra);color:#fff;padding:9px 20px;border-radius:999px;font-size:14px;font-weight:700}
.sched{width:100%;border-collapse:collapse;font-size:14px;margin:0 0 14px;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.sched th{background:var(--sand);color:var(--terra-d);text-align:left;padding:7px 10px;font-size:13px}
.sched td{padding:8px 10px;border-top:1px solid var(--line)}
.cta{background:var(--sand);border-radius:var(--r);padding:28px;text-align:center;margin:26px 0}
.cta h2{font-size:22px}
.cta p{color:var(--ink2);margin:6px 0 16px}
.cta .row{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.cta a{padding:10px 22px;border-radius:999px;font-weight:500}
.cta .b1{background:var(--terra);color:#fff}.cta .b2{background:#06C755;color:#fff}.cta .b3{background:#fff;border:1.5px solid var(--terra);color:var(--terra)}
.rel{margin:26px 0 40px}
.rel h3{font-size:16px;color:var(--ink2);margin-bottom:10px}
.rel .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.rel a{display:block;background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:14px 16px;font-weight:500}
.rel a small{display:block;color:var(--terra);font-size:12px;letter-spacing:.1em}
.rel a:hover{border-color:var(--terra)}
footer{background:#2F2219;color:#E9DCCB;padding:34px 0;font-size:14px;margin-top:30px}
footer .wrap{max-width:1100px;display:flex;gap:30px;flex-wrap:wrap;align-items:center}
footer a{color:#fff;text-decoration:underline}
.fabs{position:fixed;right:18px;bottom:20px;z-index:60;display:flex;flex-direction:column;gap:12px}
.fab{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;box-shadow:0 8px 20px -6px rgba(60,40,20,.45);color:#fff;font-weight:700;font-size:13px}
.fab-tel{background:var(--terra)}.fab-line{background:#06C755}.fab-book{background:var(--sage)}
@media (max-width:760px){.posters.n2{grid-template-columns:1fr}.courses{grid-template-columns:1fr}.posters.n3{grid-template-columns:1fr 1fr}.posters.n3 a:first-child{grid-column:1/-1}.nav nav{display:none}.hero h1{font-size:26px}.hero{padding:26px 22px}main section,article.post{padding:22px 20px}article.post h1{font-size:24px}.fab{width:46px;height:46px}}
"""

FABS = f"""<div class="fabs">
  <a class="fab fab-tel" href="{TEL_URI}" aria-label="打電話給東立"><svg viewBox="0 0 24 24" width="22" height="22" fill="#fff"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg></a>
  <a class="fab fab-line" href="{LINE}" target="_blank" rel="noopener" aria-label="LINE 詢問">LINE</a>
  <a class="fab fab-book" href="{{root}}index.html#contact" aria-label="預約試聽"><svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18M9 15l2 2 4-4"/></svg></a>
</div>"""


def page(path, title, desc, body, jsonld, og_type="website"):
    root = "../" * path.count("/")
    url = SITE + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": [ORG] + jsonld}, ensure_ascii=False, indent=1)
    return f"""<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/logo-big.png">
<meta property="og:locale" content="zh_TW">
<link rel="icon" href="{root}assets/logo-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<header><div class="wrap nav">
  <a class="brand" href="{root}index.html"><img src="{root}assets/logo-mark.png" alt="東立文理 logo"><span><b>東立文理補習班</b><small>內湖最有溫度的補習班</small></span></a>
  <nav><a href="{root}index.html#about">關於東立</a><a href="{root}index.html#courses">課程介紹</a><a href="{root}index.html#results">升學與特色</a><a href="{root}index.html#more">其他與Q&amp;A</a></nav>
  <a class="btn" href="{root}index.html#contact">預約試聽</a>
</div></header>
<div class="wrap">
{body.replace('{root}', root)}
</div>
<footer><div class="wrap">
  <img src="{root}assets/logo-mark.png" alt="東立文理" style="width:56px">
  <div><b>臺北市私立東立文理短期補習班</b>　北市補習班證字第 7291 號・北市教終字第10336478900號<br>{ADDRESS}（{PLACE}）<br>　電話 <a href="{TEL_URI}">{TEL}</a>　<a href="{LINE}">LINE 官方帳號</a>　<a href="{FB}">Facebook</a>　<a href="{YT}">YouTube</a></div>
</div></footer>
{FABS.replace('{root}', root)}
</body>
</html>
"""


def cta(signup=None):
    first = f'<a class="b1" href="{signup}" target="_blank" rel="noopener">線上報名</a>' if signup else '<a class="b1" href="{root}index.html#contact">預約試聽</a>'
    return f"""<div class="cta"><h2>想了解更多，或帶孩子來試聽？</h2><p>上課時間、費用和班級安排，歡迎直接詢問主任。</p>
<div class="row">{first}<a class="b2" href="{LINE}" target="_blank" rel="noopener">LINE 詢問</a><a class="b3" href="{TEL_URI}">撥打 {TEL}</a></div></div>"""


ALL = {c["slug"]: (c["name"], c["slug"] + ".html", "課程") for c in COURSES}
ALL.update({a["slug"]: (a["title"], "articles/" + a["slug"] + ".html", a["cat"]) for a in ARTICLES})


def related(slugs):
    items = "".join(f'<a href="{{root}}{ALL[s][1]}"><small>{ALL[s][2]}</small>{ALL[s][0]}</a>' for s in slugs)
    return f'<div class="rel"><h3>延伸閱讀</h3><div class="grid">{items}</div></div>'


def crumbs(path, items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


def build():
    urls = [("", "weekly", "1.0")]
    for c in COURSES:
        path = c["slug"] + ".html"
        secs = ""
        hs = c.get("honor") or []
        for o in (hs if isinstance(hs, list) else [hs]):   # 榮譽榜圖片，放在課程頁最上面
            figs = "".join(f'<a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{alt}" width="{w}" height="{ht}">' + (f"<span>{cap}</span>" if cap else "") + "</a>" for src, w, ht, alt, cap in o["imgs"])
            secs += f'<section><h2>{o["h"]}</h2><p>{o["p"]}</p><div class="posters n{len(o["imgs"])}">{figs}</div><p class="meta" style="text-align:center">點圖可放大查看</p></section>\n'
        if c.get("cards"):   # 各年級課程卡片（上課時間、預約試聽），內容在 tools/cards/*.html
            secs += '<section class="cwrap"><h2>各年級課程與上課時間</h2><div class="courses">\n' + open(f"tools/cards/{c['cards']}.html", encoding="utf-8").read() + "</div></section>\n"
        for h, kind, items in c["sections"]:
            if kind == "ul":
                inner = "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
            else:
                inner = "".join(f"<p>{x}</p>" for x in items)
            secs += f"<section><h2>{h}</h2>{inner}</section>\n"
        secs += f'<section><h2>上課地點</h2><p>{ADDRESS}（霸味薑母鴨內湖旗艦店樓上）</p><ul><li>捷運文湖線文德站：約 450 公尺</li><li>內湖國中：約 290 公尺</li></ul><p class="meta"><a href="https://www.google.com/maps/place/?q=place_id:ChIJ0X_N7lmrQjQRIAj0uYxi5Dg" style="color:var(--terra);text-decoration:underline">在 Google 地圖開啟 →</a></p></section>\n'
        secs += f'<section><h2>{"招收對象" if c.get("cards") else "招收對象與上課時間"}</h2><p class="meta"><b>招收：</b>{c["audience"]}<br><b>{"學費與試聽" if c.get("cards") else "上課時間、費用"}：</b>歡迎<a href="{LINE}" style="color:var(--terra);text-decoration:underline">加入東立 LINE 官方帳號</a>詢問，或來電 {TEL}</p></section>'
        a, b = c["color"].split(",")
        shout = ""
        if c.get("shout"):
            t, n, k, v = c["shout"]
            shout = f'<div class="shout"><small>{t}</small><b>{n}</b><span>{k}<em>{v}</em></span></div>\n'
        body = f"""<div class="crumb"><a href="{{root}}index.html">首頁</a> › <a href="{{root}}index.html#courses">課程介紹</a> › {c['name']}</div>
{shout}<div class="hero" style="background:linear-gradient(135deg,{a},{b})"><div class="lv">{c['en']}</div><h1>{c['name']}</h1><p>{c['lead']}</p></div>
<main>
{secs}
</main>
{cta(c.get('signup'))}
{related(c['related'])}"""
        ld = [
            {"@type": "Course", "name": c["name"], "description": c["desc"], "url": SITE + path,
             "inLanguage": "zh-TW", "provider": {"@id": SITE + "#org"}},
            crumbs(path, [("首頁", ""), ("課程介紹", "index.html#courses"), (c["name"], path)]),
        ]
        open(path, "w", encoding="utf-8").write(page(path, c["title"], c["desc"], body, ld))
        urls.append((path, "monthly", "0.8"))
    for a in ARTICLES:
        path = "articles/" + a["slug"] + ".html"
        body = f"""<div class="crumb"><a href="{{root}}index.html">首頁</a> › <a href="{{root}}index.html#blog">升學專欄</a> › {a['cat']}</div>
<article class="post"><div class="cat">{a['cat']}</div><h1>{a['title']}</h1><div class="date">東立文理補習班・{a['date']}</div>
{a['body']}
</article>
{cta()}
{related(a['related'])}"""
        ld = [
            {"@type": "BlogPosting", "headline": a["title"], "description": a["desc"], "url": SITE + path,
             "datePublished": a["date"], "dateModified": TODAY, "inLanguage": "zh-TW",
             "image": SITE + "assets/logo-big.png",
             "author": {"@id": SITE + "#org"}, "publisher": {"@id": SITE + "#org"},
             "mainEntityOfPage": SITE + path},
            crumbs(path, [("首頁", ""), ("升學專欄", "index.html#blog"), (a["title"], path)]),
        ]
        open(path, "w", encoding="utf-8").write(page(path, a["title"] + "｜東立文理補習班", a["desc"], body, ld, "article"))
        urls.append((path, "monthly", "0.7"))
    for old, new in [("weige.html", "wego.html"), ("articles/weige-exam-tips.html", "articles/wego-exam-tips.html")]:
        open(old, "w", encoding="utf-8").write(
            f'<!DOCTYPE html><html lang="zh-Hant-TW"><head><meta charset="UTF-8"><meta name="robots" content="noindex">'
            f'<link rel="canonical" href="{SITE}{new}"><meta http-equiv="refresh" content="0; url={SITE}{new}">'
            f'<title>東立文理補習班</title></head><body><a href="{SITE}{new}">前往新網址</a></body></html>')
    urls += [("winter-camp-signup.html", "monthly", "0.7"), ("mock-exam-signup.html", "monthly", "0.7")]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>{f}</changefreq><priority>{p}</priority></url>\n" for u, f, p in urls)
    sm += "</urlset>\n"
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    # 首頁用的結構化資料
    open("tools/org.jsonld", "w", encoding="utf-8").write(json.dumps({"@context": "https://schema.org", **ORG}, ensure_ascii=False, indent=1))
    print("done:", [u for u, _, _ in urls])


if __name__ == "__main__":
    build()

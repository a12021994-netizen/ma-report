# -*- coding: utf-8 -*-
"""
族群 x 大盤 均線強弱分析 — 股票清單設定
要新增/刪除族群或個股,直接編輯這個檔案即可，不用動 generate_report.py。
"""

# 大盤基準：key 用於程式內部識別
# 改用 FinMind 抓取（Yahoo Finance 沒有穩定收錄櫃買指數，加權指數也一併
# 改走 FinMind 以維持程式邏輯一致）。finmind_candidates 是依序嘗試的候選
# data_id，程式會自動挑第一個真的抓得到資料的使用，不用手動確認。
BENCHMARKS = [
    {
        "key": "twii",
        "name": "加權指數 (TAIEX)",
        "finmind_candidates": ["TAIEX", "TAIEX_TR"],
        "chart_url": "https://www.wantgoo.com/index/0000",
    },
    {
        "key": "otc",
        "name": "櫃買指數 (TPEx)",
        "finmind_candidates": ["TPEX", "OTC", "TPEx"],
        "chart_url": "https://www.wantgoo.com/index/two",
    },
]

# 族群與成分股。code 不含 .TW / .TWO 後綴，程式會自動偵測上市或上櫃。
GROUPS = [
    {"name": "記憶體", "stocks": [
        {"code": "2337", "name": "旺宏"},
        {"code": "2344", "name": "華邦電"},
        {"code": "2408", "name": "南亞科"},
        {"code": "3006", "name": "晶豪科"},
        {"code": "3260", "name": "威剛"},
        {"code": "8299", "name": "群聯"},
    ]},
    {"name": "CCL銅箔基板", "stocks": [
        {"code": "1303", "name": "南亞"},
        {"code": "2383", "name": "台光電"},
        {"code": "6213", "name": "聯茂"},
        {"code": "6274", "name": "台燿"},
        {"code": "6672", "name": "騰輝電子-KY"},
    ]},
    {"name": "被動元件", "stocks": [
        {"code": "2327", "name": "國巨"},
        {"code": "2472", "name": "立隆電"},
        {"code": "2492", "name": "華新科"},
        {"code": "3026", "name": "禾伸堂"},
        {"code": "3624", "name": "光頡"},
        {"code": "6173", "name": "信昌電"},
        {"code": "6449", "name": "鈺邦"},
    ]},
    {"name": "ABF載板", "stocks": [
        {"code": "3037", "name": "欣興"},
        {"code": "3189", "name": "景碩"},
        {"code": "4958", "name": "臻鼎-KY"},
        {"code": "8046", "name": "南電"},
    ]},
    {"name": "電源供應", "stocks": [
        {"code": "2301", "name": "光寶科"},
        {"code": "2308", "name": "台達電"},
    ]},
    {"name": "BBU", "stocks": [
        {"code": "3211", "name": "順達"},
        {"code": "4931", "name": "新盛力"},
        {"code": "6781", "name": "AES-KY"},
    ]},
    {"name": "ODM", "stocks": [
        {"code": "2317", "name": "鴻海"},
        {"code": "2324", "name": "仁寶"},
        {"code": "2356", "name": "英業達"},
        {"code": "2382", "name": "廣達"},
        {"code": "3231", "name": "緯創"},
        {"code": "6669", "name": "緯穎"},
    ]},
    {"name": "光通訊", "stocks": [
        {"code": "2455", "name": "全新"},
        {"code": "3081", "name": "聯亞"},
        {"code": "3234", "name": "光環"},
        {"code": "3363", "name": "上詮"},
        {"code": "3450", "name": "聯鈞"},
        {"code": "4979", "name": "華星光"},
        {"code": "4991", "name": "環宇-KY"},
        {"code": "6451", "name": "訊芯-KY"},
    ]},
    {"name": "矽晶圓", "stocks": [
        {"code": "3532", "name": "台勝科"},
        {"code": "6182", "name": "合晶"},
        {"code": "6488", "name": "環球晶"},
    ]},
    {"name": "功率元件", "stocks": [
        {"code": "2481", "name": "強茂"},
        {"code": "3675", "name": "德微"},
        {"code": "5425", "name": "台半"},
        {"code": "6435", "name": "大中"},
        {"code": "8261", "name": "富鼎"},
    ]},
    {"name": "航運", "stocks": [
        {"code": "2603", "name": "長榮"},
        {"code": "2609", "name": "陽明"},
        {"code": "2615", "name": "萬海"},
    ]},
    {"name": "晶圓代工(成熟製程)", "stocks": [
        {"code": "2303", "name": "聯電"},
        {"code": "5347", "name": "世界"},
    ]},
    {"name": "石英元件", "stocks": [
        {"code": "2484", "name": "希華"},
        {"code": "3042", "name": "晶技"},
        {"code": "8182", "name": "加高"},
    ]},
    {"name": "TGV設備", "stocks": [
        {"code": "3055", "name": "蔚華科"},
        {"code": "6207", "name": "雷科"},
        {"code": "8027", "name": "鈦昇"},
        {"code": "8064", "name": "東捷"},
    ]},
    {"name": "散熱", "stocks": [
        {"code": "3017", "name": "奇鋐"},
        {"code": "3324", "name": "雙鴻"},
        {"code": "3653", "name": "健策"},
    ]},
  {"name": "半導體設備", "stocks": [
        {"code": "2360", "name": "致茂"},
        {"code": "2404", "name": "漢唐"},
        {"code": "2467", "name": "志聖"},
        {"code": "3131", "name": "弘塑"},
        {"code": "3167", "name": "大量"},
        {"code": "5536", "name": "聖暉*"},
        {"code": "6139", "name": "亞翔"},
        {"code": "6187", "name": "萬潤"},
        {"code": "6640", "name": "均華"},
    ]},
    {"name": "封測", "stocks": [
        {"code": "2449", "name": "京元電子"},
        {"code": "3264", "name": "欣銓"},
        {"code": "3711", "name": "日月光投控"},
        {"code": "6239", "name": "力成"},
        {"code": "6257", "name": "矽格"},
        {"code": "8150", "name": "南茂"},
    ]},
      {"name": "探針卡", "stocks": [
        {"code": "6223", "name": "旺矽"},
        {"code": "6510", "name": "精測"},
        {"code": "6515", "name": "穎崴"},
        {"code": "6683", "name": "雍智科技"},
      ]},
      {"name": "光學元件", "stocks": [
        {"code": "3008", "name": "大立光"},
        {"code": "3019", "name": "亞光"},
        {"code": "3362", "name": "先進光"},
        {"code": "3406", "name": "玉晶光"},
        {"code": "3441", "name": "聯一光"},
        {"code": "3504", "name": "揚明光"},  
        {"code": "6209", "name": "今國光"}, 
      ]},
      {"name": "ASIC", "stocks": [
        {"code": "2454", "name": "聯發科"},
        {"code": "3443", "name": "創意"},
        {"code": "3661", "name": "世芯-KY"},
      ]},
      {"name": "玻纖布", "stocks": [
        {"code": "1802", "name": "台玻"},
        {"code": "1815", "name": "富喬"},
        {"code": "5340", "name": "建榮"},
        {"code": "5475", "name": "德宏"}, 
      ]},
    {"name": "PCB", "stocks": [
        {"code": "2313", "name": "華通"},
        {"code": "2316", "name": "楠梓電"},
        {"code": "2367", "name": "燿華"},
        {"code": "3044", "name": "健鼎"}, 
        {"code": "3715", "name": "定穎投控"}, 
        {"code": "5439", "name": "高技"},
        {"code": "5469", "name": "瀚宇博"},
        {"code": "8039", "name": "台虹"},
      ]},
        {"name": "機器人", "stocks": [
        {"code": "1590", "name": "亞德客-KY"},
        {"code": "1597", "name": "直得"},
        {"code": "2049", "name": "上銀"},
        {"code": "2464", "name": "盟立"},
        {"code": "4540", "name": "全球傳動"},
        {"code": "4576", "name": "大銀微系統"},
        {"code": "8234", "name": "新漢"},
        {"code": "8374", "name": "羅昇"},
      ]},
        {"name": "網通", "stocks": [
        {"code": "2345", "name": "智邦"},
        {"code": "3596", "name": "智易"},
        {"code": "3704", "name": "合勤控"},
        {"code": "5388", "name": "中磊"},
        {"code": "6285", "name": "啟碁"},
      ]},
]

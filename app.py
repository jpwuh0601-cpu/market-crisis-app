import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
from datetime import datetime

# =========================
# 頁面設定
# =========================

st.set_page_config(
    page_title="全球危機監控",
    layout="wide"
)

# =========================
# 標題
# =========================

st.title("🌍 全球股市危機監控 APP")

st.markdown("即時監控全球市場、VIX恐慌與AI風險")

# =========================
# 全球指數
# =========================

symbols = {
    "台股加權": "^TWII",
    "道瓊工業": "^DJI",
    "NASDAQ": "^IXIC",
    "標普500": "^GSPC",
    "費城半導體": "^SOX",
    "VIX恐慌": "^VIX",
    "黃金": "GC=F"
}

cols = st.columns(len(symbols))

i = 0

for name, ticker in symbols.items():

    try:

        data = yf.Ticker(ticker).history(period="2d")

        latest = data["Close"].iloc[-1]
        previous = data["Close"].iloc[-2]

        change = latest - previous
        percent = (change / previous) * 100

        with cols[i]:

            st.metric(
                label=name,
                value=f"{latest:.2f}",
                delta=f"{change:.2f} ({percent:.2f}%)"
            )

        i += 1

    except:

        with cols[i]:
            st.error(f"{name} 讀取失敗")

        i += 1

# =========================
# 市場風險分析
# =========================

st.subheader("🚨 市場風險分析")

try:

    vix = yf.Ticker("^VIX").history(period="1d")["Close"].iloc[-1]

    if vix < 20:

        st.success("市場情緒穩定")

    elif vix < 30:

        st.warning("市場開始出現恐慌")

    else:

        st.error("⚠️ 高風險警報：市場恐慌升高")

except:

    st.error("VIX 資料讀取失敗")

# =========================
# NASDAQ 圖表
# =========================

st.subheader("📈 NASDAQ 近六個月走勢")

try:

    nasdaq = yf.Ticker("^IXIC").history(period="6mo")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=nasdaq.index,
        y=nasdaq["Close"],
        mode='lines',
        name='NASDAQ'
    ))

    fig.update_layout(height=500)

    st.plotly_chart(fig, use_container_width=True)

except:

    st.error("NASDAQ 圖表讀取失敗")

# =========================
# 黑天鵝警示系統
# =========================

st.subheader("⚠️ 黑天鵝危機警示系統")

black_swan = st.button("🚨 啟動黑天鵝警示")

if black_swan:

    st.error("""
【全球黑天鵝風險升溫】

中東局勢持續升級，
能源航道存在封鎖風險。

若原油價格急漲，
可能引發全球通膨再起，
導致聯準會延後降息。

此外 AI 類股估值偏高，
若科技巨頭財報不如預期，
可能造成NASDAQ連鎖修正。
""")

# =========================
# 防禦策略（每小時切換）
# =========================

hour = datetime.now().hour

strategies = [

"""
【現金防禦策略】

目前市場仍受到高利率與地緣政治影響，
建議投資人提高現金部位至30%以上，
避免過度集中AI與高本益比股票。

近期中東能源風險持續升溫，
若油價突破重要壓力區，
可能造成全球股市估值修正，
現階段應優先保留資金流動性。
""",

"""
【黃金避險策略】

近期全球資金逐漸流向黃金與美元，
代表市場避險情緒開始升高。

若VIX恐慌指數持續站穩25以上，
代表機構法人開始進入防禦模式。

建議可逐步增加黃金ETF、
美元資產與防禦型股票，
降低高波動科技股持股比重。
""",

"""
【AI泡沫風險策略】

目前AI概念股仍維持高估值，
但市場開始擔憂企業獲利無法支撐。

若NASDAQ跌破季線，
加上費城半導體同步轉弱，
可能形成AI泡沫修正。

建議避免追價高本益比股票，
並關注資金是否流向傳產與防禦類股。
""",

"""
【戰爭危機防禦策略】

俄烏與中東局勢仍具高度不確定性，
能源、航運與原物料價格波動可能加劇。

若發生能源航道封鎖，
全球供應鏈將再次受到衝擊，
亞洲電子出口產業恐首當其衝。

建議降低電子股集中度，
增加防禦型ETF與現金配置比例。
"""
]

current_strategy = strategies[hour % len(strategies)]

st.subheader("🛡️ AI 防禦策略")

st.info(current_strategy)

# =========================
# 更新時間
# =========================

st.caption(f"更新時間：{datetime.now()}")

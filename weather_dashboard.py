import requests
import streamlit as st
import warnings

# 忽略 SSL 警告（Streamlit Cloud 上必須用）
warnings.filterwarnings("ignore")

API_KEY = st.secrets["API_KEY"]

city_map = {
    "Taipei": "臺北市",
    "Taichung": "臺中市",
    "Kaohsiung": "高雄市"
}

city = st.selectbox("選擇城市", list(city_map.keys()))
LOCATION = city_map[city]

url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001?Authorization={API_KEY}&locationName={LOCATION}"

# 關鍵：verify=False
res = requests.get(url, verify=False)
data = res.json()

location = data["records"]["location"][0]
st.subheader(f"📍 {location['locationName']} 36 小時天氣預報")

weather_data = {}
for element in location["weatherElement"]:
    name = element["elementName"]
    value = element["time"][0]["parameter"]["parameterName"]
    weather_data[name] = value

st.write(f"🌤️ 天氣現象：{weather_data.get('Wx', '無資料')}")
st.write(f"🌡️ 最高溫：{weather_data.get('MaxT', '無資料')}°C")
st.write(f"❄️ 最低溫：{weather_data.get('MinT', '無資料')}°C")
st.write(f"🌧️ 降雨機率：{weather_data.get('PoP', '無資料')}%")
st.write(f"😊 舒適度：{weather_data.get('CI', '無資料')}")

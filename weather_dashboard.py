import requests
import streamlit as st
import pandas as pd

st.title("🌤️ 台灣氣象資料 Dashboard")

API_KEY = "CWA-9BD79DBF-8F75-4F91-B4C8-A9A6D5D28DC2"
city_map = {
    "Taipei": "臺北市",
    "Taichung": "臺中市",
    "Kaohsiung": "高雄市"
}

city = st.selectbox("選擇城市", list(city_map.keys()))
LOCATION = city_map[city]

url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001?Authorization={API_KEY}&locationName={LOCATION}"

res = requests.get(url)
data = res.json()

location = data["records"]["location"][0]
st.subheader(f"📍 {location['locationName']} 36 小時天氣預報")

# 整理成字典
weather_data = {}
for element in location["weatherElement"]:
    name = element["elementName"]
    value = element["time"][0]["parameter"]["parameterName"]
    weather_data[name] = value

# 顯示資料
st.write(f"🌤️ 天氣現象：{weather_data.get('Wx', '無資料')}")
st.write(f"🌡️ 最高溫：{weather_data.get('MaxT', '無資料')}°C")
st.write(f"❄️ 最低溫：{weather_data.get('MinT', '無資料')}°C")
st.write(f"🌧️ 降雨機率：{weather_data.get('PoP', '無資料')}%")
st.write(f"😊 舒適度：{weather_data.get('CI', '無資料')}")


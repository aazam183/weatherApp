from tkinter import *
from tkinter import ttk
from dotenv import load_dotenv
import os
import requests

load_dotenv()
API_KEY = os.getenv("API_KEY")
city_nmae = "indore"
data = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city_nmae}&appid={API_KEY}").json()
print(data)
print(API_KEY)

def get_weather():
    city = city_name.get()
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    data = requests.get(url).json()
    if "weather" in data:
        w_label1.config(text=data["weather"][0]["main"])
        wd_label1.config(text=data["weather"][0]["description"])
    else:
        print("Weather data not found for the city.")
    if "main" in data:
        temp_label1.config(text=f"{data['main']['temp'] - 273.15:.1f} °C")
        max_label1.config(text=f"{data['main']['temp_max'] - 273.15:.1f} °C")
        min_label1.config(text=f"{data['main']['temp_min'] - 273.15:.1f} °C")
    else:
        print("Temperature data not found for the city.")


win = Tk()
win.title("My First GUI")
win.config(bg="#9191FB")
win.geometry("500x500")

cities = ["Ahmedabad","Bengaluru","Chennai","Delhi","Hyderabad","Kolkata","Mumbai","Pune","Agra","Amritsar","Bhopal","Chandigarh","Coimbatore","Dehradun","Gandhinagar","Ghaziabad","Gwalior","Indore","Jaipur","Jalandhar","Jammu","Jamshedpur","Kanpur","Kochi","Kozhikode","Lucknow","Ludhiana","Madurai","Mangaluru","Nagpur","Nashik","Noida","Patna","Raipur","Ranchi","Rajkot","Surat","Thiruvananthapuram","Trichy","Udaipur","Vadodara","Varanasi","Vijayawada","Visakhapatnam"]
name_label = Label(win, text="Weather App", font=("Arial",30,"bold"))
name_label.place(x=25, y=50,height=50, width=450)

city_name = StringVar()
combo = ttk.Combobox(win, values=cities, font=("Arial",15), textvariable=city_name)
combo.place(x=50,y=120,height=30,width=400)


w_label = Label(win, text="Weather:", font=("Arial",15), anchor="w")
w_label.place(x=50, y=250, height=30, width=200)
w_label1 = Label(win, text="", font=("Arial",15), anchor="w")
w_label1.place(x=260, y=250, height=30, width=200)

wd_label = Label(win, text="Weather Description:", font=("Arial",15), anchor="w")
wd_label.place(x=50, y=290, height=30, width=200)
wd_label1 = Label(win, text="", font=("Arial",15), anchor="w")
wd_label1.place(x=260, y=290, height=30, width=200)

temp_label = Label(win, text="Temperature:", font=("Arial",15), anchor="w")
temp_label.place(x=50, y=330, height=30, width=200)
temp_label1 = Label(win, text="", font=("Arial",15), anchor="w")
temp_label1.place(x=260, y=330, height=30, width=200)

max_label = Label(win, text="Max Temperature:", font=("Arial",15), anchor="w")
max_label.place(x=50, y=370, height=30, width=200)
max_label1 = Label(win, text="", font=("Arial",15), anchor="w")
max_label1.place(x=260, y=370, height=30, width=200)

min_label = Label(win, text="Min Temperature:", font=("Arial",15), anchor="w")
min_label.place(x=50, y=410, height=30, width=200)
min_label1 = Label(win, text="", font=("Arial",15), anchor="w")
min_label1.place(x=260, y=410, height=30, width=200)

button = Button(win, text="Get Weather", font=("Arial",15,"bold"), bg="#D4D4DC", fg="black", command = get_weather)
button.place(x=150,y=180,height=40,width=200)


win.mainloop()
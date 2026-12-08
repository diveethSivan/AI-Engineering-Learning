import pyautogui
import pyperclip
import time
from datetime import datetime 
import os

def open_browser():
    time.sleep(3)
    pyautogui.hotkey('win', 'r')  # Open the Run dialog
    time.sleep(1)

    pyautogui.write('chrome')  # Type 'chrome' in the Run dialog
    pyautogui.press('enter')  # Press Enter to open Chrome

    time.sleep(3)  # Wait for Chrome to open
    
    pyautogui.hotkey('ctrl', 'l')  # Select the address bar
    pyautogui.write('https://www.timeanddate.com/weather/india/bengaluru')  # Type the URL
    pyautogui.press('enter')  # Press Enter to navigate to the URL
    
    time.sleep(3)  # Wait for the page to load
    
    pyautogui.screenshot('Weather screenshot.png')  # Take a screenshot and save it as 'screenshot.png'
    


def fetch_weather_data():
    time.sleep(3)  # Wait for the page to load completely
    pyperclip.copy("")
    pyautogui.hotkey('ctrl', 'a')  # Select all text on the page
    time.sleep(1)  # Wait for the selection to complete
    pyautogui.hotkey('ctrl', 'c')  # Copy the selected text to clipboard
    time.sleep(1)  # Wait for the copy action to complete
    
    weather_data = pyperclip.paste()  # Get the copied text from clipboard
    
    if not weather_data.strip():
        print("Failed to extract weather data.")
    else:
        print("Weather Data extracted successfully.")  # Print the weather data to the console
        
    return weather_data



def process_weather_data(weather_data):
    # Split the weather data into lines
    lines = weather_data.splitlines()
    
    weather_details ={}
    
    for index, value in enumerate(lines):
        if value.strip() =="Now":
           weather_details["condition"] = lines[index + 1]  # Print the line after "Now"
           weather_details["temperature"] = lines[index + 2]  # Print the line after that
        
        if value.strip().startswith("Humidity:"):
            humidity = value.split(":",1)[1].strip()  # Extract the humidity value
            weather_details["humidity"] = humidity  # Store the humidity value in the dictionary
            
        if value.strip().startswith("Forecast:"):
            forecast = value.split(":",1)[1].strip()  # Extract the forecast value
            temperature =forecast.split("/")
            max_temperature = int(temperature[0].strip())
            min_temperature = int(temperature[1].replace("°C","").strip())
            
            weather_details["max_temperature"] = max_temperature  # Store the max temperature in the dictionary
            weather_details["min_temperature"] = min_temperature  # Store the min temperature in the dictionary

        if value.strip() == "Upcoming 5 hours":
            break
    
    return weather_details  # Return the extracted value and humidity

def get_current_datetime():
    now = datetime.now()
    current_date = now.strftime("%Y-%m-%d")
    current_time = now.strftime("%H:%M:%S")
    filename = f"daily_report_{current_date}.xlsx"
    
    date_time = {"date": current_date, "time": current_time, "file": filename}
    return date_time

def open_excel_file():
    time.sleep(3)
    pyautogui.hotkey('win', 'r')  # Open the Run dialog
    time.sleep(1)

    pyautogui.write('excel')  # Type 'excel' in the Run dialog
    pyautogui.press('enter')  # Press Enter to open Excel

    time.sleep(5)  # Wait for Excel to open
    
    # Close the popup
    pyautogui.moveTo(1555, 128, duration=1)
    pyautogui.click()
    
    time.sleep(2)  # Wait for the popup to close
    
    # Click Blank workbook
    pyautogui.moveTo(324, 312, duration=1)
    pyautogui.click()
    
    time.sleep(5)
    
def write_excel_header():
    headers = [
        "Date",
        "Time",
        "Condition",
        "Temperature",
        "Max Temp",
        "Min Temp",
        "Humidity",
        "Comment"
    ]

    pyautogui.hotkey('ctrl', 'home')  # Move to the first cell (A1)

    # Iterate through the headers using a for loop
    for index, header in enumerate(headers):
        pyautogui.write(header)  # Write the header
        pyautogui.press('tab')  # Move to the next cell

def generate_weather_comment(weather_details):
    temperature = float(weather_details.get("temperature", "").replace("°C", "").strip())
    
    if temperature >= 35:
        comment = "It's a hot day. Stay hydrated!"
    elif temperature >= 30:
        comment = "It's a warm day. Enjoy the weather!"
    elif temperature >= 20:
        comment = "It's a pleasant day. Have a great time!"
    elif temperature >= 10:
        comment = "It's a bit chilly. Dress warmly!"
    else:
        comment = "It's cold outside. Stay warm!"
    
    print(f"Weather Comment: {comment}")  # Print the comment to the console
    return comment
        
def write_excel_data(weather_details, date_time):
    pyautogui.hotkey('ctrl', 'home')  # Move to the first cell (A1)
    pyautogui.press('down')  # Move to the second row (A2)
    
    data = [
    date_time["date"],
    date_time["time"],
    weather_details.get("condition", ""),
    weather_details.get("temperature", ""),
    weather_details.get("max_temperature", ""),
    weather_details.get("min_temperature", ""),
    weather_details.get("humidity", ""),
    generate_weather_comment(weather_details)
]
    
    # Convert all values into a tab-separated string
    row_data = "\t".join(str(value) for value in data)
    
    print(f"Writing data to Excel: {row_data}")  # Print the row data to the console

    
    pyperclip.copy(row_data)  # Copy the value to clipboard
    time.sleep(0.5)  # Wait for the copy action to complete
    pyautogui.hotkey('ctrl', 'v')  # Paste the value
    time.sleep(2)  # Wait for the paste action to complete
      
        


def format_excel_report():
    # Select header range A1:H1
    pyautogui.hotkey('ctrl', 'g')
    time.sleep(1)
    pyautogui.write('A1:H1')
    pyautogui.press('enter')
    time.sleep(1)

    # Make headers bold
    pyautogui.hotkey('ctrl', 'b')

    # Center align headers
    pyautogui.press(['alt', 'h', 'a', 'c'], interval=0.3)
    
    pyautogui.press(['alt', 'h', 'h'], interval=0.3)
    time.sleep(1)
    
    # Navigate to a colour
    pyautogui.press('down', presses=2, interval=0.2)
    pyautogui.press('right', presses=3, interval=0.2)

    # Apply the selected colour
    pyautogui.press('enter')
    time.sleep(1)

    # Select entire report range A1:H2
    pyautogui.hotkey('ctrl', 'g')
    time.sleep(1)
    pyautogui.write('A1:H2')
    pyautogui.press('enter')
    time.sleep(1)

    # Apply all borders
    pyautogui.press(['alt', 'h', 'b', 'a'], interval=0.3)

    # Auto-fit column widths
    pyautogui.press(['alt', 'h', 'o', 'i'], interval=0.3)
    
    time.sleep(1)
    pyautogui.hotkey('ctrl', 'home')

      
def save_excel_report(date_time):
    
    report_folder = os.path.join(os.getcwd(), "reports")
    os.makedirs(report_folder, exist_ok=True)
    
    file_path = os.path.join(report_folder, date_time["file"])    
    
    pyautogui.press('f12')  # Open the Save As dialog
    time.sleep(2)
    
    pyautogui.hotkey('ctrl', 'a')
    
    pyperclip.copy(file_path)  # Copy the file path to clipboard
    pyautogui.hotkey('ctrl', 'v')  # Paste the file path  
    time.sleep(1) 
    
    pyautogui.press('enter')  # Press Enter to save the file
    time.sleep(2)  # Wait for the save action to complete
    
    os.path.exists(file_path)
    
def capture_screenshot(date_time):
    screenshot_folder = os.path.join(os.getcwd(), "screenshots")
    os.makedirs(screenshot_folder, exist_ok=True)
    filename = f"daily_report_{date_time['date']}.png"
    screenshot_path = os.path.join(screenshot_folder, filename)
    time.sleep(2)  # Wait for the page to load completely
    pyautogui.screenshot(screenshot_path)
    print(f"Screenshot saved at: {screenshot_path}")
     
    
    

def main():
    open_browser()
    
    weather_data = fetch_weather_data()

    if weather_data.strip():
        weather_details = process_weather_data(weather_data)
        print(weather_details)
    else:
        print("No weather data found.")
    
    weather_details = process_weather_data(weather_data)
    print(weather_details)
    
    date_time = get_current_datetime()
    print(date_time)

    open_excel_file()
    write_excel_header()
    write_excel_data(weather_details, date_time)
    format_excel_report()
    save_excel_report(date_time)
    capture_screenshot(date_time)
    
if __name__ == "__main__":
    main()
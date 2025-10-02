from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime, timedelta
import time
import traceback
import logging
import openpyxl
import os

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

chrome_driver_path = "D:/Users/Evgeniy.V.Sergeev/yandexdriver/yandexdriver.exe"
chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument('--ignore-certificate-errors')
chrome_options.add_experimental_option("prefs", {
    "download.default_directory": r"D:\Users\Evgeniy.V.Sergeev\Downloads"
})
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])

driver = webdriver.Chrome(service=Service(chrome_driver_path), options=chrome_options)
driver.get("https://sz.argus.rt.ru/argus/views/fulfillment/reports/WfmReportsView.xhtml")

def wait_for_element(xpath, timeout=10):
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((By.XPATH, xpath))
    )

def take_screenshot(name):
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"{name}_{timestamp}.png"
    driver.save_screenshot(filename)

try:
    wait_for_element('//input[@id="login_form-username"]', 20).send_keys(DB_USER)
    time.sleep(1)
    driver.find_element(By.XPATH, '//input[@id="login_form-password"]').send_keys(DB_PASSWORD)
    driver.find_element(By.XPATH, '//span[text()="Войти"]').click()
    time.sleep(1)
    print('Залогинились')
except:
    print("Ошибка входа")
    logging.error('Ошибка входа')
    take_screenshot(f"Ошибка_входа_{time.time}")
    traceback.print_exc()

# Загружаем файл
excel_path = r"D:\Users\Evgeniy.V.Sergeev\Documents\Переезд\Папки\Наклейка\tt.xlsx"
wb = openpyxl.load_workbook(excel_path)
ws = wb.active
time_s = time.time()

row_count = ws.max_row
print(f"Количество строк в файле: {row_count}")

# Оценка времени
time_per_row = 5.35
estimated_total_time_seconds = row_count * time_per_row
expected_end_time = datetime.now() + timedelta(seconds=estimated_total_time_seconds)
print(f"Приблизное время окончания работы: {expected_end_time.strftime('%Y-%m-%d %H:%M:%S')}")

# XPath: ищем только div внутри td.monospace.prewrap с текстом "накле"
XPATH_MATCHING_BLOCKS = (
    '//td[contains(@class,"monospace") and contains(@class,"prewrap")]'
    '//div[contains(@class,"ui-outputpanel")]'
    '[contains(translate(., "НАКЛЕЙКА", "наклейка"), "накле")]'
)

for row in ws.iter_rows(min_row=1, max_col=1):  # min_row=2, если 1-я строка — заголовок
    cell = row[0]
    tt_value = str(cell.value).strip() if cell.value is not None else ""

    result_flag = 0
    matched_blocks_text = ""

    if not tt_value:
        ws.cell(row=cell.row, column=2, value=result_flag)  # флаг
        ws.cell(row=cell.row, column=3, value=matched_blocks_text)  # текст блока
        continue

    try:
        search_box = wait_for_element('//input[@id="mmf-mm_search_input"]', 20)
        search_box.clear()
        search_box.send_keys(tt_value)
        time.sleep(1)
        wait_for_element('//span[@id="mmf-mm_search_panel"]', 20)
        search_box.send_keys('\n')

        # Убедимся, что загрузился нужный наряд
        wait_for_element(f'//span[contains(text(), "{tt_value}")]', 20)

        # Ищем именно div с текстом "накле"
        blocks = driver.find_elements(By.XPATH, XPATH_MATCHING_BLOCKS)

        texts = []
        seen = set()
        for b in blocks:
            t = (b.text or "").strip()
            if not t:
                continue
            t_clean = " ".join(t.split())
            if t_clean not in seen:
                seen.add(t_clean)
                texts.append(t_clean)

        if texts:
            result_flag = 1
            matched_blocks_text = " | ".join(texts)

    except Exception as e:
        result_flag = "Ошибка"
        matched_blocks_text = f"Ошибка для {tt_value}: {e}"
        #print(matched_blocks_text)

    # Запись: 2-й столбец — флаг, 3-й столбец — текст блока(ов) с совпадением
    ws.cell(row=cell.row, column=2, value=result_flag)
    ws.cell(row=cell.row, column=3, value=matched_blocks_text)

# Сохраняем файл
wb.save(excel_path)

print(time.time() - time_s)
print(f"Работы окончены: {datetime.now()}")

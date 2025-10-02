import datetime
import time


# Создаем список с названиями месяцев на русском языке
months = ['Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']

# Получаем текущую дату и время
current_date = datetime.datetime.now()

# Получаем номер текущего месяца
month_number = current_date.month-1 #Заменить при переходном периоде в начале месяца -2, в остальные дни -1
month_old_number = current_date.month-2
# Получаем название текущего месяца из списка
month_name = months[month_number]
month_old_name = months[month_number-1]
# Выводим строку с названием текущего месяца и годом на русском языке

if len(str(month_number)) > 1:
    month_number = (str(current_date.year)+str(month_number+1))
else:
    month_number = (str(current_date.year)+"0"+str(month_number+1))

if len(str(month_old_number)) > 1:
    month_old_number = (str(current_date.year)+str(month_old_number+1))
else:
    month_old_number = (str(current_date.year)+"0"+str(month_old_number+1))

# Получение текущей даты
current_date = datetime.datetime.now()

# Получение дня недели (0 - понедельник, 1 - вторник и т.д.)
current_weekday = current_date.weekday()

# Расчет количества дней для перехода к началу предыдущей недели (с понедельника)
days_to_subtract = current_weekday + 7  # для перехода к предыдущему понедельнику (на 7 дней назад)

# Вычисление даты понедельника предыдущей недели
previous_monday = current_date - datetime.timedelta(days=days_to_subtract-1)

from datetime import datetime, timedelta


def get_first_and_last_day_of_previous_month():
    # Получаем текущую дату
    today = datetime.now()

    # Вычисляем первый день текущего месяца
    first_day_of_current_month = today.replace(day=1)

    # Вычисляем последний день предыдущего месяца
    last_day_of_previous_month = first_day_of_current_month - timedelta(days=1)

    # Вычисляем первый день предыдущего месяца
    first_day_of_previous_month = last_day_of_previous_month.replace(day=1)

    # Форматируем даты в нужный формат
    first_day = first_day_of_previous_month.strftime("%d.%m.%Y")
    last_day = last_day_of_previous_month.strftime("%d.%m.%Y")

    return first_day, last_day


first_day, last_day = get_first_and_last_day_of_previous_month()


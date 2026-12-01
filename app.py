from flask import Flask, render_template, request

app = Flask(__name__)

events_db = {
    "01-01": "Новый год",
    "07-01": "Рождество Христово",
    "14-01": "Старый Новый год",
    "25-01": "Татьянин день",
    "14-02": "День святого Валентина",
    "23-02": "День защитника Отечества",
    "08-03": "Международный женский день",
    "12-04": "День космонавтики",
    "01-05": "Праздник Весны и Труда",
    "09-05": "День Победы",
    "01-06": "День защиты детей",
    "12-06": "День России",
    "08-07": "День семьи, любви и верности",
    "01-09": "День знаний",
    "05-10": "День учителя",
    "04-11": "День народного единства",
    "12-12": "День Конституции РФ",
    "31-12": "Новый год (канун)"
}


@app.route('/', methods=['GET', 'POST'])
def index():
    event = None
    error = None
    entered_date = ""

    if request.method == 'POST':
        date_str = request.form.get('date')
        entered_date = date_str

        if date_str:
            try:
                day, month = date_str.split('-')
                day = int(day)
                month = int(month)

                if 1 <= day <= 31 and 1 <= month <= 12:
                    key = f"{day:02d}-{month:02d}"

                    if key in events_db:
                        event = events_db[key]
                    else:
                        error = f"На {day:02d}.{month:02d} нет памятных событий"
                else:
                    error = "Некорректные значения дня или месяца"
            except ValueError:
                error = "Неверный формат. Используйте ДД-ММ (например, 09-05)"
        else:
            error = "Введите дату"

    return render_template('index.html',
                           event=event,
                           error=error,
                           entered_date=entered_date)


if __name__ == '__main__':
    app.run(debug=True)
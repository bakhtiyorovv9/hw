import sys
def format_date(date: str) -> str:
    month = {
        "01": "Yanvar",
        "02": "Fevral",
        "03": "Mart",
        "04": "Aprel",
        "05": "May",
        "06": "Iyun",
        "07": "Iyul",
        "08": "Avgust",
        "09": "Sentyabr",
        "10": "Oktyabr",
        "11": "Noyabr",
        "12": "Dekabr"
    }
    if month.get(date[1]) == None:
        print("bunday oy mavjud emas")
        return
    day = date[0]
    month_ = month.get(date[1])
    year = date[2]

    print(f"{day} {month_} {year} yil")
    sys.exit()


while True:
    print("Msol uchun: 09.09.2024")
    date = input("Sana kiriting:")
    if "." in date:
        date = date.split(".")
        if 0 < int(date[0]) < 32:
            format_date(date)

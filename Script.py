import webbrowser


menu = (
    "1. NBA\n"
    "2. NFL\n"
    "3. NHL\n"
    "4. UFC\n"
    "5. MLB\n"
)


url_dict = {
    1 : "https://www.nba.com/",
    2 : "https://www.nfl.com/",
    3: "https://www.nhl.com/",
    4: "https://www.ufc.com/",
    5: "https://www.mlb.com/"
}

while True:
    try:
        user_input = int(input(f"What sport page would you like to see? \n{menu}Choice: "))
        value = url_dict[user_input]
        webbrowser.open_new_tab(value)
        break
    except KeyError:
        print("Please pick a valid choice")
        continue









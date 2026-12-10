import cards

while True:
    response = input(
        "Please enter a number of players between 2-10 "
        "or 'bye'/'exit' to quit: "
    ).strip().lower()

    if response in ("bye", "exit"):
        break

    try:
        number_of_players = int(response)

    except ValueError:
        print("Please re-enter a valid number of players between 2-10")

    else:
        if number_of_players > 10 or number_of_players < 2:
            print("Number is too high or too low")
        else:
            hands = cards.deal(number_of_players, 5)

            for hand in hands:
                classification = cards.poker_classification(hand)
                cards_text = " ".join(str(card) for card in hand)
                print(f"{cards_text} is a {classification}")

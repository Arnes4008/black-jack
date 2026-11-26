import random

all_cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]


def calculate_score(cards):
    score = sum(cards)

    while score > 21 and 11 in cards:
        cards[cards.index(11)] = 1
        score = sum(cards)

    return score


def show_result(your_cards, current_score, diller_cards, sum_diller_cards):
    print(f"Your cards: {your_cards}, current_score: {current_score}")
    print(f"Diller's first card: {diller_cards[0]}")


def show_final_result(your_cards, current_score, diller_cards, sum_diller_cards):
    print(f"Your final hand: {your_cards}, final score: {current_score}")
    print(f"Diller's final hand: {diller_cards}, final score: {sum_diller_cards}")

while True:
    offer_play = input(
        "Do you want to play a game of Blackjack? Type 'y' or 'n': "
    ).lower()

    if offer_play in ("n", "no"):
        break

    elif offer_play in ("y", "yes"):

        your_cards = random.sample(all_cards, 2)
        current_score = calculate_score(your_cards)

        diller_cards = random.sample(all_cards, 2)
        sum_diller_cards = calculate_score(diller_cards)

        game_over = False

        if current_score == 21:
            show_final_result(
                your_cards, current_score,
                diller_cards, sum_diller_cards
            )

            if sum_diller_cards == 21:
                print("Push/Draw!")
            else:
                print("You win 😁")

            game_over = True

        while current_score < 21 and not game_over:

            show_result(
                your_cards, current_score,
                diller_cards, sum_diller_cards
            )

            next_move = input(
                "Type 'y' to get another card, type 'n' to pass: "
            ).lower()

            if next_move in ("n", "no"):
                break

            elif next_move in ("y", "yes"):
                your_cards.append(random.choice(all_cards))
                current_score = calculate_score(your_cards)

            else:
                print("Invalid input. Please enter 'y' or 'n'.")
                continue

            if current_score > 21:
                show_final_result(
                    your_cards, current_score,
                    diller_cards, sum_diller_cards
                )
                print("You lose 😤")
                game_over = True

        if not game_over:

            while sum_diller_cards < 17:
                diller_cards.append(random.choice(all_cards))
                sum_diller_cards = calculate_score(diller_cards)

            show_final_result(
                your_cards, current_score,
                diller_cards, sum_diller_cards
            )

            if sum_diller_cards > 21:
                print("You win 😁")

            elif sum_diller_cards > current_score:
                print("You lose 😤")

            elif sum_diller_cards < current_score:
                print("You win 😁")

            else:
                print("Push/Draw!")

    else:
        print("Invalid input. Please enter 'y' or 'n'")

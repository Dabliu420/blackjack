import random
import sys

cards = ['A', 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K']
values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

dealer = []
player = []

# initial cards for player and dealer
i = 0
while i < 2:
    player.append(cards[random.randint(0, 12)])
    dealer.append(cards[random.randint(0, 12)])
    i += 1

print('Your cards are', player[0], 'and', player[1])

total = values[cards.index(player[0])] + values[cards.index(player[1])]
print('Your total is:', total)

if total > 21:
    print('You busted!')
    sys.exit()

print('The dealer starts with', dealer[0])

# player turn
while True:
    choice = input('Hit or stand? (H/S): ').lower()

    if choice == 'h':
        player.append(cards[random.randint(0, 12)])
        print('You drew', player[-1])
        total = total + values[cards.index(player[-1])]

        print('Your total is:', total)

        if total > 21:
            print('You busted!')
            sys.exit()

    elif choice == 's':
        break

    else:
        print('Please enter only H or S')

# reveal dealer second card
print('The dealer’s second card is', dealer[1])

dealer_total = values[cards.index(dealer[0])] + values[cards.index(dealer[1])]
print('Dealer has', dealer_total)

if dealer_total > 21:
    print('Dealer busted, you win!')
    sys.exit()

elif dealer_total < 17:
    print('Dealer must draw (less than 17)')

    while True:
        y = cards[random.randint(0, 12)]
        print('Dealer drew', y)
        dealer_total = dealer_total + values[cards.index(y)]

        if dealer_total > 21:
            print('Dealer busted, you win!')
            sys.exit()

        elif dealer_total >= 17:
            print('Dealer total is', dealer_total)
            break

# final comparison
if dealer_total > total:
    print('Dealer has more than you, you lose')

elif dealer_total < total:
    print('You beat the dealer, you win!')

elif dealer_total == total:
    print('It’s a tie')
      

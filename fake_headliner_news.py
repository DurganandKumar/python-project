#1- import the random module

import random

#2- create subjects

subjects=[
    "Shahrukh khan",
    "virat Kohli",
    "Vivek kumar",
    "A Group of Monkeys ",
    "Prime Minster Modi ji",
    "Auto Rikshaw Driver from Delhi"
]

actions=[
    "launches",
    "cancels",
    "dances with",
    "eats",
    "Declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "at Red Fort",
    "in Mumbai Local Train",
    "a plate of samosa",
    "inside Parliament",
    "at Ganga Ghat",
    "during ipl match"
]

#3- start the headline gereation loop
while True:
    subject= random.choice(subjects)
    action= random.choice(actions)
    places_or_thing= random.choice(places_or_things)

    headline=f" Breaking News: {subject} {action} {places_or_thing} "
    print("\n" + headline)

    user_input = input("\n Do you want another headline ?(yes/no)").strip().lower()
    if user_input == "no":
        break

    #print gooodbye message
    print("\n Thanks for using the fake news Headline genarator. Have a fun day")
import random

subjects_list=["Shahrukh Khan",
          "Virat Kohli",
          "Nirmala Sitharaman",
          "A Mumbai Cat",
          "A Group Of Monkeys",
          "Prime Minister Modi",
          "Auto Rickshaw driver From Delhi"
          ]

actions_list=["Launches",
         "Cancels",
         "Dances With",
         "Eats",
         "Declares War On",
         "orders",
         "Celebrates"
         ]

places_or_things_list=["At Red Fort",
                  "In Mumbai Local Train",
                  "A plate Of Samosa",
                  "Inside Parliament",
                  "At Ganga Ghat",
                  "During IPL Match",
                  "At India Gate"
                  ]

while True:
    subjects=random.choice(subjects_list)
    actions=random.choice(actions_list)
    places_or_things=random.choice(places_or_things_list)

    headline=f" BREAKING NEWS : {subjects} {actions} {places_or_things}"
    print("\n"+headline)

    user_input=input("\nDo You Want Another Headline? (yes/no)").strip().lower()
    if user_input=="no":
        break
   

print("\nThanks For Using The Fake News Headline Generator . Have A Fun Day")


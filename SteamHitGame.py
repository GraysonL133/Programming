import pandas as pd
import random
import sys


# loads data set into python
df = pd.read_csv("steam_game_hits.csv")


# getting random game, by random number
r_game = random.randint(0, 7999)

# extract the data from the random game
#  Non boolean data:
g_id = df['game_id'].values[r_game]
g_title = df['title'].values[r_game]
g_genre = df['genre'].values[r_game]
g_rel_year = df['release_year'].values[r_game]
g_team_size = df['team_size'].values[r_game]
g_price = df['price_usd'].values[r_game]
g_langs = df['languages_supported'].values[r_game]
g_dlcs = df['dlc_count'].values[r_game]
g_file_size = df['file_size_gb'].values[r_game]
g_meta_score = df['metacritic_score'].values[r_game]
g_positive_pct = df['steam_positive_pct'].values[r_game]
g_wishlists = df['wishlists_k'].values[r_game]
g_trailer_views = df['trailer_views_k'].values[r_game]
g_reviews = df['num_reviews'].values[r_game]
g_owners = df['owners_k'].values[r_game]
g_peak_concp = df['peak_concurrent_players'].values[r_game]
g_revenue = df['revenue_musd'].values[r_game]

#  Boolean data, which I have to set as a Boolean
g_indie = (df['is_indie'].values[r_game]=="1")
g_multp = (df['has_multiplayer'].values[r_game]=="1")
g_early_ac = (df['early_access'].values[r_game]=="1")
g_cont_sup = (df['controller_support'].values[r_game]=="1")
g_hit = (df['hit'].values[r_game]=="1") #the main attraction

# Define function
def hint_giver(select):
    if int(select) == 1:
        return print(f"The Revenue of the game is {g_revenue} million USD.")
    elif int(select) == 2:
        return print(f"The Genre of the game is {g_genre}.")
    elif int(select) == 3:
        return print(f"The Metacritic score of the game is {g_meta_score}.")
    elif int(select) == 4:
        return print(f"The percentage of positive reviews is {g_positive_pct}%.")
    elif int(select) == 5:
        return print(f"The peak concurrent player count is {g_peak_concp}.")
    elif int(select) == 6:
        return print(f"The number of people who own the game is {g_owners} thousand people.")
    elif int(select) == 7:
        return print(f"It is {g_multp} that the game has multiplayer.")
    elif int(select) == 8:
        return print(f"The Release year of the game is {g_rel_year}.")
    elif int(select) == 9:
        return print(f"The game supports {g_langs} Language(s).")
    elif int(select) == 10:
        return print(f"The game has {g_reviews} review(s).")
    elif int(select) == 11:
        return print(f"The game costs {g_price} USD.")
    elif int(select) == 12:
        return print(f"The game is in {g_wishlists} thousand wishlists.")
    elif int(select) == 13:
        return print(f"The game's trailer has been viewed {g_trailer_views} thousand times.")
    elif int(select) == 14:
        return print(f"It is {g_indie} that the game is an indie game.")
    elif int(select) == 15:
        return print(f"It is {g_early_ac} that the game was in early access.")
    elif int(select) == 16:
        return print(f"The Developer team consisted of {g_team_size} person/people.")
    elif int(select) == 17:
        return print(f"The game has {g_dlcs} DLC(s).")
    elif int(select) == 18:
        return print(f"The game's file size is {g_file_size} GBs.")
    elif int(select) == 19:
        return print(f"It is {g_cont_sup} that the game has controller support.")
    else:
        return print("invalid selection")


###Game code###

# variables
points = 50

# Start
print("!!STEAM HIT GAME!!\n")
print("""__RULES__
You start with 50 points
Your mission is to guess whether the game given is or isn't a hit on Steam
with the most points remaining
You may recieve hints, but each hint will cost points depending on how big the hint is
If your points reach zero, you loose automatically
you only have one shot at guessing.\n""")

start = input("Would you like to begin? [y/n]: ")
while start:
    if start == 'n':
        print("Ok, goodbye.")
        sys.exit("GAME EXIT")
    elif start == 'y':
        print("Game has started\n\n")
        break
    else:
        start = input("Please input y or n: ")


# Game go here
print(f"Your game is... {g_title}! id:{g_id}\n")

while points > 0: # While their points are greater than 0
    print("""What would you like to do?
    1. Get a hint
    2. Take your final guess""")
    choice = input ("[type 1 or 2]: ")
    while choice:
        if int(choice) == 1:    #chose to get a hint
            print(f"\nYour current points: {points}")
            print("""\t---------------------------------------------
            \t\t:::HINT OPTIONS:::
            \t_20 points_
            1. Revenue (in millions USD)
            
            \t_10 points_
            2. Genre
            3. Metacritic score
            4. Positive review percentage
            5. Peak concurrent player count
            6. Number of owners (in thousands)
            7. Does it have multiplayer?
            
            \t_5 points_
            8. Release year
            9. Languages supported
            10. number of reviews
            11. price (in USD)
            12. Wishlists (in thousands)
            13. Trailer views (in thousands)
            14. Is it indie?
            15. Was it in early access?
            
            \t_1 point_
            16. Developer team size
            17. Number of DLC
            18. File size (in GigaBytes)
            19. Does it have controller support?
            ---------------------------------------------""")
            selection = input("make your selection, or type 'Back' to go back to previous page: ")
            while selection != "Back":  #If the player hasnt typed 'Back', then...
                if selection.isdigit():     #If the selection was a positive integer
                    if int(selection) > 19 or int(selection) < 1:   #Solves Error if selection was 0 or above 19
                        hint_giver(selection)
                        selection = input("Please select a hint, or type 'Back': ")
                    else:
                        hint_giver(selection)
                        if int(selection) == 1: #If selection was in the 20 point category
                            points = points - 20
                            if points < 1:  #If the player gets 0 or less points, breaks to Loose the game by points
                                choice = 3
                                break
                            else:
                                print(f"you now have {points} points.\n")
                                selection = input("Select another hint, or type 'Back': ")  #Repeats selection for player
                        elif int(selection) >= 2 and int(selection) <= 7:   #If selection was in the 10 point category
                            points = points - 10
                            print(f"you now have {points} points.\n")
                            if points < 1:
                                choice = 3
                                break
                            else:
                                selection = input("Select another hint, or type 'Back': ")
                        elif int(selection) >= 8 and int (selection) <= 15: #If selection was in the 5 point category
                            points = points - 5
                            print(f"you now have {points} points.\n")
                            if points < 1:
                                choice = 3
                                break
                            else:
                                selection = input("Select another hint, or type 'Back': ")
                        elif int(selection) >=16 and int(selection) <= 19:  #If selection was in the 1 point category
                            points = points - 1
                            print(f"you now have {points} points.\n")
                            if points < 1:
                                choice = 3
                                break
                            else:   #solves error if selection was anything but a selection, or 'Back'.
                                selection = input("Select another hint, or type 'Back': ")
                        else:   #There is physically no way for Python to reach this point. So I put an easter egg
                                #The phrase is a reference to how in Source games if the game called for an audio id that didn't exist, it would play a sound of Dr. Kleiner saying the phrase. The audio version of the pink and black checker texture.
                            print("D'ohh fiddlesticks! What now?")
                else: #Finishes any other errors
                    print("Invalid selection")
                    selection = input("Please select a hint, or type 'Back': ")
            else: #When the player inputs 'Back', the game goes back to the previous screen
                choice = 3
                break
        elif int(choice) == 2: #When the player chooses to decide
            print("Make your final decision.")
            decision = input(f"Was {g_title} a hit? [y/n]: ")
            while decision: #sets the decision to a Boolean for coding perposes
                if decision == 'y':
                    decision_bool = True
                    break
                elif decision == 'n':
                    decision_bool = False
                    
                else: #solves errors
                    decision = input("Please input y or n: ")
            print("The Results are in!\n You are...\n")
            if decision_bool == g_hit:
                print("CORRECT!!!")
                print(f"You beat the game with {points} points to spare!")
                sys.exit("GAME WON") #Congrats, player won. The game will exit after sharing the point total
            else:
                print("Incorrect...\nBetter luck next time!")
                sys.exit("GAME LOST") #The player looses, the game exits itself.
        else: #This is what allows the game to track the points to see if it goes below the limit
            break        
else: #Point loss 
    print("Oops! you ran out of points.\nsorry, but the game is over.\n\n")
    print(f"{g_title} was infact...") #Just to give closure on the answer to the game.
    if g_hit == True:
        print("A HIT!\n")
    else:
        print("NOT A HIT!\n")
    sys.exit("GAME LOST") #Game exits itself.

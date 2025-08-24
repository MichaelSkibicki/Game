import TemplateSaveData
import json
import pickle
Fighting = False
import time
print(TemplateSaveData.Health)
savefile = input("What was your save file name? ")

try:
    with open(savefile, 'rb') as f:
        print(f"File {savefile} Found")
        Gamehealth = pickle.load(f)
        Gamemaxhealth = pickle.load(f)
        Gamelevel = pickle.load(f)
        Gamexp = pickle.load(f)
        Gamexpneeded = pickle.load(f)
        Gamegold = pickle.load(f)
        Gamename = pickle.load(f)
        Gamepointingame = pickle.load(f)
        Gamestrength = pickle.load(f)
        Gamedefense = pickle.load(f)
        Gamedexterity = pickle.load(f)
except EOFError:
    print(f"Error: The save file is outdated or corrupted. Initializing {savefile} to a default value.")
    Gamehealth = TemplateSaveData.Stats[0]
    Gamemaxhealth = TemplateSaveData.Stats[1]
    Gamelevel = TemplateSaveData.Stats[2]
    Gamexp = TemplateSaveData.Stats[3]
    Gamexpneeded = TemplateSaveData.Stats[4]
    Gamegold = TemplateSaveData.Stats[5]
    Gamename = TemplateSaveData.Stats[6]
    Gamepointingame = TemplateSaveData.Stats[7]
    Gamestrength = TemplateSaveData.Stats[8]
    Gamedefense = TemplateSaveData.Stats[9]
    Gamedexterity = TemplateSaveData.Stats[10]
except FileNotFoundError:
    
    print("No File Found")
    # Define your template data
    Stats = TemplateSaveData.Stats
    Gamehealth = TemplateSaveData.Stats[0]
    Gamemaxhealth = TemplateSaveData.Stats[1]
    Gamelevel = TemplateSaveData.Stats[2]
    Gamexp = TemplateSaveData.Stats[3]
    Gamexpneeded = TemplateSaveData.Stats[4]
    Gamegold = TemplateSaveData.Stats[5]
    Gamename = TemplateSaveData.Stats[6]
    Gamepointingame = TemplateSaveData.Stats[7]
    Gamestrength = TemplateSaveData.Stats[8]
    Gamedefense = TemplateSaveData.Stats[9]
    Gamedexterity = TemplateSaveData.Stats[10]
    with open(savefile, 'wb') as f:
        pickle.dump(Gamehealth, f)
        pickle.dump(Gamemaxhealth, f)
        pickle.dump(Gamelevel, f)
        pickle.dump(Gamexp, f)
        pickle.dump(Gamexpneeded, f)
        pickle.dump(Gamegold, f)
        pickle.dump(Gamename, f) 
        pickle.dump(Gamepointingame, f)
        pickle.dump(Gamestrength, f)
        pickle.dump(Gamedefense, f)
        pickle.dump(Gamedexterity, f) # Assign the template data to 'data' for immediate use
    print(f"New file created with name {savefile}") # Handle case where file doesn't exist yet

def save_game():

    with open(savefile, 'wb') as f:
        pickle.dump(Gamehealth, f)
        pickle.dump(Gamemaxhealth, f)
        pickle.dump(Gamelevel, f)
        pickle.dump(Gamexp, f)
        pickle.dump(Gamexpneeded, f)
        pickle.dump(Gamegold, f)
        pickle.dump(Gamename, f)
        pickle.dump(Gamepointingame, f)
        pickle.dump(Gamestrength, f)
        pickle.dump(Gamedefense, f)
        pickle.dump(Gamedexterity, f)
    print("Game Saved")
    time.sleep(0.5)
    print("When you load the game again, use the same save file name to continue where you left off, and you will be returned to the latest checkpoint in the game.")
    time.sleep(1)
    print(f"{Gamename}, you Have {Gamehealth} Health, You are Level {Gamelevel}, You have {Gamexp} Xp, You need {Gamexpneeded} Xp to level up, You have {Gamegold} Gold")
def battle():
    global Fighting
    global Gamehealth
    global Gamemaxhealth
    global Gamelevel
    global Gamexp
    global Gamexpneeded
    global Gamegold
    global Gamename
    global Gamepointingame
    global Gamestrength
    global Gamedefense
    global Gamedexterity
    Fighting = True
    GoblinHealth = Gamelevel * 5 + 5
    GoblinStrength = Gamelevel *3 +2
    GoblinDefense = Gamelevel+2
    while Fighting:
        choice = input("Would you like to attack or run? ")
        if choice.lower() == "attack":
            damagedone = Gamestrength - GoblinDefense
            if damagedone < 0:
                damagedone = 0
            GoblinHealth -= damagedone
            print(f"You dealt {damagedone} damage to the goblin. Goblin health is now {GoblinHealth}.")
            if GoblinHealth <= 0:
                if GoblinHealth < 0:
                    GoblinHealth = 0
                print("You have defeated the goblin!")
                global Gamexp
                global Gamegold
                Gamexp += GoblinStrength + 2
                Gamegold += 10
                print(f"You gained {GoblinStrength + 2} XP and 10 Gold. You now have {Gamexp} XP and {Gamegold} Gold.")
                Gamehealth = Gamemaxhealth
                while Gamexp >= Gamexpneeded:
                    print("You leveled up!")
                    Gamelevel += 1
                    Gamexp -= Gamexpneeded
                    Gamexpneeded += 10
                    Gamestrength += 2
                    Gamedefense += 2
                    Gamedexterity += 2
                    Gamemaxhealth += 5
                    Gamehealth = Gamemaxhealth
                    print(f"You are now level {Gamelevel}. Your strength, defense, and dexterity have increased by 2. Your max health has increased by 5 and your health is fully restored.")
                Fighting = False
            else:
                damagefromgoblin = GoblinStrength - Gamedefense
                if damagefromgoblin < 0:
                    damagefromgoblin = 0
                Gamehealth -= damagefromgoblin
                print(f"The goblin attacks you and deals {damagefromgoblin} damage. Your health is now {Gamehealth}.")
                if Gamehealth <= 0:
                    print("You have been defeated by the goblin. You wake up back in town.")
                    Fighting = False
                    Gamehealth = Gamemaxhealth
        elif choice.lower() == "run":
            print("You ran away from the goblin and returned to town.")
            Fighting = False
        else:
            print("Invalid choice, please choose again. Say 'attack' or 'run'")

Playing = True
while Playing:
    if Gamepointingame == 1:
        input("Welcome to the Game, Press Enter to Continue")
        Gamename = input("What is your name? ")
        Gamepointingame = 2
    elif Gamepointingame == 2:
        print(f"Hello {Gamename}, Welcome to the Town of Burlington")
        print("In this town, you can fight monsters.")
        Gamepointingame = 3
    elif Gamepointingame == 3:
        choice = input("Would you like to fight a monster? Or would you like to save and exit the game? ")

        
        if choice.lower() == "fight":
            Fighting = True
            print("You walk into the forest and see a wild goblin!")
            battle()
        elif choice.lower() == "save":
            Playing = False
            print("Saving Game...")
            time.sleep(1)
        else:
            print("Invalid choice, please choose again. Say 'fight' or 'save'")
save_game()

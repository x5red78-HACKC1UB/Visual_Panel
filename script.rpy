# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Ray")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg doors

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show eileen happy

    # These display lines of dialogue.
    "HELLO"
    e "which door should I choose"
menu:
    "Door 1": 
        "You open Door 1."
        jump choice_door1
   
    "Door 2": 
        "You open Door 2."
        jump choice_door2
   
     
label choice_door1 :
    
       scene bg moon 
       show ray happy
       e "DA MOOOOON!"
       return

label choice_door2 :

     scene bg library
     show ray happy
     e "Books?"
     return



    # This ends the game.
     return

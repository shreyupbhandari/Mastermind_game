#Name: Shreyup Bhandari
#Date: 29-10-25
#Purpose: Mastermind Mini Project


from graphics import *
import random

def window_draw(game_window):
    
    game_window.setBackground("white")
    main_box=Rectangle(Point(50,100),Point(350,650))
    main_box.setOutline("black")
    main_box.draw(game_window)
    hidden_box=Rectangle(Point(180,100),Point(335,150))
    hidden_box.setOutline("black")
    hidden_box.draw(game_window)
    locked_text=Text(Point(257.5,125),"Locked")
    locked_text.setSize(36)
    locked_text.draw(game_window)
    submit_rectangle=Rectangle(Point(50,700),Point(100,750))
    submit_rectangle.setOutline("black")
    submit_rectangle.setFill("grey")
    submit_rectangle.draw(game_window)
    submit_text=Text(Point(75,725),"Go!")
    submit_text.setSize(18)
    submit_text.draw(game_window)
    #Looping through the set coordinates in accordance to the main rectangular's area
    for i in range(200,593,56):
        box_lines=Line(Point(50,i),Point(350,i))
        box_lines.draw(game_window)
    
    #Drawing circles for the main board by looping in rows and columns
    circle_initial_xcoordinate=200
    circle_initial_ycoordinate=228
    for i in range(8):
        for j in range(4):
                box_circle=Circle(Point(circle_initial_xcoordinate,circle_initial_ycoordinate),15)
                box_circle.draw(game_window)
                circle_initial_xcoordinate+=38
        circle_initial_ycoordinate+=56
        circle_initial_xcoordinate=200
    #for options box, made list to track colors easily through a loop
    optionscircle_y=256
    colorlist=["Blue","Green","Pink","Purple","Red","Yellow"]
    
    for j in range(6):
        options_circle=Circle(Point(450,optionscircle_y),16)
        options_circle.setFill(colorlist[j])
        options_text=Text(Point(400,optionscircle_y),colorlist[j])
        options_text.setSize(18)
        options_text.draw(game_window)
        options_circle.draw(game_window)
        optionscircle_y+=56
    
    playing_game(game_window,locked_text)

def playing_game(game_window,locked_text):
    i_position_match=0
    i_color_match=0
    y_range_total=[]#list to keep the y-coordinates of the option circles
    option_y1=240 #calculated this by reducing the centre point by the radius of the circle drawn
    option_y2=272
    winner_text=Text(Point(300,50),"You Won!")
    winner_text.setFill("red")
    winner_text.setSize(24)
    loser_text=Text(Point(300,50),"You Lost!")
    loser_text.setFill("red")
    loser_text.setSize(24)
    
    attempts_left_text=Text(Point(475,50),"Attempts Left:")
    attempts_left_text.setSize(15)
    attempts_left_text.setFill("black")
    attempts_left_text.draw(game_window)
    attempt_counter=8
    attempts_number=Text(Point(530,50),attempt_counter)
    attempts_number.setFill("red")
    attempts_number.setSize(15)
    attempts_number.draw(game_window)
    secret_code=master_code()
    color_match_checked_already=[]

    #store secret code in a temp list to account for white pegs, otherwise, it's very troublesome
    temp_store_secret_code=secret_code[:]
    

    #checks for the ranges in which the option circles' y coordinates are
    #we dont do this for x coordinate because the x coordinates can be fixed
    for j in range(6):
        for items in range(option_y1,option_y2):
            y_range_total.append(items)
        option_y1+=56
        option_y2+=56
    
    #getting mouse click for the first time in the game
    x_coordinate,y_coordinate=clickpoint(game_window)

    #this is the portion that is not necessary, but was still done to enhance the game experience
    circle_initial_xcoordinate=200
    circle_initial_ycoordinate=620
    peg_initial_xcoordinate=70
    check_list=[]
    already_checked_color_match=[]
    already_checked_position_match=[]
    for i in range(8):#looping through the 32 circles
        for j in range(4):
                #checking if they click the options and then keeping track of which one they click
                while x_coordinate not in range(434,466) or y_coordinate not in y_range_total:
                     x_coordinate,y_coordinate=clickpoint(game_window) 
                #drawing a circle on top of the existing one
                new_circle=Circle(Point(circle_initial_xcoordinate,circle_initial_ycoordinate),15)
                #only y-coordinate is required since the x-coordinates will be the same for all the options
                if y_coordinate in range(240,272):
                    new_circle.setFill("blue")
                    new_circle.draw(game_window)
                    check_list.append("Blue")
                elif y_coordinate in range(296,328):
                    new_circle.setFill("green")
                    new_circle.draw(game_window)
                    check_list.append("Green")
                elif y_coordinate in range(352,384):
                    new_circle.setFill("pink")
                    new_circle.draw(game_window)
                    check_list.append("Pink")
                elif y_coordinate in range(408,440):
                    new_circle.setFill("purple")
                    new_circle.draw(game_window)
                    check_list.append("Purple")
                elif y_coordinate in range(464,496):
                    new_circle.setFill("Red")
                    new_circle.draw(game_window)
                    check_list.append("Red")
                elif y_coordinate in range(520,552):
                    new_circle.setFill("yellow")
                    check_list.append("Yellow")
                    new_circle.draw(game_window)
                circle_initial_xcoordinate+=38

                x_coordinate,y_coordinate=clickpoint(game_window)
        #to make user press the go button. Otherwise, the game wont continue
        while x_coordinate not in range(50,100) or y_coordinate not in range(700,750):
            x_coordinate,y_coordinate=clickpoint(game_window)
        #making a temp list for check list as well to account for white pegs, made it here because this part of the loop
        #is when an attempt is completed
        temp_store_check_list=check_list[:]
        #looping through the check list
        for i in range(4):
            if check_list[i]==secret_code[i]:
                i_position_match+=1
                temp_store_secret_code[i]="done"#to eliminate the color appearing in white peg
                #put a different name because these two are being checked against each other, and the whole point of doing this was because we want to remove the colors
                #with position match. If, colors of the same are left, it is being checked for color match
                temp_store_check_list[i]="done1"
                already_checked_position_match.append(check_list[i])
        #check for color match through the two temp. lists we created. 
        for i in range(4):
            if temp_store_check_list[i] in temp_store_secret_code:
                i_color_match+=1
                temp_store_secret_code.remove(temp_store_check_list[i])
            
        #calling the peg checker
        peg_checker(i_position_match,i_color_match,game_window,circle_initial_ycoordinate,peg_initial_xcoordinate)
        #added the extra feature of showing the number of attempts that are left
        attempt_counter-=1
        attempts_number.undraw()   
        attempts_number=Text(Point(530,50),attempt_counter)
        attempts_number.setFill("red")
        attempts_number.setSize(15)
        attempts_number.draw(game_window)
        if i_position_match==4:
            winner_text.draw(game_window)
            release_master_code(game_window,locked_text,secret_code,winner_text,loser_text)
        
        #ensuring that the positions do not add up so putting that to zero again   
        i_position_match=0
        i_color_match=0
        check_list.clear()#clearing list after one round
        color_match_checked_already.clear()
        temp_store_secret_code=secret_code[:]
        circle_initial_xcoordinate=200
        circle_initial_ycoordinate-=56
        peg_initial_xcoordinate=70

    #the user loses after not matching the combination in the 8 attempts it is given
    loser_text.draw(game_window)
    release_master_code(game_window,locked_text,secret_code,winner_text,loser_text)
    
#function to check the number of pegs required
def peg_checker(i_position_match,i_color_match,game_window,circle_initial_ycoordinate,peg_initial_xcoordinate):
    for i in range(i_position_match):
        black_peg_drawer(game_window,peg_initial_xcoordinate,circle_initial_ycoordinate)
        peg_initial_xcoordinate+=10
    for i in range(i_color_match):
        white_peg_drawer(game_window,peg_initial_xcoordinate,circle_initial_ycoordinate)
        peg_initial_xcoordinate+=10
    
#function to draw black peg
def black_peg_drawer(game_window,peg_initial_xcoordinate,circle_initial_ycoordinate):
    peg_circle=Circle(Point(peg_initial_xcoordinate,circle_initial_ycoordinate),2.5)
    peg_circle.setFill("black")
    peg_circle.draw(game_window)
    
#function to draw white peg
def white_peg_drawer(game_window,peg_initial_xcoordinate,circle_initial_ycoordinate):
    peg_circle=Circle(Point(peg_initial_xcoordinate,circle_initial_ycoordinate),2.5)
    peg_circle.draw(game_window)
    
#function that only passes coordinates of the mouseclick
def clickpoint(game_window):
    getcoordinates=game_window.getMouse()
    x_coordinate=getcoordinates.getX()
    y_coordinate=getcoordinates.getY()
    return x_coordinate,y_coordinate

#releases master code if player wins or doesn't guess in their 8 attempts
#also gives them the options to exit or try again
#the master code is not shown until this function is "unlocked"
def release_master_code(game_window,locked_text,secret_code,winner_text,loser_text):
    
    #for circles inside the hidden box, same radius as the box circle, and the same row
    hiddencircle_x=200
    locked_text.undraw()
    #looping four times cause the master code consists four entries
    for i in range(4):
        hidden_circle=Circle(Point(hiddencircle_x,125),15)
        #storing the secret code in list help filling the colors easily
        hidden_circle.setFill(secret_code[i])
        hidden_circle.draw(game_window)
        hiddencircle_x+=38

    #exit button to close the game
    exit_button=Rectangle(Point(100,700),Point(150,750))
    exit_button.setFill("grey")
    exit_button_text=Text(Point(125,725),"Exit")
    exit_button_text.setSize(18)
    exit_button.draw(game_window)
    exit_button_text.draw(game_window)
    #try again button to play another game
    try_button=Rectangle(Point(200,700),Point(350,750))
    try_button.setFill("grey")
    try_button_text=Text(Point(275,725),"Try Again")
    try_button_text.setSize(18)
    try_button.draw(game_window)
    try_button_text.draw(game_window)
    x_coordinate,y_coordinate=clickpoint(game_window)
    #checking if they hit the range of the exit and try again button
    while x_coordinate not in range (100,350) or y_coordinate not in range(700,750):
        x_coordinate,y_coordinate=clickpoint(game_window)
    #if the user clicks the exit button
    if x_coordinate in range(100,150) and y_coordinate in range(700,750):
        game_window.close()
    #if the user clicks the try again portion
    elif x_coordinate in range (200,350) and y_coordinate in range(700,750):
        game_window.delete("all")#method to delete the screen after the user wants to try again
        window_draw(game_window)
#function to generate the random code  
def master_code():
    #getting the code that is randomly generated by the computer, could have used random.choice, but chose this
    #since we were not taught that method
    colorlist1=["Blue","Green","Pink","Purple","Red","Yellow"]
    secret_code=[]
    s_random_value=''
    for i in range(4):
        i_random=random.randint(0,5)
        s_random_value=colorlist1[i_random]
        secret_code.append(s_random_value)
    return secret_code
        
        
def main():
    game_window=GraphWin("Mastermind",600,800)
    window_draw(game_window)

main()

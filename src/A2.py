#import necessary libraries
from tkinter import *
from datetime import date

#Create windpw
root = Tk()
root.title('Getting started with Widgets')
root.geometry('400x300')

#Add Widgets
#Add label
lb1 = Label(text="hey There!", fg="white", bg="#072F5F", height=1, width=300)

#Add label for getting name as input from user
#Use Entry Widget to create a text box for user to enter details
name_lb1 = Label(text="full Name", bg="#3895D3")
name_entry = Entry()

#Function to display a Message
def display():
    #Read input given by user
    name = name_entry.get()
    #Declaring a global variable
    #To make it accessible anywhere in the program
    global message
    message = "Welcome to the Application! \nToday's date is: "
    greet = "Hello "+name+"\n"
    #Display detauls in a text box
    #Specify where to add the details inside the box
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

#Add a Text Widget to display information/messages
text_box = Text(height=3)

#Add button and give of command as name of the function
#press button, display function will be called automactically
btn = Button(text="Begin", command=display, height=1, bg="#1261A0", fg='white')

#orgonaize all the widgets in the window
lb1.pack()
name_lb1.pack()
name_entry.pack()
btn.pack()
text_box.pack()

#Start the GUI event loop
root.mainloop()
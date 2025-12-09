from tkinter import *
import requests

### setting colour codes
DARKRED = "#A0153E"
DEEPBLUE = "#00224D"

def get_quote():
    try:
        response = requests.get("https://api.kanye.rest")
        #response.raise_for_status()
        '''Above one will raise an HTTPError if the HTTP request returned an unsuccessful status code (i.e., anything in the 4xx 
        or 5xx range). If not handled in a try-except block, this error will print a full traceback to the console, 
        which can be messy in a production environment.'''
        data = response.json()
        print(data, response.status_code) #For http status codes https://www.httpstatus.com.br/
        if response.status_code == 200:
            canvas.itemconfigure(quote_text, text=data['quote'], font=("Arial", 18, "bold"))
        else:
            print("Something went wrong while pulling API response")
    except requests.exceptions.RequestException as e:
        '''Above one is a base exception class for all exceptions raised by requests. By using it in the except block, 
        any requests-related error will be handled without printing the traceback.'''
        print("An HTTP exception occurred:",  e)

# Configure the app window
window = Tk()
window.title("Kanye Says...")
window.config(padx=50, pady=50, bg= DARKRED)

# Configure the Quote body
canvas = Canvas(width=300, height=414, bg=DEEPBLUE)
background_img = PhotoImage(file="background.png")
canvas.create_image(150, 207, image=background_img)
quote_text = canvas.create_text(150, 207, text="Kanye Quote goes here...", width=250, font=("Arial", 30, "bold"), fill= DARKRED)
canvas.grid(row=0, column=0)

# Configure the button
kanye_img = PhotoImage(file="kanye.png")
kanye_button = Button(image=kanye_img, highlightthickness=0, command=get_quote)
kanye_button.grid(row=1, column=0)


window.mainloop()
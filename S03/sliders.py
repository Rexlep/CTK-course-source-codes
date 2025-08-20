import customtkinter as ctk

root = ctk.CTk()
root.geometry('600x500')

def slider_event(value):
    print('The slider value is: ', value)

slider = ctk.CTkSlider(master=root, from_=0, to=100, button_color="#F109CA", button_hover_color="#7A0567",
                        progress_color="#00FF62", command=slider_event, number_of_steps=10, orientation='vertical')

slider.pack()

print(slider.get())

root.mainloop()
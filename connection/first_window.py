import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# Define global variables
root_first = None
background_label = None
original_image = None

# Default book and author
DEFAULT_BOOK = "Harry Potter and the Sorcerer's Stone"
DEFAULT_AUTHOR = "J.K. Rowling"

# Dummy book data (simulating DB row)
DUMMY_BOOK_DATA = (
    1,  # Book ID
    DEFAULT_BOOK,
    DEFAULT_AUTHOR,
    "Fantasy",
    10,  # Number of copies
    4.8,  # Ratings
    "Children's Literature"
)

# Dummy feedback data (simulating feedback table rows)
DUMMY_FEEDBACK_DATA = [
    (DEFAULT_BOOK, DEFAULT_AUTHOR, "Loved the magic!", "Amazing storytelling.", "Great characters.", "A classic!", "Must read!"),
]


def search_database(book_name, author):
    # Instead of searching DB, compare with default
    if book_name.strip() == DEFAULT_BOOK and author.strip() == DEFAULT_AUTHOR:
        display_data(DUMMY_BOOK_DATA, book_name, author)
    else:
        messagebox.showinfo(
            "Book Not Found",
            f"The book '{book_name}' by '{author}' was not currently present in our Library.\nTHANK YOU🙏"
        )


def display_data(data, book_name, author):
    global root_first
    # Close the first window
    root_first.destroy()
    
    # Create the second window for displaying book details
    root_second = tk.Tk()
    root_second.title("Book Details")
    
    screen_width = root_second.winfo_screenwidth()
    screen_height = root_second.winfo_screenheight()
    root_second.geometry(f"{screen_width}x{screen_height}+0+0")
    
    # Load background image
    background_image = Image.open("C:/Users/ADMIN/Desktop/bibiloseek/assets/sanj2.png")
    background_image = background_image.resize((screen_width, screen_height))
    background_photo = ImageTk.PhotoImage(background_image)

    background_label = tk.Label(root_second, image=background_photo)
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    # Create a frame
    frame = tk.Frame(root_second, bg="#e8c08c")
    frame.place(relx=0.3, rely=0.45, anchor="center")
    
    # Display book details
    labels = [
        ("Book ID", data[0]), 
        ("Book Name", data[1]), 
        ("Author", data[2]), 
        ("Genre", data[3]), 
        ("Number of Copies", data[4]), 
        ("Average Ratings", data[5]),
        ("Books Section", data[6])
    ]
              
    for i, (column_name, value) in enumerate(labels):
        label_name = tk.Label(frame, text=f"{column_name}:", bg="#e8c08c", fg="black", font=("Arial", 30))
        label_name.grid(row=i, column=0, padx=(50,10), pady=10, sticky="w")
        label_value = tk.Label(frame, text=str(value), bg="#e8c08c", fg="black", font=("Arial", 30))
        label_value.grid(row=i, column=1, padx=(10,50), pady=10, sticky="w")

    # Feedback button
    def display_feedback():
        root_second.destroy()
        display_feedback_data(DUMMY_FEEDBACK_DATA)
    
    btn_feedback = tk.Button(root_second, text="Feedback", command=display_feedback,
                             font=("Arial", 15), bg="black", fg="white", width=10)
    btn_feedback.place(relx=0.8, rely=0.8, anchor="center")
    
    # Back button
    def go_back():
        root_second.destroy()
        show_first_page()
        
    btn_back = tk.Button(root_second, text="Back", command=go_back,
                         font=("Arial", 15), bg="black", fg="white", width=10)
    btn_back.place(relx=0.2, rely=0.8, anchor="center")
    
    root_second.mainloop()


def display_feedback_data(feedback_data):
    feedback_window = tk.Tk()
    feedback_window.title("Feedback Data")

    screen_width = feedback_window.winfo_screenwidth()
    screen_height = feedback_window.winfo_screenheight()
    feedback_window.geometry(f"{screen_width}x{screen_height}+0+0")
    
    background_image = Image.open("C:/Users/ADMIN/Desktop/bibiloseek/assets/sanj.png")
    background_image = background_image.resize((screen_width, screen_height))
    background_photo = ImageTk.PhotoImage(background_image)

    background_label = tk.Label(feedback_window, image=background_photo)
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    frame = tk.Frame(feedback_window, bg="#dedac5")
    frame.place(relx=0.3, rely=0.45, anchor="center")

    # Show feedback data
    for i, data in enumerate(feedback_data):
        for j, (column_name, value) in enumerate(zip(
            ["Book Name", "Author", "Feedback1", "Feedback2", "Feedback3", "Feedback4", "Feedback5"], data
        )):
            label_name = tk.Label(frame, text=f"{column_name}:", bg="#dedac5", fg="black", font=("Arial", 30, "bold"))
            label_name.grid(row=i*7+j, column=0, padx=10, pady=10, sticky="w")
            label_value = tk.Label(frame, text=str(value), bg="#dedac5", fg="black", font=("Arial", 30))
            label_value.grid(row=i*7+j, column=1, padx=10, pady=10, sticky="w")      

    # "Give Feedback"
    give_feedback_label = tk.Label(frame, text="Give Feedback:", bg="#dedac5", fg="black", font=("Arial", 30, "bold"))
    give_feedback_label.grid(row=len(feedback_data)*7, column=0, padx=10, pady=10, sticky="w")

    feedback_entry = tk.Entry(frame, font=("Arial", 30))
    feedback_entry.grid(row=len(feedback_data)*7, column=1, padx=10, pady=10, sticky="w")

    enter_button = tk.Button(frame, text="Enter", command=lambda: enter_feedback(feedback_entry),
                             font=("Arial", 25))
    enter_button.grid(row=len(feedback_data)*7, column=3, padx=10, pady=10, sticky="w")

    exit_button = tk.Button(frame, text="Exit", command=feedback_window.destroy, font=("Arial", 30))
    exit_button.grid(row=len(feedback_data)*7+1, columnspan=2, padx=10, pady=10)

    feedback_window.mainloop()


def enter_feedback(feedback_entry):
    feedback = feedback_entry.get()
    print("Feedback received:", feedback)
    messagebox.showinfo("Thank You", "Your feedback has been submitted successfully!")


def show_first_page():
    global root_first, background_label, original_image
    root_first = tk.Tk()
    root_first.title("Book Search")

    original_image = Image.open("C:/Users/ADMIN/Desktop/bibiloseek/assets/sanj5.png")

    screen_width = root_first.winfo_screenwidth()
    screen_height = root_first.winfo_screenheight()
    resized_image = original_image.resize((screen_width, screen_height))
    background_image_tk = ImageTk.PhotoImage(resized_image)

    background_label = tk.Label(root_first, image=background_image_tk)
    background_label.place(x=0, y=0, relwidth=1, relheight=1)
    root_first.geometry(f"{screen_width}x{screen_height}+0+0")
        
    # Frame for book name
    frame_book_name = tk.Frame(root_first)
    frame_book_name.pack(pady=(100, 20))

    label_book_name = tk.Label(frame_book_name, text="Book Name:", font=("Arial", 20))
    label_book_name.pack(side=tk.LEFT, padx=(10, 5))

    entry_book_name = tk.Entry(frame_book_name, font=("Arial", 20))
    entry_book_name.pack(side=tk.LEFT, padx=(0, 10))
    entry_book_name.insert(0, DEFAULT_BOOK)

    # Frame for author
    frame_author = tk.Frame(root_first)
    frame_author.pack(pady=50)

    label_author = tk.Label(frame_author, text="Author:", font=("Arial", 20))
    label_author.pack(side=tk.LEFT, padx=(10, 5))

    entry_author = tk.Entry(frame_author, font=("Arial", 20))
    entry_author.pack(side=tk.LEFT, padx=(0, 10))
    entry_author.insert(0, DEFAULT_AUTHOR)

    # Search button
    btn_search = tk.Button(
        root_first,
        text="Search",
        command=lambda: search_database(entry_book_name.get(), entry_author.get()),
        bg="green", fg="white", font=("Arial", 20)
    )
    btn_search.pack(pady=(screen_height//20, screen_height//10))

    root_first.bind("<Configure>", resize_image)
    root_first.mainloop()


def resize_image(event):
    global background_label, original_image
    window_width = event.width
    window_height = event.height
    resized_image = original_image.resize((window_width, window_height))
    resized_image_tk = ImageTk.PhotoImage(resized_image)
    background_label.config(image=resized_image_tk)
    background_label.image = resized_image_tk


if __name__ == "__main__":
    show_first_page()

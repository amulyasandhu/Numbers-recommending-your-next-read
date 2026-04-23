from ai import call_gpt

from ai import call_gpt

def main():
    date = input("Enter a date (MM-DD): ")
    preference = input("Do you want a book, manga, or both? ").strip().lower()
    print("Numbers spinning your mystic read <3 ")

# Define type text
    if preference == 'book':
        type_text = "a book"
    elif preference == 'manga':
        type_text = "a manga"
    else:
        type_text = "a book or manga"

    prompt = (f"Based on the date {date}, recommend a book.Interpret the date mystically — as if the date influences the story's theme or mood. Let the story feel like it was meant for someone born on or connected to this day and should feel special for this date." )

    print(call_gpt(prompt))



if __name__ == "__main__":
    main()
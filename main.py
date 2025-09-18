import requests
import tkinter as tk
import webbrowser


def fetch_books(query):
    url = f"https://www.googleapis.com/books/v1/volumes?q={query}&maxResults=5"
    response = requests.get(url)
    data = response.json()

    books = []
    for item in data.get('items', []):
        title = item['volumeInfo'].get('title', 'No Title')
        authors = item['volumeInfo'].get('authors', ['Unknown Author'])
        link = item['volumeInfo'].get('infoLink', '')
        books.append((title, authors, link))

    return books


def show_books():
    user_input = entry.get()
    results_text.delete('1.0', tk.END)  # Clear previous results

    if not user_input.strip():
        results_text.insert(tk.END, "Please enter a genre or topic.\n")
        return

    books = fetch_books(user_input)
    if not books:
        results_text.insert(tk.END, "No recommendations found.\n")
    else:
        for i, (title, authors, link) in enumerate(books, 1):
            results_text.insert(tk.END, f"{i}. {title} by {', '.join(authors)}\n")
            results_text.insert(tk.END, f"   [More Info]({link})\n\n")


def open_link(event):
    try:
        line = results_text.get("insert linestart", "insert lineend")
        if "http" in line:
            url = line.strip()
            webbrowser.open(url)
    except:
        pass


# GUI Setup
root = tk.Tk()
root.title("Mini Book Bot")
root.geometry("500x400")

label = tk.Label(root, text="Enter your interest (e.g., fiction, productivity):", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=5)

button = tk.Button(root, text="Get Recommendations", command=show_books, bg="lightblue", font=("Arial", 11))
button.pack(pady=10)

results_text = tk.Text(root, height=15, width=60, wrap='word', font=("Arial", 10))
results_text.pack(pady=5)
results_text.bind("<Button-1>", open_link)  # Detect clicks for URLs

root.mainloop()

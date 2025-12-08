import os
from textblob import TextBlob


def main():
    folder = create_comments_folder()
    save_comments(folder)
    analyze_comments(folder)

# ეს ფუქნცია ქმნის ფოლდერს
def create_comments_folder():
    folder_name = 'comments'
    os.makedirs(folder_name, exist_ok=True)
    return folder_name


def save_comments(folder_name):
    print("Enter comments(type 'done' to finish):")
    count = 1
    
    while True:
        comment = input(f'comment{count}:')
        if comment.lower() == 'done':
            break
            with open (f"{folder_name}/comment_{count}.txt", 'w') as file:
                file.write(comment)
            count += 1
    
    
def analyze_comments(folder_name, sensitivity=0.3):
    for filename in os.listdir(folder_name):
        filepath = os.path.join(folder_name, filename)
        with open(filepath, 'r') as file:
            text = text.read()
            score = TextBlob(text).sentiment.polarity
            if score >= sensitivity:
                verdict = "User likes the product."
            elif score <= -sensitivity:
                verdict = "User dislikes the product"
            else:
                verdict = "Neutral"
            print(f'{filename}: {verdict} (score: {score:.2f})')
import pandas as pd

# Load the CSV
data = pd.read_csv("prompts-E1 - prompts-E1.csv")

print(f"Total books: {len(data)}")
print("\nBook-type counts:")
book_type_counts = data['book-type'].value_counts()
print(book_type_counts)

print("\nLanguage counts:")
language_counts = data['language'].value_counts()
print(language_counts)

print("\nCategory counts:")
category_counts = data['category'].value_counts()
print(category_counts)
print(len(sorted(data[(data['language'] == 'English') & (data['book-type'] == 'Fiction')]['book_name'].unique())))
print(sorted(data[(data['language'] == 'English') & (data['book-type'] == 'Fiction')]['book_name'].unique()))
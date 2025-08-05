import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
import string

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

text = """
My name is Disha Dhakne, a final-year Computer Engineering student from Kopargaon.
I study at Sanjivani College of Engineering and have a deep interest in AI, IoT, and cybersecurity.
I have worked on several projects including a Smart Health Monitoring System and an Inventory Management System using the MERN stack.

"""

tokens = word_tokenize(text.lower())

tokens = [word for word in tokens if word not in string.punctuation]


stop_words = set(stopwords.words('english'))
filtered_tokens = [word for word in tokens if word not in stop_words]

stemmer = PorterStemmer()
stemmed_tokens = [stemmer.stem(word) for word in filtered_tokens]


lemmatizer = WordNetLemmatizer()
lemmatized_tokens = [lemmatizer.lemmatize(word) for word in filtered_tokens]

print("==========================================================")
print("Filtered Tokens (No Stopwords):", filtered_tokens)
print("==========================================================")
print("Stemmed Tokens:", stemmed_tokens)
print("==========================================================")
print("Lemmatized Tokens:", lemmatized_tokens)

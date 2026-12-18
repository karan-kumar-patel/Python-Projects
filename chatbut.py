responses= {
    "hello": "Hello! Kaise ho?",
    "hi": "Hi! Aapka swagat hai.",
    "hey": "Hey! Main aapki madad ke liye yahan hoon.",
    "good morning": "Good Morning! Aapka din shubh ho.",
    "good afternoon": "Good Afternoon!",
    "good evening": "Good Evening!",
    "good night": "Good Night! Achhi neend lijiye.",
    "how are you": "Main theek hoon. Aap kaise hain?",
    "what is your name": "Main ek chatbot hoon.",
    "who made you": "Mujhe Python se banaya gaya hai.",
    "what can you do": "Main sawalon ke jawab de sakta hoon.",
    "thank you": "Aapka swagat hai.",
    "thanks": "Khushi hui madad karke.",
    "bye": "Alvida! Phir milenge.",
    "see you later": "Jaldi milte hain.",
    "how old are you": "Main ek software hoon, meri umar nahi hoti.",
    "where are you from": "Main internet ki duniya se hoon.",
    "are you human": "Nahi, main ek chatbot hoon.",
    "tell me a joke": "Teacher: Homework kahan hai? Student: Sir, network issue tha!",
    "tell me something interesting": "Honey kabhi kharab nahi hota.",
    "what is python": "Python ek popular programming language hai.",
    "what is java": "Java ek object-oriented programming language hai.",
    "what is html": "HTML web pages banane ke liye use hoti hai.",
    "what is css": "CSS web page ko style karne ke liye use hoti hai.",
    "what is javascript": "JavaScript web pages ko interactive banati hai.",
    "what is ai": "AI ka matlab Artificial Intelligence hai.",
    "what is machine learning": "Machine Learning AI ki ek branch hai.",
    "what is data science": "Data Science data ka analysis karne ka field hai.",
    "what is a computer": "Computer ek electronic device hai.",
    "what is internet": "Internet duniya bhar ke computers ka network hai.",
    "what is email": "Email electronic mail hota hai.",
    "what is a browser": "Browser websites dekhne ke liye use hota hai.",
    "what is google": "Google ek search engine company hai.",
    "what is chatgpt": "ChatGPT ek AI chatbot hai.",
    "what is a database": "Database data store karne ka system hai.",
    "what is sql": "SQL database query language hai.",
    "what is cloud computing": "Cloud Computing internet par computing services dena hai.",
    "what is cybersecurity": "Cybersecurity systems ko secure rakhne ka field hai.",
    "what is an operating system": "Operating System computer ko manage karta hai.",
    "what is windows": "Windows Microsoft ka operating system hai.",
    "what is linux": "Linux ek open-source operating system hai.",
    "what is android": "Android mobile operating system hai.",
    "what is iphone": "iPhone Apple ka smartphone hai.",
    "what is a laptop": "Laptop portable computer hota hai.",
    "what is a keyboard": "Keyboard typing ke liye use hota hai.",
    "what is a mouse": "Mouse cursor control karne ke liye use hota hai.",
    "what is programming": "Programming computer ko instructions dene ki process hai.",
    "what is coding": "Coding software banane ki process hai.",
    "what is software": "Software instructions ka collection hota hai.",
    "what is hardware": "Hardware computer ke physical parts hote hain."
}


while True:
    question = input("You: ").lower()

    if question == "bye":
        print("Bot: Goodbye!")
        break

    if question in responses:
        print("Bot:", responses[question])

    else:
        print("Bot: I don't know this.")
        new_answer = input("Teach me answer: ")

        responses[question] = new_answer
        print("Bot: Learned new response!")
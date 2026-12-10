import random

templates = [
    {
        "text":  "A :adjective ghost is :adverb behind you!",
        "author": "rtoal"
    },
    {
        "text": "The :color :noun is :verb at you!",
        "author": "rbettis"
    },
    { 
        "text": "The mysterious :noun lies :preposition the mansion!",
        "author": "rbettis"
    },
    {
        "text": "Behold the :adjective of :noun, who will :verb you!",
        "author": "rbettis"
    },
    {
        "text": "Hike for :number miles to :place where the :color :flower blooms.",
        "author": "rbettis"
    },
    {
        "text": "The brave :noun :verb :adverb :preposition the middle of danger.",
        "author": "rbettis"
    },
    {
        "text": "Long ago, the :noun :verb the world, discovering :place.",
        "author": "rbettis"
    },
    {
        "text": "The :adjective :noun :verb his :animal.",
        "author": "rbettis"
    },
    {
        "text": "He :verb his :noun :adverb.",
        "author": "rbettis"
    },
    {
        "text": "The :noun struck the :place with a :adjective :weapon!",
        "author": "rbettis"
    }
    
    
]

yes_answers = {"yes", "sí", "si", "oui", "yup", "bet", "yep", "y"}


while True:
    provided_words = {}
    current_template = random.choice(templates)
    words = (current_template["text"]).split()
 
 
   
    for placeholder in words:
        punctuation = ""

        if placeholder[-1] in ".,!?":
            punctuation = placeholder[-1]
        
        if placeholder.startswith(":"):
            response=input(
                f"Provide word that fits description "
                f"{placeholder[1:].rstrip('.,!?')}: "
                ).strip()
            while not (1 <= len(response) <= 30):
                response=input("Enter 1 to 30 characters.").strip()
            provided_words[placeholder] = response + punctuation

    user_sentence = current_template["text"]

    for word in provided_words:
        user_sentence = user_sentence.replace(
            word, 
            provided_words[word]
            ).strip()

    print(user_sentence)
    print()
    print(f"Sentence Template by {current_template['author']}")
    print()
    print()
    response=input("Would you like to play again? ").strip().lower()
    if response not in yes_answers:
        print("Thanks for playing!")
        break
    
   







  

  
  



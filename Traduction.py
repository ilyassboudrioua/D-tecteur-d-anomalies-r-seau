import random

words = [
    {"spanish": "de", "english": "of/from"},
    {"spanish": "la", "english": "the (feminine)"},
    {"spanish": "que", "english": "that/which"},
    {"spanish": "el", "english": "the (masculine)"},
    {"spanish": "en", "english": "in/on"},
    {"spanish": "y", "english": "and"},
    {"spanish": "a", "english": "to"},
    {"spanish": "los", "english": "the (plural masculine)"},
    {"spanish": "del", "english": "of the/from the"},
    {"spanish": "se", "english": "oneself/himself"},
    {"spanish": "las", "english": "the (plural feminine)"},
    {"spanish": "por", "english": "for/by/through"},
    {"spanish": "un", "english": "a/an (masculine)"},
    {"spanish": "para", "english": "for/to"},
    {"spanish": "con", "english": "with"},
    {"spanish": "no", "english": "no/not"},
    {"spanish": "una", "english": "a/an (feminine)"},
    {"spanish": "su", "english": "his/her/its/their"},
    {"spanish": "al", "english": "to the"},
    {"spanish": "lo", "english": "it/him"},
    {"spanish": "como", "english": "like/as"},
    {"spanish": "más", "english": "more"},
    {"spanish": "pero", "english": "but"},
    {"spanish": "sus", "english": "their"},
    {"spanish": "le", "english": "to him/her"},
    {"spanish": "ya", "english": "already/now"},
    {"spanish": "o", "english": "or"},
    {"spanish": "este", "english": "this"},
    {"spanish": "sí", "english": "yes"},
    {"spanish": "porque", "english": "because"},
    {"spanish": "esta", "english": "this (feminine)"},
    {"spanish": "entre", "english": "between/among"},
    {"spanish": "cuando", "english": "when"},
    {"spanish": "muy", "english": "very"},
    {"spanish": "sin", "english": "without"},
    {"spanish": "sobre", "english": "about/on"},
    {"spanish": "también", "english": "also"},
    {"spanish": "me", "english": "me"},
    {"spanish": "hasta", "english": "until"},
    {"spanish": "hay", "english": "there is/are"},
    {"spanish": "donde", "english": "where"},
    {"spanish": "quien", "english": "who"},
    {"spanish": "desde", "english": "from/since"},
    {"spanish": "todo", "english": "all/everything"},
    {"spanish": "nos", "english": "us"},
    {"spanish": "durante", "english": "during"},
    {"spanish": "todos", "english": "all (plural)"},
    {"spanish": "uno", "english": "one"},
    {"spanish": "les", "english": "to them"},
    {"spanish": "ni", "english": "neither/nor"},
    {"spanish": "contra", "english": "against"},
    {"spanish": "otros", "english": "others"},
    {"spanish": "ese", "english": "that"},
    {"spanish": "eso", "english": "that (thing)"},
    {"spanish": "ante", "english": "before"},
    {"spanish": "ellos", "english": "they"},
    {"spanish": "e", "english": "and (before i- sound)"},
    {"spanish": "esto", "english": "this (thing)"},
    {"spanish": "mí", "english": "me"},
    {"spanish": "antes", "english": "before"},
    {"spanish": "algunos", "english": "some"},
    {"spanish": "qué", "english": "what"},
    {"spanish": "unos", "english": "some"},
    {"spanish": "yo", "english": "I"},
    {"spanish": "otro", "english": "other"},
    {"spanish": "otras", "english": "others (feminine)"},
    {"spanish": "otra", "english": "other (feminine)"},
    {"spanish": "él", "english": "he"},
    {"spanish": "tanto", "english": "so much"},
    {"spanish": "esa", "english": "that (feminine)"},
    {"spanish": "estos", "english": "these"},
    {"spanish": "mucho", "english": "much/a lot"},
    {"spanish": "quienes", "english": "who (plural)"},
    {"spanish": "nada", "english": "nothing"},
    {"spanish": "muchos", "english": "many"},
    {"spanish": "cual", "english": "which"},
    {"spanish": "poco", "english": "little"},
    {"spanish": "ella", "english": "she"},
    {"spanish": "estar", "english": "to be"},
    {"spanish": "haber", "english": "to have"},
    {"spanish": "hacer", "english": "to do/make"},
    {"spanish": "decir", "english": "to say"},
    {"spanish": "ir", "english": "to go"},
    {"spanish": "ver", "english": "to see"},
    {"spanish": "dar", "english": "to give"}
]
def quiz_user(words):
    random.shuffle(words)
    score=0
    for word in words:
        print(f"What is the English translation of'{word['spanish']}'?")
        user_answer = input("Your answer: ").strip().lower()
        correct_answer = word['english'].lower()

        if user_answer== correct_answer:
            print("Correct!")
            score+=1
        else:
            print("Incorrect!")

def main():
    print("Welcome to the Language Learning Flashcards App!")
    input("Press Enter to continue...")
    quiz_user(words)

main()

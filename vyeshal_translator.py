#imports
import eng_to_ipa as ipa
#import nltk as nl

articles = [
    "the"
    ,"a"
    ,"an"
]

#SUBSTITUTIONS dicts
subs1 = {
    #1-1, 1-2, 1-3
    #vowels
      "æ": "i"
    , "ɛ": "o"
    , "ɪ": "e"
    , "o": "aw"     #1-2
    , "i": "oo"     #1-2
    , "u": "ee"     #1-2
    , "ʊ": "a"
    , "ɑ": "yaw"    #1-3
    , "ɔ": "yaw"    #1-3
    , "ʌ": "ye"     #1-2
    , "ə": "ye"     #1-2
    #consonants
    , "s": "s"
    , "t": "t"
    , "n": "n"
    , "k": "k"
    , "d": "g"
    , "g": "d"
    , "m": "v"
    , "v": "m"
    , "f": "h"
    , "h": "f"
    , "p": "b"
    , "b": "p"
    , "l": "l"
    , "r": "l"
    , "w": "vw"     #1-2
    , "z": "zh"     #1-2
    , "ʃ": "ch"     #1-2
    , "ð": "sh"     #1-2
    , "θ": "sh"     #1-2
    , "ʒ": "j"
    , "j": "z"

}
subs2 = {
    #2-1, 2-2, 2-3 2-4
    #vowels
      "ɑʊ": "ow"    #2-2
    , "eɪ": "ya"    #2-2
    , "ɑɪ": "yo"    #2-2
    , "ɔɪ": "yoo"   #2-3
    , "ɚr": "al"    #2-2
    #consonants
    , "tʃ": "j"     #2-1
    , "dʒ": "z"     #2-1
    #special cases
    , "ɪŋ": "eeng"  #2-4
    , "æŋ": "ang"   #2-3
    , "ɔŋ": "ong"   #2-3
    , "ʌŋ": "oong"  #2-4
    , "ɛŋ": "eng"   #2-3
}

#VYESHAL RULES
#1. omit articles like "the" "a" and "an"
def omit_articles(sentence):
    for article in articles:
        err = False
        while not err:
            try:
                sentence.remove(article)
            except:
                err = True
    
    return sentence

#2. replace "that" or "those" with "this" or "these"
def unshit(sentence):
    index = 0
    for word in sentence:
        if word == "that":
            sentence[index] = "this"
        if word == "those":
            sentence[index] = "these"

        index = index + 1 #increment index
    return sentence

#3. difficult consonant clusters get a "ye"


#4. difficult consonant to "ye" sound get an "o"
#   lyot -> loyot

#5. special cases for:
#   ing -> eeng
#   ang*
#   ong -> ong (more middle mouth)
#   ung ("uh"ng) -> oong ("ooh"ng)
#   eng*

#6. replace sounds!
def ipaify(sentence):
    index = 0
    for word in sentence:
        sentence[index] = ipa.convert(word)

        index = index + 1

    return sentence


def main():
    print("Welcome to vyeshal translator")
    print("Created by Melody 'zephle' W")

    #repl
    while True:
        #get input
        print("Please enter an english sentence to translate:")
        input_sentence = input("> ")

        #ignore if all whitespace
        if input_sentence.isspace():
            continue

        #split sencence into array of words
        word_list = input_sentence.split()

        #we now have word_list, an array of english words. 

        #eliminate articles:
        word_list = omit_articles(word_list)

        #unshit
        word_list = unshit(word_list)
        
        #separate special cases
        



        #...

        #FIRST PASS #TODO fix:
        #ipaify
        word_list = ipaify(word_list)



        #...

        #report translation
        print("Translated phrase:")
        print(word_list)



if __name__ == "__main__":
    main()
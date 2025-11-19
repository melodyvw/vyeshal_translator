#Melody Warfel 2025 
#Vyeshal translator. 
#translates english text to vyeshal

#README:
#This translator requires the package eng_to_ipa to work. 
#To install it on your system, run:
#   pip install eng-to-ipa
#if that doesn't work, gods help you. 

#CURRENTLY A WORK IN PROGRESS!
#there are two major features missing:
#   1. some consonants are difficult to pronnounce before a "ye" sound. 
#      this translator doesn't replace that with a "oye" yet. 
#   2. some consonant clusters are difficult to pronounce, 
#      this translator doesn't insert a "ye" between them yet. 

#imports
import eng_to_ipa as ipa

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
    #also
    , "ʤ": "z"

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

#3. difficult consonant clusters get a "ye" #TODO
#   tlin -> tyelin


#4. difficult consonant to "ye" sound get an "o" #TODO
#   lyot -> loyot

#5. replace sounds!
def ipaify(sentence):
    index = 0
    for word in sentence:
        sentence[index] = ipa.convert(word)

        index = index + 1

    return sentence

#fix ipas fuckass stress marks
def unstress(sentence):
    word_index = 0
    for word in sentence:
        broke_word = list(word)
        err = False
        while not err:
            try:
                broke_word.remove("ˈ")
            except:
                err = True
        err = False
        while not err:
            try:
                broke_word.remove("ˌ")
            except:
                err = True
        fixed_word = "".join(broke_word)
        sentence[word_index] = fixed_word
        word_index = word_index + 1
    return sentence

#this is the big function that translates the ipa tokens into
#transliterated english. 
def unipaify(sentence):
    word_index = 0
    for word in sentence:
        ri = 0 #replacement index
        #print("WORKING ON WORD: " + word)
        work_word = word

        while ri < len(work_word):
            sub_perf = False
            word_beg = ""
            word_rep = ""
            word_end = ""
            #try two-character substitution
            if ri + 1 < len(work_word):
                #enough room to try 2 letter sub
                substr = work_word[ri:ri+2] #get substring (length 2)
                if substr in subs2: #check, see if there is a substitution
                    #substitution found
                    replacement = subs2[substr] #get replacement text
                    #print("SUB FOUND: REPLACING '" + substr + "' WITH '" + replacement + "'")
                    #perform replacement
                    word_beg = work_word[:ri]
                    word_rep = replacement
                    word_end = work_word[ri+2:]
                    newword = word_beg + word_rep + word_end
                    #print("NEWWORD: '" + newword + "'")
                    work_word = newword
                    #increment ri
                    ri = ri + len(replacement)
                    sub_perf = True
            #otherwise, try a one-er
            if not sub_perf:
                #no two-character substitution was performed, try a one character
                substr = work_word[ri:ri+1]
                if substr in subs1:
                    #substitution found
                    replacement = subs1[substr]
                    #print("SUB FOUND: REPLACING '" + substr + "' WITH '" + replacement + "'")
                    #perform replacement
                    word_beg = work_word[:ri]
                    word_rep = replacement
                    word_end = work_word[ri+1:]
                    newword = word_beg + word_rep + word_end
                    #print("NEWWORD: '" + newword + "'")
                    work_word = newword
                    #increment ri
                    ri = ri + len(replacement)
                    sub_perf = True
            #else, if no sub was performed, increment ri
            if not sub_perf:
                ri = ri + 1

        #replace word with worked word
        sentence[word_index] = work_word
        word_index = word_index + 1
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

        #ipaify
        word_list = ipaify(word_list)
        #print("IPA phrase:")
        #print(word_list)

        #unstress
        word_list = unstress(word_list)

        #unipaify & translate
        word_list = unipaify(word_list)

        #join word list again
        finished_sentence = " ".join(word_list)

        #report translation
        print("Translated phrase:")
        print(finished_sentence)



if __name__ == "__main__":
    main()
vowels = ["a", "e", "i", "o", "u"]
consonants = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z"]

def translate(text):
    if text:
        result = []

        if len(text) > 1:
            words = text.split()

            for word in words:
                final_final_word = []
                counting_consonants = []
                for letter in word:
                    if str(letter).lower() in consonants:
                        counting_consonants.append(letter)
                    else:
                        break

                #rule number 4
                if str(word[0]).lower() in consonants and str(word[0]).lower() != "y" and "y" in counting_consonants:
                    final_word = list(word)
                    for consonant in counting_consonants:
                        if consonant == "y":
                            break
                        final_final_word.append(final_word.pop(0))
                    result.append("".join(final_word) + "".join(final_final_word) + "ay")

                
                #rule number 1
                elif str(word[0]).lower() in vowels or (str(word[0]).lower() == "x" and str(word[1]).lower() == "r") or (str(word[0]).lower() == "y" and str(word[1]).lower() == "t"):
                    result.append(word + "ay")


                #rule number 3
                elif str(word[0]).lower() + str(word[1]).lower() == "qu":
                    final_word = list(word)
                    final_word.pop(0)
                    final_word.pop(0)
                    result.append("".join(final_word) + "qu" + "ay")

                elif str(word[len(counting_consonants) - 1]).lower() == "q" and str(word[len(counting_consonants)]).lower() == "u":
                    final_word = list(word)
                    final_word.pop(len(counting_consonants) - 1)
                    for consonant in counting_consonants:
                        final_word.pop(0)
                    result.append("".join(final_word) + "".join(counting_consonants) + "u" + "ay")


                #rule number 2
                elif str(word[0]).lower() in consonants:
                    final_word = list(word)
                    for consonant in counting_consonants:
                        final_word.pop(0)
                    result.append("".join(final_word) + "".join(counting_consonants) + "ay")


            if len(words) > 1:
                return " ".join(result)
            return ", ".join(result)
# Translation tables
primary_table = str.maketrans({
    "a": " ɛ", #twi
    "b": " ആ", #malayalam
    "c": " ꦙ", #javanese
    "d": " ö", #hungarian 
    "e": " ш", #russian
    "f": " Ꮠ", #cherokee
    "g": " ᠹᠧ", #mongolian 
    "h": " ش", #arabic
    "i": " ፙ", #Ge'ez
    "j": " Ψ", #greek 
    "k": " ŋ", #krio
    "l": " ਲ਼", #punjabi
    "m": " ㅎ", #korean 
    "n": " ဈ",#burmese
    "o": " ტ", #georgian
    "p": " ɘ", #
    "q": " ઔ", #gujurati
    "r": " א", #Hebrew
    "s": " 着", #chinese
    "t": " ஈ", #tamil
    "u": " Ɣ", #dinka
    "v": " ॠ", #hindi
    "w": " Ç", #turkish 
    "x": " 𓊿",
    "y": " ⲝ",
    "z": " ळ",
})

secondary_table = str.maketrans({
    "ɛ": "a",
    "ആ": "b",
    "ꦙ": "c",
    "ö": "d",
    "ш": "e",
    "Ꮠ": "f",
    "ᠹ": "g",
    "ش": "h",
    "ፙ": "i",
    "Ψ": "j",
    "ŋ": "k",
    "ਲ਼": "l",
    "ㅎ": "m",
    "ဈ": "n",
    "ტ": "o",
    "ɘ": "p",
    "ઔ": "q",
    "א": "r",
    "着": "s",
    "ஈ": "t",
    "Ɣ": "u",
    "ॠ": "v",
    "Ç": "w",
    "𓊿": "x",
    "ⲝ": "y",
    "ळ": "z"
})

# Start in no mode
current_mode = None

while True:
    value = input("Type 'primary', 'secondary', or 'quit' to change mode — or type text to translate: ").lower()

    if value == "quit":
        print("Exiting program.")
        break
    elif value == "primary":
        current_mode = "primary"
        print("Switched to primary mode.")
    elif value == "secondary":
        current_mode = "secondary"
        print("Switched to secondary mode.")
    elif current_mode == "primary":
        print(value.translate(primary_table))
    elif current_mode == "secondary":
        print(value.translate(secondary_table))
    else:
        print("Please select a mode first: 'primary' or 'secondary'.")

from gtts import gTTS
import io
import pygame
import random

def speak_live(text, lang='en', slow=False):
        try:
            tts = gTTS(text=text, lang=lang, slow=slow)
            fp = io.BytesIO()
            tts.write_to_fp(fp)
            fp.seek(0)  
            pygame.mixer.init()
            pygame.mixer.music.load(fp, 'mp3')
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            pygame.mixer.quit()
        except Exception as e:
            print(f"An error occurred: {e}")


jokes= [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the computer go to therapy? It had a hard drive.",
    "Why do Java developers wear glasses? Because they don't see sharp!",
    "Why did the function break up with the loop? It kept going around in circles.",
    "Why was the equal sign so humble? Because it knew it wasn't less than or greater than anyone else.",
    "Why did the programmer quit his job? Because he didn’t get arrays.",
    "Why did the Python programmer not like snakes? Too many ‘import errors’.",
    "What do you call 8 hobbits? A hobbyte.",
    "Why was the computer cold? It left its Windows open!",
    "What’s a computer’s favorite snack? Microchips.",
    "What did the computer say when it crashed? 'I can’t byte this anymore!'",
    "Why did the PowerPoint presentation cross the road? To get to the other slide!",
    "Why did the scarecrow get promoted? Because he was outstanding in his field!",
    "Parallel lines have so much in common. It’s a shame they’ll never meet.",
    "Why did the math book look sad? Because it had too many problems.",
    "Why did the student eat his homework? Because the teacher said it was a piece of cake!",
    "Why was the broom late? It swept in!",
    "What do you call a bear with no teeth? A gummy bear!",
    "What’s orange and sounds like a parrot? A carrot!",
    "Why did the golfer bring two pairs of pants? In case he got a hole in one!",
    "What do you call fake spaghetti? An impasta!",
    "Why couldn’t the leopard play hide and seek? Because he was always spotted.",
    "What did one ocean say to the other? Nothing, they just waved.",
    "Why did the cookie go to the doctor? Because it felt crummy.",
    "Why can’t your nose be 12 inches long? Because then it would be a foot!",
    "Why did the student bring a ladder to school? Because he wanted to go to high school!",
    "What’s a computer’s favorite beat? An algorithm!",
    "How do trees get online? They log in.",
    "Why did the smartphone need glasses? It lost its contacts.",
    "What do you call a computer that sings? A Dell!",
    "Why couldn’t the bicycle stand up by itself? It was two-tired!",
    "Why did the skeleton go to the party alone? He had no body to go with him.",
    "What do you call a fish wearing a bowtie? Sofishticated.",
    "What did one plate say to the other plate? Dinner’s on me.",
    "Why do bees have sticky hair? Because they use honeycombs.",
    "What kind of shoes do ninjas wear? Sneakers.",
    "What do you call a snowman with a six-pack? An abdominal snowman.",
    "Why did the tomato turn red? Because it saw the salad dressing!",
    "How do you organize a space party? You planet.",
    "Why did the computer show up late? It had a hard drive.",
    "What’s a skeleton’s least favorite room? The living room.",
    "Why don’t programmers like nature? Too many bugs.",
    "Why do Python devs love snakes? Because they can handle exceptions.",
    "What do you call a programmer from Finland? Nerdic.",
    "I told my computer I needed a break… it froze.",
    "Knock knock. Who’s there? Java. Java who? Java nice day!",
    "I asked my dog what 2 minus 2 was. He said nothing.",
    "Why did the M&M go to school? Because it wanted to be a Smartie!",
    "Why did the photo go to jail? It was framed.",
    "What did the left eye say to the right eye? Between you and me, something smells.",
    "What’s Forrest Gump’s password? 1forest1.",
    "How does the ocean say hi? It waves.",
    "Why don’t eggs tell jokes? They’d crack each other up.",
    "How do you make a tissue dance? Put a little boogie in it.",
    "Why did the chicken join a band? Because it had the drumsticks!",
    "What do you call cheese that isn’t yours? Nacho cheese.",
    "Why was the math lecture so long? The professor kept going off on a tangent.",
    "How do you catch a squirrel? Climb a tree and act like a nut.",
    "Why did the belt get arrested? It held up a pair of pants!",
    "Why are ghosts bad liars? Because they are too transparent.",
    "What did one wall say to the other wall? I’ll meet you at the corner.",
    "Why did the barber win the race? Because he knew all the shortcuts.",
    "Why don’t some couples go to the gym? Because some relationships don’t work out.",
    "Why did the bicycle fall over? It was two tired.",
    "What’s brown and sticky? A stick.",
    "Why did the mushroom go to the party? Because he’s a fungi!",
    "What do you call a cow that plays a musical instrument? A moo-sician.",
    "What do you call an alligator in a vest? An investigator.",
    "Why can’t you give Elsa a balloon? Because she’ll let it go.",
    "Why do seagulls fly over the sea? Because if they flew over the bay, they’d be bagels!",
    "Why was six afraid of seven? Because seven eight nine.",
    "Why can’t your hand be 12 inches long? Because then it would be a foot!",
    "Why did the coffee file a police report? It got mugged!",
    "Why do cows have hooves instead of feet? Because they lactose.",
    "Why did the computer keep sneezing? It had a virus.",
    "Why did the computer sit on the internet? To keep its cookies safe!",
    "Why did the kid throw his clock out the window? He wanted to see time fly.",
    "Why do dads take an extra pair of socks when they go golfing? In case they get a hole in one!",
    "Why did the student cross the playground? To get to the other slide.",
    "Why do ducks have feathers? To cover their butt quacks.",
    "What’s a cat’s favorite color? Purr-ple.",
    "Why don’t skeletons fight each other? They don’t have the guts.",
    "Why did the orange stop? It ran out of juice.",
    "Why did the banana go to the doctor? It wasn’t peeling well.",
    "Why was the computer tired when it got home? Because it had too many tabs open.",
    "Why did the robot go on vacation? To recharge its batteries.",
    "Why did the bee get married? Because he found his honey!",
    "Why don’t scientists trust atoms? Because they make up everything.",
    "Why did the programmer go broke? Because he used up all his cache.",
    "What’s a computer’s least favorite food? Spam.",
    "Why did the web developer go broke? He lost his domain.",
    "How do you comfort a JavaScript bug? You console it.",
    "Why do C programmers have such big heads? Because they’re always thinking in pointers.",
    "Why was the HTML tag sad? It had no body.",
    "Why did Python live in the forest? Because it loved indentation.",
]

def main():
    print(f"Welcome to Speechable AI that you can use for finding jokes, riddles, facts etc")
    user_input = input("Please enter what you would like to listen to")
    if user_input.upper() == "J":
        joke = random.choice(jokes)
        print("Here's a funny joke: ")
        print(joke)
        speak_live(joke)
if __name__ == "__main__":
    main()        
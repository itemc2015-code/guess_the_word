from flask import Flask,render_template,request,session,redirect,url_for
from words import animals
from hangman import hang_man
from collections import Counter
import random

app = Flask(__name__)
app.secret_key = "guessingsecret"

def hint():
    global hints_list
    global chosen_animals

    chosen_animals = random.choice(animals)

    letter_counts = Counter(chosen_animals)

    eligible_letter = [n for n,letter in enumerate(chosen_animals) if letter_counts[letter] == 1]

    number_hints = random.sample(eligible_letter, min(2,len(eligible_letter)))
    number_hints_one = random.sample(eligible_letter, min(1,len(eligible_letter)))

    if len(chosen_animals) > 3:
        hints_list = list("_" * len(chosen_animals))
        for nums in number_hints:
            hints_list[nums] = chosen_animals[nums]
    else:
        hints_list = list("_" * len(chosen_animals))
        for nums in number_hints_one:
            hints_list[nums] = chosen_animals[nums]

def wrong_guessed():
    return hang_man

hint()

@app.route('/',methods=['GET','POST'])
def home():

    your_hint = hints_list
    your_hint = " ".join(your_hint)
    wrong_guesses = wrong_guessed()

    if your_hint not in session:
        session[your_hint] = hints_list.copy()
    updated_hints = session[your_hint]
    updated_hints = "".join(updated_hints)

    if 'error_count' not in session:
        session['error_count'] = 0

    display_hangman = wrong_guesses.get(session['error_count'],"")

    if request.method == 'POST':
        answer = request.form.get('answer')

        if answer not in chosen_animals:

            if session['error_count'] == 6:
                session['error_count'] += 1
                gameover = 'GAME OVER, Better luck next time :('
                display_hangman = wrong_guesses[session['error_count']]

                correct_answer = chosen_animals

                wrong_guesses = display_hangman
                display_hangman = " ".join(display_hangman)

                return render_template('main.html',correct_answer=correct_answer,gameover=gameover,your_hint=your_hint,display_hangman=display_hangman)

            session['error_count'] += 1
            wrong_ans = 'Your answer is wrong'
            display_hangman = wrong_guesses[session['error_count']]
            display_hangman = " ".join(display_hangman)

            return render_template('main.html',your_hint=your_hint,wrong_ans=wrong_ans,display_hangman=display_hangman)

        if answer in your_hint:
            already_in = f'"{answer}" is already in hint'
            display_hangman = " ".join(display_hangman)
            return  render_template('main.html',already_in=already_in,your_hint=your_hint,display_hangman=display_hangman)

        if answer in chosen_animals:

            ## THIS LOOP MAKES, IF 2 LETTERS ON HINT
            for num,letter in enumerate(chosen_animals):
                if answer == letter:
                    hints_list[num] = answer
                    session[your_hint][num] = answer

            if "".join(hints_list)  == chosen_animals:

                finished = 'Well done, Congratulations!!!'
                print(f'session: {session[your_hint]}')
                your_hint = " ".join(session[your_hint])
                display_hangman = " ".join(display_hangman)

                return render_template('main.html', display_hangman=display_hangman, your_hint=your_hint,finished=finished)

            correct_ans = 'Your answer is correct!'

            your_hint = " ".join(hints_list)
            display_hangman = " ".join(display_hangman)

            session[your_hint] = hints_list

            return render_template('main.html',display_hangman=display_hangman,your_hint=your_hint,correct_ans=correct_ans)

    return render_template('main.html',display_hangman=display_hangman,your_hint=your_hint)

@app.route('/change')
def change_word():
    hint()
    session['error_count'] = 0
    session['updated_hint'] = []
    return redirect(url_for('home'))

@app.route('/reset')
def temp_clear_session():
    hint()
    session['error_count'] = 0
    session['updated_hint'] = []
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)

'''
#error if session['error_count'] still empty on correct answer at first
#but good news it is now showing the hangman even correct answer
#always display hangman even the answer is correct
#fix hint view if guessed is incorrect
#1st guess if correct, error, need to wrong guess at first
#late displaying of word after perfect guessed
#if guessed is done (congratulations) and if game over (game over)
#hide text box and submit button when done guessing
#fix hangman output
#display right answer if gameover
#if letter already in, display already in hint
#remove temp reset, instead put try again when game is finished, either win or loss
#hide change after 1st input
not refreshing
'''


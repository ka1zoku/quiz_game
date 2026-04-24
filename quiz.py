import random
import json
from datetime import datetime

class Quiz:
    
    def __init__(self):
        self.score = 0
        self.questions = []
        self.rounds = 5
        
    def load_quiz(self):
        
        with open ('questions.json', 'r', encoding='utf-8') as file:
            self.questions = json.load(file)
        random.shuffle(self.questions)
    
    def show_rules(self):
        print(f"""
                Правила викторины довольно легки:
        На каждый вопрос есть 3 неправильных и 1 верный вопрос
        Твоя задача это за {self.rounds} ходов ответить на как можно больше вопросов
        """)
    
    def set_rounds(self):
        try:
            user_data = int(input('Сколько раундов ты хочешь?: '))
            self.rounds = user_data
        except ValueError:
            print('Неправильный ввод! Пиши число!')
            self.set_rounds()

    def question(self):
        if self.rounds == 0:
            print('Выставь сначала кол-во раундов\n')
            self.set_rounds()
        
        questions_to_ask = self.questions[:self.rounds]
        
            
        for q in questions_to_ask:
            print(f"\n{q['question']}")
            
            answers = [q["correct"], q["wrong1"], q["wrong2"], q["wrong3"]]
            random.shuffle(answers)
            
            for i, answer in enumerate (answers, 1):
                print(f"{i}: {answer}")
            while True:
                try:
                    user_input = int(input('Твой ответ (1-4):'))
                    if 1 <= user_input <= 4:
                        break
                    else:
                        print('Вводи от 1 до 4!')
                except ValueError:
                    print('Неверный ввод!')
            if answers[user_input - 1] == q['correct']:
                print('Правильный ответ!')
                self.score += 1
            else:
                print(f"Неправильный ответ! Правильный был {q['correct']}!")
    
        self.check_score()

    
    def check_score(self):
            print(f'Ваш итоговый результат: {self.score} из {self.rounds}')
            while True:
                user_data = input('Хочешь сохранить результат? (y/n)')
                if user_data.lower() == 'y':
                    self.save_result()
                    break
                elif user_data.lower() == 'n':
                    break
                else:
                    print('Неверный ввод! Напиши y или n')
    
    def save_result(self):
        with open ('savequizresult.txt', 'a', encoding='utf-8') as file:
            now = datetime.now().strftime("%d.%m.%Y %H:%M")
            file.write(f'{now} - Результат викторины: {self.score} из {self.rounds}')
    
    def show_result(self):
        with open ('savequizresult.txt', 'r', encoding='utf-8') as file:
            content = file.readlines()
            for line in content:
                print(f'{line.strip()}\n')

quiz = Quiz()
quiz.load_quiz()

while True:
    user_data = input("""
        Добро пожаловать меню викторины!
    1. Начать викторину
    2. Правила викторины
    3. Посмотреть прошлый результат
    4. Выставить кол-во вопросов
    5. Выход
    """)
    
    if user_data == '1':
        quiz.question()
    elif user_data == '2':
        quiz.show_rules()
    elif user_data == '3':
        quiz.show_result()
    elif user_data == '4':
        quiz.set_rounds()
    elif user_data == '5':
        break
    else:
        print('Неверный ввод! Вводи от 1 до 5')
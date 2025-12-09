import random

moves = {
    'rock': '🗿',
    'paper': '🧾',
    'scissors': '✂️'
}

class RockPaperScissors:
    def __init__(self):
        self.moves = moves
        self.valid_moves = list(self.moves.keys())
        print('Welcome to the game!')
        print("Type 'exit' to quit the game")

    def play(self):
        while True:
            user_move = input('Choose rock, paper or scissors: ').lower()
            
            if user_move == 'exit':
                print('Thanks for playing!')
                break
            
            if user_move not in self.valid_moves:
                print('Invalid move, Try again!')
                continue
            
            computer_move = random.choice(self.valid_moves)
            self.show_moves(user_move, computer_move)
            self.determine_winner(user_move, computer_move)

    def show_moves(self, user, ai):
        print(f'You: {self.moves[user]}')
        print(f'AI: {self.moves[ai]}')

    def determine_winner(self, user, ai):
        if user == ai:
            print('It is a tie')
        elif (
            (user == 'rock' and ai == 'scissors') or
            (user == 'scissors' and ai == 'paper') or
            (user == 'paper' and ai == 'rock')
        ):
            print('You win')
        else:
            print('AI wins')


if __name__ == '__main__':
    game = RockPaperScissors()
    game.play()

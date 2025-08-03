import tkinter as tk
from tkinter import messagebox
import math

root = tk.Tk()
root.title("Tic Tac Toe AI (X vs O)")
root.geometry("300x330")

board = [' ' for _ in range(9)]
buttons = []
def check_winner(brd, player):
    win_combos = [(0,1,2), (3,4,5), (6,7,8),
                  (0,3,6), (1,4,7), (2,5,8),
                  (0,4,8), (2,4,6)]
    return any(brd[a] == brd[b] == brd[c] == player for a,b,c in win_combos)

def is_draw(brd):
    return ' ' not in brd
def get_available_moves(brd):
    return [i for i, val in enumerate(brd) if val ==' ']

def minimax(brd, is_maximizing):
    if check_winner(brd, 'O'):
        return 1
    elif check_winner(brd, 'X'):
        return -1
    elif is_draw(brd):
        return 0
    
    if is_maximizing:
        best_score = -math.inf
        for i in get_available_moves(brd):
            brd[i] = 'O'
            score = minimax(brd, False)
            brd[i] = ' '
            best_score = max(best_score, score)
            return best_score
        else:
            best_score = math.inf
            for i in get_available_moves(brd):
                brd[i] = 'X'
                score = minimax(brd, True)
                brd[i] = ' '
                best_score = min(best_score, score)
                return best_score
            
            def best_ai_move():
                best_score = -math.inf
                move = None
                for i in get_available_moves(board):
                    board[i] = ' '
                    if score > best_score:
                        best_score = score
                        move = i
                        return move
                    def on_click(i):
                        if board[i] == ' ':
                            board[i] = 'X'
                            buttons[i]['text'] = 'X'
                            buttons[i]['stste'] = 'disabled'

                            if check_winner(board, 'X'):
                                messagebox.showinfo("Result", "you win!")
                                reset_board()
                                return
                            
                            ai_move = best_ai_move()
                            board[ai_move] = 'O'
                            buttons[ai_move]['text'] = 'O'
                            buttons[ai_move]['state'] = 'disabled'

                            if check_winner(board, 'O'):
                                messagebox.showinfo("Result", "AI Wins!")
                                reset_board()
                            elif is_draw(board):
                                messagebox.showinfo("Result", "It's a Draw!")
                                reset_board()

                                def reset_board():
                                    global board
                                    board = [' ' for _ in range(9)]
                                    for btn in buttons:
                                        btn.config(text=' ', state='normal')

                                        for i in range(9):
                                            btn = tk.Button(root,text=' ', font=('Arial', 24), width=5, height=2, command=lambda i=i: on_click(i))
                                            btn.grid(row=i//3, column=i%3)
                                            buttons.append(btn)

                                            reset_btn = tk.Button(root, text='Rest Game', font=('Arial', 10), command=reset_board)
                                            reset_btn.grid(row=3, column=0, columnspan=3, pady=10)

                                            root.mainloop()

                
                            
from random import *
from tkinter import *

window = Tk()

window.title("랜덤 비밀번호 생성기")
window.geometry("400x200")
window.option_add("*font", "나눔고딕 15")

# 변수
str_small = "abcdefghijklmnopqrstuvwxyz" # 알파벳 소문자
str_big = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" # 알파벳 대문자
pw_num = "1234567890" # 숫자
pw_special = "~!@#$%^&*()_+`-=[]{}:;\'\",./<>?" # 특수기호
error_msg_color = "red"

all_char = str_small + str_big + pw_num + pw_special

valueerror_msg = "잘못입력하셨습니다!"

show_pw_entry_text = "이곳에 암호가 생성됩니다."

# 함수
def make_label(label_text, label_font = None): # Label 생성 함수
  label = Label(window)
  label.config(text = label_text, font = label_font)
  label.pack()
  return label

def make_label_grid(label_text, label_font, label_row, label_column): # label 생성 함수 (grid적용)
  label = Label(label_frame)
  label.config(text = label_text, font = label_font)
  label.grid(row = label_row, column = label_column) # label grid 설정 (row = 행(가로), column = 열(세로))
  return label
  
def make_entry(): # Entry 생성 함수
  entry = Entry(window)
  entry.pack()
  return entry

def make_entry_grid(entry_row, entry_column, entry_text = None): # Entry 생성 함수 (grid 적용)
  entry = Entry(label_frame)
  if entry_text:
    entry.insert(0, entry_text)
    entry.config(fg = "grey")
  entry.grid(row = entry_row, column = entry_column)
  return entry
  
def make_button(button_text, button_color, button_command): # Button 생성 함수
  button = Button(window)
  button.config(text = button_text, bg = button_color, command = button_command)
  button.pack()
  
def make_button_grid(button_text, button_color, button_command, button_row, button_column): # Button 생성 함수 (grid적용)
  button = Button(button_frame)
  button.config(text = button_text, bg = button_color, command = button_command)
  button.grid(row = button_row, column = button_column, padx = 5, pady = 10) # Button grid 설정 (row = 행(가로), column = 열(세로))
  
def make_password(event = None): # 암호 생성 함수
  try:
    result = ""
    pw_len = int(len_entry.get())
    if pw_len > 0 and pw_len < 101: # 0 이상이면 실행
      for i in range(pw_len): # 16자리
        result += choice(all_char)
      show_pw_entry.delete(0, "end")
      show_pw_entry.config(fg = "black")
      show_pw_entry.insert(0, result)
      info_label.config(text = str(pw_len) + "자리 암호 생성 완료", fg = "blue")
    elif pw_len < 1: # 1 미만이면 실행X
      info_label.config(text = "정수만 입력가능합니다.", fg = error_msg_color)
    elif pw_len > 100: # 100 초과면 실행X
      info_label.config(text = "100이하만 가능합니다.", fg = error_msg_color)
  except ValueError:
    info_label.config(text = valueerror_msg, fg = error_msg_color)
  
def reset_button(): # 초기화 버튼 함수
  info_label.config(text = "암호 길이(숫자):", fg = "black")
  len_entry.delete(0, "end") # Entry 길이 입력창 초기화
  show_pw_entry.delete(0, "end") # Entry 암호 표시창 초기화
  show_pw_entry.insert(0, show_pw_entry_text)
  show_pw_entry.config(fg = "grey")

def exit_button(): # 종료 버튼 함수
  window.destroy()
  
# 생성

title_label = make_label("랜덤 비밀번호 생성기") # Label (제목)

label_frame = Frame(window)
label_frame.pack()

info_label = make_label_grid("암호 길이(숫자):", "10", 0, 0) # Label (입력창 안내)
len_entry = make_entry_grid(0, 1) # Entry (길이 입력)

show_pw_label = make_label_grid("암호 생성:", "10", 1, 0) # Label (암호 안내)
show_pw_entry = make_entry_grid(1, 1, show_pw_entry_text) # Entry 암호 출력창

button_frame = Frame(window)
button_frame.pack()

calc_btn = make_button_grid("Enter", "lime", make_password, 0, 0) # Button (계산)
reset_btn = make_button_grid("Reset", "pink", reset_button, 0, 1) # Button (초기화)
exit_btn = make_button_grid("exit", "red", exit_button, 0, 2) # Button (종료)

window.bind("<Return>", make_password) # bind 엔터 설정

window.mainloop()

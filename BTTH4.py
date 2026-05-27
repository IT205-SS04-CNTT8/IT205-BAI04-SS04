secret_number = 79
is_star_game = False
for i in range(1, 6):
    guess = int(input(f"Lượt đoán {i} - Nhập số của bạn: "))
    if guess == secret_number:
        print("=> Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
        is_star_game= True
        break
    elif guess > secret_number:
        print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn!")
    else:
        print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")
if is_star_game == False:
    print("=> Bạn đã hết lượt chơi. Chúc may mắn lần sau!")

print("--- TRÒ CHƠI KẾT THÚC ---")
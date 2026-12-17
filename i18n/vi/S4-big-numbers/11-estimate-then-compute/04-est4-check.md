---
title: Kiểm tra bằng một ước lượng
source: content/S4-big-numbers/11-estimate-then-compute/04-est4-check.md
source_hash: "d0c65188"
translator: agent
reviewed_by: ""
---

Một ước lượng là một cách kiểm tra nhanh một đáp án viết trên giấy và một kết quả của máy tính. Nó không cho bạn biết đáp án chính xác, nhưng nó cho bạn biết một đáp án có ở xa đáp án đúng hay không.

## Kiểm tra một phép nhân viết

Ben nhân $46 \times 25$ trên giấy. Hãy nhìn @fig:est4-check-work.

::: figure fig:est4-check-work {fig=s4-est4-check-work width=0.85}
Hai phép nhân viết $46 \times 25$. (a) Ben viết 92 cho $46 \times 20$ và được 322. (b) Khi có chữ số 0, tích riêng thứ hai là 920, và tích là 1150.
:::

Trước khi xem lại các bước, Ben ước lượng. 46 gần 50, và 25 nằm giữa 20 và 30. Vậy tích gần $50 \times 20 = 1000$ hoặc $50 \times 30 = 1500$. Chắc chắn tích lớn hơn $40 \times 20 = 800$. Đáp án 322 của bạn ấy nhỏ quá nhiều.

Bây giờ Ben tìm lỗi sai. Tích riêng thứ nhất là $46 \times 5 = 230$. Tích riêng thứ hai là $46 \times 20$. Đó là $46 \times 2 = 92$, lùi sang trái một hàng, như ở Chương 4: 920. Ben đã quên chữ số 0. Với 920, bạn ấy được $230 + 920 = 1150$, gần với ước lượng.

::: example ex:est4-calculator (Kiểm tra máy tính)
Lan dùng máy tính để tính $608 \times 7$, và máy tính hiện 476. Như vậy có đúng không?

*Đáp án.* 608 gần 600, và $600 \times 7 = 4200$. Đáp án phải lớn hơn 4200, vì 608 lớn hơn 600. Vậy 476 sai. Lan đã gõ 68 chứ không phải 608: $68 \times 7 = 476$. Tích chính xác là $608 \times 7 = 4256$.
:::

Máy tính làm từng bước không sai. Nhưng nó dùng những số mà bạn gõ vào. Nếu bạn gõ thiếu một chữ số hoặc bấm một nút hai lần, nó cho ra một đáp án sai. Một ước lượng tìm ra loại lỗi này.

## Kiểm tra một phép cộng viết

Một ước lượng cũng tìm ra lỗi đặt sai cột trong một phép cộng viết. Kim cộng $2765 + 148$ và được 4245. Ben ước lượng: 2765 gần 3000, và 148 gần 100. Vậy tổng khoảng $3000 + 100 = 3100$, và 4245 lớn quá nhiều.

Kim xem lại các cột của mình. Bạn ấy đã viết chữ số 1 của 148 vào cột hàng nghìn, nên bạn ấy đã cộng 1480 chứ không phải 148. Khi đặt các chữ số đúng cột, hàng đơn vị thẳng hàng đơn vị, bạn ấy được $2765 + 148 = 2913$. Kết quả này gần với ước lượng 3100.

::: example ex:est4-columns (Tổng nào đúng?)
Ba bạn cộng $5206 + 397$. Các bạn được 9176, 5603 và 5593. Đáp án nào đúng?

*Đáp án.* 5206 gần 5000, và 397 gần 400. Vậy tổng khoảng 5400. Đáp án 9176 lớn quá nhiều, nên 397 đã bị đặt sai cột. Cả 5603 và 5593 đều gần 5400. Ước lượng không chọn được giữa hai số này, nên hãy cộng lại: $5206 + 397 = 5603$.
:::

## Trò chơi: Đáp án nào đúng?

Người chơi: 2 hoặc 3 bạn, và một người quản trò. Người quản trò có các tấm thẻ. Mỗi thẻ ghi một phép nhân hoặc một phép chia và ba đáp án. Chỉ có một đáp án đúng. Hai đáp án kia thừa một chữ số hoặc thiếu một chữ số.

1. Người quản trò giơ một thẻ lên và đọc to.
2. Người chơi ước lượng nhẩm trong đầu. Không ai dùng giấy.
3. Người đầu tiên chỉ vào đáp án đúng thì nói ra ước lượng của mình.
4. Nếu đáp án và ước lượng đều đúng, người chơi đó được giữ thẻ. Nếu không, những người chơi khác được thử.
5. Sau 10 thẻ, ai có nhiều thẻ nhất thì thắng. Rồi một bạn khác làm người quản trò.

@fig:est4-game cho thấy một thẻ của trò chơi.

::: figure fig:est4-game {fig=s4-est4-game width=0.85}
Một thẻ của trò chơi: $38 \times 24$, với các đáp án 91, 912 và 9120.
:::

Trên thẻ này, phép tính là $38 \times 24$. Kim chỉ vào 912 và nói “khoảng $40 \times 20 = 800$”. Đáp án 91 nhỏ quá, và 9120 lớn quá. Kim được giữ thẻ.

Hãy cùng nói về trò chơi. Vì sao các đáp án sai trên thẻ lớn gấp mười lần hoặc nhỏ đi mười lần? Một ước lượng có chọn được giữa 912 và 921 không? Hãy làm ba thẻ mới cho bạn bè của bạn.

::: pitfall pit:est4-trust-machine (Máy tính không phải lúc nào cũng đúng)
Lan nói: “Máy tính lúc nào cũng đúng.” Nhưng máy tính chỉ làm với những nút mà bạn ấy bấm. Trong câu chuyện, bạn ấy đã gõ 380 chứ không phải 38, và máy tính cho ra $380 \times 24 = 9120$. Hãy ước lượng trước, rồi mới dùng máy tính.
:::

::: check chk:est4-check
1. Kim viết $53 \times 19 = 1007$. Kết quả này có khoảng đúng không?
2. Một máy tính hiện $4206 \div 6 = 71$. Hãy ước lượng, và nói kết quả đó có đúng không.
3. Làm một thẻ trò chơi cho $29 \times 31$, với một đáp án đúng và hai đáp án sai.
:::

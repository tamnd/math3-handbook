---
title: Ước lượng thương
source: content/S4-big-numbers/11-estimate-then-compute/03-est4-quotients.md
source_hash: "87899be8"
translator: agent
reviewed_by: ""
---

Để ước lượng một thương, bạn dùng bảng nhân của số chia và các số 10, 100 và 1000. Khi đó bạn biết đáp án lớn khoảng bao nhiêu trước khi chia trên giấy.

## Giữa hai số tròn trăm

Trường mua 936 quả táo cho 6 lớp. Mỗi lớp nhận được bao nhiêu quả táo? Trước khi chia, hãy ước lượng $936 \div 6$ bằng tia số ở @fig:est4-quotient.

::: figure fig:est4-quotient {fig=s4-est4-quotient width=0.9}
Một tia số từ 0 đến 1200. Các vạch cho thấy $6 \times 100 = 600$ và $6 \times 200 = 1200$, và 936 nằm giữa hai số đó. Gần 936 là $6 \times 150 = 900$.
:::

Trên tia số, $6 \times 100 = 600$ và $6 \times 200 = 1200$. Số 936 nằm giữa 600 và 1200. Vậy mỗi lớp nhận được nhiều hơn 100 quả táo và ít hơn 200 quả táo. Thương có 3 chữ số, và chữ số đầu tiên của nó là 1.

Để có một ước lượng gần hơn, hãy tìm một tích của 6 gần 936. $6 \times 150 = 900$, nên mỗi lớp nhận được khoảng 150 quả táo. Chia trên giấy, như ở Chương 6, ta được $936 \div 6 = 156$.

::: example ex:est4-quotient (Ước lượng, rồi chia)
Ước lượng (a) $1236 \div 4$ và (b) $9072 \div 36$. Rồi kiểm tra với các thương chính xác, $1236 \div 4 = 309$ và $9072 \div 36 = 252$.

*Đáp án.* (a) $4 \times 300 = 1200$, gần 1236. Vậy thương khoảng 300, và 309 là hợp lý. (b) 9072 gần 9000, và $36 \times 250 = 9000$, vì $4 \times 250 = 1000$ và 36 là $9 \times 4$. Vậy thương khoảng 250, và 252 là hợp lý.
:::

Ở câu (b), bạn cũng có thể làm tròn số chia: 36 gần 40, và $9000 \div 40$ lớn hơn 200 một chút. Cả hai ước lượng đều cho thấy thương có 3 chữ số.

## Có bao nhiêu chữ số

Một ước lượng cho bạn biết thương có bao nhiêu chữ số. Nhờ vậy bạn tìm ra một lỗi hay gặp trong phép chia nhiều chữ số.

Ben chia $816 \div 8$ và được 12. Ước lượng: $8 \times 100 = 800$, gần 816. Vậy thương khoảng 100. Thương có 3 chữ số, còn 12 chỉ có 2 chữ số. Ben xem lại bài làm. Sau 8 trăm, bạn ấy còn 1 chục, và 1 chục nhỏ hơn 8. Bạn ấy đã không viết 0 vào hàng chục. Vậy $816 \div 8 = 102$.

::: pitfall pit:est4-lost-zero (Quên chữ số 0 ở thương)
Khi một bước của phép chia cho kết quả 0, bạn phải viết 0 vào thương. Nếu thiếu nó, các chữ số khác bị lệch sang sai hàng, và thương nhỏ đi mười lần. Hãy ước lượng trước, và đếm số chữ số của ước lượng.
:::

::: check chk:est4-quotients
1. $872 \div 4$ nằm giữa hai số tròn trăm nào?
2. Ước lượng $2416 \div 8$. Ben được 32. Như vậy có đúng không?
3. Ước lượng $4940 \div 52$.
:::

---
title: "Những con thỏ của Fibonacci"
source: content/S20-sequences-and-series/07-recursion-fibonacci/02-rcs-rabbits.md
source_hash: "5f608ce5"
translator: agent
reviewed_by: ""
---

Leonardo xứ Pisa, còn gọi là Fibonacci, viết cuốn sách về tính toán của mình, cuốn *Liber Abaci*, vào năm 1202. Cuốn sách đã mang các chữ số từ 0 đến 9 và các phương pháp tính toán với chúng tới người đọc ở châu Âu [@oconnor1998fi]. Trong rất nhiều bài toán của cuốn sách có một bài về những con thỏ. Bài toán mở đầu bằng câu “Một người nọ có một cặp thỏ ở cùng nhau trong một nơi có rào kín” [@sigler2002, pages 404 and 405]. Câu hỏi chính là câu hỏi ở phần mở đầu của chúng ta: sau một năm có bao nhiêu cặp thỏ?

## Đếm các cặp thỏ

Ta đếm như trong @fig:rcs-opening. Ở tháng 1 có một cặp thỏ con. Gọi $A_n$ là số cặp trưởng thành và $Y_n$ là số cặp thỏ con ở tháng $n$, và gọi $T_n = A_n + Y_n$ là số tất cả các cặp. Hai sự kiện cho bước từ một tháng sang tháng tiếp theo.

1. Mỗi cặp trưởng thành sinh một cặp thỏ con, nên $Y_{n+1} = A_n$.
2. Mỗi cặp của tháng $n$ đều trưởng thành ở tháng $n + 1$, nên $A_{n+1} = A_n + Y_n = T_n$.

| tháng $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| cặp trưởng thành $A_n$ | 0 | 1 | 1 | 2 | 3 | 5 | 8 | 13 |
| cặp thỏ con $Y_n$ | 1 | 0 | 1 | 1 | 2 | 3 | 5 | 8 |
| tất cả các cặp $T_n$ | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 |

Bây giờ hãy nhìn trước hai tháng. Theo hai sự kiện trên,
$$ T_{n+2} = A_{n+2} + Y_{n+2} = T_{n+1} + A_{n+1} = T_{n+1} + T_n. $$
Nói bằng lời: các cặp của tháng $n + 2$ là các cặp của tháng $n + 1$, tất cả đều ở lại, và các cặp mới sinh, mỗi cặp ứng với một cặp của tháng $n$. Vậy mỗi số ở hàng cuối là tổng của hai số đứng trước nó.

## Các số Fibonacci

::: definition def:rcs-fibonacci (Dãy Fibonacci)
**Dãy Fibonacci** $(F_n)$ được cho bởi công thức truy hồi
$$ F_1 = 1, \qquad F_2 = 1, \qquad F_{n+2} = F_{n+1} + F_n \quad \text{với } n \ge 1. $$
Các số hạng của nó là các số Fibonacci.
:::

Mỗi số Fibonacci là tổng của hai số đứng trước nó. Hai mươi số đầu tiên là

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $F_n$ | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 | 34 | 55 |
| $n$ | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| $F_n$ | 89 | 144 | 233 | 377 | 610 | 987 | 1597 | 2584 | 4181 | 6765 |

Những con thỏ cho $T_n = F_n$, nên ở tháng 12 có 144 cặp. Leonardo đếm theo một cách khác. Cặp thỏ đầu tiên của ông có thể sinh con ngay, nên các số đếm của ông là 2, 3, 5, 8, và cứ thế. Sau mười hai tháng ông có 377 cặp, tức là $F_{14}$. Ông viết các số của mình ở lề trang sách và giải thích rằng “chúng tôi cộng số thứ nhất với số thứ hai” [@sigler2002, pages 404 and 405]. @fig:rcs-margin cho thấy danh sách của ông.

::: figure fig:rcs-margin {fig=s20-rcs-margin width=0.85}
Số cặp thỏ Leonardo đếm được ở đầu và ở cuối mỗi tháng trong mười hai tháng. Mỗi số là tổng của hai số đứng trước nó. Một cung đi từ một số, vượt qua số bên cạnh, tới tổng của hai số: $2 + 3 = 5$, $3 + 5 = 8$, và cứ thế cho đến $144 + 233 = 377$.
:::

Quy tắc nhìn lùi lại hai bước, nên nó cần hai số hạng đầu. Với hai số hạng đầu, nó xác định toàn bộ dãy số.

::: proposition prop:rcs-two-start (Hai số hạng đầu và quy tắc Fibonacci)
Cho $(a_n)$ và $(b_n)$ đều tuân theo quy tắc $x_{n+2} = x_{n+1} + x_n$ với mọi $n \ge 1$. Nếu $a_1 = b_1$ và $a_2 = b_2$ thì $a_n = b_n$ với mọi $n \ge 1$.
:::

::: proof
Xét các cặp số hạng kề nhau $(a_n, a_{n+1})$. Quy tắc tính cặp tiếp theo $(a_{n+1}, a_{n+2}) = (a_{n+1}, a_{n+1} + a_n)$ từ cặp đứng trước, và nó làm tương tự với các cặp $(b_n, b_{n+1})$. Các cặp đầu tiên bằng nhau. Vậy theo @prop:rcs-same-start, áp dụng cho các dãy cặp số, $(a_n, a_{n+1}) = (b_n, b_{n+1})$ với mọi $n$. Nói riêng, $a_n = b_n$.
:::

::: pitfall pit:rcs-one-start (Một số hạng đầu là không đủ)
Quy tắc $x_{n+2} = x_{n+1} + x_n$ chỉ với $x_1 = 1$ không xác định dãy số. Với $x_2 = 1$ ta được các số Fibonacci, nhưng với $x_2 = 3$ ta được 1, 3, 4, 7, 11, 18, 29, và cứ thế. Đó là các số Lucas $L_n$. Một quy tắc nhìn lùi lại $k$ bước cần $k$ số hạng đầu.
:::

Quy tắc cũng chạy ngược lại được. Từ $F_2 = F_1 + F_0$ ta được $F_0 = F_2 - F_1 = 0$, và từ $F_1 = F_0 + F_{-1}$ ta được $F_{-1} = 1$. Bắt đầu dãy số từ $F_0 = 0$ thường có ích.

::: check chk:rcs-rabbits
1. Dùng bảng để tính $F_{21}$ và $F_{22}$.
2. Một dãy số có $a_1 = 2$, $a_2 = 5$ và $a_{n+2} = a_{n+1} + a_n$. Viết sáu số hạng đầu của nó.
3. Ở tháng 10 có bao nhiêu cặp thỏ con?
4. Dùng quy tắc theo chiều ngược lại để tính $F_{-2}$ và $F_{-3}$.
:::

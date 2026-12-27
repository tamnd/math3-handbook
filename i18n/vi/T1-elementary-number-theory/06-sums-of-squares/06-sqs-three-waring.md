---
title: Ba bình phương và bài toán Waring
source: content/T1-elementary-number-theory/06-sums-of-squares/06-sqs-three-waring.md
source_hash: "e21087cc"
translator: agent
reviewed_by: ""
---

Giữa hai và bốn bình phương là trường hợp khó nhất. Ở đây vật cản thì dễ chứng minh, còn chiều ngược lại thì khó.

::: proposition prop:sqs-three-squares-obstruction (Các số không là tổng của ba bình phương)
Nếu $n = 4^a (8b + 7)$ với các số nguyên $a, b \geq 0$, thì $n$ không là tổng của ba bình phương.
:::

::: proof
Ta dùng quy nạp theo $a$. Một số chính phương đồng dư $0$, $1$ hoặc $4$ modulo 8, nên một tổng của ba bình phương đồng dư một trong các số $0, 1, 2, 3, 4, 5, 6$ modulo 8, và không bao giờ đồng dư 7. Điều này giải quyết trường hợp $a = 0$. Cho $a \geq 1$ và giả sử $n = x^2 + y^2 + z^2$. Khi đó $4 \mid n$. Một số chính phương đồng dư $0$ hoặc $1$ modulo 4, nên cả ba bình phương đều đồng dư $0$ modulo 4, và $x, y, z$ chẵn. Khi đó $n/4 = (x/2)^2 + (y/2)^2 + (z/2)^2$ với $n/4 = 4^{a-1}(8b + 7)$, mâu thuẫn với giả thiết quy nạp.
:::

::: lean prop:sqs-three-squares-obstruction
:::

Chiều ngược lại là **định lý ba bình phương**. Legendre phát biểu nó vào năm 1798 với một chứng minh chưa đầy đủ [@legendre1798], và Gauss đưa ra một chứng minh đầy đủ vào năm 1801 bằng lý thuyết dạng toàn phương của ông [@gauss1801]. Ta phát biểu nó mà không chứng minh.

::: proposition prop:sqs-three-squares (Legendre và Gauss)
Một số nguyên dương là tổng của ba bình phương khi và chỉ khi nó không có dạng $4^a (8b + 7)$.
:::

@fig:sqs-four-squares cho thấy mỗi $n \leq 100$ cần bao nhiêu bình phương.

::: figure fig:sqs-four-squares {fig=t1-sqs-four-squares width=0.95}
Số bình phương ít nhất có tổng bằng $n$, với $1 \leq n \leq 100$. Mười số cần một, 33 số cần hai, 42 số cần ba và 15 số cần bốn. 15 số cần bốn (màu cam) chính là các số $n = 4^a(8b + 7)$: $7, 15, 23, 28, 31, \dots, 95$.
:::

## Bài toán Waring

Năm 1770, Edward Waring phát biểu, không kèm chứng minh, rằng mọi số nguyên dương là tổng của 4 bình phương, của 9 lập phương và của 19 lũy thừa bậc bốn, và cứ thế [@hardy2008]. Với $k \geq 2$, gọi $g(k)$ là số $s$ nhỏ nhất sao cho mọi số nguyên dương là tổng của $s$ lũy thừa bậc $k$ không âm. Câu hỏi $g(k)$ có hữu hạn với mọi $k$ hay không là **bài toán Waring**. Hilbert trả lời câu hỏi này vào năm 1909: $g(k)$ hữu hạn với mỗi $k$ [@hilbert1909]. Chứng minh của ông cho thấy có một số $s$ như vậy nhưng cho một cận kém.

Số 7 cho thấy $g(2) \geq 4$, nên định lý Lagrange cho $g(2) = 4$. Các dự đoán khác của Waring cũng đúng: $g(3) = 9$ và $g(4) = 19$. Giá trị cho lập phương được giải quyết vào năm 1912, còn giá trị cho lũy thừa bậc bốn mãi đến năm 1986 [@hardy2008]. Số 23 cho thấy $g(3) \geq 9$: các lập phương nhỏ hơn nó chỉ có 1 và 8, và $23 = 2 \cdot 8 + 7 \cdot 1$ dùng ít nhất chín lập phương. @fig:sqs-waring cho thấy số đếm với $n < 250$.

::: figure fig:sqs-waring {fig=t1-sqs-waring width=0.95}
Số lập phương dương ít nhất có tổng bằng $n$, với $1 \leq n \leq 249$. Chỉ có 23 và $239 = 2 \cdot 64 + 4 \cdot 27 + 3 \cdot 1$ cần chín (màu cam).
:::

Thật ra, 23 và 239 là các số duy nhất cần chín lập phương [@hardy2008]. Vậy $g(3) = 9$ đến từ hai ngoại lệ nhỏ, trong khi các số lớn cần ít lập phương hơn. Số $s$ nhỏ nhất đủ cho mọi $n$ lớn được ký hiệu là $G(k)$. Định lý Lagrange và @prop:sqs-three-squares-obstruction cho $G(2) = 4$, vì $4^a \cdot 7$ lớn tùy ý. Với lập phương, người ta chỉ biết rằng $4 \leq G(3) \leq 7$.

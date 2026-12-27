---
title: Mọi tổng của hai bình phương
source: content/T1-elementary-number-theory/06-sums-of-squares/03-sqs-two-all.md
source_hash: "e4301cc4"
translator: agent
reviewed_by: ""
---

Từ các số nguyên tố, ta chuyển sang mọi $n$. Công cụ đầu tiên là một đẳng thức để nhân các tổng của hai bình phương.

::: proposition prop:sqs-brahmagupta (Tích của các tổng hai bình phương)
Với mọi số $a, b, c, d$,
$$
(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2 .
$$
Vậy tích của hai tổng hai bình phương lại là một tổng hai bình phương.
:::

::: proof
Cả hai vế đều bằng $a^2 c^2 + a^2 d^2 + b^2 c^2 + b^2 d^2$, vì các số hạng chéo $-2abcd$ và $+2abcd$ ở vế phải triệt tiêu nhau.
:::

::: lean prop:sqs-brahmagupta
:::

Đây là **đẳng thức Brahmagupta-Fibonacci**. Diophantus đã dùng nó trong cuốn Arithmetica, và Brahmagupta đưa ra một dạng tổng quát cho $x^2 - N y^2$ vào năm 628 [@weil1984]. Khi đổi chỗ $c, d$, nó cho một cách thứ hai, $(ac + bd)^2 + (ad - bc)^2$. Chẳng hạn $5 \cdot 13 = (2^2 + 1^2)(3^2 + 2^2)$ cho $65 = 4^2 + 7^2 = 8^2 + 1^2$.

## Tiêu chuẩn

Một số nguyên tố $q \equiv 3 \pmod 4$ chỉ có thể chia hết một tổng của hai bình phương theo một cách đặc biệt.

::: lemma lem:sqs-divides-both (Số nguyên tố đồng dư 3 modulo 4 chia hết cả hai số hạng)
Cho $q \equiv 3 \pmod 4$ là số nguyên tố. Nếu $q \mid x^2 + y^2$, thì $q \mid x$ và $q \mid y$.
:::

::: proof
Giả sử $q \nmid y$, và gọi $y'$ là một nghịch đảo của $y$ modulo $q$. Khi đó $(x y')^2 \equiv -1 \pmod q$, nên $-1$ là số chính phương modulo $q$. Điều này sai khi $q \equiv 3 \pmod 4$ (@sec:qres-minus-one-two). Vậy $q \mid y$, và khi đó $q \mid x^2$, nên $q \mid x$.
:::

::: lean lem:sqs-divides-both
:::

::: theorem thm:sqs-two-squares (Tổng của hai bình phương)
Một số nguyên dương $n$ là tổng của hai bình phương khi và chỉ khi mọi số nguyên tố $q \equiv 3 \pmod 4$ chia hết $n$ với số mũ chẵn.
:::

::: proof
Giả sử điều kiện được thỏa mãn. Khi đó $n = m^2 k$, trong đó $k$ là tích của số nguyên tố 2 và các số nguyên tố $p \equiv 1 \pmod 4$, và cho phép $k = 1$. Mỗi số nguyên tố này là tổng của hai bình phương (@thm:sqs-two-squares-prime), nên $k$ cũng vậy theo @prop:sqs-brahmagupta, chẳng hạn $k = x^2 + y^2$. Khi đó $n = (mx)^2 + (my)^2$.

Ngược lại, ta dùng quy nạp mạnh theo $n$. Cho $n = x^2 + y^2$. Nếu không có số nguyên tố $q \equiv 3 \pmod 4$ nào chia hết $n$, thì không có gì phải chứng minh. Trong trường hợp khác, gọi $q \equiv 3 \pmod 4$ là một số nguyên tố chia hết $n$. Theo @lem:sqs-divides-both, $q \mid x$ và $q \mid y$. Vậy $q^2 \mid n$, và $n / q^2 = (x/q)^2 + (y/q)^2$ là một tổng hai bình phương nhỏ hơn. Theo giả thiết quy nạp, mọi số nguyên tố $q' \equiv 3 \pmod 4$ chia hết $n/q^2$ với số mũ chẵn. Vậy nó chia hết $n$ với số mũ chẵn.
:::

::: lean thm:sqs-two-squares
:::

Chẳng hạn, $245 = 5 \cdot 7^2 = 7^2 (2^2 + 1^2) = 14^2 + 7^2$, trong khi $21 = 3 \cdot 7$ và $63 = 3^2 \cdot 7$ không là tổng của hai bình phương.

## Đếm các biểu diễn

Gọi $r_2(n)$ là số cặp số nguyên $(x, y)$ với $x^2 + y^2 = n$. Dấu và thứ tự đều được tính, như trong @fig:sqs-opening. Đặt $\chi(d)$ bằng $0$ với $d$ chẵn, bằng $1$ với $d \equiv 1 \pmod 4$, và bằng $-1$ với $d \equiv 3 \pmod 4$. Khi đó $\chi$ là hàm nhân tính hoàn toàn.

::: proposition prop:sqs-r2 (Số các biểu diễn)
Với mọi $n \geq 1$,
$$
r_2(n) = 4 \sum_{d \mid n} \chi(d) .
$$
Nếu $n = 2^c \prod p_j^{e_j} \prod q_k^{f_k}$ với $p_j \equiv 1$ và $q_k \equiv 3 \pmod 4$, thì giá trị này bằng $4 \prod (e_j + 1)$ khi mọi $f_k$ đều chẵn, và bằng $0$ trong trường hợp còn lại.
:::

Tổng $\sum_{d \mid n} \chi(d)$ là hàm nhân tính theo @thm:arf-multiplicative-sum. Tại một lũy thừa $p^e$ với $p \equiv 1$, nó bằng $e + 1$, tại $2^c$ nó bằng $1$, và tại $q^f$ với $q \equiv 3$ nó bằng $1 - 1 + 1 - \dots$, tức là $1$ khi $f$ chẵn và $0$ khi $f$ lẻ. Vậy hai dạng trùng nhau. Chứng minh rằng chúng đếm các điểm có ở @sec:sqs-gaussian. Chẳng hạn, các ước của 65 là $1, 5, 13, 65$, đều $\equiv 1 \pmod 4$, nên $r_2(65) = 16$. @fig:sqs-r2 cho thấy $r_2(n)$ với $n \leq 100$.

::: figure fig:sqs-r2 {fig=t1-sqs-r2 width=0.95}
Số $r_2(n)$ các điểm trên đường tròn $x^2 + y^2 = n$ với $n \leq 100$. Nó bằng 0 với 57 trong số các $n$ này. Các giá trị lớn nhất, 16, đạt tại $65 = 5 \cdot 13$ và $85 = 5 \cdot 17$ (màu cam).
:::

Trung bình, $r_2(n)$ bằng $\pi$: tổng $\sum_{n \leq x} r_2(n)$ đếm các điểm của $\mathbb{Z}^2$ trong một hình tròn diện tích $\pi x$, và mỗi điểm nằm trong một hình vuông đơn vị riêng ở gần hình tròn đó.

::: check chk:sqs-two-all
1. Viết $221 = 13 \cdot 17$ dưới dạng tổng của hai bình phương theo hai cách bằng @prop:sqs-brahmagupta.
2. Số nào trong các số 90, 91 và 92 là tổng của hai bình phương?
3. Tính $r_2(50)$ bằng @prop:sqs-r2, và liệt kê các cặp $x \geq y \geq 0$.
:::

---
title: Các phần tử khả nghịch
source: content/T1-elementary-number-theory/01-integers-mod-n/02-zn-units.md
source_hash: "8ebc926d"
translator: agent
reviewed_by: ""
---

Các lớp có nghịch đảo là các lớp mà ta có thể chia cho. Chúng là trung tâm của tập này: căn nguyên thủy ở Chương 2, thặng dư bậc hai ở Chương 3 và 4, và RSA ở Chương 11 đều nằm trong số chúng.

::: definition def:zn-unit (Phần tử khả nghịch modulo n)
Cho $n \geq 2$. Một lớp $a$ của $\mathbb{Z}/n\mathbb{Z}$ là một **phần tử khả nghịch** modulo $n$ nếu $ab = 1$ với một lớp $b$ nào đó. Tập các phần tử khả nghịch là $(\mathbb{Z}/n\mathbb{Z})^{\times}$.
:::

::: lean def:zn-unit
:::

Một phần tử khả nghịch có đúng một nghịch đảo, theo @prop:inverse-mod-n, và ta viết nó là $a^{-1}$. F1 đã tìm ra những lớp nào là khả nghịch. Ta phát biểu lại kết quả trong ngôn ngữ mới.

::: proposition prop:zn-unit-iff-coprime (Phần tử khả nghịch và ước chung lớn nhất)
Cho $n \geq 2$. Một lớp $a$ là khả nghịch modulo $n$ khi và chỉ khi $\gcd(a, n) = 1$. Mỗi lớp khác không của $\mathbb{Z}/n\mathbb{Z}$ hoặc là một phần tử khả nghịch, hoặc là một ước của không, và không bao giờ cả hai. Vậy $(\mathbb{Z}/n\mathbb{Z})^{\times}$ có $\varphi(n)$ phần tử.
:::

::: proof
Khẳng định thứ nhất là @prop:inverse-mod-n. Khẳng định thứ hai suy ra từ nó và @prop:zn-zero-divisor-gcd, vì $\gcd(a, n)$ hoặc bằng 1, hoặc lớn hơn 1. Các lớp nguyên tố cùng nhau với $n$ là các lớp của $\varphi(n)$ số được đếm trong @def:euler-phi.
:::

::: lean prop:zn-unit-iff-coprime
:::

Vậy $\mathbb{Z}/p\mathbb{Z}$ với $p$ nguyên tố có $p - 1$ phần tử khả nghịch $1, \dots, p - 1$, và ta có thể chia cho mọi lớp khác không. Modulo 20 có $\varphi(20) = 8$ phần tử khả nghịch. @fig:zn-units-clock nối mỗi phần tử với nghịch đảo của nó.

::: figure fig:zn-units-clock {fig=t1-zn-units-clock width=0.45}
Các lớp modulo 20 trên một mặt đồng hồ. Tám phần tử khả nghịch (màu xanh) là các lớp nguyên tố cùng nhau với 20. Một dây cung nối mỗi phần tử khả nghịch với nghịch đảo của nó: $3 \cdot 7 = 21$ và $13 \cdot 17 = 221$ đều bằng $1$ modulo 20. Các phần tử khả nghịch 1, 9, 11 và 19 (vòng tròn) là nghịch đảo của chính chúng.
:::

::: proposition prop:zn-units-closed (Tích của các phần tử khả nghịch)
Cho $n \geq 2$. Nếu $a$ và $b$ là các phần tử khả nghịch modulo $n$, thì $ab$ và $a^{-1}$ cũng vậy, với $(ab)^{-1} = a^{-1} b^{-1}$ và $(a^{-1})^{-1} = a$.
:::

::: proof
$(ab)(a^{-1} b^{-1}) = (a a^{-1})(b b^{-1}) = 1$, vì phép nhân có tính giao hoán và kết hợp. Và $a^{-1} a = 1$ nói rằng $a$ là một nghịch đảo của $a^{-1}$.
:::

::: lean prop:zn-units-closed
:::

## Hệ thặng dư thu gọn

Trong chứng minh định lý Euler (@prop:euler-theorem), F1 đã nhân các số nguyên tố cùng nhau với $n$ với $a$. Tập đó có một tên gọi.

::: definition def:zn-reduced-system (Hệ thặng dư thu gọn)
Cho $n \geq 2$. Một tập gồm $\varphi(n)$ số nguyên là một **hệ thặng dư thu gọn** modulo $n$ nếu nó chứa đúng một số nguyên từ mỗi lớp khả nghịch modulo $n$.
:::

::: lean def:zn-reduced-system
:::

Modulo 12, $\{1, 5, 7, 11\}$ là một hệ thặng dư thu gọn, và $\{1, 5, -5, -1\}$ cũng vậy. Modulo một số nguyên tố $p$, các số $1, 2, \dots, p - 1$ tạo thành một hệ như vậy. Nếu $\{r_1, \dots, r_n\}$ là một hệ thặng dư đầy đủ, thì các phần tử của nó nguyên tố cùng nhau với $n$ tạo thành một hệ thặng dư thu gọn.

::: proposition prop:zn-reduced-scale (Nhân một hệ thu gọn)
Cho $\{r_1, \dots, r_m\}$ là một hệ thặng dư thu gọn modulo $n$, với $m = \varphi(n)$, và cho $a$ là một phần tử khả nghịch modulo $n$. Khi đó $\{a r_1, \dots, a r_m\}$ là một hệ thặng dư thu gọn modulo $n$.
:::

::: proof
Mỗi $a r_i$ là khả nghịch, theo @prop:zn-units-closed. Nếu $a r_i \equiv a r_j$, thì $r_i \equiv r_j$ bằng cách nhân với $a^{-1}$, và do đó $i = j$. Vậy $m$ số này nằm trong $m$ lớp khả nghịch khác nhau, và chỉ có $m$ lớp khả nghịch.
:::

Đây là cốt lõi của chứng minh định lý Euler: nhân $m$ đồng dư thức $a r_i \equiv r_{\sigma(i)}$, rồi giản ước phần tử khả nghịch $r_1 \cdots r_m$ để được $a^{\varphi(n)} \equiv 1 \pmod n$. Nói cách khác, ánh xạ $x \mapsto ax$ hoán vị các phần tử khả nghịch. Các hàng của các phần tử khả nghịch trong @fig:zn-opening cho thấy điều này với $n = 12$.

::: example ex:zn-reduce-exponent (Rút gọn một số mũ)
Tìm $7^{2026} \bmod 30$. Vì $\gcd(7, 30) = 1$ và $\varphi(30) = 8$, định lý Euler cho $7^8 \equiv 1$. Ta có $2026 = 8 \cdot 253 + 2$, nên $7^{2026} = (7^8)^{253} \cdot 7^2 \equiv 49 \equiv 19 \pmod{30}$.
:::

Định lý Euler cho $a^{\varphi(n)} \equiv 1$, nhưng một số mũ nhỏ hơn thường cũng đủ. Modulo 12, mỗi phần tử khả nghịch thỏa mãn $a^2 = 1$, dù $\varphi(12) = 4$. Số mũ nhỏ nhất như vậy với mỗi $a$ là cấp của $a$, chủ đề của Chương 2.

::: check chk:zn-units
1. Hãy liệt kê các phần tử khả nghịch modulo 18 và ghép mỗi phần tử với nghịch đảo của nó.
2. Hãy tìm nghịch đảo của 13 modulo 20 bằng @fig:zn-units-clock, và kiểm tra nó.
3. Hãy tìm $11^{1001} \bmod 24$.
:::

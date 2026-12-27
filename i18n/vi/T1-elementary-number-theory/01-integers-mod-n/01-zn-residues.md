---
title: Hệ thặng dư và $\mathbb{Z}/n\mathbb{Z}$
source: content/T1-elementary-number-theory/01-integers-mod-n/01-zn-residues.md
source_hash: "e3af275d"
translator: agent
reviewed_by: ""
---

Cố định một môđun $n \geq 2$. F1 đã chia các số nguyên thành $n$ lớp đồng dư $[0], [1], \dots, [n-1]$ (@def:residue-class), và đã chỉ ra rằng tổng và tích của các số đồng dư là đồng dư (@prop:pc-congruence-arithmetic). Mục này đặt tên cho tập các lớp và xem xét bảng nhân của nó.

## Hệ thặng dư

Để tính toán với các lớp, ta chọn một số nguyên từ mỗi lớp. Các số dư $0, 1, \dots, n - 1$ là lựa chọn thông thường, nhưng các lựa chọn khác thường tốt hơn.

::: definition def:zn-complete-system (Hệ thặng dư đầy đủ)
Cho $n \geq 2$. Một tập gồm $n$ số nguyên là một **hệ thặng dư đầy đủ** modulo $n$ nếu nó chứa đúng một số nguyên từ mỗi lớp đồng dư modulo $n$.
:::

::: lean def:zn-complete-system
:::

Vì có $n$ lớp, một tập gồm $n$ số nguyên là một hệ thặng dư đầy đủ khi và chỉ khi không có hai phần tử nào của nó đồng dư modulo $n$. Các số dư $\{0, 1, \dots, n-1\}$ tạo thành một hệ như vậy. Với $n$ lẻ, các số từ $-(n-1)/2$ đến $(n-1)/2$ tạo thành một hệ khác, các thặng dư có giá trị tuyệt đối nhỏ nhất. Modulo 7 chúng là $-3, -2, \dots, 3$, và chúng làm các phép tính bằng tay ngắn hơn: $6 \cdot 5 \equiv (-1)(-2) = 2 \pmod 7$.

::: proposition prop:zn-shift-scale (Dịch chuyển một hệ đầy đủ)
Cho $\{r_1, \dots, r_n\}$ là một hệ thặng dư đầy đủ modulo $n$, cho $\gcd(a, n) = 1$, và cho $b$ là một số nguyên bất kỳ. Khi đó $\{a r_1 + b, \dots, a r_n + b\}$ là một hệ thặng dư đầy đủ modulo $n$.
:::

::: proof
Có $n$ số, nên chỉ cần chỉ ra rằng không có hai số nào đồng dư. Nếu $a r_i + b \equiv a r_j + b$, thì $a r_i \equiv a r_j$, và $r_i \equiv r_j$ bằng cách giản ước $a$ (@cor:pc-cancel). Khi đó $i = j$, vì các $r_i$ nằm trong các lớp khác nhau.
:::

::: lean prop:zn-shift-scale
:::

Điều kiện $\gcd(a, n) = 1$ là cần thiết. Modulo 6 các số $2 \cdot 0, 2 \cdot 1, \dots, 2 \cdot 5$ cho các số dư $0, 2, 4, 0, 2, 4$, và ba lớp bị bỏ sót.

## Vành các lớp

::: definition def:zn-ring (Các số nguyên modulo n)
Cho $n \geq 2$. Tập các lớp đồng dư modulo $n$, với phép cộng $[a] + [b] = [a + b]$ và phép nhân $[a][b] = [ab]$, là $\mathbb{Z}/n\mathbb{Z}$, các số nguyên modulo $n$.
:::

::: lean def:zn-ring
:::

Tổng và tích không phụ thuộc vào các số nguyên $a$ và $b$ mà ta chọn từ các lớp, theo @prop:pc-congruence-arithmetic. Vậy các quy tắc của số học số nguyên vẫn đúng: phép cộng và phép nhân có tính giao hoán và kết hợp, phép nhân phân phối với phép cộng, $[0]$ và $[1]$ là các phần tử trung hòa, và $[-a]$ là phần tử đối của $[a]$. Trong ngôn ngữ đại số, $\mathbb{Z}/n\mathbb{Z}$ là một vành giao hoán.

F1 viết $\mathbb{Z}_n$ cho tập này, và các sách khác cũng vậy. Ta viết $\mathbb{Z}/n\mathbb{Z}$, vì trong lý thuyết số $\mathbb{Z}_p$ thường chỉ các số nguyên $p$-adic, và chúng xuất hiện trong @sec:zn-hensel. Khi $n = p$ là số nguyên tố, A2 viết $\mathbb{F}_p$ cho cùng tập đó, để nhấn mạnh rằng nó là một trường. Ta bỏ dấu ngoặc khi không thể nhầm lẫn, và viết $3 \cdot 4 = 0$ trong $\mathbb{Z}/12\mathbb{Z}$.

## Ước của không

Trong các số nguyên, một tích bằng không chỉ khi một thừa số bằng không. Trong $\mathbb{Z}/12\mathbb{Z}$ điều này sai: $3 \cdot 4 = 0$, $2 \cdot 6 = 0$ và $8 \cdot 9 = 0$. Các ô màu cam của @fig:zn-opening cho thấy mọi tích như vậy.

::: definition def:zn-zero-divisor (Ước của không)
Cho $n \geq 2$. Một lớp $a \neq 0$ của $\mathbb{Z}/n\mathbb{Z}$ là một **ước của không** nếu $ab = 0$ với một lớp $b \neq 0$ nào đó.
:::

::: lean def:zn-zero-divisor
:::

::: proposition prop:zn-zero-divisor-gcd (Ước của không và ước chung lớn nhất)
Cho $n \geq 2$ và $a \not\equiv 0 \pmod n$. Khi đó $a$ là một ước của không modulo $n$ khi và chỉ khi $\gcd(a, n) > 1$.
:::

::: proof
Cho $d = \gcd(a, n) > 1$ và $b = n/d$. Khi đó $0 < b < n$, nên $b \not\equiv 0$, và $ab = (a/d) n \equiv 0$. Ngược lại, cho $\gcd(a, n) = 1$ và $ab \equiv 0$. Khi đó $n \mid ab$, nên $n \mid b$ theo @lem:div-coprime-divides, và $b \equiv 0$.
:::

Vậy với một số nguyên tố $p$ không có ước của không, và mọi lớp khác không đều có nghịch đảo (@prop:inverse-mod-n). Với một hợp số $n = rs$ với $1 < r, s < n$, tích $rs$ bằng 0 trong khi $r$ và $s$ khác 0. Mỗi lớp khác không hoặc là một ước của không, hoặc có nghịch đảo, không bao giờ cả hai, như mục sau chỉ ra.

::: example ex:zn-tables-12 (Các bảng của $\mathbb{Z}/12\mathbb{Z}$)
Trong @fig:zn-opening, hàng của 5 là $0, 5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7$. Nó chứa mỗi lớp đúng một lần, nên $5x = c$ có đúng một nghiệm với mỗi $c$, và $5 \cdot 5 = 1$. Hàng của 8 là $0, 8, 4, 0, 8, 4, \dots$ và chỉ chứa các bội của $4 = \gcd(8, 12)$. Vậy $8x = c$ có bốn nghiệm khi $4 \mid c$ và không có nghiệm nào trong trường hợp còn lại. @sec:zn-linear chứng minh quy luật này cho mọi hàng.
:::

::: pitfall pit:zn-cancel (Giản ước một ước của không)
Từ $3 \cdot 4 \equiv 3 \cdot 8 \pmod{12}$ ta không được kết luận $4 \equiv 8$. Giản ước $a$ khỏi $ab \equiv ac$ cần $\gcd(a, n) = 1$ (@cor:pc-cancel). Tổng quát, $ab \equiv ac \pmod n$ chỉ cho $b \equiv c \pmod{n/\gcd(a, n)}$, như @exr:zn-solve-linear yêu cầu bạn chứng minh.
:::

::: check chk:zn-residues
1. $\{1, 3, 5, 7, 9, 11, 13\}$ có là một hệ thặng dư đầy đủ modulo 7 không?
2. Hãy tìm mọi ước của không của $\mathbb{Z}/15\mathbb{Z}$, và với 6 hãy tìm mọi $b \neq 0$ với $6b = 0$.
3. Modulo 12, $\{5 r + 2 : r = 0, 1, \dots, 11\}$ có là một hệ thặng dư đầy đủ không? Còn $\{4 r + 2\}$ thì sao?
:::

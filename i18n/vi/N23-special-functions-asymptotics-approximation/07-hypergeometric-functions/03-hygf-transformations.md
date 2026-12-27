---
title: "Các phép biến đổi"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/03-hygf-transformations.md
source_hash: "512d0c52"
translator: agent
reviewed_by: ""
---

## Tổng Vandermonde

Nếu $a = -n$ là một số nguyên $\le 0$ thì chuỗi là một tổng hữu hạn, và tổng này có nghĩa tại $z = 1$ với mỗi $b$. Ở đây, $c$ chỉ cần tránh các số làm cho một mẫu số bằng 0.

::: corollary cor:hygf-vandermonde (Tổng Vandermonde) {lean="none: Mathlib có đồng nhất thức này cho các số tự nhiên; dạng có tham số là mới"}
Cho $n \ge 0$ là một số nguyên, $b \in \mathbb{C}$, và $c \in \mathbb{C} \setminus \{0, -1, \dots, -(n - 1)\}$. Khi đó
$$ F(-n, b; c; 1) = \sum_{k=0}^{n} \frac{(-n)_k (b)_k}{(c)_k \, k!} = \frac{(c - b)_n}{(c)_n} . $$ {#eq:hygf-vandermonde}
:::

::: proof
Với $\operatorname{Re} c > |\operatorname{Re} b|$, @thm:hygf-gauss cho giá trị $\frac{\Gamma(c) \, \Gamma(c + n - b)}{\Gamma(c + n) \, \Gamma(c - b)} = \frac{(c - b)_n}{(c)_n}$. Với $b$ cố định, cả hai vế của @eq:hygf-vandermonde là các hàm hữu tỉ của $c$, và chỉ có thể có cực điểm tại $0, -1, \dots, -(n - 1)$. Hai hàm hữu tỉ trùng nhau trên một nửa mặt phẳng thì bằng nhau.
:::

Hệ quả này tính được nhiều tổng của các hệ số nhị thức. Phương pháp có ba bước. Viết tổng dưới dạng $\sum_k t_k$ và tính $t_0$. Tính $\frac{t_{k+1}}{t_k}$, rồi phân tích tử số và mẫu số thành các thừa số dạng $k + {}$hằng số. Sau đó đọc ra các tham số. Thừa số $k + 1$ phải có mặt ở mẫu số; nếu thiếu thừa số này, hãy nhân cả tử số và mẫu số với nó.

::: example ex:hygf-squares (Tổng bình phương của các hệ số nhị thức)
Đặt $t_k = \binom nk^2$. Khi đó $t_0 = 1$ và
$$ \frac{t_{k+1}}{t_k} = \bigg( \frac{n - k}{k + 1} \bigg)^2 = \frac{(k - n)(k - n)}{(k + 1)(k + 1)} . $$
Vậy tổng là $F(-n, -n; 1; 1)$, và tổng Vandermonde cho
$$ \sum_{k=0}^{n} \binom nk^2 = \frac{(n + 1)_n}{(1)_n} = \frac{(2n)!}{(n!)^2} = \binom{2n}{n} . $$
Với $n = 3$, đây là $1 + 9 + 9 + 1 = 20$.
:::

## Hai phép biến đổi

Phép thế $t \to 1 - t$ trong tích phân Euler không làm thay đổi dạng của tích phân. Phép thế này làm thay đổi biến $z$.

::: theorem thm:hygf-pfaff-euler (Các phép biến đổi Pfaff và Euler) {lean="none: Mathlib không có phép biến đổi nào của hàm siêu bội"}
Cho $a, b \in \mathbb{C}$, $c \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$ và $z \in \mathbb{C} \setminus [1, \infty)$. Khi đó $\frac{z}{z - 1}$ không thuộc $[1, \infty)$, và
$$ F(a, b; c; z) = (1 - z)^{-a} \, F \Big( a, c - b; c; \frac{z}{z - 1} \Big) , $$ {#eq:hygf-pfaff}
$$ F(a, b; c; z) = (1 - z)^{c - a - b} \, F(c - a, c - b; c; z) . $$ {#eq:hygf-euler}
:::

::: proof
*Biến mới.* Đặt $w = \frac{z}{z - 1}$. Khi đó $1 - w = \frac{1}{1 - z}$. Số $1 - z$ thuộc mặt phẳng có vết cắt, nên $1 - w$ cũng thuộc mặt phẳng này, và $w \notin [1, \infty)$. Cũng công thức đó đưa ta trở lại, vì $\frac{w}{w - 1} = z$.

*Phép biến đổi Pfaff với $\operatorname{Re} c > \operatorname{Re} b > 0$.* Ta thay $t$ bằng $1 - t$ trong @eq:hygf-euler-integral:
$$ F(a, b; c; z) = \frac{\Gamma(c)}{\Gamma(b) \, \Gamma(c - b)} \int_0^1 t^{c-b-1} (1 - t)^{b-1} (1 - z + zt)^{-a} \, dt . $$
Ta có $1 - z + zt = (1 - z)(1 - wt)$. Đối với các lôgarit, ta có $\operatorname{Log}(1 - z + zt) = \operatorname{Log}(1 - z) + \operatorname{Log}(1 - wt)$. Thật vậy, cả hai vế liên tục theo $t \in [0, 1]$, hiệu của chúng là một bội của $2 \pi i$, và hiệu này bằng 0 tại $t = 0$. Vậy $(1 - z + zt)^{-a} = (1 - z)^{-a} (1 - wt)^{-a}$. Tích phân còn lại là tích phân Euler của $F(a, c - b; c; w)$.

*Mọi tham số.* Ta cố định $z$ và $a$. Với $c$ cố định sao cho $\operatorname{Re} c > 0$, cả hai vế của @eq:hygf-pfaff chỉnh hình theo $b \in \mathbb{C}$, theo @thm:hygf-continuation. Hai vế trùng nhau với $0 < \operatorname{Re} b < \operatorname{Re} c$, nên trùng nhau với mọi $b$. Với $b$ cố định, cả hai vế chỉnh hình theo $c \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$, và trùng nhau với $\operatorname{Re} c > 0$. Vậy hai vế trùng nhau với mọi $c$.

*Phép biến đổi Euler.* Ta dùng @eq:hygf-pfaff một lần nữa cho $F(c - b, a; c; w)$. Vì $\frac{w}{w - 1} = z$ và $1 - w = (1 - z)^{-1}$,
$$ F(a, c - b; c; w) = (1 - w)^{-(c - b)} F(c - b, c - a; c; z) = (1 - z)^{c - b} F(c - a, c - b; c; z) . $$
Cùng với thừa số $(1 - z)^{-a}$, đây là @eq:hygf-euler.
:::

Điều kiện $|\frac{z}{z - 1}| < 1$ nói rằng $z$ gần 0 hơn gần 1, tức là $\operatorname{Re} z < \frac12$. Trong nửa mặt phẳng này, phép biến đổi Pfaff tính $F$ bằng một chuỗi hội tụ.

::: example ex:hygf-far-left (Một giá trị ở xa về bên trái)
Cho $z = -9$. Khi đó $\frac{z}{z - 1} = 0.9$, và @eq:hygf-pfaff với $a = b = 1$, $c = 2$ cho
$$ F(1, 1; 2; -9) = \frac{1}{10} \, F(1, 1; 2; 0.9) = \frac{1}{10} \sum_{n=0}^{\infty} \frac{0.9^n}{n + 1} . $$
Chuỗi hội tụ, nhưng chậm: 150 số hạng cho một sai số dưới $10^{-9}$ trong giá trị cuối cùng. Giá trị chính xác là $\frac{\ln 10}{9} = 0.2558427881$. Với $u = \frac{1}{1 - z} = 0.1$, ta có thể viết cùng hàm đó là
$$ F(1, 1; 2; z) = -\frac{\operatorname{Log}(1 - z)}{z} = \frac{u \ln u}{u - 1} = -u \ln u \, (1 + u + u^2 + \cdots) . $$
Ở đây chín số hạng là đủ. Chuỗi này chứa một lôgarit. @sec:hygf-connection giải thích lôgarit này từ đâu ra.
:::

::: example ex:hygf-closed-form (Một dạng đóng)
Nếu $c - a$ là một số nguyên $\le 0$ thì vế phải của @eq:hygf-euler là một lũy thừa nhân với một đa thức. Với $a = 2$, $b = 3$, $c = 1$, ta được
$$ \sum_{n=0}^{\infty} \frac{(n + 1)^2 (n + 2)}{2} \, z^n = F(2, 3; 1; z) = (1 - z)^{-4} F(-1, -2; 1; z) = \frac{1 + 2z}{(1 - z)^4} . $$
:::

Phép biến đổi Euler cũng mô tả độ tăng tại 1 khi định lý Gauss không áp dụng được. Cho $\operatorname{Re}(c - a - b) < 0$. Khi đó $c - (c - a) - (c - b)$ có phần thực dương, và @thm:hygf-gauss áp dụng được cho hàm ở vế phải của @eq:hygf-euler:
$$ \lim_{z \to 1} \, (1 - z)^{a + b - c} F(a, b; c; z) = F(c - a, c - b; c; 1) = \frac{\Gamma(c) \, \Gamma(a + b - c)}{\Gamma(a) \, \Gamma(b)} , $$ {#eq:hygf-growth-one}
trong đó $z$ luôn ở trong đĩa $|z| < 1$. Trường hợp $\operatorname{Re}(c - a - b) = 0$ là trường hợp biên. Với $c = a + b$, hàm tăng như một lôgarit, như @fig:hygf-members cho thấy đối với $K$.

::: check chk:hygf-transformations
1. Tìm $\sum_k \binom{10}{k} \binom 5k$ bằng ba bước trên.
2. Lũy thừa nào của $1 - x$ mô tả độ tăng của $F(1, 1; \frac12; x)$ khi $x \to 1^-$, và với thừa số nào?
3. Dùng phép biến đổi Pfaff tại $z = -1$ để được một chuỗi cho $\ln 2$ với các số hạng $\frac{1}{(n + 1) \, 2^{n+1}}$.
:::

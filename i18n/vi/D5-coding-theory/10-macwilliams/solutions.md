---
title: "Lời giải"
source: content/D5-coding-theory/10-macwilliams/solutions.md
source_hash: "5f3fe7b7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:macw-opening
1. Các từ là $000, 110, 101, 011$, nên $W = x^3 + 3xy^2$.
2. Chỉ có $\{0\}$. Với $0 < p < 1$, mọi từ mã khác không đều xuất hiện như một lỗi với xác suất dương.
3. Một từ mã khác không có trọng số $i \ge d$ là lỗi với xác suất $p^i (1 - p)^{n-i} \le p^d$, và có $|C| - 1$ từ mã như vậy.
:::

::: answer chk:macw-characters
1. Ta có $\chi(4) = \omega^{8} = \omega^3$. Từ $2x = 1$ trong $\mathbb{F}_5$ ta được $x = 3$.
2. Có 8 đặc trưng, và mọi giá trị đều là 1 hoặc $-1$, vì $p = 2$.
3. Từ 110 thuộc mã đối ngẫu, nên tổng bằng 2. Với 100, tổng bằng $1 - 1 = 0$.
:::

::: answer chk:macw-identity
1. Ta có $W_{C^{\perp}} = \frac{1}{2}((x + y)^n + (x - y)^n)$. Đây là các số hạng của $(x + y)^n$ có lũy thừa chẵn của $y$, nên $C^{\perp}$ là mã gồm mọi từ có trọng số chẵn.
2. Ta có $W_C = (x^2 + y^2)^2$, và đồng nhất thức cho $\frac{1}{4}(2x^2 + 2y^2)^2$, chính là đa thức đó. Ở đây $C$ phải tự đối ngẫu: nó là $\{0000, a, a + 1111, 1111\}$ với $\operatorname{wt}(a) = 2$, và mọi tích vô hướng của các từ này đều bằng 0.
3. Trong @prop:macw-code-sum: với $v \notin C^{\perp}$, các tích $u \cdot v$ nhận mọi giá trị với số lần như nhau.
:::

::: answer chk:macw-krawtchouk
1. Không. Ta có $K_1(0) = 4$ và $K_1(3) = -2$, nên $A'_1 = (4 - 6)/4$, là một số âm.
2. Với $i = n/2$. Vậy $A'_1 = K_1(0)/2 = n/2$. Đây là các từ trọng số 1 tại $n/2$ vị trí mà $u$ bằng 0.
3. Ở đây $d = 3$, nên $A_3 = 4(q - 1)$ và $A_4 = (q^2 - 1) - 4(q - 1) = (q - 1)(q - 3)$.
:::

::: answer chk:macw-gleason
1. Ở đây $m = 0$, nên $W = \varphi^2$.
2. Ta có $d \le 4 \cdot 1 + 4 = 8$.
3. Ta có $W = x^2 + y^2$, và $\tau$ biến nó thành $x^2 - y^2$. Phép thế $\sigma$ không làm nó thay đổi.
:::

::: answer chk:macw-lp
1. Khoảng cách của ba cặp là 1, 2 và 1. Mỗi cặp được đếm hai lần, nên phân bố là $(1, \frac{4}{3}, \frac{2}{3}, 0)$.
2. Lấy $\beta = 1 + K_1/(2d - n)$, như trong @ex:macw-plotkin. Giá trị của nó tại 0 là $1 + n/(2d - n)$.
3. Chưa chứng minh được gì, vì một chứng nhận cần $\beta_k \ge 0$. Trước hết phải tìm một $\beta$ đúng bằng phân số chính xác.
:::

## Bài tập

::: solution exr:macw-repetition
Trên $\mathbb{F}_2$ ta có $W = x^3 + y^3$. Mã đối ngẫu có $\frac{1}{2}((x + y)^3 + (x - y)^3) = x^3 + 3xy^2$, và các từ của nó là $000, 110, 101, 011$. Trên $\mathbb{F}_3$ ta có $W = x^3 + 2y^3$. Mã đối ngẫu có $\frac{1}{3}((x + 2y)^3 + 2(x - y)^3) = x^3 + 6xy^2 + 2y^3$.
:::

::: solution exr:macw-even-four
Có 6 từ trọng số 2 và một từ trọng số 4, nên $P_{\mathrm{ud}} = 6p^2(1 - p)^2 + p^4$. Với $p = 1/2$, giá trị này là $7/16$.
:::

::: solution exr:macw-k2
Ở đây $K_2(X) = \frac{1}{2}((4 - 2X)^2 - 4)$, với các giá trị $6, 0, -2, 0, 6$. Mã có $A_0 = A_4 = 1$, nên $A'_2 = (6 + 6)/2 = 6$.
:::

::: solution exr:macw-undetected-dual
Đồng nhất thức cho mã $C^{\perp}$ là $W_C(x, y) = |C^{\perp}|^{-1} W_{C^{\perp}}(x + y, x - y)$. Đặt $x = 1 - p$ và $y = p$, khi đó $x + y = 1$ và $x - y = 1 - 2p$. Rồi @eq:macw-undetected cho công thức cần tìm.

Mã đối ngẫu của mã Hamming là mã đơn hình, với 127 từ trọng số 64. Vậy
$$ P_{\mathrm{ud}} = \frac{1 + 127(1 - 2p)^{64}}{128} - (1 - p)^{127} . $$
Với $p = 0.001$, giá trị này khoảng $2.43 \cdot 10^{-6}$. Một khối đến nơi bị sai với xác suất khoảng $0.119$.
:::

::: solution exr:macw-dual-sum
Vì $\operatorname{Tr}(ax) = \operatorname{Tr}(xa)$ nên $\chi_a(x) = \chi_x(a)$. Vậy tổng là $\sum_a \chi_x(a)$, và @prop:macw-character-sum cho giá trị $q$ nếu $\chi_x$ tầm thường, tức là nếu $x = 0$. Trong trường hợp còn lại, tổng bằng 0.
:::

::: solution exr:macw-coset
Đặt $f(w) = x^{n - \operatorname{wt}(w)} y^{\operatorname{wt}(w)}$, và tính $S = \sum_{v \in C^{\perp}} \sum_w (-1)^{b \cdot v} (-1)^{v \cdot w} f(w)$ theo hai cách. Theo @prop:macw-code-sum cho mã $C^{\perp}$, tổng theo $v$ của $(-1)^{v \cdot (b + w)}$ bằng $|C^{\perp}|$ nếu $b + w \in C$, và bằng 0 trong trường hợp ngược lại. Vậy $S$ bằng $|C^{\perp}|$ nhân với vế trái. Tổng theo $w$ được cho bởi @eq:macw-word-transform, và điều này biến $S$ thành tổng ở vế phải.
:::

::: solution exr:macw-symmetry
Với $i = n$, vế phải của @eq:macw-generating là $(1 - z)^n$, và nó cho $K_k(n)$. Với $q = 2$, vế phải ứng với $n - i$ là $(1 + z)^i (1 - z)^{n-i}$. Đây là vế phải ứng với $i$ khi thay $z$ bằng $-z$.

Nếu $C$ chứa $11\dots1$ thì việc cộng với từ này cho thấy $A_i = A_{n-i}$. Vậy $\sum_i A_i K_k(i) = \sum_i A_i K_k(n - i) = (-1)^k \sum_i A_i K_k(i)$. Với $k$ lẻ, tổng này bằng 0, và $A'_k = 0$.
:::

::: solution exr:macw-lean
```lean
import Mathlib.Algebra.Group.AddChar
import Mathlib.Analysis.Complex.Basic

theorem sum_character {F : Type*} [Field F] [Fintype F]
    (ψ : AddChar F ℂ) (h : ψ ≠ 0) : ∑ x, ψ x = 0 :=
  AddChar.sum_eq_zero_iff_ne_zero.2 h
```

Mathlib viết nhóm các đặc trưng cộng tính theo lối cộng, nên phần tử trung hòa của nó, tức là đặc trưng tầm thường, là 0.
:::

::: solution exr:macw-mds-length
Vì $k \ge 2$ nên $d + 1 = n - k + 2 \le n$. Theo @eq:macw-mds,
$$ A_{d+1} = \binom{n}{d+1} \bigl( (q^2 - 1) - (d + 1)(q - 1) \bigr) = \binom{n}{d+1} (q - 1)(q - d) . $$
Không có $A_i$ nào âm, nên $d \le q$. Với $d = n - k + 1$, điều này nghĩa là $n \le q + k - 1$.

Mã đối ngẫu là một mã MDS có số chiều $n - k$ (@prop:cbd-mds-dual). Nếu $n - k \ge 2$, cùng kết quả đó cho $n \le q + (n - k) - 1$, tức là $k \le q - 1$.
:::

::: solution exr:macw-constant-weight
Đặt $M = |C|$ và $N = (q - 1)n$. Ở đây $A'_1 = A'_2 = 0$, nên @eq:macw-power-moments cho
$$ w(M - 1) = \frac{MN}{q} , \qquad w^2 (M - 1) = \frac{MN(N + 1)}{q^2} . $$
Chia phương trình thứ hai cho phương trình thứ nhất, ta được $w = (N + 1)/q$. Thay vào phương trình thứ nhất, ta được $(N + 1)(M - 1) = MN$, nên $M = N + 1$.

Đặt $M = q^r$. Một ma trận kiểm tra của $C^{\perp}$ có $r$ hàng và $n = (q^r - 1)/(q - 1)$ cột. Vì khoảng cách tối thiểu ít nhất là 3, không cột nào là bội của một cột khác. Vậy có đúng một cột từ mỗi đường thẳng qua 0 trong $\mathbb{F}_q^r$, và $C^{\perp}$ là một mã Hamming.
:::

::: solution exr:macw-ternary
Ta làm theo chứng minh của @thm:macw-mallows-sloane. Đặt $N = n/4 = 3m + v$ với $v \in \{0, 1, 2\}$, và giả sử $d > 3m + 3$, khi đó $d \ge 3m + 6$. Đặt $x = 1$, $z = y^3$, $f = 1 + 8z$ và $h = z(1 - z)^3/f^3$. Khi đó $W_C = f^N \sum_{j \le m} c_j h^j = 1 + O(z^{m+2})$, nên hệ số của $h^{m+1}$ trong $f^{-N}$ bằng 0. Theo công thức nghịch đảo Lagrange với $\phi = f^3 (1 - z)^{-3}$, hệ số đó là
$$ -\frac{N}{m + 1} [z^m] \, 8 f^{2-v} (1 - z)^{-3m-3} . $$
Mọi hệ số của các thừa số đều không âm, và hệ số của $z^m$ trong thừa số cuối là dương. Vậy số này âm, mâu thuẫn. Mã $\mathcal{G}_{12}$ có $n = 12$ và $d = 6$, nên nó đạt dấu bằng.
:::

::: solution exr:macw-half
Với $n = 2d$ ta có $K_1 = 2(d - X)$ và $K_2 = \frac{1}{2}((2d - 2X)^2 - 2d) = 2(X - d)^2 - d$. Vậy
$$ \beta = 2(d - X) + \tfrac{2}{d} (X - d)^2 = \tfrac{2}{d} (X - d)(X - 2d) . $$
Đa thức này không dương với $d \le X \le 2d$, và các số $\beta_1 = 1$ và $\beta_2 = 1/d$ đều dương. Vậy @thm:macw-lp cho $A_2(2d, d) \le \beta(0) = 4d$. Với $d = 4$, mã Hamming mở rộng $[8, 4, 4]$ có $16 = 4d$ từ.
:::

::: solution exr:macw-golay-punctured
1. Xóa chữ cái cuối của các từ trong $\mathcal{G}_{24}$, ta được $\mathcal{G}_{23}$. Vậy $x \in \mathcal{G}_{23}^{\perp}$ khi và chỉ khi $(x, 0)$ trực giao với $\mathcal{G}_{24}$, tức là khi $(x, 0) \in \mathcal{G}_{24}$. Các trọng số khác không nằm trong 8, 12 và 16, và có $2^{11} - 1 = 2047$ từ khác không. Mã đối ngẫu $\mathcal{G}_{23}$ không có từ nào trọng số 1 hay 2. Với $K_1$ và $K_2$ ứng với $n = 23$, điều này cho
$$ \begin{aligned} A_8 + A_{12} + A_{16} &= 2047 , \\ 23 + 7A_8 - A_{12} - 9A_{16} &= 0 , \\ 253 + 13A_8 - 11A_{12} + 29A_{16} &= 0 . \end{aligned} $$
Nghiệm là $A_8 = 506$, $A_{12} = 1288$ và $A_{16} = 253$.

2. Nếu $(x, 0) \in \mathcal{G}_{24}$ thì $x \in \mathcal{G}_{23}$. Vậy $\mathcal{G}_{23}$ chứa $2^{11}$ từ của phần 1. Nó cũng chứa $11\dots1$, là một từ có trọng số lẻ, nên nó chứa các từ bù của chúng. Đó là tất cả $2^{12}$ từ. Các trọng số $0, 7, 8, 11, 12, 15, 16, 23$ xuất hiện lần lượt $1, 253, 506, 1288, 1288, 506, 253, 1$ lần.

3. Tương tự, $\mathcal{G}_{11}^{\perp}$ có $3^5$ từ với các trọng số 0, 6 và 9. Ở đây $A_6 + A_9 = 242$ và $22 + 4A_6 - 5A_9 = 0$, nên $A_6 = 132$ và $A_9 = 110$. Phép biến đổi cho $\mathcal{G}_{11}$: các trọng số $0, 5, 6, 8, 9, 11$ xuất hiện lần lượt $1, 132, 132, 330, 110, 24$ lần.
:::

::: solution exr:macw-lloyd
1. Theo @prop:macw-code-sum cho mã $\mathbb{F}_q^n$, tổng của $\chi(v \cdot w)$ trên mọi $w$ bằng 0. Vì $C$ hoàn hảo, mỗi $w$ có dạng $c + e$ với đúng một $c \in C$ và một $e$ có trọng số nhiều nhất là $t$. Vì $\chi(v \cdot c) = 1$ nên @eq:macw-sphere-sum cho
$$ 0 = \sum_{c \in C} \; \sum_{\operatorname{wt}(e) \le t} \chi(v \cdot (c + e)) = |C| \, L_t(\operatorname{wt}(v)) . $$

2. Đa thức $L_t$ có bậc $t$, nên nó có nhiều nhất $t$ nghiệm. Với mã $[90, 78, 5]$, các quả cầu bán kính 2 có $1 + 90 + 4005 = 2^{12}$ từ, nên mã này sẽ là mã hoàn hảo. Nhưng $L_2(X) = 2(X^2 - 91X + 2048)$, và $91^2 - 4 \cdot 2048 = 89$ không là số chính phương. Vậy $L_2$ không có nghiệm nguyên, trong khi $C^{\perp}$ có các từ khác không.
:::

::: solution exr:macw-compute
Chương trình của ta (@alg:macw-lp trong gói `weights`) cho các phần nguyên sau.

| $d$ | $n$ | phần nguyên của cận với $n$, $n + 1$, $\dots$ |
|:--|:--|:--|
| 4 | 4 đến 24 | 2, 2, 4, 8, 16, 25, 42, 85, 170, 292, 512, 1024, 2048, 3640, 6553, 13107, 26214, 47662, 87381, 174762, 349525 |
| 6 | 6 đến 24 | 2, 2, 3, 4, 6, 12, 24, 40, 64, 128, 256, 425, 682, 1289, 2373, 4443, 7723, 13775, 24107 |
| 8 | 8 đến 24 | 2, 2, 2, 3, 4, 5, 8, 16, 32, 50, 81, 145, 290, 571, 1024, 2048, 4096 |

Với $d = 4$ và $n \le 9$, chỉ có $n = 9$ khác với @fig:cbd-opening, với 25 thay cho 20. Bảng của Brouwer bắt đầu từ $n = 6$. Ở đó, cận bằng cận trên tốt nhất với $d = 4$ và $n = 6, 7, 8, 14, 15, 16$, với $d = 6$ và $n = 6, 7, 9, 10, 11, 12, 14, 15, 16$, và với $d = 8$ và $n = 8, 9, 10, 12, 14, 15, 16, 22, 23, 24$.
:::

::: hint exr:macw-paper
Với phần 1, $C_T$ là giao của $C$ với không gian gồm mọi từ bằng 0 trên $T$. Dùng $(U \cap V)^{\perp} = U^{\perp} + V^{\perp}$ và số chiều. Với phần 2, lấy tổng $|C_T|$ và $|D_T|$ trên mọi $T$ có $r$ phần tử. Một từ trọng số $i$ thuộc $C_T$ với $\binom{n-i}{r}$ tập $T$. Với phần 3, nhân với $t^r$ rồi lấy tổng theo $r$. Vế trái trở thành $W_C(1 + t, 1)$, và vế phải trở thành $|C^{\perp}|^{-1} W_{C^{\perp}}(q + t, t)$. Đây là đồng nhất thức cho mã $C^{\perp}$ tại $y = 1$.
:::

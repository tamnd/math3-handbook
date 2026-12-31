---
title: Các hàm giữ đúng thứ tự
source: content/A17-matrix-analysis/03-majorization/06-majz-schur-convex.md
source_hash: "81672972"
translator: agent
reviewed_by: ""
---

Theo @thm:majz-hlp, mỗi tổng $\sum_i \varphi(x_i)$ với một hàm lồi $\varphi$ tăng lên theo thứ tự này. Nhiều hàm khác cũng vậy.

::: definition def:majz-schur-convex (Hàm lồi Schur) {lean="none: Mathlib không có tính trội"}
Cho $K \subseteq \mathbb{R}^n$. Một hàm $f : K \to \mathbb{R}$ là **hàm lồi Schur** trên $K$ khi $x, y \in K$ và $x \prec y$ kéo theo $f(x) \le f(y)$. Nó là hàm lõm Schur khi $-f$ là hàm lồi Schur.
:::

Nếu $K$ chứa $Px$ với mỗi $x \in K$ và mỗi ma trận hoán vị $P$, thì một hàm lồi Schur $f$ là đối xứng: $f(Px) = f(x)$, vì $Px \prec x$ và $x \prec Px$. Ví dụ, mỗi $S_k$ là hàm lồi Schur trên $\mathbb{R}^n$ theo định nghĩa. Một hàm lồi Schur không nhất thiết là hàm lồi: $f(x) = -(x_1 + \dots + x_n)^2$ là hằng trên mỗi tập các danh sách có một tổng toàn bộ cố định, nên nó là hàm lồi Schur, nhưng nó là hàm lõm.

## Tiêu chuẩn Schur và Ostrowski

Ta viết $\partial_i f$ cho đạo hàm riêng theo hướng $e_i$.

::: theorem thm:majz-schur-ostrowski (Schur và Ostrowski) {lean="none: Mathlib không có tính trội"}
Cho $J$ là một khoảng mở, và cho $f : J^n \to \mathbb{R}$ khả vi tại mỗi điểm của tập mở $J^n$. Khi đó $f$ là hàm lồi Schur trên $J^n$ khi và chỉ khi

1. $f$ đối xứng, và
2. $(x_i - x_j)\big(\partial_i f(x) - \partial_j f(x)\big) \ge 0$ với mọi $x \in J^n$ và mọi $i, j$.
:::

::: proof
Với $z \in J^n$, $i \ne j$ và số thực $s$, đặt $z(s) = z - se_i + se_j$. Danh sách này giữ nguyên tổng của các phần tử $i$ và $j$. Theo @thm:bder-chain-rule, hàm $g(s) = f(z(s))$ khả vi tại mọi $s$ mà $z(s) \in J^n$, với
$$ g'(s) = \partial_j f(z(s)) - \partial_i f(z(s)) . $$ {#eq:majz-path-derivative}

“Chỉ khi”. Ta đã thấy rằng $f$ đối xứng. Cố định $z$ và $i \ne j$. Biểu thức trong 2 không thay đổi khi ta đổi chỗ $i$ và $j$, nên ta có thể giả sử $z_i \ge z_j$, và trường hợp $z_i = z_j$ là hiển nhiên. Cho $z_i > z_j$. Với $0 < s \le (z_i - z_j)/2$, các phần tử $z_i - s$ và $z_j + s$ nằm giữa $z_j$ và $z_i$, nên $z(s) \in J^n$, và $z(s)$ nhận được từ $z$ bằng một phép biến đổi T. Vậy $z(s) \prec z$ theo @thm:majz-doubly-stochastic, và $g(s) \le g(0)$. Do đó $g'(0) = \lim_{s \to 0^+} (g(s) - g(0))/s \le 0$, nên $\partial_i f(z) \ge \partial_j f(z)$, và 2 đúng.

“Khi”. Cho $x, y \in J^n$ với $x \prec y$. Phần 2 của @lem:majz-transfers cho $x = T_r \cdots T_1 y$. Mỗi danh sách $T_m \cdots T_1 y$ là $Dy$ với một ma trận ngẫu nhiên kép $D$, nên mỗi phần tử của nó là một trung bình của các phần tử của $y$, và danh sách đó nằm trong $J^n$, vì $J$ là một khoảng. Vậy chỉ cần chỉ ra rằng $f(Tz) \le f(z)$ với $z \in J^n$ và một phép biến đổi T $T = tI + (1 - t)P_{ij}$.

Danh sách $Tz$ có các phần tử $tz_i + (1 - t)z_j$ và $(1 - t)z_i + tz_j$ tại các vị trí $i$ và $j$. Với trọng số $1 - t$, ta được cùng hai số đó theo thứ tự ngược lại. Vì $f$ đối xứng, ta có thể giả sử $t \ge 1/2$, và bằng cách đổi tên $i$ và $j$, ta có thể giả sử $z_i \ge z_j$. Đặt $d = (1 - t)(z_i - z_j)$, nên $0 \le d \le (z_i - z_j)/2$ và $Tz = z(d)$. Nếu $d = 0$, không có gì phải chứng minh. Nếu không, với $0 \le s \le d$, danh sách $z(s)$ có các phần tử $z_i - s \ge z_j + s$ trong $J$, và với $0 < s < d$, phần tử thứ nhất lớn hơn hẳn phần tử thứ hai. Theo 2, $\partial_i f(z(s)) \ge \partial_j f(z(s))$ tại đó, nên $g' \le 0$ trên $(0, d)$ theo @eq:majz-path-derivative. Hàm $g$ liên tục trên $[0, d]$, nên @prop:derivative-sign-monotone chỉ ra rằng $g$ giảm, và $f(Tz) = g(d) \le g(0) = f(z)$.
:::

Tính đối xứng là cần thiết. Cho $\psi(u) = u^2$ với $u \ge 0$ và $\psi(u) = 2u^2$ với $u < 0$, và cho $f(x) = \psi(x_1 - x_2)$ trên $\mathbb{R}^2$. Khi đó $\partial_1 f - \partial_2 f = 2\psi'(x_1 - x_2)$, và $u\psi'(u) \ge 0$, nên 2 đúng. Nhưng $(0, 1) \prec (1, 0)$, trong khi $f(0, 1) = 2 > 1 = f(1, 0)$. Các danh sách có phần tử tại một đầu mút của một khoảng đóng cần một lập luận khác, như với entropy.

## Entropy

Entropy của một vectơ xác suất $p$ là $H(p) = -\sum_i p_i \log p_i$, với quy ước $0 \log 0 = 0$. Đặt $\varphi(t) = t \log t$ với $t > 0$ và $\varphi(0) = 0$. Trên $(0, \infty)$, ta có $\varphi''(t) = 1/t > 0$, nên $\varphi$ lồi ở đó theo @prop:convex-second-derivative. Nó cũng lồi trên $[0, \infty)$: với $b > 0$ và $0 < s \le 1$,
$$ \varphi(sb) = sb \log b + sb \log s \le s\varphi(b) = (1 - s)\varphi(0) + s\varphi(b) , $$
vì $\log s \le 0$, và các trường hợp $b = 0$ và $s = 0$ là hiển nhiên. Vậy @cor:majz-convex-interval với $I = [0, \infty)$ chỉ ra rằng $H$ là hàm lõm Schur trên các vectơ xác suất, kể cả trên các vectơ có phần tử bằng không. Cùng với @prop:majz-order, ta được
$$ 0 = H(1, 0, \dots, 0) \le H(p) \le H(1/n, \dots, 1/n) = \log n . $$

@fig:majz-level cho thấy trường hợp $n = 3$.

::: figure fig:majz-level {fig=a17-majz-level width=0.95}
Các vectơ xác suất có độ dài $3$ dưới dạng một tam giác, với các đường mức của entropy $H$. Lục giác tô bóng là tập mọi $p \prec (1/2, 1/3, 1/6)$. Trên lục giác này, $H \ge H(1/2, 1/3, 1/6) \approx 1.011$, và đường mức có màu đi qua các đỉnh của nó.
:::

## Hàm đối xứng sơ cấp

Hàm đối xứng sơ cấp $e_k(x)$ là tổng của các tích $x_{i_1} \cdots x_{i_k}$ trên mọi $i_1 < \dots < i_k$. Trên $[0, \infty)^n$, nó là hàm lõm Schur, và @exr:majz-esym chứng minh điều này bằng @thm:majz-schur-ostrowski. Dấu của các phần tử là quan trọng: $(0, 0, 0) \prec (2, -1, -1)$, nhưng $e_3(0, 0, 0) = 0 < 2 = e_3(2, -1, -1)$.

::: check chk:majz-schur-convex
1. Dùng @thm:majz-schur-ostrowski để chỉ ra rằng $f(x) = x_1^2 + \dots + x_n^2$ là hàm lồi Schur trên $\mathbb{R}^n$.
2. So sánh $H(1/2, 1/4, 1/4)$ với $H(1/2, 1/3, 1/6)$ mà không dùng máy tính.
3. $f(x) = x_1x_2$ có phải là hàm lõm Schur trên $\mathbb{R}^2$ không? Dùng $x_1x_2 = ((x_1 + x_2)^2 - x_1^2 - x_2^2)/2$.
:::

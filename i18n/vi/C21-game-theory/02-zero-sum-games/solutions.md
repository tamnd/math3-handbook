---
title: "Lời giải"
source: content/C21-game-theory/02-zero-sum-games/solutions.md
source_hash: "195b613e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:zsum-opening
1. Hộp $1$; cô tìm thấy hắn với xác suất $1$. Một chiến lược thuần đã bị biết trước thì có thể bị lợi dụng.
2. $\sum_i 1/d_i = 5$, nên giá trị là $\frac15$, và cả hai người chơi dùng $(\frac15, \frac45)$.
:::

::: answer chk:zsum-saddle
1. Các giá trị nhỏ nhất của các hàng là $0$ và $1$, nên $\underline{v} = 1$. Các giá trị lớn nhất của các cột là $3$ và $2$, nên $\overline{v} = 2$.
2. Cả hai giá trị đều là $+\infty$, mà một giá trị phải hữu hạn.
:::

::: answer chk:zsum-minimax
1. Theo @eq:zsum-pure-reply, $x^{\mathsf T} A y$ là một trung bình của các thành phần của $x^{\mathsf T} A$, nên nó ít nhất bằng thành phần nhỏ nhất, và $y = e_j$ đạt được giá trị đó.
2. Các điểm $B y + t e_i$ nằm trong $K$ với mọi $t \ge 0$, và $\langle p, B y \rangle + t p_i > 0$ với mọi $t$ như vậy buộc $p_i \ge 0$.
3. $y = (\frac12, \frac12)$ cho $B y = 0 \le 0$. Trường hợp kia không xảy ra, vì $x^{\mathsf T} B = (x_1 - x_2, x_2 - x_1)$.
:::

::: answer chk:zsum-solving
1. $x^{\mathsf T} A = (0, 0)$ và $A x = 0$, nên $x$, $y = x$ và $w = 0$ thỏa phần 3 của @prop:zsum-equalizer. Vậy giá trị là $0$ và $x$ tối ưu cho cả hai người chơi.
2. Chiến lược tối ưu $x = (\frac12, \frac12)$ cho các cột này $\frac52 > 2$. Theo phần 2 của @prop:zsum-equalizer, một $y$ tối ưu bằng $0$ ở đó.
3. $A^{\mathsf T} = -A$, nên giá trị là $0$ theo @prop:zsum-symmetric.
:::

::: answer chk:zsum-sion
1. Hàm bằng $0$ tại $0$, bằng $1$ trên $(0, 1]$ và bằng $2$ trên $(1, 2]$. Nó nửa liên tục dưới, nhưng không nửa liên tục trên tại $0$ hay tại $1$. Nó không giảm, nên các tập mức trên của nó là các khoảng, và nó tựa lõm.
2. Cho các giá trị lớn nhất, theo @prop:zsum-usc (cả trên các tập $X'$ của phép quy nạp), và ở bước cuối, nơi @prop:cpt-fip cho $x^*$.
:::

::: answer chk:zsum-square
1. Không: $G_{\delta_0}(y) = y^2$ có cận dưới đúng $0 < \frac14$.
2. Ở chỗ chọn $n$ với $\sum_{i \ge n} p_i < \varepsilon$. Trên $\{ 1, \dots, N \}$, chiến lược $p = e_N$ thắng hoặc hòa trước mọi chiến lược.
:::

::: answer chk:zsum-stochastic
1. Với $R = (r(i, j))$, ta có $w^* = \mathrm{val}(R + \delta w^* J) = \mathrm{val}(R) + \delta w^*$ theo @exr:zsum-affine, nên $w^* = \mathrm{val}(R) / (1 - \delta)$.
2. @thm:cmap-banach cần một hằng số nhỏ hơn $1$. Với $\delta = 1$ và một trạng thái, $\Psi w = \mathrm{val}(R) + w$ không có điểm bất động khi $\mathrm{val}(R) \ne 0$.
:::

::: answer chk:zsum-next
1. $i_2$ là Ngửa, phản ứng tốt nhất với Ngửa, và $j_2$ là Sấp. Khi đó $x(2) = (1, 0)$, $y(2) = (\frac12, \frac12)$, và $f_A(2) = 0 - (-1) = 1$.
2. $\min_j x(t)^{\mathsf T} A e_j \le \mathrm{val}(A) \le \max_i e_i^{\mathsf T} A y(t)$.
:::

## Bài tập

::: solution exr:zsum-find-saddle
Các giá trị nhỏ nhất của các hàng là $-1, 0, -2$ và các giá trị lớn nhất của các cột là $4, 0, 3$. Vậy $\underline{v} = \overline{v} = 0$, và chỉ hàng $2$ và cột $2$ đạt được giá trị này. Theo @prop:zsum-saddle, điểm yên ngựa duy nhất là $(2, 2)$, và giá trị là $0$.
:::

::: solution exr:zsum-hide-four
Đặt $c = 1 / \sum_k (1/d_k)$ và $x_i = y_i = c / d_i$. Khi đó $x^{\mathsf T} A = (x_j d_j)_j = c \mathbf 1^{\mathsf T}$ và $A y = c \mathbf 1$, nên giá trị là $c$ theo phần 3 của @prop:zsum-equalizer. Với $d = (1, \frac12, \frac13, \frac14)$, $c = \frac1{10}$ và $x = y = \frac1{10} (1, 2, 3, 4)$.
:::

::: solution exr:zsum-two-by-two
Không phần tử nào là điểm yên ngựa: $a > b$ hoặc $a < c$; $b > a$ hoặc $b < d$; $c > d$ hoặc $c < a$; $d > c$ hoặc $d < b$. Nếu $a > b$, điều thứ hai cho $b < d$, điều thứ tư cho $d > c$, điều thứ ba cho $c < a$, nên $a, d > b, c$. Nếu $a < c$, thì $c > d$, $d < b$ và $b > a$, nên $a, d < b, c$. Trong cả hai trường hợp, $d - c$, $a - b$, $d - b$, $a - c$ và $D$ cùng dấu, nên $x, y \in \Delta_2$. Bây giờ $(x^{\mathsf T} A)_1 = (a (d - c) + c (a - b)) / D = (a d - b c) / D$, và cột kia cũng như $A y$ cho cùng kết quả. Phần 3 của @prop:zsum-equalizer cho giá trị. Trong ví dụ, $D = 7$, $\mathrm{val}(A) = \frac17$, $x = (\frac37, \frac47)$ và $y = (\frac27, \frac57)$.
:::

::: solution exr:zsum-skew
$x^{\mathsf T} A = 0$ cho $x_1 = 3 x_3$ và $x_2 = 2 x_3$, nên $x = (\frac12, \frac13, \frac16)$, và khi đó cũng có $A x = 0$. Giá trị là $0$, và $x$ tối ưu cho cả hai người chơi. Vì $x > 0$, phần 2 của @prop:zsum-equalizer cho $A y = 0$ với mọi $y$ tối ưu. Ma trận có hạng $2$, nên hạt nhân của nó là một đường thẳng, và $y = x$. Điều tương tự đúng với người chơi 1, vì $x^{\mathsf T} A = -(A x)^{\mathsf T}$.
:::

::: solution exr:zsum-degenerate
$x^{\mathsf T} A = (x_1 - x_2, x_2 - x_1, 0)$, và giá trị nhỏ nhất của vectơ này là $-|x_1 - x_2|$. Cột $e_3$ cho $A e_3 = 0$, nên $\overline{v} \le 0$, và $\max_x (-|x_1 - x_2|) = 0$. Vậy giá trị là $0$, và $x$ tối ưu khi và chỉ khi $x_1 = x_2$. Tương tự, $A y = (y_1 - y_2, y_2 - y_1, 0)$ là $\le 0$ khi và chỉ khi $y_1 = y_2$, nên $Y^*$ là cùng đoạn thẳng đó.
:::

::: solution exr:zsum-envelope
Với $x = (t, 1 - t)$, các cột cho $4 t$, $4 - 4 t$ và $1 + t$. Giá trị nhỏ nhất là $4 t$ trên $[0, \frac13]$, $1 + t$ trên $[\frac13, \frac35]$ và $4 - 4 t$ trên $[\frac35, 1]$, với điểm cao nhất tại $t = \frac35$. Vậy $\mathrm{val}(A) = \frac85$ và $x = (\frac35, \frac25)$. Người chơi 2 dùng các cột $2$ và $3$: $2 y_3 = 4 y_2 + y_3$ cho $y = (0, \frac15, \frac45)$, và $A y = \frac85 \mathbf 1$.
:::

::: solution exr:zsum-blotto-four
Các hàng là $(4, 0), (3, 1), (2, 2), (1, 3), (0, 4)$, các cột là $(3, 0), (2, 1), (1, 2), (0, 3)$, và
$$ A = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 \end{pmatrix} . $$
$x = (0, \frac12, 0, \frac12, 0)$ cho $x^{\mathsf T} A = \frac12 \mathbf 1^{\mathsf T}$, và $y = (\frac12, 0, 0, \frac12)$ cho $A y = (\frac12, \frac12, 0, \frac12, \frac12) \le \frac12 \mathbf 1$. Giá trị là $\frac12$.
:::

::: solution exr:zsum-affine
$x^{\mathsf T} (a A + c J) y = a \, x^{\mathsf T} A y + c$. Với $a > 0$, ánh xạ $s \mapsto a s + c$ tăng, nên nó giữ nguyên mọi $\max$, mọi $\min$ và mọi điểm cực đại. Với $a < 0$, nó đổi chỗ chúng: $\mathrm{val}(-A) = -\mathrm{val}(A^{\mathsf T})$, và nói chung số này không bằng $-\mathrm{val}(A)$. Với $A = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$, $\mathrm{val}(A) = 1$ và $\mathrm{val}(-A) = 0$.
:::

::: solution exr:zsum-statistics
Các quy tắc "luôn đoán $0$", "luôn đoán $1$", "$d(X) = X$" và "$d(X) = 1 - X$" có các rủi ro $(0, 1)$, $(1, 0)$, $(\frac14, \frac14)$ và $(\frac34, \frac34)$ tại $\theta = 0, 1$. Với một tiên nghiệm $\pi = P(\theta = 1)$, rủi ro Bayes nhỏ nhất là $\min(\pi, 1 - \pi, \frac14)$, và giá trị lớn nhất của nó là $\frac14$, đạt khi $\frac14 \le \pi \le \frac34$. Quy tắc $d(X) = X$ có rủi ro $\frac14$ tại cả hai giá trị của $\theta$, nên giá trị của trò chơi là $\frac14$. Nếu một hỗn hợp $q$ của bốn quy tắc có cả hai rủi ro không quá $\frac14$, tổng của hai rủi ro cho $1 - \frac12 q_3 + \frac12 q_4 \le \frac12$, nên $q_3 = 1$. Quy tắc minimax là $d(X) = X$, và các tiên nghiệm bất lợi nhất là các $\pi \in [\frac14, \frac34]$.
:::

::: solution exr:zsum-concave-convex
Một hàm lõm là tựa lõm và một hàm lồi là tựa lồi. @thm:zsum-sion cho $x^*$ với $\inf_y u(x^*, y) = v$. Cùng định lý đó cho trò chơi $(Y, X, -u(x, y))$, với $Y$ compact, cho $y^*$ với $\sup_x u(x, y^*) = v$. Theo @prop:zsum-saddle, $(x^*, y^*)$ là một điểm yên ngựa. Hàm $(x - y)^2$ của @ex:zsum-square-distance lồi theo $y$, và nó không có điểm yên ngựa, vì các giá trị thuần của nó là $0$ và $\frac14$.
:::

::: solution exr:zsum-fp-rps
Với `FictitiousPlay` của `examples/C21/zerosum` và các hàng theo thứ tự búa, bao, kéo, khoảng cách tại $t = 10^5$ là $211/50000 \approx 0.0042$. Một đường thẳng khớp với $60$ điểm rải đều trên thang logarit từ $t = 10^2$ đến $10^5$ có hệ số góc $-0.50$. Vậy ở đây khoảng cách giảm như $t^{-1/2}$, đúng tốc độ trong phỏng đoán của Karlin, và nhanh hơn nhiều so với cận $t^{-1/4}$ từ chứng minh của Robinson với $m = n = 3$.
:::

::: solution exr:zsum-lean-inequality
Mỗi $\min_j A_{ij}$ không quá $A_{ij}$, và số này không quá $\max_{i'} A_{i'j}$.
```lean
import Mathlib

theorem minimax_ineq {m n : ℕ} (A : Fin (m + 1) → Fin (n + 1) → ℝ) :
    (Finset.univ.sup' Finset.univ_nonempty fun i =>
        Finset.univ.inf' Finset.univ_nonempty fun j => A i j) ≤
      Finset.univ.inf' Finset.univ_nonempty fun j =>
        Finset.univ.sup' Finset.univ_nonempty fun i => A i j := by
  apply Finset.sup'_le
  intro i _
  apply Finset.le_inf'
  intro j _
  exact (Finset.inf'_le _ (Finset.mem_univ j)).trans
    (Finset.le_sup' (fun i => A i j) (Finset.mem_univ i))
```
:::

::: solution exr:zsum-abs-square
Giá trị là $\frac12$. Phân phối $\mu = \frac12 (\delta_0 + \delta_1)$ cho $G_\mu(y) = \frac12 y + \frac12 (1 - y) = \frac12$, và $y = \frac12$ cho $|x - \frac12| \le \frac12$. Cả hai đều tối ưu theo @eq:zsum-square-reply. Không phân phối nào khác của người chơi 1 là tối ưu: $\int |x - \frac12| \, d\mu \ge \frac12$ buộc $\mu$ nằm trên $\{0, 1\}$, và khi đó $G_\mu(0) \ge \frac12$ và $G_\mu(1) \ge \frac12$ buộc các khối lượng bằng $\frac12$. Một phân phối $\nu$ của người chơi 2 với trung bình $m$ là tối ưu khi và chỉ khi $m = \frac12$. Hàm $x \mapsto \int |x - y| \, d\nu(y)$ lồi, nên giá trị lớn nhất của nó trên $[0, 1]$ là số lớn hơn trong hai giá trị của nó: $m$ tại $0$ và $1 - m$ tại $1$.
:::

::: solution exr:zsum-wald-finite
$u(n, j) \ge 0 \ge u(i, n)$ với mọi $i, j$, nên $(n, n)$ là một điểm yên ngựa với giá trị $u(n, n) = 0$. Trong trò chơi thứ hai, các chiến lược chỉ lập thành một phần của $[0, 1]$, và lợi ích không có thác triển liên tục lên $[0, 1]^2$: gần $(1, 1)$, nó nhận các giá trị $1$ và $-1$.
:::

::: solution exr:zsum-continuity
$|\mathrm{val}(A) - \mathrm{val}(B)| \le \lVert A - B \rVert$, nên $\mathrm{val}$ là $1$-Lipschitz. Với $\varepsilon > 0$, $x^{\mathsf T} A_\varepsilon = (\varepsilon x_1, 0)$ có giá trị nhỏ nhất $0 = \mathrm{val}(A_\varepsilon)$ với mọi $x$, nên $X^* = \Delta_2$. Với $\varepsilon < 0$, giá trị nhỏ nhất là $\varepsilon x_1$, nên $X^* = \{ (0, 1) \}$. Tại $\varepsilon = 0$, $X^* = \Delta_2$, và điểm $(1, 0)$ của nó ở xa mọi $X^*(A_\varepsilon)$ với $\varepsilon < 0$.
:::

::: solution exr:zsum-fictitious-limits
Cho $(x(t_k), y(t_k)) \to (\bar x, \bar y)$. Ánh xạ $x \mapsto \min_j x^{\mathsf T} A e_j$ liên tục, nên theo @prop:zsum-robinson, $\min_j \bar x^{\mathsf T} A e_j = \lim_k \min_j x(t_k)^{\mathsf T} A e_j = \mathrm{val}(A)$. Vậy $\bar x$ là tối ưu, theo @eq:zsum-pure-reply. Tương tự, $\bar y$ là tối ưu, và @thm:zsum-minimax cho điểm yên ngựa.
:::

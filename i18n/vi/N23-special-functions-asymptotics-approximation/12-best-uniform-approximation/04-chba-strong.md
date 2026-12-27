---
title: "Tính duy nhất mạnh"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/04-chba-strong.md
source_hash: "5ac5e4d3"
translator: agent
reviewed_by: ""
---

## Sai số tăng nhanh đến đâu

Tính duy nhất nói rằng mỗi $q \ne p$ trong $V$ kém hơn xấp xỉ tốt nhất $p$. Kém hơn bao nhiêu? Trong một không gian Euclid, bình phương của khoảng cách tăng như $|p - q|^2$, nên ở gần điểm tốt nhất, bản thân khoảng cách tăng chậm. Đối với chuẩn max và các không gian Haar, khoảng cách tăng ngay lập tức, ít nhất là như một bội của $\lVert p - q \rVert$. Tính chất này được gọi là **tính duy nhất mạnh** (strong uniqueness).

::: theorem thm:chba-strong (Tính duy nhất mạnh) {lean="none: Mathlib không có định lý nào về xấp xỉ đều tốt nhất; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $V \subseteq C(K)$ là một không gian Haar, cho $f \in C(K)$, và cho $p$ là xấp xỉ tốt nhất của $f$ trong $V$. Khi đó có một số $\gamma > 0$, phụ thuộc $f$, với
$$ \lVert f - q \rVert \ge \lVert f - p \rVert + \gamma \, \lVert p - q \rVert \qquad \text{với mọi } q \in V . $$ {#eq:chba-strong}
:::

::: proof
Nếu $f \in V$ thì $p = f$, và ta có thể lấy $\gamma = 1$. Xét $f \notin V$, đặt $e = f - p$ và $d = \lVert e \rVert$, và gọi $n$ là số chiều của $V$. Theo @prop:chba-certificate có $n + 1$ điểm $x_i$ với $|e(x_i)| = d$ và các số $\lambda_i > 0$ sao cho, với $\sigma_i = \operatorname{sgn} e(x_i)$,
$$ \sum_{i=0}^n \lambda_i \, \sigma_i \, v(x_i) = 0 \qquad \text{với mọi } v \in V . $$
Đặt $M(v) = \max_i \sigma_i v(x_i)$ với $v \in V$. Nếu $M(v) \le 0$, thì mọi số hạng của tổng đều không vượt quá 0, nên tất cả đều bằng 0. Khi đó $v$ có $n + 1$ không điểm, và $v = 0$. Vậy $M(v) > 0$ với $v \ne 0$. Hàm $M$ liên tục, và mặt cầu đơn vị $\{ v \in V : \lVert v \rVert = 1 \}$ compact (@cor:nsp-finite-dim). Gọi $\gamma > 0$ là giá trị nhỏ nhất của $M$ trên mặt cầu này. Vì $M(tv) = t M(v)$ với $t \ge 0$, ta có $M(v) \ge \gamma \lVert v \rVert$ với mọi $v \in V$. Với $q \in V$ và mỗi $i$,
$$ \lVert f - q \rVert \ge \sigma_i \, (f - q)(x_i) = \sigma_i \, e(x_i) + \sigma_i \, (p - q)(x_i) = d + \sigma_i \, (p - q)(x_i) . $$
Ta lấy vế phải lớn nhất. Vế này là $d + M(p - q) \ge d + \gamma \lVert p - q \rVert$.
:::

::: example ex:chba-gamma (Số $\gamma$ cho $x^2$ và các đường thẳng)
Trên $[-1, 1]$, đường thẳng tốt nhất cho $x^2$ là $p = \frac12$, với sai số $x^2 - \frac12$ và bộ điểm luân phiên $-1$, $0$, $1$. Với $v = \alpha + \beta x$ ta có $\lVert v \rVert = |\alpha| + |\beta|$ và
$$ M(v) = \max(\alpha - \beta, \; -\alpha, \; \alpha + \beta) = \max( \alpha + |\beta|, \; -\alpha ) . $$
Cho $\lVert v \rVert = 1$. Nếu $\alpha \ge 0$ thì $M(v) = 1$. Nếu $\alpha < 0$ thì $M(v) = \max(1 - 2|\alpha|, |\alpha|)$. Số này nhỏ nhất khi $|\alpha| = \frac13$. Vậy $\gamma = \frac13$. Không số nào lớn hơn dùng được. Thật vậy, với $q = p - tv$, trong đó $v = -\frac13 + \frac23 x$ và $t > 0$ nhỏ, sai số là $x^2 - \frac12 + tv$. Giá trị lớn nhất của sai số này đạt tại $x = 1$, và bằng $\frac12 + \frac t3$. Giá trị nhỏ nhất là $-\frac12 - \frac t3 - \frac{t^2}{9}$. Vậy $\lVert f - q \rVert = \frac12 + \frac t3 + \frac{t^2}{9}$, và thương $\frac{\lVert f - q \rVert - \lVert f - p \rVert}{\lVert p - q \rVert}$ tiến tới $\frac13$ khi $t \to 0$.
:::

## Xấp xỉ tốt nhất xem như một hàm của $f$

Đối với một không gian Haar $V$, gọi $Pf$ là xấp xỉ tốt nhất của $f$. Ánh xạ $P \colon C(K) \to V$ hoàn toàn xác định theo @thm:chba-haar.

::: corollary cor:chba-freud (Xấp xỉ tốt nhất phụ thuộc liên tục vào hàm) {lean="none: Mathlib không có định lý nào về xấp xỉ đều tốt nhất; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $V$ là một không gian Haar và $f \in C(K)$, và cho $\gamma$ là một số như trong @thm:chba-strong đối với hàm $f$ này. Khi đó
$$ \lVert Pf - Pg \rVert \le \frac{2}{\gamma} \, \lVert f - g \rVert \qquad \text{với mọi } g \in C(K) . $$
:::

::: proof
Ta dùng @eq:chba-strong cho $q = Pg$, rồi dùng việc $Pg$ cách $g$ không xa hơn $Pf$:
$$ \begin{aligned} \gamma \, \lVert Pf - Pg \rVert &\le \lVert f - Pg \rVert - \lVert f - Pf \rVert \le \lVert f - g \rVert + \lVert g - Pg \rVert - \lVert f - Pf \rVert \\ &\le \lVert f - g \rVert + \lVert g - Pf \rVert - \lVert f - Pf \rVert \le 2 \, \lVert f - g \rVert . \end{aligned} $$
:::

Vậy một sai số nhỏ trong các giá trị của $f$, chẳng hạn do làm tròn, chỉ làm xấp xỉ tốt nhất thay đổi một ít. Hằng số này phụ thuộc $f$ chứ không phụ thuộc $g$.

::: pitfall pit:chba-nonlinear (Ánh xạ $P$ không tuyến tính)
Đối với một tổng $f + g$, xấp xỉ tốt nhất nói chung không phải là $Pf + Pg$. Hãy lấy các hằng số trên $[-1, 1]$, khi đó $Pf = \frac12(\max f + \min f)$. Với $f = x$ và $g = x^2$ ta có $Pf = 0$ và $Pg = \frac12$. Hàm $x + x^2$ có giá trị lớn nhất là 2 và giá trị nhỏ nhất là $-\frac14$, nên $P(f + g) = \frac78$. Vẫn còn một quy tắc: $P(af + v) = a \, Pf + v$ với $a \in \mathbb{R}$ và $v \in V$.
:::

::: check chk:chba-strong
1. Chỉ ra rằng không có $\gamma > 1$ nào thỏa mãn @eq:chba-strong với mọi $q \in V$, nếu $V \ne \{0\}$.
2. Cho $V$ là không gian các bội của $x$ trên $[0, 1]$ và $f = 1$, như trong @ex:chba-many. Có $\gamma > 0$ nào cho xấp xỉ tốt nhất $p = x$ không?
:::

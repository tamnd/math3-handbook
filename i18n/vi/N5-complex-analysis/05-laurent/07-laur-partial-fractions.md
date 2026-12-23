---
title: Phân thức đơn giản
source: content/N5-complex-analysis/05-laurent/07-laur-partial-fractions.md
source_hash: "2ab1b103"
translator: agent
reviewed_by: ""
---

N1 đã lấy tích phân các hàm hữu tỉ bằng phân thức đơn giản (@thm:partial-fractions). Chứng minh của @thm:laur-rational cho dạng phức của định lý đó, và nó cũng cho biết cách tìm các hệ số.

## Phép phân tích

::: corollary cor:laur-partial-fractions (Phân thức đơn giản) {lean="none: Mathlib has only the algebraic form for coprime factors; the step to the principal parts at the zeros is long"}
Cho $P$ và $Q$ là các đa thức không có không điểm chung, với $Q$ khác hằng. Cho $a_1, \dots, a_k$ là các không điểm phân biệt của $Q$, với các cấp $m_1, \dots, m_k$. Khi đó có một đa thức $S$ và các số $A_{jn}$ với
$$ \frac{P(z)}{Q(z)} = S(z) + \sum_{j = 1}^{k} \sum_{n = 1}^{m_j} \frac{A_{jn}}{(z - a_j)^n} . $$ {#eq:laur-partial-fractions}
Ở đây $S$ là thương trong phép chia $P$ cho $Q$, và $\sum_n A_{jn} (z - a_j)^{-n}$ là phần chính của $P/Q$ tại $a_j$. Phép phân tích là duy nhất.
:::

::: proof
Cho $f = P/Q$. Vì $P(a_j) \ne 0$, @eq:laur-quotient chứng tỏ rằng $f$ có một cực điểm cấp $m_j$ tại $a_j$. Vậy $f$ phân hình trên $\hat{\mathbb{C}}$, và @thm:laur-rational cho $f = c + P_\infty + \sum_j P_j$, với các phần chính $P_j$ có dạng đã nêu. Chia có dư, $P = SQ + T$ với $\deg T < \deg Q$. Khi đó
$$ c + P_\infty(z) - S(z) = \frac{T(z)}{Q(z)} - \sum_j P_j(z) . $$
Vế trái là một đa thức, và vế phải dần tới $0$ khi $z \to \infty$. Vậy cả hai vế đều bằng $0$, và $c + P_\infty = S$. Tính duy nhất đúng vì các phần chính và $S$ được xác định bởi $f$, theo @prop:laur-uniqueness.
:::

## Tìm các hệ số

Cho $a$ là một cực điểm cấp $m$ của $f$, và đặt $g(z) = (z - a)^m f(z)$, chỉnh hình gần $a$ theo @thm:laur-pole-order. Các hệ số Taylor của $g$ là các hệ số Laurent của $f$ dịch đi $m$. Vậy
$$ A_n = c_{-n} = \frac{g^{(m - n)}(a)}{(m - n)!} \qquad (1 \le n \le m) . $$ {#eq:laur-pf-coefficients}
Với một cực điểm đơn điều này là $A_1 = g(a) = P(a)/Q'(a)$, theo @eq:laur-simple-pole.

::: example ex:laur-partial-fractions (Một cực điểm kép)
Cho $f(z) = \frac{1}{(z - 1)^2 (z + 1)}$. Tại $-1$ cực điểm là đơn, và $A = 1/(-2)^2 = \frac14$. Tại $1$ cực điểm là kép, và $g(z) = 1/(z + 1)$ cho $g(1) = \frac12$ và $g'(1) = -\frac14$. Vậy
$$ \frac{1}{(z - 1)^2 (z + 1)} = \frac{1/4}{z + 1} - \frac{1/4}{z - 1} + \frac{1/2}{(z - 1)^2} . $$
Tại $z = 0$ cả hai vế đều bằng $1$.
:::

@fig:laur-partial-fractions cho thấy hàm của @ex:laur-partial-fractions và hai phần chính của nó trên đường thẳng thực. Gần mỗi cực điểm, hàm và phần chính của nó tại đó có cùng đồ thị, sai khác một lượng bị chặn.

::: figure fig:laur-partial-fractions {fig=n5-laur-partial-fractions width=0.6}
Hàm $f(x) = 1/((x - 1)^2 (x + 1))$ (nét liền) trên $-3 \le x \le 3$, phần chính $\frac{1}{4(x + 1)}$ của nó tại $-1$ (nét đứt) và phần chính $-\frac{1}{4(x - 1)} + \frac{1}{2(x - 1)^2}$ của nó tại $1$ (nét chấm). Hàm là tổng của hai phần chính, và phần đa thức $S$ bằng $0$.
:::

::: example ex:laur-roots-of-unity (Cực điểm tại các căn của đơn vị)
Cho $n \ge 1$ và $\omega = e^{2\pi i/n}$. Hàm $1/(z^n - 1)$ có các cực điểm đơn tại các điểm $\omega^k$, $0 \le k < n$. Theo @eq:laur-simple-pole hệ số tại $\omega^k$ là $1/(n \omega^{k(n - 1)}) = \omega^k/n$, vì $\omega^{kn} = 1$. Vậy
$$ \frac{1}{z^n - 1} = \frac{1}{n} \sum_{k = 0}^{n - 1} \frac{\omega^k}{z - \omega^k} . $$
:::

## Hệ số thực

Cho $P$ và $Q$ có hệ số thực. Khi đó $\overline{f(\bar z)} = f(z)$, nên các cực điểm không thực đi theo cặp $a$ và $\bar a$, và phần chính tại $\bar a$ là liên hợp của phần chính tại $a$. Với một cực điểm đơn $a$ có hệ số $A$, cặp số hạng cho
$$ \frac{A}{z - a} + \frac{\bar A}{z - \bar a} = \frac{2 \operatorname{Re}(A) \, z - 2 \operatorname{Re}(A \bar a)}{z^2 - 2 \operatorname{Re}(a) \, z + |a|^2} . $$
Với $x$ thực đây là một số hạng $(Bx + C)/(x^2 + px + q)$ của @eq:tech-partial-fractions, với một tam thức bậc hai bất khả quy. Chẳng hạn, $1/(x^2 + 1) = \frac{-i/2}{x - i} + \frac{i/2}{x + i}$, và cặp này cộng lại lại thành $1/(x^2 + 1)$. Dạng phức không cần nhân tử bậc hai, và các hệ số của nó đến từ @eq:laur-pf-coefficients mà không cần giải hệ tuyến tính.

::: check chk:laur-partial-fractions
1. Viết $\frac{z^3}{z^2 - 1}$ dưới dạng một đa thức cộng các phần chính.
2. Tìm phân thức đơn giản của $\frac{1}{z^2 (z - 2)}$.
3. Từ @ex:laur-roots-of-unity, chứng tỏ rằng $\sum_{k=0}^{n-1} \omega^k = 0$ với $n \ge 2$, bằng cách so sánh hành vi của hai vế khi $z \to \infty$.
:::

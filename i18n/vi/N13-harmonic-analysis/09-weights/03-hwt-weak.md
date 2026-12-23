---
title: "Cận yếu"
source: content/N13-harmonic-analysis/09-weights/03-hwt-weak.md
source_hash: "f5deaa55"
translator: agent
reviewed_by: ""
---

Theo @eq:hwt-necessary điều kiện $A_p$ là cần cho cận @eq:hwt-question. Ta chứng minh rằng nó tương đương với cận kiểu yếu. Mọi chứng minh sau này dùng điều kiện ở dạng sau.

::: proposition prop:hwt-means (Trung bình và trung bình có trọng) {lean="none: it is Hölder's inequality for the pair of a weight and its dual"}
Cho $1 \le p < \infty$ và $w \in A_p$. Với mỗi hình lập phương $Q$ và mỗi hàm đo được $f \ge 0$
$$ (f_Q)^p \le \frac{[w]_{A_p}}{w(Q)} \int_Q f^p \, w \, dx . $$ {#eq:hwt-mean}
Nói riêng với mỗi tập đo được $E \subseteq Q$
$$ \Big( \frac{|E|}{|Q|} \Big)^p \le [w]_{A_p} \, \frac{w(E)}{w(Q)} . $$ {#eq:hwt-share}
:::

::: proof
Cho $p > 1$. Bất đẳng thức Hölder cho $f = f w^{1/p} \cdot w^{-1/p}$ cho, với $w^{-p'/p} = v$,
$$ (f_Q)^p \le \frac{1}{|Q|^p} \int_Q f^p \, w \, dx \cdot \Big( \int_Q v \, dx \Big)^{p - 1} = \frac{(v_Q)^{p-1}}{|Q|} \int_Q f^p \, w \, dx . $$
Vì $(v_Q)^{p-1} \le \frac{[w]_{A_p}}{w_Q}$ và $w_Q |Q| = w(Q)$, đây là @eq:hwt-mean. Với $p = 1$ ta có $1 \le \frac{[w]_{A_1}}{w_Q} w$ hầu khắp nơi trên $Q$ theo @eq:hwt-a1. Nhân với $f$ rồi lấy tích phân. Với $f = 1_E$ ta được @eq:hwt-share.
:::

Vậy một hàm trong $L^p(w)$ khả tích địa phương nếu $w \in A_p$. Theo @eq:hwt-share độ đo có trọng của một tập không thể nhỏ nếu tỉ phần của nó trong hình lập phương không nhỏ.

::: theorem thm:hwt-weak (Cận yếu với một hàm trọng) {lean="none: new; Mathlib has no weighted bound of a maximal function"}
Cho $w$ là một hàm trọng và $1 \le p < \infty$. Các điều sau tương đương.

1. $w \in A_p$.
2. Có một hằng số $C$ sao cho với mọi hàm đo được $f$ và mọi $\alpha > 0$
$$ w(\{Mf > \alpha\}) \le \frac{C}{\alpha^p} \int |f|^p \, w \, dx . $$ {#eq:hwt-weak}

Nếu 1 đúng, ta có thể lấy $C = N_n \, (2^n / \omega_n)^p \, [w]_{A_p}$ với số $N_n$ của @thm:hmx-radon. Nếu 2 đúng, thì $[w]_{A_p} \le (\omega_n n^{n/2})^p \, C$.
:::

Theo chiều từ 1 sang 2, tại mỗi điểm ta so sánh $M$ với hàm cực đại $M_\mu$ của độ đo $d\mu = w \, dx$. Hàm này có một cận yếu với mỗi độ đo Radon, với một hằng số chung.

::: proof
*Từ 1 sang 2.* Ta có thể giả sử tích phân ở vế phải hữu hạn. Cho $\mu = w \, dx$. Cho $B$ là một hình cầu có tâm $x$, và cho $Q$ là hình lập phương có tâm $x$ và có cạnh bằng đường kính của $B$. Khi đó $B \subset Q$ và $|Q| = \frac{2^n}{\omega_n} |B|$. Ta dùng @eq:hwt-mean cho hàm $|f| 1_B$, và $\mu(B) \le \mu(Q)$:
$$ \Big( \frac{1}{|B|} \int_B |f| \, dy \Big)^p = \Big( \frac{2^n}{\omega_n} \Big)^p \big( (|f| 1_B)_Q \big)^p \le \Big( \frac{2^n}{\omega_n} \Big)^p \frac{[w]_{A_p}}{\mu(B)} \int_B |f|^p \, d\mu . $$
Lấy cận trên đúng theo mọi hình cầu $B$ có tâm $x$, tại mỗi điểm ta được
$$ (Mf)^p \le \Big( \frac{2^n}{\omega_n} \Big)^p [w]_{A_p} \, M_\mu(|f|^p) . $$ {#eq:hwt-pointwise}
Ở đây $M_\mu$ là hàm cực đại có tâm của độ đo Radon $\mu$, và $|f|^p \in L^1(\mu)$. Vậy phần 2 của @thm:hmx-radon chặn $\mu\{Mf > \alpha\}$ bởi $N_n (2^n/\omega_n)^p [w]_{A_p} \, \alpha^{-p} \int |f|^p \, d\mu$.

*Từ 2 sang 1, $p > 1$.* Cho $Q$ là một hình lập phương và $\varepsilon > 0$. Lấy $f = (w + \varepsilon)^{1 - p'} 1_Q$. Đây là hàm của Mục 9.1, nhưng bây giờ nó bị chặn, nên $0 < f_Q < \infty$. Vì $p(1 - p') = -p'$, ta có $f^p w \le (w + \varepsilon)^{1 - p'} = f$ trên $Q$. Đặt $c = (\omega_n n^{n/2})^{-1}$ và cho $0 < \alpha < c f_Q$. Theo @eq:hwt-lower, $Mf > \alpha$ trên $Q$. Vậy @eq:hwt-weak cho $\alpha^p \, w(Q) \le C \, |Q| \, f_Q$. Ta cho $\alpha \to c f_Q$, chia cho $|Q| f_Q$ và được $w_Q (f_Q)^{p-1} \le c^{-p} C$. Khi $\varepsilon \to 0$ các hàm $f$ tăng tới $v 1_Q$. Theo định lý hội tụ đơn điệu $w_Q (v_Q)^{p-1} \le c^{-p} C$.

*Từ 2 sang 1, $p = 1$.* Gọi $m$ là cận dưới cốt yếu của $w$ trên $Q$, cho $\varepsilon > 0$, và cho $E = \{x \in Q : w(x) < m + \varepsilon\}$. Khi đó $|E| > 0$. Với $f = 1_E$ và $\alpha < c \frac{|E|}{|Q|}$, cũng như trên ta được $c \, \frac{|E|}{|Q|} \, w(Q) \le C \, w(E) \le C (m + \varepsilon) |E|$. Vậy $w_Q \le \frac Cc (m + \varepsilon)$, và $\varepsilon \to 0$ cho @eq:hwt-a1 với $\frac Cc$.
:::

Với $p = 1$ có một chứng minh thứ hai. Theo @thm:hmx-weighted, $w(\{Mf > \alpha\}) \le \frac C\alpha \int |f| \, Mw \, dx$ với mỗi hàm trọng, và $Mw \le C w$ với $w \in A_1$.

Cho $w \in A_p$. Từ cận yếu và $\lVert Mf \rVert_\infty \le \lVert f \rVert_\infty$, nhờ @thm:hip-marcinkiewicz ta suy ra $M$ bị chặn trên $L^q(w)$ với mỗi $q > p$, nhưng chưa được với $q = p$. Muốn vậy ta cần $w$ cũng thuộc $A_q$ với một $q < p$ nào đó.

::: check chk:hwt-weak
1. Cho $w \in A_2$ với $[w]_{A_2} = 4$, và cho $E$ là một nửa của một hình lập phương $Q$. Tập $E$ có ít nhất tỉ phần nào của $w(Q)$?
2. Vì sao chứng minh dùng $M_\mu$ với các hình cầu có tâm, chứ không dùng hàm cực đại của $\mu$ trên mọi hình cầu chứa $x$?
3. Cho $w = |x|$ trên đường thẳng. Với những $p$ nào cận yếu @eq:hwt-weak đúng?
:::

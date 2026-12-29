---
title: "Vật thể có bề rộng không đổi"
source: content/G26-convex-geometry/02-convex-bodies/08-cbod-width.md
source_hash: "b33baa6c"
translator: agent
reviewed_by: ""
---

Tam giác Reuleaux của @sec:cbod-opening có bề rộng $1$ theo mọi hướng.

::: definition def:cbod-constant-width (Vật thể có bề rộng không đổi) {lean="none: Mathlib không có bề rộng của vật thể lồi"}
Cho $w > 0$. Một vật thể lồi $K \subseteq \mathbb{R}^n$ là một **vật thể có bề rộng không đổi** $w$ nếu $w_K(u) = w$ với mọi $u \in S^{n-1}$.
:::

Theo @prop:cbod-support-rules, $h_{K - K}(u) = h_K(u) + h_K(-u) = w_K(u)$. Vậy $K$ có bề rộng không đổi $w$ khi và chỉ khi $h_{K - K} = h_{wB}$, tức là $K - K = wB$ theo @thm:cbod-support.

Bề rộng kiểm soát đường kính. Cho $x \ne y$ nằm trong $K$ và $u = (x - y)/|x - y|$. Khi đó $|x - y| = \langle x - y, u \rangle \le h_K(u) + h_K(-u) = w_K(u)$. Ngược lại, $w_K(u) = \langle x - y, u \rangle \le |x - y|$ với $x \in F(K, u)$ và $y \in F(K, -u)$. Vậy
$$ \operatorname{diam} K = \max_{u \in S^{n-1}} w_K(u) , $$ {#eq:cbod-diameter}
và một vật thể có bề rộng không đổi $w$ có đường kính $w$.

## Chu vi

::: definition def:cbod-perimeter (Chu vi) {lean="none: Mathlib không có chu vi của một tập lồi"}
Một đa giác lồi $P$ là bao lồi của một tập hữu hạn $V \subseteq \mathbb{R}^2$. Với một vectơ đơn vị $u$, mặt $F(P, u)$ là bao lồi của các điểm của $V$ nằm trong nó. Mặt này nằm trên đường thẳng $\langle x, u \rangle = h_P(u)$, nên nó là một điểm hoặc một đoạn thẳng. Nó chỉ là một đoạn thẳng khi có hai điểm khác nhau $x, y \in V$ sao cho $u$ trực giao với $x - y$, nên điều này chỉ xảy ra với hữu hạn $u$. Chu vi $\operatorname{per}(P)$ là tổng các độ dài của $F(P, u)$ trên hữu hạn $u$ này. Chu vi của một vật thể lồi $K \subseteq \mathbb{R}^2$ là cận trên đúng của $\operatorname{per}(P)$ trên mọi đa giác lồi $P \subseteq K$.
:::

Vậy chu vi là tổng các độ dài của các cạnh, và một điểm có chu vi $0$. Một đoạn thẳng dài $l$ có chu vi $2l$, vì nó là mặt của chính nó với hai vectơ đơn vị $u$ và $-u$.

::: proposition prop:cbod-perimeter (Chu vi tính từ hàm tựa) {lean="none: Mathlib không có chu vi của một tập lồi"}
Với mỗi vật thể lồi $K \subseteq \mathbb{R}^2$,
$$ \operatorname{per}(K) = \int_0^{2\pi} h_K(\theta) \, d\theta = \pi \, w(K) . $$ {#eq:cbod-perimeter}
:::

::: proof
*Bước 1: các đa giác.* Viết $u(\theta) = (\cos\theta, \sin\theta)$ và $u^\perp(\theta) = (-\sin\theta, \cos\theta)$, để $\frac{d}{d\theta} u = u^\perp$ và $\frac{d}{d\theta} u^\perp = -u$. Cho $P = \operatorname{conv} V$ với $V$ hữu hạn. Nếu $P$ là một điểm, thì $h_P(\theta) = \langle v, u(\theta) \rangle$ với điểm $v$ đó, và cả hai vế bằng $0$. Bây giờ cho $P$ có nhiều hơn một điểm. Gọi $\theta_1 < \dots < \theta_m$ là các góc trong $[0, 2\pi)$ mà tại đó $F(P, u(\theta))$ là một đoạn thẳng, và gọi $l_i > 0$ là độ dài của đoạn thẳng này tại $\theta_i$. Ta dùng các chỉ số theo modulo $m$, và đặt $\theta_0 = \theta_m - 2\pi$, để $u^\perp(\theta_0) = u^\perp(\theta_m)$.

Trên một cung mở không chứa góc nào như vậy, $F(P, u(\theta))$ là một điểm $v(\theta)$ của $V$. Tập các góc có $v(\theta) = v$ là tập mở, vì bất đẳng thức $\langle v, u(\theta) \rangle > \langle x, u(\theta) \rangle$ với hữu hạn điểm khác $x \in V$ vẫn đúng ở gần $\theta$. Cung này liên thông, nên $v(\theta)$ không đổi trên nó. Nói riêng, $m \ge 1$: nếu $v(\theta) = v$ không đổi với mọi $\theta$, thì $\langle x - v, u \rangle \le 0$ với mọi $u$ và mọi $x \in P$, nên $P = \{v\}$. Gọi $v_i$ là điểm ứng với cung từ $\theta_{i-1}$ đến $\theta_i$.

Tại $\theta_i$, mặt là một đoạn thẳng $[a, b]$ với $b - a = l_i u^\perp(\theta_i)$. Các điểm của $V$ nằm ngoài đoạn thẳng này có tích vô hướng với $u(\theta_i)$ nhỏ hơn, nên điều này cũng đúng với $u(\theta)$ khi $\theta$ gần $\theta_i$. Đạo hàm của $\langle x, u(\theta) \rangle$ tại $\theta_i$ là $\langle x, u^\perp(\theta_i) \rangle$, và trên đoạn thẳng, nó lớn nhất tại $b$ và nhỏ nhất tại $a$. Vậy $v_{i+1} = b$ và $v_i = a$, tức là $v_{i+1} - v_i = l_i u^\perp(\theta_i)$. Với $m = 1$, điều này sẽ cho $l_1 = 0$, nên $m \ge 2$. Vì $h_P(\theta) = \langle v_i, u(\theta) \rangle$ giữa $\theta_{i-1}$ và $\theta_i$,
$$ \int_0^{2\pi} h_P \, d\theta = \sum_{i=1}^m \langle v_i, u^\perp(\theta_{i-1}) - u^\perp(\theta_i) \rangle = \sum_{i=1}^m \langle v_{i+1} - v_i, u^\perp(\theta_i) \rangle = \sum_{i=1}^m l_i = \operatorname{per}(P) . $$
Ở bước giữa, số hạng chứa $u^\perp(\theta_i)$ đến từ các chỉ số $i$ và $i + 1$.

*Bước 2: giới hạn.* Nếu $P \subseteq Q$ là các đa giác lồi, thì $h_P \le h_Q$ theo @prop:cbod-support-rules, nên $\operatorname{per}(P) \le \operatorname{per}(Q)$ theo Bước 1. Vậy hai định nghĩa chu vi của một đa giác cho cùng một giá trị, và $\operatorname{per}(K) \le \int_0^{2\pi} h_K \, d\theta$ với mỗi vật thể $K$. Theo @thm:cbod-polytopes, có các đa giác lồi $P_j \subseteq K$ với $d_H(P_j, K) \to 0$. Theo @eq:cbod-metric, $h_{P_j} \to h_K$ đều, nên $\operatorname{per}(K) \ge \int_0^{2\pi} h_{P_j} \, d\theta \to \int_0^{2\pi} h_K \, d\theta$. Dạng cuối cùng trong @eq:cbod-perimeter là công thức trong mặt phẳng cho $w(K)$ ở @sec:cbod-support.
:::

::: corollary cor:cbod-barbier (Chu vi của một vật thể có bề rộng không đổi) {lean="none: Mathlib không có chu vi của một tập lồi"}
Chu vi của mỗi vật thể phẳng có bề rộng không đổi $w$ bằng $\pi w$.
:::

::: proof
Bề rộng trung bình của vật thể là $w$, nên @eq:cbod-perimeter cho $\operatorname{per}(K) = \pi w$.
:::

::: example ex:cbod-reuleaux-support (Hàm tựa của tam giác Reuleaux)
Cho $R$ là tam giác Reuleaux có bề rộng $1$, đặt sao cho tâm của nó là $0$ và các đỉnh của nó là $p_k = u(\pi/2 + 2\pi k/3)/\sqrt{3}$, $k = 1, 2, 3$. Khi đó $R = B(p_1, 1) \cap B(p_2, 1) \cap B(p_3, 1)$ có bề rộng không đổi $1$ (@exr:cbod-reuleaux-polygons với $m = 1$), và
$$ h_R(u) = \begin{cases} \langle p_k, u \rangle & \text{nếu góc giữa } u \text{ và } p_k \text{ không lớn hơn } \pi/6, \\ 1 + \langle p_k, u \rangle & \text{nếu góc giữa } u \text{ và } -p_k \text{ không lớn hơn } \pi/6. \end{cases} $$
Sáu cung có góc $\pi/3$ phủ đường tròn. Với dòng thứ hai, $R \subseteq B(p_k, 1)$ cho $h_R(u) \le 1 + \langle p_k, u \rangle$. Nhìn từ $p_k$, hai đỉnh kia nằm theo các hướng lệch $\pm\pi/6$ so với $-p_k$, nên $p_k + u$ nằm trên cung của $R$ có tâm $p_k$, và dấu bằng xảy ra. Với dòng thứ nhất, góc giữa $-u$ và $-p_k$ không lớn hơn $\pi/6$, và $h_R(u) = 1 - h_R(-u) = \langle p_k, u \rangle$, vì $R$ có bề rộng không đổi $1$. Tích phân của $h_R$ trên $[0, 2\pi]$ là $\pi$, đúng như @cor:cbod-barbier nói. Kiểm thử `TestReuleauxPerimeter` kiểm tra điều này bằng tích phân số.
:::

## Tập đầy đủ

Một tập $A \subseteq \mathbb{R}^n$ có đường kính $w > 0$ là *đầy đủ* (complete) nếu mỗi tập $A' \supsetneq A$ có đường kính lớn hơn $w$. Hai sự kiện sau giúp ích. Với các điểm $x_i, y \in A$ và các trọng số $\lambda_i \ge 0$ có tổng bằng $1$, ta có $|\sum_i \lambda_i x_i - y| \le \sum_i \lambda_i |x_i - y|$. Ta dùng điều này hai lần và được $\operatorname{diam} \operatorname{conv} A = \operatorname{diam} A$. Ngoài ra $\operatorname{diam} \overline{A} = \operatorname{diam} A$.

Chứng minh của định lý tiếp theo cần các cung tròn. Cho $C$ là một đường tròn có tâm $c$ và bán kính $w$ trong một mặt phẳng $E$ của $\mathbb{R}^n$. Cho $q \ne q'$ nằm trên $C$ với $|q - q'| < 2w$. Chọn các vectơ trực chuẩn $a, b$ song song với $E$ sao cho $q = c + wa$ và $q' = c + w(\cos\varphi \, a + \sin\varphi \, b)$ với $0 < \varphi < \pi$. *Cung ngắn* từ $q$ đến $q'$ là tập các điểm $c + w(\cos t \, a + \sin t \, b)$ với $0 \le t \le \varphi$.

::: lemma lem:cbod-short-arc (Hình cầu chứa các cung ngắn) {lean="none: Mathlib không có cung tròn"}
Cho $q, q'$ và cung ngắn $\gamma$ như ở trên. Nếu $x \in \mathbb{R}^n$ thỏa $|x - q| \le w$ và $|x - q'| \le w$, thì $\gamma \subseteq B(x, w)$.
:::

::: proof
Đặt $y(t) = c + w v(t)$ với $v(t) = \cos t \, a + \sin t \, b$. Vì $|v(t)| = 1$,
$$ |y(t) - x|^2 = |c - x|^2 + w^2 - 2w \langle x - c, v(t) \rangle . $$
Viết $\langle x - c, v(t) \rangle = \rho \cos(t - t_0)$ với $\rho \ge 0$. Vậy $y(t) \in B(x, w)$ khi và chỉ khi $2w\rho \cos(t - t_0) \ge |c - x|^2$. Nếu $\rho = 0$, thì $q = y(0)$ cho $x = c$, và $C \subseteq B(x, w)$. Nếu $\rho > 0$, điều kiện là $\cos(t - t_0) \ge \kappa$ với $\kappa \ge 0$. Ta có thể lấy $|t_0| \le \pi$. Điều kiện đúng tại $t = 0$, nên $\cos t_0 \ge \kappa \ge 0$ và $|t_0| \le \pi/2$. Vậy $-\pi/2 < \varphi - t_0 < 3\pi/2$. Hàm cosin âm trên $(\pi/2, 3\pi/2)$ và điều kiện đúng tại $t = \varphi$, nên $\varphi - t_0 \le \pi/2$.

Trên $[-\pi/2, \pi/2]$, các nghiệm của $\cos s \ge \kappa$ tạo thành một khoảng, và khoảng này chứa $-t_0$ và $\varphi - t_0$. Vậy nó chứa $t - t_0$ với mọi $t \in [0, \varphi]$, và $\gamma \subseteq B(x, w)$.
:::

@fig:cbod-arc minh họa chứng minh phần 2 của định lý dưới đây.

::: figure fig:cbod-arc {fig=g26-cbod-arc width=0.9}
Chứng minh của phần 2 của @thm:cbod-complete-width với $w = 1$ và $d = 0.5$. Vật thể nằm trong dải, nó chứa $q$, $p$ và $q'$, và nó chứa cả hai cung ngắn từ $q$ đến $q'$. Cung dưới ra khỏi dải.
:::

::: theorem thm:cbod-complete-width (Bề rộng không đổi và tập đầy đủ) {lean="none: Mathlib không có bề rộng của vật thể lồi"}
Cho $w > 0$.

1. Một vật thể có bề rộng không đổi $w$ trong $\mathbb{R}^n$ là tập đầy đủ.
2. Một tập đầy đủ có đường kính $w$ là một vật thể có bề rộng không đổi $w$.
3. Mỗi tập $A \subseteq \mathbb{R}^n$ có đường kính $w$ nằm trong một vật thể có bề rộng không đổi $w$.
:::

::: proof
*Phần 1.* Cho $K$ có bề rộng không đổi $w$. Khi đó $\operatorname{diam} K = w$ theo @eq:cbod-diameter. Cho $y \notin K$. Theo @thm:cvxh-separation, có $u \in S^{n-1}$ với $\langle y, u \rangle > h_K(u)$. Với $x \in F(K, -u)$ ta được $|y - x| \ge \langle y - x, u \rangle > h_K(u) + h_K(-u) = w$.

*Phần 2.* Cho $K$ là tập đầy đủ có đường kính $w$. Các tập $\overline{K}$ và $\operatorname{conv} K$ có đường kính $w$, nên chúng bằng $K$, và $K$ là một vật thể lồi. Nếu $y \in B(x, w)$ với mọi $x \in K$, thì $K \cup \{y\}$ có đường kính $w$. Vậy
$$ K = \bigcap_{x \in K} B(x, w) . $$ {#eq:cbod-ball-intersection}
Với $n = 1$, $K$ là một khoảng có độ dài $w$. Cho $n \ge 2$. Bề rộng $w_K$ liên tục trên $S^{n-1}$, nên nó có giá trị nhỏ nhất $d$ tại một $u$ nào đó, và $d \le w$ theo @eq:cbod-diameter. Giả sử $d < w$.

*Các điểm $p$ và $q$.* Ta có $h_{dB} \le w_K = h_{K - K}$, nên $dB \subseteq K - K$ theo @prop:cbod-support-rules. Vậy $du = p - q$ với $p, q \in K$. Khi đó $d = \langle p, u \rangle - \langle q, u \rangle \le h_K(u) + h_K(-u) = d$, nên $p \in F(K, u)$ và $q \in F(K, -u)$. Ta tịnh tiến $K$ để $q = 0$. Khi đó $h_K(-u) = 0$ và $h_K(u) = d$, nên $K$ nằm trong dải $S = \{x : 0 \le \langle x, u \rangle \le d\}$, và $p = du$.

*Một điểm cặp với $p$.* Ta chứng minh rằng có $q' \in K$ với $|p - q'| = w$. Nếu không, thì $\max_{x \in K} |p - x| = r_0 < w$, vì $K$ compact. Đặt $y = p + (w - r_0) u$. Mỗi $x \in K$ thỏa $|y - x| \le |p - x| + w - r_0 \le w$, nên $y \in K$ theo @eq:cbod-ball-intersection. Nhưng $\langle y, u \rangle = d + w - r_0 > h_K(u)$, và điều này sai.

*Mặt phẳng.* Nếu $q' = tu$, thì $0 \le t \le d$, vì $q' \in S$, và $|p - q'| = d - t < w$. Vậy $u$ và $q'$ độc lập tuyến tính, và $E = \operatorname{span}\{u, q'\}$ là mặt phẳng qua $q = 0$ chứa các hướng $u$ và $q' - q$. Đặt $s = \langle q', u \rangle \in [0, d]$. Từ $w^2 = |du - q'|^2 = d^2 - 2ds + |q'|^2$ ta được
$$ |q' - wu|^2 = |q'|^2 - 2ws + w^2 = w^2 + (w - d)(w + d - 2s) > w^2 , $$ {#eq:cbod-far}
vì $w - d > 0$ và $w + d - 2s \ge w - d > 0$.

*Hai cung trong $K$.* Đặt $r = |q'|$, nên $0 < r \le w$. Đặt $e = q'/r$, và cho $f \in E$ là một vectơ đơn vị trực giao với $e$. Các điểm $c_\pm = (r/2) e \pm h f$ với $h = \sqrt{w^2 - r^2/4} > 0$ cách $0$ và cách $q'$ một khoảng $w$. Gọi $\gamma_\pm$ là cung ngắn từ $0$ đến $q'$ trên đường tròn trong $E$ có tâm $c_\pm$ và bán kính $w$. Mỗi $x \in K$ thỏa $|x| \le w$ và $|x - q'| \le w$. Vậy $\gamma_\pm \subseteq B(x, w)$ theo @lem:cbod-short-arc, và $\gamma_\pm \subseteq K \subseteq S$ theo @eq:cbod-ball-intersection.

*Các cung ra khỏi dải.* Theo ký hiệu của bổ đề, $\gamma_\pm$ là $y(t) = c_\pm + w(-\cos t \, c_\pm / w + \sin t \, \tau)$ trong đó $0 \le t \le \varphi$ và $\tau$ là một vectơ đơn vị trong $E$ với $\tau \perp c_\pm$, và $\langle q', \tau \rangle = \langle y(\varphi), \tau \rangle = w \sin\varphi > 0$. Các vectơ đơn vị của $E$ trực giao với $c_\pm$ là $\pm(he \mp (r/2) f)/w$, nên $\tau_\pm = (he \mp (r/2) f)/w$. Vì $y(t) \in S$, ta có $0 \le \langle y(t), u \rangle / t \to w \langle \tau_\pm, u \rangle$ khi $t \downarrow 0$. Viết $u = \alpha e + \beta f$ với $\alpha^2 + \beta^2 = 1$. Hai bất đẳng thức $\langle \tau_\pm, u \rangle \ge 0$ nói rằng $h\alpha \ge (r/2)|\beta|$. Vậy $\alpha \ge 0$ và $h^2 \alpha^2 \ge (r^2/4)(1 - \alpha^2)$, tức là $w^2 \alpha^2 \ge r^2/4$ và $\alpha \ge r/(2w)$. Khi đó $|q' - wu|^2 = r^2 - 2w\alpha r + w^2 \le w^2$, trái với @eq:cbod-far. Vậy $d = w$, và $K$ có bề rộng không đổi $w$.

*Phần 3.* Một vật thể chứa $\operatorname{conv} \overline{A}$ thì chứa $A$, nên ta có thể giả sử $A$ là một vật thể lồi. Gọi $\mathcal{M}$ là tập các vật thể lồi $M \supseteq A$ với $\operatorname{diam} M = w$.

Theo @thm:cvxh-jung, $A$ nằm trong một hình cầu $B(c, R)$ với $R \le w\sqrt{n/(2n + 2)} < w$. Ngoài ra $w \le 2R$. Đặt $M_0 = \operatorname{conv}(A \cup B(c, w - R))$. Với $a \in A$ và $b \in B(c, w - R)$ ta có $|a - b| \le w$, và khoảng cách giữa hai điểm của hình cầu không lớn hơn $2(w - R) \le w$. Vậy $M_0 \in \mathcal{M}$, và $\operatorname{vol}(M_0) > 0$.

Cố định một điểm $a \in A$; khi đó mỗi $M \in \mathcal{M}$ nằm trong $B(a, w)$. Cho $M_j \in \mathcal{M}$ hội tụ tới $M$. Khoảng cách từ mỗi điểm của $A$ đến $M$ không lớn hơn $d_H(M_j, M)$, nên $A \subseteq M$. Ngoài ra $|\operatorname{diam} M - \operatorname{diam} M_j| \le 2 d_H(M_j, M)$, nên $M \in \mathcal{M}$. Theo @thm:cbod-blaschke và @prop:cbod-volume, thể tích đạt giá trị lớn nhất trên $\mathcal{M}$, tại một $M^*$ nào đó với $\operatorname{vol}(M^*) \ge \operatorname{vol}(M_0) > 0$.

Ta chứng minh rằng $M^*$ là tập đầy đủ. Cho $y \notin M^*$ với $\operatorname{diam}(M^* \cup \{y\}) = w$. Khi đó $M' = \operatorname{conv}(M^* \cup \{y\}) \in \mathcal{M}$. Một vật thể lồi không có điểm trong thì nằm trong một siêu phẳng theo @prop:cvxh-relative-interior, và nó có thể tích $0$. Vậy $M^*$ chứa một hình cầu $B(z, \varepsilon)$. Chọn $\eta > 0$ sao cho $B(y, \eta) \cap M^* = \emptyset$. Với $s > 0$ nhỏ, hình cầu $(1 - s) y + s B(z, \varepsilon)$ nằm trong $M'$ và trong $B(y, \eta)$. Vậy $\operatorname{vol}(M') > \operatorname{vol}(M^*)$, và điều này sai. Theo phần 2, $M^*$ là một vật thể có bề rộng không đổi $w$, và nó chứa $A$.
:::

## Tổng của nhiều tập

Tổng của các tập không lồi thì gần như lồi. Cho $A = \{0, 1\} \subseteq \mathbb{R}$. Tổng của $m$ bản sao của $A$ là $\{0, 1, \dots, m\}$. Sau khi chia cho $m$, tập này cách mỗi điểm của $[0, 1] = \operatorname{conv} A$ không quá $1/(2m)$.

::: example ex:cbod-shapley-folkman (Bổ đề của Shapley và Folkman trong mặt phẳng)
Cho $A_1, \dots, A_m \subseteq \mathbb{R}^2$ là các tập compact có đường kính không lớn hơn $D$. Bổ đề của Shapley và Folkman trong mặt phẳng nói rằng mỗi $x \in \operatorname{conv} A_1 + \dots + \operatorname{conv} A_m$ là một tổng $x_1 + \dots + x_m$, trong đó $x_i \in \operatorname{conv} A_i$ với mọi $i$, và $x_i \in A_i$ với mọi $i$ trừ nhiều nhất hai chỉ số. Lời giải của @exr:cbod-shapley-folkman chứng minh điều này trong $\mathbb{R}^n$, với $n$ thay cho hai.

Mỗi điểm của $\operatorname{conv} A_i$ cách mỗi điểm của $A_i$ không quá $D$. Ta thay hai điểm ngoại lệ $x_i$ bằng các điểm của $A_i$. Vậy mỗi điểm của $\operatorname{conv}(A_1 + \dots + A_m) \subseteq \operatorname{conv} A_1 + \dots + \operatorname{conv} A_m$ cách $A_1 + \dots + A_m$ không quá $2D$. Sau khi chia cho $m$, tổng cách bao lồi của nó một khoảng $d_H \le 2D/m$. Phát biểu trong $\mathbb{R}^n$, với nhiều nhất $n$ chỉ số ngoại lệ, là **định lý Shapley-Folkman** (@exr:cbod-shapley-folkman).
:::

::: check chk:cbod-width

1. Một vật thể phẳng $K$ có bề rộng $2$ theo mọi hướng. Tìm chu vi của nó và vật thể $K - K$.
2. Hình vuông $[0, 1]^2$ có phải là tập đầy đủ không? Nếu không, hãy tìm một tập lớn hơn có cùng đường kính.
3. Tính $\int_0^{2\pi} h_K(\theta) \, d\theta$ với $K = [0, 1]^2$, và so sánh nó với chu vi.
:::

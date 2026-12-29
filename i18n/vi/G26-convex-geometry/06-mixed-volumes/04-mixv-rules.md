---
title: "Các quy tắc"
source: content/G26-convex-geometry/06-mixed-volumes/04-mixv-rules.md
source_hash: "bd2ca2d3"
translator: agent
reviewed_by: ""
---

## Đạo hàm của thể tích

Theo @eq:mixv-binomial, $\operatorname{vol}(K + tL) = \operatorname{vol}(K) + n V(K[n-1], L) \, t + O(t^2)$ khi $t \downarrow 0$. Vậy $nV(K[n-1], L)$ là đạo hàm phải tại $t = 0$ của $t \mapsto \operatorname{vol}(K + tL)$. Với các đa diện lồi, ta tính đạo hàm này từ các mặt tối đa. Với hình vuông $Q = [0, 1]^2$ và đoạn thẳng $S = [0, e_1]$, tập $Q + tS = [0, 1 + t] \times [0, 1]$ lớn thêm $t$ lần cạnh bên phải, và $2V(Q, S) = 1$.

::: lemma lem:mixv-first-variation (Biến phân thứ nhất cho đa diện lồi) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $P$ và $Q$ là các đa diện lồi trong $\mathbb{R}^n$, $n \ge 2$, với $\dim P = n$. Khi đó
$$ n V(P[n-1], Q) = \sum_{u \in U(P)} h_Q(u) \, |F(P, u)|_{n-1} . $$
:::

::: proof
Một phép tịnh tiến $Q$ theo $z$ dời $P + tQ$ một đoạn $tz$ và làm vế phải thay đổi một lượng $\langle z, \sum_u |F(P, u)|_{n-1} u \rangle = 0$ (@prop:mixv-closed). Vậy ta có thể giả sử $0 \in Q$; khi đó $h_Q \ge 0$. Theo Bước 1 của chứng minh @thm:mixv-polynomial, $U = U(P + tQ)$ không phụ thuộc vào $t > 0$. Ngoài ra $U(P) \subseteq U$, vì $F(P + tQ, u) \supseteq F(P, u) + tq$ với $q \in F(Q, u)$. Theo @eq:mixv-facets cho $P + tQ$ và cho $P$,
$$ P + tQ = \{ x : \langle x, u \rangle \le h_P(u) + t h_Q(u), \ u \in U \}, \qquad P = \{ x : \langle x, u \rangle \le h_P(u), \ u \in U \} . $$
Viết $U = \{u_1, \dots, u_N\}$, và gọi $P_k$ là tập cho bởi các cận $h_P(u_j) + t h_Q(u_j)$ với $j \le k$ và $h_P(u_j)$ với $j > k$. Khi đó $P = P_0 \subseteq P_1 \subseteq \dots \subseteq P_N = P + tQ$. Ta chứng minh rằng $\operatorname{vol}(P_k \setminus P_{k-1})/t \to h_Q(u_k) |F(P, u_k)|_{n-1}$; lấy tổng theo $k$ ta được khẳng định.

Cố định $k$, và đặt $u = u_k$, $h = h_P(u)$, $c = h_Q(u)$ và $F = F(P, u)$. Nếu $c = 0$, tập $D = P_k \setminus P_{k-1}$ rỗng; cho $c > 0$. Tập $D$ gồm các điểm của $P_k$ có $h < \langle x, u \rangle \le h + tc$. Gọi $D(s)$ là thiết diện của nó bởi siêu phẳng $\langle x, u \rangle = s$, và gọi $\pi$ là phép chiếu trực giao lên $H = \{ \langle x, u \rangle = h \}$. Theo @prop:cvar-rotation và @thm:fub-tonelli, $\operatorname{vol}(D) = \int_h^{h + tc} |\pi(D(s))|_{n-1} \, ds$. Chỉ cần chứng minh rằng $|\pi(D(s))|_{n-1} \to |F|_{n-1}$ khi $t \downarrow 0$, đều theo $s$.

*Cận trên.* Đặt $R = \max_{q \in Q} |q|$ và lấy $t \le 1$. Một điểm $x \in D(s)$ có dạng $p + tq$ với $p \in P$ và $q \in Q$, nên $\langle p, u \rangle \ge s - tR > h - tR$ và $|\pi x - \pi p| \le tR$. Vậy $\pi(D(s))$ nằm trong tập compact $G_t$ gồm các điểm của $H$ có khoảng cách không quá $tR$ đến $\pi(P \cap \{ \langle x, u \rangle \ge h - tR \})$. Các tập $G_t$ giảm khi $t \downarrow 0$, và do tính compact, giao của chúng là $\pi(F) = F$. Vậy $|G_t|_{n-1} \to |F|_{n-1}$ (@thm:salg-continuity).

*Cận dưới.* Nếu $\dim F < n - 1$ thì không có gì phải chứng minh, nên cho $F$ là một mặt tối đa. Với $\delta > 0$, gọi $F_\delta$ là tập các $y \in F$ có $\langle y, u_j \rangle \le h_P(u_j) - \delta$ với mọi $j \ne k$. Với $t \le \delta/c$ và $y \in F_\delta$, điểm $y + (s - h)u$ thỏa mãn mọi cận của $P_k$ và nằm trong $D(s)$, nên $F_\delta \subseteq \pi(D(s))$. Khi $\delta \downarrow 0$, $F_\delta$ tăng đến tập các $y \in F$ có $\langle y, u_j \rangle < h_P(u_j)$ với mọi $j \ne k$. Phần còn lại của $F$ nằm trong các tập $F \cap F(P, u_j)$. Một tập như vậy bằng chính $F$ chỉ khi $u_j = u$ (@thm:pltp-facets, phần 2); trong các trường hợp khác nó là một mặt thực sự của $F$ và có số chiều không quá $n - 2$ (@prop:pltp-faces). Vậy $|F_\delta|_{n-1} \to |F|_{n-1}$.
:::

## Công thức theo các mặt tối đa

Với các đa diện lồi $F_1, \dots, F_{n-1}$ nằm trong các siêu phẳng trực giao với một vectơ đơn vị $u$, gọi $v(F_1, \dots, F_{n-1})$ là thể tích hỗn hợp trong không gian $u^\perp$ của các ảnh tịnh tiến $F_i - x_i$ với $x_i \in F_i$. Nó không phụ thuộc vào các điểm $x_i$, vì $|\sum \lambda_i (F_i - x_i)|_{n-1} = |\sum \lambda_i F_i|_{n-1}$. Với $n = 2$, $v(F_1)$ là độ dài của $F_1$.

::: proposition prop:mixv-facet-formula (Công thức theo các mặt tối đa) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $P_1, \dots, P_{n-1}, Q$ là các đa diện lồi trong $\mathbb{R}^n$, $n \ge 2$. Khi đó
$$ n V(P_1, \dots, P_{n-1}, Q) = \sum_{u \in U(P_1 + \dots + P_{n-1})} h_Q(u) \, v(F(P_1, u), \dots, F(P_{n-1}, u)) . $$ {#eq:mixv-facet-formula}
:::

::: proof
Đặt $P_0 = [-1, 1]^n$, và với $\lambda \in (0, \infty)^n$ đặt $P = \sum_{i=0}^{n-1} \lambda_i P_i$. Khi đó $\dim P = n$, và $U(P) = U^*$ không phụ thuộc vào $\lambda$. Đa thức $\operatorname{vol}(sP + tQ)$ theo $s, t$ cũng là $\operatorname{vol}(\sum s\lambda_i P_i + tQ)$. Hệ số của $s^{n-1} t$ trong nó là $nV(P[n-1], Q)$ theo @eq:mixv-binomial, và là $n \sum \lambda_{i_1} \cdots \lambda_{i_{n-1}} V(P_{i_1}, \dots, P_{i_{n-1}}, Q)$ theo @eq:mixv-polynomial. Theo cùng cách, @eq:mixv-polynomial trong $u^\perp$ khai triển $|F(P, u)|_{n-1} = |\sum \lambda_i F(P_i, u)|_{n-1}$. Vậy @lem:mixv-first-variation là một đồng nhất thức giữa hai đa thức theo $\lambda$:
$$ n \sum_{i_1, \dots, i_{n-1}} \lambda_{i_1} \cdots \lambda_{i_{n-1}} V(P_{i_1}, \dots, P_{i_{n-1}}, Q) = \sum_{u \in U^*} h_Q(u) \sum_{i_1, \dots, i_{n-1}} \lambda_{i_1} \cdots \lambda_{i_{n-1}} v(F(P_{i_1}, u), \dots, F(P_{i_{n-1}}, u)) . $$
Các hệ số của $\lambda_1 \cdots \lambda_{n-1}$ là $(n-1)!$ lần hai vế của @eq:mixv-facet-formula, nhưng với tổng trên $U^*$. Nếu $u \in U^*$ không thuộc $U(P_1 + \dots + P_{n-1})$, thì $\sum_{i \ge 1} \mu_i F(P_i, u)$ có số chiều nhỏ hơn $n - 1$ với mọi $\mu \in (0, \infty)^{n-1}$ (Bước 1 của chứng minh @thm:mixv-polynomial). Khi đó đa thức thể tích của nó bằng $0$, nên $v(F(P_1, u), \dots) = 0$. Ngược lại, $U(P_1 + \dots + P_{n-1}) \subseteq U^*$, như trong chứng minh @lem:mixv-first-variation.
:::

## Các quy tắc

::: theorem thm:mixv-rules (Các quy tắc cho thể tích hỗn hợp) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $K_1, \dots, K_n, K_1', L$ là các vật thể lồi trong $\mathbb{R}^n$.

1. $V(K_1, \dots, K_n)$ không đổi khi ta hoán vị các vật thể.
2. $V(\alpha K_1 + \beta K_1', K_2, \dots, K_n) = \alpha V(K_1, K_2, \dots, K_n) + \beta V(K_1', K_2, \dots, K_n)$ với $\alpha, \beta \ge 0$.
3. $V(K_1 + x_1, \dots, K_n + x_n) = V(K_1, \dots, K_n)$ với $x_i \in \mathbb{R}^n$.
4. $V(AK_1, \dots, AK_n) = |\det A| \, V(K_1, \dots, K_n)$ với mỗi ánh xạ tuyến tính $A$ của $\mathbb{R}^n$.
5. Nếu $K_i^{(k)} \to K_i$ với mỗi $i$, thì $V(K_1^{(k)}, \dots, K_n^{(k)}) \to V(K_1, \dots, K_n)$.
6. $V(K_1, \dots, K_n) \ge 0$, và $K_1 \subseteq L$ kéo theo $V(K_1, K_2, \dots, K_n) \le V(L, K_2, \dots, K_n)$.
:::

::: proof
Phần 1 là phần 2 của @prop:mixv-alternating cho danh sách $K_1, \dots, K_n$ và một hoán vị của các chỉ số, vì $c$ đối xứng.

Phần 2. Lấy danh sách $K_1, K_1', K_2, \dots, K_n$ với các biến $a, b, \lambda_2, \dots, \lambda_n$, và đặt $a = \alpha\mu$, $b = \beta\mu$. Khi đó $\operatorname{vol}(\mu(\alpha K_1 + \beta K_1') + \sum \lambda_i K_i)$ có hai khai triển theo @eq:mixv-polynomial. Các hệ số của $\mu\lambda_2 \cdots \lambda_n$ là $n!$ lần hai vế của phần 2.

Phần 3 và phần 4. Một phép tịnh tiến và ánh xạ $A$ lần lượt nhân $\operatorname{vol}(\sum \lambda_i K_i)$ với thừa số $1$ và $|\det A|$ (@thm:cvar-linear). So sánh các hệ số.

Phần 5. Theo @eq:mixv-alternating, $V$ là một tổng hữu hạn các thể tích của các tổng. Tổng của các vật thể hội tụ thì hội tụ, theo @prop:cbod-support-rules và @prop:cbod-metric, và thể tích liên tục (@prop:cbod-volume).

Phần 6. Trước hết cho mọi vật thể là đa diện lồi, và dùng quy nạp theo $n$. Với $n = 1$, $V(K_1) = \operatorname{vol}(K_1)$. Cho $n \ge 2$. Theo phần 3, ta có thể giả sử $0 \in K_n$, nên $h_{K_n} \ge 0$, và các số $v$ trong @eq:mixv-facet-formula là $\ge 0$ theo giả thiết quy nạp. Vậy $V \ge 0$. Nếu $K_n \subseteq L$, thì $h_{K_n} \le h_L$ (@prop:cbod-support-rules), và @eq:mixv-facet-formula cho tính đơn điệu theo vật thể cuối, do đó theo mỗi vật thể nhờ phần 1. Với các vật thể, chọn các đa diện lồi $P_i \to K_i$ và $Q \to L$ (@thm:cbod-polytopes). Khi đó $P_1 \subseteq \operatorname{conv}(P_1 \cup Q)$, và $\operatorname{conv}(P_1 \cup Q) \to \operatorname{conv}(K_1 \cup L) = L$, vì hàm tựa của nó là $\max(h_{P_1}, h_Q)$. Phần 5 cho các khẳng định khi qua giới hạn.
:::

## Thể tích hỗn hợp dương

::: proposition prop:mixv-positive (Thể tích hỗn hợp dương) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $K_1, \dots, K_n$ là các vật thể lồi trong $\mathbb{R}^n$. Khi đó $V(K_1, \dots, K_n) > 0$ khi và chỉ khi có các đoạn thẳng $[a_i, a_i + w_i] \subseteq K_i$ với $w_1, \dots, w_n$ độc lập tuyến tính.
:::

::: proof
*Điều kiện đủ.* Với các đoạn thẳng $S_i = [0, w_i]$ và ma trận $A$ có các cột $w_i$, tập $\sum \lambda_i S_i = A([0, \lambda_1] \times \dots \times [0, \lambda_n])$ có thể tích $|\det A| \lambda_1 \cdots \lambda_n$. Vậy $V(S_1, \dots, S_n) = |\det A|/n! > 0$, và phần 3 và phần 6 của @thm:mixv-rules cho $V(K_1, \dots, K_n) \ge V(S_1, \dots, S_n)$.

*Điều kiện cần, cho các đa diện lồi.* Ta dùng quy nạp theo $n$; với $n = 1$, $V(K_1)$ là độ dài của $K_1$. Cho $n \ge 2$ và $V > 0$. Theo phần 3, ta có thể giả sử $0 \in K_n$. Một số hạng nào đó của @eq:mixv-facet-formula dương: có một $u$ với $h_{K_n}(u) > 0$ và $v(F(K_1, u), \dots, F(K_{n-1}, u)) > 0$. Theo giả thiết quy nạp trong $u^\perp$, các mặt $F(K_i, u)$, $i < n$, chứa các đoạn thẳng có các hướng độc lập $w_1, \dots, w_{n-1} \in u^\perp$. Có một điểm $x \in K_n$ với $\langle x, u \rangle > 0$, và $w_n = x \notin u^\perp$ là hướng của $[0, x] \subseteq K_n$.

*Điều kiện cần, cho các vật thể.* Đặt $E_i = \operatorname{aff} K_i$. Tập compact $K_i$ nằm trong một hình lập phương $P_i$ của không gian $E_i$. Theo phần 6, $V(P_1, \dots, P_n) > 0$, nên các $P_i$ chứa các đoạn thẳng có các hướng độc lập $w_i$, và $w_i$ song song với $E_i$. Chọn $z_i \in \operatorname{relint} K_i$ (@prop:cvxh-relative-interior). Khi đó $[z_i, z_i + \varepsilon w_i] \subseteq K_i$ với $\varepsilon > 0$ nhỏ.
:::

Vậy $V(K_1, \dots, K_n) > 0$ khi mọi vật thể đều có điểm trong, và $V(K, \dots, K, L) = 0$ khi $L$ là một điểm.

## Bất đẳng thức thứ nhất của Minkowski

::: theorem thm:mixv-first (Bất đẳng thức thứ nhất của Minkowski) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$, $n \ge 2$. Khi đó
$$ V(K[n-1], L)^n \ge \operatorname{vol}(K)^{n-1} \operatorname{vol}(L) . $$ {#eq:mixv-first}
Nếu $K$ và $L$ có điểm trong, dấu bằng xảy ra khi và chỉ khi $L = \lambda K + x$ với $\lambda > 0$. Nếu $K$ có điểm trong và $L$ không có, dấu bằng xảy ra khi và chỉ khi $L$ là một điểm.
:::

::: proof
Nếu $\operatorname{vol}(K) = 0$, vế phải bằng $0$, và $V \ge 0$. Cho $K$ có điểm trong. Theo @eq:mixv-binomial, giới hạn $D(K, L)$ của @thm:brmk-first bằng $nV(K[n-1], L)$, và @eq:brmk-first cho $V(K[n-1], L) \ge \operatorname{vol}(K)^{(n-1)/n} \operatorname{vol}(L)^{1/n}$. Nâng lên lũy thừa $n$. Phần 2 của @thm:brmk-first cho trường hợp dấu bằng xảy ra khi $L$ có điểm trong. Nếu $L$ không có điểm trong, dấu bằng nghĩa là $V(K[n-1], L) = 0$. Một đoạn thẳng trong $L$ và $n - 1$ đoạn thẳng trong $K$ theo các hướng thích hợp sẽ cho $V > 0$ theo @prop:mixv-positive, nên $L$ không chứa đoạn thẳng nào và là một điểm. Ngược lại, $V(K[n-1], \{x\}) = 0$ theo @prop:mixv-positive.
:::

**Bất đẳng thức thứ nhất của Minkowski** là bất đẳng thức Brunn-Minkowski ở cấp một. Với $L = B$, nó so sánh diện tích mặt của $K$ với diện tích mặt của một hình cầu có cùng thể tích; đây là bất đẳng thức đẳng chu của @sec:mixv-steiner.

::: check chk:mixv-rules

1. Tính $2V(Q, S)$ với $Q = [0, 1]^2$ và $S = [0, e_1]$ bằng @eq:mixv-facet-formula và bằng @eq:mixv-alternating.
2. Tìm $V([0, e_1], [0, e_1 + e_2])$ và $V([0, e_1], [0, 2e_1])$ trong mặt phẳng.
3. Vì sao phần 6 của @thm:mixv-rules cần quy nạp bắt đầu với $0 \in K_n$?
:::

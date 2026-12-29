---
title: "Mọi vật thể lồi"
source: content/G26-convex-geometry/07-alexandrov-fenchel/05-alfe-general.md
source_hash: "aca031dc"
translator: agent
reviewed_by: ""
---

## Giới hạn

Hai định lý của Chương 2 và Chương 3 chuyển bất đẳng thức từ một lớp đa diện lồi sang mọi vật thể lồi. Một giới hạn giữ được một bất đẳng thức không ngặt, nên bước này ngắn. Một giới hạn không giữ được thông tin về dấu bằng, và @sec:alfe-equality cho thấy các trường hợp dấu bằng thay đổi.

::: theorem thm:alfe-main (Bất đẳng thức Alexandrov-Fenchel) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $n \ge 2$, và cho $K, L, C_3, \dots, C_n$ là các vật thể lồi trong $\mathbb{R}^n$. Khi đó
$$ V(K, L, C_3, \dots, C_n)^2 \ge V(K, K, C_3, \dots, C_n) \, V(L, L, C_3, \dots, C_n) . $$
:::

::: proof
Viết $K_1 = K$, $K_2 = L$, và $K_i = C_i$ với $i \ge 3$. Cho $k \ge 1$. Theo @thm:cbod-polytopes, phần 1, có các đa diện lồi $P_i \subseteq K_i$ với $d_H(P_i, K_i) \le 1/(2k)$. Theo @thm:pltp-common-perturbation, có một đa diện đơn $Q_k$ có điểm trong sao cho với mỗi $\varepsilon > 0$, các đa diện lồi $P_i + \varepsilon Q_k$ là đa diện đơn và đẳng cấu mạnh với $Q_k$. Chọn $\varepsilon_k > 0$ với $\varepsilon_k \max_{|u| = 1} |h_{Q_k}(u)| \le 1/(2k)$, và đặt $K_i^{(k)} = P_i + \varepsilon_k Q_k$. Khi đó $d_H(K_i^{(k)}, K_i) \le 1/k$, và mọi $K_i^{(k)}$ đều thuộc lớp của $Q_k$. Theo @thm:alfe-polytopes,
$$ V(K_1^{(k)}, K_2^{(k)}, K_3^{(k)}, \dots)^2 \ge V(K_1^{(k)}, K_1^{(k)}, K_3^{(k)}, \dots) \, V(K_2^{(k)}, K_2^{(k)}, K_3^{(k)}, \dots) . $$
Cho $k \to \infty$. Theo @thm:mixv-rules, phần 5, mỗi thể tích hỗn hợp hội tụ về thể tích hỗn hợp của các giới hạn, và bất đẳng thức vẫn đúng.
:::

Với $n = 2$, định lý này là @eq:alfe-plane, tức là @thm:mixv-first với $n = 2$.

## Các dãy lõm loga

Bất đẳng thức có một dạng mà ta dùng được trong tổ hợp. Trước khi phát biểu nó, ta xem một hình hộp. Cho $K$ là hình hộp có các cạnh $1$, $2$ và $3$ trong $\mathbb{R}^3$, và đặt $W_j = W_j(K) = V(K[3 - j], B[j])$ là các tích phân quermass của nó (@def:mixv-quermassintegral). Với một hình hộp có các cạnh $a$, $b$ và $c$, thể tích của $K + tB$ là
$$ abc + 2(ab + bc + ca) \, t + \pi(a + b + c) \, t^2 + \tfrac{4\pi}{3} t^3 , $$
và @eq:mixv-steiner cho $W_0 = 6$, $W_1 = 22/3$, $W_2 = 2\pi$ và $W_3 = 4\pi/3$. Khi đó
$$ W_1^2 = \tfrac{484}{9} \approx 53.8 \ge W_0 W_2 \approx 37.7 , \qquad W_2^2 \approx 39.5 \ge W_1 W_3 \approx 30.7 . $$
Vậy mỗi số hạng ở giữa không nhỏ hơn trung bình nhân của hai số hạng láng giềng của nó. @fig:alfe-sequence vẽ bốn số này và các lôgarit của chúng. Các điểm ứng với các lôgarit nằm trên một đường gấp khúc lõm.

::: figure fig:alfe-sequence {fig=g26-alfe-sequence width=0.9}
Các tích phân quermass của hình hộp có các cạnh $1$, $2$ và $3$. (a) Các số $W_0, \dots, W_3$. (b) Các số $\log W_j$, nối bằng một đường gấp khúc. Đường gấp khúc này lõm, nên dãy là dãy lõm loga.
:::

::: definition def:alfe-log-concave (Dãy lõm loga) {lean="none: dạng dãy không phải là khái niệm hàm lõm loga của Mathlib"}
Một dãy hữu hạn $a_0, a_1, \dots, a_N$ gồm các số $a_j \ge 0$ là một **dãy lõm loga** nếu $a_j^2 \ge a_{j-1} a_{j+1}$ với $0 < j < N$. Dãy không có số không ở giữa nếu từ $a_i > 0$ và $a_k > 0$ với $i < k$ suy ra $a_j > 0$ với mọi $j$ nằm giữa $i$ và $k$.
:::

Các hệ số nhị thức $a_j = \binom{N}{j}$ lập thành một dãy lõm loga, vì
$$ \frac{a_j^2}{a_{j-1} a_{j+1}} = \frac{(j + 1)(N - j + 1)}{j (N - j)} > 1 . $$
Dãy $1, 0, 0, 1$ là dãy lõm loga, nhưng nó có số không ở giữa.

::: proposition prop:alfe-long (Tính lõm loga qua các bước dài) {lean="none: Mathlib không có dãy lõm loga"}
Cho $a_0, \dots, a_N$ là một dãy lõm loga không có số không ở giữa. Khi đó với $0 \le i < j < k \le N$,
$$ a_j^{k - i} \ge a_i^{k - j} \, a_k^{j - i} . $$ {#eq:alfe-long}
:::

::: proof
Nếu $a_i = 0$ hoặc $a_k = 0$, vế phải bằng $0$. Trong trường hợp còn lại, mọi $a_l$ với $i \le l \le k$ đều dương. Đặt $b_l = \log a_l$ và $d_l = b_l - b_{l-1}$ với $i < l \le k$. Điều kiện $a_l^2 \ge a_{l-1} a_{l+1}$ nói rằng $d_l \ge d_{l+1}$, nên dãy $d$ giảm. Mỗi $d_l$ với $l \le j$ không nhỏ hơn mỗi $d_l$ với $l > j$. Vậy trung bình của $d_{i+1}, \dots, d_j$ không nhỏ hơn trung bình của $d_{j+1}, \dots, d_k$:
$$ \frac{b_j - b_i}{j - i} \ge \frac{b_k - b_j}{k - j} . $$
Nhân với $(j - i)(k - j)$ để được $(k - i) b_j \ge (k - j) b_i + (j - i) b_k$, rồi áp dụng $\exp$.
:::

Dãy $1, 0, 0, 1$ cho thấy ta cần điều kiện về các số không: với $i = 0$, $j = 1$ và $k = 3$, @eq:alfe-long sẽ nói rằng $0 \ge 1$.

::: corollary cor:alfe-log-concave (Các thể tích hỗn hợp lập thành dãy lõm loga) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $1 \le m \le n$, cho $K, L, C_{m+1}, \dots, C_n$ là các vật thể lồi trong $\mathbb{R}^n$, và đặt
$$ a_j = V(K[m - j], L[j], C_{m+1}, \dots, C_n) , \qquad j = 0, 1, \dots, m . $$
Khi đó $a_0, \dots, a_m$ là một dãy lõm loga không có số không ở giữa, và @eq:alfe-long đúng với dãy này.
:::

::: proof
Cho $0 < j < m$. Áp dụng @thm:alfe-main cho các vật thể $K$ và $L$, với $K[m - j - 1], L[j - 1], C_{m+1}, \dots, C_n$ ở $n - 2$ vị trí còn lại. Vế trái là $a_j^2$, và vế phải là $a_{j-1} a_{j+1}$. Về các số không, cho $\varepsilon > 0$, cộng $\varepsilon B$ vào mỗi vật thể, và gọi $a_j(\varepsilon)$ là các số mới. Bây giờ mọi vật thể đều có điểm trong, nên theo @prop:mixv-positive, $a_j(\varepsilon) > 0$. Theo phần thứ nhất và @prop:alfe-long,
$$ a_j(\varepsilon)^{k - i} \ge a_i(\varepsilon)^{k - j} \, a_k(\varepsilon)^{j - i} . $$
Vì $d_H(M + \varepsilon B, M) = \varepsilon$ với mỗi vật thể $M$, @thm:mixv-rules, phần 5, cho phép ta cho $\varepsilon \to 0$, và @eq:alfe-long đúng với các số $a_j$. Nếu $a_i > 0$ và $a_k > 0$, nó cho $a_j > 0$.
:::

::: corollary cor:alfe-quermass (Các bất đẳng thức cho tích phân quermass) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $K$ là một vật thể lồi trong $\mathbb{R}^n$, và cho $0 \le i < j < k \le n$. Khi đó $W_j(K)^{k - i} \ge W_i(K)^{k - j} \, W_k(K)^{j - i}$.
:::

::: proof
Áp dụng @cor:alfe-log-concave với $m = n$ và $L = B$. Khi đó $a_j = W_j(K)$.
:::

Với $i = 0$, $j = 1$ và $k = n$, hệ quả nói rằng $W_1^n \ge \operatorname{vol}(K)^{n-1} \kappa_n$. Đây là bất đẳng thức đẳng chu của @sec:mixv-steiner. Trường hợp này đã suy ra từ @thm:mixv-first với $L = B$. Các trường hợp khác là mới. Với một hình hộp có các cạnh $a$, $b$ và $c$, đặt $e_1 = a + b + c$, $e_2 = ab + bc + ca$ và $e_3 = abc$. Khi đó $W_1 = 2e_2/3$ và $W_2 = \pi e_1 / 3$, và $W_1^2 \ge W_0 W_2$ trở thành $4 e_2^2 \ge 3\pi e_1 e_3$. Bất đẳng thức Newton $e_2^2 \ge 3 e_1 e_3$ mạnh hơn, vì $3\pi < 12$.

## Bất đẳng thức Brunn-Minkowski tổng quát

::: theorem thm:alfe-general-brunn-minkowski (Bất đẳng thức Brunn-Minkowski tổng quát) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $1 \le m \le n$, cho $K_0, K_1, C_{m+1}, \dots, C_n$ là các vật thể lồi trong $\mathbb{R}^n$, và đặt $K_t = (1 - t) K_0 + t K_1$. Khi đó căn bậc $m$ của hàm $f(t) = V(K_t[m], C_{m+1}, \dots, C_n)$, tức là hàm $f^{1/m}$, lõm trên $[0, 1]$.
:::

::: proof
Viết $C = (C_{m+1}, \dots, C_n)$. Gọi $\tilde V$ là dạng $m$-tuyến tính đối xứng trên $\mathbb{R}^2$ với $\tilde V(e_{i_1}, \dots, e_{i_m}) = V(K_{i_1 - 1}, \dots, K_{i_m - 1}, C)$ với $i_l \in \{1, 2\}$. Theo @thm:mixv-rules, phần 1 và phần 2, $\tilde V(\alpha^1, \dots, \alpha^m) = V(\alpha^1_1 K_0 + \alpha^1_2 K_1, \dots, C)$ với các vectơ $\alpha^l$ có các tọa độ $\ge 0$. Đặt $\tau = (1 - t, t)$ và $\delta = (-1, 1)$. Khi đó $f(t) = \tilde V(\tau[m])$, nên $f$ là một đa thức. Với $m = 1$, đa thức này có bậc không quá $1$, và nó lõm. Cho $m \ge 2$, và đặt $Q(\alpha, \beta) = \tilde V(\alpha, \beta, \tau[m - 2])$. Vì $\tau' = \delta$,
$$ f = Q(\tau, \tau) , \qquad f' = m \, Q(\delta, \tau) , \qquad f'' = m(m - 1) \, Q(\delta, \delta) . $$
Trước hết, cho mọi vật thể có điểm trong. Khi đó theo @prop:mixv-positive, $f > 0$. Với $g = f^{1/m}$ ta được $g'' = \frac{1}{m} f^{1/m - 2} \big( f f'' - (1 - \frac1m) f'^2 \big)$. Vậy $g'' \le 0$ khi và chỉ khi $Q(\tau, \tau) Q(\delta, \delta) \le Q(\delta, \tau)^2$. Các vectơ $\tau = (1 - t) e_1 + t e_2$ và $\delta = -e_1 + e_2$ có định thức $(1 - t) + t = 1$, nên theo @eq:alfe-gram,
$$ Q(\delta, \tau)^2 - Q(\tau, \tau) Q(\delta, \delta) = Q(e_1, e_2)^2 - Q(e_1, e_1) Q(e_2, e_2) . $$
Ở đây $Q(e_1, e_2) = V(K_0, K_1, K_t[m - 2], C)$, và tương tự cho các số hạng khác. Vậy theo @thm:alfe-main, vế phải $\ge 0$, và $g$ lõm. Trong trường hợp tổng quát, cộng $\varepsilon B$ vào mỗi vật thể. Khi đó $K_t$ trở thành $K_t + \varepsilon B$, và theo @thm:mixv-rules, phần 5, các hàm $f_\varepsilon^{1/m}$ hội tụ về $f^{1/m}$ tại mỗi $t$. Giới hạn của các hàm lõm là hàm lõm.
:::

Với $m = n$, hàm này là $\operatorname{vol}(K_t)$, và tính lõm của $\operatorname{vol}(K_t)^{1/n}$ cho $\operatorname{vol}(K_t)^{1/n} \ge (1 - t) \operatorname{vol}(K_0)^{1/n} + t \operatorname{vol}(K_1)^{1/n}$. Đây là bất đẳng thức Brunn-Minkowski @thm:brmk-compact cho các vật thể lồi.

::: check chk:alfe-general

1. Dãy $1, 2, 3, 5$ có phải là dãy lõm loga không?
2. Trong mặt phẳng, cho $K = [0, 1]^2$. Dùng $V(K, B) = 2$ và @cor:alfe-quermass để so sánh $4$ với $\pi$.
3. Vì sao chứng minh của @thm:alfe-main không cho các trường hợp dấu bằng?
:::

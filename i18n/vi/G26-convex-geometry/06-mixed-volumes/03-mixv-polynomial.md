---
title: "Đa thức"
source: content/G26-convex-geometry/06-mixed-volumes/03-mixv-polynomial.md
source_hash: "30de6a27"
translator: agent
reviewed_by: ""
---

## Thể tích của một tổng

Trong mục này, $K_1, \dots, K_m$ là các vật thể lồi trong $\mathbb{R}^n$, $m \ge 1$, và với $\lambda = (\lambda_1, \dots, \lambda_m)$ có mọi $\lambda_i \ge 0$, ta viết $K(\lambda) = \lambda_1 K_1 + \dots + \lambda_m K_m$. Với hai hình chữ nhật, ta tính được mọi thứ.

::: example ex:mixv-rectangles (Hai hình chữ nhật)
Cho $R = [0, 1] \times [0, 4]$ và $S = [0, 4] \times [0, 1]$. Khi đó $\lambda R + \mu S = [0, \lambda + 4\mu] \times [0, 4\lambda + \mu]$, nên
$$ \operatorname{vol}(\lambda R + \mu S) = 4\lambda^2 + 17\lambda\mu + 4\mu^2 = 4\lambda^2 + 2 \cdot \frac{17}{2} \lambda\mu + 4\mu^2 . $$
Diện tích là một đa thức thuần nhất bậc $2$ theo $\lambda$ và $\mu$. Giá trị của nó tại $\lambda = \mu = 1$ là $25$, diện tích của $[0, 5]^2$.
:::

Ta viết một đa thức thuần nhất $p$ bậc $n$ theo $m$ biến ở dạng $p(\lambda) = \sum c(i_1, \dots, i_n) \lambda_{i_1} \cdots \lambda_{i_n}$, trong đó tổng chạy trên mọi $i_1, \dots, i_n \in \{1, \dots, m\}$. Hàm $c$ đối xứng: giá trị của nó không đổi khi ta hoán vị $i_1, \dots, i_n$. Dạng này tồn tại và duy nhất. Thật vậy, gọi $b_\alpha$ là hệ số của đơn thức $\lambda^\alpha = \lambda_1^{\alpha_1} \cdots \lambda_m^{\alpha_m}$. Gọi $\alpha(i)$ là bộ đếm số lần mỗi chỉ số xuất hiện trong $(i_1, \dots, i_n)$. Có đúng $n!/\alpha!$ dãy có bộ đếm $\alpha$, nên dạng này đúng khi và chỉ khi $c(i) = b_{\alpha(i)} \, \alpha(i)!/n!$. Trong @ex:mixv-rectangles, $c(1, 2) = c(2, 1) = 17/2$.

Một đa thức bằng $0$ trên một tập mở khác rỗng $W$ là đa thức không. Thật vậy, mọi đạo hàm riêng của nó bằng $0$ tại một điểm $a \in W$, và các đạo hàm này, chia cho các giai thừa, là các hệ số của nó theo các lũy thừa của $\lambda - a$.

::: theorem thm:mixv-polynomial (Thể tích của một tổng là một đa thức) {lean="none: Mathlib không có thể tích hỗn hợp"}
Có đúng một đa thức thuần nhất $p$ bậc $n$ theo $m$ biến sao cho $\operatorname{vol}(K(\lambda)) = p(\lambda)$ với mọi $\lambda \in [0, \infty)^m$. Do đó có duy nhất các hệ số đối xứng $c(i_1, \dots, i_n)$ sao cho
$$ \operatorname{vol}(\lambda_1 K_1 + \dots + \lambda_m K_m) = \sum_{i_1 = 1}^m \cdots \sum_{i_n = 1}^m c(i_1, \dots, i_n) \, \lambda_{i_1} \cdots \lambda_{i_n} . $$ {#eq:mixv-polynomial}
:::

Kế hoạch chứng minh gồm bốn bước.

1. Với các đa diện lồi và $\lambda_i > 0$, các pháp tuyến của các mặt tối đa của $K(\lambda)$ không phụ thuộc vào $\lambda$.
2. Khi đó @prop:mixv-cone-formula và quy nạp theo $n$ cho một đa thức trên góc tọa độ mở.
3. Tính liên tục của thể tích mở rộng đẳng thức đó ra góc tọa độ đóng.
4. Với các vật thể, các đa thức hội tụ tại hữu hạn điểm được chọn tốt có các hệ số hội tụ.

::: proof
Tính duy nhất: hai đa thức như vậy bằng nhau trên tập mở $(0, \infty)^m$, nên chúng bằng nhau.

*Bước 1.* Cho $P_1, \dots, P_m$ là các đa diện lồi và $P(\lambda) = \sum \lambda_i P_i$. Với các tập $A, A'$ ta có $\operatorname{aff}(A + A') = \operatorname{aff} A + \operatorname{aff} A'$: một tổ hợp afin $\sum_j \alpha_j a_j + \sum_k \beta_k a'_k$ bằng $\sum_{j, k} \alpha_j \beta_k (a_j + a'_k)$. Với $\lambda_i > 0$, @cor:cbod-face-sum cho $F(P(\lambda), u) = \sum \lambda_i F(P_i, u)$. Vậy không gian tuyến tính song song với $\operatorname{aff} F(P(\lambda), u)$ là tổng của các không gian song song với $\operatorname{aff} F(P_i, u)$, và nó không phụ thuộc vào $\lambda \in (0, \infty)^m$. Điều này cũng đúng với chính $P(\lambda)$. Vậy $U = U(P(\lambda))$ và $\dim P(\lambda)$ không phụ thuộc vào $\lambda$.

*Bước 2.* Ta chứng minh bằng quy nạp theo $n$ rằng $\operatorname{vol}(P(\lambda))$ là một đa thức thuần nhất bậc $n$ trên $(0, \infty)^m$. Với $n = 1$, $P_i = [a_i, b_i]$ và $P(\lambda) = [\sum \lambda_i a_i, \sum \lambda_i b_i]$ có độ dài $\sum \lambda_i (b_i - a_i)$. Cho $n \ge 2$. Nếu $\dim P(\lambda) < n$, thể tích bằng $0$. Nếu không, @prop:mixv-cone-formula và @prop:cbod-support-rules cho
$$ n \operatorname{vol}(P(\lambda)) = \sum_{u \in U} \Big( \sum_{i=1}^m \lambda_i h_{P_i}(u) \Big) \Big| \sum_{i=1}^m \lambda_i F(P_i, u) \Big|_{n-1} . $$
Với $u \in U$, chọn $x_i \in F(P_i, u)$ và đặt $G_i = F(P_i, u) - x_i$, một đa diện lồi trong $u^\perp$. Tập $\sum \lambda_i F(P_i, u)$ là ảnh tịnh tiến của $\sum \lambda_i G_i$ theo $\sum \lambda_i x_i$. Theo giả thiết quy nạp trong không gian $u^\perp$ có số chiều $n - 1$, thể tích $(n-1)$ chiều của nó là một đa thức thuần nhất bậc $n - 1$. Vậy vế phải là một đa thức thuần nhất bậc $n$.

*Bước 3.* Theo @prop:cbod-support-rules, $h_{P(\lambda)} = \sum \lambda_i h_{P_i}$, nên $\lambda \mapsto P(\lambda)$ liên tục đối với khoảng cách của @prop:cbod-metric. Thể tích liên tục (@prop:cbod-volume), và đa thức cũng vậy. Vậy chúng bằng nhau trên $[0, \infty)^m$.

*Bước 4.* Gọi $H$ là không gian các đa thức thuần nhất bậc $n$ theo $m$ biến; nó có số chiều hữu hạn. Với một tập hữu hạn $A \subseteq (0, \infty)^m$, gọi $Z_A \subseteq H$ là không gian các đa thức bằng $0$ trên $A$. Một tập lớn hơn cho một không gian nhỏ hơn, nên có một $A$ cho số chiều nhỏ nhất. Khi đó $Z_{A \cup \{a\}} \subseteq Z_A$ có cùng số chiều, nên $Z_{A \cup \{a\}} = Z_A$ với mọi $a$, và mỗi $p \in Z_A$ bằng $0$ trên $(0, \infty)^m$. Do đó $Z_A = \{0\}$, và ánh xạ tuyến tính $E(p) = (p(a))_{a \in A}$ là đơn ánh trên $H$.

Theo @thm:cbod-polytopes, chọn các đa diện lồi $P_i^{(k)} \to K_i$. Như trong Bước 3, $\sum \lambda_i P_i^{(k)} \to K(\lambda)$, nên các đa thức $p_k$ của các đa diện lồi thỏa mãn $p_k(\lambda) \to \operatorname{vol}(K(\lambda))$ với mỗi $\lambda$. Các vectơ $E(p_k)$ hội tụ, giới hạn của chúng nằm trong không gian đóng $E(H)$, và nghịch đảo của $E$ trên $E(H)$ là tuyến tính. Vậy các hệ số của $p_k$ hội tụ đến các hệ số của một $p \in H$ nào đó, và $p(\lambda) = \lim p_k(\lambda) = \operatorname{vol}(K(\lambda))$.
:::

## Thể tích hỗn hợp

Hệ số $c(i_1, \dots, i_n)$ được định nghĩa nhờ cả $m$ vật thể. Nó chỉ phụ thuộc vào $n$ vật thể $K_{i_1}, \dots, K_{i_n}$.

::: proposition prop:mixv-alternating (Các tổng đan dấu) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $c$ là các hệ số của @thm:mixv-polynomial cho $K_1, \dots, K_m$.

1. Với các vật thể $L_1, \dots, L_n$ và các hệ số $c_L$ của chúng,
   $$ n! \, c_L(1, 2, \dots, n) = \sum_{\varnothing \ne J \subseteq \{1, \dots, n\}} (-1)^{n - |J|} \operatorname{vol}\Big( \sum_{j \in J} L_j \Big) . $$ {#eq:mixv-alternating}
2. Với mọi chỉ số, ta có $c(i_1, \dots, i_n) = c_L(1, \dots, n)$, trong đó $L_k = K_{i_k}$. Vậy $c(i_1, \dots, i_n)$ chỉ phụ thuộc vào $K_{i_1}, \dots, K_{i_n}$.
3. $c(i, i, \dots, i) = \operatorname{vol}(K_i)$.
:::

::: proof
Phần 3 là @eq:mixv-polynomial tại $\lambda = e_i$.

Phần 1. Đặt $q(\mu) = \operatorname{vol}(\sum \mu_j L_j) = \sum_\alpha b_\alpha \mu^\alpha$, và gọi $1_J$ là vectơ có các thành phần bằng $1$ trên $J$ và bằng $0$ ở những chỗ khác. Khi đó $q(1_J) = \sum_{\operatorname{supp} \alpha \subseteq J} b_\alpha$, và
$$ \sum_{J \ne \varnothing} (-1)^{n - |J|} q(1_J) = \sum_\alpha b_\alpha \sum_{J \supseteq \operatorname{supp} \alpha} (-1)^{n - |J|} . $$
Tổng bên trong bằng $(1 - 1)^{n - |\operatorname{supp} \alpha|}$, và nó bằng $0$ trừ khi $\operatorname{supp} \alpha = \{1, \dots, n\}$. Vì $|\alpha| = n$, chỉ còn lại $\alpha = (1, \dots, 1)$, và $b_{(1, \dots, 1)} = n! \, c_L(1, \dots, n)$.

Phần 2. Với $\mu \in [0, \infty)^n$ ta có $\sum_k \mu_k L_k = K(\lambda)$ với $\lambda_j = \sum_{k : i_k = j} \mu_k$. Vậy $q(\mu) = \sum_j c(j_1, \dots, j_n) \lambda_{j_1} \cdots \lambda_{j_n}$, và cả hai vế đều là đa thức theo $\mu$. Trong tích $\lambda_{j_1} \cdots \lambda_{j_n}$, đơn thức $\mu_1 \cdots \mu_n$ xuất hiện một lần ứng với mỗi hoán vị $\sigma$ có $j_r = i_{\sigma(r)}$ với mọi $r$. Vậy hệ số của nó ở vế phải là $\sum_\sigma c(i_{\sigma(1)}, \dots, i_{\sigma(n)}) = n! \, c(i_1, \dots, i_n)$, và ở vế trái là $n! \, c_L(1, \dots, n)$.
:::

::: definition def:mixv-mixed-volume (Thể tích hỗn hợp) {lean="none: Mathlib không có thể tích hỗn hợp"}
Với các vật thể lồi $K_1, \dots, K_n$ trong $\mathbb{R}^n$, **thể tích hỗn hợp** $V(K_1, \dots, K_n)$ là hệ số $c(1, \dots, n)$ của @thm:mixv-polynomial cho danh sách $K_1, \dots, K_n$. Theo @eq:mixv-alternating, nó bằng $1/n!$ lần tổng đan dấu của thể tích các tổng $\sum_{j \in J} K_j$.
:::

Theo @prop:mixv-alternating, các hệ số của @eq:mixv-polynomial cho một danh sách bất kỳ là $c(i_1, \dots, i_n) = V(K_{i_1}, \dots, K_{i_n})$, và $V(K, \dots, K) = \operatorname{vol}(K)$. Ta viết $V(K[j], L[n - j])$ cho thể tích hỗn hợp với $j$ bản sao của $K$ và $n - j$ bản sao của $L$. Với hai vật thể và $s, t \ge 0$, @eq:mixv-polynomial có dạng
$$ \operatorname{vol}(sK + tL) = \sum_{j=0}^n \binom{n}{j} s^j t^{n-j} \, V(K[j], L[n - j]) . $$ {#eq:mixv-binomial}

Trong @ex:mixv-rectangles, @eq:mixv-alternating cho $2 V(R, S) = 25 - 4 - 4 = 17$, nên $V(R, S) = 17/2$. Với hình lập phương của @ex:mixv-cube trong $\mathbb{R}^3$, @eq:mixv-binomial với $s = 1$ cho $3V(Q, Q, B) = 6$ và $3V(Q, B, B) = 3\pi$.

::: check chk:mixv-polynomial

1. Với $R$ và $S$ của @ex:mixv-rectangles, tìm $V(R, R)$, $V(S, S)$ và $V(R, S)$, và diện tích của $2R + 3S$.
2. Viết @eq:mixv-alternating cho $n = 2$ và cho $n = 3$.
3. Vì sao Bước 1 của chứng minh @thm:mixv-polynomial cần $\lambda_i > 0$?
:::

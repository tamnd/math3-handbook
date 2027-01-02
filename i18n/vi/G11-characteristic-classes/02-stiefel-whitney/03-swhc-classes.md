---
title: "Các lớp"
source: content/G11-characteristic-classes/02-stiefel-whitney/03-swhc-classes.md
source_hash: "33b5dea3"
translator: agent
reviewed_by: ""
---

Một phân thớ $E$ cho một không gian mới $P(E)$, không gian các đường thẳng trong các thớ. Trên $P(E)$, mỗi điểm là một đường thẳng, nên $P(E)$ mang một phân thớ đường $\ell_E$ và một lớp $x$ bậc $1$. Các lũy thừa của $x$ thu hẹp thành một cơ sở trên mỗi thớ, và khi đó định lý của Leray và Hirsch viết $x^k$ theo các lũy thừa thấp hơn. Các hệ số là các lớp Stiefel-Whitney. Đây là con đường của Hatcher [@hatcher2017, Mục 3.1, tr. 79]. Ở đây ta định nghĩa các lớp trước hết trên đa tạp Grassmann, để định nghĩa dùng được trên mỗi không gian Hausdorff paracompact.

## Đối đồng điều của không gian xạ ảnh vô hạn chiều

Theo @thm:clsp-schubert, $\mathbb{R}P^\infty = \operatorname{Gr}_1$ là một phức CW có một ô ở mỗi số chiều, và khung $n$ chiều của nó là $\mathbb{R}P^n$. Theo phần 3 của @lem:cell-skeleta và @thm:coh-uct, phép thu hẹp $H^i(\mathbb{R}P^\infty) \to H^i(\mathbb{R}P^n)$ là một đẳng cấu với $i < n$. Theo @thm:cup-projective, $H^*(\mathbb{R}P^n) = \mathbb{Z}/2[\alpha] / (\alpha^{n+1})$, và các phép bao hàm biến $\alpha$ thành $\alpha$. Vậy
$$ H^*(\mathbb{R}P^\infty) = \mathbb{Z}/2[a] , $$ {#eq:swhc-rp-infinity}
trong đó $a$ là lớp khác không bậc $1$, và $a$ thu hẹp thành $\alpha$ trên mỗi $\mathbb{R}P^n$.

## Không gian các đường thẳng

Cho $E$ là một phân thớ hạng $k \geq 1$ trên $B$, và cho $E_0 \subseteq E$ là phần bù của lát cắt không. Đặt $P(E) = E_0 / \sim$, trong đó $v \sim \lambda v$ với mọi số thực $\lambda \neq 0$, với tôpô thương và ánh xạ $\pi \colon P(E) \to B$. Một điểm của $P(E)$ trên $b$ là một đường thẳng $L$ trong $E_b$. Đặt
$$ \ell_E = \{ (L, v) \in P(E) \times E : v \in L \} . $$ {#eq:swhc-line-bundle}
@fig:swhc-lines vẽ một đường thẳng của một thớ.

::: figure fig:swhc-lines {fig=g11-swhc-lines width=0.9}
Một phân thớ $E$ hạng $2$ trên một khoảng $B$, với mặt phẳng $E_b$ trên một điểm $b$. Thớ của $P(E)$ trên $b$ là đường tròn $P(E_b) = \mathbb{R}P^1$ gồm các đường thẳng trong $E_b$. Một đường thẳng $L$ được đánh dấu. Thớ của $\ell_E$ tại điểm $L$ là chính đường thẳng $L$.
:::

::: proposition prop:swhc-projective-bundle (Phân thớ xạ ảnh) {lean="none: Mathlib có Projectivization của một không gian vectơ, nhưng không có của một phân thớ vectơ"}
Cho $E$ là một phân thớ hạng $k \geq 1$ trên $B$.

1. Ánh xạ $\pi \colon P(E) \to B$ là một phân thớ với thớ $\mathbb{R}P^{k-1}$, và $\ell_E$ là một phân thớ đường trên $P(E)$.
2. Nếu $B$ paracompact và Hausdorff, thì $P(E)$ cũng vậy.
3. Với một ánh xạ $g \colon X \to B$, ánh xạ $[x, v] \mapsto (x, [v])$ là một phép đồng phôi $P(g^* E) \to g^* P(E)$ trên $X$. Qua phép đồng phôi này, $\ell_{g^* E}$ là phân thớ kéo lùi của $\ell_E$ theo ánh xạ $\tilde{g} \colon P(g^* E) \to P(E)$, $[x, v] \mapsto [v]$.
:::

::: proof
*Phần 1.* Cho $q \colon E_0 \to P(E)$ là ánh xạ thương. Với một tập mở $O \subseteq E_0$, tập $q^{-1}(q(O))$ là hợp của các tập $\lambda O$, và các tập này mở. Vậy $q$ là một ánh xạ mở. Cho $h \colon E_U \to U \times \mathbb{R}^k$ là một tầm thường hóa địa phương. Nó biến $E_{0, U}$ lên $U \times (\mathbb{R}^k \setminus 0)$ và tôn trọng $\sim$. Vậy nó cho một song ánh $\bar h \colon P(E)_U \to U \times \mathbb{R}P^{k-1}$ trên $U$. Các ánh xạ $q$ trên $E_{0, U}$ và $\mathrm{id}_U \times q_0$ trên $U \times (\mathbb{R}^k \setminus 0)$ liên tục, mở và là toàn ánh, nên chúng là các ánh xạ thương. Do đó $\bar h$ và nghịch đảo của nó liên tục. Qua $\bar h$, tập $\ell_E$ trên $P(E)_U$ đi tới phân thớ kéo lùi của phân thớ tự nhiên của $\mathbb{R}P^{k-1}$ theo phép chiếu, bằng ánh xạ $(L, v) \mapsto (\bar h(L), \mathrm{pr} \, h(v))$. Vậy $\ell_E$ là một phân thớ đường theo @prop:clsp-tautological.

*Phần 2.* Hai điểm trong hai thớ khác nhau có các lân cận rời nhau $\pi^{-1}(U_1)$ và $\pi^{-1}(U_2)$. Hai điểm trong cùng một thớ được tách ra trong một tầm thường hóa, vì $\mathbb{R}P^{k-1}$ là Hausdorff. Cho $(O_\lambda)$ là một phủ mở của $P(E)$. Với mỗi $b \in B$, hữu hạn tập $O_\lambda$ phủ thớ compact trên $b$. Hợp của chúng là mở và chứa $\{ b \} \times \mathbb{R}P^{k-1}$ trong một tầm thường hóa. Theo bổ đề ống, hợp đó chứa $\pi^{-1}(U_b)$ với một tập mở $U_b \ni b$. Lấy một phủ mở mịn hơn hữu hạn địa phương $(V_\mu)$ của phủ $(U_b)$ của $B$, với $V_\mu \subseteq U_{b(\mu)}$. Các tập $\pi^{-1}(V_\mu) \cap O_\lambda$, với hữu hạn chỉ số $\lambda$ đã chọn cho $b(\mu)$, tạo thành một phủ mở mịn hơn $(O_\lambda)$. Phủ này hữu hạn địa phương, vì mỗi điểm có một lân cận $\pi^{-1}(N)$ sao cho $N$ chỉ gặp hữu hạn tập $V_\mu$.

*Phần 3.* Ánh xạ này là một song ánh, vì thớ của $g^* E$ tại $x$ là $E_{g(x)}$. Nó liên tục, và trong các tầm thường hóa trên $g^{-1}(U)$ và $U$, cả hai vế đều là $g^{-1}(U) \times \mathbb{R}P^{k-1}$, và ở đó nó là ánh xạ đồng nhất. Thớ của $\ell_{g^* E}$ tại $[x, v]$ là đường thẳng $\mathbb{R} v$, và đó là thớ của $\ell_E$ tại $[v]$.
:::

Cho $B$ paracompact và Hausdorff. Theo @thm:clsp-classification, phân thớ đường $\ell_E$ có một ánh xạ phân loại $f \colon P(E) \to \mathbb{R}P^\infty$, duy nhất sai khác đồng luân. Đặt
$$ x_E = f^* a \in H^1(P(E)) . $$ {#eq:swhc-x}
Theo phần 1 của @thm:coh-cohomology-axioms, lớp này không phụ thuộc vào $f$. Trên một điểm $b$, thớ là $P(E_b)$, và một đẳng cấu tuyến tính $E_b \cong \mathbb{R}^k$ biến nó thành $\mathbb{R}P^{k-1}$ và biến $\ell_E$ thành phân thớ tự nhiên. Phân thớ đó cũng được phân loại bởi phép bao hàm $\mathbb{R}P^{k-1} \to \mathbb{R}P^\infty$. Vậy $x_E$ thu hẹp thành $\alpha$, và theo @thm:cup-projective, các lớp
$$ 1, \ x_E, \ x_E^2, \ \dots, \ x_E^{k-1} $$
thu hẹp thành một cơ sở của $H^*(P(E_b))$ với mỗi $b$. Với $k = 1$, thớ là một điểm và cơ sở là $1$. Theo phần 3 của @prop:swhc-projective-bundle, $x_{g^* E} = \tilde{g}^* x_E$, vì $f \tilde{g}$ phân loại $\ell_{g^* E}$.

## Định nghĩa

Không gian $\operatorname{Gr}_k$ là một phức CW theo @thm:clsp-schubert, nên nó là một đáy tốt. Áp dụng @thm:swhc-leray-hirsch cho $P(\gamma_k) \to \operatorname{Gr}_k$ với $R = \mathbb{Z}/2$ và các lớp $1, x, \dots, x^{k-1}$, trong đó $x = x_{\gamma_k}$. Lớp $x^k$ có bậc $k$. Vậy có các lớp duy nhất $w_i(\gamma_k) \in H^i(\operatorname{Gr}_k)$ thỏa mãn
$$ x^k + \pi^* w_1(\gamma_k) \, x^{k-1} + \cdots + \pi^* w_{k-1}(\gamma_k) \, x + \pi^* w_k(\gamma_k) = 0 . $$ {#eq:swhc-relation}
Trong $\mathbb{Z}/2$ dấu không quan trọng, nên tổng bằng $0$ khi và chỉ khi $x^k$ là tổng của các số hạng còn lại.

::: definition def:swhc-classes (Các lớp Stiefel-Whitney) {lean="none: Mathlib không có đối đồng điều kỳ dị, và không có đa tạp Grassmann với phân thớ tự nhiên của nó"}
Cho $E$ là một phân thớ hạng $k$ trên một không gian Hausdorff paracompact $X$, và cho $f \colon X \to \operatorname{Gr}_k$ là một ánh xạ phân loại. Với $1 \leq i \leq k$, **lớp Stiefel-Whitney** thứ $i$ của $E$ là $w_i(E) = f^* w_i(\gamma_k) \in H^i(X)$. Đặt $w_0(E) = 1$ và $w_i(E) = 0$ với $i > k$. *Lớp toàn phần* là $w(E) = 1 + w_1(E) + \cdots + w_k(E)$. Với $k = 0$, ta có $w(E) = 1$.
:::

Các lớp này được xác định tốt, vì theo @thm:clsp-classification hai ánh xạ phân loại thì đồng luân với nhau. Các phân thớ đẳng cấu có cùng các ánh xạ phân loại, nên chúng có cùng các lớp. Nếu $X$ là hợp rời của các tập mở $X_\lambda$ và $E$ có hạng $k_\lambda$ trên $X_\lambda$, ta lấy các lớp trên từng $X_\lambda$, trong $H^*(X) = \prod_\lambda H^*(X_\lambda)$. Một **lớp đặc trưng** bậc $n$ với hệ số trong $\Lambda$, như trong Mục 1.5, gán cho mỗi phân thớ $E$ hạng $k$ trên một đáy tốt $X$ một lớp $c(E) \in H^n(X; \Lambda)$. Các phân thớ đẳng cấu phải có cùng một lớp, và $c(g^* E) = g^* c(E)$ phải đúng với mỗi ánh xạ $g$ giữa các đáy tốt. Theo phần 2 của @thm:swhc-axioms, mỗi $w_i$ là một lớp đặc trưng với hệ số trong $\mathbb{Z}/2$.

::: proposition prop:swhc-relation (Hệ thức định nghĩa) {lean="none: Mathlib không có đối đồng điều kỳ dị hay tích cup"}
Cho $E$ là một phân thớ hạng $k \geq 1$ trên một không gian Hausdorff paracompact $X$. Khi đó
$$ x_E^k + \pi^* w_1(E) \, x_E^{k-1} + \cdots + \pi^* w_k(E) = 0 \quad \text{trong } H^k(P(E)) . $$
Nếu $X$ là một đáy tốt, thì $w_1(E), \dots, w_k(E)$ là các lớp duy nhất có tính chất này.
:::

::: proof
Cho $f$ phân loại $E$. Một đẳng cấu $E \cong f^* \gamma_k$ cho một phép đồng phôi $P(E) \cong P(f^* \gamma_k)$ trên $X$, và phép đồng phôi này khớp các phân thớ đường $\ell$ với nhau. Vậy ta có thể lấy $E = f^* \gamma_k$. Theo phần 3 của @prop:swhc-projective-bundle, $x_E = \tilde{f}^* x$, và $\pi \tilde{f} = f \pi$. Áp dụng $\tilde{f}^*$ cho @eq:swhc-relation. Vì $\tilde{f}^* \pi^* = \pi^* f^*$, điều này cho hệ thức. Nếu $X$ là một đáy tốt, thì $P(E) \to X$ là một phân thớ trên một đáy tốt, và các lớp $x_E^j$ với $j < k$ thu hẹp thành các cơ sở của các thớ. Theo @thm:swhc-leray-hirsch, các hệ số của $x_E^k$ theo cơ sở này là duy nhất.
:::

Lớp $x_E$ là lớp thứ nhất của $\ell_E$, vì theo phần 4 của @thm:swhc-axioms ta có $x_E = f^* a = f^* w_1(\gamma) = w_1(f^* \gamma) = w_1(\ell_E)$. Chương 4 dùng cùng các chữ $\ell_E$ và $x_E$ cho các phân thớ phức.

## Bốn tính chất

::: theorem thm:swhc-axioms (Các tính chất của các lớp Stiefel-Whitney) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có các lớp Stiefel-Whitney"}
Cho $E$ và $F$ là các phân thớ trên một không gian Hausdorff paracompact $X$.

1. *Hạng.* $w_0(E) = 1$, và $w_i(E) = 0$ với $i > \operatorname{rank} E$.
2. *Tính tự nhiên.* $w_i(g^* E) = g^* w_i(E)$ với mỗi ánh xạ $g \colon Y \to X$ giữa các không gian Hausdorff paracompact, và các phân thớ đẳng cấu có cùng các lớp.
3. *Công thức Whitney.* $w(E \oplus F) = w(E) \, w(F)$, tức là $w_m(E \oplus F) = \sum_{i + j = m} w_i(E) \, w_j(F)$.
4. *Chuẩn hóa.* $w_1(\gamma) = a$ với phân thớ đường tự nhiên $\gamma$ trên $\mathbb{R}P^\infty$.
:::

::: proof
*Phần 1* là định nghĩa. *Phần 2.* Nếu $f$ phân loại $E$, thì $f g$ phân loại $g^* E$, nên $w_i(g^* E) = g^* f^* w_i(\gamma_k)$.

*Phần 4.* Với một phân thớ đường, ánh xạ $\pi \colon P(\gamma) \to \mathbb{R}P^\infty$ là một phép đồng phôi, và qua nó $\ell_\gamma$ là $\gamma$. Vậy $x_\gamma = \pi^* a$, và @eq:swhc-relation với $k = 1$ trở thành $x_\gamma + \pi^* w_1(\gamma) = 0$. Do đó $w_1(\gamma) = a$.

*Phần 3, kế hoạch.* Ta đưa về một tích các đa tạp Grassmann, và tích này là một đáy tốt. Ở đó ta chia $P(E \oplus F)$ thành hai tập mở, một tập gần $P(E)$ và một tập gần $P(F)$. Hệ thức của $E$ sống trên tập thứ nhất và hệ thức của $F$ sống trên tập thứ hai, nên tích của chúng bằng $0$. Khi đó tính duy nhất trong định lý Leray-Hirsch cho công thức.

*Phép đưa về.* Gọi $k$ và $l$ là các hạng. Nếu $l = 0$ thì $w(F) = 1$ và $E \oplus F \cong E$, nên công thức đúng, và trường hợp $k = 0$ cũng vậy. Do đó cho $k, l \geq 1$. Cho $f$ và $g$ phân loại $E$ và $F$. Trên $W = \operatorname{Gr}_k \times \operatorname{Gr}_l$, đặt $E_u = \mathrm{pr}_1^* \gamma_k$ và $F_u = \mathrm{pr}_2^* \gamma_l$. Khi đó $E \oplus F \cong (f, g)^* (E_u \oplus F_u)$ theo @prop:clsp-functors. Theo phần 2, chỉ cần chứng minh công thức cho $E_u$ và $F_u$ trên $W$. Các đa tạp Grassmann có đếm được ô, nên $W$ là một phức CW [@hatcher2002, Định lý A.6, tr. 524], và nó là một đáy tốt.

*Chứng minh trên một đáy tốt.* Cho $E$ và $F$ nằm trên một đáy tốt $W$, đặt $G = E \oplus F$ và $P = P(G)$, với $x = x_G$. Các tập $P(E)$ và $P(F)$ gồm các đường thẳng nằm trong $E$ và trong $F$ thì đóng trong $P$. Đặt $U_1 = P \setminus P(F)$ và $U_2 = P \setminus P(E)$. Không đường thẳng nào nằm cả trong $E$ lẫn trong $F$, vì $E_b \cap F_b = 0$ với mỗi $b$. Do đó $U_1 \cup U_2 = P$. Ánh xạ $([e, f], t) \mapsto [e, (1 - t) f]$ xác định trên $U_1 \times I$, vì ở đó $e \neq 0$. Nó liên tục theo @lem:htpy-quotient-product, và nó biến dạng $U_1$ lên $P(E)$ bên trong $U_1$. Theo cùng cách, $U_2$ biến dạng lên $P(F)$.

Đặt $\omega_E = x^k + \sum_{i \geq 1} \pi^* w_i(E) \, x^{k-i}$ và $\omega_F = x^l + \sum_{j \geq 1} \pi^* w_j(F) \, x^{l-j}$. Trên $P(E)$, phân thớ $\ell_G$ thu hẹp thành $\ell_E$, nên $x$ thu hẹp thành $x_E$, và theo @prop:swhc-relation $\omega_E$ thu hẹp thành $0$. Vì $P(E) \to U_1$ là một tương đương đồng luân, $\omega_E$ thu hẹp thành $0$ trên $U_1$. Theo dãy khớp của cặp $(P, U_1)$, nó đến từ một lớp $\bar\omega_1 \in H^k(P, U_1)$. Theo cùng cách, $\omega_F$ đến từ $\bar\omega_2 \in H^l(P, U_2)$. Tích tương đối $\bar\omega_1 \cup \bar\omega_2$ của @eq:cup-relative nằm trong $H^{k+l}(P, U_1 \cup U_2) = H^{k+l}(P, P) = 0$, và nó đi tới $\omega_E \cup \omega_F$. Vậy
$$ 0 = \omega_E \, \omega_F = x^{k+l} + \sum_{m \geq 1} \pi^* \Big( \sum_{i + j = m} w_i(E) \, w_j(F) \Big) \, x^{k+l-m} . $$
Đây là một hệ thức có dạng của @prop:swhc-relation cho $G$, phân thớ có hạng $k + l$. Theo tính duy nhất, các hệ số của nó là các lớp $w_m(G)$.
:::

Phân thớ tầm thường $\varepsilon^n$ được kéo lùi từ một điểm, và $H^i(\text{điểm}) = 0$ với $i > 0$. Vậy $w(\varepsilon^n) = 1$, và $w(E \oplus \varepsilon^n) = w(E)$. Hai phân thớ $E$ và $E'$ là *đẳng cấu ổn định* nếu $E \oplus \varepsilon^n \cong E' \oplus \varepsilon^m$ với một cặp số $n$ và $m$ nào đó. Các phân thớ đẳng cấu ổn định có cùng lớp toàn phần.

::: corollary cor:swhc-sections (Lát cắt) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có các lớp Stiefel-Whitney"}
Cho $E$ là một phân thớ hạng $k$ trên một không gian Hausdorff paracompact $X$, với $m$ lát cắt độc lập tại mỗi điểm. Khi đó $w_i(E) = 0$ với $i > k - m$.
:::

::: proof
Gần một điểm $x_0$, ta thêm vào $m$ lát cắt đó $k - m$ lát cắt địa phương là hằng trong một tầm thường hóa, sao cho chúng cùng tạo thành một khung tại $x_0$, do đó tạo thành một khung gần $x_0$. Trong khung này, không gian sinh bởi $m$ lát cắt là một không gian con tọa độ. Vậy các lát cắt sinh ra một phân thớ con $F \cong \varepsilon^m$. Với một mêtric (@prop:clsp-metric), $E \cong F^\perp \oplus \varepsilon^m$. Vậy $w(E) = w(F^\perp)$, và $F^\perp$ có hạng $k - m$.
:::

::: example ex:swhc-mobius (Dải Möbius) {lean="none: Mathlib không có các lớp Stiefel-Whitney"}
Theo @prop:vbd-tautological-mobius, dải Möbius là phân thớ tự nhiên $\gamma^1_1$ trên $\mathbb{R}P^1 = S^1$. Nó là phân thớ kéo lùi của $\gamma$ theo phép bao hàm $\mathbb{R}P^1 \to \mathbb{R}P^\infty$. Vậy $w(\gamma^1_1) = 1 + \alpha$, trong đó $\alpha$ là lớp khác không của $H^1(S^1)$. Theo cùng cách, $w(\gamma^1_n) = 1 + \alpha$ trên $\mathbb{R}P^n$. Dải này không tầm thường, vì một phân thớ tầm thường có $w = 1$. Tổng $\gamma^1_n \oplus \gamma^1_n$ có $w = (1 + \alpha)^2 = 1 + \alpha^2$, và lớp này khác $1$ khi $n \geq 2$. Vậy tổng này không tầm thường trên $\mathbb{R}P^2$, mặc dù nó tầm thường trên $\mathbb{R}P^1$.
:::

::: check chk:swhc-classes

1. Cho $E = \varepsilon^k$ trên $X$. Không gian $P(E)$ là gì, và hệ thức của @prop:swhc-relation là gì?
2. Trên $\mathbb{R}P^2$, hãy tính $w(\gamma^1_2 \oplus \gamma^1_2 \oplus \gamma^1_2)$.
3. Vì sao chứng minh của công thức Whitney cần các tập mở $U_1$ và $U_2$, chứ không phải các tập đóng $P(E)$ và $P(F)$?
:::

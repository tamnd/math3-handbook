---
title: "Phép đối xạ và phép đối cực"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/07-fprj-polarities.md
source_hash: "6cbf759a"
translator: agent
reviewed_by: ""
---

Trong mục này, $V$ là một không gian vectơ trên $D$ có số chiều hữu hạn $n$. Một không gian con của $\mathbf{P}(V)$ là một không gian con của $V$ (@prop:vebl-linear-dimension), và ta tính cả $0$ và $V$.

::: definition def:fprj-correlation (Phép đối xạ và phép đối cực) {lean="none: this library has not stated it yet"}
Một **phép đối xạ của không gian xạ ảnh** $\mathbf{P}(V)$ là một song ánh $\pi$ từ tập các không gian con của $V$ lên chính tập này sao cho $U \subseteq W$ khi và chỉ khi $\pi(W) \subseteq \pi(U)$. Một **phép đối cực của không gian xạ ảnh** là một phép đối xạ $\pi$ với $\pi(\pi(U)) = U$ với mỗi $U$. Một điểm $P$ là một điểm tuyệt đối của $\pi$ nếu $P \subseteq \pi(P)$.
:::

Một phép đối xạ đảo ngược quan hệ bao hàm, nên nó biến $0$ thành $V$, các điểm thành các siêu phẳng, và các đường thẳng thành các không gian con có đối chiều $2$. Như vậy, phép đối xạ biến sự [[projective-duality|đối ngẫu]] giữa các điểm và các siêu phẳng thành một ánh xạ.

## Không gian đối ngẫu

Các ánh xạ tuyến tính $\varphi \colon V \to D$ tạo thành không gian đối ngẫu $V^*$. Ở đây $(\varphi + \psi)(x) = \varphi(x) + \psi(x)$ và $(\lambda\varphi)(x) = \lambda\varphi(x)$, nên $V^*$ là một không gian vectơ trái trên $D$. Một không gian trái trên $D$ là một không gian phải trên [[opposite-ring|vành đối]] $D^{\mathrm{op}}$, với $\varphi \cdot \lambda = \lambda\varphi$ (@prop:lmod-right-is-left). Nếu $e_1, \dots, e_n$ là một cơ sở của $V$, thì các ánh xạ tọa độ $e_1^*, \dots, e_n^*$ tạo thành một cơ sở của $V^*$. Vậy $\dim V^* = n$. Với một không gian con $U$ của $V$ và một không gian con $W$ của $V^*$, đặt
$$ U^{\circ} = \{\varphi \in V^* : \varphi(U) = 0\}, \qquad W^{\circ} = \{x \in V : \varphi(x) = 0 \text{ với mọi } \varphi \in W\} . $$

::: lemma lem:fprj-annihilator (Linh hóa tử) {lean="none: Mathlib has Submodule.dualAnnihilator for modules over a commutative ring; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Ta có $\dim U^{\circ} = n - \dim U$ và $\dim W^{\circ} = n - \dim W$. Ánh xạ $U \mapsto U^{\circ}$ là một song ánh từ các không gian con của $V$ lên các không gian con của $V^*$, ánh xạ ngược của nó là $W \mapsto W^{\circ}$, và cả hai ánh xạ đều đảo ngược quan hệ bao hàm.
:::

::: proof
*Công thức thứ nhất.* Cho $e_1, \dots, e_k$ là một cơ sở của $U$, và mở rộng nó thành một cơ sở $e_1, \dots, e_n$ của $V$ (@thm:vebl-basis). Khi đó $\sum_i \lambda_ie_i^*$ triệt tiêu trên $U$ khi và chỉ khi $\lambda_1 = \dots = \lambda_k = 0$. Vậy $U^{\circ}$ có cơ sở $e_{k+1}^*, \dots, e_n^*$.

*Công thức thứ hai.* Cho $\varphi_1, \dots, \varphi_m$ là một cơ sở của $W$, và đặt $\Phi(x) = (\varphi_1(x), \dots, \varphi_m(x))$. Đây là một ánh xạ tuyến tính $V \to D^m$ có hạt nhân $W^{\circ}$. Giả sử ảnh $I$ của nó không phải là $D^m$. Theo công thức thứ nhất cho $D^m$, có một hàng khác $0$ $(\lambda_1, \dots, \lambda_m)$ triệt tiêu trên $I$. Khi đó $\sum_i \lambda_i\varphi_i(x) = 0$ với mọi $x$, và điều này sai, vì các $\varphi_i$ độc lập. Vậy $\Phi$ là toàn ánh, và $\dim W^{\circ} = n - m$.

*Song ánh.* Ta có $U \subseteq (U^{\circ})^{\circ}$, và theo hai công thức, cả hai không gian đều có số chiều $\dim U$. Vậy chúng bằng nhau. Tương tự, $(W^{\circ})^{\circ} = W$. Theo định nghĩa, cả hai ánh xạ đều đảo ngược quan hệ bao hàm.
:::

Với một phép đối xạ $\pi$, ánh xạ $U \mapsto \pi(U)^{\circ}$ bảo toàn quan hệ bao hàm, nên định lý cơ bản áp dụng được cho nó.

## Các dạng nửa song tuyến

Một phản tự đẳng cấu của $D$ là một song ánh $\sigma \colon D \to D$ với $\sigma(\alpha + \beta) = \sigma(\alpha) + \sigma(\beta)$ và $\sigma(\alpha\beta) = \sigma(\beta)\sigma(\alpha)$. Cùng ánh xạ đó là một đẳng cấu từ $D$ lên $D^{\mathrm{op}}$. Nếu $D$ là một trường, thì một phản tự đẳng cấu của $D$ là một tự đẳng cấu. Trên các quaternion, $\alpha \mapsto \bar\alpha$ là một phản tự đẳng cấu.

Một dạng nửa song tuyến cho một phản tự đẳng cấu $\sigma$ là một ánh xạ $B \colon V \times V \to D$ cộng tính theo từng biến và có
$$ B(x\alpha, y\beta) = \sigma(\alpha)\,B(x, y)\,\beta . $$
Với $\sigma = 1$ trên một trường, đây là một [[bilinear-form|dạng song tuyến tính]]. Với một không gian con $U$, đặt $U^{\perp} = \{y \in V : B(x, y) = 0 \text{ với mọi } x \in U\}$. Dạng này không suy biến nếu không có $x \ne 0$ nào thỏa $B(x, V) = 0$. Trên $D^n$, với $G_{ij} = B(e_i, e_j)$, ta có $B(x, y) = \sum_{i,j} \sigma(x_i)G_{ij}y_j$.

Đặt $h(x) = B(x, \cdot)$. Khi đó $h(x) \in V^*$ và $h(x\alpha) = \sigma(\alpha)h(x)$. Vậy $h$ là một ánh xạ $\sigma$-nửa tuyến tính từ $V$ vào không gian phải $V^*$ trên $D^{\mathrm{op}}$. Hạt nhân của nó là $\{x : B(x, V) = 0\}$, và $V^{\perp} = h(V)^{\circ}$. Nếu $B$ không suy biến, thì $h$ là đơn ánh, nên $\dim h(V) = n$, $h(V) = V^*$, và $V^{\perp} = 0$.

::: theorem thm:fprj-correlation (Phép đối xạ đến từ các dạng) {lean="none: this library has not stated it yet"}
Cho $n = \dim V$.

1. Nếu $B$ là một dạng nửa song tuyến không suy biến trên $V$, thì $U \mapsto U^{\perp}$ là một phép đối xạ của $\mathbf{P}(V)$, và $\dim U^{\perp} = n - \dim U$.
2. Nếu $n \ge 3$, thì mỗi phép đối xạ của $\mathbf{P}(V)$ là $U \mapsto U^{\perp}$ với một dạng nửa song tuyến không suy biến $B$.
3. Nếu $n \ge 2$ và $B$ và $B'$ cho cùng một phép đối xạ, thì $B' = \lambda B$ với một $\lambda \in D^{\times}$. Dạng $\lambda B$ là nửa song tuyến cho $\alpha \mapsto \lambda\sigma(\alpha)\lambda^{-1}$.
4. Phép đối xạ của $B$ là một phép đối cực khi và chỉ khi $B$ phản xạ, tức là $B(x, y) = 0$ khi và chỉ khi $B(y, x) = 0$.
:::

::: proof
*Phần 1.* Theo đoạn văn trước định lý, $h$ là một song ánh $V \to V^*$, và $h$ và $h^{-1}$ bảo toàn số chiều của các không gian con. Ta có $U^{\perp} = h(U)^{\circ}$. Vậy $U \mapsto U^{\perp}$ là hợp thành của $U \mapsto h(U)$, ánh xạ bảo toàn quan hệ bao hàm, và của linh hóa tử, ánh xạ đảo ngược quan hệ này. Cả hai đều là song ánh, và theo @lem:fprj-annihilator, $\dim U^{\perp} = n - \dim U$.

*Phần 2.* Cho $\pi$ là một phép đối xạ, và đặt $\psi(U) = \pi(U)^{\circ}$. Khi đó $\psi$ là một song ánh từ các không gian con của $V$ lên các không gian con của $V^*$ bảo toàn quan hệ bao hàm. Vậy nó bảo toàn các xích $0 \subset U_1 \subset \dots \subset U_k$ có độ dài cực đại, và $\dim \psi(U) = \dim U$. Nó cũng bảo toàn tổng $P + Q$ của hai điểm, tức là không gian con nhỏ nhất chứa cả hai điểm. Vậy $\psi$ biến các điểm thành các điểm và mỗi đường thẳng lên một đường thẳng. Không gian phải $V^*$ trên $D^{\mathrm{op}}$ có số chiều $n \ge 3$. Theo phần 1 của @thm:fprj-fundamental, có một đẳng cấu $\sigma \colon D \to D^{\mathrm{op}}$ và một ánh xạ $\sigma$-nửa tuyến tính song ánh $h \colon V \to V^*$ với $\psi[x] = [h(x)]$. Xem như một ánh xạ $D \to D$, $\sigma$ là một phản tự đẳng cấu, và $h(x\alpha) = \sigma(\alpha)h(x)$. Đặt $B(x, y) = h(x)(y)$. Dạng này là nửa song tuyến, và nó không suy biến vì $h$ là đơn ánh. Với một điểm $[x]$, ta được $\pi[x] = \psi[x]^{\circ} = \{y : B(x, y) = 0\} = [x]^{\perp}$. Vì $U$ là không gian con nhỏ nhất chứa các điểm của nó và $\pi$ đảo ngược quan hệ bao hàm, $\pi(U)$ là giao của các $\pi[x] = [x]^{\perp}$ với $x \in U$. Giao này là $U^{\perp}$.

*Phần 3.* Hai dạng cho các ánh xạ $h$ và $h'$ với $[h(x)]^{\circ} = [x]^{\perp} = [h'(x)]^{\circ}$. Theo @lem:fprj-annihilator, $[h(x)] = [h'(x)]$ với mỗi $x \ne 0$. Theo phần 2 của @thm:fprj-fundamental, $h'(x) = h(x) \cdot \lambda = \lambda h(x)$ với một $\lambda \in D^{\times}$. Vậy $B'(x, y) = \lambda B(x, y)$. Khi đó $\lambda B(x\alpha, y\beta) = \lambda\sigma(\alpha)\lambda^{-1}\,\lambda B(x, y)\,\beta$.

*Phần 4.* Giả sử $B$ phản xạ, và cho $U$ là một không gian con. Mỗi $x \in U$ có $B(y, x) = 0$ với mọi $y \in U^{\perp}$, nên $U \subseteq (U^{\perp})^{\perp}$. Theo phần 1, cả hai đều có số chiều $\dim U$, nên chúng bằng nhau. Bây giờ giả sử $\pi$ là một phép đối cực, và giả sử $B(x, y) = 0$ với $x, y \ne 0$. Khi đó $[y] \subseteq [x]^{\perp} = \pi[x]$. Vậy $[x] = \pi(\pi[x]) \subseteq \pi[y] = [y]^{\perp}$, và $B(y, x) = 0$.
:::

## Định lý của Birkhoff và von Neumann

Một dạng nửa song tuyến được gọi là dạng Hermite nếu $B(y, x) = \sigma(B(x, y))$ với mọi $x$, $y$. Với $\sigma = 1$, một dạng Hermite là một dạng song tuyến tính đối xứng, và với $\sigma \ne 1$ trên một trường, nó là một [[hermitian-form|dạng Hermite]] theo nghĩa thông thường. Một dạng được gọi là dạng thay phiên nếu $B(x, x) = 0$ với mọi $x$. Các dạng Hermite và các dạng thay phiên là phản xạ. Định lý nói rằng, sai khác một thừa số, không có dạng phản xạ không suy biến nào khác.

::: theorem thm:fprj-birkhoff-von-neumann (Các dạng phản xạ) {lean="none: this library has not stated it yet"}
Giả sử $2 \le \dim V < \infty$, và cho $B$ là một dạng nửa song tuyến phản xạ không suy biến trên $V$ cho phản tự đẳng cấu $\sigma$.

1. Nếu $B(x, x) = 0$ với mọi $x$, thì $D$ là một trường, $\sigma = 1$, $B$ là một dạng song tuyến tính thay phiên, và $\dim V$ chẵn.
2. Nếu $\delta = B(x_0, x_0) \ne 0$ với một $x_0$ nào đó, thì $B' = \delta^{-1}B$ là một dạng Hermite cho phản tự đẳng cấu $\sigma'(\alpha) = \delta^{-1}\sigma(\alpha)\delta$, và $\sigma'^2 = 1$.
:::

Đây là **định lý Birkhoff-von Neumann về phép đối cực**. Cùng với @thm:fprj-correlation, định lý này nói rằng: với $\dim V \ge 3$, mỗi phép đối cực của $\mathbf{P}(V)$ là $U \mapsto U^{\perp}$ với một dạng thay phiên hoặc với một dạng Hermite.

::: proof
*Một thừa số.* Đặt $h(x) = B(x, \cdot)$ và $\tilde h(x) = \sigma^{-1}(B(\cdot, x))$. Vì $\sigma^{-1}$ đảo ngược thứ tự của các tích, $\tilde h(x)(y\beta) = \sigma^{-1}(\sigma(\beta)B(y, x)) = \tilde h(x)(y)\beta$. Vậy $\tilde h(x) \in V^*$. Tương tự, $\tilde h(x\alpha) = \sigma^{-1}(\alpha)\tilde h(x)$, nên $\tilde h$ là $\sigma^{-1}$-nửa tuyến tính vào $D^{\mathrm{op}}$-không gian $V^*$. Hạt nhân của nó là $V^{\perp} = 0$. Vì $B$ phản xạ, $h(x)$ và $\tilde h(x)$ có cùng hạt nhân $[x]^{\perp}$, nên theo @lem:fprj-annihilator, $[h(x)] = [\tilde h(x)]$. Theo phần 2 của @thm:fprj-fundamental, có $c \in D^{\times}$ với $\tilde h(x) = c\,h(x)$ với mọi $x$. Vậy $\sigma^{-1}(B(y, x)) = cB(x, y)$, và với $\varepsilon = \sigma(c)$,
$$ B(y, x) = \sigma(B(x, y))\,\varepsilon \quad \text{với mọi } x, y \in V . $$ {#eq:fprj-epsilon}

*Phần 1.* Từ $0 = B(x + y, x + y)$, ta được $B(y, x) = -B(x, y)$. Vì $B$ không suy biến, có $x$, $y$ với $B(x, y) = 1$, và khi đó $B(y, x) = -1$. Với $\alpha, \beta \in D$, ta được $-\sigma(\beta)\alpha = B(y\beta, x\alpha) = -B(x\alpha, y\beta) = -\sigma(\alpha)\beta$. Với $\beta = 1$, điều này cho $\sigma(\alpha) = \alpha$. Vậy $\alpha\beta = \sigma(\alpha\beta) = \sigma(\beta)\sigma(\alpha) = \beta\alpha$, và $D$ là một trường. Bây giờ $B$ là một dạng song tuyến tính thay phiên không suy biến, và theo @thm:form-symplectic-basis, $\dim V$ chẵn.

*Phần 2.* Với $x = y = x_0$, @eq:fprj-epsilon cho $\delta = \sigma(\delta)\varepsilon$, nên $\varepsilon = \sigma(\delta)^{-1}\delta$. Ánh xạ $\sigma'$ là một phản tự đẳng cấu, và $B'(x\alpha, y\beta) = \delta^{-1}\sigma(\alpha)\delta\,\delta^{-1}B(x, y)\,\beta = \sigma'(\alpha)B'(x, y)\beta$. Theo @eq:fprj-epsilon,
$$ B'(y, x) = \delta^{-1}\sigma(B(x, y))\,\sigma(\delta)^{-1}\delta = \delta^{-1}\sigma(\delta^{-1}B(x, y))\,\delta = \sigma'(B'(x, y)) . $$
Vậy $B'$ là Hermite. Ta dùng điều này hai lần và được $B'(x, y) = \sigma'^2(B'(x, y))$. Vì $B'(x_0, x_0\alpha) = \alpha$, điều này cho $\sigma'^2(\alpha) = \alpha$ với mọi $\alpha$.
:::

Chứng minh này không chia cho $2$. Trong đặc số $2$, một dạng thay phiên cũng đối xứng, vì $-1 = 1$.

@fig:fprj-polarity cho thấy hai phép đối cực. Trong mặt phẳng thực, dạng $x_1y_1 + x_2y_2 - x_3y_3$ biến điểm $(p, q)$ của bản đồ $x_3 = 1$ thành đường thẳng $px + qy = 1$. Các điểm tuyệt đối tạo thành đường tròn $x^2 + y^2 = 1$.

::: figure fig:fprj-polarity {fig=g25-fprj-polarity width=0.95}
Bên trái: phép đối cực của mặt phẳng thực cho đường tròn $x^2 + y^2 = 1$. Một điểm $P$ ở ngoài đường tròn được biến thành đường thẳng qua hai tiếp điểm của các tiếp tuyến kẻ từ $P$. Một điểm $Q$ ở trong đường tròn được biến thành một đường thẳng không cắt đường tròn. Bên phải: với một dạng thay phiên trên $F^4$ trên một trường $F$, mỗi điểm $P$ của $\mathbf{P}^3(F)$ nằm trên mặt phẳng đối cực $P^{\perp}$ của nó. Nếu $Q \ne P$ là một điểm của $P^{\perp}$, thì $P$ là một điểm của $Q^{\perp}$, và hai mặt phẳng cắt nhau theo đường thẳng $PQ$.
:::

::: example ex:fprj-polarity-small (Các phép đối cực nhỏ)
Trên $\mathbb{F}_2$, cho $B(x, y) = x_1y_1 + x_2y_2 + x_3y_3$. Khi đó $B(x, x) = (x_1 + x_2 + x_3)^2$, nên các điểm tuyệt đối là ba điểm của đường thẳng $x_1 + x_2 + x_3 = 0$. Trên $\mathbb{F}_4$, cho $\sigma(\alpha) = \alpha^2$ và $B(x, y) = \sum_i x_i^2y_i$. Dạng này là Hermite, và các điểm tuyệt đối là các nghiệm của $x_1^3 + x_2^3 + x_3^3 = 0$. Chương trình tìm được $9$ điểm như vậy. Trên $\mathbb{F}_q$, dạng $x_1y_2 - x_2y_1 + x_3y_4 - x_4y_3$ là thay phiên, nên mọi điểm của $\mathbf{P}^3(\mathbb{F}_q)$ là điểm tuyệt đối: $15$ điểm với $q = 2$ và $40$ điểm với $q = 3$.
:::

::: check chk:fprj-polarities
1. Với dạng $x_1y_1 + x_2y_2 + x_3y_3$ trên $\mathbb{F}_2$, hãy tìm đường đối cực của $[1 : 1 : 1]$. Điểm này có phải là điểm tuyệt đối không?
2. Vì sao không có phép đối cực nào của $\mathbf{P}^2(D)$ đến từ một dạng thay phiên?
3. Trên $\mathbb{C}$, cho $B(x, y) = \sum_i \bar x_iy_i$. $B$ có phải là một dạng Hermite không, và phép đối cực của nó có điểm tuyệt đối không?
:::

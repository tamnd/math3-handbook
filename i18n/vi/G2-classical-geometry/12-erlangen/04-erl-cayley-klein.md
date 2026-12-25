---
title: Các hình học Cayley-Klein
source: content/G2-classical-geometry/12-erlangen/04-erl-cayley-klein.md
source_hash: "fc7ccdda"
translator: agent
reviewed_by: ""
---

Trong Chương 10, phép chiếu xuyên tâm $\kappa(x) = (x_1 / x_3, x_2 / x_3)$ biến $\mathbf{H}^2$ lên đĩa đơn vị mở và biến các đường thẳng của nó thành các dây cung (@sec:hyb-parallels). Bây giờ ta đọc hình ảnh này bên trong $\mathbb{RP}^2$, với một khoảng cách được làm từ một tỉ số kép. Cayley tìm ra khoảng cách này năm 1859 [@cayley1859], và năm 1871 Klein nhận ra rằng nó cho mặt phẳng hyperbolic [@klein1871].

Trong suốt mục này, $\langle x, y \rangle = x_1 y_1 + x_2 y_2 - x_3 y_3$ là dạng Lorentz và $J = \operatorname{diag}(1, 1, -1)$ là ma trận của nó. Cônic $C = \{[x] : \langle x, x \rangle = 0\}$ của @def:pmap-projective-conic là đường tròn đơn vị của bản đồ $z \ne 0$. Nó không có điểm nào trên đường thẳng $z = 0$, vì $x_3 = 0$ và $x_1^2 + x_2^2 = 0$ cho $x = 0$.

::: definition def:erl-klein-model (Mô hình Klein)
**Mô hình Klein** của mặt phẳng hyperbolic là đĩa đơn vị mở $D = \{[x] \in \mathbb{RP}^2 : \langle x, x \rangle < 0\}$, tức là $\{u \in \mathbb{R}^2 : |u| < 1\}$ trong bản đồ. Các đường thẳng của nó là các dây cung, tức là các tập khác rỗng $D \cap \ell$ với $\ell$ là đường thẳng của $\mathbb{RP}^2$. Các chuyển động của nó là các phép biến đổi xạ ảnh của $\mathbb{RP}^2$ biến $C$ lên chính nó.
:::

::: lean def:erl-klein-model
:::

Một đường thẳng qua một điểm $P$ của $D$ cắt đường tròn $C$ tại đúng hai điểm, là hai đầu mút của nó. Khoảng cách của hai điểm dùng hai đầu mút của dây cung qua chúng, như trong @fig:erl-klein-model.

::: definition def:erl-cayley-klein-distance (Khoảng cách Cayley-Klein) {lean="none: định nghĩa dùng tỉ số kép của bốn điểm trên một đường thẳng trong mặt phẳng xạ ảnh, mà thư viện này chưa định nghĩa"}
Cho $P \ne Q$ là các điểm của $D$, và cho $A$ và $B$ là hai điểm mà đường thẳng $PQ$ cắt $C$. **Khoảng cách Cayley-Klein** của $P$ và $Q$ là
$$d_K(P, Q) = \tfrac12 \left| \log (A, B; P, Q) \right|,$$
và $d_K(P, P) = 0$.
:::

Đổi chỗ $A$ và $B$ thì tỉ số kép được nghịch đảo (@thm:pmap-six-values), điều này chỉ đổi dấu của lôgarit, nên $d_K$ không phụ thuộc vào cách đặt tên hai đầu mút. Nếu $A, P, Q, B$ nằm theo thứ tự này với các tọa độ $a < p < q < b$ dọc theo đường thẳng, thì theo @lem:pmap-cross-ratio-coordinates
$$(A, B; P, Q) = \frac{(p - a)(b - q)}{(b - p)(q - a)},$$
một số nằm giữa $0$ và $1$. Khi $Q$ tiến về $B$, thừa số $b - q$ dần tới $0$, và khoảng cách tăng không bị chặn.

::: figure fig:erl-klein-model {fig=g2-erl-klein-model width=0.55}
Mô hình Klein. Dây cung qua $P = (-0.2, 0.1)$ và $Q = (0.5, 0.3)$ có hai đầu mút $A$ và $B$ trên đường tròn $C$. Tỉ số kép $(A, B; P, Q)$ bằng $0.196$, nên $d_K(P, Q) = \tfrac12 \left| \log 0.196 \right| = 0.815$.
:::

::: theorem thm:erl-klein-distance (Khoảng cách Klein là khoảng cách hyperbolic) {lean="none: phát biểu dùng khoảng cách Cayley-Klein, mà thư viện này chưa định nghĩa"}
Với mọi $x$ và $y$ thuộc $\mathbf{H}^2$, $d(x, y) = d_K(\kappa(x), \kappa(y))$.
:::

::: proof
Điểm $\kappa(x)$ là điểm $[x]$ của $\mathbb{RP}^2$ trong bản đồ. Vậy với $A$ thuộc $\mathrm{O}^+(2,1)$, $\kappa(A x) = f_A(\kappa(x))$, trong đó $f_A$ là phép biến đổi xạ ảnh của $A$. Vì $\langle A x, A x \rangle = \langle x, x \rangle$, $f_A$ biến $C$ lên $C$. Vậy nó biến đường thẳng qua $\kappa(x)$ và $\kappa(y)$ cùng hai đầu mút của nó thành đường thẳng qua $\kappa(A x)$ và $\kappa(A y)$ cùng hai đầu mút của nó. Theo @thm:pmap-cross-ratio-invariant,
$$d_K(\kappa(A x), \kappa(A y)) = d_K(\kappa(x), \kappa(y)).$$
Vế trái $d(x, y)$ cũng là bất biến. Do đó theo phần 1 của @prop:erl-invariants-pairs, ta có thể giả sử $x = e_3$ và $y = (\sinh t, 0, \cosh t)$ với $t = d(x, y) > 0$. Khi đó $\kappa(x) = (0, 0)$ và $\kappa(y) = (\tanh t, 0)$. Dây cung là trục thứ nhất, với hai đầu mút tại các tọa độ $a = -1$ và $b = 1$, và
$$(A, B; P, Q) = \frac{(0 + 1)(1 - \tanh t)}{(1 - 0)(\tanh t + 1)} = \frac{\cosh t - \sinh t}{\cosh t + \sinh t} = e^{-2t}.$$
Vậy $d_K(\kappa(x), \kappa(y)) = \tfrac12 \cdot 2t = t$.
:::

Từ điểm gốc, công thức có dạng $d_K(0, u) = \operatorname{artanh} |u|$. Vậy điểm $(\tfrac12, 0)$ cách tâm một khoảng $\operatorname{artanh} \tfrac12 = \tfrac12 \log 3 \approx 0.549$.

::: theorem thm:erl-klein-isometric (Mô hình Klein là mặt phẳng hyperbolic) {lean="none: phát biểu dùng khoảng cách Cayley-Klein, mà thư viện này chưa định nghĩa"}
1. Ánh xạ $\kappa$ là một song ánh từ $\mathbf{H}^2$ lên $D$. Nó biến mỗi đường thẳng của $\mathbf{H}^2$ lên một dây cung, và mỗi dây cung là ảnh của một đường thẳng.
2. Một phép biến đổi xạ ảnh $f$ của $\mathbb{RP}^2$ biến $C$ lên chính nó khi và chỉ khi $f = f_A$ với một $A$ nào đó thuộc $\mathrm{O}^+(2,1)$, và $A$ là duy nhất.
3. Vậy $\kappa$ là một phép đẳng cự từ $\mathbf{H}^2$ lên $(D, d_K)$, và nó mang các phép đẳng cự của $\mathbf{H}^2$ tới các chuyển động của mô hình Klein.
:::

::: proof
1. Nghịch đảo của $\kappa$ là $u \mapsto (u_1, u_2, 1) / \sqrt{1 - |u|^2}$. Đường thẳng $L_n$ với $n$ kiểu không gian (@prop:hyb-line-normal) là tập các điểm với $\langle x, n \rangle = 0$, và nó được biến thành $D \cap \ell$ với $\ell$ là đường thẳng gồm các điểm $[x]$ với $n_1 x_1 + n_2 x_2 - n_3 x_3 = 0$. Ngược lại, cho $\ell$ là đường thẳng $\alpha u + \beta v = \gamma$ của bản đồ cắt $D$. Khoảng cách $|\gamma| / \sqrt{\alpha^2 + \beta^2}$ từ $0$ tới nó nhỏ hơn $1$, nên $n = (\alpha, \beta, \gamma)$ là kiểu không gian, và $D \cap \ell = \kappa(L_n)$. Đường thẳng $z = 0$ không cắt $D$.
2. Ta đã thấy mỗi $f_A$ với $A$ thuộc $\mathrm{O}(2,1)$ giữ $C$. Ngược lại, cho $f = f_M$ giữ $C$, và đặt $S = M^{\mathsf T} J M$. Khi đó $x^{\mathsf T} S x = \langle M x, M x \rangle = 0$ với $x = (\cos \theta, \sin \theta, 1)$ và mọi $\theta$. Với $\cos^2 \theta = (1 + \cos 2\theta)/2$ và $\sin^2 \theta = (1 - \cos 2\theta)/2$, điều này viết thành
$$\tfrac12 (s_{11} + s_{22}) + s_{33} + \tfrac12 (s_{11} - s_{22}) \cos 2\theta + s_{12} \sin 2\theta + 2 s_{13} \cos \theta + 2 s_{23} \sin \theta = 0.$$
Các hàm $1$, $\cos \theta$, $\sin \theta$, $\cos 2\theta$ và $\sin 2\theta$ độc lập tuyến tính, nên $s_{12} = s_{13} = s_{23} = 0$ và $s_{11} = s_{22} = -s_{33} = \lambda$, tức là $S = \lambda J$. Ở đây $\lambda \ne 0$ vì $M$ khả nghịch. Dạng $S$ tương đẳng với $J$, nên theo @thm:form-sylvester nó có một bình phương âm, trong khi $\lambda J$ với $\lambda < 0$ có hai. Vậy $\lambda > 0$, và $A = \pm M / \sqrt{\lambda}$ thỏa mãn $A^{\mathsf T} J A = J$ và $f_A = f_M$. Chọn dấu sao cho $a_{33} > 0$; khi đó $A$ thuộc $\mathrm{O}^+(2,1)$ theo @lem:hyb-keep-sheet. Nếu cũng có $f_{A'} = f_A$ với $A'$ thuộc $\mathrm{O}^+(2,1)$, thì $A' = c A$, $c^2 = 1$, và dấu của $a_{33}$ cho $c = 1$.
3. Điều này suy ra từ @thm:erl-klein-distance, phần 2 và @thm:hyb-isometries.
:::

Vậy hình học hyperbolic là hình học của mặt phẳng xạ ảnh với một cônic cố định, mà Cayley gọi là cái tuyệt đối. Các đường thẳng là thật trong mô hình Klein, nhưng các góc thì không: hai dây cung gặp nhau theo góc thật chỉ ở tâm. Chương 11 vẽ cùng mặt phẳng này trong đĩa Poincaré, nơi các góc là thật nhưng các đường thẳng là các cung tròn. Ánh xạ từ mô hình Klein sang đĩa Poincaré là $u \mapsto u / (1 + \sqrt{1 - |u|^2})$, như @exr:erl-klein-to-poincare chỉ ra. @fig:erl-klein-disc so sánh hai hình vẽ.

::: figure fig:erl-klein-disc {fig=g2-erl-klein-disc width=0.9}
Cùng ba đường thẳng của $\mathbf{H}^2$ qua một điểm $P$, và một đường thẳng thứ tư không cắt chúng, trong mô hình Klein (trái) và trong đĩa Poincaré của Chương 11 (phải). Trong đĩa Poincaré, các đường thẳng là các cung của các đường tròn gặp biên theo góc vuông. Các đầu mút trên đường tròn biên là như nhau trong cả hai.
:::

## Mặt phẳng eliptic và mặt phẳng Euclid

Cách dựng của Cayley cũng làm được với các cônic khác. Cônic $x_1^2 + x_2^2 + x_3^2 = 0$ không có điểm thực nào, nhưng mỗi đường thẳng thực cắt nó tại hai điểm phức. Khi đó tỉ số kép là một số phức, và acgumen của nó cho khoảng cách của mặt phẳng eliptic (@def:sph-elliptic-plane).

::: proposition prop:erl-elliptic-cayley-klein (Khoảng cách eliptic dưới dạng một tỉ số kép) {lean="none: phát biểu dùng tỉ số kép của các điểm phức, mà thư viện này chưa định nghĩa"}
Cho $P = [x]$ và $Q = [y]$ là hai điểm phân biệt của $\mathbb{RP}^2$, có khoảng cách eliptic $\theta = \arccos \left( |x \cdot y| / (|x|\,|y|) \right)$. Đường thẳng $PQ$ cắt cônic $x_1^2 + x_2^2 + x_3^2 = 0$ tại hai điểm phức $A$ và $B$, và $(A, B; P, Q) = e^{\pm 2 i \theta}$. Vậy $\theta = \tfrac12 \left| \arg (A, B; P, Q) \right|$, với acgumen thuộc $(-\pi, \pi]$.
:::

::: proof
Co giãn $x$ và $y$ thành các vectơ đơn vị với $x \cdot y \ge 0$, và cho $e = x$ và $f$ là một cơ sở trực chuẩn của bao tuyến tính của chúng với $y = \cos \theta \, e + \sin \theta \, f$, trong đó $0 < \theta \le \pi/2$. Các điểm của đường thẳng trên $\mathbb{C}$ là $[e + w f]$ với $w$ thuộc $\mathbb{C}$, và $[f]$. Khi đó $P$ có tọa độ $w = 0$, và $Q$ có $w = \tan \theta$, hoặc $\infty$ nếu $\theta = \pi/2$. Điểm $[e + w f]$ nằm trên cônic khi $(e + w f) \cdot (e + w f) = 1 + w^2 = 0$, tức là $w = \pm i$, còn $[f]$ thì không. Với $a = i$ và $b = -i$, @lem:pmap-cross-ratio-coordinates, bổ đề đúng trên mọi trường, cho
$$(A, B; P, Q) = \frac{(0 - i)(\tan \theta + i)}{(0 + i)(\tan \theta - i)} = -\frac{\sin \theta + i \cos \theta}{\sin \theta - i \cos \theta} = -\frac{i e^{-i\theta}}{-i e^{i\theta}} = e^{-2 i \theta}.$$
Với $\theta = \pi/2$, các thừa số chứa $\infty$ bị bỏ đi và giá trị là $(0 - i)/(0 + i) = -1 = e^{-i\pi}$. Đổi chỗ $A$ và $B$ cho $e^{2 i \theta}$.
:::

Cayley viết hai trường hợp thành một công thức. Khoảng cách là một hằng số nhân với lôgarit của một tỉ số kép với cái tuyệt đối, với hệ số $\tfrac12$ cho mặt phẳng hyperbolic và $\tfrac{1}{2i}$ cho mặt phẳng eliptic. Mặt phẳng Euclid khớp với sơ đồ này như một giới hạn, khi cái tuyệt đối lùi ra vô cực.

::: proposition prop:erl-euclidean-limit (Mặt phẳng Euclid như một giới hạn) {lean="none: thư viện này chưa phát biểu kết quả này"}
Với $R > 0$, đặt $d_R(P, Q) = \tfrac{R}{2} \left| \log (A, B; P, Q) \right|$, trong đó $A$ và $B$ là hai đầu mút của dây cung $PQ$ trên đường tròn $|u| = R$. Với các điểm cố định $P$ và $Q$ của $\mathbb{R}^2$, $d_R(P, Q) \to |PQ|$ khi $R \to \infty$.
:::

::: proof
Cho $R > c = \max(|P|, |Q|)$, và dùng tọa độ độ dài cung trên đường thẳng, với $a < p < q < b$ và $\delta = q - p = |PQ|$. Khi đó
$$-\log (A, B; P, Q) = \log \frac{q - a}{p - a} + \log \frac{b - p}{b - q} = \log \Big(1 + \frac{\delta}{p - a}\Big) + \log \Big(1 + \frac{\delta}{b - q}\Big).$$
Ở đây $p - a = |PA|$ và $b - q = |QB|$ nằm giữa $R - c$ và $R + c$, vì $A$ và $B$ nằm trên đường tròn bán kính $R$. Vậy $R / (p - a) \to 1$, và vì $\log(1 + s) / s \to 1$ khi $s \to 0$, số hạng thứ nhất nhân với $R/2$ dần tới $\delta / 2$. Số hạng thứ hai cũng vậy, và tổng dần tới $\delta$.
:::

Ánh xạ $u \mapsto u / R$ giữ tỉ số kép, nên đĩa bán kính $R$ với $d_R$ là mặt phẳng hyperbolic với mọi khoảng cách được nhân với $R$. Theo @thm:pdh-area-defect, diện tích của một tam giác của $\mathbf{H}^2$ bằng độ hụt của nó, nên trong mặt phẳng đã co giãn một tam giác có tổng các góc $\pi - \text{diện tích} / R^2$. Khi $R$ tăng, các độ hụt dần tới $0$ và hình học của một miền cố định dần tới hình học Euclid. Cũng vậy, mặt cầu bán kính $R$ dần tới mặt phẳng.

::: check chk:erl-cayley-klein
1. Hãy tìm $d_K(0, (0.6, 0))$ trong mô hình Klein.
2. Ánh xạ $u \mapsto -u$ của đĩa có phải là một chuyển động của mô hình Klein không? Ma trận nào của $\mathrm{O}^+(2,1)$ cho nó?
3. Hãy tìm khoảng cách eliptic của $[1 : 0 : 0]$ và $[1 : 1 : 0]$, và tỉ số kép của @prop:erl-elliptic-cayley-klein.
:::

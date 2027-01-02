---
title: "Nhóm trơn và đa tạp"
source: content/A11-algebraic-groups/01-affine-group-schemes/07-agsc-varieties.md
source_hash: "37a3254e"
translator: agent
reviewed_by: ""
---

Trong mục này $k$ đóng đại số. Một *nhóm đại số afin* là một đa tạp afin $X$ với một luật nhóm mà phép nhân $m \colon X \times X \to X$ và phép lấy nghịch đảo $i \colon X \to X$ là các ánh xạ đa thức. Một đồng cấu giữa các nhóm như vậy là một ánh xạ đa thức đồng thời là một đồng cấu nhóm.

## Hàm trên một đại số rút gọn

Cho $A$ là một $k$-đại số hữu hạn sinh rút gọn, và viết $A = P/J$ với $P = k[x_1, \dots, x_N]$. Vì $A$ rút gọn, $J$ là một iđêan căn. Đặt $X = V(J) \subseteq k^N$. Theo @prop:nlst-varieties, $J = I(X)$, nên $A$ là [[coordinate-ring|vành tọa độ]] $k[X]$. Một đồng cấu $A \to k$ được xác định bởi các giá trị $a_i$ của các $x_i$, và một đồng cấu như vậy tồn tại khi và chỉ khi mọi phần tử của $J$ triệt tiêu tại $a$. Vậy các điểm của $X$ là các đồng cấu $A \to k$. Nếu $f \in A$ triệt tiêu tại mọi điểm của $X$, thì một đại diện của $f$ nằm trong $I(V(J)) = \operatorname{rad} J = J$ theo @thm:nlst-strong, nên $f = 0$. Vậy hai phần tử của $A$ có cùng giá trị tại mọi điểm thì bằng nhau.

Điều tương tự đúng cho $A \otimes A$ và $A \otimes A \otimes A$. Theo @prop:avar-product-ring, ánh xạ $\tau$ với $\tau(f \otimes f')(x, y) = f(x)f'(y)$ là một đẳng cấu $A \otimes A \cong k[X \times X]$, và theo cùng cách $A^{\otimes 3} \cong k[X \times X \times X]$. Vậy một phần tử của $A^{\otimes r}$ được xác định bởi các giá trị của nó tại các điểm của $X^r$ với $r \leq 3$. Ánh xạ tích $A \otimes A \to A$ trở thành phép hạn chế lên đường chéo, $\tau(f \otimes f')(x, x) = f(x)f'(x)$.

## Điểm và lược đồ nhóm

::: theorem thm:agsc-points (Lược đồ nhóm trơn là đa tạp) {lean="none: Mathlib has no affine algebraic groups"}
Cho $k$ đóng đại số. Hàm tử $G \mapsto G(k)$ là một tương đương từ phạm trù các lược đồ nhóm đại số trơn trên $k$ đến phạm trù các nhóm đại số afin trên $k$. Qua hàm tử này $\mathcal{O}(G) = k[G(k)]$, và một đồng cấu $\varphi$ ứng với ánh xạ đa thức có phép kéo lùi $\varphi^*$.
:::

*Kế hoạch chứng minh.* Đại số của một nhóm trơn $G$ là vành tọa độ của $G(k)$, với $\Delta$ và $S$ là các phép kéo lùi của luật nhóm. Mỗi tiên đề Hopf là một đẳng thức giữa các hàm trên $X^r$, nên ta kiểm tra tiên đề đó tại các điểm.

::: proof
*Từ lược đồ nhóm đến đa tạp.* Cho $G$ trơn với $A = \mathcal{O}(G)$. Vì $k = \overline{k}$, đại số $A$ rút gọn, và theo phần đầu của mục này $X = G(k)$ là một đa tạp afin với $k[X] = A$. Cho $g, h \in X$ và $f \in A$. Theo @eq:tnag-group-law, tích $gh$ là ánh xạ $f \mapsto \sum f_1(g)f_2(h)$, ở đó $\Delta(f) = \sum f_1 \otimes f_2$. Vậy
$$ f(gh) = \tau(\Delta(f))(g, h) , \qquad f(g^{-1}) = S(f)(g) . $$
Với $f = x_j$, điều này chỉ ra rằng các tọa độ của $gh$ và của $g^{-1}$ là các đa thức theo các tọa độ của $g$ và $h$. Vậy $m$ và $i$ là các ánh xạ đa thức với $m^* = \tau \circ \Delta$ và $i^* = S$, và $X$ là một nhóm đại số afin. Một đồng cấu $\varphi \colon G \to H$ cho đồng cấu nhóm $\varphi(k)$, $g \mapsto g \circ \varphi^*$. Đây là ánh xạ đa thức có phép kéo lùi là $\varphi^*$ theo @thm:avar-pullback.

*Từ đa tạp đến lược đồ nhóm.* Cho $X$ là một nhóm đại số afin, và $A = k[X]$, một đại số hữu hạn sinh rút gọn. Định nghĩa các đồng cấu đại số
$$ \Delta = \tau^{-1} \circ m^* \colon A \to A \otimes A , \qquad \varepsilon(f) = f(e) , \qquad S = i^* . $$
Vậy $\Delta(f)$ là phần tử có các giá trị $f(xy)$ tại $(x, y)$, và $S(f)$ là hàm $x \mapsto f(x^{-1})$. Ta kiểm tra các tiên đề tại các điểm, như phần đầu của mục này cho phép.

1. Tính đối kết hợp: $(\Delta \otimes \mathrm{id})\Delta(f)$ và $(\mathrm{id} \otimes \Delta)\Delta(f)$ nhận các giá trị $f((xy)z)$ và $f(x(yz))$ tại $(x, y, z)$. Các giá trị này bằng nhau theo luật kết hợp của $X$.
2. Đối đơn vị: $(\mathrm{id} \otimes \varepsilon)\Delta(f)$ nhận giá trị $f(xe) = f(x)$ tại $x$, và $(\varepsilon \otimes \mathrm{id})\Delta(f)$ nhận giá trị $f(ex) = f(x)$.
3. Ánh xạ đối cực: với $\Delta(f) = \sum f_1 \otimes f_2$, phần tử $\sum S(f_1)f_2$ nhận tại $x$ giá trị $\sum f_1(x^{-1})f_2(x) = f(x^{-1}x) = f(e)$, và đây là giá trị của $\varepsilon(f)1$. Luật còn lại của ánh xạ đối cực suy ra từ $f(xx^{-1}) = f(e)$ theo cùng cách.

Vậy $A$ là một đại số Hopf giao hoán. Theo phần 1 của @thm:tnag-hopf, đại số này là đại số của một lược đồ nhóm afin $G_X$; lược đồ nhóm này là lược đồ nhóm đại số, và trơn vì $A$ rút gọn. Các điểm của lược đồ nhóm này trên $k$ là các đồng cấu $A \to k$, và đó là các phép lấy giá trị tại các điểm của $X$. Tích của chúng là $f \mapsto (\mathrm{ev}_x \otimes \mathrm{ev}_y)\Delta(f) = f(xy)$, tức là phép lấy giá trị tại $xy$. Vậy $G_X(k) = X$ với tư cách nhóm.

*Cấu xạ.* Cho $G$ và $H$ trơn, với $X = G(k)$ và $Y = H(k)$. Theo phần 3 của @thm:tnag-hopf, các đồng cấu $G \to H$ là các đồng cấu đại số Hopf $\alpha \colon k[Y] \to k[X]$. Theo @thm:avar-pullback, các đồng cấu đại số $\alpha$ là các phép kéo lùi $\varphi^*$ của các ánh xạ đa thức $\varphi \colon X \to Y$. Điều kiện $\Delta_X \circ \varphi^* = (\varphi^* \otimes \varphi^*) \circ \Delta_Y$ nói tại điểm $(x, y)$ rằng $f(\varphi(xy)) = f(\varphi(x)\varphi(y))$ với mọi $f$, tức là $\varphi$ là một đồng cấu. Một đồng cấu cũng thỏa mãn $\varphi(e) = e$ và $\varphi(x^{-1}) = \varphi(x)^{-1}$, và đây là các điều kiện cho $\varepsilon$ và $S$. Vậy hàm tử là song ánh trên các cấu xạ. Mọi nhóm đại số afin $X$ là $G_X(k)$, nên hàm tử là một tương đương.
:::

Định lý không đúng nếu không có tính trơn: $\mu_p$ và $\alpha_p$ có một điểm duy nhất trên $k$ và không tầm thường.

## Nhóm con rút gọn

::: proposition prop:agsc-reduced (Lược đồ nhóm con rút gọn) {lean="none: Mathlib has no reduced subgroup scheme"}
Cho $k$ đóng đại số, $G$ là một lược đồ nhóm đại số, $A = \mathcal{O}(G)$ và $N$ là [[nilradical|căn lũy linh]] của $A$. Khi đó $N$ là một iđêan Hopf. Lược đồ nhóm con đóng $G_{\mathrm{red}} = V(N)$ là trơn, và $G_{\mathrm{red}}(R) = G(R)$ với mọi $k$-đại số rút gọn $R$. Nói riêng, $G_{\mathrm{red}}(k) = G(k)$.
:::

::: proof
Đại số $A/N$ rút gọn và hữu hạn sinh. Theo phần đầu của mục này, đại số đó là $k[X]$ với một đa tạp afin $X$, và $(A/N) \otimes (A/N) \cong k[X \times X]$ rút gọn. Hợp thành $A \to A \otimes A \to (A/N) \otimes (A/N)$ của $\Delta$ và ánh xạ thương là một đồng cấu. Đồng cấu này gửi các phần tử lũy linh đến các phần tử lũy linh, nên nó triệt tiêu $N$. Hạt nhân của ánh xạ thương là $N \otimes A + A \otimes N$, nên $\Delta(N) \subseteq N \otimes A + A \otimes N$. Đối đơn vị gửi $N$ vào vành rút gọn $k$, nên $\varepsilon(N) = 0$. Ánh xạ đối cực là một đồng cấu của đại số giao hoán $A$ (@thm:hpfm-antipode), nên $S(N) \subseteq N$. Vậy $N$ là một iđêan Hopf, và $V(N)$ là một lược đồ nhóm con đóng với đại số $A/N$ theo @prop:tnag-closed. Lược đồ nhóm con này trơn, vì $A/N$ rút gọn và $k = \overline{k}$. Một đồng cấu $A \to R$ vào một vành rút gọn triệt tiêu $N$, nên $G_{\mathrm{red}}(R) = G(R)$.
:::

::: example ex:agsc-reduced (Nhóm con rút gọn)
Với $\mu_p$ trong đặc số $p$, căn lũy linh của $k[x]/(x^p - 1)$ là $(x - 1)$, vì $(x - 1)^p = 0$ và thương là $k$. Vậy $(\mu_p)_{\mathrm{red}}$ là nhóm tầm thường. Theo cùng cách, $(\alpha_p)_{\mathrm{red}}$ và $(G_{(r)})_{\mathrm{red}}$ là tầm thường, theo @eq:agsc-frobenius-kernel.
:::

::: check chk:agsc-varieties
1. Viết $m^*$ và $i^*$ cho nhóm đại số afin $k^\times = \mathbb{G}_m(k)$, và so sánh với @prop:agsc-examples.
2. Tiên đề Hopf nào tương ứng với luật $x \cdot e = x$ trong chứng minh của @thm:agsc-points?
3. Tìm $G_{\mathrm{red}}$ với $G = \mathrm{GL}_{n,(1)}$, và tìm nhóm các điểm của nó.
:::

---
title: "Lời giải"
source: content/A11-algebraic-groups/01-affine-group-schemes/solutions.md
source_hash: "0505eaae"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:agsc-opening
1. Tất cả các ma trận đó. Với mọi $X \in \mathfrak{gl}_2$, ma trận $1 - \varepsilon X$ là một nghịch đảo, vì $(1 + \varepsilon X)(1 - \varepsilon X) = 1 - \varepsilon^2X^2 = 1$. Chúng tạo thành một không gian có số chiều $4$.
2. Viết $x = a + b\varepsilon$ với $a, b \in \mathbb{F}_3$. Khi đó $x^3 = a^3 + 3a^2b\varepsilon = a^3 = a$. Vậy $x^3 = 1$ khi và chỉ khi $a = 1$, và các nghiệm là ba phần tử $1 + b\varepsilon$.
3. Có. Trong đặc số $0$ ta có $x \cdot nx^{n-1} - n(x^n - 1) = n$, một phần tử khả nghịch, nên $x^n - 1$ không có nhân tử lặp. Theo định lý phần dư Trung Hoa, $k[x]/(x^n - 1)$ là một tích của các trường.
:::

::: answer chk:agsc-examples
1. $\Delta(x) = x \otimes x$, $\Delta(t) = t \otimes t$, $\varepsilon(x) = \varepsilon(t) = 1$, $S(x) = t$ và $S(t) = x$, vì ma trận phụ hợp của một ma trận $1 \times 1$ là $1$. Ánh xạ $x \mapsto x$, $t \mapsto x^{-1}$ là một đẳng cấu đại số Hopf lên $\mathcal{O}(\mathbb{G}_m)$, nên $\mathrm{GL}_1 = \mathbb{G}_m$.
2. Ở đây $Q^{-1} = Q$, và $S(x) = Qx^{\mathsf T}Q$ có các hàng $(x_{22}, x_{12})$ và $(x_{21}, x_{11})$. Vậy $S(x_{11}) = x_{22}$, $S(x_{12}) = x_{12}$, $S(x_{21}) = x_{21}$ và $S(x_{22}) = x_{11}$.
3. Các cặp $(\alpha, \beta)$ với $\alpha\beta = \gamma$ là $(1, \gamma)$ và $(\gamma, 1)$. Vậy $\Delta(e_\gamma) = e_1 \otimes e_\gamma + e_\gamma \otimes e_1$.
:::

::: answer chk:agsc-subgroups
1. Phần 2 nói về các hạt nhân Frobenius $G_{(r)}$. Nhóm $\mathbb{Z}/p$ là hạt nhân của $r \mapsto r^p - r$, không phải của một lũy thừa của Frobenius, và đại số $k[x]/(x^p - x)$ của nó là rút gọn.
2. $\mathbb{G}_{a,(2)}$ là hạt nhân của $r \mapsto r^{p^2}$, nên $\mathbb{G}_{a,(2)}(R) = \{ r \in R : r^{p^2} = 0 \}$. Đại số của nó là $k[x]/(x^{p^2})$, có số chiều $p^2$.
3. Phần tử $x \in R$ khác $0$, và $x^p = 0$ vì $p \geq 2$. Vậy $x \in \alpha_p(R)$.
:::

::: answer chk:agsc-representations
1. Lấy $\xi_1(1) = 1$. Khi đó $\psi(1) = (\xi_1 \otimes \mathrm{id})(1 \otimes x^2) = x^2$, nên $\psi(c) = cx^2$. Ảnh $kx^2$ là một biểu diễn con của $A$, vì $\Delta(x^2) = x^2 \otimes x^2$.
2. $V$ chứa phần tử sinh $x^p$ của $J_H$, và $\Delta(x^m) = \sum_j \binom{m}{j} x^j \otimes x^{m-j}$ nằm trong $V \otimes A$ với $m \leq p$. Một đa thức bậc nhiều nhất là $p$ chia hết cho $x^p$ là một bội của $x^p$, nên $W = kx^p$.
3. $\Delta(c) = c \otimes a + d \otimes c$ không nằm trong $kc \otimes A$, vì số hạng $d \otimes c$. Vậy $kc$ không ổn định dưới $\Delta$.
:::

::: answer chk:agsc-lie-algebra
1. Cho $D, D'$ là các phép suy dẫn vào $k_e$. Khi đó $(D \otimes D')\Delta(x) = D(x)D'(1) + D(1)D'(x) = 0$, vì một phép suy dẫn triệt tiêu $1$. Điều tương tự đúng nếu ta hoán đổi $D$ và $D'$. Vậy $[D, D'](x) = 0$, và $[D, D'] = 0$ vì $x$ sinh ra $k[x]$.
2. $X_{D_X}(x_{ij}) = \sum_l x_{il}D_X(x_{lj}) = (xX)_{ij}$. Vậy $X_{D_X}$ gửi ma trận $x$ đến $xX$. Trên $t$, phép suy dẫn này cho $tD_X(t) = -t\operatorname{tr} X$.
3. $\varphi^*(x) = x^n$, nên $d\varphi(D)(x) = D(x^n) = nD(x)$. Trên $\operatorname{Lie}(\mathbb{G}_m) = k$, ánh xạ $d\varphi$ là phép nhân với $n$. Ánh xạ này bằng $0$ nếu $n = 0$ trong $k$, và là một đẳng cấu trong trường hợp còn lại.
:::

::: answer chk:agsc-smooth
1. $\operatorname{Lie}(\mathrm{SL}_2) = \mathfrak{sl}_2$ có số chiều $3$ (@ex:agsc-lie-examples). Số chiều này bằng chiều Krull, nên $\mathrm{SL}_2$ trơn theo @prop:agsc-smooth.
2. Trên $\mathbb{F}_5$ thì có, vì $6 \neq 0$ trong $\mathbb{F}_5$ (@ex:agsc-not-smooth). Trên $\mathbb{F}_3$ thì không: một phép suy dẫn vào $k_e$ thỏa mãn $D(x^6 - 1) = 6D(x) = 0$ với mọi giá trị $D(x)$, nên $\dim \operatorname{Lie}(\mu_6) = 1$, trong khi chiều Krull của đại số hữu hạn chiều này là $0$. Ở đây $x^6 - 1 = (x^2 - 1)^3$ trên $\mathbb{F}_3$.
3. Tại cùng chỗ như với $\mu_p$. Ở đây $A = k[x]/(x^p)$, $I = (x)$ và $n = 1$. Đa thức $P = T^p$ thỏa mãn $P(x) = 0 \in I^{p+1}$ và $\partial P/\partial T = 0$. Công thức Euler cho $p \cdot P = 0$, và $p = 0$ trong $k$.
:::

::: answer chk:agsc-varieties
1. $m^*(f)(x, y) = f(xy)$ và $i^*(f)(x) = f(x^{-1})$. Trên tọa độ, đây là $x \mapsto x \otimes x$ và $x \mapsto x^{-1}$, tức là các ánh xạ $\Delta$ và $S$ của mục 2 của @prop:agsc-examples.
2. Tiên đề đối đơn vị $(\mathrm{id} \otimes \varepsilon) \circ \Delta = \mathrm{id}$.
3. $\mathcal{O}(\mathrm{GL}_{n,(1)}) = k[y_{ij}]/(y_{ij}^p)$ theo phần 3 của @prop:agsc-frobenius-kernel. Căn lũy linh của đại số này là $(y_{ij})$, với thương $k$. Vậy $G_{\mathrm{red}}$ là nhóm tầm thường, và $G(k) = \{1\}$.
:::

::: answer chk:agsc-finite
1. Theo Mục 1.3, $\mu_{p^r} = \mathbb{G}_{m,(r)}$. Vậy $\operatorname{Lie}(\mu_{p^r}) = \operatorname{Lie}(\mathbb{G}_m) = k$, có số chiều $1$.
2. Việc $\mathcal{O}(G)$ có rút gọn hay không, và số điểm, vì các điểm là các đồng cấu $\mathcal{O}(G) \to k$. Đại số Lie cần thêm điểm $e$. Các phần tử kiểu nhóm và các phần tử nguyên thủy cần $\Delta$. Ví dụ, $\mathcal{O}(\mu_p) = k[x]/(x^p - 1) \cong k[y]/(y^p) = \mathcal{O}(\alpha_p)$ với tư cách đại số, với $y = x - 1$.
3. Theo @lem:agsc-dual-points, các phần tử đó là các điểm. Vậy mỗi đối ngẫu có một phần tử kiểu nhóm duy nhất $e$, và điều này khớp với $\alpha_p(k) = \{0\}$ và $\mu_p(k) = \{1\}$.
:::

::: answer chk:agsc-next
1. Theo @thm:agsc-points, $G \mapsto G(k)$ là một tương đương từ các lược đồ nhóm đại số trơn lên các nhóm đại số afin.
2. Giao của hai lược đồ nhóm phải trơn, để giao đó là đa tạp $H \cap K$. Đây là @thm:agsc-cartier.
3. Một phép suy dẫn $D$ vào $k_e$ của $k[x, y]$ được xác định bởi $D(x)$ và $D(y)$. Đường thẳng có iđêan $(y)$, nên đại số Lie của nó là $D(y) = 0$. Đường cong có iđêan $(y - x^p)$, và $D(y - x^p) = D(y) - p \cdot 0^{p-1}D(x) = D(y)$, nên đại số Lie của nó cũng là $D(y) = 0$. Giao có iđêan $(y, x^p)$ và đại số $k[x]/(x^p)$, nên giao đó là $\alpha_p$, với đại số Lie có số chiều $1$. Đa tạp $H \cap K = \{0\}$ có đại số Lie $0$.
:::

## Lời giải

::: solution exr:agsc-gl2-antipode
Ma trận phụ hợp của $x$ có các hàng $(x_{22}, -x_{12})$ và $(-x_{21}, x_{11})$. Vậy
$$ \begin{aligned} S(x_{11}) &= tx_{22} , & S(x_{12}) &= -tx_{12} , & S(x_{21}) &= -tx_{21} , \\ S(x_{22}) &= tx_{11} , & S(t) &= x_{11}x_{22} - x_{12}x_{21} . \end{aligned} $$
Khi đó $\sum_l S(x_{1l})x_{l1} = tx_{22}x_{11} - tx_{12}x_{21} = t\det(x) = 1$, và $x_{11}(e) = 1$.
:::

::: solution exr:agsc-ga-gm-points
Một đồng cấu $g \colon k[x] \to R$ được xác định bởi $g(x)$, và mọi giá trị đều đạt được. Vậy $\mathbb{G}_a(R) = R$ như một tập hợp. Tích là $(gh)(x) = [g, h](x \otimes 1 + 1 \otimes x) = g(x) + h(x)$, tức là phép cộng của $R$. Một đồng cấu $g \colon k[x, x^{-1}] \to R$ được xác định bởi $g(x)$, phần tử này khả nghịch vì $g(x)g(x^{-1}) = 1$, và mọi phần tử khả nghịch đều đạt được. Tích là $(gh)(x) = [g, h](x \otimes x) = g(x)h(x)$.
:::

::: solution exr:agsc-ker-det
Đồng cấu $\det$ có $\det^*(s) = \det(x)$ và $\det^*(s^{-1}) = t$ trên $\mathcal{O}(\mathbb{G}_m) = k[s, s^{-1}]$. Iđêan $I_{\mathbb{G}_m}$ được sinh bởi $s - 1$. Theo @prop:agsc-kernel, hạt nhân có đại số $k[x_{ij}, t]/(t\det(x) - 1, \det(x) - 1)$. Trong đại số đó, $t - 1 = t(1 - \det(x)) + (t\det(x) - 1)$ bằng $0$. Vậy đại số là $k[x_{ij}]/(\det(x) - 1) = \mathcal{O}(\mathrm{SL}_n)$, với cùng $\Delta$.
:::

::: solution exr:agsc-lie-sp2
Theo phần 4 của @thm:agsc-lie-algebra, $1 + \varepsilon X$ nằm trong $\operatorname{Lie}(\mathrm{Sp}_2)$ khi và chỉ khi $(1 + \varepsilon X)^{\mathsf T}J_1(1 + \varepsilon X) = J_1$, tức là khi $X^{\mathsf T}J_1 + J_1X = 0$. Cho $X$ có các hàng $(a, b)$ và $(c, d)$. Khi đó $J_1X$ có các hàng $(c, d)$ và $(-a, -b)$, và $X^{\mathsf T}J_1$ có các hàng $(-c, a)$ và $(-d, b)$. Tổng có các hàng $(0, a + d)$ và $(-a - d, 0)$. Tổng này bằng $0$ khi và chỉ khi $\operatorname{tr} X = a + d = 0$.
:::

::: solution exr:agsc-mu-n-kernel
1. Ánh xạ có $\varphi^*(x) = x^n$, và $I_{\mathbb{G}_m} = (x - 1)$. Theo @prop:agsc-kernel, hạt nhân có đại số $k[x, x^{-1}]/(x^n - 1)$. Vì $x \cdot x^{n-1} = 1$ trong $k[x]/(x^n - 1)$, đại số này là $k[x]/(x^n - 1) = \mathcal{O}(\mu_n)$.
2. Vì $x \cdot nx^{n-1} - n(x^n - 1) = n$ khả nghịch, $x^n - 1$ có $n$ nghiệm khác nhau trong $k$. Các nghiệm đó tạo thành nhóm $\Gamma = \mu_n(k)$ cấp $n$, nhóm này cyclic vì là một nhóm con hữu hạn của $k^\times$, nên $\Gamma \cong \mathbb{Z}/n$. Theo định lý phần dư Trung Hoa, $f \mapsto (f(\zeta))_{\zeta \in \Gamma}$ là một đẳng cấu đại số $k[x]/(x^n - 1) \to k^\Gamma$. Giá trị của $\Delta(f)$ tại $(\zeta, \eta)$ là $f(\zeta\eta)$, vì cả hai vế là các đồng cấu theo $f$ và trùng nhau trên $x$. Đây là phép đối nhân của $k^\Gamma$ trong mục 9 của @prop:agsc-examples. Theo cùng cách, đối đơn vị là $f \mapsto f(1)$ và $S(f)(\zeta) = f(\zeta^{-1})$. Vậy $\mu_n$ là nhóm hằng của $\Gamma \cong \mathbb{Z}/n$.
:::

::: solution exr:agsc-sln-reduced
Đạo hàm riêng $\partial \det/\partial x_{ij}$ là phần bù đại số $C_{ij}$, và khai triển theo hàng $i$ cho $\sum_j x_{ij}C_{ij} = \det(x)$. Tại một không điểm chung $a$ của $\det(x) - 1$ và mọi $C_{ij}$, ta sẽ có $1 = \det(a) = \sum_j a_{ij}C_{ij}(a) = 0$. Bây giờ giả sử rằng $\det(x) - 1 = g^2h$ trong $\overline{k}[x_{ij}]$ với $g$ không phải hằng. Theo [[hilbert-nullstellensatz|định lý không điểm Hilbert]], $g$ có một không điểm $a \in \overline{k}^{n^2}$, vì $(g) \neq (1)$. Tại $a$, đa thức $g^2h$ và mọi đạo hàm riêng $2g\,\partial g\,h + g^2\,\partial h$ của nó đều triệt tiêu, mâu thuẫn. Vậy $\det(x) - 1$ là một tích của các nhân tử bất khả quy đôi một không liên kết. Trong miền phân tích duy nhất $\overline{k}[x_{ij}]$, một tích như vậy sinh ra một iđêan căn: nếu $f^m$ là một bội của tích đó, thì mỗi nhân tử chia hết $f$, và tích của chúng cũng vậy. Vậy $\mathcal{O}(\mathrm{SL}_n) \otimes \overline{k} = \overline{k}[x_{ij}]/(\det(x) - 1)$ rút gọn, và $\mathrm{SL}_n$ trơn theo @def:agsc-smooth.
:::

::: solution exr:agsc-frobenius-gln
Với $f \in \mathcal{O}(G_0)$ ta có $f(F_G g) = f(g)^p$. Với $g = 1 + \varepsilon X$, điều này cho $x_{ij}(F_G g) = (\delta_{ij} + \varepsilon X_{ij})^p = \delta_{ij}$, vì $p = 0$ trong $k$ và $\varepsilon^p = 0$. Ngoài ra $t(F_G g) = t(g)^p = (1 - \varepsilon\operatorname{tr} X)^p = 1$. Vậy $F_G(1 + \varepsilon X) = 1$, và $1 + \varepsilon X \in G_{(1)}(k[\varepsilon])$. Ảnh của nó trong $G_{(1)}(k)$ là $1$. Vậy mọi phần tử $1 + \varepsilon X$ của $\operatorname{Lie}(G)$ nằm trong $\operatorname{Lie}(G_{(1)})$. Bao hàm còn lại đúng vì $G_{(1)} \subseteq G$. Vậy $\operatorname{Lie}(G_{(1)}) = \operatorname{Lie}(G) = \mathfrak{gl}_n$, như trong @prop:agsc-frobenius-lie.
:::

::: solution exr:agsc-ga-invariant
Theo phần 1 của @thm:agsc-lie-algebra, các phép suy dẫn bất biến trái là các ánh xạ $X_D = (\mathrm{id} \otimes D) \circ \Delta$ với các phép suy dẫn $D$ vào $k_e$, và $D$ được xác định bởi $c = D(x)$. Vì $D(x^j) = jx(e)^{j-1}c$ bằng $c$ với $j = 1$ và bằng $0$ với $j \neq 1$,
$$ X_D(x^m) = \sum_j \binom{m}{j} x^{m-j} D(x^j) = mx^{m-1}c . $$
Vậy $X_D = c \, d/dx$.
:::

::: solution exr:agsc-alpha-p-squared
Iđêan $J = (x^p, y^p)$ là một iđêan Hopf: $\Delta(x^p) = (x \otimes 1 + 1 \otimes x)^p = x^p \otimes 1 + 1 \otimes x^p$ trong đặc số $p$, $x^p(e) = 0$ và $S(x^p) = -x^p$, và điều tương tự đúng cho $y^p$. Theo @prop:tnag-closed, $G = V(J)$ là một lược đồ nhóm con đóng. Đại số $k[x, y]/(x^p, y^p)$ của nó có cơ sở $x^ay^b$ với $a, b < p$, nên số chiều của nó là $p^2$. Một điểm trên một trường $K$ là một cặp $(r, s)$ với $r^p = s^p = 0$, nên $r = s = 0$. Một phép suy dẫn vào $k_e$ được xác định bởi $D(x)$ và $D(y)$, và mọi cặp đều đạt được, vì $D(x^p) = p \cdot 0^{p-1}D(x) = 0$. Vậy $\dim \operatorname{Lie}(G) = 2$, trong khi chiều Krull là $0$. Phép kiểm thử `TestAlphaPSquared` của `examples/A11/hopf` tìm được các số này với $p = 2, 3, 5$.
:::

::: solution exr:agsc-mu-p2
Trong $\mathcal{O}(\mu_{p^2}) = k[x]/(x^{p^2} - 1)$, $p^2$ phần tử $x^i$ với $i < p^2$ là các phần tử kiểu nhóm. Trong $A = \mathcal{O}(\mathbb{G}_{a,(2)}) = k[x]/(x^{p^2})$, cho $g = \sum_i c_ix^i$ là phần tử kiểu nhóm, nên $c_0 = 1$. Cho $\pi \colon A \to k[x]/(x^2)$ là ánh xạ thương. Khi đó $(\mathrm{id} \otimes \pi)\Delta(x^i) = x^i \otimes 1 + ix^{i-1} \otimes x$, nên
$$ (\mathrm{id} \otimes \pi)\Delta(g) = g \otimes 1 + g' \otimes x , \qquad (\mathrm{id} \otimes \pi)(g \otimes g) = g \otimes 1 + c_1g \otimes x , $$
ở đó $g'$ là đạo hàm hình thức. Vậy $g' = c_1g$, tức là $(i + 1)c_{i+1} = c_1c_i$. Điều này cho $c_i = c_1^i/i!$ với $i < p$, và với $i = p - 1$ hệ thức đó cho $0 = c_1c_{p-1} = c_1^p/(p - 1)!$. Vậy $c_1 = 0$ và $g' = 0$. Khi đó $c_i = 0$ trừ khi $p$ chia hết $i$, nên $g$ nằm trong đại số con $B = k[z]$ với $z = x^p$. Ở đây $z^p = 0$ và $\Delta(z) = z \otimes 1 + 1 \otimes z$, nên $B \cong \mathcal{O}(\alpha_p)$ với tư cách đại số Hopf, và $g$ là phần tử kiểu nhóm trong $B$. Theo @prop:agsc-order-p, $g = 1$. Một đẳng cấu đại số Hopf ánh xạ các phần tử kiểu nhóm song ánh lên các phần tử kiểu nhóm, và $p^2 \neq 1$. Vậy hai nhóm này không đẳng cấu.
:::

::: solution exr:agsc-sl2-comodule
Với $g \in \mathrm{SL}_2(R)$, ánh xạ $(\mathrm{id} \otimes g)\rho$ gửi $e_j$ đến $\sum_i e_i \otimes x_{ij}(g)$, tức là cột $j$ của $g$. Đây là $ge_j$, nên $\rho$ là đối tác động của @eq:tnag-action. Hai tiên đề:
$$ (\rho \otimes \mathrm{id})\rho(e_j) = \sum_{i, l} e_l \otimes x_{li} \otimes x_{ij} = \sum_l e_l \otimes \Delta(x_{lj}) = (\mathrm{id} \otimes \Delta)\rho(e_j) , $$
và $(\mathrm{id} \otimes \varepsilon)\rho(e_j) = \sum_i e_i\delta_{ij} = e_j$.
:::

::: solution exr:agsc-sl2-kernel-f3
Trong gói, lời gọi `SL[int64](NewFp(3), 2).FrobeniusKernel(1)` dựng hạt nhân, và phương thức `Dim` của nó trả về $27$; phép kiểm thử `TestSL2KernelF3` kiểm tra điều này. Bằng tay: với $y_{ij} = x_{ij} - \delta_{ij}$,
$$ \det(x) - 1 = y_{11} + y_{22} + y_{11}y_{22} - y_{12}y_{21} . $$
Vậy $y_{22}(1 + y_{11}) = y_{12}y_{21} - y_{11}$. Vì $y_{11}^3 = 0$, phần tử $1 + y_{11}$ có nghịch đảo $u = 1 - y_{11} + y_{11}^2$, và $y_{22} = (y_{12}y_{21} - y_{11})u$. Khi đó $y_{22}^3 = (y_{12}^3y_{21}^3 - y_{11}^3)u^3 = 0$ đúng mà không cần điều kiện mới, trong đặc số $3$. Vậy
$$ \mathcal{O}(\mathrm{SL}_{2,(1)}) \cong \mathbb{F}_3[y_{11}, y_{12}, y_{21}]/(y_{11}^3, y_{12}^3, y_{21}^3) , $$
với cơ sở $y_{11}^ay_{12}^by_{21}^c$, $a, b, c \leq 2$. Có $27$ đơn thức, và bậc lớn nhất là $6$, cho $y_{11}^2y_{12}^2y_{21}^2$. Cùng lập luận này cho $p^3$ với mọi $p$, như các phép kiểm thử tìm được với $p = 2, 3, 5$.
:::

::: solution exr:agsc-perfect-smooth
Đặt $A = \mathcal{O}(G)$. Một phần tử lũy linh của $A \otimes \overline{k}$ nằm trong $A \otimes k'$ với một mở rộng hữu hạn $k' \subseteq \overline{k}$, nên ta chứng minh rằng mỗi $A \otimes k'$ rút gọn. Vì $k$ hoàn chỉnh, $k'/k$ tách được, và $k' = k[T]/(f)$ với $f$ tách được, nên $\gcd(f, f') = 1$. Vì $A$ rút gọn và Noether, căn lũy linh $0$ của nó là giao của hữu hạn các iđêan nguyên tố tối tiểu $\mathfrak{p}_i$ của nó. Vậy $A$ nhúng vào $\prod_i L_i$ với các trường $L_i = \operatorname{Frac}(A/\mathfrak{p}_i)$. Tích tenxơ trên một trường bảo toàn tính đơn ánh của các ánh xạ, nên $A \otimes k'$ nhúng vào $\prod_i L_i \otimes k' = \prod_i L_i[T]/(f)$. Trên $L_i$ ta vẫn có $\gcd(f, f') = 1$, nên $f$ không có nhân tử lặp, và $L_i[T]/(f)$ là một tích của các trường theo định lý phần dư Trung Hoa. Vậy $A \otimes k'$ rút gọn, và $G$ trơn theo @def:agsc-smooth.
:::

::: solution exr:agsc-end-alpha-p
Theo phần 3 của @thm:tnag-hopf, một tự đồng cấu $\varphi$ là một đồng cấu đại số Hopf $\varphi^* \colon A \to A$, $A = k[x]/(x^p)$. Khi đó $f = \varphi^*(x)$ thỏa mãn $\Delta(f) = (\varphi^* \otimes \varphi^*)(x \otimes 1 + 1 \otimes x) = f \otimes 1 + 1 \otimes f$. Vậy $f$ nguyên thủy, và $f = cx$ theo @prop:agsc-order-p. Ngược lại, với $c \in k$, quy tắc $x \mapsto cx$ là một đồng cấu đại số, vì $(cx)^p = 0$. Đồng cấu này tương thích với $\Delta$, đối đơn vị và $S$ trên $x$, vì $cx$ nguyên thủy. Trên các điểm, đồng cấu này gửi $r = g(x)$ đến $g(cx) = cr$.
:::

::: solution exr:agsc-p-power
1. Theo quy tắc Leibniz, $X^p(ab) = \sum_j \binom{p}{j} X^j(a)X^{p-j}(b)$. Các hệ số nhị thức với $0 < j < p$ bằng $0$ trong $k$, nên $X^p(ab) = X^p(a)b + aX^p(b)$. Từ $\Delta \circ X = (\mathrm{id} \otimes X) \circ \Delta$ ta có $\Delta \circ X^p = (\mathrm{id} \otimes X)^p \circ \Delta = (\mathrm{id} \otimes X^p) \circ \Delta$.
2. $X(x^m) = cmx^m$ với $m \in \mathbb{Z}$, nên $X^p(x^m) = c^pm^px^m = c^pmx^m$, vì $m^p = m$ trong $\mathbb{F}_p$. Vậy $X^p = c^p \, x \, d/dx$. Theo @ex:agsc-gm-invariant, phép suy dẫn $c \, x \, d/dx$ ứng với phần tử $c$ của $\operatorname{Lie}(\mathbb{G}_m) = k$, nên ở đó $X \mapsto X^p$ là $c \mapsto c^p$.
:::

::: solution exr:agsc-laurent-lean
```lean
import Mathlib

noncomputable example : HopfAlgebra ℚ (LaurentPolynomial ℚ) := by
  infer_instance

example (n : ℤ) :
    HopfAlgebra.antipode ℚ (LaurentPolynomial.T n : LaurentPolynomial ℚ) = LaurentPolynomial.T (-n) := by
  exact LaurentPolynomial.antipode_T n
```

Lean tìm được instance `LaurentPolynomial.instHopfAlgebra`, tức là đại số Hopf của nhóm $\mathbb{Z}$ như trong @prop:hpfm-monoid-algebra. Bổ đề `LaurentPolynomial.antipode_T` là $S(x^n) = x^{-n}$, mục 2 của @prop:agsc-examples.
:::

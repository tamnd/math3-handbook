---
title: "Các lớp Chern, tích và đối ngẫu"
source: content/G14-cohomology-of-schemes/10-algebraic-de-rham/05-adrc-duality.md
source_hash: "7a01ce0e"
translator: agent
reviewed_by: ""
---

## Lớp Chern thứ nhất

Cho $\mathcal{L}$ là một bó khả nghịch trên $X$, và cho $e_i$ là một cơ sở của $\mathcal{L}$ trên $U_i$ đối với một phủ afin hữu hạn. Như trong @cor:shfc-picard, ta viết $e_j = g_{ij}e_i$ với các phần tử khả nghịch $g_{ij}$ trên $U_i \cap U_j$, và $g_{ij}g_{jk} = g_{ik}$. Mỗi phần tử khả nghịch $g$ có dạng đóng $\frac{dg}{g}$, và $\frac{d(gh)}{gh} = \frac{dg}{g} + \frac{dh}{h}$. Vậy họ
$$ \Bigl(\frac{dg_{ij}}{g_{ij}}\Bigr) \in \check{C}^1(\mathfrak{U}, \Omega^1_X) $$ {#eq:adrc-chern-cochain}
là một đối chu trình đối với $\check{d}$ và bị $d$ triệt tiêu. Đây là một dạng bậc $1$ ở bậc Čech $1$. Vậy nó là một đối chu trình đối với $\partial$ có bậc toàn phần $2$.

::: definition def:adrc-chern (Lớp Chern de Rham thứ nhất) {lean="none: định nghĩa dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $X$ trơn trên $k$. **Lớp Chern de Rham thứ nhất** của một bó khả nghịch $\mathcal{L}$ là lớp $c_1(\mathcal{L}) \in H^2_{\mathrm{dR}}(X/k)$ của đối chu trình @eq:adrc-chern-cochain.
:::

Các cơ sở khác $u_ie_i$ thay $g_{ij}$ bằng $g_{ij}u_j/u_i$. Điều này cộng thêm $\check{d}\bigl(\frac{du_i}{u_i}\bigr) = -\partial\bigl(\frac{du_i}{u_i}\bigr)$, nên lớp không thay đổi. Một phép làm mịn của phủ thu hẹp đối chu trình. Vậy [lớp Chern thứ nhất]{.idx sub="trong đối đồng điều de Rham"} $c_1(\mathcal{L})$ chỉ phụ thuộc vào $\mathcal{L}$. Ta được $c_1(\mathcal{L} \otimes \mathcal{M}) = c_1(\mathcal{L}) + c_1(\mathcal{M})$ và $c_1(f^\ast\mathcal{L}) = f^\ast c_1(\mathcal{L})$. Theo cách xây dựng, lớp này nằm trong $F^1H^2_{\mathrm{dR}}(X/k)$.

::: proposition prop:adrc-chern-powers (Lũy thừa của lớp siêu phẳng) {lean="none: phát biểu dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $k$ là một trường và $c = c_1(\mathcal{O}(1)) \in H^2_{\mathrm{dR}}(\mathbb{P}^n_k/k)$. Khi đó $1, c, \dots, c^n$ là một cơ sở của $\bigoplus_m H^m_{\mathrm{dR}}(\mathbb{P}^n_k/k)$, và $c^{n+1} = 0$.
:::

::: proof
Với $n = 0$, không có gì phải chứng minh. Cho $n \geq 1$. Theo @thm:adrc-projective-space, ta chỉ cần chỉ ra $c^n \neq 0$. Trên $U_i = \{x_i \neq 0\}$, ta lấy cơ sở $e_i = x_i$. Khi đó $g_{ij} = x_j/x_i$. Đặt $t_i = x_i/x_0$, nên $\frac{dg_{ij}}{g_{ij}} = \frac{dt_j}{t_j} - \frac{dt_i}{t_i}$ với $i, j \geq 1$ và $\frac{dg_{0j}}{g_{0j}} = \frac{dt_j}{t_j}$. Theo @eq:adrc-product, lớp $c^n$ có thành phần
$$ \pm\,\frac{dt_1}{t_1} \wedge \Bigl(\frac{dt_2}{t_2} - \frac{dt_1}{t_1}\Bigr) \wedge \dots \wedge \Bigl(\frac{dt_n}{t_n} - \frac{dt_{n-1}}{t_{n-1}}\Bigr) = \pm\,\frac{dt_1 \wedge \dots \wedge dt_n}{t_1 \cdots t_n} $$
trên $U_0 \cap \dots \cap U_n$. Theo @lem:cpsp-sigma, đây là $\pm\tau$ với dạng $\tau$ của @prop:cpsp-trace, và lớp của dạng này có vết $1$. Vậy lớp này khác $0$ trong $H^n(\mathbb{P}^n, \Omega^n)$. Chứng minh của @thm:adrc-projective-space chỉ ra rằng $H^n(\mathbb{P}^n, \Omega^n) \to H^{2n}_{\mathrm{dR}}(\mathbb{P}^n_k/k)$ là một đẳng cấu. Do đó $c^n \neq 0$.
:::

## Tích của các lược đồ

::: proposition prop:adrc-kunneth (Công thức Künneth) {lean="none: phát biểu dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $X$ và $Y$ trơn trên một trường $k$ bất kỳ, với các phép chiếu $\operatorname{pr}_1$, $\operatorname{pr}_2$ của $X \times Y$. Ánh xạ $\alpha \otimes \beta \mapsto \operatorname{pr}_1^\ast\alpha \cdot \operatorname{pr}_2^\ast\beta$ cho ta các đẳng cấu
$$ \bigoplus_{a+b=n} H^a_{\mathrm{dR}}(X/k) \otimes_k H^b_{\mathrm{dR}}(Y/k) \cong H^n_{\mathrm{dR}}(X \times Y/k) . $$ {#eq:adrc-kunneth}
Tương tự, $H^q(X \times Y, \Omega^p)$ là tổng của mọi $H^{q_1}(X, \Omega^{p_1}) \otimes_k H^{q_2}(Y, \Omega^{p_2})$ với $p_1 + p_2 = p$ và $q_1 + q_2 = q$.
:::

::: proof
Lấy các phủ afin hữu hạn $\mathfrak{U}$ của $X$ và $\mathfrak{V}$ của $Y$, và gọi $\mathfrak{W}$ là phủ gồm các tập $U_i \times V_j$. Gọi $S$ và $T$ là các phức toàn phần đầy đủ đối với $\mathfrak{U}$ và $\mathfrak{V}$. Theo @eq:adrc-leibniz, quy tắc $\Phi(c \otimes c') = \operatorname{pr}_1^\ast c \cdot \operatorname{pr}_2^\ast c'$ xác định một cấu xạ các phức
$$ \Phi : S \otimes_k T \to \check{C}^\bullet_{\mathrm{full}}(\mathfrak{W}, \Omega^\bullet_{X \times Y}) . $$
Ta có $\Omega_{X \times Y} = \operatorname{pr}_1^\ast\Omega_X \oplus \operatorname{pr}_2^\ast\Omega_Y$. Vậy $\Omega^p_{X \times Y}$ là tổng trực tiếp của các bó $\operatorname{pr}_1^\ast\Omega^{p_1}_X \otimes \operatorname{pr}_2^\ast\Omega^{p_2}_Y$ với $p_1 + p_2 = p$. Lọc cả hai vế theo bậc của dạng. Trên thương thứ $p$, $d$ bằng $0$. Ở đó, sai khác những dấu chỉ phụ thuộc vào các bậc, $\Phi$ là tổng của các ánh xạ trong chứng minh của @thm:cech-kunneth đối với các cặp $(\Omega^{p_1}_X, \Omega^{p_2}_Y)$. Các ánh xạ này là tựa đẳng cấu, và đó chính là khẳng định cuối cùng của mệnh đề. Vậy $\Phi$ là một đẳng cấu trên các trang thứ nhất của các dãy phổ của hai bộ lọc, và hai bộ lọc này hữu hạn. Theo @prop:dbcx-comparison, $\Phi$ là một tựa đẳng cấu. Trên một trường, đối đồng điều của $S \otimes_k T$ là tích tensor của các đối đồng điều (@thm:exto-kunneth).
:::

::: example ex:adrc-ruled (Tích của $\mathbb{P}^1$ với một đường cong)
Cho $C$ là một đường cong xạ ảnh trơn liên thông hình học, có giống $g$. Các số Hodge của $\mathbb{P}^1$ là $h^{0,0} = h^{1,1} = 1$, và các số Hodge của $C$ là $1$, $g$, $g$, $1$. Mệnh đề cho ta hình thoi thứ ba của @fig:adrc-diamond:
$$ h^{1,0} = h^{0,1} = g , \qquad h^{2,0} = h^{0,2} = 0 , \qquad h^{1,1} = 2 , \qquad h^{2,1} = h^{1,2} = g . $$
Theo @eq:adrc-kunneth, các nhóm $H^n_{\mathrm{dR}}$ có số chiều lần lượt là $1, 2g, 2, 2g, 1$. Đây là các tổng của các hàng. Vậy dãy phổ của $\mathbb{P}^1 \times C$ suy biến tại $E_1$ trong mọi đặc số.
:::

## Các dạng có bậc cao nhất

Để có đối ngẫu, ta cần một vết $H^{2n}_{\mathrm{dR}}(X/k) \to k$. Nhóm này là một thương của $H^n(X, \Omega^n_X)$, nơi mà đối ngẫu Serre có một vết. Vậy ta phải chỉ ra rằng ánh xạ do $d$ cảm sinh vào $H^n(X, \Omega^n_X)$ bằng $0$. Ta viết $\omega_X = \Omega^n_X$, và trước hết ta phát biểu đối ngẫu Serre qua các tích.

::: lemma lem:adrc-cup-duality (Đối ngẫu Serre bằng tích cup) {lean="none: Mathlib không có đối ngẫu Serre"}
Cho $X$ trơn và xạ ảnh trên $k$, với mọi thành phần đều có số chiều $n$, và cho $\mathcal{E}$ là tự do địa phương hạng hữu hạn. Với mọi $i$, tích cup và một vết $H^n(X, \omega_X) \to k$, đến từ một đẳng cấu $\omega^\circ_X \cong \omega_X$ của @cor:sdua-smooth, cho ta một phép ghép cặp hoàn hảo
$$ H^i(X, \mathcal{E}^\vee \otimes \omega_X) \times H^{n-i}(X, \mathcal{E}) \to H^n(X, \omega_X) \to k . $$ {#eq:adrc-cup-duality}
:::

::: proof
Với $i = 0$, đây là ánh xạ $\theta^0$ của @thm:sdua-duality. Cho $i \geq 1$, và giả sử khẳng định đúng với $i - 1$ và mọi bó tự do địa phương. Chọn một dãy khớp $0 \to \mathcal{K} \to \mathcal{P} \to \mathcal{E} \to 0$ với $\mathcal{P} = \mathcal{O}_X(-q)^s$ và $q$ lớn đến mức $H^i(X, \mathcal{P}^\vee \otimes \omega_X) = 0$ và $H^{n-i}(X, \mathcal{P}) = 0$ (@thm:sfin-serre, @thm:sdua-duality). Khi đó $\mathcal{K}$ là tự do địa phương, và ta có các dãy khớp
$$ \begin{gathered} H^{i-1}(\mathcal{P}^\vee \otimes \omega_X) \to H^{i-1}(\mathcal{K}^\vee \otimes \omega_X) \xrightarrow{\delta} H^i(\mathcal{E}^\vee \otimes \omega_X) \to 0 , \\ 0 \to H^{n-i}(\mathcal{E}) \xrightarrow{\delta} H^{n-i+1}(\mathcal{K}) \to H^{n-i+1}(\mathcal{P}) . \end{gathered} $$
Các phép ghép cặp ánh xạ dãy thứ nhất vào đối ngẫu của dãy thứ hai. Ta kiểm tra rằng hình vuông chứa $\delta$ giao hoán sai khác một dấu. Cho $a$ và $b$ là các đối chu trình của $\mathcal{K}^\vee \otimes \omega_X$ và $\mathcal{E}$ có bậc lần lượt là $i - 1$ và $n - i$, với các phép nâng $\tilde{a}$, $\tilde{b}$ thành các đối xích của $\mathcal{P}^\vee \otimes \omega_X$ và $\mathcal{P}$. Theo @eq:cech-leibniz,
$$ \check{d}(\tilde{a} \cup \tilde{b}) = \check{d}\tilde{a} \cup b + (-1)^{i-1}a \cup \check{d}\tilde{b} , $$
vì $\check{d}\tilde{a}$ triệt tiêu $\mathcal{K}$ và $\check{d}\tilde{b}$ có giá trị trong $\mathcal{K}$. Vậy $\delta a \cdot b = \pm a \cdot \delta b$ trong $H^n(X, \omega_X)$. Theo giả thiết quy nạp, hai trong ba ánh xạ thẳng đứng là đẳng cấu, nên ánh xạ thứ ba cũng vậy.
:::

::: lemma lem:adrc-trace-exact (Các lớp khớp ở bậc cao nhất) {lean="none: phát biểu dùng đối đồng điều của các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $X$ trơn và xạ ảnh trên $k$, với mọi thành phần đều có số chiều $n \geq 1$. Khi đó ánh xạ $H^n(X, \Omega^{n-1}_X) \to H^n(X, \omega_X)$ do $d$ cảm sinh bằng $0$.
:::

Chứng minh là một phép quy nạp theo $n$ dọc theo một thiết diện siêu phẳng $D$.

::: proof
Khẳng định không thay đổi khi ta mở rộng trường, nên ta có thể giả sử $k$ đóng đại số. Ta xét từng thành phần một, nên ta có thể giả sử $X$ liên thông, và khi đó $X$ là nguyên. Với $n = 1$, xem chứng minh của @prop:adrc-curves. Cho $n \geq 2$.

*Thiết diện $D$.* Theo @lem:adrc-cup-duality, không gian $H^0(X, \Omega^1_X(-a))$ là đối ngẫu của $H^n(X, (\Omega^1_X)^\vee \otimes \omega_X(a))$. Vậy ta có thể chọn $a \geq 1$ với
$$ H^0(X, \Omega^1_X(-a)) = 0 $$ {#eq:adrc-no-forms}
(@thm:sfin-serre). Nhúng $X$ bằng $\mathcal{O}_X(a)$, tức là bằng phép nhúng Veronese đặt sau phép nhúng đã cho. Theo @thm:tspc-bertini và chứng minh của nó, có một siêu phẳng không chứa $X$ và cũng không chứa không gian tiếp xúc nào của $X$ tại một điểm của $X$. Gọi $D$ là giao của siêu phẳng này với $X$. Khi đó một phương trình địa phương $t$ của $D$ có $dt \neq 0$ trong $\Omega^1_X \otimes \kappa(P)$ với mỗi điểm $P \in D$. Vậy $D$ là một lược đồ trơn mà mọi thành phần đều có số chiều $n - 1$ (@prop:smo-sheaf-rules, @thm:smo-regular). Ta có $\mathcal{O}_X(D) \cong \mathcal{O}_X(a)$, nên $D$ liên thông theo @cor:sdua-connected, và $D$ là nguyên.

*Các dạng có một cực điểm đơn.* Gọi $\Omega^p_X(\log D)$ là bó mọi dạng $\alpha + \frac{dt}{t} \wedge \beta$ trên $X \smallsetminus D$ với các dạng chính quy $\alpha$, $\beta$, trong đó $t$ là một phương trình địa phương của $D$. Với $t' = ut$, trong đó $u$ là một phần tử khả nghịch, ta có $\frac{dt'}{t'} = \frac{dt}{t} + \frac{du}{u}$, nên bó này không phụ thuộc vào $t$. Ở gần một điểm của $D$, có một cơ sở $dt, \eta_2, \dots, \eta_n$ của $\Omega^1_X$. Vậy $\Omega^1_X(\log D)$ có cơ sở $\frac{dt}{t}, \eta_2, \dots, \eta_n$, và $\Omega^p_X(\log D)$ là lũy thừa ngoài của nó. Xét
$$ 0 \to \Omega^p_X \to \Omega^p_X(\log D) \xrightarrow{\ R\ } \Omega^{p-1}_D \to 0 , \qquad R\Bigl(\alpha + \frac{dt}{t} \wedge \beta\Bigr) = \beta|_D . $$ {#eq:adrc-residue-sequence}
Ánh xạ $R$ được xác định tốt: nếu $\alpha + \frac{dt}{t} \wedge \beta = 0$ thì $dt \wedge \beta = -t\alpha$. Theo cơ sở ở trên, $\beta$ là một tổng $t\beta' + dt \wedge \gamma$, và $\beta|_D = 0$. Một phương trình mới $t'$ chỉ làm thay đổi $\alpha$. Hạt nhân của $R$ là $\Omega^p_X$, vì với $\beta = t\beta' + dt \wedge \gamma$, dạng $\frac{dt}{t} \wedge \beta = dt \wedge \beta'$ là chính quy. Vậy @eq:adrc-residue-sequence là khớp.

*Ánh xạ $\delta$.* Ta có $d\bigl(\alpha + \frac{dt}{t} \wedge \beta\bigr) = d\alpha - \frac{dt}{t} \wedge d\beta$. Vậy $d$ ánh xạ dãy ứng với $p = n - 1$ vào dãy ứng với $p = n$, với $-d$ trên các dạng trên $D$. Đối với các ánh xạ nối, điều này có nghĩa là hình vuông
$$ \begin{array}{ccc} H^{n-1}(D, \Omega^{n-2}_D) & \xrightarrow{\ \delta\ } & H^n(X, \Omega^{n-1}_X) \\ {\scriptstyle -d}\downarrow & & \downarrow{\scriptstyle d} \\ H^{n-1}(D, \omega_D) & \xrightarrow{\ \delta\ } & H^n(X, \omega_X) \end{array} $$ {#eq:adrc-residue-square}
giao hoán. Theo giả thiết quy nạp, ánh xạ bên trái bằng $0$. Vậy ánh xạ bên phải bằng $0$ trên ảnh của $\delta$. Chỉ còn phải chỉ ra rằng $\delta$ ở hàng trên là toàn ánh.

*Ánh xạ ở hàng trên là toàn ánh.* Chỉ cần có $H^n(X, \Omega^{n-1}_X(\log D)) = 0$ là đủ. Đặt $\mathcal{W} = \Omega^1_X(\log D)$. Bó này có hạng $n$, và $\Lambda^n\mathcal{W} = \omega_X(D)$. Tích ngoài $\mathcal{W} \times \Lambda^{n-1}\mathcal{W} \to \Lambda^n\mathcal{W}$ là hoàn hảo. Vậy
$$ (\Lambda^{n-1}\mathcal{W})^\vee \otimes \omega_X \cong \mathcal{W} \otimes \omega_X(D)^\vee \otimes \omega_X \cong \mathcal{W}(-D) , $$
và theo @lem:adrc-cup-duality, ta cần $H^0(X, \mathcal{W}(-D)) = 0$. Dãy @eq:adrc-residue-sequence với $p = 1$, xoắn với $\mathcal{O}_X(-D) \cong \mathcal{O}_X(-a)$, là
$$ 0 \to \Omega^1_X(-a) \to \mathcal{W}(-D) \to \mathcal{O}_D(-a) \to 0 . $$
Bó thứ nhất không có lát cắt toàn cục nào khác $0$ theo @eq:adrc-no-forms. Cho $s \neq 0$ là một lát cắt của $\mathcal{O}_D(-a)$. Vì $D$ là nguyên, $s^m \neq 0$ trong $H^0(D, \mathcal{O}_D(-am))$ với mọi $m \geq 1$. Nhưng không gian này là đối ngẫu của $H^{n-1}(D, \omega_D(am))$, và nhóm đó bằng $0$ với $m$ lớn vì $n - 1 \geq 1$. Vậy không có $s$ nào như thế, và $H^0(X, \mathcal{W}(-D)) = 0$.
:::

## Đối ngẫu Poincaré

::: theorem thm:adrc-poincare (Đối ngẫu Poincaré) {lean="none: Mathlib không có đối ngẫu Serre, và cũng không có phức các bó dạng vi phân trên một lược đồ"}
Cho $X$ là trơn, xạ ảnh và liên thông hình học trên một trường $k$, có số chiều $n$.

1. Ánh xạ $H^n(X, \omega_X) \to H^{2n}_{\mathrm{dR}}(X/k)$ là một đẳng cấu. Vậy một vết của đối ngẫu Serre cho ta một đẳng cấu $\operatorname{tr} : H^{2n}_{\mathrm{dR}}(X/k) \cong k$.
2. Với mọi $i$, phép ghép cặp $H^i_{\mathrm{dR}}(X/k) \times H^{2n-i}_{\mathrm{dR}}(X/k) \to k$, $(\alpha, \beta) \mapsto \operatorname{tr}(\alpha\beta)$, là hoàn hảo.
:::

Hai vết sai khác nhau một nhân tử trong $k^\times$, vì $H^n(X, \omega_X)$ có số chiều $1$ với $X$ liên thông hình học. Với một đường cong trên một trường đóng đại số, ta lấy tổng các thặng dư (@thm:sdua-residues).

::: proof
Đặt $\mathcal{Q}_p = \Omega^\bullet_X/\Omega^{\geq p}_X$. Nó có các số hạng $\Omega^j_X$ với $j < p$. Có các dãy khớp
$$ 0 \to \Omega^{p-1}_X[-(p-1)] \to \mathcal{Q}_p \to \mathcal{Q}_{p-1} \to 0 . $$ {#eq:adrc-quotients}

*Phần 1.* Với $n = 0$, lược đồ $X$ là $\operatorname{Spec} k$. Cho $n \geq 1$. Nhóm $H^m(X, \Omega^j_X[-j]) = H^{m-j}(X, \Omega^j_X)$ bằng $0$ với $m > n + j$. Vì vậy, theo @eq:adrc-quotients, $H^{2n}(X, \mathcal{Q}_n) = 0$, và $H^n(X, \Omega^{n-1}_X) \to H^{2n-1}(X, \mathcal{Q}_n)$ là toàn ánh. Bây giờ $0 \to \Omega^n_X[-n] \to \Omega^\bullet_X \to \mathcal{Q}_n \to 0$ cho ta dãy khớp
$$ H^{2n-1}(X, \mathcal{Q}_n) \xrightarrow{\ \delta\ } H^n(X, \omega_X) \to H^{2n}_{\mathrm{dR}}(X/k) \to 0 . $$
Hợp thành $H^n(X, \Omega^{n-1}_X) \to H^{2n-1}(X, \mathcal{Q}_n) \to H^n(X, \omega_X)$ là ánh xạ do $d$ cảm sinh, sai khác dấu. Nó bằng $0$ theo @lem:adrc-trace-exact, nên $\delta = 0$. Theo @lem:adrc-cup-duality, vết $H^n(X, \omega_X) \to k$ là đối ngẫu của $k \to H^0(X, \mathcal{O}_X)$, và ánh xạ này là một đẳng cấu (@prop:vlc-constants).

*Các phép ghép cặp.* Ta dùng các đối xích đầy đủ đối với một phủ afin hữu hạn (xem nhận xét sau @prop:adrc-cech). Tích của một đối xích của $\Omega^{\geq p}_X$ với một đối xích của $\Omega^{\geq n+1-p}_X$ bằng $0$. Vậy @eq:adrc-product cho ta một tích của các đối xích của $\Omega^{\geq p}_X$ và $\mathcal{Q}_{n+1-p}$ với giá trị trong $\Omega^\bullet_X$, và các phép ghép cặp
$$ H^i(X, \Omega^{\geq p}_X) \times H^{2n-i}(X, \mathcal{Q}_{n+1-p}) \to H^{2n}_{\mathrm{dR}}(X/k) \cong k . $$ {#eq:adrc-pairings}
Với $p = n + 1$, cả hai phức đều bằng $0$. Với $p = 0$, phép ghép cặp này là phép ghép cặp của định lý. Ta chỉ ra bằng quy nạp giảm theo $p$ rằng mọi phép ghép cặp @eq:adrc-pairings đều hoàn hảo.

*Bước quy nạp.* Giả sử khẳng định đúng với $p + 1$. Dãy @eq:adrc-truncation đối với $\Omega^{\geq p}_X$ và dãy @eq:adrc-quotients đối với $\mathcal{Q}_{n+1-p}$ cho ta hai hàng, trong đó hàng thứ hai đã được lấy đối ngẫu:
$$ \begin{array}{ccccccc} H^i(\Omega^{\geq p+1}_X) & \to & H^i(\Omega^{\geq p}_X) & \to & H^{i-p}(\Omega^p_X) & \xrightarrow{\delta} & H^{i+1}(\Omega^{\geq p+1}_X) \\ \downarrow & & \downarrow & & \downarrow & & \downarrow \\ H^{2n-i}(\mathcal{Q}_{n-p})^\vee & \to & H^{2n-i}(\mathcal{Q}_{n+1-p})^\vee & \to & H^{n-i+p}(\Omega^{n-p}_X)^\vee & \xrightarrow{\delta^\vee} & H^{2n-i-1}(\mathcal{Q}_{n-p})^\vee \end{array} $$ {#eq:adrc-ladder}
Cả hai hàng tiếp tục sang bên trái với $H^{i-p-1}(\Omega^p_X)$ và $H^{n-i+p+1}(\Omega^{n-p}_X)^\vee$. Mọi nhóm đều có số chiều hữu hạn.

Các ánh xạ giữa các nhóm của $\Omega^p_X$ và $\Omega^{n-p}_X$ đến từ tích cup và tích ngoài, sai khác dấu. Tích ngoài đồng nhất $\Omega^p_X$ với $(\Omega^{n-p}_X)^\vee \otimes \omega_X$, như trong chứng minh của @cor:sdua-hodge-symmetry. Vậy các ánh xạ này là đẳng cấu theo @lem:adrc-cup-duality. Theo giả thiết quy nạp, các ánh xạ ứng với $p + 1$ là đẳng cấu.

Mọi phép ghép cặp đều đến từ một tích của các đối xích. Vậy các hình vuông không chứa ánh xạ nối đều giao hoán. Với một hình vuông chứa $\delta$, lấy các đối chu trình $a$ của $\Omega^p_X[-p]$ và $b$ của $\mathcal{Q}_{n-p}$ có tổng các bậc toàn phần bằng $2n - 1$. Nâng chúng thành các đối xích $\tilde{a}$ của $\Omega^{\geq p}_X$ và $\tilde{b}$ của $\mathcal{Q}_{n+1-p}$. Theo @eq:adrc-leibniz (công thức này cũng đúng với tích cảm sinh), ta có
$$ \partial(\tilde{a} \cdot \tilde{b}) = \partial\tilde{a} \cdot \tilde{b} \pm \tilde{a} \cdot \partial\tilde{b} , $$
và hai hạng tử đại diện cho $\delta a \cdot b$ và $a \cdot \delta b$. Vế trái bằng $0$ trong $H^{2n}_{\mathrm{dR}}$. Vậy hình vuông giao hoán sai khác một dấu. Ta có thể đổi dấu của các ánh xạ thẳng đứng sao cho mọi hình vuông đều giao hoán. Theo bổ đề năm (@thm:chcx-five), ánh xạ ứng với $\Omega^{\geq p}_X$ là một đẳng cấu.
:::

Vậy $\dim_k H^i_{\mathrm{dR}}(X/k) = \dim_k H^{2n-i}_{\mathrm{dR}}(X/k)$. Điều này đúng trong mọi đặc số, và ta không dùng đến việc dãy phổ suy biến.

::: example ex:adrc-elliptic-pairing (Phép ghép cặp trên một đường cong eliptic)
Lấy $[\omega]$ và $[\eta]$ từ @eq:adrc-elliptic-basis. Theo @eq:adrc-product, tích $[\omega][\eta]$ chỉ có một thành phần là $-\frac{2x^2}{y}\,\omega$ trên $U_0 \cap U_1$, vì không có dạng nào bậc $2$. Tại $O$, thành phần này là $(-2w^{-1} + \cdots)(-2 + \cdots)\,dw$, với thặng dư $4$. Ta lấy vết là tổng các thặng dư trên một bao đóng đại số của $k$. Vậy $\operatorname{tr}([\omega][\eta]) = \pm 4$. Dấu này phụ thuộc vào ánh xạ nối được chọn trong @eq:sdua-repartitions, mà cuốn sách này không cố định. Theo quy tắc $\beta\alpha = -\alpha\beta$, các bình phương $[\omega]^2$ và $[\eta]^2$ bằng $0$. Ma trận của phép ghép cặp là $\pm\begin{pmatrix} 0 & 4 \\ -4 & 0 \end{pmatrix}$, và nó khả nghịch vì đặc số khác $2$.
:::

::: check chk:adrc-duality

1. Cho $k$ có đặc số $\ell > 0$. Chỉ ra rằng $c_1(\mathcal{L}^{\otimes \ell}) = 0$ với mọi bó khả nghịch $\mathcal{L}$.
2. Tìm các số Hodge của $\mathbb{P}^1 \times \mathbb{P}^2$ và số chiều của mọi $H^n_{\mathrm{dR}}$.
3. Chứng minh của @lem:adrc-trace-exact dùng $n \geq 2$ ở chỗ nào?
4. Phần nào của @thm:adrc-poincare không còn đúng với $X = \mathbb{A}^1$ trong đặc số $0$?
:::

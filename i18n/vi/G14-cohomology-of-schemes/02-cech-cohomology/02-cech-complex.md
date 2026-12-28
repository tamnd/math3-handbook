---
title: "Phức Čech"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/02-cech-complex.md
source_hash: "997b558a"
translator: agent
reviewed_by: ""
---

## Phức có thứ tự

Cho $X$ là một không gian tôpô và $\mathfrak{U} = (U_i)_{i \in I}$ là một phủ mở với tập chỉ số $I$ được sắp thứ tự toàn phần. Ta viết $U_{i_0 \dots i_p} = U_{i_0} \cap \dots \cap U_{i_p}$. A10 đã định nghĩa phức Čech $\check{C}^\bullet(\mathfrak{U}, \mathcal{G})$ của một tiền bó nhóm abel $\mathcal{G}$. Một đối xích $c \in \check{C}^p(\mathfrak{U}, \mathcal{G})$ là một họ các phần tử $c_{i_0 \dots i_p} \in \mathcal{G}(U_{i_0 \dots i_p})$, mỗi dãy tăng $i_0 < \dots < i_p$ một phần tử, và
$$ (dc)_{i_0 \dots i_{p+1}} = \sum_{k=0}^{p+1} (-1)^k \, c_{i_0 \dots \widehat{i_k} \dots i_{p+1}} , $$ {#eq:cech-d}
trong đó mỗi số hạng được thu hẹp lên $U_{i_0 \dots i_{p+1}}$. Nếu $\mathfrak{U}$ là vô hạn thì họ này là một phần tử bất kỳ của tích. Không gian rỗng có phủ với $I = \varnothing$, và phức của phủ này là $0$.

::: definition def:cech-cohomology (Đối đồng điều Čech) {lean="none: Mathlib có phức này dưới tên CategoryTheory.cechComplexFunctor, còn định nghĩa được để lại cho một lượt sau"}
**Đối đồng điều Čech** của $\mathfrak{U}$ với giá trị trong $\mathcal{G}$ là $\check{H}^p(\mathfrak{U}, \mathcal{G}) = H^p(\check{C}^\bullet(\mathfrak{U}, \mathcal{G}))$.
:::

Với ba tập $U_1, U_2, U_3$, phức có một số hạng cho mỗi tập, một số hạng cho mỗi cặp và một số hạng cho bộ ba (@fig:cech-nerve):
$$ \prod_i \mathcal{G}(U_i) \to \mathcal{G}(U_{12}) \times \mathcal{G}(U_{13}) \times \mathcal{G}(U_{23}) \to \mathcal{G}(U_{123}) , \qquad (dc)_{ij} = c_j - c_i , \qquad (dc)_{123} = c_{23} - c_{13} + c_{12} . $$ {#eq:cech-three}

::: figure fig:cech-nerve {fig=g14-cech-nerve width=0.95}
Trái: ba tập mở với các phần giao của chúng. Phải: tam giác ứng với ba tập đó. Mỗi đỉnh là một tập $U_i$, mỗi cạnh là một phần giao $U_{ij}$, và tam giác là $U_{123}$. Một đối xích bậc $0$, $1$ hoặc $2$ đặt một lát cắt lên mỗi đỉnh, lên mỗi cạnh hoặc lên tam giác.
:::

::: example ex:cech-three-pieces (Không gian bỏ đi gốc tọa độ)
Cho $X = \mathbb{A}^3_k \setminus \{0\}$ với các tọa độ $x_1, x_2, x_3$ và phủ gồm các tập $U_i = D(x_i)$. Các hàm trên $U_{i_0 \dots i_p}$ là các tổ hợp của những đơn thức $x_1^{a_1}x_2^{a_2}x_3^{a_3}$ trong đó số mũ âm chỉ xuất hiện ở các vị trí $i_0, \dots, i_p$. Các ánh xạ $d$ giữ nguyên đơn thức. Vậy phức là tổng trực tiếp của các phức nhỏ, mỗi $(a_1, a_2, a_3) \in \mathbb{Z}^3$ một phức. Phức nhỏ này chỉ phụ thuộc vào tập $N$ gồm các vị trí có số mũ âm, vì số hạng của $i_0 < \dots < i_p$ là $k$ nếu $N \subseteq \{i_0, \dots, i_p\}$ và là $0$ trong các trường hợp khác.

| $N$ | số chiều ở các bậc $0, 1, 2$ | đối đồng điều |
| --- | --- | --- |
| không có vị trí nào | $3 \to 3 \to 1$ | $k$ ở bậc $0$ |
| một vị trí | $1 \to 2 \to 1$ | $0$ |
| hai vị trí | $0 \to 1 \to 1$ | $0$ |
| cả ba vị trí | $0 \to 0 \to 1$ | $k$ ở bậc $2$ |

Với $N = \{1\}$, các ánh xạ là $c_1 \mapsto (c_{12}, c_{13}) = (-c_1, -c_1)$ và $(c_{12}, c_{13}) \mapsto c_{12} - c_{13}$, và dãy này là khớp. Các hàng khác cũng tương tự. Vậy $\check{H}^0 = k[x_1, x_2, x_3]$ và $\check{H}^1 = 0$, còn $\check{H}^2$ có cơ sở $x_1^{-a}x_2^{-b}x_3^{-c}$ với $a, b, c \geq 1$.
:::

## Mọi thứ tự cùng một lúc

Thứ tự của $I$ là một lựa chọn, và một ánh xạ giữa các tập chỉ số không nhất thiết giữ thứ tự đó. Vì vậy ta cũng dùng các dãy không tăng.

::: definition def:cech-alternating (Đối xích đầy đủ và đối xích thay phiên) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
*Phức Čech đầy đủ* $\check{C}_{\mathrm{full}}^\bullet(\mathfrak{U}, \mathcal{G})$ có các số hạng là $\prod \mathcal{G}(U_{i_0 \dots i_p})$, lấy trên mọi dãy $(i_0, \dots, i_p) \in I^{p+1}$, và vi phân là @eq:cech-d. Một đối xích $c$ của phức đầy đủ là một **đối xích thay phiên** nếu

1. ta có $c_{i_0 \dots i_p} = 0$ mỗi khi có hai chỉ số bằng nhau, và
2. đối xích $c$ đổi dấu khi ta đổi chỗ hai chỉ số kề nhau.

Các đối xích thay phiên bậc $p$ tạo thành nhóm $\check{C}_{\mathrm{alt}}^p(\mathfrak{U}, \mathcal{G})$.
:::

Nếu $2$ khả nghịch thì điều kiện 2 kéo theo điều kiện 1. Trong đặc số $2$ thì không như vậy, nên ta cần cả hai điều kiện.

Một bổ đề về các dãy so sánh ba phức này. Ta sẽ dùng lại bổ đề đó cho các phép làm mịn và cho các tích.

Gọi $L_p(I)$ là nhóm abel tự do trên $I^{p+1}$. Đặt $\partial(i_0, \dots, i_p) = \sum_k (-1)^k (i_0, \dots, \widehat{i_k}, \dots, i_p)$ với $p \geq 1$, và gọi $\varepsilon : L_0(I) \to \mathbb{Z}$ là tổng các hệ số. Khi đó $\partial\partial = 0$ và $\varepsilon\partial = 0$. Cho $\mathfrak{V} = (V_j)_{j \in J}$ là một phủ mở thứ hai của $X$, và giả sử với mỗi $j \in J$ ta có một tập khác rỗng $S(j) \subseteq I$ sao cho $V_j \subseteq U_i$ với mọi $i \in S(j)$. Một đồng cấu $\varphi : L_p(J) \to L_q(I)$ là *được mang bởi $S$* nếu $\varphi(j_0, \dots, j_p)$ chỉ chứa các dãy có các phần tử thuộc $S(j_0) \cup \dots \cup S(j_p)$. Khi đó ta định nghĩa $\varphi^\ast : \check{C}_{\mathrm{full}}^q(\mathfrak{U}, \mathcal{G}) \to \check{C}_{\mathrm{full}}^p(\mathfrak{V}, \mathcal{G})$ bởi
$$ (\varphi^\ast c)_{j_0 \dots j_p} = \sum_s n_s \, c_s |_{V_{j_0 \dots j_p}} \qquad \text{với } \varphi(j_0, \dots, j_p) = \sum_s n_s \, s . $$ {#eq:cech-carried}
Phép thu hẹp này có nghĩa, vì $V_{j_0 \dots j_p} \subseteq U_s$ với mỗi dãy $s$ xuất hiện. Với $\mathfrak{V} = \mathfrak{U}$ và $S(i) = \{i\}$, ta có $\partial^\ast = d$.

::: lemma lem:cech-carried (Hai ánh xạ được mang bởi $S$ thì đồng luân) {lean="none: phát biểu được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $\varphi, \psi : L_p(J) \to L_p(I)$, với mọi $p \geq 0$, là các đồng cấu được mang bởi $S$ và giao hoán với $\partial$. Giả sử $\varepsilon\varphi = \varepsilon\psi$ trên $L_0(J)$. Khi đó $\varphi^\ast$ và $\psi^\ast$ là các cấu xạ phức $\check{C}_{\mathrm{full}}^\bullet(\mathfrak{U}, \mathcal{G}) \to \check{C}_{\mathrm{full}}^\bullet(\mathfrak{V}, \mathcal{G})$, chúng đồng luân với nhau, và phép đồng luân là tự nhiên theo $\mathcal{G}$.
:::

::: proof
Quy tắc $\varphi \mapsto \varphi^\ast$ có tính cộng tính và đảo ngược thứ tự của các hợp thành. Vậy $\varphi^\ast d = d\varphi^\ast$ suy ra từ $\varphi\partial = \partial\varphi$. Ta dựng các đồng cấu $h_p : L_p(J) \to L_{p+1}(I)$ được mang bởi $S$ sao cho $\partial h_p + h_{p-1}\partial = \varphi - \psi$, trong đó $h_{-1} = 0$. Khi đó $dh^\ast + h^\ast d = \varphi^\ast - \psi^\ast$.

Với $a \in I$, đặt $a \cdot (i_0, \dots, i_p) = (a, i_0, \dots, i_p)$ và mở rộng thành một đồng cấu $L_p(I) \to L_{p+1}(I)$. Từ định nghĩa của $\partial$, ta được
$$ \partial(a \cdot z) = z - a \cdot \partial z \ \text{ với } z \in L_p(I), \ p \geq 1 , \qquad \partial(a \cdot z) = z - \varepsilon(z)(a) \ \text{ với } z \in L_0(I) . $$ {#eq:cech-cone}
Chọn $a(j) \in S(j)$ với mỗi $j$, và giả sử đã có $h_0, \dots, h_{p-1}$. Với một phần tử cơ sở $\mathbf{j} = (j_0, \dots, j_p)$, đặt $z = (\varphi - \psi - h_{p-1}\partial)(\mathbf{j})$ và $h_p(\mathbf{j}) = a(j_0) \cdot z$. Đồng cấu này được mang bởi $S$. Với $p = 0$, ta có $\varepsilon(z) = 0$, nên $\partial h_0(\mathbf{j}) = z$. Với $p \geq 1$, điều kiện đối với $h_{p-1}$ cho ta
$$ \partial z = (\varphi - \psi)(\partial\mathbf{j}) - \partial h_{p-1}(\partial\mathbf{j}) = h_{p-2}(\partial\partial\mathbf{j}) = 0 . $$
Vậy $\partial h_p(\mathbf{j}) = z$ theo @eq:cech-cone, và đó là điều kiện đối với $h_p$.
:::

::: proposition prop:cech-alternating (Ba phức, một đối đồng điều) {lean="none: phát biểu dùng các đối xích thay phiên, mà thư viện này chưa phát biểu"}

1. Các đối xích thay phiên tạo thành một phức con của phức đầy đủ. Phép thu hẹp lên các dãy tăng là một đẳng cấu phức $\check{C}_{\mathrm{alt}}^\bullet(\mathfrak{U}, \mathcal{G}) \to \check{C}^\bullet(\mathfrak{U}, \mathcal{G})$.
2. Phép bao hàm $\check{C}_{\mathrm{alt}}^\bullet(\mathfrak{U}, \mathcal{G}) \to \check{C}_{\mathrm{full}}^\bullet(\mathfrak{U}, \mathcal{G})$ là một tương đương đồng luân. Phép thu hẹp lên các dãy tăng $\check{C}_{\mathrm{full}}^\bullet(\mathfrak{U}, \mathcal{G}) \to \check{C}^\bullet(\mathfrak{U}, \mathcal{G})$ cũng vậy.

Nói riêng, các nhóm $\check{H}^p(\mathfrak{U}, \mathcal{G})$ không phụ thuộc vào thứ tự của $I$.
:::

::: proof
*Phần 1.* Cho $c$ là một đối xích thay phiên, và giả sử hai chỉ số của $(i_0, \dots, i_{p+1})$ bằng nhau, $i_a = i_b$ với $a < b$. Trong @eq:cech-d, các số hạng với $k \neq a, b$ bằng $0$. Dãy bỏ đi $i_a$ và dãy bỏ đi $i_b$ chỉ khác nhau ở chỗ một phần tử được chuyển qua $b - a - 1$ phần tử kề nhau. Vậy hai số hạng này cộng lại là $(-1)^a(-1)^{b-a-1}u + (-1)^bu = 0$ với $u = c_{i_0 \dots \widehat{i_b} \dots i_{p+1}}$. Bây giờ đổi chỗ hai chỉ số kề nhau ở các vị trí $m$ và $m + 1$. Các số hạng với $k \neq m, m + 1$ đổi dấu. Hai số hạng với $k = m$ và $k = m + 1$ đổi chỗ cho nhau, và các dấu $(-1)^m$ và $(-1)^{m+1}$ của chúng ngược nhau. Vậy $dc$ là thay phiên. Một đối xích thay phiên được xác định bởi các giá trị của nó trên các dãy tăng. Các giá trị này có thể là bất kỳ, vì mỗi dãy không có hai phần tử bằng nhau được sắp xếp bởi đúng một hoán vị, và ta dùng dấu của hoán vị đó.

*Phần 2.* Cho $\sigma : L_p(I) \to L_p(I)$ gửi một dãy có hai phần tử bằng nhau đến $0$, và gửi mọi dãy khác đến dãy đã được sắp xếp nhân với dấu của hoán vị sắp xếp. Đồng cấu này được mang bởi $S(i) = \{i\}$, và $\varepsilon\sigma = \varepsilon$. Theo định nghĩa, $\sigma^\ast$ là phép thu hẹp lên các dãy tăng, tiếp theo là nghịch đảo của đẳng cấu trong phần 1. Do đó $\sigma^\ast d = d\sigma^\ast$ với mọi phủ và mọi tiền bó. Lấy mọi $U_i$ bằng cùng một điểm và $\mathcal{G}$ có giá trị $\mathbb{Z}$. Khi đó các đối xích là mọi đồng cấu $L_p(I) \to \mathbb{Z}$, nên $\partial\sigma = \sigma\partial$. Theo @lem:cech-carried, ánh xạ $\sigma^\ast$ đồng luân với ánh xạ đồng nhất. Ảnh của nó gồm các đối xích thay phiên, và nó là ánh xạ đồng nhất trên các đối xích đó. Vậy phép bao hàm và $\sigma^\ast$ là nghịch đảo của nhau sai khác một phép đồng luân. Khẳng định cuối cùng suy ra từ đây và từ phần 1.
:::

Từ đây trở đi, một lớp trong $\check{H}^p(\mathfrak{U}, \mathcal{G})$ có thể được cho bởi một đối chu trình của bất kỳ phức nào trong ba phức.

## Các phủ mịn hơn

Một phủ $\mathfrak{V} = (V_j)_{j \in J}$ là một *phép làm mịn* của $\mathfrak{U}$ nếu có một ánh xạ $\lambda : J \to I$ sao cho $V_j \subseteq U_{\lambda(j)}$ với mọi $j$. Ánh xạ này cho ta cấu xạ phức
$$ \lambda^\ast : \check{C}_{\mathrm{full}}^\bullet(\mathfrak{U}, \mathcal{G}) \to \check{C}_{\mathrm{full}}^\bullet(\mathfrak{V}, \mathcal{G}) , \qquad (\lambda^\ast c)_{j_0 \dots j_p} = c_{\lambda(j_0) \dots \lambda(j_p)} |_{V_{j_0 \dots j_p}} , $$ {#eq:cech-refine}
và cấu xạ phức này gửi các đối xích thay phiên đến các đối xích thay phiên.

::: proposition prop:cech-refinement (Phép làm mịn) {lean="none: phát biểu được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Ánh xạ $\check{H}^p(\mathfrak{U}, \mathcal{G}) \to \check{H}^p(\mathfrak{V}, \mathcal{G})$ cảm sinh bởi $\lambda$ không phụ thuộc vào cách chọn $\lambda$. Nếu mỗi phủ trong hai phủ là một phép làm mịn của phủ kia thì ánh xạ này là một đẳng cấu.
:::

::: proof
Cho $\mu$ là một cách chọn thứ hai, và đặt $S(j) = \{\lambda(j), \mu(j)\}$. Đồng cấu $(j_0, \dots, j_p) \mapsto (\lambda(j_0), \dots, \lambda(j_p))$ và đồng cấu tương tự với $\mu$ thỏa mãn các giả thiết của @lem:cech-carried. Vậy $\lambda^\ast$ và $\mu^\ast$ đồng luân với nhau. Nếu $\mathfrak{U}$ cũng là một phép làm mịn của $\mathfrak{V}$ thì các hợp thành của hai ánh xạ ứng với các phép làm mịn của $\mathfrak{U}$ bởi $\mathfrak{U}$ và của $\mathfrak{V}$ bởi $\mathfrak{V}$. Ở đó ta có thể chọn ánh xạ đồng nhất.
:::

## Phức các bó

Bây giờ cho $\mathcal{F}$ là một bó nhóm abel trên $X$. Với $V \subseteq X$ mở, $\mathfrak{U} \cap V$ là phủ của $V$ gồm các tập $U_i \cap V$. Các nhóm $\check{C}^p(\mathfrak{U} \cap V, \mathcal{F})$ là các nhóm lát cắt trên $V$ của một bó $\check{\mathcal{C}}^p(\mathfrak{U}, \mathcal{F})$. Bó này là tích của các ảnh trực tiếp $j_\ast(\mathcal{F}|_{U_{i_0 \dots i_p}})$ theo các phép bao hàm $j : U_{i_0 \dots i_p} \to X$.

::: lemma lem:cech-resolution (Giải thức Čech) {lean="none: phát biểu dùng phức các bó của một phủ, mà thư viện này chưa phát biểu"}
Dãy các bó
$$ 0 \to \mathcal{F} \to \check{\mathcal{C}}^0(\mathfrak{U}, \mathcal{F}) \to \check{\mathcal{C}}^1(\mathfrak{U}, \mathcal{F}) \to \cdots $$ {#eq:cech-resolution}
là khớp. Chính xác hơn, cho $V$ là một tập mở chứa trong một $U_j$ nào đó. Khi đó phức các lát cắt trên $V$ đồng luân với $0$.
:::

::: proof
Phép đồng luân cần tìm là phép đồng luân trong chứng minh của @thm:grss-cech. Ta dùng các đối xích thay phiên. Với $p \geq 1$ và một đối xích $c$ bậc $p$ trên $V$, đặt $(hc)_{i_0 \dots i_{p-1}} = c_{j i_0 \dots i_{p-1}}$. Đây là một lát cắt trên $V \cap U_{i_0 \dots i_{p-1}}$, vì $V \subseteq U_j$. Với $p = 0$, đặt $hc = c_j \in \mathcal{F}(V)$. Đối xích $hc$ là thay phiên, và
$$ (hdc)_{i_0 \dots i_p} = (dc)_{j i_0 \dots i_p} = c_{i_0 \dots i_p} - \sum_{k=0}^{p} (-1)^k c_{j i_0 \dots \widehat{i_k} \dots i_p} = c_{i_0 \dots i_p} - (dhc)_{i_0 \dots i_p} . $$ {#eq:cech-homotopy}
Với $p = 0$, tổng này là $c_j$, tức là ảnh của $hc$ trong $\check{C}^0$. Vậy $hd + dh = 1$ ở mọi bậc $p \geq 0$, và với $s \in \mathcal{F}(V)$, họ $(s|_{V \cap U_i})_i$ có ảnh qua $h$ là $s$. Các tập $V$ chứa trong một $U_j$ nào đó tạo thành một cơ sở của tôpô, nên dãy các bó là khớp.
:::

## Từ các lớp Čech đến các lớp đối đồng điều

Cho $\mathcal{F} \to \mathcal{C}^\bullet(\mathcal{F})$ là giải thức Godement. Các nhóm $H^i(\Gamma(X, \mathcal{C}^\bullet(\mathcal{F})))$ là một delta-hàm tử khớp theo @prop:shfc-godement, và chúng bằng $0$ khi $i > 0$ và $\mathcal{F}$ là nội xạ. Vậy theo @cor:drvf-universal, chúng là các nhóm $H^i(X, \mathcal{F})$, cùng với các cấu xạ nối. Trong chương này ta luôn tính bằng giải thức này. Xét phức kép $K^{p,q} = \check{C}^p(\mathfrak{U}, \mathcal{C}^q(\mathcal{F}))$ và hai cấu xạ phức
$$ \check{C}^\bullet(\mathfrak{U}, \mathcal{F}) \xrightarrow{\ \alpha\ } \operatorname{Tot}(K) \xleftarrow{\ \beta\ } \Gamma(X, \mathcal{C}^\bullet(\mathcal{F})) . $$ {#eq:cech-map}
Ánh xạ $\alpha$ đến từ $\mathcal{F} \to \mathcal{C}^0(\mathcal{F})$. Ánh xạ $\beta$ gửi một lát cắt đến họ các thu hẹp của nó trong $K^{0,q}$. Mỗi $\mathcal{C}^q(\mathcal{F})$ là nhão, nên theo phần 1 của @thm:grss-cech, hàng $K^{\bullet,q}$ chỉ có đối đồng điều $\Gamma(X, \mathcal{C}^q(\mathcal{F}))$, ở bậc $0$. Theo @cor:chcx-rows-qis, $\beta$ là một tựa đẳng cấu. Vậy ta được *ánh xạ so sánh*
$$ \kappa^i = H^i(\beta)^{-1} H^i(\alpha) : \check{H}^i(\mathfrak{U}, \mathcal{F}) \to H^i(X, \mathcal{F}) . $$ {#eq:cech-kappa}

::: proposition prop:cech-map (Các quy tắc của ánh xạ so sánh) {lean="none: phát biểu dùng sự so sánh đối đồng điều Čech với đối đồng điều của bó, mà Mathlib không có"}

1. Ánh xạ $\kappa^0$ là ánh xạ đồng nhất của $\Gamma(X, \mathcal{F})$. Mọi $\kappa^i$ là tự nhiên theo $\mathcal{F}$. Nếu $\mathcal{F}$ là một môđun trên một bó vành $\mathcal{O}_X$ thì chúng tuyến tính trên $\Gamma(X, \mathcal{O}_X)$.
2. Dùng phức đầy đủ, ta được cùng ánh xạ đó. Nếu $\mathfrak{V}$ là một phép làm mịn của $\mathfrak{U}$ theo $\lambda$ thì $\kappa_{\mathfrak{V}}\lambda^\ast = \kappa_{\mathfrak{U}}$. Các ánh xạ $\kappa$ của $X$ và của một tập con mở $W$, với phủ $\mathfrak{U} \cap W$, giao hoán với các phép thu hẹp lên $W$.
3. Cho $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ là một dãy khớp các bó sao cho các lát cắt trên mọi $U_{i_0 \dots i_p}$ cũng tạo thành các dãy khớp. Khi đó $0 \to \check{C}^\bullet(\mathfrak{U}, \mathcal{F}') \to \check{C}^\bullet(\mathfrak{U}, \mathcal{F}) \to \check{C}^\bullet(\mathfrak{U}, \mathcal{F}'') \to 0$ là khớp, và $\kappa$ giao hoán với các cấu xạ nối.
:::

::: proof
Mọi phép xây dựng trong @eq:cech-map là các hàm tử của $\mathcal{F}$, và chúng tuyến tính đối với các môđun (@thm:shfc-compare). Với phức đầy đủ, các hàng vẫn có đối đồng điều như cần có, theo @prop:cech-alternating, và phép thu hẹp lên các dãy tăng giao hoán với $\alpha$ và $\beta$. Ánh xạ $\lambda^\ast$ trên các phức đầy đủ với giá trị trong $\mathcal{F}$ và trong mọi $\mathcal{C}^q(\mathcal{F})$ cũng giao hoán với $\alpha$ và $\beta$. Các phép thu hẹp lên $W$ cũng vậy, vì $\mathcal{C}^q(\mathcal{F})|_W = \mathcal{C}^q(\mathcal{F}|_W)$. Trong phần 3, một tích các dãy khớp là khớp, và các hàm tử $\mathcal{C}^q$ là khớp trên các lát cắt trên mỗi tập mở. Vậy $\alpha$ và $\beta$ là các cấu xạ giữa các dãy khớp ngắn các phức, và các cấu xạ như vậy giao hoán với các cấu xạ nối.
:::

Ở bậc $1$, ánh xạ so sánh luôn là đơn ánh, và đối hạt nhân của nó chứa trong $\prod_j H^1(U_j, \mathcal{F})$ (@eq:grss-cech-h1). Bổ đề tiếp theo nói điều này cho mỗi bậc $i$ mà ở đó các nhóm bậc thấp hơn của các phần giao bằng $0$.

::: lemma lem:cech-low (Các lớp bằng 0 trên các mảnh) {lean="none: phát biểu dùng sự so sánh đối đồng điều Čech với đối đồng điều của bó, mà Mathlib không có"}
Cho $i \geq 1$, và giả sử $H^q(U_{i_0 \dots i_p}, \mathcal{F}) = 0$ với mọi $q$ mà $0 < q < i$ và mọi $i_0 < \dots < i_p$. Khi đó $\kappa^q$ là một đẳng cấu với $q < i$, và dãy
$$ 0 \to \check{H}^i(\mathfrak{U}, \mathcal{F}) \xrightarrow{\ \kappa\ } H^i(X, \mathcal{F}) \to \prod_{j \in I} H^i(U_j, \mathcal{F}) $$ {#eq:cech-low}
là khớp, trong đó ánh xạ cuối cùng là phép thu hẹp lên các tập $U_j$.
:::

::: proof
Lấy dãy phổ thứ nhất của $K$ (@thm:dbcx-double). Dãy phổ này ứng với bộ lọc $F^m$ của $\operatorname{Tot}(K)$ bởi các phần có $p \geq m$. Các cột cho ta $E_1^{p,q} = \prod H^q(U_{i_0 \dots i_p}, \mathcal{F})$ và $E_2^{p,0} = \check{H}^p(\mathfrak{U}, \mathcal{F})$, và $E_r^{p,q} = 0$ với $0 < q < i$. Cho $n \leq i$. Một vi phân đi vào $E_r^{n,0}$ với $r \geq 2$ bắt đầu từ $E_r^{n-r,r-1}$. Số hạng này bằng $0$, vì hoặc $n - r < 0$ hoặc $0 < r - 1 < i$. Vậy $E_\infty^{n,0} = \check{H}^n(\mathfrak{U}, \mathcal{F})$. Đó là nhóm con $F^nH^n$ của $H^n = H^n(\operatorname{Tot}(K))$, và phép bao hàm được cảm sinh bởi $\alpha$. Do đó $\kappa^n$ là đơn ánh.

Các tầng khác của bộ lọc của $H^n$ là các nhóm $E_\infty^{p,n-p}$ với $p < n$. Chúng bằng $0$ nếu $0 < n - p < i$. Với $n < i$, điều này đúng cho mọi $p < n$, nên $\kappa^n$ là toàn ánh. Với $n = i$, điều này đúng cho $0 < p < i$, nên $F^1H^i = F^iH^i$ là ảnh của $\kappa^i$. Và $F^1H^i$ là hạt nhân của $H^i \to E_\infty^{0,i} \subseteq E_1^{0,i} = \prod_j H^i(U_j, \mathcal{F})$. Ánh xạ này được cảm sinh bởi phép chiếu từ $\operatorname{Tot}(K)$ lên cột $p = 0$ của nó. Hợp thành của $\beta$ và phép chiếu này thu hẹp một lát cắt của $\mathcal{C}^q(\mathcal{F})$ lên các tập $U_j$. Vậy ánh xạ này là phép thu hẹp các lớp.
:::

::: check chk:cech-complex

1. Với một phủ gồm bốn tập, $\check{C}^p$ có bao nhiêu số hạng khi $p = 0, 1, 2, 3$? Phức đầy đủ có bao nhiêu số hạng ở các bậc này?
2. Một đối xích $c$ bậc $1$ là một đối chu trình của phức đầy đủ. Chỉ ra rằng $c_{ii} = 0$ và $c_{ij} = -c_{ji}$. Vậy mỗi đối chu trình như vậy là thay phiên.
3. Các tập $U_1$ và $U_2$ phủ $X$. Dãy @eq:cech-low với $i = 1$ là dãy nào? So sánh với dãy Mayer-Vietoris.
:::

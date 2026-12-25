---
title: Đồng cấu và nhóm con đóng
source: content/G4-manifolds/12-lie-groups/05-lgp-closed-subgroups.md
source_hash: "4072ef4b"
translator: agent
reviewed_by: ""
---

Định thức $\det \colon \mathrm{GL}_n(\mathbb{R}) \to \mathbb{R}^{\times}$ trơn và có tính nhân, và đạo hàm của nó tại $I$ là vết (@sec:sie-level-sets). Ánh xạ $e^{i\theta} \mapsto R_\theta$ từ $S^1$ lên $SO(2)$ cũng trơn và có tính nhân. Các ánh xạ loại này mang theo toàn bộ cấu trúc của chương, và mục này chỉ ra cách chúng làm điều đó. Sau đó mục này trả lời một câu hỏi mà @sec:lgp-matrix-groups còn để ngỏ: những nhóm con nào của $\mathrm{GL}_n(\mathbb{R})$ là đa tạp con.

::: definition def:lgp-homomorphism (Đồng cấu nhóm Lie)
Một **đồng cấu nhóm Lie** là một ánh xạ trơn $F \colon G \to H$ giữa hai nhóm Lie với $F(gh) = F(g) F(h)$ với mọi $g, h \in G$. Nếu $F$ còn là một vi phôi thì nó là một đẳng cấu nhóm Lie.
:::

::: lean def:lgp-homomorphism
:::

Một nhóm con một tham số là một đồng cấu nhóm Lie $\mathbb{R} \to G$. Ánh xạ $\mathbb{R} \to S^1$, $t \mapsto e^{it}$, là một đồng cấu lên $S^1$ với hạt nhân $2\pi\mathbb{Z}$. Với mỗi $g \in G$, phép liên hợp $C_g(h) = g h g^{-1}$ là một đẳng cấu từ $G$ lên chính nó.

::: theorem thm:lgp-homomorphism (Đồng cấu và đạo hàm của chúng) {lean="none: phát biểu dùng ánh xạ mũ của một nhóm Lie, mà thư viện này chưa định nghĩa"}
Cho $F \colon G \to H$ là một đồng cấu nhóm Lie, và đặt $\varphi = dF_e \colon \mathfrak{g} \to \mathfrak{h}$.

1. $F(\exp v) = \exp\big( \varphi(v) \big)$ với mỗi $v \in \mathfrak{g}$.
2. $\varphi$ là một đồng cấu đại số Lie: $\varphi([v, w]) = [\varphi(v), \varphi(w)]$.
3. Nếu $G$ liên thông thì $F$ được xác định bởi $\varphi$.
:::

::: proof
1. Đường cong $t \mapsto F(\exp tv)$ là một nhóm con một tham số của $H$, vì nó là hợp của hai đồng cấu. Vận tốc của nó tại $0$ là $dF_e(v) = \varphi(v)$. Theo @thm:lgp-exponential, nó là $t \mapsto \exp\big( t\varphi(v) \big)$. Đặt $t = 1$.
2. Vì $F$ là một đồng cấu nên $F \circ L_g = L_{F(g)} \circ F$. Lấy đạo hàm tại $e$ rồi áp dụng cho $v$:
$$ dF_g \big( v^L(g) \big) = d(L_{F(g)})_e \, \varphi(v) = \varphi(v)^L\big( F(g) \big) . $$
Vậy $v^L$ liên hệ $F$ với $\varphi(v)^L$, và $w^L$ liên hệ với $\varphi(w)^L$. Theo mục 4 của @thm:vff-bracket-jacobi, $[v^L, w^L] = [v, w]^L$ liên hệ $F$ với $[\varphi(v)^L, \varphi(w)^L] = [\varphi(v), \varphi(w)]^L$. Lấy giá trị tại $e$: $\varphi([v, w]) = [\varphi(v), \varphi(w)]$.
3. Cho $F_1$ và $F_2$ là hai đồng cấu có cùng đạo hàm tại $e$. Theo 1, chúng trùng nhau trên $\exp(\mathfrak{g})$, và do đó trên nhóm con sinh bởi tập này. Nhóm con đó là $G$ theo @lem:lgp-generated.
:::

Phần 3 không nói rằng mỗi đồng cấu đại số Lie đều đến từ một đồng cấu nhóm. Ánh xạ đồng nhất của $\mathbb{R}$ là đạo hàm của $\mathbb{R} \to S^1$, $t \mapsto e^{it}$, nhưng không có đồng cấu $S^1 \to \mathbb{R}$ nào có đạo hàm là ánh xạ đồng nhất. Ảnh của một nhóm compact trong $\mathbb{R}$ sẽ là một nhóm con compact, nên là $\{0\}$. @sec:lgp-su2-so3 gặp lại đúng thất bại này trong $SO(3)$.

Hệ quả đầu tiên là một công thức mà định lý về đồng cấu cho ngay lập tức.

::: proposition prop:lgp-det-exp (Định thức và vết) {lean="none: Mathlib có hàm mũ ma trận, nhưng không có công thức này"}
Với mỗi $A \in M(n, \mathbb{R})$,
$$ \det e^A = e^{\operatorname{tr} A} . $$ {#eq:lgp-det-exp}
:::

::: proof
Ánh xạ $\det \colon \mathrm{GL}_n(\mathbb{R}) \to \mathrm{GL}_1(\mathbb{R}) = \mathbb{R}^{\times}$ là một đồng cấu nhóm Lie với $d\det_I = \operatorname{tr}$ (@sec:sie-level-sets). Ánh xạ mũ của $\mathbb{R}^{\times}$ là hàm $e^x$ thông thường, theo @prop:lgp-exp-local áp dụng cho các ma trận $1 \times 1$. Phần 1 của @thm:lgp-homomorphism cho $\det e^A = e^{\operatorname{tr} A}$.
:::

Với $A$ chéo, công thức là $\prod e^{a_{ii}} = e^{\sum a_{ii}}$, và với $A$ tam giác, đường chéo của $e^A$ là $e^{a_{ii}}$. Chứng minh trên không cần đến cả hai điều này. Nó cho thấy lần nữa rằng $\exp$ ánh xạ các ma trận có vết $0$ vào $SL(n, \mathbb{R})$, và rằng $\det e^A > 0$, nên $e^A$ luôn nằm trong thành phần đơn vị của $\mathrm{GL}_n(\mathbb{R})$.

Áp dụng phần 1 cho phép liên hợp $C_g$ của một nhóm ma trận. Đạo hàm của nó tại $I$ là $X \mapsto gXg^{-1}$, ký hiệu là $\operatorname{Ad}(g)$, và phần 1 trở thành $g e^X g^{-1} = e^{gXg^{-1}}$, điều cũng suy ra được từ chuỗi. Trong $SO(3)$, $\operatorname{Ad}(R) \hat{\mathbf{w}} = R \hat{\mathbf{w}} R^{\mathsf{T}} = \widehat{R\mathbf{w}}$ (@chk:lgp-closed-subgroups). Vậy $R \, R(\mathbf{n}, \theta) R^{\mathsf{T}} = R(R\mathbf{n}, \theta)$: liên hợp một phép quay sẽ di chuyển trục của nó và bảo toàn góc của nó.

## Định lý nhóm con đóng

Mỗi nhóm ma trận trong @prop:lgp-dimensions là một tập con đóng của $\mathrm{GL}_n(\mathbb{R})$, được cắt ra bởi các phương trình, và mỗi nhóm là một đa tạp con. Định lý tiếp theo nói rằng tính chất thứ nhất cho ngay tính chất thứ hai, không cần phương trình nào để lấy đạo hàm. Định lý này thuộc về von Neumann cho các nhóm ma trận [@vonneumann1929] và về Cartan trong trường hợp tổng quát [@cartan1930].

::: theorem thm:lgp-closed-subgroup (Nhóm con đóng của các nhóm ma trận) {lean="none: Mathlib không có định lý nhóm con đóng"}
Cho $H$ là một nhóm con của $\mathrm{GL}_n(\mathbb{R})$ đồng thời là một tập con đóng. Khi đó $H$ là một đa tạp con nhúng, nên là một nhóm Lie ma trận, và đại số Lie của nó là
$$ \mathfrak{h} = \{ X \in M(n, \mathbb{R}) : e^{tX} \in H \text{ với mọi } t \in \mathbb{R} \} . $$ {#eq:lgp-closed-algebra}
:::

Mệnh đề này được gọi là **định lý nhóm con đóng**. Phiên bản của nó cho một nhóm con đóng của một nhóm Lie bất kỳ có cùng chứng minh, với ánh xạ mũ của @def:lgp-exponential thay cho $e^X$. Trong chứng minh, $\lVert \cdot \rVert$ là một chuẩn trên $M(n, \mathbb{R})$, và $\log$ là nghịch đảo của $\exp$ gần $I$ trong $\mathrm{GL}_n(\mathbb{R})$ từ @prop:lgp-exp-local.

::: proof
*Bước 1: $\mathfrak{h}$ là một đại số Lie con của $M(n, \mathbb{R})$.* Nếu $X \in \mathfrak{h}$ thì $sX \in \mathfrak{h}$ với mỗi $s$. Cho $X, Y \in \mathfrak{h}$. Với $k$ lớn,
$$ e^{X/k} e^{Y/k} = \Big( I + \frac{X}{k} + O(k^{-2}) \Big) \Big( I + \frac{Y}{k} + O(k^{-2}) \Big) = I + \frac{X + Y}{k} + O(k^{-2}) , $$
nằm trong miền xác định của $\log$, và $\log(e^{X/k} e^{Y/k}) = (X + Y)/k + O(k^{-2})$. Vậy
$$ \big( e^{X/k} e^{Y/k} \big)^k = \exp\big( k \log(e^{X/k} e^{Y/k}) \big) = \exp\big( X + Y + O(k^{-1}) \big) \longrightarrow e^{X + Y} . $$ {#eq:lgp-lie-product}
Vế trái nằm trong $H$ với mỗi $k$, và $H$ đóng, nên $e^{X + Y} \in H$. Làm tương tự với $tX$ và $tY$ ta được $X + Y \in \mathfrak{h}$. Vậy $\mathfrak{h}$ là một không gian con tuyến tính, và là một tập con đóng của $M(n, \mathbb{R})$. Với móc, $e^{tX} e^{sY} e^{-tX} = e^{s \, e^{tX} Y e^{-tX}}$ nằm trong $H$ với mọi $s$, nên $e^{tX} Y e^{-tX} \in \mathfrak{h}$. Khi đó các tỉ sai phân $\frac{1}{t}\big( e^{tX} Y e^{-tX} - Y \big)$ nằm trong $\mathfrak{h}$, và giới hạn $XY - YX$ của chúng khi $t \to 0$ cũng vậy.

*Bước 2: các giá trị nhỏ của hàm mũ ngoài $\mathfrak{h}$ không rơi vào $H$.* Chọn một phần bù $\mathfrak{m}$ với $M(n, \mathbb{R}) = \mathfrak{h} \oplus \mathfrak{m}$. Ta khẳng định có một $\varepsilon > 0$ sao cho $e^Y \notin H$ với $Y \in \mathfrak{m}$ thỏa $0 < \lVert Y \rVert < \varepsilon$. Nếu không, có các $Y_k \in \mathfrak{m}$, $Y_k \ne 0$, $Y_k \to 0$ và $e^{Y_k} \in H$. Chuyển sang một dãy con với $Y_k / \lVert Y_k \rVert \to Y$, nên $Y \in \mathfrak{m}$ và $\lVert Y \rVert = 1$. Cố định $t$ và gọi $m_k$ là phần nguyên của $t / \lVert Y_k \rVert$. Khi đó $e^{m_k Y_k} = (e^{Y_k})^{m_k} \in H$, và $m_k Y_k \to tY$, vì $\big| m_k \lVert Y_k \rVert - t \big| \le \lVert Y_k \rVert$. Vì $H$ đóng nên $e^{tY} \in H$. Điều này đúng với mỗi $t$, nên $Y \in \mathfrak{h} \cap \mathfrak{m} = \{0\}$, mâu thuẫn với $\lVert Y \rVert = 1$.

*Bước 3: một bản đồ lát.* Đặt $\Phi \colon \mathfrak{h} \times \mathfrak{m} \to \mathrm{GL}_n(\mathbb{R})$, $\Phi(X, Y) = e^X e^Y$. Đạo hàm của nó tại $(0, 0)$ là $(X, Y) \mapsto X + Y$, một đẳng cấu lên $M(n, \mathbb{R})$. Theo định lý hàm ngược, $\Phi$ ánh xạ một lân cận $U_{\mathfrak{h}} \times U_{\mathfrak{m}}$ của $(0, 0)$ một cách vi phôi lên một tập mở $W \ni I$, và ta lấy $U_{\mathfrak{m}}$ nằm trong quả cầu bán kính $\varepsilon$ của Bước 2. Cho $g = e^X e^Y \in W$ với $X \in U_{\mathfrak{h}}$, $Y \in U_{\mathfrak{m}}$. Nếu $g \in H$ thì $e^Y = e^{-X} g \in H$, nên $Y = 0$ theo Bước 2. Ngược lại, $e^X \in H$. Vậy
$$ H \cap W = \Phi(U_{\mathfrak{h}} \times \{0\}) . $$
Với các cơ sở của $\mathfrak{h}$ và $\mathfrak{m}$, $\Phi^{-1}$ là một bản đồ lát của $H$ tại $I$ (@def:sie-slice-chart). Tại $h \in H$, phép tịnh tiến trái $L_h$ là một vi phôi của $\mathrm{GL}_n(\mathbb{R})$ ánh xạ $H$ lên $H$, nên $L_h \circ \Phi$ cho một bản đồ lát tại $h$. Theo @thm:sie-slice-chart, $H$ là một đa tạp con nhúng, và không gian tiếp xúc của nó tại $I$ là ảnh của $d\Phi_{(0, 0)}$ trên $\mathfrak{h} \times \{0\}$, tức là $\mathfrak{h}$.
:::

Giới hạn @eq:lgp-lie-product là **công thức tích Lie**. Nó nói rằng một dòng dọc theo $X + Y$ là giới hạn của các dòng ngắn luân phiên dọc theo $X$ và $Y$, cùng ý tưởng với hình vuông của các dòng trong @prop:vff-bracket-gap.

Một vài hệ quả đáng được nêu ra. Tâm của $SU(2)$, nhóm con ổn định của một vectơ dưới tác động của $SO(3)$, và nhóm các ma trận giao hoán với một ma trận cho trước đều là các nhóm con đóng, nên đều là các nhóm Lie.

Không thể bỏ tính đóng. Trong xuyến $T^2 = S^1 \times S^1$, xem như các ma trận chéo $\operatorname{diag}(e^{it}, e^{is})$ trong $\mathrm{GL}_2(\mathbb{C})$, tập $\{ (e^{it}, e^{i\sqrt{2}t}) : t \in \mathbb{R} \}$ là một nhóm con. Đó là đường thẳng trù mật của @prop:sie-dense-line, một đa tạp con dìm nhưng không nhúng. Bao đóng của nó là toàn bộ $T^2$, một nhóm con đóng có số chiều lớn hơn. Ngược lại, đường thẳng có hệ số góc $2/3$ khép lại thành một đường tròn (@fig:lgp-dense-subgroup).

::: figure fig:lgp-dense-subgroup {fig=g4-lgp-dense-subgroup width=1.0}
Hai nhóm con một tham số của xuyến $T^2$. (a) Hệ số góc $2/3$: đường cong $(e^{3it}, e^{2it})$ khép lại sau $t = 2\pi$, là một nhóm con đóng, nên là một đường tròn nhúng trong $T^2$. (b) Hệ số góc $\sqrt{2}$: đường cong $(e^{it}, e^{i\sqrt{2}t})$ với $0 \le t \le 40$ không bao giờ khép lại, và cuối cùng nó đến gần mọi điểm của $T^2$.
:::

## Nhóm con từ đại số con

Một nhóm con đóng có một đại số Lie con, và phần 2 của @thm:lgp-homomorphism nói rằng ánh xạ bao hàm mang móc thành móc. Chiều ngược lại đi qua định lý Frobenius của Chương 11, định lý đã tiên đoán điều này.

::: proposition prop:lgp-subalgebra (Đại số con cho nhóm con) {lean="none: chứng minh cần định lý Frobenius, mà Mathlib không có"}
Cho $G$ là một nhóm Lie và $\mathfrak{h} \subseteq \mathfrak{g}$ là một đại số Lie con. Khi đó lá đi qua $e$ của phân bố $D_g = \{ v^L(g) : v \in \mathfrak{h} \}$ là một nhóm con $H$, và là một đa tạp con dìm, đồng thời là một nhóm Lie với đại số Lie $\mathfrak{h}$.
:::

Ta đưa ra một phác thảo. Phân bố $D$ sinh bởi các trường $v^L$ với $v$ chạy trong một cơ sở của $\mathfrak{h}$, và $[v^L, w^L] = [v, w]^L$ với $[v, w] \in \mathfrak{h}$, nên $D$ đối hợp. @thm:frb-global-frobenius cho các lá. Mỗi $L_g$ ánh xạ $D$ vào chính nó, nên nó ánh xạ lá thành lá. Với $h \in H$, $L_{h^{-1}}$ ánh xạ lá $H$ thành một lá đi qua $h^{-1}h = e$, tức là lại $H$. Vậy $h^{-1}H = H$ với mỗi $h \in H$, và $H$ là một nhóm con. Tính trơn của các phép toán nhóm trên lá cần một tính chất của lá mà Chương 11 chưa chứng minh [@lee2013]. Trong $T^2$ với $\mathfrak{h}$ sinh bởi $(1, \sqrt{2})$, các lá là các đường thẳng của @prop:frb-kronecker-leaves, và $H$ là đường thẳng trù mật.

::: check chk:lgp-closed-subgroups
1. Chứng minh $R \hat{\mathbf{w}} R^{\mathsf{T}} = \widehat{R\mathbf{w}}$ với $R \in SO(3)$, từ $R(\mathbf{a} \times \mathbf{b}) = R\mathbf{a} \times R\mathbf{b}$.
2. Dùng @eq:lgp-closed-algebra để tìm đại số Lie của nhóm con đóng của $\mathrm{GL}_2(\mathbb{R})$ gồm các ma trận tam giác trên có $1$ trên đường chéo.
3. $e^{i\theta} \mapsto R_{2\theta}$ có phải là một đồng cấu nhóm Lie từ $S^1$ vào $SO(2)$ không? Đạo hàm của nó tại $1$ là gì, và hạt nhân của nó là gì?
:::

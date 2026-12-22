---
title: Ảnh trực tiếp và ảnh ngược
source: content/F6-category-theory/12-sheaves/07-shv-images.md
source_hash: "8b7758ba"
translator: agent
reviewed_by: ""
---

Mục này chuyển các bó dọc theo một ánh xạ liên tục $f \colon X \to Y$. Các bó trên $X$ được đẩy tới bằng nghịch ảnh của các tập mở, các bó trên $Y$ được kéo lùi bằng các mầm, và hai hàm tử này liên hợp với nhau.

## Hai hàm tử

::: definition def:shv-images (Ảnh trực tiếp và ảnh ngược)
Cho $f \colon X \to Y$ là ánh xạ liên tục. Với một bó $F$ trên $X$, **ảnh trực tiếp của bó** $f_\ast F$ là bó trên $Y$ với $f_\ast F(V) = F(f^{-1}(V))$ và các ánh xạ thu hẹp của $F$. Với một bó $G$ trên $Y$, **ảnh ngược của bó** $f^{-1} G$ là bó hóa của tiền bó
$$ P(U) = \operatorname{colim}_{V \supseteq f(U)} G(V) , $$ {#eq:shv-inverse-image}
với đối giới hạn lấy trên các tập mở $V$ của $Y$ chứa $f(U)$, được sắp theo quan hệ bao hàm đảo ngược.
:::

::: lean def:shv-images
:::

Các tập $f^{-1}(V)$ là mở vì $f$ liên tục (@def:tmap-continuous), và nghịch ảnh của một phủ của $V$ phủ $f^{-1}(V)$, nên $f_\ast F$ là một bó. Đối giới hạn trong @eq:shv-inverse-image là đối giới hạn lọc, như với một thớ. Với mỗi tập mở $V \ni f(x)$, tập mở $f^{-1}(V)$ chứa $x$ và $f(f^{-1}(V)) \subseteq V$. Vậy đối giới hạn kép cho thớ của $P$ tại $x$ là đối giới hạn trên các $V \ni f(x)$, và các thớ của $P$, cũng như các thớ của $f^{-1} G$ theo @thm:shv-sheafification, là
$$ (f^{-1} G)_x \cong G_{f(x)} . $$ {#eq:shv-inverse-stalk}
Theo ngôn ngữ không gian étalé, $f^{-1} G$ là bó các lát cắt liên tục của ánh xạ từ $\{ (x, g) : g \in G_{f(x)} \} \subseteq X \times \operatorname{Et}(G)$ tới $X$.

::: theorem thm:shv-image-adjunction (Ảnh ngược là liên hợp trái của ảnh trực tiếp)
Với một ánh xạ liên tục $f \colon X \to Y$, ảnh ngược $f^{-1} \colon \mathsf{Sh}(Y) \to \mathsf{Sh}(X)$ là liên hợp trái của ảnh trực tiếp $f_\ast \colon \mathsf{Sh}(X) \to \mathsf{Sh}(Y)$ (@def:adj-adjunction).
:::

::: proof
Cho $G$ là một bó trên $Y$ và $F$ là một bó trên $X$. Theo @def:shv-sheafification, các cấu xạ $f^{-1} G \to F$ tương ứng với các cấu xạ tiền bó $P \to F$. Theo tính chất phổ dụng của đối giới hạn, một cấu xạ như vậy là một họ các ánh xạ $\alpha_{U, V} \colon G(V) \to F(U)$ với $f(U) \subseteq V$, tương thích với các thu hẹp theo $U$ và theo $V$. Một cấu xạ $G \to f_\ast F$ là một họ các ánh xạ $\beta_V \colon G(V) \to F(f^{-1}(V))$, tự nhiên theo $V$. Ta có $f(U) \subseteq V$ khi và chỉ khi $U \subseteq f^{-1}(V)$. Vậy $\beta$ cho $\alpha_{U, V}(t) = \beta_V(t)|_U$, và $\alpha$ cho $\beta_V = \alpha_{f^{-1}(V), V}$. Hai phép gán này là nghịch đảo của nhau, và tự nhiên theo $F$ và $G$.
:::

::: lean thm:shv-image-adjunction
:::

@fig:shv-images vẽ hai hàm tử và kiểm tra phép liên hợp trong một trường hợp nhỏ.

::: figure fig:shv-images {fig=f6-shv-images width=0.95}
Ảnh trực tiếp và ảnh ngược dọc theo một ánh xạ liên tục. Bên trái: một ánh xạ liên tục $f \colon X \to Y$ cho ảnh trực tiếp $f_\ast \colon \mathsf{Sh}(X) \to \mathsf{Sh}(Y)$ và ảnh ngược $f^{-1} \colon \mathsf{Sh}(Y) \to \mathsf{Sh}(X)$, với $f^{-1} \dashv f_\ast$. Bên phải: với ánh xạ $f$ từ không gian rời rạc $\{p, q\}$ đến một điểm, một bó $F$ trên $\{p, q\}$ là một cặp tập, và $f_\ast F = F(p) \times F(q)$. Với $|A| = 2$, $|F(p)| = 2$ và $|F(q)| = 3$, chương trình đếm được $2^2 \cdot 3^2 = 36$ cấu xạ $f^{-1} A \to F$ và $6^2 = 36$ ánh xạ $A \to f_\ast F$, và kiểm tra rằng song ánh của phép liên hợp khớp chúng với nhau.
:::

::: example ex:shv-images (Ba cặp ảnh)
1. *Một tập con mở.* Với phép nhúng $j \colon U \to X$ của một tập mở, $j_\ast F(V) = F(V \cap U)$. Với $W \subseteq U$ mở, $W$ là tập mở nhỏ nhất của $X$ chứa $W$, nên $j^{-1} G(W) = G(W)$, tức là thu hẹp của $G$ về các tập con mở của $U$.
2. *Một ánh xạ đến một điểm.* Với $f \colon X \to \{\ast\}$, $f_\ast F$ là tập $F(X)$ các lát cắt toàn cục. Tiền bó của @eq:shv-inverse-image là tiền bó hằng $P_A$, nên $f^{-1} A = \underline{A}$ theo @prop:shv-constant. Phép liên hợp nói rằng một cấu xạ $\underline{A} \to F$ là một ánh xạ $A \to F(X)$, như trong @fig:shv-images.
3. *Một điểm.* Với phép nhúng $i \colon \{x\} \to X$, $i_\ast A$ là bó chọc trời $x_\ast A$ của @def:shv-skyscraper, điều này giải thích ký hiệu của nó. Theo @eq:shv-inverse-stalk, $i^{-1} G = G_x$. Phép liên hợp cho $\operatorname{Hom}(G_x, A) \cong \operatorname{Hom}(G, x_\ast A)$.
:::

Với $g \colon Y \to Z$, đẳng thức $(g \circ f)^{-1}(W) = f^{-1}(g^{-1}(W))$ cho $(g \circ f)_\ast = g_\ast \circ f_\ast$. Khi đó các liên hợp trái trùng nhau sai khác đẳng cấu, $(g \circ f)^{-1} \cong f^{-1} \circ g^{-1}$, vì liên hợp là duy nhất sai khác đẳng cấu.

## Hàm chỉnh hình {#sec:shv-link-n5 link=N5}

Mục này nối chương với N5, và phần còn lại của sách không phụ thuộc vào nó. Các hàm chỉnh hình trên các tập mở của $\mathbb{C}$ tạo thành một bó $\mathcal{O}$, vì tính chỉnh hình là một điều kiện địa phương, như trong @prop:shv-continuous. Một mầm tại $z_0$ là một chuỗi lũy thừa theo $z - z_0$ có bán kính hội tụ dương. Theo định lý đồng nhất, một lát cắt trên một tập mở liên thông được xác định bởi mầm của nó tại một điểm. Vậy, khác với không gian étalé của $C$, không gian étalé của $\mathcal{O}$ là không gian Hausdorff. Thác triển giải tích một mầm dọc theo các đường vạch ra một thành phần liên thông của $\operatorname{Et}(\mathcal{O})$. Với mầm của một hàm lôgarit tại $1$, thành phần này là mặt Riemann của hàm lôgarit, một không gian trên $\mathbb{C} \setminus \{0\}$ giống như đường xoắn ốc của @fig:shv-covering. Hàm mũ phức và số vòng quấn của @prop:shv-exponential trở lại trong N5.

G13 dựng các lược đồ từ các bó vành, và G7 nghiên cứu các hàm chính quy trên các đa tạp đại số, chúng tạo thành một bó. G4 làm việc với các hàm trơn trên đa tạp, chúng cũng tạo thành một bó, và G5 nghiên cứu các không gian phủ và các bó hằng địa phương.

::: check chk:shv-images
1. Với $f \colon \{p, q\} \to \{\ast\}$ và bó $F$ của hình vẽ, $f^{-1} f_\ast F$ là gì?
2. Với phép nhúng $j$ của $(0, 1)$ vào $\mathbb{R}$, $j_\ast \underline{\mathbb{Z}}$ trên $(-1, 2)$ là gì?
3. Thớ của $f^{-1} G$ tại $x$ là gì khi $f$ là ánh xạ hằng với giá trị $y$?
:::

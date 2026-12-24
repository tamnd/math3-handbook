---
title: "Định lý phân loại"
source: content/G12-lie-groups/10-compact-classification/06-ccls-theorem.md
source_hash: "6b99ccf0"
translator: agent
reviewed_by: ""
---

Còn lại hai câu hỏi. Một nhóm compact liên thông có được xác định bởi dữ liệu nghiệm của nó hay không? Và mỗi dữ liệu nghiệm có thuộc về một nhóm hay không? Với các xuyến, câu trả lời rất dễ: dữ liệu là một dàn không có nghiệm nào, và một dàn $X^\vee$ cho xuyến $iV/2\pi iX^\vee$ với $V = X^\vee \otimes \mathbb{R}$. Bây giờ ta thêm các nghiệm vào.

## Tính duy nhất

::: theorem thm:ccls-uniqueness (Dữ liệu nghiệm xác định nhóm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $G$ và $G_1$ là các nhóm Lie compact liên thông với các xuyến tối đại $T$ và $T_1$, và cho $f \colon X_*(T) \to X_*(T_1)$ là một đẳng cấu của các dữ liệu nghiệm của chúng.

1. Có một đẳng cấu $\phi \colon G \to G_1$ với $\phi(T) = T_1$ mà đạo hàm của nó trên $i\mathfrak{t}$ là $f$.
2. Nếu $\phi'$ là một đẳng cấu khác như vậy, thì có một $t \in T$ sao cho $\phi'(x) = \phi(txt^{-1})$ với mọi $x \in G$.
:::

::: proof
Kế hoạch như sau. Định lý đẳng cấu cho một đẳng cấu của các đại số Lie phức. Ta chọn các vectơ nghiệm sao cho nó đưa $\mathfrak{g}$ đến $\mathfrak{g}_1$. Sau đó các dàn cho thấy nó đi từ các nhóm phủ phổ dụng xuống $G$ và $G_1$.

*Phần 1, các đại số Lie.* Ta mở rộng $f$ thành một đẳng cấu tuyến tính $i\mathfrak{t} \to i\mathfrak{t}_1$. Nó đưa các đối nghiệm của $G$ đến các đối nghiệm của $G_1$. Nó cũng đưa $i\mathfrak{z}$ đến $i\mathfrak{z}_1$, vì đây là các tập gồm các vectơ mà tại đó mọi nghiệm đều triệt tiêu. Cho $\{\alpha_1, \dots, \alpha_\ell\}$ là một cơ sở nghiệm của $\Phi$. Các phần tử $\beta_i = f_*\alpha_i$ là một cơ sở nghiệm của $G_1$, và $f_*$ cho một đẳng cấu của các hệ nghiệm. Theo @thm:mtor-su2-root có các $E_i \in \mathfrak{g}_{\alpha_i}$ sao cho $F_i = -\sigma E_i$ thỏa mãn $[E_i, F_i] = \alpha_i^\vee$. Chọn $E'_i$ và $F'_i = -\sigma_1E'_i$ cho $\beta_i$ theo cùng cách, trong đó $\sigma_1$ là phép liên hợp phức của $(\mathfrak{g}_1)_{\mathbb{C}}$. Theo @thm:ccls-isomorphism có một đẳng cấu $g \colon \mathfrak{s}_{\mathbb{C}} \to (\mathfrak{s}_1)_{\mathbb{C}}$ với $E_i \mapsto E'_i$ và $F_i \mapsto F'_i$. Với $\Phi = \varnothing$, cả hai đại số đều bằng $0$.

Các ánh xạ $g\sigma$ và $\sigma_1g$ là phản tuyến tính, bảo toàn móc, và trùng nhau trên các $E_i$ và $F_i$. Các phần tử này sinh ra $\mathfrak{s}_{\mathbb{C}}$, nên $g\sigma = \sigma_1g$, và $g(\mathfrak{s}) = \mathfrak{s}_1$. Ta cũng có $g(\alpha_i^\vee) = \beta_i^\vee = f(\alpha_i^\vee)$, nên $g = f$ trên $i\mathfrak{t}_{\mathfrak{s}}$. Cùng với $f$ trên $i\mathfrak{z}$, ta được một đẳng cấu $\psi \colon \mathfrak{g} \to \mathfrak{g}_1$ của các đại số Lie mà mở rộng tuyến tính phức của nó là $f$ trên $i\mathfrak{t}$.

*Phần 1, các nhóm.* Cho $q \colon \widehat G \to G$ và $q_1 \colon \widehat G_1 \to G_1$ là các phép phủ phổ dụng. Theo @thm:lcor-integrate, $\psi$ là đạo hàm của một đẳng cấu $\Psi \colon \widehat G \to \widehat G_1$. Chứng minh của @thm:ccls-fundamental-group cho thấy rằng
$$ \ker q = \{ \widehat{\exp}(2\pi iH) : H \in X_*(T) \} , $$ {#eq:ccls-kernel}
và điều tương tự đúng cho $q_1$. Vì $f$ đưa $X_*(T)$ lên toàn bộ $X_*(T_1)$, ta được $\Psi(\ker q) = \ker q_1$. Vậy $\Psi$ cho một đẳng cấu $\phi \colon G \to G_1$ với đạo hàm $\psi$. Và $\phi(T) = \exp(\psi(\mathfrak{t})) = T_1$.

*Phần 2.* Tự đẳng cấu $\chi = \phi^{-1} \circ \phi'$ của $G$ là ánh xạ đồng nhất trên $T$. Vậy $d\chi$ biến mỗi không gian nghiệm thành chính nó, và $d\chi(E_i) = c_iE_i$ với một $c_i \in \mathbb{C}$. Vì $d\chi$ giao hoán với $\sigma$, ta có $d\chi(F_i) = \bar c_iF_i$. Móc $\alpha_i^\vee$ được giữ cố định, nên $|c_i| = 1$. Các $\alpha_i$ độc lập tuyến tính trên $i\mathfrak{t}$, nên có một $H \in i\mathfrak{t}$ sao cho $e^{i\alpha_i(H)} = c_i$ với mọi $i$. Với $t = \exp(iH)$, các ánh xạ $\operatorname{Ad}(t)$ và $d\chi$ trùng nhau trên $\mathfrak{t}$, trên các $E_i$ và trên các $F_i$. Các phần tử này sinh ra $\mathfrak{g}_{\mathbb{C}}$, nên $\chi(x) = txt^{-1}$.
:::

::: corollary cor:ccls-isomorphic (Các nhóm đẳng cấu) {lean="none: chứng minh cần các định lý về tính duy nhất và sự tồn tại cho dữ liệu nghiệm, mà thư viện này chưa phát biểu"}
Hai nhóm Lie compact liên thông đẳng cấu với nhau khi và chỉ khi các dữ liệu nghiệm của chúng đẳng cấu với nhau.
:::

::: proof
Nếu $\phi \colon G \to G_1$ là một đẳng cấu, thì $\phi(T)$ là một xuyến tối đại của $G_1$, và @prop:ccls-datum-of-group áp dụng được. Chiều ngược lại là @thm:ccls-uniqueness.
:::

Định lý này cũng mô tả các tự đẳng cấu của $G$. Gọi $\operatorname{Inn}(G)$ là nhóm các tự đẳng cấu trong $x \mapsto gxg^{-1}$, và gọi $\operatorname{Aut}(R)$ là nhóm các tự đẳng cấu của dữ liệu nghiệm $R$ của $G$. Nhóm này chứa $W$.

::: corollary cor:ccls-automorphisms (Các tự đẳng cấu ngoài) {lean="none: chứng minh cần định lý về tính duy nhất cho dữ liệu nghiệm, mà thư viện này chưa phát biểu"}
Cho $G$ là một nhóm Lie compact liên thông với dữ liệu nghiệm $R$ và một cơ sở nghiệm $B$. Khi đó
$$ \operatorname{Aut}(G)/\operatorname{Inn}(G) \cong \operatorname{Aut}(R)/W \cong \{ f \in \operatorname{Aut}(R) : f_*(B) = B \} . $$ {#eq:ccls-outer}
:::

::: proof
Với $f \in \operatorname{Aut}(R)$, cho $\phi_f$ là một tự đẳng cấu của $G$ có đạo hàm $f$ trên $i\mathfrak{t}$. Nó là duy nhất sai khác một tự đẳng cấu trong, nên $f \mapsto \phi_f$ cho một đồng cấu $\operatorname{Aut}(R) \to \operatorname{Aut}(G)/\operatorname{Inn}(G)$. Đồng cấu này là toàn ánh. Thật vậy, một tự đẳng cấu của $G$ đưa $T$ đến một liên hợp của $T$, nên sau một tự đẳng cấu trong, nó đưa $T$ đến $T$. Nếu $\phi_f$ là phép liên hợp bởi $g$, thì $g \in N(T)$, và $f$ là tác động của lớp của phần tử này trong $W$. Vậy hạt nhân là $W$. Với đẳng cấu thứ hai, ta dùng hai điều sau (@thm:mtor-weyl-roots). Các cơ sở nghiệm tương ứng với các buồng, và với hai cơ sở nghiệm, có đúng một phần tử của $W$ đưa cơ sở thứ nhất đến cơ sở thứ hai. Vậy mỗi lớp kề của $W$ trong $\operatorname{Aut}(R)$ chứa đúng một $f$ bảo toàn $B$.
:::

## Sự tồn tại

Bước đầu tiên đưa một đại số Lie phức nửa đơn đến một nhóm compact.

::: corollary cor:ccls-compact-group (Một nhóm compact cho mỗi đại số) {lean="none: chứng minh cần dạng thực compact của một đại số Lie phức, mà thư viện này chưa phát biểu"}
Cho $L$ là một đại số Lie phức nửa đơn, với $H$, $\mathfrak{u}$ và $\mathfrak{t}$ như trong @thm:ccls-compact-form. Có một nhóm Lie compact đơn liên $G$ có đại số Lie $\mathfrak{u}$, nên $\mathfrak{g}_{\mathbb{C}} \cong L$. Các nghiệm của $G$ đối với xuyến có đại số Lie $\mathfrak{t}$ là các nghiệm của $L$ đối với $H$.
:::

::: proof
Theo @thm:lhaa-compact-algebra, có một nhóm Lie compact có đại số Lie $\mathfrak{u}$, và đại số này có tâm bằng $0$. Thành phần đơn vị của nhóm đó có một nhóm phủ phổ dụng compact $G$ (@thm:ccls-weyl-finite). Các nghiệm trùng nhau theo @prop:mtor-roots-a9.
:::

::: theorem thm:ccls-existence (Mỗi dữ liệu nghiệm thuộc về một nhóm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với mỗi dữ liệu nghiệm $(X, \Phi, X^\vee, \Phi^\vee)$, có một nhóm Lie compact liên thông có dữ liệu nghiệm đẳng cấu với nó. (Nếu $\Phi$ có một thành phần thuộc kiểu $E_6$, $E_7$, $E_8$ hoặc $F_4$, chứng minh dùng định lý Serre mà A9 phát biểu không kèm chứng minh.)
:::

::: proof
Nếu $\Phi = \emptyset$ thì $\Phi^\vee = \emptyset$, và xuyến $iV/2\pi iX^\vee$ với $V = X^\vee \otimes \mathbb{R}$ có dữ liệu nghiệm này. Bây giờ cho $\Phi \ne \emptyset$.

*Đại số Lie.* Theo @lem:ccls-datum-space, $\Phi$ là một hệ nghiệm trong không gian sinh thực $E$ của nó. Nó là hợp trực giao của các hệ nghiệm bất khả quy (@prop:rsys-decomposition), và mỗi hệ này thuộc một trong các kiểu của @thm:dynk-root-systems. Với các kiểu từ $A_n$ đến $D_n$, các đại số Lie $\mathfrak{sl}(n + 1, \mathbb{C})$, $\mathfrak{so}(2n + 1, \mathbb{C})$, $\mathfrak{sp}(2n, \mathbb{C})$ và $\mathfrak{so}(2n, \mathbb{C})$ có các hệ nghiệm này. Với các kiểu ngoại lệ, ta dùng định lý Serre, mà A9 phát biểu không kèm chứng minh (@thm:dynk-serre). Với $G_2$, ta có thể thay bằng đại số của @thm:ccls-g2, mà chứng minh của nó không cần đến mục này. Tổng trực tiếp của các đại số ấy là một đại số Lie nửa đơn với hệ nghiệm $\Phi$.

*Nhóm phủ.* Theo @cor:ccls-compact-group, có một nhóm compact đơn liên $\widetilde S$ với đại số Lie phức hóa này. Cho $T_S$ là xuyến tối đại của nó có các nghiệm $\Phi$. Đặt $V = X^\vee \otimes \mathbb{R} = V_0 \oplus V_1$ như trong @lem:ccls-datum-space. Không gian $V_1$ là đối ngẫu của $E$, nên ta có thể đồng nhất nó với $i\mathfrak{t}_S$ theo cách mà các phần tử $\alpha^\vee \in \Phi^\vee$ là các đối nghiệm. Khi đó $\widehat G = iV_0 \times \widetilde S$ là một nhóm Lie với đại số Lie $iV_0 \oplus \mathfrak{s}$, và $iV$ là một đại số con abel tối đại của nó. Đặt $\Gamma = \{ \widehat{\exp}(2\pi iv) : v \in X^\vee \}$.

*Nhóm $\Gamma$ nằm trong tâm và rời rạc.* Với $v = v_0 + v_1 \in X^\vee$ và $\alpha \in \Phi$, ta có $\alpha(v_1) = \alpha(v) \in \mathbb{Z}$, nên $\exp(2\pi iv_1) \in Z(\widetilde S)$ theo @thm:ccls-center. Vậy $\Gamma$ nằm trong tâm. Ánh xạ $v \mapsto \widehat{\exp}(2\pi iv)$ từ $V$ lên nhóm con đóng $iV_0 \times T_S$ là một phép phủ với hạt nhân $\{0\} \times X_*(T_S)$. Hạt nhân này là $\mathbb{Z}\Phi^\vee$ theo @lem:ccls-simply-connected-lattice. Dàn $X^\vee$ chứa $\mathbb{Z}\Phi^\vee$ và rời rạc trong $V$. Vậy ảnh $\Gamma$ của nó rời rạc.

*Nhóm cần tìm.* Đặt $G = \widehat G/\Gamma$. Đây là một nhóm Lie liên thông với đại số Lie $iV_0 \oplus \mathfrak{s}$. Ảnh $T$ của $iV$ đẳng cấu với $iV/2\pi iX^\vee$, nên nó là một xuyến. Nhóm $G$ là tích của $T$ và ảnh của $\widetilde S$, và cả hai đều compact. Vậy $G$ compact, và $T$ là một xuyến tối đại. Với $H \in V$, ta có $\exp(2\pi iH) = e$ trong $G$ khi và chỉ khi $\widehat{\exp}(2\pi iH) \in \Gamma$. Điều này có nghĩa là $H \in X^\vee + \mathbb{Z}\Phi^\vee = X^\vee$. Vậy $X_*(T) = X^\vee$, và $X^*(T) = X$. Các nghiệm của $G$ là các nghiệm của $\widetilde S$, được mở rộng bằng $0$ trên $V_0$. Đây là các phần tử của $\Phi$, và các đối nghiệm là các phần tử của $\Phi^\vee$.
:::

::: theorem thm:ccls-classification (Phân loại các nhóm Lie compact liên thông) {lean="none: chứng minh cần các định lý về tính duy nhất và sự tồn tại cho dữ liệu nghiệm, mà thư viện này chưa phát biểu"}
Dữ liệu nghiệm cho một song ánh từ các lớp đẳng cấu của các nhóm Lie compact liên thông đến các lớp đẳng cấu của các dữ liệu nghiệm. Cho $G$ có dữ liệu nghiệm $(X, \Phi, X^\vee, \Phi^\vee)$. Khi đó:

1. Số chiều $\dim G$ là hạng của $X$ cộng với $|\Phi|$.
2. Nhóm $G$ là một xuyến khi và chỉ khi $\Phi$ rỗng. Nó nửa đơn khi và chỉ khi $\Phi$ sinh ra $X \otimes \mathbb{R}$.
3. Ta có $\pi_1(G) \cong X^\vee/\mathbb{Z}\Phi^\vee$ và $Z(G) \cong \operatorname{Hom}(X/\mathbb{Z}\Phi, U(1))$. Vậy $G$ đơn liên khi và chỉ khi $X^\vee = \mathbb{Z}\Phi^\vee$, và nó có tâm tầm thường khi và chỉ khi $X = \mathbb{Z}\Phi$.
:::

::: proof
Ánh xạ này được định nghĩa tốt và là đơn ánh theo @cor:ccls-isomorphic, và là toàn ánh theo @thm:ccls-existence. Khẳng định 1 là một phần của @prop:mtor-roots-a9, và nửa đầu của khẳng định 2 cũng vậy. Các nghiệm sinh ra $i\mathfrak{t}^*$ khi và chỉ khi chúng không cùng triệt tiêu tại một vectơ $\ne 0$ nào, tức là khi và chỉ khi $\mathfrak{z} = 0$. Khẳng định 3 gộp @thm:ccls-fundamental-group và @thm:ccls-center.
:::

Có một bước dựa trên một định lý mà cẩm nang này không chứng minh. Với các kiểu $E_6$, $E_7$, $E_8$ và $F_4$, sự tồn tại của đại số Lie đến từ định lý Serre. Với $G_2$, Mục 10.8 cho một cách xây dựng không cần đến định lý ấy. Mọi khẳng định khác của mục này đều có chứng minh đầy đủ.

## Các nhóm có một cặp nghiệm

Làm ví dụ, ta tìm mọi nhóm compact liên thông với $\mathfrak{s} \cong \mathfrak{su}(2)$. Vậy $\Phi = \{\pm\alpha\}$.

::: proposition prop:ccls-one-root (Một cặp nghiệm) {lean="none: chứng minh cần phép phân loại bằng dữ liệu nghiệm, mà thư viện này chưa phát biểu"}
Cho $k \ge 1$. Một nhóm compact liên thông với đại số Lie $\mathfrak{su}(2) \oplus \mathbb{R}^k$ đẳng cấu với đúng một trong các nhóm
$$ SU(2) \times U(1)^k , \qquad SO(3) \times U(1)^k , \qquad U(2) \times U(1)^{k - 1} . $$
:::

::: proof
Ta phân loại các cặp $\alpha \in X$, $\alpha^\vee \in X^\vee$ với $\langle\alpha, \alpha^\vee\rangle = 2$. Viết $\alpha = a\alpha_0$ và $\alpha^\vee = b\beta_0$ với các số nguyên $a, b \ge 1$ và các phần tử $\alpha_0$, $\beta_0$ không phải là $m$ lần một phần tử của dàn tương ứng với số nguyên $m \ge 2$ nào. Khi đó $ab\langle\alpha_0, \beta_0\rangle = 2$. Vậy $(a, b)$ là $(2, 1)$, $(1, 2)$ hoặc $(1, 1)$. Một đẳng cấu bảo toàn $a$ và $b$, nên ba trường hợp loại trừ lẫn nhau.

Cho $K \subset X^\vee$ là hạt nhân của $\alpha_0$, có hạng $k$. Trong hai trường hợp đầu, $\alpha_0(\beta_0) = 1$, nên $X^\vee = \mathbb{Z}\beta_0 \oplus K$. Trong cơ sở gồm $\beta_0$ và một cơ sở của $K$, ta có $\alpha = (2, 0)$ và $\alpha^\vee = (1, 0)$, hoặc $\alpha = (1, 0)$ và $\alpha^\vee = (2, 0)$. Đây là các dữ liệu nghiệm của $SU(2) \times U(1)^k$ và của $SO(3) \times U(1)^k$.

Trong trường hợp thứ ba, có một $v \in X^\vee$ với $\alpha(v) = 1$, vì $\alpha = \alpha_0$ không phải là $m$ lần một phần tử của $X$ với $m \ge 2$ nào. Khi đó $X^\vee = \mathbb{Z}v \oplus K$ và $\alpha^\vee = 2v + u$ với $u \in K$. Vì $\alpha^\vee$ không phải là hai lần một phần tử, $u \notin 2K$. Nếu ta thay $v$ bằng $v + w$ với $w \in K$, thì $u$ trở thành $u - 2w$. Vậy ta có thể đạt được rằng $u$ chỉ có các tọa độ $0$ và $1$ trong một cơ sở của $K$, và không phải mọi tọa độ đều bằng $0$. Một $u$ như vậy là một phần của một cơ sở của $K$. Vậy mọi dữ liệu nghiệm của trường hợp thứ ba đẳng cấu với nhau. Nhóm $U(2) \times U(1)^{k - 1}$ thuộc trường hợp này, vì $\alpha$ và $\alpha^\vee$ của $U(2)$ đều là $(1, -1)$.
:::

Với $k = 1$, đây là ba nhóm compact liên thông với đại số Lie $\mathfrak{u}(2)$. Với $k = 0$ có hai nhóm, $SU(2)$ và $SO(3)$.

::: check chk:ccls-theorem
1. Mỗi tự đẳng cấu của một xuyến có số chiều $2$ có là tự đẳng cấu trong không? Ở đây $\operatorname{Aut}(R)$ là gì?
2. Trong chứng minh của @thm:ccls-existence, vì sao $X^\vee$ chứa $\mathbb{Z}\Phi^\vee$?
3. Dữ liệu nghiệm nào thuộc về $SO(3) \times SO(3)$? Tìm $\operatorname{Aut}(G)/\operatorname{Inn}(G)$ cho nhóm này.
4. Hai nhóm compact liên thông với các dàn $X$ đẳng cấu và các hệ nghiệm $\Phi$ đẳng cấu có thể khác nhau không?
:::

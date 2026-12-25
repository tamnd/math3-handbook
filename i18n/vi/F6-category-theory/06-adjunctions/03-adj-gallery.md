---
title: Một bộ sưu tập các phép liên hợp
source: content/F6-category-theory/06-adjunctions/03-adj-gallery.md
source_hash: "48e78ce4"
translator: agent
reviewed_by: ""
---

Khi đã biết cần tìm gì, ta thấy các phép liên hợp xuất hiện trong mọi phần của các cuốn trước. Mục này tập hợp các ví dụ từ nhóm, vành, không gian, không gian vectơ và tập hợp. Với mỗi ví dụ, ta đưa ra song ánh giữa các tập hom, và thường cả đơn vị lẫn đối đơn vị.

## Abel hóa

Cho $G'$ là nhóm con hoán tử của một nhóm $G$, và cho $\pi_G \colon G \to G/G'$ là ánh xạ thương. Nhóm [[abelianization|abel hóa]] $G^{\mathrm{ab}} = G/G'$ là nhóm abel, và theo A3, @prop:hom-abelianization, mỗi đồng cấu từ $G$ tới một nhóm abel phân tích qua $\pi_G$ theo đúng một cách. Một đồng cấu $f \colon G \to H$ gửi hoán tử thành hoán tử, nên nó cảm sinh $f^{\mathrm{ab}} \colon G^{\mathrm{ab}} \to H^{\mathrm{ab}}$, và điều này làm cho abel hóa trở thành một hàm tử (@prop:fnt-abelianization-natural).

::: proposition prop:adj-abelianization (Abel hóa là một liên hợp trái)
Cho $I \colon \mathsf{Ab} \to \mathsf{Grp}$ là phép bao hàm. Khi đó $(-)^{\mathrm{ab}} \dashv I$, với song ánh
$$ \mathsf{Ab}(G^{\mathrm{ab}}, A) \to \mathsf{Grp}(G, I(A)), \qquad h \mapsto h \circ \pi_G . $$
Đơn vị là $\pi_G \colon G \to G^{\mathrm{ab}}$, và đối đơn vị $\varepsilon_A \colon A^{\mathrm{ab}} \to A$ là đẳng cấu $A/\{0\} \cong A$.
:::

::: proof
Theo phần 3 của A3, @prop:hom-abelianization, ánh xạ thương $\pi_G$ là một mũi tên phổ dụng từ $G$ tới $I$. Vậy @thm:adj-universal-arrows cho một liên hợp trái, với đơn vị $\pi$. Hàm tử mà định lý dựng lên gửi $f$ tới đồng cấu duy nhất $h$ với $h \circ \pi_G = \pi_H \circ f$, và đó chính là $f^{\mathrm{ab}}$. Với một nhóm abel $A$, nhóm con hoán tử là tầm thường. Theo @thm:adj-unit-counit, đối đơn vị $\varepsilon_A$ là chuyển vị của $1_A$: đồng cấu $A^{\mathrm{ab}} \to A$ với $\varepsilon_A \circ \pi_A = 1_A$. Vì $\pi_A$ là đẳng cấu $A \to A/\{0\}$, nên $\varepsilon_A$ là nghịch đảo của nó.
:::

::: lean prop:adj-abelianization
:::

Chẳng hạn, $S_3^{\mathrm{ab}} = S_3/A_3 \cong \mathbb{Z}/2$, chính là dấu. Vậy các đồng cấu từ $S_3$ tới một nhóm abel $A$ là các đồng cấu $\mathbb{Z}/2 \to A$, mỗi đồng cấu ứng với một phần tử $a$ của $A$ với $2a = 0$. Nhóm tự do trên $S$ có abel hóa là $\mathbb{Z}^{(S)}$, như @sec:adj-preserves chỉ ra bằng cách hợp thành các phép liên hợp.

## Vành nhóm và các phần tử khả nghịch

Với một vành $R$, các phần tử khả nghịch tạo thành một nhóm $R^{\times}$, [[group-of-units|nhóm các phần tử khả nghịch]], và một đồng cấu vành gửi phần tử khả nghịch thành phần tử khả nghịch. Vậy $R \mapsto R^{\times}$ là một hàm tử $\mathsf{Ring} \to \mathsf{Grp}$. Nó có một liên hợp trái.

Cho $G$ là một nhóm. Vành nhóm $\mathbb{Z}[G]$ là nhóm abel tự do $\mathbb{Z}^{(G)}$, với cơ sở gồm các $e_g$ với $g \in G$, và với phép nhân
$$ \Big(\sum_g a_g e_g\Big) \Big(\sum_h b_h e_h\Big) = \sum_{g, h} a_g b_h \, e_{gh} . $$
Phép nhân này song tuyến tính, có tính kết hợp vì phép nhân của $G$ có tính kết hợp, và $e_1$, ứng với phần tử đơn vị $1$ của $G$, là phần tử đơn vị của nó. Vậy $\mathbb{Z}[G]$ là một vành, giao hoán khi và chỉ khi $G$ là nhóm abel. Mỗi $e_g$ là một phần tử khả nghịch, với nghịch đảo $e_{g^{-1}}$. @exr:adj-group-ring chỉ ra rằng một đồng cấu vành $\mathbb{Z}[G] \to R$ cũng chính là một đồng cấu nhóm $G \to R^{\times}$, nên $\mathbb{Z}[G] \dashv (-)^{\times}$. Chẳng hạn, viết nhóm $\mathbb{Z}/n$ theo lối cộng, khi đó $e_0$ là phần tử đơn vị của $\mathbb{Z}[\mathbb{Z}/n]$. Một đồng cấu từ $\mathbb{Z}[\mathbb{Z}/n]$ tới một vành giao hoán $R$ là một phần tử $u \in R$ với $u^n = 1$, ảnh của phần tử cơ sở $e_1$ ứng với phần tử sinh $1$ của $\mathbb{Z}/n$. Một đồng cấu từ $\mathbb{Z}[x]/(x^n - 1)$ tới $R$ cũng là như vậy, theo A4, @prop:pring-universal. Vậy hai vành biểu diễn cùng một hàm tử trên $\mathsf{CRing}$, và $\mathbb{Z}[\mathbb{Z}/n] \cong \mathbb{Z}[x]/(x^n - 1)$ theo @cor:yon-iso, áp dụng trong phạm trù đối.

## Rời rạc, quên và thô

Hàm tử quên $U \colon \mathsf{Top} \to \mathsf{Set}$ có một liên hợp trái và một liên hợp phải. Với một tập $S$, cho $D(S)$ là $S$ với [[discrete-topology|tôpô rời rạc]], trong đó mọi tập con đều mở, và cho $I(S)$ là $S$ với [[indiscrete-topology|tôpô thô]], trong đó chỉ có $\varnothing$ và $S$ là mở. Một ánh xạ tập hợp $S \to T$ liên tục cả khi xem như $D(S) \to D(T)$ lẫn khi xem như $I(S) \to I(T)$, nên $D$ và $I$ là các hàm tử $\mathsf{Set} \to \mathsf{Top}$.

::: proposition prop:adj-discrete-indiscrete (Không gian rời rạc và không gian thô)
Có các phép liên hợp $D \dashv U \dashv I$. Với một tập $S$ và một không gian $X$,
$$ \mathsf{Top}(D(S), X) = \mathsf{Set}(S, U(X)) , \qquad \mathsf{Set}(U(X), S) = \mathsf{Top}(X, I(S)) , $$
trong đó cả hai song ánh đều gửi một ánh xạ tới chính nó.
:::

::: proof
Mọi ánh xạ $f \colon D(S) \to X$ đều liên tục, vì $f^{-1}(V)$ mở trong $D(S)$ với mọi $V$. Mọi ánh xạ $g \colon X \to I(S)$ đều liên tục, vì $g^{-1}(\varnothing) = \varnothing$ và $g^{-1}(S) = X$ là mở. Vậy trong cả hai đẳng thức, hai vế chứa cùng các ánh xạ. Các song ánh là ánh xạ đồng nhất, nên tính tự nhiên nói rằng hợp thành với một ánh xạ liên tục $u$ rồi quên tôpô cũng giống như quên tôpô trước rồi hợp thành với $U(u)$. Điều này đúng vì $U$ không thay đổi các ánh xạ.
:::

::: lean prop:adj-discrete-indiscrete
:::

Đơn vị của $D \dashv U$ là ánh xạ đồng nhất $S \to U(D(S))$, và đối đơn vị $D(U(X)) \to X$ là ánh xạ đồng nhất trên các điểm, ánh xạ này liên tục từ tôpô rời rạc sang tôpô của $X$. Với $U \dashv I$, đơn vị là ánh xạ đồng nhất $X \to I(U(X))$, liên tục khi đi vào tôpô thô. @fig:adj-gallery vẽ ba hàm tử, với ký hiệu $\bot$ giữa hai hàm tử khi hàm tử phía trên là liên hợp trái của hàm tử phía dưới.

::: figure fig:adj-gallery {fig=f6-adj-gallery width=0.6}
Ba hàm tử $D \dashv U \dashv I$ giữa các tập hợp và các không gian. Hàm tử rời rạc $D$ và hàm tử thô $I$ đi từ $\mathsf{Set}$ tới $\mathsf{Top}$, và hàm tử quên $U$ đi theo chiều ngược lại. $D$ là liên hợp trái của $U$, và $U$ là liên hợp trái của $I$. Chương trình liệt kê mọi tôpô trên các tập có nhiều nhất $3$ điểm: có $1$, $1$, $4$ và $29$ tôpô như vậy. Với mỗi không gian $X$ và mỗi tập $S$ có nhiều nhất $3$ phần tử, nó đếm các ánh xạ liên tục $D(S) \to X$ và $X \to I(S)$, và kiểm tra rằng chúng là mọi ánh xạ tập hợp $S \to U(X)$ và $U(X) \to S$.
:::

Hàm tử rời rạc $D$ không có liên hợp trái trên toàn bộ $\mathsf{Top}$, theo @sec:adj-preserves. Trên các không gian liên thông đường địa phương thì nó có. Một ánh xạ liên tục từ một không gian $X$ như vậy tới một không gian rời rạc là hằng trên mỗi [[path-component|thành phần liên thông đường]], nên nó là một ánh xạ từ tập $\pi_0(X)$ các thành phần liên thông đường. Ngược lại, các thành phần liên thông đường của một không gian như vậy là mở, nên mỗi ánh xạ hằng trên chúng đều liên tục (@exr:adj-pi0).

## Đường chéo, tích và đối tích

Cho $\mathcal{C}$ là một phạm trù, và cho $\Delta \colon \mathcal{C} \to \mathcal{C} \times \mathcal{C}$ là hàm tử đường chéo, với $\Delta(Z) = (Z, Z)$ và $\Delta(f) = (f, f)$. Một cấu xạ $\Delta(Z) \to (X, Y)$ trong $\mathcal{C} \times \mathcal{C}$ là một cặp cấu xạ $Z \to X$ và $Z \to Y$. Theo @def:lim-product, các cặp như vậy tương ứng với các cấu xạ $Z \to X \times Y$, qua $(f, g) \mapsto \langle f, g \rangle$. Vậy
$$ (\mathcal{C} \times \mathcal{C})(\Delta(Z), (X, Y)) \cong \mathcal{C}(Z, X \times Y) . $$
Khi $\mathcal{C}$ có tích của mọi cặp vật, việc chọn một tích cho mỗi cặp cho ta một hàm tử $\times \colon \mathcal{C} \times \mathcal{C} \to \mathcal{C}$, theo @thm:adj-universal-arrows ở dạng đối ngẫu, và $\Delta \dashv \times$. Tương tự, khi $\mathcal{C}$ có đối tích của mọi cặp vật, ta có $\sqcup \dashv \Delta$:
$$ \mathcal{C}(X \sqcup Y, Z) \cong (\mathcal{C} \times \mathcal{C})((X, Y), \Delta(Z)) , \qquad [f, g] \mapsto (f, g) . $$
Đối đơn vị của $\Delta \dashv \times$ tại $(X, Y)$ là cặp phép chiếu $(p_X, p_Y) \colon \Delta(X \times Y) \to (X, Y)$, và đơn vị của nó tại $Z$ là ánh xạ đường chéo $\langle 1_Z, 1_Z \rangle \colon Z \to Z \times Z$. @fig:adj-diagonal vẽ cả hai phép liên hợp.

::: figure fig:adj-diagonal {fig=f6-adj-diagonal width=0.85}
Đối tích, đường chéo và tích: $\sqcup \dashv \Delta \dashv \times$. Bên trái: một cặp ánh xạ $X \to Z$ và $Y \to Z$, tức là một cấu xạ $(X, Y) \to \Delta(Z)$ của $\mathsf{Set} \times \mathsf{Set}$, là một ánh xạ $X \sqcup Y \to Z$. Bên phải: một cặp ánh xạ $Z \to X$ và $Z \to Y$, tức là một cấu xạ $\Delta(Z) \to (X, Y)$, là một ánh xạ $Z \to X \times Y$. Chương trình lấy mọi tập $X$, $Y$, $Z$ có nhiều nhất $3$ phần tử. Nó kiểm tra rằng các ánh xạ $X \sqcup Y \to Z$, với $X \sqcup Y = (X \times \{1\}) \cup (Y \times \{2\})$, tương ứng một đối một với các cặp ánh xạ $X \to Z$ và $Y \to Z$ qua phép thu hẹp. Nó cũng kiểm tra rằng các ánh xạ $Z \to X \times Y$ tương ứng với các cặp $Z \to X$ và $Z \to Y$ qua hai phép chiếu.
:::

Trong $\mathsf{Set}$, liên hợp trái là hợp rời và liên hợp phải là tích Descartes. Trong $\mathsf{Ab}$, cả hai đều là tổng trực tiếp $X \oplus Y$, với các đơn vị và đối đơn vị khác nhau. Trong phạm trù của một tập sắp thứ tự bộ phận, cả hai liên hợp của hàm tử đường chéo tồn tại khi và chỉ khi mỗi cặp phần tử có cận dưới lớn nhất và cận trên nhỏ nhất.

## Lũy thừa

Trong $\mathsf{Set}$, một ánh xạ hai biến là một ánh xạ một biến có giá trị là các ánh xạ. Với các tập $X$, $Y$ và $Z$, cho $Z^Y$ là tập mọi ánh xạ $Y \to Z$. Một ánh xạ $f \colon X \times Y \to Z$ cho dạng curry $\hat f \colon X \to Z^Y$ của nó, với $\hat f(x)(y) = f(x, y)$.

::: proposition prop:adj-exponential (Luật mũ như một phép liên hợp)
1. Với mỗi tập $Y$, hàm tử $- \times Y \colon \mathsf{Set} \to \mathsf{Set}$ là liên hợp trái của $(-)^Y$, với song ánh $f \mapsto \hat f$ từ $\mathsf{Set}(X \times Y, Z)$ tới $\mathsf{Set}(X, Z^Y)$.
2. Cho $Y$ là một không gian Hausdorff compact địa phương, và cho $C(Y, Z)$ là không gian các ánh xạ liên tục $Y \to Z$ với tôpô compact-mở. Khi đó $- \times Y \colon \mathsf{Top} \to \mathsf{Top}$ là liên hợp trái của $C(Y, -)$, qua cùng song ánh $f \mapsto \hat f$.
:::

::: proof
1. Nghịch đảo của $f \mapsto \hat f$ gửi $g \colon X \to Z^Y$ tới $(x, y) \mapsto g(x)(y)$. Với $u \colon X' \to X$ và $k \colon Z \to Z'$, cả hai vế của @eq:adj-natural đều gửi $(x', y)$ tới $k(f(u(x'), y))$, nên song ánh là tự nhiên.
2. Theo phần 1 của G1, @thm:fsp-exponential-law, nếu $f$ liên tục thì mỗi $\hat f(x)$ liên tục và $\hat f \colon X \to C(Y, Z)$ liên tục. Theo phần 2 của định lý đó, với $Y$ Hausdorff compact địa phương, một ánh xạ liên tục $g \colon X \to C(Y, Z)$ là $\hat f$ với ánh xạ liên tục $f(x, y) = g(x)(y)$. Vậy $f \mapsto \hat f$ là một song ánh giữa các ánh xạ liên tục. Tính tự nhiên là phép tính của phần 1, vì $C(Y, k)$ là phép hợp thành với $k$ và $u \times 1_Y$ liên tục.
:::

::: lean prop:adj-exponential
:::

Đối đơn vị tại $Z$ là ánh xạ lấy giá trị $\mathrm{ev} \colon Z^Y \times Y \to Z$, $(g, y) \mapsto g(y)$, tức là chuyển vị của $1_{Z^Y}$. Đơn vị tại $X$ là $X \to (X \times Y)^Y$, $x \mapsto (y \mapsto (x, y))$. Theo @eq:adj-transpose, mỗi $f \colon X \times Y \to Z$ bằng $\mathrm{ev} \circ (\hat f \times 1_Y)$, và @fig:adj-exponential minh họa điều này cho ba tập nhỏ. Mệnh đề cho công thức đếm $|Z|^{|X| |Y|} = (|Z|^{|Y|})^{|X|}$ với các tập hữu hạn.

::: figure fig:adj-exponential {fig=f6-adj-exponential width=0.85}
Một ánh xạ $X \times Y \to Z$ và dạng curry của nó, trên các tập hữu hạn. Bên trái: một ánh xạ $f \colon X \times Y \to Z$ phân tích thành $\mathrm{ev} \circ (\hat f \times 1_Y)$, trong đó $\mathrm{ev} \colon Z^Y \times Y \to Z$ là phép lấy giá trị và $\hat f \colon X \to Z^Y$ là dạng curry. Mũi tên $\hat f \times 1_Y$ được vẽ nét đứt. Bên phải: $X = \{0, 1, 2\}$, $Y = \{0, 1\}$ và $Z = \{0, 1\}$, với $f(x, y) = 1$ khi $x + y$ lẻ. Lưới cho các giá trị của $f$, một chấm đặc ứng với $1$, và mỗi cột là ánh xạ $\hat f(x) \colon Y \to Z$. Chương trình kiểm tra rằng phép currying là một song ánh từ $2^6 = 64$ ánh xạ $X \times Y \to Z$ tới $(2^2)^3 = 64$ ánh xạ $X \to Z^Y$, và rằng $\mathrm{ev} \circ (\hat f \times 1_Y) = f$ với mỗi $f$. Chương trình cũng kiểm tra tính tự nhiên theo $X$: với $u \colon X' \to X$, dạng curry của $f \circ (u \times 1_Y)$ là $\hat f \circ u$.
:::

Phần thứ hai của @prop:adj-exponential là luật mũ của G1 viết bằng ngôn ngữ của phép liên hợp. Với một số không gian $Y$, chẳng hạn $\mathbb{Q}$, hàm tử $- \times Y$ không có liên hợp phải trên $\mathsf{Top}$. Tích với $\mathbb{Q}$ không bảo toàn một số ánh xạ thương, và @sec:adj-preserves chỉ ra rằng một liên hợp trái bảo toàn đối giới hạn, chẳng hạn các thương.

Cùng một khuôn mẫu đúng với các không gian vectơ. Cho $V$ là một không gian vectơ trên một trường $K$, và cho $\operatorname{Hom}(V, W)$ là không gian các ánh xạ tuyến tính $V \to W$. Một ánh xạ tuyến tính $U \otimes V \to W$ là một ánh xạ song tuyến tính $U \times V \to W$, theo định nghĩa của [[tensor-product|tích tensor]] (A2, @thm:tp-universal). Một ánh xạ song tuyến tính $\beta$ là một ánh xạ tuyến tính $u \mapsto \beta(u, -)$ từ $U$ tới $\operatorname{Hom}(V, W)$. Vậy
$$ \mathsf{Vect}_K(U \otimes V, W) \cong \mathsf{Vect}_K(U, \operatorname{Hom}(V, W)) , $$
tự nhiên theo $U$ và $W$, và $- \otimes V \dashv \operatorname{Hom}(V, -)$.

## Ảnh và nghịch ảnh

Một tập sắp thứ tự bộ phận là một phạm trù, với một cấu xạ $x \to y$ khi $x \le y$, và một ánh xạ đơn điệu là một hàm tử. Giữa các tập sắp thứ tự bộ phận, mọi hình vuông cấu xạ đều giao hoán, nên tính tự nhiên của một phép liên hợp tự động đúng. Một phép liên hợp $F \dashv G$ giữa các ánh xạ đơn điệu nói rằng
$$ F(x) \le y \iff x \le G(y) . $$

Cho $f \colon X \to Y$ là một ánh xạ giữa các tập, và sắp thứ tự các tập con của $X$ và của $Y$ theo quan hệ bao hàm. Khi đó [[set-image|ảnh]] $f_\ast(A) = f(A)$ và [[preimage|nghịch ảnh]] $f^\ast(B) = f^{-1}(B)$ là các ánh xạ đơn điệu, và
$$ f(A) \subseteq B \iff A \subseteq f^{-1}(B) , $$
vì cả hai đều nói rằng $f(a) \in B$ với mỗi $a \in A$. Vậy $f_\ast \dashv f^\ast$. Nghịch ảnh cũng có một liên hợp phải. Đặt $\forall_f(A) = \{y \in Y : f^{-1}(\{y\}) \subseteq A\}$. Khi đó $f^{-1}(B) \subseteq A$ đúng khi và chỉ khi mỗi $y \in B$ có thớ nằm trong $A$, tức là khi $B \subseteq \forall_f(A)$. Vậy $f_\ast \dashv f^\ast \dashv \forall_f$.

Với phép chiếu $f \colon X \times Y \to Y$, một tập con $A$ của $X \times Y$ là một quan hệ. Khi đó $f_\ast(A)$ là tập các $y$ sao cho $(x, y) \in A$ với một $x$ nào đó, và $\forall_f(A)$ là tập các $y$ sao cho $(x, y) \in A$ với mọi $x$. Hai lượng từ của lôgic là hai liên hợp của nghịch ảnh, một nhận xét của Lawvere (@exr:adj-lawvere). @sec:adj-galois nghiên cứu các phép liên hợp giữa các tập sắp thứ tự bộ phận nói chung.

::: check chk:adj-gallery
1. Tính abel hóa của nhóm quaternion $Q_8$, và đếm các đồng cấu từ $Q_8$ tới $\mathbb{Z}/4$.
2. Cho $f \colon \{1, 2, 3\} \to \{a, b\}$ gửi $1, 2$ tới $a$ và $3$ tới $b$. Tính $f_\ast(\{1\})$, $f^\ast(\{a\})$, $\forall_f(\{1, 3\})$ và $\forall_f(\{1, 2\})$.
3. Cho $Y = \{0, 1\}$. Mô tả đơn vị $X \to (X \times Y)^Y$ tại $X = \{\ast\}$, và đếm các ánh xạ $X \times Y \to Z$ với $|X| = 2$ và $|Z| = 3$.
:::

---
title: "Cấu xạ vào các bó và ánh xạ khung"
source: content/F10-topos-theory/07-geometric-morphisms/05-gmor-continuous.md
source_hash: "1863836f"
translator: agent
reviewed_by: ""
---

Định lý Diaconescu mô tả các cấu xạ hình học vào $\mathsf{PSh}(\mathcal{C})$. Một tôpô $J$ trên $\mathcal{C}$ thu hẹp các hàm tử phẳng lại thành những hàm tử tôn trọng các phủ. Như trước, $\mathcal{E} = \mathsf{Sh}(\mathcal{D}, K)$ được cho bởi một site nhỏ, và bây giờ $(\mathcal{C}, J)$ cũng là một site nhỏ.

## Hàm tử phẳng liên tục

Một hàm tử $A \colon \mathcal{C} \to \mathcal{E}$ là *liên tục* nếu với mỗi $c$ và mỗi $S \in J(c)$, họ các ánh xạ $A(g) \colon A(\operatorname{dom} g) \to A(c)$, với $g \in S$, là toàn cấu đồng thời. Cho $\mathsf{Flat}_J(\mathcal{C}, \mathcal{E})$ là phạm trù con đầy đủ của $\mathsf{Flat}(\mathcal{C}, \mathcal{E})$ trên các hàm tử phẳng liên tục.

::: theorem thm:gmor-continuous (Cấu xạ hình học vào một topos các bó) {lean="none: chương này không có liên kết với Lean"}
Hàm tử $f \mapsto f^\ast \mathbf{a} \mathsf{y}$, $\alpha \mapsto \alpha \mathbf{a} \mathsf{y}$, là một tương đương
$$ \mathsf{Geom}(\mathcal{E}, \mathsf{Sh}(\mathcal{C}, J)) \simeq \mathsf{Flat}_J(\mathcal{C}, \mathcal{E}) . $$
Với một hàm tử phẳng liên tục $A$, ảnh ngược của cấu xạ hình học là hạn chế của $- \otimes_{\mathcal{C}} A$ lên các bó, và ảnh trực tiếp là $X \mapsto \mathcal{E}(A(-), X)$.
:::

::: proof
Cho $\iota \colon \mathsf{Sh}(\mathcal{C}, J) \to \mathsf{PSh}(\mathcal{C})$ là cấu xạ hình học với $\iota^\ast = \mathbf{a}$ và phép bao hàm làm $\iota_\ast$ (@ex:gmor-examples). Phép hợp thành với $\iota$ là một hàm tử $\mathsf{Geom}(\mathcal{E}, \mathsf{Sh}(\mathcal{C}, J)) \to \mathsf{Geom}(\mathcal{E}, \mathsf{PSh}(\mathcal{C}))$, với $f \mapsto \iota f$ và $\alpha \mapsto \alpha \mathbf{a}$. Hợp thành tiếp với $\Phi$ của @thm:gmor-diaconescu, nó là hàm tử của định lý. Ta chỉ ra rằng nó đầy đủ và trung thành, và rằng ảnh cốt yếu của nó gồm các hàm tử phẳng liên tục.

*Đầy đủ và trung thành.* Phép bao hàm $\iota_\ast$ đầy đủ và trung thành, nên đối đơn vị $\varepsilon \colon \mathbf{a} \iota_\ast \Rightarrow 1$ là một đẳng cấu (@thm:adj-reflective). Một phép biến đổi $\alpha \colon f^\ast \Rightarrow g^\ast$ được khôi phục từ $\alpha \mathbf{a}$: nó là $\alpha \mathbf{a} \iota_\ast$ hợp thành với $\varepsilon$ ở hai phía. Ngược lại, cho $\beta \colon f^\ast \mathbf{a} \Rightarrow g^\ast \mathbf{a}$, và cho $\alpha$ là $\beta \iota_\ast$ hợp thành với $\varepsilon$ ở hai phía. Với một tiền bó $P$ có đơn vị $\eta_P \colon P \to \iota_\ast \mathbf{a} P$, ánh xạ $\mathbf{a} \eta_P$ là một đẳng cấu có nghịch đảo $\varepsilon_{\mathbf{a} P}$, theo đẳng thức tam giác. Khi đó tính tự nhiên của $\beta$ tại $\eta_P$ cho $\alpha_{\mathbf{a} P} = \beta_P$. Vậy $\alpha \mapsto \alpha \mathbf{a}$ là một song ánh.

*Ảnh nằm trong các hàm tử liên tục.* Cho $A = f^\ast \mathbf{a} \mathsf{y}$. Nó là phẳng, vì nó là $\Phi(\iota f)$. Cho $S \in J(c)$, xem như một tiền bó con của $\mathsf{y}(c)$. Các ánh xạ $\hat{g} \colon \mathsf{y}(\operatorname{dom} g) \to S$ với $g \in S$ là toàn cấu đồng thời, vì $g = \hat{g}(1)$. Ánh xạ $\mathbf{a}(S \to \mathsf{y}(c))$ là một đẳng cấu (@prop:shfs-local-iso). Các liên hợp trái $\mathbf{a}$ và $f^\ast$ bảo toàn các họ toàn cấu đồng thời. Vậy các ánh xạ $A(g)$ là toàn cấu đồng thời, và $A$ là liên tục.

*Mỗi hàm tử phẳng liên tục nằm trong ảnh.* Cho $A$ phẳng và liên tục, và cho $R(X) = \mathcal{E}(A(-), X)$. Ta chỉ ra rằng $R(X)$ là một bó. Cho $S \in J(c)$. Theo @prop:gtop-matching-map, điều kiện bó trên $S$ nói rằng mỗi ánh xạ $S \to R(X)$ mở rộng được theo đúng một cách dọc theo $S \subseteq \mathsf{y}(c)$. Theo phép liên hợp của @thm:kan-yoneda-extension, điều này nói rằng mỗi ánh xạ $S \otimes A \to X$ mở rộng được theo đúng một cách dọc theo ánh xạ $m \colon S \otimes A \to \mathsf{y}(c) \otimes A = A(c)$. Vậy chỉ cần $m$ là một đẳng cấu. Nó là một đơn cấu, vì $- \otimes A$ bảo toàn các đơn cấu. Các hợp thành của nó với các ánh xạ $\mathsf{y}(\operatorname{dom} g) \otimes A \to S \otimes A$ là các ánh xạ $A(g)$, và các ánh xạ này là toàn cấu đồng thời. Vậy $m$ là một toàn cấu, và là một đẳng cấu theo @cor:shfs-balanced.

Vậy $R$ lấy giá trị trong các bó. Với một bó $F$, $\mathcal{E}(F \otimes A, X) \cong \operatorname{Hom}(F, R X)$, nên hạn chế của $- \otimes A$ lên các bó là liên hợp trái của $R$. Nó bảo toàn các giới hạn hữu hạn, vì phép bao hàm và $- \otimes A$ bảo toàn chúng. Điều này cho một cấu xạ hình học $f \colon \mathcal{E} \to \mathsf{Sh}(\mathcal{C}, J)$. Với mỗi tiền bó $P$,
$$ \mathcal{E}(P \otimes A, X) \cong \operatorname{Hom}(P, R X) \cong \operatorname{Hom}(\mathbf{a} P, R X) \cong \mathcal{E}(\mathbf{a} P \otimes A, X) , $$
một cách tự nhiên theo $X$, vì $R X$ là một bó. Theo bổ đề Yoneda, $P \otimes A \cong f^\ast \mathbf{a} P$. Với $P = \mathsf{y}(c)$, ta được $f^\ast \mathbf{a} \mathsf{y} \cong A$.
:::

## Cấu xạ site

Một hàm tử theo chiều ngược lại giữa các site cho một cấu xạ hình học, nếu nó phẳng và tôn trọng các phủ.

::: definition def:gmor-site-morphism (Cấu xạ site) {lean="none: chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ và $(\mathcal{D}, K)$ là các site nhỏ. Một **cấu xạ site** $(\mathcal{D}, K) \to (\mathcal{C}, J)$ là một hàm tử $u \colon \mathcal{C} \to \mathcal{D}$ có hai tính chất.

1. Hàm tử $\mathbf{a} \mathsf{y} u \colon \mathcal{C} \to \mathsf{Sh}(\mathcal{D}, K)$ là phẳng.
2. Với mỗi $S \in J(c)$, sàng sinh bởi các mũi tên $u(g)$, $g \in S$, nằm trong $K(u c)$.
:::

Cấu xạ site chỉ ngược chiều hàm tử $u$, theo chiều của cấu xạ hình học mà nó cho. Nhiều sách thay vào đó đòi hỏi $u$ bảo toàn các giới hạn hữu hạn. Đòi hỏi đó chỉ có nghĩa khi $\mathcal{C}$ có các giới hạn hữu hạn, và mệnh đề sau chỉ ra rằng đó là một trường hợp riêng.

::: proposition prop:gmor-site-morphism (Một cấu xạ site cho một cấu xạ hình học) {lean="none: chương này không có liên kết với Lean"}
Một cấu xạ site $u$ cho một cấu xạ hình học $f \colon \mathsf{Sh}(\mathcal{D}, K) \to \mathsf{Sh}(\mathcal{C}, J)$ với $f^\ast \mathbf{a} \mathsf{y}(c) \cong \mathbf{a} \mathsf{y}(u c)$. Nếu $\mathcal{C}$ và $\mathcal{D}$ có các giới hạn hữu hạn, thì một hàm tử $u$ bảo toàn các giới hạn hữu hạn và có tính chất 2 là một cấu xạ site.
:::

::: proof
Cho $A = \mathbf{a} \mathsf{y} u$; hàm tử này là phẳng. Về tính liên tục, cho $S \in J(c)$, và cho $T \in K(u c)$ là sàng sinh bởi các $u(g)$. Như trong chứng minh của @thm:gmor-continuous, các ánh xạ $\mathbf{a} \mathsf{y}(h)$ với $h \in T$ là toàn cấu đồng thời lên $\mathbf{a} \mathsf{y}(u c)$. Mỗi $h \in T$ có dạng $u(g) h'$, nên $\mathbf{a} \mathsf{y}(h)$ phân tích qua $A(g)$. Một họ mà một họ toàn cấu đồng thời phân tích qua nó thì là toàn cấu đồng thời. Vậy $A$ là liên tục, và @thm:gmor-continuous cho $f$ với $f^\ast \mathbf{a} \mathsf{y} \cong A$.

Nếu $u$ bảo toàn các giới hạn hữu hạn thì $A$ cũng vậy: phép nhúng Yoneda bảo toàn các giới hạn, và $\mathbf{a}$ bảo toàn các giới hạn hữu hạn. Theo @thm:gmor-lex-extension, $A$ là phẳng.
:::

Với một ánh xạ liên tục $h \colon X \to Y$, ánh xạ $h^{-1} \colon \mathsf{Open}(Y) \to \mathsf{Open}(X)$ bảo toàn các giao hữu hạn và các phủ. Vậy nó là một cấu xạ site. Theo mệnh đề tiếp theo, cấu xạ hình học của nó đẳng cấu với cấu xạ hình học của @ex:gmor-examples, vì cả hai ảnh ngược đều gửi $\mathsf{y}(V)$ đến $\mathsf{y}(h^{-1}(V))$.

## Khung và locale

Với một khung $L$, viết $\mathsf{Sh}(L)$ cho $\mathsf{Sh}(L, J)$ với tôpô hợp của @prop:gtop-join-topology. Ở đây $\mathsf{y}(a)$ là một bó: $\mathsf{y}(a)(b)$ có một phần tử khi $b \leq a$ và không có phần tử nào trong các trường hợp khác, và nếu $\bigvee S = b$ và mọi $s \in S$ đều thỏa mãn $s \leq a$ thì $b \leq a$.

::: proposition prop:gmor-frames (Ánh xạ khung là cấu xạ hình học) {lean="none: chương này không có liên kết với Lean"}
Cho $L$ và $M$ là các khung. Khi đó $\mathsf{Geom}(\mathsf{Sh}(L), \mathsf{Sh}(M))$ tương đương với tập các ánh xạ khung $M \to L$. Ở đây $\varphi \leq \psi$ nghĩa là $\varphi(b) \leq \psi(b)$ với mọi $b$, và tập sắp thứ tự này là một phạm trù có nhiều nhất một mũi tên từ $\varphi$ đến $\psi$. Cấu xạ của $\varphi$ có $f^\ast \mathsf{y}(b) = \mathsf{y}(\varphi(b))$.
:::

::: proof
*Các bó dưới cuối.* Cho $F \subseteq 1$ là một bó con, và cho $D$ là tập các $b$ có $F(b) = 1$. Nó là một tập dưới. Nếu $b = \bigvee S$ với $S \subseteq D$, thì điều kiện bó đặt $b$ vào $D$. Vậy $D$ chứa hợp $a$ của nó, và $F = \mathsf{y}(a)$. Vì $\mathsf{y}(a) \leq \mathsf{y}(a')$ khi và chỉ khi $a \leq a'$, các vật con của $1$ là các $\mathsf{y}(a)$, được sắp thứ tự như $L$. Một họ $\mathsf{y}(a_i) \to \mathsf{y}(a)$ là toàn cấu đồng thời khi và chỉ khi $\bigvee a_i = a$. Điều này suy ra từ @lem:gmor-jointly-epic tại phần tử của $\mathsf{y}(a)(a)$: sàng các $d \leq a$ nằm dưới một $a_i$ nào đó phải phủ $a$.

*Từ cấu xạ đến ánh xạ khung.* Theo @thm:gmor-continuous, một cấu xạ hình học $f$ được cho bởi hàm tử phẳng liên tục $A = f^\ast \mathsf{y}$. Vì $f^\ast$ bảo toàn các đơn cấu và $1$, mỗi $A(b)$ là vật dưới cuối, nên $A(b) \cong \mathsf{y}(\varphi(b))$ với đúng một $\varphi(b) \in L$. Khi đó $\varphi$ bảo toàn các giao hữu hạn, vì $f^\ast$ bảo toàn $1$ và các tích thớ, và $\mathsf{y}(b) \times \mathsf{y}(b') = \mathsf{y}(b \wedge b')$. Tính liên tục tại sàng của một phủ $b = \bigvee S$ cho $\varphi(b) = \bigvee \varphi(S)$. Vậy $\varphi$ là một ánh xạ khung.

*Từ ánh xạ khung đến cấu xạ.* Cho $\varphi \colon M \to L$ là một ánh xạ khung, và cho $A = \mathsf{y} \varphi$. Nó bảo toàn các giao hữu hạn và phần tử lớn nhất, và đó là các giới hạn hữu hạn của $M$. Vậy $A$ là phẳng theo @thm:gmor-lex-extension. Nó là liên tục theo tiêu chuẩn cho các họ toàn cấu đồng thời ở trên.

*Các phép biến đổi.* Một ánh xạ vào một vật dưới cuối là duy nhất nếu nó tồn tại. Vậy có nhiều nhất một phép biến đổi tự nhiên $\mathsf{y} \varphi \Rightarrow \mathsf{y} \psi$, và có một phép như vậy khi và chỉ khi $\varphi \leq \psi$. Mỗi hàm tử phẳng liên tục đẳng cấu với đúng một $\mathsf{y} \varphi$. Vậy $\mathsf{Flat}_J(M, \mathsf{Sh}(L))$ tương đương với tập sắp thứ tự các ánh xạ khung.
:::

Theo ngôn ngữ của Chương 2, một ánh xạ locale $L \to M$ là một ánh xạ khung $M \to L$. Vậy các topos locale, sai khác tương đương, cùng các cấu xạ hình học sai khác đẳng cấu, chính là các locale cùng các ánh xạ giữa chúng. Điều này chứng minh khẳng định của Chương 4 sau @thm:gira-localic.

Với các không gian, khung làm mất một phần thông tin. Một ánh xạ liên tục $h \colon X \to Y$ cho ánh xạ khung $h^{-1}$. Hai ánh xạ có thể cho cùng một ánh xạ khung. Cho $Y = \{p, q\}$ chỉ với các tập mở $\varnothing$ và $Y$. Hai ánh xạ $1 \to Y$ cho cùng một ánh xạ khung, nên chúng cho các cấu xạ hình học đẳng cấu $\mathsf{Set} \to \mathsf{Sh}(Y)$. Và một ánh xạ khung không nhất thiết đến từ một ánh xạ: với một tập vô hạn $Z$ có tôpô đối hữu hạn, Mục 7.6 tìm một điểm của $\mathsf{Sh}(Z)$ không phải là điểm nào của $Z$. Cả hai vấn đề biến mất với các không gian sober của Mục 7.6.

::: check chk:gmor-continuous
Cho $M = \{0 < m < 1\}$, khung của không gian Sierpiński, và $L = \{0 < 1\}$, khung của một điểm. Liệt kê các ánh xạ khung $M \to L$ và thứ tự giữa chúng. @prop:gmor-frames nói gì về các điểm của không gian Sierpiński?
:::

---
title: "Bó con"
source: content/F10-topos-theory/03-sheaves-sites/07-shfs-subsheaves.md
source_hash: "379a1461"
translator: agent
reviewed_by: ""
---

Theo @thm:shfs-classifier, các bó con của một bó $F$ tương ứng với các ánh xạ $F \to \Omega_J$. Giao và phép kéo theo của các bó con là giao và phép kéo theo của các tiền bó con. Hợp và ảnh cần một bao đóng, nên “hoặc” và “tồn tại” trở thành các khái niệm địa phương.

## Bao đóng của một tiền bó con

Một **bó con** của một bó $F$ là một tiền bó con $A \subseteq F$ đồng thời là một bó, tức là một tiền bó con đóng (@lem:shfs-closed-sub). Trong mục này, $\operatorname{Sub}(F)$ là tập các bó con của $F$. Với một tiền bó con $A \subseteq F$, đặt
$$ \overline{A}(c) = \{ x \in F(c) \ : \ \chi_A(x) \in J(c) \} . $$
Vậy $x \in \overline{A}(c)$ nếu $x$ nằm địa phương trong $A$: các hạn chế của nó theo một sàng phủ nào đó nằm trong $A$.

::: proposition prop:shfs-subsheaves (Dàn các bó con) {lean="none: Mathlib có bó hóa của một tiền bó con dưới tên CategoryTheory.Subfunctor.sheafify, và chương này không có liên kết với Lean"}
Cho $F$ là một bó trên một site $(\mathcal{C}, J)$.

1. Với một tiền bó con $A \subseteq F$, $\overline{A}$ là bó con nhỏ nhất của $F$ chứa $A$, và $\overline{A} \cong \mathbf{a} A$.
2. $\operatorname{Sub}(F)$ là một dàn đầy đủ. Giao của một họ là giao tập hợp của nó, và hợp của $(A_i)_i$ là $\overline{\bigcup_i A_i}$. Phần tử nhỏ nhất là $\overline{\varnothing}$.
3. $A \wedge \bigvee_i B_i = \bigvee_i (A \wedge B_i)$ trong $\operatorname{Sub}(F)$. Vậy $\operatorname{Sub}(F)$ là một đại số Heyting, và với các bó con $A$ và $B$, phép kéo theo $A \Rightarrow B$ là phép kéo theo của các tiền bó con trong @prop:pshf-implication.
:::

::: proof
1. Nếu $x \in \overline{A}(c)$, thì $\chi_A(x \cdot f) = f^* \chi_A(x)$ phủ, nên $\overline{A}$ là một tiền bó con. Nó chứa $A$, vì $\chi_A(x)$ là cực đại với $x \in A(c)$. Nó là đóng trong $F$: cho $R = \chi_{\overline{A}}(x)$ phủ $c$. Với $f \in R$, $x \cdot f \in \overline{A}$, nên $f^* \chi_A(x) = \chi_A(x \cdot f)$ phủ. Theo tính bắc cầu, $\chi_A(x)$ phủ, và $x \in \overline{A}(c)$. Theo @lem:shfs-closed-sub, $\overline{A}$ là một bó. Nếu $A \subseteq B$ với $B$ là một bó con và $x \in \overline{A}(c)$, thì $\chi_B(x) \supseteq \chi_A(x)$ phủ, nên $x \in B(c)$. Cuối cùng, phép bao hàm $A \to \overline{A}$ là đơn ánh tại mỗi giai đoạn và là toàn ánh địa phương. Theo @prop:shfs-local-iso, $\mathbf{a} A \cong \mathbf{a} \overline{A} \cong \overline{A}$.

2. Cho các $A_i$ là các bó con, và cho $\chi_{\bigcap_i A_i}(x)$ phủ. Sàng này nằm trong mỗi $\chi_{A_i}(x)$, nên các sàng ấy phủ, và $x \in A_i$ với mỗi $i$. Vậy giao tập hợp là đóng, và nó là giao trong dàn (@prop:pshf-sub-lattice). Theo phần 1, $\overline{\bigcup_i A_i}$ là bó con nhỏ nhất chứa mỗi $A_i$. Với họ rỗng, bó con này là $\overline{\varnothing}$.

3. Phép hợp là đơn điệu, nên vế phải nằm trong vế trái. Cho $x \in A(c)$ nằm trong $\overline{\bigcup_i B_i}$. Với $f$ trong sàng phủ $\chi_{\bigcup_i B_i}(x)$, phần tử $x \cdot f$ nằm trong $A$ và trong một $B_i$ nào đó. Vậy $\chi_{\bigcup_i (A \cap B_i)}(x)$ chứa sàng phủ này, và $x$ nằm trong vế phải. Theo @prop:pshf-complete-heyting, $\operatorname{Sub}(F)$ là một đại số Heyting.

   Phép kéo theo $I$ của $A$ và $B$ xem như các tiền bó con là tiền bó con $C$ lớn nhất với $C \cap A \subseteq B$. Nếu $I$ là đóng, thì nó cũng là bó con lớn nhất như vậy. Cho $\chi_I(x)$ phủ $c$, và cho $f \colon d \to c$ với $x \cdot f \in A$. Với $g$ trong sàng phủ $f^* \chi_I(x)$, ta có $x \cdot fg \in I$ và $x \cdot fg \in A$, nên $x \cdot fg \in B$. Vậy $\chi_B(x \cdot f)$ phủ, và $x \cdot f \in B$ vì $B$ là đóng. Theo @prop:pshf-implication, $x \in I(c)$.
:::

Bó con nhỏ nhất $\overline{\varnothing}$ là bó đầu của Mục 3.4, với một phần tử tại các giai đoạn mà sàng rỗng phủ. Vậy phủ định $\neg A = A \Rightarrow \overline{\varnothing}$ trong $\operatorname{Sub}(F)$ có thể khác phủ định của các tiền bó con.

## “Hoặc” mang tính địa phương

Theo phần 2, $x$ nằm trong hợp $A \vee B$ của hai bó con nếu trên mỗi tập của một sàng phủ, hạn chế của $x$ nằm trong $A$ hoặc nằm trong $B$. Khi đó $x$ không nhất thiết nằm trong $A$ hay trong $B$.

::: example ex:shfs-union (Một hợp lớn hơn hợp theo từng giai đoạn)
Trên không gian rời rạc $X = \{p, q\}$, cho $A$ là bó con của $1$ có một phần tử tại $\varnothing$ và $\{p\}$ và không có phần tử nào ở nơi khác. Cho $B$ là bó con tương tự với $q$. Cả hai đều đóng: tại $X$, $\chi_A$ là $\{ \varnothing, \{p\} \}$, và sàng này không phủ $X$. Hợp theo từng giai đoạn của chúng không có phần tử nào tại $X$. Bao đóng của hợp ấy có một phần tử tại $X$, vì $\chi_{A \cup B}$ tại $X$ là sàng phủ $\{ \varnothing, \{p\}, \{q\} \}$. Vậy $A \vee B = 1$, trong khi $A \cup B \neq 1$.
:::

Điều tương tự xảy ra với các hàm trên đường thẳng. Trong @fig:shfs-union, bó là $C$, bó các hàm liên tục, và $A(U)$ và $B(U)$ là các hàm $f$ với $f \ge -1$ và với $f \le 1$ trên $U$. Đây là các bó con, vì các điều kiện được kiểm tra tại từng điểm. Hàm $f(t) = t$ không nằm trong $A$ và cũng không nằm trong $B$, nhưng nó nằm trong $A$ trên $(-1, \infty)$ và nằm trong $B$ trên $(-\infty, 1)$, nên nó nằm trong $A \vee B$.

::: figure fig:shfs-union {fig=f10-shfs-union width=0.95}
Hàm $f(t) = t$ trên đường thẳng, với các dải $f \ge -1$ và $f \le 1$ của các bó con $A$ và $B$. Trên $(-1, \infty)$ đồ thị nằm trong dải của $A$, và trên $(-\infty, 1)$ nó nằm trong dải của $B$. Hai khoảng này phủ đường thẳng, nên $f \in A \vee B$. Chương trình kiểm tra hai cận tại các điểm mẫu của mỗi khoảng.
:::

## Ảnh và ảnh phổ dụng

Một ánh xạ bó $\varphi \colon F \to G$ cho ba phép toán trên các bó con. Với $B \in \operatorname{Sub}(G)$, đặt $\varphi^{-1}(B)(c) = \{ x : \varphi(x) \in B(c) \}$. Với $A \in \operatorname{Sub}(F)$, đặt $\varphi(A)(c) = \{ \varphi(x) : x \in A(c) \}$, và đặt
$$ \begin{aligned} \exists_\varphi (A) &= \overline{\varphi(A)} , \\ \forall_\varphi(A)(c) &= \{ y \in G(c) : \varphi(x) = y \cdot f \text{ kéo theo } x \in A(d), \text{ với mọi } f \colon d \to c \text{ và } x \in F(d) \} . \end{aligned} $$

::: proposition prop:shfs-quantifiers (Ảnh và ảnh phổ dụng) {lean="none: Mathlib có ảnh của một tiền bó con dưới tên CategoryTheory.Subfunctor.image, và chương này không có liên kết với Lean"}
Cho $\varphi \colon F \to G$ là một ánh xạ bó. Khi đó $\varphi^{-1}(B)$, $\exists_\varphi(A)$ và $\forall_\varphi(A)$ là các bó con, và với $A \in \operatorname{Sub}(F)$ và $B \in \operatorname{Sub}(G)$,
$$ \exists_\varphi(A) \le B \iff A \le \varphi^{-1}(B) , \qquad \varphi^{-1}(B) \le A \iff B \le \forall_\varphi(A) . $$
Vậy $\exists_\varphi \dashv \varphi^{-1} \dashv \forall_\varphi$.
:::

::: proof
*Nghịch ảnh.* Ta có $x \cdot f \in \varphi^{-1}(B)$ khi và chỉ khi $\varphi(x) \cdot f \in B$, nên $\chi_{\varphi^{-1}(B)}(x) = \chi_B(\varphi(x))$. Sàng này là đóng theo @lem:shfs-closed-sub, nên $\varphi^{-1}(B)$ là một bó con theo cùng bổ đề ấy.

*Ảnh.* $\varphi(A)$ là một tiền bó con, vì $\varphi(x) \cdot f = \varphi(x \cdot f)$. Theo @prop:shfs-subsheaves, $\exists_\varphi(A)$ là bó con nhỏ nhất chứa $\varphi(A)$. Vậy $\exists_\varphi(A) \le B$ có nghĩa là $\varphi(A) \subseteq B$, tức là $A \le \varphi^{-1}(B)$.

*Ảnh phổ dụng.* Cho $y \in \forall_\varphi(A)(c)$ và $g \colon e \to c$. Nếu $\varphi(x) = (y \cdot g) \cdot f$, thì $\varphi(x) = y \cdot gf$, nên $x \in A$. Do đó $\forall_\varphi(A)$ là một tiền bó con. Nó là đóng: cho $R = \chi_{\forall_\varphi(A)}(y)$ phủ $c$, và cho $\varphi(x) = y \cdot f$ với $x \in F(d)$. Với $g$ trong sàng phủ $f^* R$, phần tử $y \cdot fg$ nằm trong $\forall_\varphi(A)$, và $\varphi(x \cdot g) = y \cdot fg$. Với mũi tên $1$ trong định nghĩa, $x \cdot g \in A$. Vậy $\chi_A(x)$ phủ $d$, và $x \in A$ vì $A$ là đóng. Vậy $y \in \forall_\varphi(A)(c)$.

Về phép liên hợp, cho $B \le \forall_\varphi(A)$ và $x \in \varphi^{-1}(B)(c)$. Khi đó $\varphi(x) = \varphi(x) \cdot 1_c$ nằm trong $\forall_\varphi(A)$, nên $x \in A$. Ngược lại, cho $\varphi^{-1}(B) \le A$, cho $y \in B(c)$, và cho $\varphi(x) = y \cdot f$. Khi đó $\varphi(x) \in B$, nên $x \in \varphi^{-1}(B) \subseteq A$. Do đó $y \in \forall_\varphi(A)$.
:::

Ảnh cần một bao đóng, còn ảnh phổ dụng thì không. Trong @ex:shfs-exp, ảnh của $\exp$ không chứa $z$ tại $S^1$, nhưng $\exists_{\exp}$ của toàn bộ bó là toàn bộ bó. Nói bằng lời, $y \in \exists_\varphi(A)$ nói rằng $y$ đến từ $A$ một cách địa phương, và $y \in \forall_\varphi(A)$ nói rằng mỗi phần tử nằm trên mỗi hạn chế của $y$ đều nằm trong $A$. @exr:shfs-image tính ảnh của một ánh xạ theo hai cách.

::: check chk:shfs-subsheaves
1. Với tôpô tầm thường, $\overline{A}$ và hợp của các bó con là gì?
2. Trong @ex:shfs-union, $A \wedge B$ là gì, và $\neg A$ trong $\operatorname{Sub}(1)$ là gì?
3. Cho $\varphi \colon F \to 1$. $\forall_\varphi(A)$ tại một giai đoạn $c$ là gì?
:::

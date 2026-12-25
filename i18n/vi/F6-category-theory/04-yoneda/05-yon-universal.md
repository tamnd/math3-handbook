---
title: Tính chất phổ dụng
source: content/F6-category-theory/04-yoneda/05-yon-universal.md
source_hash: "4f0ee796"
translator: agent
reviewed_by: ""
---

Các tập trước đã định nghĩa nhiều vật qua việc các ánh xạ đi ra khỏi chúng hoặc đi vào chúng làm gì. Nhóm tự do, vành đa thức và tích tensor là các ví dụ. Mỗi định nghĩa đều đi kèm một chứng minh rằng vật đó là duy nhất sai khác một đẳng cấu, và mọi chứng minh ấy đều là cùng một lập luận. Mục này viết các định nghĩa đó thành các phép biểu diễn, và chứng minh tính duy nhất một lần.

## Phần tử phổ dụng

Theo bổ đề Yoneda, một phép biến đổi tự nhiên $\operatorname{Hom}(-, A) \Rightarrow F$ chính là một phần tử $a \in F(A)$. Phép biến đổi $\alpha^a$ biến $f \colon Y \to A$ thành $F(f)(a)$. Nó là một đẳng cấu khi và chỉ khi mỗi ánh xạ của nó là một song ánh, và đây là một tính chất của cặp $(A, a)$.

::: definition def:yon-universal-element (Phần tử phổ dụng)
Cho $\mathcal{C}$ là một phạm trù nhỏ địa phương, và cho $F$ là một tiền bó trên $\mathcal{C}$. Một **phần tử phổ dụng** của $F$ là một cặp $(A, a)$ gồm một vật $A$ và một phần tử $a \in F(A)$ sao cho với mỗi vật $Y$ và mỗi $y \in F(Y)$ có đúng một cấu xạ $f \colon Y \to A$ với $F(f)(a) = y$. Với một hàm tử $G \colon \mathcal{C} \to \mathsf{Set}$, một phần tử phổ dụng là một cặp $(A, a)$ với $a \in G(A)$ sao cho với mỗi $Y$ và $y \in G(Y)$ có đúng một $f \colon A \to Y$ với $G(f)(a) = y$.
:::

::: lean def:yon-universal-element
:::

::: proposition prop:yon-universal (Phần tử phổ dụng là phép biểu diễn)
Cho $F$ là một tiền bó trên một phạm trù nhỏ địa phương. Một cặp $(A, a)$ là một phần tử phổ dụng của $F$ khi và chỉ khi $\alpha^a \colon \operatorname{Hom}(-, A) \Rightarrow F$ là một đẳng cấu tự nhiên. Vì vậy các phép biểu diễn $(A, \alpha)$ của $F$ tương ứng với các phần tử phổ dụng, qua $\alpha \mapsto (A, \alpha_A(1_A))$. Điều tương tự đúng cho một hàm tử $\mathcal{C} \to \mathsf{Set}$, với $\operatorname{Hom}(A, -)$.
:::

::: proof
Ánh xạ $\alpha^a_Y$ biến $f$ thành $F(f)(a)$. Vì vậy $(A, a)$ là phổ dụng khi và chỉ khi mỗi $\alpha^a_Y$ là một song ánh, tức là khi phép biến đổi tự nhiên $\alpha^a$ là một đẳng cấu, theo @thm:fnt-componentwise-iso. Theo @thm:yon-lemma, mọi $\alpha \colon \operatorname{Hom}(-, A) \Rightarrow F$ đều là $\alpha^a$ với đúng một $a$, cụ thể là $a = \alpha_A(1_A)$. Trường hợp hiệp biến suy ra theo cùng cách từ @cor:yon-covariant.
:::

::: lean prop:yon-universal
:::

Khi một định lý nói rằng $(A, a)$ là một phần tử phổ dụng của một hàm tử nào đó, ta nói rằng $A$, cùng với $a$, có một **tính chất phổ dụng**. Các ví dụ của @sec:yon-representable là các tính chất phổ dụng. Với tập lũy thừa, $(\{0, 1\}, \{1\})$ là một phần tử phổ dụng của $\mathcal{P}$: mỗi tập con $T \subseteq Y$ là $f^{-1}(\{1\})$ với đúng một ánh xạ $f \colon Y \to \{0, 1\}$. Với các nhóm, $(\mathbb{Z}, 1)$ là một phần tử phổ dụng của hàm tử quên.

## Các tính chất phổ dụng từ các tập trước

Mỗi định lý dưới đây đã được chứng minh trong tập riêng của nó. Ở đây ta đọc nó như một phần tử phổ dụng.

::: example ex:yon-universal (Tính chất phổ dụng như phép biểu diễn)
1. *Nhóm tự do.* Cho $S$ là một tập. Hàm tử $\mathsf{Grp} \to \mathsf{Set}$ biến $G$ thành tập các ánh xạ $S \to G$, và biến $\psi$ thành $f \mapsto \psi \circ f$, có phần tử phổ dụng $(F(S), \iota)$, với $\iota \colon S \to F(S)$ là phép nhúng các phần tử sinh. Đây là A3, @thm:pres-universal: với mỗi ánh xạ $f \colon S \to G$, có đúng một đồng cấu $\varphi$ với $\varphi \circ \iota = f$.
2. *Vành đa thức.* Cho $R$ là một vành giao hoán. Hàm tử $\mathsf{CRing} \to \mathsf{Set}$, $S \mapsto \operatorname{Hom}(R, S) \times S$, có phần tử phổ dụng $(R[x], (\iota, x))$, với $\iota \colon R \to R[x]$ là phép nhúng các hằng số. Đây là A4, @prop:pring-universal.
3. *Trường các thương.* Cho $R$ là một miền nguyên, và cho $\mathcal{F}$ là phạm trù các trường và các đồng cấu vành. Hàm tử $\mathcal{F} \to \mathsf{Set}$ biến $K$ thành tập các đồng cấu đơn ánh $R \to K$ có phần tử phổ dụng $(\operatorname{Frac} R, a \mapsto a/1)$. Đây là A4, @thm:idom-universal. Một đồng cấu trường là đơn ánh, nên hàm tử biến một cấu xạ thành một ánh xạ giữa đúng các tập cần có.
4. *Vành thương.* Cho $I$ là một iđêan của một vành $R$. Hàm tử $\mathsf{Ring} \to \mathsf{Set}$ biến $S$ thành tập các đồng cấu $\varphi \colon R \to S$ với $I \subseteq \ker \varphi$ có phần tử phổ dụng $(R/I, \pi)$, với $\pi(a) = a + I$. Đây là A4, @prop:rquo-universal.
5. *Tích tensor.* Cho $V$ và $W$ là các không gian vectơ trên $K$. Hàm tử $\mathsf{Vect}_K \to \mathsf{Set}$ biến $U$ thành tập các ánh xạ song tuyến tính $V \times W \to U$ có phần tử phổ dụng $(V \otimes W, \otimes)$. Đây chính là định nghĩa của tích tensor (A2, @def:tp-tensor-product).
6. *Tích các không gian.* Cho $X$ và $Y$ là các không gian. Tiền bó $Z \mapsto \operatorname{Hom}(Z, X) \times \operatorname{Hom}(Z, Y)$ trên $\mathsf{Top}$ có phần tử phổ dụng $(X \times Y, (p_1, p_2))$. Một ánh xạ tập hợp $Z \to X \times Y$ được xác định bởi hai tọa độ của nó, và nó liên tục khi và chỉ khi hai tọa độ đó liên tục, theo G1, @thm:spq-product-universal.
7. *Không gian thương.* Cho $q \colon X \to Y$ là một ánh xạ thương. Hàm tử $\mathsf{Top} \to \mathsf{Set}$ biến $Z$ thành tập các ánh xạ liên tục $g \colon X \to Z$ không đổi trên mỗi tập $q^{-1}(y)$ có phần tử phổ dụng $(Y, q)$. Đây là G1, @thm:spq-quotient-universal.
:::

Trong các phần 1 đến 5 và 7, hàm tử là hiệp biến, và các cấu xạ $f$ đi ra khỏi $A$. Trong phần 6, nó là một tiền bó, và các cấu xạ $f$ đi vào $A$. @fig:yon-universal vẽ bốn trong số các tính chất này dưới cùng một dạng tam giác: một ánh xạ cho trước $a$, một ánh xạ thử $y$, và cấu xạ duy nhất $f$ với $F(f)(a) = y$, vẽ nét đứt.

::: figure fig:yon-universal {fig=f6-yon-universal width=1.0}
Bốn tính chất phổ dụng trong cùng một hình dạng. Trong mỗi tam giác, mũi tên trên cùng là phần tử phổ dụng $a$, mũi tên xiên là một phần tử thử $y$, và mũi tên nét đứt là cấu xạ duy nhất mang $a$ tới $y$. Mỗi hình con dùng các chữ cái của tập riêng của nó. Từ trái sang phải: nhóm tự do trên $S$ (A3), vành thương $R/I$ (A4), tích tensor $V \otimes W$ (A2), và một không gian thương $Y$ của $X$ (G1). Chương trình kiểm tra từng tính chất trên dữ liệu nhỏ. Trong nhóm tự do trên $s$ và $t$, với $s \mapsto (1\,2)$ và $t \mapsto (1\,2\,3)$ trong $S_3$, ánh xạ trên các từ rút gọn có độ dài tối đa $3$ bảo toàn tích. Với mỗi $n \le 6$, một ánh xạ $\mathbb{Z}/6 \to \mathbb{Z}/n$ bảo toàn $1$, tổng và tích tồn tại khi và chỉ khi $n$ chia hết $6$. Trong $2^{16}$ ánh xạ $\mathbb{F}_2^2 \times \mathbb{F}_2^2 \to \mathbb{F}_2$, có đúng $16$ ánh xạ song tuyến tính, mỗi ánh xạ ứng với một dạng tuyến tính trên $\mathbb{F}_2^4$. Với mỗi tôpô trong $355$ tôpô trên một tập $X$ có bốn điểm, cho $q \colon X \to Y$ là phép thương dán hai điểm lại. Khi đó $g \mapsto g \circ q$ cho tương ứng các ánh xạ liên tục từ $Y$ vào không gian Sierpiński với các ánh xạ liên tục từ $X$ không đổi trên cặp điểm được dán.
:::

## Tính duy nhất, một lần cho tất cả

Mỗi tập trước đã chứng minh rằng vật của nó là duy nhất sai khác một đẳng cấu. Bổ đề Yoneda cho tất cả các chứng minh này cùng một lúc.

::: theorem thm:yon-unique (Phần tử phổ dụng là duy nhất)
Cho $F$ là một tiền bó trên một phạm trù nhỏ địa phương, và cho $(A, a)$ và $(B, b)$ là các phần tử phổ dụng của $F$. Có đúng một cấu xạ $h \colon A \to B$ với $F(h)(b) = a$, và $h$ là một đẳng cấu. Với một hàm tử $G \colon \mathcal{C} \to \mathsf{Set}$, có đúng một $h \colon A \to B$ với $G(h)(a) = b$, và nó là một đẳng cấu.
:::

::: proof
Theo @prop:yon-universal, $\alpha^a \colon \operatorname{Hom}(-, A) \Rightarrow F$ và $\alpha^b \colon \operatorname{Hom}(-, B) \Rightarrow F$ là các đẳng cấu tự nhiên. Vì vậy $\gamma = (\alpha^b)^{-1} \circ \alpha^a$ là một đẳng cấu tự nhiên từ $\operatorname{Hom}(-, A)$ đến $\operatorname{Hom}(-, B)$. Theo @cor:yon-iso, $\gamma = \operatorname{Hom}(-, h)$ với một đẳng cấu $h \colon A \to B$, trong đó $h = \gamma_A(1_A)$. Khi đó $\alpha^b_A(h) = \alpha^a_A(1_A)$, tức là $F(h)(b) = a$. Nếu $h' \colon A \to B$ cũng thỏa $F(h')(b) = a$, thì $\alpha^b_A(h') = \alpha^b_A(h)$, và $h' = h$ vì $\alpha^b_A$ là đơn ánh. Trường hợp hiệp biến cũng vậy với @cor:yon-covariant, hoặc suy ra bằng cách áp dụng trường hợp thứ nhất cho $\mathcal{C}^{\mathrm{op}}$.
:::

::: lean thm:yon-unique
:::

Áp dụng cho @ex:yon-universal, định lý nói như sau. Hai nhóm tự do trên $S$ đẳng cấu với nhau qua đúng một đẳng cấu giữ cố định $S$. Hai tích tensor của $V$ và $W$ đẳng cấu với nhau qua đúng một ánh xạ tuyến tính biến $v \otimes w$ thành $v \otimes' w$, đó là phần 2 của A2, @thm:tp-universal. Hai tích của $X$ và $Y$ đồng phôi với nhau qua đúng một ánh xạ tôn trọng các phép chiếu. Trước đây mỗi điều này là một chứng minh riêng, và giờ mỗi điều chỉ cần một dòng.

Định lý cũng giải thích vì sao nói “nhóm tự do” hay “tích tensor” như thể chỉ có một là cách gọi hợp lý. Vật đó không duy nhất, nhưng hai lựa chọn bất kỳ được nối với nhau bởi một đẳng cấu ưu tiên, và mọi cấu trúc dựng từ một lựa chọn đều chuyển sang lựa chọn kia dọc theo đẳng cấu đó.

::: check chk:yon-universal
1. Hãy viết vành đa thức $R[x, y]$ hai biến thành một phần tử phổ dụng của một hàm tử $\mathsf{CRing} \to \mathsf{Set}$.
2. $(\{0, 1\}, \{0\})$ có cũng là một phần tử phổ dụng của $\mathcal{P}$ không? Nếu có, đẳng cấu $h$ của @thm:yon-unique giữa nó và $(\{0, 1\}, \{1\})$ là gì?
3. Cho $X$ và $Y$ là các tập. Tích $X \times Y$ cùng hai phép chiếu của nó là phần tử phổ dụng nào của tiền bó nào trên $\mathsf{Set}$?
:::

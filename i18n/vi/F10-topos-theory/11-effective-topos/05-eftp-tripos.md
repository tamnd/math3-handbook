---
title: "Tripos hiện thực hóa"
source: content/F10-topos-theory/11-effective-topos/05-eftp-tripos.md
source_hash: "accee33c"
translator: agent
reviewed_by: ""
---

Các quy tắc của Kleene từ @sec:eftp-opening gắn một tập các phần tử hiện thực hóa với một câu. Ở đây ta gắn một tập các phần tử hiện thực hóa với mỗi phát biểu về các phần tử của một tập. Khi đó các phát biểu trên một tập tạo thành một tiền thứ tự, tiền thứ tự này là một đại số Heyting sai khác quan hệ tương đương, và các lượng từ là các liên hợp, như trong @def:intl-interpretation. Trong mục này $\mathbb{A}$ là một đại số tổ hợp tử bộ phận không tầm thường.

## Các vị từ và thứ tự đều

Một *vị từ* trên một tập $X$ là một hàm $\phi : X \to \mathcal{P}(\mathbb{A})$. Một phần tử của $\phi(x)$ là một *phần tử hiện thực hóa* của $\phi$ tại $x$. Với các vị từ $\phi, \psi$ trên $X$, ta viết $\phi \vdash \psi$ nếu có một phần tử $c \in \mathbb{A}$, cùng một phần tử cho mọi $x$, thỏa mãn
$$ c \, a \in \psi(x) \quad \text{với mọi } x \in X \text{ và mọi } a \in \phi(x) . $$
Ta nói rằng $c$ *hiện thực hóa* $\phi \vdash \psi$. Quan hệ này có tính phản xạ, nhờ $\mathsf{i}$, và có tính bắc cầu, nhờ $\lambda^* a . \, c' (c \, a)$. Ta viết $\phi \dashv\vdash \psi$ khi cả $\phi \vdash \psi$ và $\psi \vdash \phi$ đều đúng. Với một hàm $f : Y \to X$, ta đặt $f^* \phi = \phi \circ f$. Nếu $c$ hiện thực hóa $\phi \vdash \psi$, thì nó cũng hiện thực hóa $f^* \phi \vdash f^* \psi$.

Phần tử $c$ không được phụ thuộc vào $x$. Tính đều này mang toàn bộ nội dung. Với một thứ tự theo từng điểm, tức là với một $c_x$ cho mỗi $x$, ta sẽ có $\phi \vdash \psi$ khi và chỉ khi $\phi(x) \ne \varnothing$ kéo theo $\psi(x) \ne \varnothing$. Thật vậy, $c_x = \mathsf{k} \, b$ dùng được với $b \in \psi(x)$ bất kỳ. Khi đó các vị từ trên $X$ sẽ là các tập con của $X$ sai khác quan hệ tương đương, và phép dựng sẽ cho lại phạm trù các tập hợp.

Trên các vị từ, ta định nghĩa, theo từng điểm $x$:
$$ \begin{aligned} (\phi \wedge \psi)(x) &= \{ \mathsf{p} \, a \, b : a \in \phi(x), \ b \in \psi(x) \} , \\ (\phi \vee \psi)(x) &= \{ \mathsf{p} \, \mathsf{tt} \, a : a \in \phi(x) \} \cup \{ \mathsf{p} \, \mathsf{ff} \, b : b \in \psi(x) \} , \\ (\phi \Rightarrow \psi)(x) &= \{ c : c \, a \in \psi(x) \text{ với mọi } a \in \phi(x) \} . \end{aligned} $$
Ta cũng viết $\mathbb{A}$ và $\varnothing$ cho các vị từ hằng nhận các giá trị đó. Với $f : X \to Y$ và một vị từ $\phi$ trên $X$, ta định nghĩa các vị từ trên $Y$ bởi
$$ \begin{aligned} (\exists_f \phi)(y) &= \textstyle\bigcup_{f(x) = y} \phi(x) , \\ (\forall_f \phi)(y) &= \{ c : c \, b \in \phi(x) \text{ với mọi } x \text{ sao cho } f(x) = y \text{ và mọi } b \in \mathbb{A} \} . \end{aligned} $$
@fig:eftp-connectives cho thấy ba phép toán đầu tiên trên các tập nhỏ các phần tử hiện thực hóa.

::: figure fig:eftp-connectives {fig=f10-eftp-connectives width=0.95}
Các phần tử hiện thực hóa của $\phi \wedge \psi$, $\phi \vee \psi$ và $\phi \Rightarrow \psi$ tại một điểm. Ở đây $\phi = \{a_1, a_2\}$ và $\psi = \{b_1, b_2, b_3\}$. Một phần tử hiện thực hóa của phép hội là một cặp. Một phần tử hiện thực hóa của phép tuyển là một cặp gồm một nhãn và một phần tử hiện thực hóa của một vế. Một phần tử hiện thực hóa của phép kéo theo là một chương trình, được vẽ bằng các giá trị của nó trên $\phi$.
:::

::: definition def:eftp-tripos (Tripos) {lean="none: chương này không có liên kết với Lean"}
Một **tripos** trên các tập hợp cho mỗi tập $X$ một tiền thứ tự $P(X)$ và cho mỗi hàm $f : Y \to X$ một ánh xạ đơn điệu $f^* : P(X) \to P(Y)$, với $(g f)^* = f^* g^*$ và $1^* = 1$, sao cho:

1. mỗi $P(X)$ là một đại số Heyting sai khác $\dashv\vdash$, và mỗi $f^*$ bảo toàn các phép toán của nó sai khác $\dashv\vdash$;
2. mỗi $f^*$ có một liên hợp trái $\exists_f$ và một liên hợp phải $\forall_f$, và với mỗi hình vuông kéo lùi của các tập hợp $f g' = g f'$ ta có $g^* \exists_f \dashv\vdash \exists_{f'} g'^*$ và $g^* \forall_f \dashv\vdash \forall_{f'} g'^*$;
3. có một tập $\Sigma$ và một *vị từ generic* $\sigma \in P(\Sigma)$: với mỗi $\phi \in P(X)$ có $f : X \to \Sigma$ sao cho $\phi \dashv\vdash f^* \sigma$.

*Tripos hiện thực hóa* của $\mathbb{A}$ có $P(X) = \mathcal{P}(\mathbb{A})^X$ với thứ tự $\vdash$.
:::

Phần 2 là điều kiện Beck-Chevalley. “Đại số Heyting sai khác $\dashv\vdash$” có nghĩa là thương của $P(X)$ theo $\dashv\vdash$ là một đại số Heyting; các phép toán không nhất thiết duy nhất, chỉ các lớp của chúng là duy nhất.

::: proposition prop:eftp-tripos (Tripos hiện thực hóa) {lean="none: chương này không có liên kết với Lean"}
Tripos hiện thực hóa của $\mathbb{A}$ là một tripos. Các phép toán là $\wedge$, $\vee$, $\Rightarrow$, $\mathbb{A}$, $\varnothing$, $\exists_f$ và $\forall_f$ ở trên, các phép toán giao hoán với mỗi $f^*$, theo nghĩa hai vế là các tập bằng nhau, và vị từ generic là ánh xạ đồng nhất trên $\Sigma = \mathcal{P}(\mathbb{A})$.
:::

::: proof
Ta chỉ ra một phần tử hiện thực hóa cho mỗi luật. Cho $\phi, \psi, \xi$ là các vị từ trên $X$.

*Các cận.* $\mathsf{i}$ hiện thực hóa $\phi \vdash \mathbb{A}$ và $\varnothing \vdash \phi$, vì $\mathsf{i} \, a = a$ và $\varnothing$ không có phần tử nào.

*Phép hội.* $\mathsf{p}_0$ hiện thực hóa $\phi \wedge \psi \vdash \phi$, và $\mathsf{p}_1$ hiện thực hóa $\phi \wedge \psi \vdash \psi$. Nếu $c$ hiện thực hóa $\xi \vdash \phi$ và $c'$ hiện thực hóa $\xi \vdash \psi$, thì $\lambda^* a . \, \mathsf{p} \, (c \, a) \, (c' \, a)$ hiện thực hóa $\xi \vdash \phi \wedge \psi$.

*Phép tuyển.* $\lambda^* a . \, \mathsf{p} \, \mathsf{tt} \, a$ hiện thực hóa $\phi \vdash \phi \vee \psi$, và $\lambda^* b . \, \mathsf{p} \, \mathsf{ff} \, b$ hiện thực hóa $\psi \vdash \phi \vee \psi$. Nếu $c$ hiện thực hóa $\phi \vdash \xi$ và $c'$ hiện thực hóa $\psi \vdash \xi$, đặt $e = \lambda^* u . \, \operatorname{case}(\mathsf{p}_0 u, \ c \, (\mathsf{p}_1 u), \ c' \, (\mathsf{p}_1 u))$. Theo @prop:eftp-programs, $e \, (\mathsf{p} \, \mathsf{tt} \, a) \simeq c \, a$ và $e \, (\mathsf{p} \, \mathsf{ff} \, b) \simeq c' \, b$. Vậy $e$ hiện thực hóa $\phi \vee \psi \vdash \xi$. Phép phân trường hợp là lười, nên $c' \, a$ không bao giờ được tính; biểu thức này có thể không có giá trị.

*Phép kéo theo.* Nếu $c$ hiện thực hóa $\xi \wedge \phi \vdash \psi$, thì theo @prop:eftp-combinatory-completeness, $\lambda^* a \, b . \, c \, (\mathsf{p} \, a \, b)$ hiện thực hóa $\xi \vdash \phi \Rightarrow \psi$. Nếu $d$ hiện thực hóa $\xi \vdash \phi \Rightarrow \psi$, thì $\lambda^* u . \, d \, (\mathsf{p}_0 u) \, (\mathsf{p}_1 u)$ hiện thực hóa $\xi \wedge \phi \vdash \psi$. Đây là các luật của một đại số Heyting, nên phần 1 đúng. Các phép toán được định nghĩa theo từng điểm, nên $f^*$ giao hoán với chúng, theo nghĩa hai vế là các tập bằng nhau.

*Các liên hợp.* Cho $f : X \to Y$, cho $\phi$ là một vị từ trên $X$ và $\psi$ là một vị từ trên $Y$. Một phần tử $c$ hiện thực hóa $\exists_f \phi \vdash \psi$ khi và chỉ khi $c \, a \in \psi(f(x))$ với mọi $x$ và mọi $a \in \phi(x)$, tức là khi và chỉ khi $c$ hiện thực hóa $\phi \vdash f^* \psi$. Nếu $r$ hiện thực hóa $f^* \psi \vdash \phi$, thì $\lambda^* a \, b . \, r \, a$ hiện thực hóa $\psi \vdash \forall_f \phi$: với $a \in \psi(y)$, phần tử $(\lambda^* a \, b . \, r \, a) \, a$ có một giá trị, và giá trị đó gửi mỗi $b$ đến $r \, a \in \phi(x)$ với mỗi $x$ nằm trên $y$. Nếu $t$ hiện thực hóa $\psi \vdash \forall_f \phi$, thì $\lambda^* a . \, t \, a \, \mathsf{k}$ hiện thực hóa $f^* \psi \vdash \phi$.

*Điều kiện Beck-Chevalley.* Đặt $P = \{ (x, z) : f(x) = g(z) \}$, với các phép chiếu $g'$ và $f'$. Cả $(g^* \exists_f \phi)(z)$ và $(\exists_{f'} g'^* \phi)(z)$ đều là hợp của các tập $\phi(x)$ trên mọi $x$ sao cho $f(x) = g(z)$. Cả $(g^* \forall_f \phi)(z)$ và $(\forall_{f'} g'^* \phi)(z)$ đều là tập các $c$ sao cho $c \, b \in \phi(x)$ với mọi $x$ như vậy và mọi $b$. Vậy hai vế là các tập bằng nhau. Mỗi hình vuông kéo lùi đều đẳng cấu với hình vuông này, và các đẳng cấu giữa các tập hợp không làm thay đổi điều gì.

*Vị từ generic.* Với $\phi$ trên $X$, chính hàm $\phi : X \to \mathcal{P}(\mathbb{A})$ thỏa mãn $\phi^* (1_{\mathcal{P}(\mathbb{A})}) = \phi$.
:::

Đối số thêm $b$ trong $\forall_f$ có vai trò khi một thớ $f^{-1}(y)$ nào đó rỗng. Một lựa chọn đơn giản hơn là $\bigcap_{f(x) = y} \phi(x)$. Khi đó một phần tử hiện thực hóa của $\psi \vdash \forall_f \phi$ sẽ cần $c \, a$ có một giá trị với mỗi $a \in \psi(y)$, kể cả khi thớ trên $y$ rỗng. Một chương trình không thể biết những thớ nào rỗng, và bước từ $f^* \psi \vdash \phi$ đến $\psi \vdash \forall_f \phi$ sẽ không còn đúng. Trong $\mathcal{K}_1$, một cặp tập không tách được bằng tập quyết định được cho một trường hợp trong đó bước này thật sự không đúng [@rogers1967].

## Các công thức trong tripos

Tripos diễn giải một ngôn ngữ bậc nhất có các loại. Mỗi loại là một tập và mỗi ký hiệu hàm là một hàm. Mỗi ký hiệu quan hệ trên $X$ là một vị từ trên $X$. Một công thức $\phi$ trong một ngữ cảnh $\vec{x}$ gồm các loại $X_1, \dots, X_n$ nhận một vị từ $[\![ \vec{x} . \phi ]\!]$ trên $X_1 \times \dots \times X_n$, theo các mục của @def:intl-interpretation. Mệnh đề luôn đúng nhận $\mathbb{A}$ và mệnh đề luôn sai nhận $\varnothing$. Các phép nối là các phép toán ở trên, các lượng từ là $\exists_\pi$ và $\forall_\pi$ theo một phép chiếu $\pi$, và một hạng thức $t$ tác động bằng phép đổi chỉ số theo hàm $[\![ t ]\!]$ của nó. Một dãy suy diễn $\phi \vdash_{\vec{x}} \psi$ *đúng* nếu $[\![ \vec{x} . \phi ]\!] \vdash [\![ \vec{x} . \psi ]\!]$.

::: lemma lem:eftp-deduction (Tính đúng đắn đối với tripos) {lean="none: chương này không có liên kết với Lean"}
Cho $T$ là một tập các dãy suy diễn không chứa dấu bằng và đúng trong tripos hiện thực hóa. Mỗi dãy suy diễn suy dẫn được từ $T$ bằng quy tắc 1 và các quy tắc 3 đến 6 của @def:intl-deduction đều đúng.
:::

::: proof
Bằng quy nạp theo phép suy dẫn. Trước hết, $[\![ \vec{y} . \phi[\vec{t}/\vec{x}] ]\!] = [\![ \vec{t} ]\!]^* [\![ \vec{x} . \phi ]\!]$ theo nghĩa hai vế là các tập bằng nhau tại mỗi điểm, bằng quy nạp theo $\phi$. Tại các phép nối, đây là sự giao hoán của $f^*$ với chúng, và tại một lượng từ, đây là điều kiện Beck-Chevalley cho kéo lùi của một phép chiếu theo $[\![ \vec{t} ]\!] \times 1$. Vậy quy tắc thế suy ra từ tính đơn điệu của $f^*$, và phần còn lại của quy tắc 1 đúng trong mỗi tiền thứ tự. Các quy tắc 3, 4 và 5 là các phần tử hiện thực hóa trong chứng minh của @prop:eftp-tripos. Trong quy tắc 6, $\psi$ trong ngữ cảnh lớn hơn có nghĩa là $\pi^* \psi$, nên quy tắc đó chính là cặp phép liên hợp.
:::

Vậy lập luận theo logic trực giác, không dùng dấu bằng, là đúng đắn đối với các phần tử hiện thực hóa. Ở đây ta bỏ qua dấu bằng. Trong @sec:eftp-objects, mỗi tập nhận một vị từ bằng nhau riêng, có các phần tử hiện thực hóa, và điều này cho các thương mà các assembly không có.

::: check chk:eftp-tripos
Đặt $\neg \phi = (\phi \Rightarrow \varnothing)$. Chỉ ra rằng $\neg \phi(x)$ là $\mathbb{A}$ nếu $\phi(x) = \varnothing$ và là $\varnothing$ trong trường hợp ngược lại. Hãy tìm một phần tử hiện thực hóa của $\phi \vdash \neg \neg \phi$. Cùng lập luận đó có cho $\neg \neg \phi \vdash \phi$ không?
:::

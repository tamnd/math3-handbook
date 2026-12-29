---
title: "Tính đúng đắn"
source: content/F10-topos-theory/06-internal-logic/05-intl-soundness.md
source_hash: "1652f8e0"
translator: agent
reviewed_by: ""
---

Các quy tắc của @def:intl-deduction được chọn sao cho mỗi quy tắc đúng trong mỗi topos. Mục này chứng minh điều đó. Khi đó một chứng minh bằng các phần tử, viết trong ngôn ngữ, chứng minh các sự kiện về một topos bất kỳ.

::: theorem thm:intl-soundness (Tính đúng đắn) {lean="none: chương này không có liên kết với Lean"}
Cho $T$ là một tập các dãy suy diễn đúng trong một topos $\mathcal{E}$. Mỗi dãy suy diễn suy dẫn được từ $T$ đều đúng trong $\mathcal{E}$.
:::

::: proof
*Kế hoạch.* Bằng quy nạp theo phép suy dẫn, chỉ cần chỉ ra rằng mỗi quy tắc đưa các dãy suy diễn đúng đến một dãy suy diễn đúng. Viết $X = [\![ \vec{x} ]\!]$ và dùng chữ cái của các công thức cho nghĩa của chúng.

*Cấu trúc.* Hai quy tắc đầu đúng trong mỗi tập sắp thứ tự bộ phận. Với phép thế, $\phi \leq \psi$ cho $[\![ \vec{t} ]\!]^{-1} \phi \leq [\![ \vec{t} ]\!]^{-1} \psi$, và @prop:intl-substitution đồng nhất các vật con này với nghĩa của $\phi[\vec{t}/\vec{x}]$ và $\psi[\vec{t}/\vec{x}]$.

*Đẳng thức.* $x = x$ có nghĩa là bộ cân bằng của $1_X$ và $1_X$, tức là $X$. Với quy tắc thứ hai, cho $s \colon Z \to Z$ là mũi tên của phép thế $\vec{x} \mapsto \vec{y}$, sao cho $\phi[\vec{y}/\vec{x}]$ có nghĩa là $s^{-1}(\phi)$. Cho $e \colon E \rightarrowtail Z$ là nghĩa của $(\vec{x} = \vec{y}) \wedge \phi$. Trên $E$, các thành phần của $\vec{x}$ và $\vec{y}$ trùng nhau, nên $s e = e$. Vì $e$ phân tích qua $\phi$, nên $s e$ cũng vậy, và $e$ phân tích qua $s^{-1}(\phi)$.

*Các phép nối.* $\operatorname{Sub}(X)$ là một đại số Heyting (@prop:etop-internal-heyting). Điều này cho các quy tắc của $\top$, $\wedge$, $\bot$ và $\vee$, còn quy tắc 5 là định nghĩa của $\Rightarrow$ trong một đại số Heyting.

*Lượng từ.* Cho $\pi \colon X \times B \to X$. Theo @prop:intl-substitution, $\psi$ trong ngữ cảnh $\vec{x}, y$ có nghĩa là $\pi^{-1} \psi$. Vậy quy tắc 6 nói rằng $\phi \leq \pi^{-1} \psi \iff \exists_\pi \phi \leq \psi$, và $\pi^{-1} \psi \leq \phi \iff \psi \leq \forall_\pi \phi$. Đây là hai phép liên hợp của @sec:intl-language.

*Hạng thức.* Các nghĩa là các phép chiếu và các cặp của mũi tên, và $1$ có đúng một mũi tên từ mỗi vật.
:::

Chiều ngược lại cũng đúng: với mỗi lý thuyết, Lambek và Scott dựng một topos mà trong đó các dãy suy diễn đúng chính là các dãy suy diễn suy dẫn được [@lambek1986]. Ta không cần điều này.

## Một chứng minh trong ngôn ngữ và theo từng giai đoạn

Sau đây là một luật, được chứng minh theo hai cách. Cho $\phi$ là một công thức trong ngữ cảnh $\vec{x}$. Ta chỉ ra rằng $\neg \neg (\phi \vee \neg \phi)$ là hằng đúng.

*Trong ngôn ngữ.* Theo quy tắc 4, $\phi \vdash_{\vec{x}} \phi \vee \neg \phi$. Với giả thiết $\chi = \neg(\phi \vee \neg \phi)$, điều này cho $\chi \wedge \phi \vdash_{\vec{x}} \bot$, nên $\chi \vdash_{\vec{x}} \neg \phi$ theo quy tắc 5. Lại theo quy tắc 4, $\chi \vdash_{\vec{x}} \phi \vee \neg \phi$, và cùng với $\chi \vdash_{\vec{x}} \chi$ ta được $\chi \vdash_{\vec{x}} \bot$. Quy tắc 5 biến điều này thành $\top \vdash_{\vec{x}} \neg \chi$.

*Theo từng giai đoạn.* Cho $a \colon U \to X$, và cho $p \colon V \to U$ với $V \Vdash \chi(a p)$. Mỗi $q \colon W \to V$ với $W \Vdash \phi(a p q)$ cho $W \Vdash (\phi \vee \neg \phi)(a p q)$, nên $W \cong 0$ theo phần 6 của @thm:intl-kripke-joyal. Vậy $V \Vdash \neg \phi(a p)$, và khi đó $V \Vdash (\phi \vee \neg \phi)(a p)$. Với $q = 1_V$, phần 6 cho $V \cong 0$. Vậy $U \Vdash \neg \chi(a)$.

Hai chứng minh đi qua cùng các bước. Mỗi quy tắc của chứng minh thứ nhất ứng với một mục mà chứng minh thứ hai dùng. Chứng minh thứ nhất ngắn hơn, và theo @thm:intl-soundness nó đúng trong mọi topos cùng một lúc.

## Luật bài trung

Một topos là topos Boole khi mỗi $\operatorname{Sub}(X)$ là một đại số Boole (@def:etop-boolean). Dạng nội tại chỉ cần một câu.

::: proposition prop:intl-excluded-middle (Luật bài trung và các topos Boole) {lean="none: chương này không có liên kết với Lean"}
Với một topos $\mathcal{E}$, các điều kiện sau là tương đương.

1. $\mathcal{E}$ là topos Boole.
2. $\top \vdash_{\vec{x}} \phi \vee \neg \phi$ đúng với mỗi công thức $\phi$ trong mỗi ngữ cảnh $\vec{x}$.
3. Câu $\forall p \colon \Omega \; (p \vee \neg p)$ là hằng đúng.
:::

::: proof
*Từ 1 suy ra 2.* Nghĩa của $\phi \vee \neg \phi$ là $A \vee \neg A$ với $A = [\![ \phi ]\!]$, và trong một đại số Boole vật con này là $X$.

*Từ 2 suy ra 3.* Lấy $\phi = p$ trong ngữ cảnh $p \colon \Omega$. Quy tắc 6 biến $\top \vdash_p p \vee \neg p$ thành $\top \vdash \forall p \, (p \vee \neg p)$, và ta áp dụng tính đúng đắn.

*Từ 3 suy ra 1.* Theo quy tắc 6 và tính đúng đắn, $p \vee \neg p$ là hằng đúng trong ngữ cảnh $p \colon \Omega$. Công thức $p$ là $* \in p$, và nghĩa của nó là $(1_\Omega, !)^{-1}(\in_1)$. Vì $\in_1$ là $\top \colon 1 \rightarrowtail \Omega$ (@prop:etop-p1), đây là vật con $\top$ của $\Omega$. Vậy $\top \vee \neg \top = \Omega$. Ngoài ra $\top \wedge \neg \top = 0$ trong mọi đại số Heyting. Vậy $\top$ có một phần bù, và $\mathcal{E}$ là topos Boole theo @thm:etop-boolean-forms.
:::

Chứng minh của “từ 3 suy ra 1” dùng một biến có kiểu $\Omega$. Luật bài trung chỉ cho các câu thì yếu hơn.

::: example ex:intl-monoid-sentences (Mỗi câu đều đúng hoặc sai, nhưng topos không phải là topos Boole)
Cho $M = \{ 1, e \}$ với $e e = e$, và lấy các tiền bó trên $M$, tức là các tập hợp có một tác động phải của $M$. Một câu có nghĩa là một vật con của $1$. Ở đây $1$ là một điểm với một giai đoạn, nên nó có hai vật con, và mỗi câu là đúng hoặc sai. Khi đó $\phi \vee \neg \phi$ đúng với mỗi câu $\phi$. Nhưng $M$ không phải là một nhóm, nên topos không phải là topos Boole (@thm:pshf-boolean). Thật vậy, $\Omega$ có ba phần tử, là các sàng $\varnothing$, $\{ e \}$ và $M$. Tại sàng $\{ e \}$, cả $p$ lẫn $\neg p$ đều không đúng, và do đó $\forall p \, (p \vee \neg p)$ là sai. Khi đó phủ định của nó là đúng. Các phép thử của `examples/F10/forcing` kiểm tra sáu câu như vậy.
:::

::: pitfall
“Topos thỏa mãn luật bài trung” có thể có hai nghĩa. Nếu nó có nghĩa là cho mỗi câu, thì nó nói rằng $\operatorname{Sub}(1)$ là một đại số Boole. Nếu nó có nghĩa là cho mỗi công thức trong mỗi ngữ cảnh, thì nó nói rằng topos là topos Boole. @ex:intl-monoid-sentences tách hai nghĩa này ra.
:::

::: check chk:intl-soundness
1. Suy dẫn $\neg \neg \neg \phi \vdash \neg \phi$, và kiểm tra nó theo từng giai đoạn.
2. Chỉ ra rằng nếu $\neg \neg \phi \vdash \phi$ đúng với mọi công thức, thì topos là topos Boole.
3. Trong các tiền bó trên xích có hai giai đoạn, tìm một câu $\phi$ mà $\phi \vee \neg \phi$ không đúng.
:::

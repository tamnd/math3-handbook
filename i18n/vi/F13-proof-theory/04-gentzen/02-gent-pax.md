---
title: "Số học Peano với một biến tập hợp"
source: content/F13-proof-theory/04-gentzen/02-gent-pax.md
source_hash: "b1f51bca"
translator: agent
reviewed_by: ""
---

Ta muốn biết hai điều về số học Peano: nó không chứng minh $0 = 1$, và các thứ tự tốt mà nó chứng minh được là thứ tự tốt có thể dài đến đâu. Với câu hỏi thứ hai, ngôn ngữ của $\mathsf{PA}$ chưa đủ tốt. Mỗi lần nó chỉ nói được “mỗi số có tính chất $A$ đều được đạt tới” cho một công thức $A$. Muốn nói rằng một thứ tự là thứ tự tốt, ta phải nói về một tập bất kỳ. Một bổ sung nhỏ cho ngôn ngữ làm được việc này.

## Một ký hiệu không có tiên đề

::: definition def:gent-pax ($\mathsf{PA}$ với một biến tập hợp) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Ngôn ngữ $\mathcal{L}_A(X)$ là ngôn ngữ của số học (@def:pa-language) có thêm một ký hiệu quan hệ một ngôi $X$, gọi là *biến tập hợp*. Lý thuyết $\mathsf{PA}(X)$ có các tiên đề của $\mathsf{Q}$ (@def:pa-robinson) và, với mỗi công thức $A(x)$ của $\mathcal{L}_A(X)$, có thể có thêm các biến tự do khác, bao đóng phổ dụng của *tiên đề quy nạp*
$$ A(0) \wedge \forall x \, \bigl( A(x) \rightarrow A(S(x)) \bigr) \rightarrow \forall x \, A(x) . $$ {#eq:gent-induction-axiom}
Một công thức *không có $X$* là một công thức của $\mathcal{L}_A$.
:::

Không có tiên đề nào nói $X$ là gì. Ta chỉ biết rằng quy nạp đúng cho nó. Vậy $X$ thay cho một tập tùy ý các số. Với một tập $M \subseteq \mathbb{N}$, gọi $(\mathbb{N}, M)$ là cấu trúc các số tự nhiên trong đó $X(n)$ có nghĩa là $n \in M$. Với mỗi $M$, mọi tiên đề của $\mathsf{PA}(X)$ đều đúng trong $(\mathbb{N}, M)$. Vậy mỗi định lý của $\mathsf{PA}(X)$ đúng với mọi tập $M$ (@thm:fnd-soundness).

Trong một chứng minh, ta cũng có thể đặt một công thức vào chỗ của $X$.

::: proposition prop:gent-substitution (Một công thức thay cho biến tập hợp) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Cho $B(x)$ là một công thức của $\mathcal{L}_A(X)$, và gọi $A[B/X]$ là kết quả khi ta thay mỗi nguyên tử $X(t)$ trong $A$ bằng $B(t)$. Nếu $\mathsf{PA}(X) \vdash A$ thì $\mathsf{PA}(X) \vdash A[B/X]$. Nếu $B$ là một công thức không có $X$ thì $\mathsf{PA} \vdash A[B/X]$. Nói riêng, $\mathsf{PA}(X)$ và $\mathsf{PA}$ chứng minh cùng những công thức không có $X$.
:::

::: proof
Đổi tên các biến bị ràng buộc và các biến riêng của chứng minh sao cho không biến nào trong số đó tự do trong $B$. Sau đó thay $X$ bằng $B$ ở mọi chỗ trong chứng minh. Mỗi quy tắc logic vẫn là một trường hợp riêng của cùng quy tắc ấy. Các tiên đề của $\mathsf{Q}$ không chứa $X$. Tiên đề quy nạp cho $C(x)$ trở thành tiên đề quy nạp cho $C[B/X]$, trong đó các biến tự do của $B$ thuộc về bao đóng. Nếu $B$ không có $X$ thì không công thức nào của chứng minh mới có $X$. Để có khẳng định cuối cùng, cho $A$ là một công thức không có $X$ và lấy $x = x$ làm $B$. Khi đó $A[B/X]$ là $A$.
:::

Vậy $\mathsf{PA}(X)$ không thêm định lý số học nào. Nó thêm các định lý nói về mọi tập cùng một lúc.

## Quy nạp siêu hạn cho một tập bất kỳ

Cho $y \sqsubset x$ là một công thức không có $X$ và không có biến tự do nào khác. Ta dùng cùng ký hiệu này cho quan hệ trên $\mathbb{N}$ mà nó định nghĩa. Ta đặt
$$ \begin{aligned} \mathrm{Prog}_\sqsubset(X) \; &= \; \forall x \, \bigl( \forall y \, (y \sqsubset x \rightarrow X(y)) \rightarrow X(x) \bigr) , \\ \mathrm{TI}_\sqsubset(X) \; &= \; \mathrm{Prog}_\sqsubset(X) \rightarrow \forall x \, X(x) . \end{aligned} $$ {#eq:gent-ti}
Ở đây các lượng từ chạy trên mọi số. Nói bằng lời: nếu $X$ chứa mỗi số mà mọi phần tử đứng trước số đó đều thuộc $X$ thì $X$ chứa mọi số.

::: proposition prop:gent-ti-truth (Câu này nói gì) {lean="none: Mathlib có phần cốt lõi của chứng minh, đó là quy nạp dọc theo một quan hệ bị chặn dưới tốt, nhưng không có câu này"}
Câu $\mathrm{TI}_\sqsubset(X)$ đúng trong $(\mathbb{N}, M)$ với mọi $M \subseteq \mathbb{N}$ khi và chỉ khi $\sqsubset$ là một quan hệ bị chặn dưới tốt trên $\mathbb{N}$.
:::

::: proof
Nếu $\sqsubset$ bị chặn dưới tốt và $\mathrm{Prog}_\sqsubset(X)$ đúng với $M$ thì $M = \mathbb{N}$, theo @prop:tfr-well-founded-induction. Ngược lại, giả sử $\sqsubset$ không bị chặn dưới tốt. Khi đó có một tập khác rỗng $Z$ không có phần tử cực tiểu. Đặt $M = \mathbb{N} \setminus Z$. Nếu mọi phần tử đứng trước $n$ đều thuộc $M$ thì $n$ không thuộc $Z$, vì nếu thuộc $Z$ thì $n$ sẽ là phần tử cực tiểu của $Z$. Vậy $n \in M$, và $\mathrm{Prog}_\sqsubset(X)$ đúng với $M$. Nhưng $M \ne \mathbb{N}$.
:::

Khi một công thức $A(x)$ đứng ở chỗ của $X$, câu này nói ít hơn: ta chỉ thử với một tập. Nếu $\mathsf{PA}(X)$ chứng minh $\mathrm{TI}_\sqsubset(X)$ thì, theo @prop:gent-substitution, $\mathsf{PA}$ chứng minh câu này cho mỗi công thức $A$ không có $X$, và mọi chứng minh ấy đến từ một chứng minh chung. Một chứng minh với $X$ tự do là dạng mạnh nhất mà ngôn ngữ này cho phép của khẳng định “$\mathsf{PA}$ biết rằng $\sqsubset$ là một thứ tự tốt”.

Với các mã của Chương 3, ta có $\mathrm{Prog}(X)$ và $\mathrm{TI}(\alpha, X)$ từ @def:onot-ti-schema, trong đó các lượng từ được hạn chế trên các mã. Các công thức này khớp với @eq:gent-ti như sau. Với một mã $\alpha$, gọi $y \prec_\alpha x$ là công thức nói rằng $x$ và $y$ là các mã với $y \prec x$ và $x \prec \alpha$. Với $\varepsilon_0$, ta bỏ điều kiện cuối cùng. Mọi số khác không có phần tử nào đứng trước.

::: lemma lem:gent-two-forms (Hai dạng của quy nạp siêu hạn) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Cho $\alpha$ là một mã.

1. Ta có $\mathsf{PA}(X) \vdash \mathrm{TI}(\varepsilon_0, X) \rightarrow \mathrm{TI}_{\prec_{\varepsilon_0}}(X)$.
2. Nếu $\mathsf{PA}(X)$ chứng minh $\mathrm{TI}(\alpha, B)$ cho công thức $B(x) = (x \prec \alpha \rightarrow X(x))$ thì nó chứng minh $\mathrm{TI}_{\prec_\alpha}(X)$.
:::

::: proof
Trong cả hai phần, ta làm việc trong $\mathsf{PA}(X)$ và giả sử $\mathrm{Prog}_{\prec_\alpha}(X)$, với $\alpha = \varepsilon_0$ trong phần 1. Mỗi số không có phần tử nào đứng trước đều thuộc $X$. Vậy mọi số không phải là mã đều thuộc $X$, và trong phần 2 mọi mã $x$ với $\alpha \preceq x$ cũng thuộc $X$. Còn phải xét các mã $x \prec \alpha$.

1. Cho $x$ là một mã sao cho $X(y)$ đúng với mọi mã $y \prec x$. Đó là các phần tử đứng trước $x$, nên $X(x)$. Đây là $\mathrm{Prog}(X)$, và $\mathrm{TI}(\varepsilon_0, X)$ cho ta $X(x)$ với mọi mã $x$.
2. Ta chỉ ra $\mathrm{Prog}(B)$. Cho $x$ là một mã sao cho $B(y)$ đúng với mọi mã $y \prec x$, và giả sử $x \prec \alpha$. Mỗi $y \prec x$ thỏa mãn $y \prec \alpha$, nên $X(y)$. Do đó $X(x)$, và điều này chứng minh $B(x)$. Khi đó $\mathrm{TI}(\alpha, B)$ cho ta $X(x)$ với mọi $x \prec \alpha$.
:::

::: remark rem:gent-order-formula (Thứ tự này là một công thức phức hợp)
Các ký hiệu $\operatorname{Code}$ và $\prec$ không có trong ngôn ngữ của số học. Như trong @def:onot-ti-schema, chúng thay cho các bản dịch vào $\mathsf{PA}$: các công thức cho đồ thị của những hàm đệ quy nguyên thủy (@def:hilp-contains-pra). Vậy $y \prec x$ là một công thức có lượng từ. Vì sao ta không thêm một ký hiệu cho mỗi hàm đệ quy nguyên thủy, như trong $\mathsf{PRA}$? Trong Mục 4.8, một hàm đệ quy nguyên thủy phải tính toán với các hạng thức đóng và tìm giá trị của chúng. Với các hạng thức có $0$, $S$, $+$ và $\cdot$, nó làm được việc này. Nếu một hạng thức đóng có thể chứa ký hiệu của mọi hàm đệ quy nguyên thủy thì giá trị của nó là một hàm tính được của hạng thức, nhưng không phải là một hàm đệ quy nguyên thủy. Ngôn ngữ nhỏ có cái giá của nó trong Mục 4.6, ở đó ta phải cẩn thận với các lượng từ của $y \prec x$.
:::

## Lý thuyết này trong phép tính của Chương 2

Từ đây trở đi, các công thức ở dạng chuẩn phủ định (@def:focl-negation-normal-form), và ta cũng viết $A$ cho bản dịch $A^*$. Khi đó tiên đề quy nạp cho $A(x)$ là
$$ \bigl( \neg A(0) \vee \exists x \, (A(x) \wedge \neg A(S(x))) \bigr) \vee \forall x \, A(x) . $$ {#eq:gent-induction-nnf}
Nó nói: hoặc $A$ sai tại $0$, hoặc có một bước mà ở đó $A$ bị mất, hoặc $A$ đúng ở mọi nơi. Công thức $\mathrm{Prog}_\sqsubset(X)$ và phủ định của nó trở thành
$$ \begin{aligned} \mathrm{Prog}_\sqsubset(X) \; &= \; \forall x \, \bigl( \exists y \, (y \sqsubset x \wedge \neg X(y)) \vee X(x) \bigr) , \\ \neg \mathrm{Prog}_\sqsubset(X) \; &= \; \exists x \, \bigl( \forall y \, (\neg (y \sqsubset x) \vee X(y)) \wedge \neg X(x) \bigr) . \end{aligned} $$ {#eq:gent-prog-nnf}

::: proposition prop:gent-calculus ($\mathsf{PA}(X)$ bằng dãy suy diễn) {lean="none: Mathlib không có phép tính nào trong hai phép tính này"}
Cho $A$ là một câu của $\mathcal{L}_A(X)$. Khi đó $\mathsf{PA}(X) \vdash A$ khi và chỉ khi có hữu hạn tiên đề $B_1, \dots, B_k$ của $\mathsf{PA}(X)$ sao cho dãy suy diễn
$$ \neg B_1, \dots, \neg B_k, A $$ {#eq:gent-axioms-left}
suy dẫn được trong phép tính một phía của @def:focl-calculus. Điều tương tự đúng cho $\mathsf{PA}$ và các công thức không có $X$.
:::

::: proof
Một chứng minh của $A$ trong $\mathsf{PA}(X)$ là một phép suy dẫn hữu hạn trong suy diễn tự nhiên, nên nó dùng hữu hạn tiên đề $B_1, \dots, B_k$. Vậy $B_1, \dots, B_k \vdash A$. Theo @prop:focl-equivalent, điều này xảy ra khi và chỉ khi dãy suy diễn @eq:gent-axioms-left suy dẫn được. Trong phép tính này, $X$ là một ký hiệu quan hệ như mọi ký hiệu quan hệ khác.
:::

Chứng minh của @prop:focl-equivalent xử lý lần lượt từng quy tắc của suy diễn tự nhiên, và với mỗi quy tắc nó viết ra một mảnh của một phép suy dẫn bằng dãy suy diễn. Vậy có một hàm đệ quy nguyên thủy nhận mã của một chứng minh của $A$ và trả về một phép suy dẫn của @eq:gent-axioms-left. Lý thuyết $\mathsf{PRA}$ kiểm tra được việc này, bằng một phép quy nạp theo chứng minh. Cho đến @sec:gent-names, ta không cần điều này.

::: check chk:gent-pax

1. Công thức $\forall x \, X(x) \vee \exists x \, \neg X(x)$ có phải là một định lý của $\mathsf{PA}(X)$ không? Còn $\forall x \, X(x)$ thì sao?
2. Cho $y \sqsubset x$ là công thức $y = S(x)$. Câu $\mathrm{TI}_\sqsubset(X)$ có đúng trong $(\mathbb{N}, M)$ với mọi $M$ không? Nếu không, hãy nêu một tập $M$ mà câu này sai.
3. Những số nào thuộc $M$ nếu $M$ lũy tiến đối với $\prec_\alpha$, trong đó $\alpha = 0$?
:::

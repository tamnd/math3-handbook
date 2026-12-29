---
title: "Bài tập"
source: content/F10-topos-theory/06-internal-logic/exercises.md
source_hash: "285b69e3"
translator: agent
reviewed_by: ""
---

::: exercise exr:intl-injective-graphs {level=1}
Cho $f \colon P \to P'$ là một ánh xạ giữa các đồ thị. Chỉ ra rằng $\forall x \, \forall x' \, (f(x) = f(x') \Rightarrow x = x')$ là hằng đúng khi và chỉ khi $f$ là đơn ánh trên các đỉnh và trên các cạnh. Hãy dùng các mục cho tiền bó, và không dùng @prop:intl-mono-epi.
:::

::: exercise exr:intl-two-vertices {level=1}
Cho $P$ là một đồ thị. Câu $\exists x \, \exists x' \, \neg (x = x')$ đúng tại những giai đoạn nào? Hãy diễn đạt câu trả lời tại $V$ và tại $E$ theo các đỉnh và các cạnh của $P$.
:::

::: exercise exr:intl-chain-sentence {level=1}
Cho $\mathbb{N}$ là tập sắp thứ tự có một mũi tên $m \to n$ khi $m \geq n$, và xét các tiền bó trên nó.

1. Hãy tìm $\Omega(n)$, và chỉ ra rằng $\neg \forall p \colon \Omega \, (p \vee \neg p)$ là hằng đúng.
2. Trên xích hữu hạn của @ex:intl-chain-double-negation, hãy chỉ ra rằng cùng câu đó không đúng tại giai đoạn nào.
:::

::: exercise exr:intl-two-quantifiers {level=1}
Hãy viết mục của @cor:intl-site-forcing cho $\forall x \colon A \; \exists y \colon B \; \phi$ tại một tập mở $U$ của một không gian. Sau đó hãy viết nó cho các tiền bó, ở đó chỉ các sàng cực đại là phủ.
:::

::: exercise exr:intl-double-negation {level=2}
1. Hãy suy dẫn $\neg \neg (\phi \wedge \psi) \vdash_{\vec{x}} \neg \neg \phi \wedge \neg \neg \psi$ và chiều ngược lại.
2. Trên tập sắp thứ tự $\mathbb{N}$ của @exr:intl-chain-sentence, cho $A(m) = \{ k \in \mathbb{N} : k < m \}$ và $B(m) = \{ k : k + 1 < m \}$, với các phép bao hàm làm các phép hạn chế. Chỉ ra rằng $\forall x \colon A \; \neg \neg (x \in B)$ là hằng đúng và $\neg \neg \forall x \colon A \; (x \in B)$ không đúng tại giai đoạn nào.
:::

::: exercise exr:intl-de-morgan {level=2}
Trong $\mathsf{Sh}(\mathbb{R})$, cho các câu $\alpha$ và $\beta$ có các giá trị chân lý $(0, \infty)$ và $(-\infty, 0)$. Chỉ ra rằng $\neg (\alpha \wedge \beta)$ là hằng đúng và $\neg \alpha \vee \neg \beta$ thì không. Luật De Morgan nào không thỏa mãn?
:::

::: exercise exr:intl-decidable-connected {level=2}
Cho $X$ là một không gian liên thông, và cho $\phi$ là một câu trong $\mathsf{Sh}(X)$ mà $\phi \vee \neg \phi$ là hằng đúng. Chỉ ra rằng $\phi$ hoặc $\neg \phi$ là hằng đúng.
:::

::: exercise exr:intl-real-equality {level=2}
Trong $\mathsf{Sh}(\mathbb{R})$, cho $x \in R_D(\mathbb{R})$ là hàm $\max(t, 0)$. Hãy tìm các tập mở lớn nhất trên đó $x = 0$, $\neg (x = 0)$ và $\neg \neg (x = 0)$ đúng. Câu $x = 0 \vee \neg (x = 0)$ đúng trên tập mở nào?
:::

::: exercise exr:intl-apart {level=2}
Trong $\mathsf{Sh}(X)$, cho $x \in R_D(V)$ là hàm $f$. Chỉ ra rằng $\mathrm{inv}(x)$, tức là $\exists y \, (x y = 1)$, và $x < 0 \vee 0 < x$ cả hai đều đúng chính xác trên tập mở $\{ f \neq 0 \}$. Từ đó suy ra rằng $\mathrm{inv}(x) \dashv \vdash_x x < 0 \vee 0 < x$ đúng trong $\mathsf{Sh}(X)$.
:::

::: exercise exr:intl-epi-composite {level=2}
Hãy chứng minh trong ngôn ngữ nội tại, bằng @prop:intl-mono-epi, rằng hợp thành của hai toàn cấu là một toàn cấu, và rằng nếu $g f$ là một toàn cấu thì $g$ là một toàn cấu. Không dùng Chương 5.
:::

::: exercise exr:intl-least-number {level=2}
Giả sử rằng trong một topos có một vật số tự nhiên, câu
$$ \forall S \colon PN \; \big( \exists n \, (n \in S) \Rightarrow \exists m \, ( m \in S \wedge \forall k \, (k \in S \Rightarrow m \leq k) ) \big) $$
là hằng đúng. Chỉ ra rằng topos đó là topos Boole. Bạn có thể dùng các dãy suy diễn hằng đúng $\top \vdash_n n = 0 \vee \neg (n = 0)$, $m \leq 0 \vdash_m m = 0$ và $0 = 1 \vdash \bot$. Gợi ý: lấy $S = \{ n \mid n = 1 \vee p \}$.
:::

::: exercise exr:intl-units {level=2}
Trong $\mathsf{Sh}(\mathbb{R})$, cho $G \subseteq R_D$ là bó con gồm các phần tử khả nghịch, sao cho $G(V) = C(V, \mathbb{R} \setminus \{ 0 \})$. Hãy tìm tập mở trên đó $\exists y \colon G \; (y y = x)$ đúng, với $x \in G(V)$. Chỉ ra rằng $\forall x \colon G \; (\exists y \, (y y = x) \vee \exists y \, (y y = - x))$ là hằng đúng. Hãy so sánh với @ex:intl-square-roots.
:::

::: exercise exr:intl-inhabited {level=2}
Hãy suy dẫn $\exists y \, (y \in u) \vdash_{u \colon PB} \neg \forall y \, \neg (y \in u)$. Trong $\mathsf{Sh}(\mathbb{R})$ với $B = 1$, hãy tìm một phần tử $u$ của $P1$ tại giai đoạn $\mathbb{R}$ mà tại đó chiều ngược lại không đúng.
:::

::: exercise exr:intl-unique-choice-top {level=3}
Phạm trù $\mathsf{Top}$ các không gian có các tích và các không gian con, nên ta có thể nói về các quan hệ. Cho $\mathbb{R}_d$ là $\mathbb{R}$ với tôpô rời rạc, và cho $R \subseteq \mathbb{R} \times \mathbb{R}_d$ là đường chéo, với tôpô không gian con.

1. Chỉ ra rằng $R$ là rời rạc và phép chiếu $R \to \mathbb{R}$ là một song ánh liên tục.
2. Chỉ ra rằng phép chiếu này là một đơn cấu và một toàn cấu trong $\mathsf{Top}$ và không phải là một đẳng cấu.
3. Chỉ ra rằng không có hàm liên tục $f \colon \mathbb{R} \to \mathbb{R}_d$ nào có đồ thị $R$, mặc dù mỗi $x$ có đúng một phần tử tương ứng. Bước nào của chứng minh của @thm:intl-unique-choice không thực hiện được?
:::

::: exercise exr:intl-tree-functions {level=3}
Cho $\mathcal{C}$ là một phạm trù nhỏ, và trong $\mathsf{PSh}(\mathcal{C})$ cho $N = \Delta \mathbb{N}$ và $2 = \Delta \{ 0, 1 \}$.

1. Chỉ ra rằng $2^N$ là tiền bó hằng có giá trị $\{ 0, 1 \}^{\mathbb{N}}$.
2. Chỉ ra rằng câu $\forall \alpha \colon 2^N \; ( \exists n \, (\alpha(n) = 1) \vee \forall n \, (\alpha(n) = 0) )$ là hằng đúng.
3. Với cây của @ex:intl-tree, hãy suy ra rằng câu này là hằng đúng trong một topos không phải là topos Boole.
:::

::: exercise exr:intl-countable-choice {level=3}
Cho $\mathcal{C}$ là một phạm trù nhỏ, và cho $N = \Delta \mathbb{N}$ trong $\mathsf{PSh}(\mathcal{C})$. Chỉ ra rằng $X^N(c) \cong X(c)^{\mathbb{N}}$, tự nhiên theo $c$. Từ đó suy ra rằng $e^N$ là một toàn cấu với mỗi toàn cấu $e$, nên tiên đề chọn đếm được thỏa mãn trong $\mathsf{PSh}(\mathcal{C})$. Hãy so sánh với @ex:intl-countable-choice.
:::

::: exercise exr:intl-lean-diaconescu {level=3 lean=true}
Trong Lean, không dùng Mathlib, hãy chứng minh `theorem em_of_choice (p : Prop) : p ∨ ¬p` từ `Classical.choose`, theo chứng minh của @thm:intl-diaconescu. Hãy dùng các vị từ `fun b => b = false ∨ p` và `fun b => b = true ∨ p` trên `Bool`. Sau đó hãy chạy `#print axioms em_of_choice`.
:::

::: exercise exr:intl-group-iac {level=4 source=barrwells1985}
Cho $G$ là một nhóm, và xem các $G$-tập như các tiền bó trên $G$.

1. Chỉ ra rằng $Y^A$ là tập mọi hàm $A \to Y$, với một tác động của $G$ bằng phép liên hợp.
2. Chỉ ra rằng $e^A$ là phép hợp thành với $e$, và nó là toàn ánh khi $e$ là toàn ánh. Hãy dùng tiên đề chọn trong $\mathsf{Set}$.
3. Từ đó suy ra rằng các $G$-tập thỏa mãn tiên đề chọn nội tại, và tiên đề chọn ngoại tại không thỏa mãn khi $G \neq 1$.
:::

## Cùng trao đổi

1. *Giảng lại.* Hãy giải thích cho một người bạn vì sao “$x = 0$ hoặc $x$ khả nghịch” không đúng cho hàm $x$ trên đường thẳng, mặc dù nó đúng tại từng điểm.
2. Một chứng minh trong ngôn ngữ nội tại ngắn hơn cùng chứng minh đó theo từng giai đoạn. Chứng minh theo từng giai đoạn cho thấy điều gì mà chứng minh ngắn che giấu?
3. Những định lý nào trong khóa học giải tích đầu tiên của bạn dùng luật bài trung? Hãy chọn một định lý và kiểm tra nó trong $\mathsf{Sh}(\mathbb{R})$.
4. Trong các tập hợp, tiên đề chọn là một luật của logic hay là một tiên đề về tập hợp? Định lý Diaconescu thay đổi câu trả lời của bạn như thế nào?
5. Dự án: Hãy mở rộng gói `examples/F10/forcing` với một bó các hàm trên một không gian hữu hạn, và kiểm tra ba dạng của tiên đề trường.

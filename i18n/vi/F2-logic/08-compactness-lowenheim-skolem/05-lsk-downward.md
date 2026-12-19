---
title: Định lý Löwenheim-Skolem đi xuống
source: content/F2-logic/08-compactness-lowenheim-skolem/05-lsk-downward.md
source_hash: "e6cd7337"
translator: agent
reviewed_by: ""
---

Một cấu trúc có thể lớn, trong khi một ngôn ngữ đếm được chỉ nói được đếm được điều về nó. Mục này biến phép đếm đó thành một định lý: mỗi cấu trúc cho một ngôn ngữ đếm được có một cấu trúc con sơ cấp đếm được, và ta có thể yêu cầu cấu trúc con đó chứa một tập đếm được cho trước. Chứng minh dựng cấu trúc nhỏ bằng cách thêm nhân chứng, giống như cách xây dựng Henkin trong Chương 7 đã thêm hằng.

## Hàm Skolem

::: definition def:lsk-skolem-function (Hàm Skolem)
Cho $\mathfrak{B}$ là một $\mathcal{L}$-cấu trúc và $\varphi(x_1, \dots, x_n, y)$ là một công thức. Một **hàm Skolem** cho $\varphi$ trong $\mathfrak{B}$ là một hàm $f_{\varphi} \colon B^n \to B$ sao cho với mọi $b_1, \dots, b_n \in B$: nếu $\mathfrak{B} \models \exists y \, \varphi[b_1, \dots, b_n]$, thì $\mathfrak{B} \models \varphi[b_1, \dots, b_n, f_{\varphi}(b_1, \dots, b_n)]$.
:::

::: lean def:lsk-skolem-function
:::

Với $n = 0$, một hàm Skolem là một phần tử của $B$, một nhân chứng cho câu $\exists y \, \varphi$ nếu câu đó có nhân chứng. Hàm Skolem tồn tại: với mỗi bộ $\vec{b}$ có $\mathfrak{B} \models \exists y \, \varphi[\vec{b}]$, tập các nhân chứng không rỗng, và ta chọn một phần tử của nó. Với các bộ còn lại, ta chọn một phần tử bất kỳ của $B$. Nói chung không có quy tắc nào chọn ra các nhân chứng, nên bước này dùng tiên đề chọn (@rem:card-axiom-of-choice). Trong một số cấu trúc thì có quy tắc như vậy. Trong $\mathfrak{N}$ ta có thể lấy nhân chứng nhỏ nhất, và trong @ex:lsk-q-in-r chứng minh đã cho một nhân chứng hữu tỉ theo một quy tắc.

## Định lý

::: theorem thm:lsk-downward (Định lý Löwenheim-Skolem đi xuống)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được, $\mathfrak{B}$ là một $\mathcal{L}$-cấu trúc và $X \subseteq B$ là một tập đếm được. Khi đó $\mathfrak{B}$ có một cấu trúc con sơ cấp đếm được $\mathfrak{A}$ với $X \subseteq A$.
:::

Đây là **định lý Löwenheim-Skolem** ở dạng đi xuống, hay định lý Löwenheim-Skolem đi xuống.

::: proof
Các công thức của $\mathcal{L}$ là các xâu hữu hạn trên một tập ký hiệu đếm được, nên có đếm được công thức, như trong @lem:henk-formulas-countable. Với mỗi công thức $\varphi(x_1, \dots, x_n, y)$, chọn một hàm Skolem $f_{\varphi}$ trong $\mathfrak{B}$. Chọn một phần tử $b_0 \in B$, để giai đoạn đầu tiên không rỗng. Định nghĩa các tập $A_0 \subseteq A_1 \subseteq A_2 \subseteq \dots$ bởi
$$ A_0 = X \cup \{ b_0 \}, \qquad A_{k + 1} = A_k \cup \{ f_{\varphi}(a_1, \dots, a_n) : \varphi \text{ là một công thức}, \ a_1, \dots, a_n \in A_k \} , $$
và đặt $A = \bigcup_{k} A_k$. @fig:lsk-skolem-hull cho thấy các giai đoạn.

Mỗi $A_k$ đếm được, bằng quy nạp theo $k$. Tập $A_0$ đếm được. Nếu $A_k$ đếm được, thì mỗi tập $A_k^n$ đếm được (@prop:card-product-countable), và các cặp gồm một công thức và một bộ trong $A_k^n$ tạo thành một tập đếm được. Vậy $A_{k + 1}$ là hợp của đếm được ảnh của các tập đếm được. Nó đếm được theo @prop:card-countable-union và @cor:card-image-countable. Khi đó $A$ đếm được theo @prop:card-countable-union. Các bước này chọn ra các danh sách liệt kê những tập đếm được, việc này dùng tiên đề chọn đếm được, như @rem:card-countable-choice giải thích.

Tiếp theo, $A$ là miền của một cấu trúc con của $\mathfrak{B}$. Cho $f$ là một ký hiệu hàm $n$ ngôi và $a_1, \dots, a_n \in A$. Vì các giai đoạn tăng dần, mọi $a_i$ nằm trong cùng một giai đoạn $A_k$. Công thức $f(x_1, \dots, x_n) = y$ có đúng một nhân chứng, đó là $f^{\mathfrak{B}}(a_1, \dots, a_n)$, nên hàm Skolem cho ra nó, và nó nằm trong $A_{k + 1}$. Cũng như vậy, công thức $c = y$ đưa $c^{\mathfrak{B}}$ vào $A_1$. Vậy $A$ chứa các hằng và đóng với các hàm của $\mathfrak{B}$, và $A$ không rỗng. Gọi $\mathfrak{A}$ là cấu trúc con của $\mathfrak{B}$ có miền $A$.

Cuối cùng, ta áp dụng tiêu chuẩn Tarski-Vaught (@thm:lsk-tarski-vaught). Cho $a_1, \dots, a_n \in A$ và $\mathfrak{B} \models \exists y \, \varphi[a_1, \dots, a_n]$. Mọi $a_i$ nằm trong cùng một giai đoạn $A_k$, nên $b = f_{\varphi}(a_1, \dots, a_n)$ nằm trong $A_{k + 1} \subseteq A$, và $\mathfrak{B} \models \varphi[a_1, \dots, a_n, b]$. Vậy $\mathfrak{A} \preccurlyeq \mathfrak{B}$, và $X \subseteq A_0 \subseteq A$.
:::

::: lean thm:lsk-downward
:::

::: figure fig:lsk-skolem-hull {fig=f2-lsk-skolem-hull width=0.9}
Các giai đoạn của chứng minh @thm:lsk-downward bên trong miền lớn $B$. Giai đoạn $A_0$ chứa tập đếm được đã cho. Mỗi mũi tên là một giá trị của một hàm Skolem tại các phần tử của một giai đoạn, và nó rơi vào giai đoạn kế tiếp. Hợp $A$ của các giai đoạn là đếm được và thỏa tiêu chuẩn Tarski-Vaught.
:::

Cùng chứng minh đó đúng cho ngôn ngữ có cỡ bất kỳ. Khi đó $A_0$ có cỡ không lớn hơn cỡ của $X$, và mỗi giai đoạn thêm nhiều nhất một phần tử cho mỗi cặp gồm một công thức và một bộ hữu hạn. Số học của các bản số vô hạn, mà F3 Lý thuyết tập hợp chứng minh, cho ta cận này.

::: remark rem:lsk-downward-general (Cận tổng quát)
Cho $\mathfrak{B}$ là một $\mathcal{L}$-cấu trúc và $X \subseteq B$. Khi đó $\mathfrak{B}$ có một cấu trúc con sơ cấp $\mathfrak{A}$ với $X \subseteq A$ sao cho $A$ không lớn hơn tập lớn nhất trong các tập $X$, $\mathbb{N}$ và tập các công thức của $\mathcal{L}$. Với $X$ vô hạn và một ngôn ngữ không lớn hơn $X$, ta được $|A| = |X|$.
:::

## Một phần đếm được của trường số thực

::: example ex:lsk-countable-reals (Một cấu trúc con sơ cấp đếm được của các số thực)
Đặt $\mathfrak{R} = (\mathbb{R}, 0, 1, +, -, \cdot, <)$. Theo @thm:lsk-downward với $X = \emptyset$, có một $\mathfrak{A} \preccurlyeq \mathfrak{R}$ đếm được. Vậy $\mathfrak{A}$ là một trường sắp thứ tự trong đó mỗi phần tử dương có căn bậc hai và mỗi đa thức bậc lẻ có một nghiệm. Trường $\mathfrak{A}$ chứa $\mathbb{Q}$, vì nó chứa $1$ và đóng với $+$, $-$ và phép lấy nghịch đảo, theo câu $\forall x \, (\neg x = 0 \to \exists y \, x \cdot y = 1)$.

Tính chất cận trên nhỏ nhất không đúng trong $\mathfrak{A}$. Vì $A$ đếm được còn $\mathbb{R}$ thì không (@ex:card-reals-uncountable), có một số thực $r \notin A$. Đặt $S = \{ a \in A : a < r \}$. Nó chứa các số hữu tỉ nhỏ hơn $r$, và mỗi số hữu tỉ lớn hơn $r$ là một cận trên của $S$ trong $A$. Giả sử $s \in A$ là cận trên nhỏ nhất của $S$ trong $A$. Khi đó $s \neq r$. Nếu $s < r$, một số hữu tỉ $q$ với $s < q < r$ nằm trong $S$ và lớn hơn $s$. Nếu $s > r$, một số hữu tỉ $q$ với $r < q < s$ là một cận trên nhỏ hơn. Cả hai đều sai, nên $S$ không có cận trên nhỏ nhất trong $A$.
:::

Ví dụ này cho thấy tính chất cận trên nhỏ nhất không diễn đạt được bằng một tập câu bậc nhất trong ngôn ngữ này. Nó nói về mọi tập con của miền, còn một công thức bậc nhất chỉ lượng hóa trên các phần tử. @sec:lsk-limits sẽ quay lại điểm này.

## Nghịch lý Skolem

Cho $T$ là các tiên đề của lý thuyết tập hợp trong ngôn ngữ $\{ \in \}$, như F3 Lý thuyết tập hợp phát biểu chúng, và giả sử $T$ phi mâu thuẫn. Theo @thm:henk-model-existence, $T$ có một mô hình, và theo @thm:lsk-downward nó có một mô hình đếm được $\mathfrak{M}$. Trong lý thuyết tập hợp, người ta chứng minh rằng tập mọi tập con của $\mathbb{N}$ là không đếm được. Vậy $\mathfrak{M}$ có một phần tử $m$ thỏa công thức “$x$ không đếm được”, mà $m$ chỉ có đếm được phần tử $e$ của $M$ với $e \in^{\mathfrak{M}} m$. Đây là *nghịch lý Skolem*.

Nó không phải là một mâu thuẫn. Công thức “$x$ không đếm được” nói rằng không phần tử nào của $M$ là một song ánh từ các số tự nhiên của $\mathfrak{M}$ lên các phần tử của $x$. Một song ánh tồn tại bên ngoài $\mathfrak{M}$, nhưng nó không phải là một phần tử của $M$. Vậy các từ “đếm được” và “không đếm được” trong $\mathfrak{M}$ nói về các hàm mà $\mathfrak{M}$ chứa, và các hàm này có thể ít hơn mọi hàm.

::: check chk:lsk-downward
1. Trong chứng minh của @thm:lsk-downward, tại sao mọi $a_1, \dots, a_n \in A$ đều nằm trong cùng một giai đoạn $A_k$?
2. Cho $\mathfrak{B} = (\mathbb{R}, <)$ và $X = \{ \sqrt{2} \}$. Mô tả một cấu trúc con sơ cấp đếm được của $\mathfrak{B}$ chứa $X$. Dùng @ex:lsk-q-in-r.
3. Tìm mọi cấu trúc con sơ cấp của $(\mathbb{N}, <)$. Dùng tiêu chuẩn Tarski-Vaught cho các công thức $\forall z \, \neg (z < y)$ và $x < y \wedge \forall z \, \neg (x < z \wedge z < y)$.
:::

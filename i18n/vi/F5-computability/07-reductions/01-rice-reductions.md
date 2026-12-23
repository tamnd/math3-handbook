---
title: Phép quy dẫn nhiều-một
source: content/F5-computability/07-reductions/01-rice-reductions.md
source_hash: "ed8f28fe"
translator: agent
reviewed_by: ""
---

Chương 6 đã chứng minh rằng $K_0$ không quyết định được bằng cách biến mỗi câu hỏi “$e \in K$?” thành câu hỏi “$\pi(e, e) \in K_0$?” có cùng câu trả lời (@prop:halt-pairs). Mục này đặt tên cho loại ánh xạ đó.

::: definition def:rice-many-one (Phép quy dẫn nhiều-một và một-một)
Cho $A, B \subseteq \mathbb{N}$.

1. Một **phép quy dẫn nhiều-một** từ $A$ đến $B$ là một hàm toàn phần tính được $f \colon \mathbb{N} \to \mathbb{N}$ với $x \in A \iff f(x) \in B$ với mọi $x$. Nếu có một hàm như vậy thì $A$ *quy dẫn nhiều-một được* về $B$, và ta viết $A \le_m B$.
2. Một **phép quy dẫn một-một** là một phép quy dẫn nhiều-một có tính đơn ánh. Nếu có một phép như vậy, ta viết $A \le_1 B$.
:::

::: lean def:rice-many-one
:::

Chữ nhiều-một nói rằng $f$ có thể gửi nhiều câu hỏi về một câu hỏi. Một phép quy dẫn một-một cũng là một phép quy dẫn nhiều-một, nên $A \le_1 B$ kéo theo $A \le_m B$. @fig:rice-reduction vẽ một phép quy dẫn thành hai hộp: ánh xạ $f$ đi trước, và một bộ quyết định cho $B$ đi sau. Các tập từ hoặc tập cặp được quy dẫn theo cùng cách, qua mã của chúng.

::: figure fig:rice-reduction {fig=f5-rice-reduction width=0.9}
Một phép quy dẫn nhiều-một $f$ từ $A$ đến $B$. Bên trái, $f$ gửi $A$ vào $B$ và phần còn lại của $\mathbb{N}$ vào phần còn lại. Bên phải, một bộ quyết định cho $A$ được dựng từ $f$ và một bộ quyết định cho $B$: câu trả lời cho $f(x)$ là câu trả lời cho $x$.
:::

::: proposition prop:rice-transitive (Các phép quy dẫn hợp thành được)
Với mọi tập $A$, $B$ và $C$:

1. $A \le_m A$, và nếu $A \le_m B$ và $B \le_m C$ thì $A \le_m C$;
2. $A \le_m B$ đúng khi và chỉ khi $\mathbb{N} \setminus A \le_m \mathbb{N} \setminus B$.

Điều tương tự đúng với $\le_1$.
:::

::: proof
1. Ánh xạ đồng nhất quy dẫn $A$ về $A$. Nếu $f$ quy dẫn $A$ về $B$ và $g$ quy dẫn $B$ về $C$ thì $g \circ f$ toàn phần và tính được, và $x \in A \iff f(x) \in B \iff g(f(x)) \in C$. Ánh xạ đồng nhất và $g \circ f$ là đơn ánh khi $f$ và $g$ là đơn ánh.
2. $x \in A \iff f(x) \in B$ nói cùng một điều với $x \notin A \iff f(x) \notin B$, nên cùng một $f$ dùng được.
:::

::: lean prop:rice-transitive
:::

::: proposition prop:rice-down (Tính quyết định được đi xuống)
Cho $A \le_m B$. Nếu $B$ quyết định được thì $A$ cũng vậy. Do đó nếu $A$ không quyết định được thì $B$ cũng không.
:::

::: proof
Cho $f$ quy dẫn $A$ về $B$. Khi đó $\chi_A = \chi_B \circ f$, một hợp thành của các hàm toàn phần tính được (@def:rgm-decidable).
:::

::: lean prop:rice-down
:::

Câu thứ hai của @prop:rice-down là cách phần còn lại của chương dùng các phép quy dẫn. Để chứng minh rằng $B$ không quyết định được, ta quy dẫn một tập đã biết là không quyết định được, thường là $K$, *về* $B$. Chiều của phép quy dẫn là quan trọng. Một phép quy dẫn $B$ về $K$ chỉ nói rằng $B$ không khó hơn $K$, và mọi tập quyết định được đều có một phép như vậy (@exr:rice-decidable-reduces).

## $K$ và $K_0$

Ánh xạ $e \mapsto \pi(e, e)$ là đơn ánh, nên chứng minh của @prop:halt-pairs cho $K \le_1 K_0$. Hai tập cũng quy dẫn theo chiều ngược lại, nhờ định lý s-m-n.

::: proposition prop:rice-k-k0 ($K$ và $K_0$ tương đương)
$K \le_1 K_0$ và $K_0 \le_1 K$.
:::

::: proof
Điều thứ nhất đã được chứng minh ở trên. Với điều thứ hai, cho $P_c$ là chương trình hai đầu vào mà, trên $(z, y)$, bỏ qua $y$, tính $e$ và $x$ với $z = \pi(e, x)$ và chạy $\Phi(e, x)$. Đây là một chương trình theo @thm:halt-universal và @thm:rgm-pairing-computable. Đặt $f(z) = s^1_1(c, z)$. Với mọi đầu vào $y$, $P_{f(z)}$ trên $y$ làm điều mà $P_c$ làm trên $(z, y)$. Vậy
$$ f(z) \in K \iff \varphi_{f(z)}(f(z)) \downarrow \iff \Phi(e, x) \downarrow \iff z \in K_0. $$
Hàm $f$ đệ quy nguyên thủy theo @thm:halt-smn, và là đơn ánh theo @exr:halt-smn-length.
:::

::: lean prop:rice-k-k0
:::

Chứng minh này cho thấy khuôn mẫu lặp lại trong chương. Để tạo các câu hỏi về một tập $B$ từ $K$, ta dựng từ $e$ một chương trình mà hành vi phụ thuộc vào việc $P_e$ có dừng trên $e$ hay không, và để định lý s-m-n tính số của nó. Chương trình $P_{f(z)}$ không cần đầu vào của chính nó, và chỉ riêng việc nó dừng hay không mang câu trả lời.

Mathlib định nghĩa cả hai quan hệ cho các tập thuộc kiểu bất kỳ có một phép mã hóa, là `ManyOneReducible` và `OneOneReducible` với các ký hiệu `≤₀` và `≤₁`. Các bổ đề `ManyOneReducible.trans`, `manyOneReducible_refl` và `OneOneReducible.to_many_one` là các phần của @prop:rice-transitive, và `ComputablePred.computable_of_manyOneReducible` là @prop:rice-down.

::: check chk:rice-reductions
1. Tập các số chẵn có quy dẫn nhiều-một được về tập $\{ 0 \}$ không? $\{ 0 \}$ có quy dẫn nhiều-một được về $\emptyset$ không?
2. Cho $A \le_m B$, và cho $B$ hữu hạn. $A$ có nhất thiết hữu hạn không?
3. Vì sao ánh xạ $e \mapsto \pi(e, e)$ là một phép quy dẫn một-một, chứ không chỉ là một phép quy dẫn nhiều-một?
:::

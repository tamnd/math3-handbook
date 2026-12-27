---
title: "Bài tập"
source: content/F13-proof-theory/07-dialectica/exercises.md
source_hash: "4915ca9d"
translator: agent
reviewed_by: ""
---

::: exercise exr:dial-excluded-middle-negative {level=1}
Cho $P$ là một đẳng thức. Viết ra $(P \vee \neg P)^N$, và suy dẫn công thức này trong logic trực giác.
:::

::: exercise exr:dial-swap {level=1}
Tìm bằng chứng cho $A \wedge B \rightarrow B \wedge A$: một số hiện thực hóa công thức này nếu $A$ và $B$ là các câu, và các hạng thức của một vật hiện thực hóa cải biên. Phép diễn giải của Gödel thêm vào những thách thức nào?
:::

::: exercise exr:dial-realizer-types {level=1}
Cho $P$, $Q$ và $R$ là các đẳng thức. Các vật hiện thực hóa cải biên của những công thức sau có các kiểu nào, và các bậc là bao nhiêu? Mọi biến đều có kiểu $\mathbb{N}$.

1. Công thức $\forall x \, \exists y \, P(x, y)$
2. Công thức $\exists x \, \forall y \, P(x, y) \rightarrow \exists z \, Q(z)$
3. Công thức $\bigl( \forall x \, \exists y \, P(x, y) \rightarrow \exists z \, Q(z) \bigr) \rightarrow \exists w \, R(w)$
:::

::: exercise exr:dial-forall-exists {level=1}
Cho $P$ là một đẳng thức. Tính $A^D$ với $A = \forall x \, \exists y \, P(x, y)$, rồi tính $(\neg A)^D$. Nói bằng lời một nhân chứng của $\neg A$ làm gì.
:::

::: exercise exr:dial-equality-decidable {level=2}
Chỉ ra rằng $\mathsf{HA} \vdash x = y \vee \neg \, x = y$. Chỉ dùng @def:dial-heyting-arithmetic. Trước hết, chỉ ra bằng quy nạp rằng mỗi số là 0 hoặc là một số kế tiếp. Sau đó dùng một phép quy nạp theo $x$ cho $\forall y \, (x = y \vee \neg \, x = y)$.
:::

::: exercise exr:dial-pa-not-ha {level=2}
Cho $H(e)$ là công thức của @cor:dial-no-excluded-middle. Chỉ ra rằng $\mathsf{PA}$ chứng minh $\forall e \, \bigl( \neg H(e) \vee \neg \neg H(e) \bigr)$ còn $\mathsf{HA}$ thì không.
:::

::: exercise exr:dial-exists-to-exists {level=2}
Cho $P$ và $Q$ là các đẳng thức. Tính $A^D$ với $A = \exists x \, P(x) \rightarrow \exists y \, Q(y)$. So sánh nó với công thức nói rằng một hạng thức hiện thực hóa cải biên $A$. Sau đó cho $P(x)$ là $x \cdot x = n$ và $Q(y)$ là $y \cdot y \cdot y \cdot y = n \cdot n$, và tìm một nhân chứng.
:::

::: exercise exr:dial-both-arguments {level=2}
Trong mệnh đề cho $\rightarrow$, hạng thức $X$ phụ thuộc vào $u$ và vào $y$. Chỉ ra rằng cả hai đều cần thiết.

1. Đưa ra một câu đúng $\neg A$ sao cho không có $X$ nào độc lập với $u$ là một nhân chứng.
2. Cho $f$ là một biến có kiểu $\mathbb{N} \to \mathbb{N}$, và lấy $\forall x \, (f x = 0) \rightarrow \forall y \, (f y = 0)$. Tìm một nhân chứng có dùng $y$. Sau đó chỉ ra rằng không có hạng thức đóng $X$ nào của Hệ T thỏa mãn $f(X f) = 0 \rightarrow f y = 0$ với mọi $f$ và $y$ trong mô hình chuẩn. Hãy dùng bài toán dừng.
:::

::: exercise exr:dial-induction-realizer {level=2}
Viết phép quy nạp thành một công thức: $A(0) \wedge \forall x \, (A(x) \rightarrow A(S x)) \rightarrow \forall x \, A(x)$. Giả sử mỗi vật hiện thực hóa của $A(x)$ là một hạng thức có kiểu $\sigma$. Tìm một hạng thức đóng hiện thực hóa cải biên công thức này, và chứng minh rằng nó làm được như vậy.
:::

::: exercise exr:dial-choice-numbers {level=2}

1. Cho $x$ và $y$ có kiểu $\mathbb{N}$. Viết đầy đủ thế nào là một danh sách hạng thức hiện thực hóa cải biên $\forall x \, \exists y \, A(x, y) \rightarrow \exists Y \, \forall x \, A(x, Y x)$, và kiểm tra rằng hàm đồng nhất làm được điều này.
2. Ngôn ngữ của $\mathsf{HA}$ không có các hàm làm đối tượng, nhưng nó nói được về các chương trình. Luận đề Church là lược đồ $\forall x \, \exists y \, A(x, y) \rightarrow \exists e \, \forall x \, \exists s \, \bigl( \mathrm{Run}(e, x, s) \wedge A(x, U(s)) \bigr)$. Chỉ ra rằng mỗi câu có dạng này đều hiện thực hóa được theo nghĩa của Kleene.
3. Suy ra rằng $\mathsf{HA}$ cùng với luận đề Church phi mâu thuẫn, còn $\mathsf{PA}$ cùng với luận đề ấy thì mâu thuẫn.
:::

::: exercise exr:dial-markov-modified {level=2}
Xét nguyên lý Markov cho công thức $\mathrm{Run}(e, e, s)$: $\forall e \, \bigl( \neg \neg \exists s \, \mathrm{Run}(e, e, s) \rightarrow \exists s \, \mathrm{Run}(e, e, s) \bigr)$. Chỉ ra rằng không có hạng thức nào của Hệ T hiện thực hóa cải biên câu này. Suy ra rằng $\mathsf{HA}^\omega$ với $\mathsf{AC}$ và $\mathsf{IP}_{\mathrm{ef}}$ không chứng minh câu này, và $\mathsf{HA}$ cũng không.
:::

::: exercise exr:dial-closed-or {level=2}
Cho $A$ và $B$ là các câu với $\mathsf{HA} \vdash A \vee B$. Chỉ ra rằng $A$ hiện thực hóa được hoặc $B$ hiện thực hóa được, và rằng từ phép suy dẫn, một chương trình tìm ra trường hợp nào xảy ra.
:::

::: exercise exr:dial-disjunction-property {level=3}
Hãy sửa @def:dial-realizability ở hai chỗ. Quan hệ mới được viết là $e \Vdash A$. Trong mệnh đề 4, đòi hỏi thêm rằng $\mathsf{HA} \vdash A \rightarrow B$, và trong mệnh đề 5, đòi hỏi thêm rằng $\mathsf{HA} \vdash \forall x \, A(x)$.

1. Chỉ ra rằng: nếu $e \Vdash A$ thì $\mathsf{HA} \vdash A$.
2. Đi qua chứng minh của @thm:dial-realizability và chỉ ra rằng nó đúng cho $\Vdash$. Trong những trường hợp nào có điều gì mới phải kiểm tra?
3. Suy ra *tính chất tuyển*: nếu $\mathsf{HA} \vdash A \vee B$ với các câu $A$ và $B$ thì $\mathsf{HA} \vdash A$ hoặc $\mathsf{HA} \vdash B$. Phát biểu và chứng minh điều tương tự cho $\exists$.
4. Chỉ ra rằng $\mathsf{PA}$ không có tính chất tuyển, nếu nó phi mâu thuẫn.
:::

::: exercise exr:dial-fast-terms {level=3}
Các hàm $F_0(n) = n + 1$ và $F_{k + 1}(n) = F_k^{n + 1}(n)$ là những hàm đầu tiên của hệ thống phân cấp tăng nhanh trong Chương 5.

1. Tìm một hạng thức đóng $G$ có kiểu $(\mathbb{N} \to \mathbb{N}) \to \mathbb{N} \to \mathbb{N}$ biến $F_k$ thành $F_{k + 1}$, và dùng nó để viết một hạng thức cho $F_2$. Tính $F_2(3)$.
2. Tìm một hạng thức đóng cho hàm $(k, n) \mapsto F_k(n)$, một hàm không đệ quy nguyên thủy. Hạng thức này dùng $R_\sigma$ với kiểu $\sigma$ nào?
3. Hàm Ackermann có các đẳng thức $\operatorname{ack}(0, n) = n + 1$, $\operatorname{ack}(m + 1, 0) = \operatorname{ack}(m, 1)$ và $\operatorname{ack}(m + 1, n + 1) = \operatorname{ack}(m, \operatorname{ack}(m + 1, n))$. Tìm một hạng thức đóng cho hàm này và chứng minh rằng hạng thức ấy đúng.
:::

::: exercise exr:dial-friedman-limit {level=3}
Cho $B(e)$ là công thức $\exists y \, \forall z \, P$ với $P = \bigl( \mathrm{Run}(e, e, z) \rightarrow \mathrm{Run}(e, e, y) \bigr)$, như trong @pit:dial-three-quantifiers.

1. Chỉ ra rằng $\mathsf{HA} \vdash \neg \neg B(e)$.
2. Lặp lại chứng minh của @thm:dial-markov-rule với $C = B(e)$. Ở cuối, bạn sẽ cần phép kéo theo nào?
3. Chỉ ra rằng $\mathsf{HA}$ không chứng minh phép kéo theo này, và tìm bước đúng cho một lượng từ nhưng không còn đúng ở đây.
:::

::: exercise exr:dial-rising {level=4 source=kohlenbach2008}
Cho $0 \le a_0 \le a_1 \le a_2 \le \cdots \le c$ là một dãy tăng gồm các số hữu tỉ với cận là một số tự nhiên $c$, và cho $k \ge 1$. Một *bước tăng* là một cặp $n < m$ với $a_m - a_n \ge 1/k$.

1. Cho $n_1 < m_1 \le n_2 < m_2 \le \cdots \le n_r < m_r$ là một danh sách các bước tăng, hết bước này đến bước khác. Chỉ ra rằng $r \le c k$, và với mỗi $c$ và $k$ có một dãy với $r = c k$.
2. Cho $g \colon \mathbb{N} \to \mathbb{N}$ và $h(n) = n + g(n)$. Chỉ ra rằng với một trong các số $n = 0, h(0), \dots, h^{ck}(0)$, cặp $n, h(n)$ không phải là một bước tăng.
3. Viết một hạng thức đóng $\Phi$ của Hệ T sao cho $\Phi \, c \, k \, g$ là cận $h^{ck}(0)$.
4. Ta thường không biết hàm $g$, nhưng biết một hàm $g^*$ với $g(n) \le g^*(n)$, và $g^*$ không giảm. Chỉ ra rằng $\Phi \, c \, k \, g^*$ cũng là một cận cho $g$.
5. Chỉ ra rằng không có cận nào độc lập với $g$: với $c = 1$, $k = 2$ và mỗi $N$, tìm một dãy và một hàm $g$ sao cho mọi $n \le N$ đều xấu.
:::

::: exercise exr:dial-division {level=2 compute=true}
Chứng minh bằng quy nạp theo $x$ rằng với mọi $x$ và $b$, có $q$ và $r$ với $x = q \cdot (b + 1) + r$ và $r \le b$. Trước khi chạy bất cứ thứ gì, hãy đọc ra hai hàm đệ quy $q(x)$ và $r(x)$ từ chứng minh của bạn. Sau đó viết phép suy dẫn bằng các hàm của gói `extract` và để chương trình tìm các hạng thức. So sánh các giá trị với $x = 23$ và $b = 4$ với các hàm của bạn.
:::

::: exercise exr:dial-lean-implication {level=2 lean=true}
Trong logic của Lean, ta chứng minh được rằng một công thức và phép diễn giải của nó tương đương với nhau. Cho `U`, `X`, `V`, `Y` là các kiểu, trong đó `X` và `V` khác rỗng, với `A : U → X → Prop` và `B : V → Y → Prop`. Phát biểu và chứng minh rằng `(∃ u, ∀ x, A u x) → ∃ v, ∀ y, B v y` đúng khi và chỉ khi có các hàm `F : U → V` và `G : U → Y → X` sao cho `A u (G u y)` kéo theo `B (F u) y` với mọi `u` và `y`. Chiều nào cần logic cổ điển, và bước nào của @sec:dial-interpretation là cơ sở của mỗi chỗ dùng logic ấy?
:::

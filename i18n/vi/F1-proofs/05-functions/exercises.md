---
title: Bài tập
source: content/F1-proofs/05-functions/exercises.md
source_hash: "8b81eaac"
translator: agent
reviewed_by: ""
---

::: exercise exr:fun-which-functions {level=1}
Xét xem mỗi quy tắc sau có phải là một hàm từ tập thứ nhất tới tập thứ hai không. Nếu không, hãy nói điều kiện nào của @def:function bị vi phạm.

1. $x \mapsto x^2 - 1$ từ $\mathbb{Z}$ tới $\mathbb{N}$.
2. $x \mapsto \lvert x \rvert$ từ $\mathbb{Z}$ tới $\mathbb{N}$.
3. $x \mapsto \tfrac{1}{x^2 - 4}$ từ $\mathbb{R}$ tới $\mathbb{R}$.
4. Mỗi người được đưa tới anh chị em ruột của người đó, từ tập mọi người tới chính nó.
5. Mỗi tập $S$ được đưa tới phần tử nhỏ nhất của nó, từ tập các tập con khác rỗng của $\{1, 2, 3\}$ tới $\{1, 2, 3\}$.
6. Tập $\{(1, a), (2, b), (3, a)\}$ xem như một đồ thị từ $\{1, 2, 3, 4\}$ tới $\{a, b\}$.
:::

::: exercise exr:fun-image-preimage-compute {level=1}
1. Cho $f \colon \{1, 2, 3, 4, 5\} \to \{p, q, r, s\}$ với $f(1) = q$, $f(2) = s$, $f(3) = q$, $f(4) = p$ và $f(5) = s$. Tìm $f(\{1, 3\})$, $f(\{1, 2, 3\})$, tập giá trị của $f$, $f^{-1}(\{q\})$, $f^{-1}(\{r\})$ và $f^{-1}(\{p, s\})$.
2. Cho $g \colon \mathbb{R} \to \mathbb{R}$, $g(x) = x^2 - 2x$. Tìm $g([0, 3])$, $g^{-1}(\{3\})$, $g^{-1}([-1, 0])$ và $g^{-1}((-\infty, -2))$.
3. Cho $h \colon \mathbb{Z} \to \mathbb{Z}$, $h(n) = n^2$. Tìm $h(\{-2, -1, 0, 1, 2\})$ và $h^{-1}(\{0, 1, 2, 3, 4\})$.
:::

::: exercise exr:fun-compose-compute {level=1}
1. Cho $f(x) = x^2 + 1$ và $g(x) = 3x - 2$ trên $\mathbb{R}$. Tìm công thức của $g \circ f$, $f \circ g$, $f \circ f$ và $g \circ g$, và giá trị của mỗi hàm tại $x = 2$.
2. Cho $u \colon \{1, 2, 3\} \to \{1, 2, 3\}$ với $u(1) = 2$, $u(2) = 3$, $u(3) = 1$. Tìm $u \circ u$ và $u \circ u \circ u$.
3. Viết $F(x) = \tfrac{1}{(x - 1)^2 + 4}$ thành hợp của ba hàm đơn giản hơn trên $\mathbb{R}$.
:::

::: exercise exr:fun-decide-injective {level=1}
Xét xem mỗi hàm sau có phải là đơn ánh không, và có phải là toàn ánh không. Trong mỗi trường hợp, hãy đưa ra một chứng minh hoặc một phản ví dụ.

1. $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = 5 - 4x$.
2. $g \colon \mathbb{Z} \to \mathbb{Z}$, $g(n) = n + 7$.
3. $h \colon \mathbb{N} \to \mathbb{N}$, $h(n) = 3n$.
4. $k \colon \mathbb{R} \to \mathbb{R}$, $k(x) = x^2 + 4x$.
5. $m \colon \mathbb{R} \to [0, 1)$, $m(x) = x - \lfloor x \rfloor$, trong đó $\lfloor x \rfloor$ là số nguyên lớn nhất không vượt quá $x$.
6. $s \colon \mathbb{Z} \times \mathbb{Z} \to \mathbb{Z}$, $s(a, b) = a + b$.
:::

::: exercise exr:fun-count-maps {level=1}
Cho $A = \{1, 2, 3\}$ và $B = \{a, b\}$.

1. Liệt kê mọi hàm từ $A$ tới $B$ dưới dạng danh sách giá trị $(f(1), f(2), f(3))$. Có bao nhiêu hàm như vậy?
2. Những hàm nào trong số đó là toàn ánh? Có hàm nào là đơn ánh không?
3. Có bao nhiêu hàm từ $B$ tới $A$? Có bao nhiêu hàm trong số đó là đơn ánh?
4. Có bao nhiêu song ánh từ $\{1, 2, 3, 4\}$ tới chính nó?
:::

::: exercise exr:fun-image-intersection {level=2}
Cho $f \colon A \to B$, và cho $S$, $S'$ là các tập con của $A$.

1. Chứng minh rằng $f(S \cup S') = f(S) \cup f(S')$.
2. Chứng minh rằng $f(S \cap S') \subseteq f(S) \cap f(S')$.
3. Chứng minh rằng $f(S \cap S') = f(S) \cap f(S')$ với mọi tập con $S$ và $S'$ của $A$ khi và chỉ khi $f$ là đơn ánh.
:::

::: exercise exr:fun-preimage-operations {level=2}
Cho $f \colon A \to B$, và cho $(T_i)_{i \in I}$ là một họ các tập con của $B$. Chứng minh rằng
$$ f^{-1}\Bigl(\bigcup_{i \in I} T_i\Bigr) = \bigcup_{i \in I} f^{-1}(T_i), \qquad f^{-1}\Bigl(\bigcap_{i \in I} T_i\Bigr) = \bigcap_{i \in I} f^{-1}(T_i) $$
và rằng $f^{-1}(T \setminus U) = f^{-1}(T) \setminus f^{-1}(U)$ với các tập con $T$ và $U$ của $B$. Sau đó chỉ ra bằng một ví dụ rằng đẳng thức $f(S \setminus S') = f(S) \setminus f(S')$ có thể sai.
:::

::: exercise exr:fun-prove-bijective {level=2}
Cho $A = \mathbb{R} \setminus \{1\}$ và $f \colon A \to A$, $f(x) = \tfrac{x + 1}{x - 1}$.

1. Kiểm tra rằng $f(x) \neq 1$ với mỗi $x \in A$, để $f$ là một hàm từ $A$ tới $A$.
2. Tính $f(f(x))$.
3. Kết luận rằng $f$ là một song ánh, và tìm $f^{-1}$.
:::

::: exercise exr:fun-image-preimage-equal {level=2}
Cho $f \colon A \to B$.

1. Chứng minh rằng $f(f^{-1}(T)) = T$ với mỗi $T \subseteq B$ khi và chỉ khi $f$ là toàn ánh.
2. Chứng minh rằng $f^{-1}(f(S)) = S$ với mỗi $S \subseteq A$ khi và chỉ khi $f$ là đơn ánh.
:::

::: exercise exr:fun-lean-surjective-comp {level=2 lean=true}
Trong Lean với Mathlib, `Function.Surjective f` có nghĩa là `∀ b, ∃ a, f a = b`. Hãy hoàn thành chứng minh của @prop:comp-surjective:

```lean
example {α β γ : Type} (f : α → β) (g : β → γ)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    Function.Surjective (g ∘ f) := by
  intro c
  obtain ⟨b, hb⟩ := hg c
  sorry
```

Tactic `obtain ⟨b, hb⟩ := hg c` lấy phần tử $b$ với $g(b) = c$ mà `hg` cho ứng với `c`, và đặt tên cho đẳng thức đó là `hb`. Hãy thay `sorry` bằng hai dòng nữa: thêm một `obtain`, rồi một `exact` với một cặp gồm một phần tử và một chứng minh. So sánh chứng minh của bạn với chứng minh trong bài.
:::

::: exercise exr:fun-right-inverse-choice {level=3}
Cho $f \colon A \to B$ là toàn ánh.

1. Dùng tiên đề chọn cho họ $(f^{-1}(\{b\}))_{b \in B}$ để dựng một nghịch đảo phải $h$ của $f$.
2. Chứng minh rằng mỗi nghịch đảo phải của $f$ là đơn ánh.
3. Tìm mọi nghịch đảo phải của $f \colon \{1, 2, 3, 4\} \to \{a, b\}$ với $f(1) = f(2) = a$ và $f(3) = f(4) = b$.
4. Giải thích vì sao $f \colon \mathbb{R} \to [0, \infty)$, $f(x) = x^2$, có một nghịch đảo phải mà bạn có thể viết ra mà không cần tiên đề chọn.
:::

::: exercise exr:fun-comp-injective-converse {level=3}
Cho $f \colon A \to B$ và $g \colon B \to C$.

1. Chứng minh rằng nếu $g \circ f$ là đơn ánh, thì $f$ là đơn ánh.
2. Chứng minh rằng nếu $g \circ f$ là toàn ánh, thì $g$ là toàn ánh.
3. Tìm $f$ và $g$ sao cho $g \circ f$ là song ánh, nhưng $f$ không là toàn ánh và $g$ không là đơn ánh.
4. Chứng minh rằng nếu $g \circ f$ là đơn ánh và $f$ là toàn ánh, thì $g$ là đơn ánh.
:::

::: exercise exr:fun-cancel {level=3}
Cho $f \colon A \to B$.

1. Chứng minh rằng $f$ là đơn ánh khi và chỉ khi với mọi tập $X$ và mọi hàm $u, v \colon X \to A$, đẳng thức $f \circ u = f \circ v$ kéo theo $u = v$.
2. Chứng minh rằng $f$ là toàn ánh khi và chỉ khi với mọi tập $Y$ và mọi hàm $u, v \colon B \to Y$, đẳng thức $u \circ f = v \circ f$ kéo theo $u = v$.
:::

::: exercise exr:fun-finite-inj-surj {level=3}
Cho $A$ là một tập hữu hạn và $f \colon A \to A$.

1. Chứng minh rằng $f$ là đơn ánh khi và chỉ khi $f$ là toàn ánh. Hãy dùng số phần tử của $A$ và của $f(A)$.
2. Chỉ ra rằng cả hai chiều đều sai với $A = \mathbb{N}$: tìm một hàm từ $\mathbb{N}$ tới $\mathbb{N}$ là đơn ánh nhưng không là toàn ánh, và một hàm là toàn ánh nhưng không là đơn ánh.
3. Cho $f \colon A \to A$ là đơn ánh, với $A$ hữu hạn. Chứng minh rằng có một hàm hợp $f \circ f \circ \cdots \circ f$ của $k \geq 1$ bản sao của $f$ bằng $\operatorname{id}_A$. (Hãy xét danh sách $\operatorname{id}_A, f, f \circ f, \dots$ gồm các song ánh của $A$, mà chỉ có hữu hạn song ánh như vậy.)
:::

::: exercise exr:fun-lean-left-inverse {level=3 lean=true}
Trong Lean với Mathlib, `Function.LeftInverse g f` có nghĩa là `∀ x, g (f x) = x`. Hãy chứng minh phần 1 của @prop:left-inverse-injective:

```lean
example {α β : Type} (f : α → β) (g : β → α)
    (h : Function.LeftInverse g f) : Function.Injective f := by
  sorry
```

Hãy bắt đầu bằng `intro a b hab`, như ở @sec:functions-in-lean. Sau đó viết lại mục tiêu `a = b` bằng hai đẳng thức `h a` và `h b`, đọc từ phải sang trái. Tìm bổ đề của Mathlib cho ra kết quả trong một dòng.
:::

::: exercise exr:fun-imo-1987 {level=4 source=djukic2006}
Chứng minh rằng không có hàm $f \colon \mathbb{N} \to \mathbb{N}$ nào thỏa mãn $f(f(n)) = n + 1987$ với mỗi $n \in \mathbb{N}$. Đây là Bài 4 của kỳ thi Olympic Toán học Quốc tế năm 1987 [@djukic2006].

1. Chứng minh rằng $f(n + 1987) = f(n) + 1987$ với mỗi $n$. (Tính $f(f(f(n)))$ theo hai cách.)
2. Suy ra rằng số dư của $f(n)$ khi chia cho 1987 chỉ phụ thuộc vào số dư của $n$, nên $f$ cho một hàm $r$ từ $\{0, 1, \dots, 1986\}$ tới chính nó.
3. Chứng minh rằng $r \circ r$ là hàm đồng nhất, và $r$ có một điểm bất động, tức là một $k$ với $r(k) = k$.
4. Từ điểm bất động, hãy suy ra một mâu thuẫn.
5. Với những số $m \geq 1$ nào thì có một hàm $f \colon \mathbb{N} \to \mathbb{N}$ thỏa mãn $f(f(n)) = n + m$ với mỗi $n$?
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao “hàm $x^2$” chưa phải là một hàm theo nghĩa của chương này. Bạn phải chỉ ra hai tập nào, và câu trả lời cho “nó có là đơn ánh không?” và “nó có là toàn ánh không?” thay đổi thế nào theo hai tập đó?
- Các số điện thoại của một thành phố và người dân của nó: “người tới số điện thoại” có phải là một hàm không? “Số điện thoại tới người” có phải là một hàm không? Hãy thảo luận xem điều gì hỏng ở mỗi chiều, và một song ánh giữa hai tập này sẽ có nghĩa là gì.
- Vì sao phép hợp hàm được đọc từ phải sang trái? Hãy thảo luận với một người bạn xem một ký hiệu như $f ; g$ cho “trước hết $f$, rồi $g$” có tốt hơn không, và tìm những tình huống trong đời sống hằng ngày mà thứ tự của hai bước là quan trọng.

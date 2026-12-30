---
title: "Bài tập"
source: content/F11-homotopy-type-theory/07-truncations-and-images/exercises.md
source_hash: "2a9aa25e"
translator: agent
reviewed_by: ""
---

::: exercise exr:trnc-inhabited {level=1}
Cho $A : \mathcal{U}_i$ và $a : A$. Chứng minh rằng $\lVert A \rVert$ co rút được, và đưa ra tâm của nó.
:::

::: exercise exr:trnc-prop-itself {level=1}
Cho $P$ là một mệnh đề. Chứng minh rằng $\lvert \cdot \rvert : P \to \lVert P \rVert$ là một tương đương. Hãy dùng @cor:trnc-recursion và @lem:ntyp-logical-equivalence, và không dùng @cor:trnc-of-ntype.
:::

::: exercise exr:trnc-surjective-fin {level=1}
Cho $f : \mathrm{Fin}(4) \to \mathrm{Fin}(3)$ có các giá trị $0, 1, 2, 1$, và cho $g : \mathrm{Fin}(4) \to \mathrm{Fin}(3)$ có các giá trị $0, 0, 1, 1$. Chứng minh rằng $f$ là một toàn ánh và $g$ thì không. Sau đó so sánh các kiểu $\prod_{b} \mathrm{fib}_f(b)$ và $\prod_{b} \lVert \mathrm{fib}_f(b) \rVert$. Mỗi kiểu có bao nhiêu phần tử, sai khác các đường?
:::

::: exercise exr:trnc-join-examples {level=1}
Dùng @thm:trnc-join-connectivity và @cor:trnc-spheres để tìm một bậc $k$ sao cho mỗi kiểu dưới đây là $k$-liên thông:
$$ S^1 * S^1, \qquad S^2 * S^3, \qquad \Sigma(S^2 * S^2). $$
Sau đó kiểm tra ba giá trị ấy bằng @cor:hits-join-of-spheres.
:::

::: exercise exr:trnc-product {level=2}
Cho $n \ge -2$ và $A, B : \mathcal{U}_i$. Chứng minh $\lVert A \times B \rVert_n \simeq \lVert A \rVert_n \times \lVert B \rVert_n$, nhờ một ánh xạ đưa $\lvert (a, b) \rvert_n$ tới $(\lvert a \rvert_n, \lvert b \rvert_n)$. Hãy nói rõ bạn dùng tính ngoại diên của hàm ở đâu.
:::

::: exercise exr:trnc-image-least {level=2}
Cho $f : A \to B$, và cho $S : B \to \mathcal{U}_j$ là một họ các mệnh đề. Chứng minh
$$ \Bigl(\prod_{a : A} S(f(a))\Bigr) \simeq \prod_{b : B} \bigl(\lVert \mathrm{fib}_f(b) \rVert \to S(b)\bigr). $$
Giải thích vì sao điều này làm cho $\mathrm{im}(f)$ là kiểu con nhỏ nhất của $B$ mà $f$ được phân tích qua.
:::

::: exercise exr:trnc-constant-maps {level=2}
Cho $A : \mathcal{U}_i$ là $0$-liên thông và $B : \mathcal{U}_j$ là một tập hợp. Chứng minh rằng $\mathrm{const} : B \to (A \to B)$ là một tương đương. Hãy dùng phần 2 của @prop:trnc-universal, và không dùng @thm:trnc-connected-induction.
:::

::: exercise exr:trnc-circle-not-simply {level=2}
Đưa ra một chứng minh thứ hai rằng $S^1$ không phải là $1$-liên thông. Hãy dùng @cor:trnc-connected-constant với kiểu $\mathcal{U}_0^{\le 0}$ của các tập hợp, và một ánh xạ $S^1 \to \mathcal{U}_0^{\le 0}$ đưa $\mathrm{loop}$ tới một đường dựng từ $\mathrm{ua}(\mathrm{exch})$.
:::

::: exercise exr:trnc-connected-compose {level=2}
Cho $n \ge -2$, $A, B, C : \mathcal{U}_i$, $f : A \to B$ và $g : B \to C$.

1. Chứng minh rằng $g \circ f$ là $n$-liên thông nếu $f$ và $g$ đều là $n$-liên thông.
2. Chứng minh rằng $g$ là $n$-liên thông nếu $f$ và $g \circ f$ đều là $n$-liên thông.
:::

::: exercise exr:trnc-base-point {level=2}
Cho $\hat b : \mathbf{1} \to S^1$ là ánh xạ có giá trị $\mathrm{base}$. Chứng minh rằng $\lVert \hat b \rVert_0$ là một tương đương, và $\hat b$ không phải là $0$-liên thông. Từ đó suy ra rằng chiều ngược lại của phần 1 của @exr:trnc-connected-compose không đúng: một hợp thành $g \circ f$ và $g$ có thể là $0$-liên thông trong khi $f$ thì không.
:::

::: exercise exr:trnc-suspension-prop {level=2}
Cho $P : \mathcal{U}_i$ là một mệnh đề. Chứng minh $(\mathrm{N} = \mathrm{S}) \simeq P$ trong phép treo $\Sigma P$, và chứng minh rằng $\Sigma P$ là một tập hợp. Hãy dùng các mã $\Sigma P \to \mathcal{U}_i$ với $\mathrm{N} \mapsto \mathbf{1}$ và $\mathrm{S} \mapsto P$.
:::

::: exercise exr:trnc-diaconescu {level=3}
Chứng minh rằng $\mathrm{AC}_{i, i}$ của @def:trnc-ac cho $\mathrm{LEM}_i$ của @def:ntyp-lem. Với một mệnh đề $P : \mathcal{U}_i$, hãy dùng tập hợp $\Sigma P$ của @exr:trnc-suspension-prop và ánh xạ $f : \mathbf{2} \to \Sigma P$ với $f(0_{\mathbf{2}}) := \mathrm{N}$ và $f(1_{\mathbf{2}}) := \mathrm{S}$. Sau đó so sánh với @thm:lkern-diaconescu.
:::

::: exercise exr:trnc-weakly-constant {level=3}
Một ánh xạ $f : X \to Y$ là hằng yếu nếu nó có một phần tử $c : \prod_{x, y : X} f(x) = f(y)$. Cho $X : \mathcal{U}_i$.

1. Cho $f : X \to X$ là hằng yếu, và đặt $\mathrm{Fix}(f) := \sum_{x : X} f(x) = x$. Chứng minh rằng $\mathrm{Fix}(f)$ là một mệnh đề.
2. Chứng minh rằng $X$ có một ánh xạ hằng yếu $X \to X$ khi và chỉ khi nó có một ánh xạ $\lVert X \rVert \to X$.
:::

::: exercise exr:trnc-integers {level=2}
Trên $\mathbb{N} \times \mathbb{N}$, đặt $R((a, b), (c, d)) := (a + d = c + b)$. Chứng minh $(\mathbb{N} \times \mathbb{N}) / R \simeq \mathbb{Z}$, với $\mathbb{Z}$ như trong @def:mltt-integers. Không dùng @thm:trnc-quotient-effective.
:::

::: exercise exr:trnc-generated-relation {level=2}
Cho $A : \mathcal{U}_i$, và cho $R$ là một họ các mệnh đề trên $A$. Định nghĩa các đường gấp khúc bằng đệ quy theo $k : \mathbb{N}$:
$$ \begin{aligned} Z_0(a, b) &:= (a = b), \\ Z_{k+1}(a, b) &:= \textstyle\sum_{c : A} Z_k(a, c) \times \bigl(R(c, b) + R(b, c)\bigr). \end{aligned} $$
Đặt $\tilde R(a, b) := \lVert \sum_{k : \mathbb{N}} Z_k(a, b) \rVert$. Chứng minh rằng $\tilde R$ là một quan hệ tương đương có giá trị là các mệnh đề, và $[a] \mapsto [a]$ mở rộng thành một tương đương $A / R \simeq A / \tilde R$.
:::

::: exercise exr:trnc-image-count {level=2 compute=true}
Đếm các ánh xạ $\mathrm{Fin}(3) \to \mathrm{Fin}(4)$ có ảnh gồm đúng $1$, $2$ và $3$ điểm. Hãy chứng minh các số đếm bằng tay. Sau đó kiểm tra chúng bằng chương trình trong examples/F11/truncation, cùng với sự kiện rằng ảnh của mỗi ánh xạ là tập con nhỏ nhất mà ánh xạ được phân tích qua. Phép kiểm tra này chỉ xét các ánh xạ giữa các tập hữu hạn, và nó không chứng minh định lý nào về các kiểu không phải là tập hợp.
:::

::: exercise exr:trnc-lean-range {level=2 lean=true}
Trong Lean, ảnh của một hàm `f` là tập hợp `Set.range f`. Chứng minh rằng `f` được phân tích thành một toàn ánh lên `Set.range f` rồi một đơn ánh vào miền đích, và `Set.range f` nằm trong mọi tập hợp mà `f` được phân tích qua. So sánh với @thm:trnc-image-factorization tại $n = -1$ và với @exr:trnc-image-least.

```lean
example {α β : Type} (f : α → β) :
    Function.Surjective (Set.rangeFactorization f) ∧
    Function.Injective (Subtype.val : Set.range f → β) ∧
    Subtype.val ∘ Set.rangeFactorization f = f ∧
    ∀ S : Set β, (∀ a, f a ∈ S) → Set.range f ⊆ S := by
  sorry
```
:::

## Cùng trao đổi

- Hãy nói cho một người bạn nghe sự khác nhau giữa “đây là một chiếc tất đỏ” và “tồn tại thuần túy một chiếc tất đỏ”. Trong hai điều đó, bạn có thể đưa tận tay cho ai đó điều nào?
- @sec:trnc-quotients lấy phép $0$-chặt cụt của một bộ đối cân bằng. Hãy thảo luận điều gì sẽ hỏng nếu không có nó, với quan hệ $R(\star, \star) := \mathbf{1}$ trên $\mathbf{1}$.
- Hãy thảo luận vì sao tiên đề chọn cho các tập hợp là một giả thiết trong cuốn sách này, trong khi phép chọn duy nhất (@prop:trnc-unique-choice) là một định lý.
- *Dạy lại cho người khác.* Hãy giải thích @thm:trnc-image-factorization với @fig:trnc-factorization. Để người nghe chọn một ánh xạ $\mathrm{Fin}(5) \to \mathrm{Fin}(4)$, và vẽ ảnh và $0$-ảnh của nó.
- Dự án: Mở rộng chương trình trong examples/F11/truncation cho các grupoit hữu hạn. Hãy tính phép $0$-chặt cụt của một grupoit hữu hạn, là tập các thành phần liên thông của nó, và phân tích qua ảnh của một hàm tử giữa các grupoit hữu hạn ở các bậc $-1$ và $0$.

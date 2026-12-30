---
title: "Bài tập"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/exercises.md
source_hash: "0b273664"
translator: agent
reviewed_by: ""
---

::: exercise exr:prsr-reduced-prime {level=1}
Một miền là một vành nguyên tố theo @prop:prsr-first-examples. Chứng minh một mệnh đề đảo: một vành nguyên tố không có phần tử lũy linh khác không nào là một miền. Gợi ý: nếu $ab = 0$, hãy tính $(ba)^2$ và $(arb)^2$.
:::

::: exercise exr:prsr-matrices-z3 {level=1}
Liệt kê các iđêan nguyên tố của $M_3(\mathbb{Z})$ chứa $M_3(12\mathbb{Z})$. Dùng chúng để tìm $\operatorname{Nil}_*(M_3(\mathbb{Z}/12))$.
:::

::: exercise exr:prsr-nilpotent-2x2 {level=1}
Cho $k$ là một trường. Chỉ ra rằng $A \in M_2(k)$ lũy linh khi và chỉ khi $\operatorname{tr} A = \det A = 0$. Đếm các ma trận lũy linh trong $M_2(\mathbb{Z}/p)$ với một số nguyên tố $p$, và so sánh với @ex:prsr-nilpotent-elements khi $p = 2$.
:::

::: exercise exr:prsr-z12 {level=1}
Tìm các iđêan nguyên tố, các iđêan nguyên tố tối tiểu và căn nguyên tố của $\mathbb{Z}/12$. Tìm $m$ nhỏ nhất sao cho $\operatorname{Nil}_*(\mathbb{Z}/12)^m = 0$.
:::

::: exercise exr:prsr-semiprime-meet {level=2}
Chỉ ra rằng một iđêan nửa nguyên tố $I$ là giao của các iđêan nguyên tố chứa nó.
:::

::: exercise exr:prsr-centre {level=2}
Chỉ ra rằng tâm của một vành nguyên tố là một miền giao hoán.
:::

::: exercise exr:prsr-minimal-left {level=2}
Cho $R$ là một vành nguyên tố, và cho $L$ và $L'$ là các iđêan trái tối tiểu của $R$. Chỉ ra rằng $L \cong L'$ như các $R$-môđun trái. Gợi ý: tìm $r$ và $b$ sao cho $x \mapsto x r b$ là một ánh xạ khác không từ $L$ vào $L'$.
:::

::: exercise exr:prsr-nilpotent-ra {level=2}
Cho $a \in R$. Chỉ ra rằng iđêan trái $Ra$ lũy linh khi và chỉ khi iđêan phải $aR$ lũy linh. So sánh với @lem:prsr-utumi, phần 1.
:::

::: exercise exr:prsr-commutative-minimal {level=2}
Chứng minh phần 1 của @thm:prsr-minimal-primes cho một vành Noether giao hoán theo một cách thứ hai, bằng phân tích nguyên sơ của A4, @thm:noeth-lasker-noether.
:::

::: exercise exr:prsr-corner {level=2}
Cho $R$ là một vành nguyên tố và $e \neq 0$ là một phần tử với $e^2 = e$. Chỉ ra rằng $eRe$ là một vành nguyên tố với phần tử đơn vị $e$.
:::

::: exercise exr:prsr-product {level=2}
Cho $R$ và $S$ là các vành. Tìm các iđêan nguyên tố của $R \times S$, và chỉ ra rằng $\operatorname{Nil}_*(R \times S) = \operatorname{Nil}_*(R) \times \operatorname{Nil}_*(S)$.
:::

::: exercise exr:prsr-nilpotent-sum {level=2}
Cho $I$ và $K$ là các iđêan với $I^m = 0$ và $K^n = 0$. Chỉ ra rằng $(I + K)^{m+n-1} = 0$.
:::

::: exercise exr:prsr-compute {level=2 compute=true}
Dùng `Triangular`, `Ideals` và `Primes` của `examples/A18/primes`, hoặc chương trình của riêng bạn. Liệt kê các iđêan và các iđêan nguyên tố của vành tam giác với hệ số trong $\mathbb{Z}/n$ với $n = 2, 3, 5$ và $n = 4$. Giải thích số các iđêan, $5$ khi $n$ nguyên tố và $14$ khi $n = 4$, bằng các phần của một iđêan ở các góc.
:::

::: exercise exr:prsr-subdirect {level=3}
Cho $R$ là một vành nửa nguyên tố chỉ có hữu hạn iđêan nguyên tố tối tiểu $P_1, \dots, P_n$. Chỉ ra rằng $R$ đẳng cấu với một vành con của tích $R/P_1 \times \dots \times R/P_n$ của các vành nguyên tố.
:::

::: exercise exr:prsr-reduced-minimal {level=3}
Cho $R$ là một vành không có phần tử lũy linh khác không nào, và cho $P$ là một iđêan nguyên tố tối tiểu của $R$. Chỉ ra rằng $R/P$ là một miền. Gợi ý: chỉ ra rằng các tích của các phần tử của $R \setminus P$ tạo thành một tập nhân $T$ với $0 \notin T$, và áp dụng @lem:prsr-avoid cho $T$.
:::

::: exercise exr:prsr-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, hãy điền chứng minh. Đó là bước đi từ phần 2 tới phần 1 của @prop:prsr-elements, cho một iđêan được cho dưới dạng một `TwoSidedIdeal`. Tích $IJ$ được thay bằng các tích $xy$ với $x \in I$ và $y \in J$.

```lean
example {R : Type*} [Ring R] (P : TwoSidedIdeal R)
    (hP : ∀ a b : R, (∀ r : R, a * r * b ∈ P) → a ∈ P ∨ b ∈ P)
    (I J : TwoSidedIdeal R) (hIJ : ∀ x ∈ I, ∀ y ∈ J, x * y ∈ P) :
    (∀ x ∈ I, x ∈ P) ∨ (∀ y ∈ J, y ∈ P) := by
  sorry
```
:::

## Cùng trao đổi

- Vì sao iđêan nguyên tố của một vành không giao hoán dùng tích của các iđêan mà không dùng tích của các phần tử?
- Vành $0$ là nửa nguyên tố nhưng không nguyên tố. Những kết quả nào của chương này sẽ sai nếu vành $0$ là nguyên tố?
- Chứng minh của @lem:prsr-utumi dùng giả thiết $R$ nửa nguyên tố ở đâu, và dùng điều kiện dây chuyền ở đâu?
- *Dạy lại cho người khác.* Giải thích cho một người bạn vì sao bốn ma trận đơn vị cơ sở của $M_2(k)$ tạo thành một m-hệ, dù $E_{11} E_{22} = 0$.
- Dự án: mở rộng `examples/A18/primes` cho các đại số nhóm trên $\mathbb{Z}/3$ của các nhóm có cấp không quá $6$, và so sánh căn nguyên tố với căn Jacobson.

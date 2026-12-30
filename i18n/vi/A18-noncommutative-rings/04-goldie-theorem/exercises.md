---
title: "Bài tập"
source: content/A18-noncommutative-rings/04-goldie-theorem/exercises.md
source_hash: "aa38428d"
translator: agent
reviewed_by: ""
---

::: exercise exr:gold-domain-ideals {level=1}
Cho $R$ là một miền giao hoán. Chỉ ra rằng mỗi iđêan khác không của $R$ là một môđun con cốt yếu của $R$.
:::

::: exercise exr:gold-udim-zn {level=1}
Chỉ ra rằng $\operatorname{u.dim} \mathbb{Z}^n = n$ với $\mathbb{Z}$-môđun $\mathbb{Z}^n$.
:::

::: exercise exr:gold-small-groups {level=1}
Liệt kê các nhóm con của $\mathbb{Z}/8$ và của $\mathbb{Z}/6$, và cho biết nhóm con nào trong số đó là cốt yếu. Nhóm nào trong hai nhóm là đều?
:::

::: exercise exr:gold-commutative-domain {level=1}
Chỉ ra rằng một miền giao hoán là một vành Goldie có chiều đều $1$. Sau đó chỉ ra rằng vành đa thức $\mathbb{Z}[x_1, x_2, x_3, \ldots]$ với vô hạn biến là một vành Goldie không Noether.
:::

::: exercise exr:gold-udim-additive {level=2}
Cho $M$ và $N$ là các môđun có chiều đều hữu hạn. Chỉ ra rằng $\operatorname{u.dim}(M \oplus N) = \operatorname{u.dim} M + \operatorname{u.dim} N$.
:::

::: exercise exr:gold-semisimple-length {level=2}
Cho $M$ là một môđun nửa đơn. Chỉ ra rằng $\operatorname{u.dim} M$ là độ dài của $M$ khi $M$ có độ dài hữu hạn, và $\operatorname{u.dim} M = \infty$ trong trường hợp ngược lại.
:::

::: exercise exr:gold-domain-ore {level=2}
Cho $R$ là một miền. Chỉ ra rằng $R$ là Goldie trái khi và chỉ khi $R$ là một miền Ore trái (@def:oreq-ore-domain). Với chiều khó, hãy chỉ ra rằng nếu $Ra \cap Rb = 0$, thì tổng của các iđêan trái $R b a^i$, $i \geq 0$, là tổng trực tiếp.
:::

::: exercise exr:gold-free-algebra {level=2}
Cho $k$ là một trường. Chỉ ra rằng đại số tự do $k\langle a, b \rangle$ có chiều đều vô hạn khi xem nó là môđun trái trên chính nó. Vậy nó là một miền không Goldie trái.
:::

::: exercise exr:gold-commutative-primes {level=2}
Cho $R$ là một vành Goldie nửa nguyên tố giao hoán. Chỉ ra rằng $R$ chỉ có hữu hạn iđêan nguyên tố tối tiểu. Chỉ ra rằng số các iđêan đó bằng số các trường trong tích $Q(R)$.
:::

::: exercise exr:gold-matrices {level=2}
Cho $R$ là một vành nửa nguyên tố Goldie trái và $n \geq 1$. Chỉ ra rằng $M_n(R)$ là một vành nửa nguyên tố Goldie trái. Hãy dùng $M_n(R) \subseteq M_n(Q(R))$ và một mẫu số chung cho các phần tử của ma trận.
:::

::: exercise exr:gold-c3 {level=2}
Cho $C_3 = \{1, g, g^2\}$ là nhóm cyclic cấp $3$, và cho $\omega$ là một căn nguyên thủy bậc ba của $1$. Chỉ ra rằng vành các thương của $\mathbb{Z}[C_3]$ là $\mathbb{Q} \times \mathbb{Q}(\omega)$. Hãy dùng ánh xạ $a + bg + cg^2 \mapsto (a + b + c, a + b\omega + c\omega^2)$.
:::

::: exercise exr:gold-compute {level=2}
(Tính toán) Cho $W \subseteq \mathbb{Z}^2$ là một nhóm con có chỉ số $d$, và cho $L_W$ là iđêan trái của @eq:gold-lw. Chỉ ra rằng mỗi phần tử chính quy của $L_W$ có định thức là một bội khác không của $d$, và có một phần tử chính quy có định thức $\pm d$. Sau đó dùng `examples/A18/goldie` để tìm một phần tử như vậy cho $200$ nhóm con ngẫu nhiên $W$.
:::

::: exercise exr:gold-nonsingular {level=3}
Cho $R$ là một vành nửa nguyên tố với $\operatorname{u.dim} R < \infty$ và $\operatorname{Sing}(R) = 0$. Chỉ ra rằng $R$ là Goldie trái. Trước hết, hãy chỉ ra rằng một linh hóa tử trái $\ell(X)$ không cốt yếu trong một linh hóa tử trái $\ell(Y)$ lớn hơn thực sự.
:::

::: exercise exr:gold-ideal-regular {level=3}
Cho $R$ là một vành nguyên tố Goldie trái và $I \neq 0$ là một iđêan của $R$. Chỉ ra rằng $I$ chứa một phần tử chính quy.
:::

::: exercise exr:gold-triangular {level=3}
Gọi $T$ là vành các ma trận thực có các hàng $(a, b)$ và $(0, c)$, với $a \in \mathbb{Q}$ và $b, c \in \mathbb{R}$. Chỉ ra rằng $T$ là Noether phải và $T$ không Goldie trái.
:::

::: exercise exr:gold-injective {level=4 source=lesieurcroisot1959}
Cho $R$ là một vành nguyên tố Goldie trái có vành các thương $Q$. Nhắc lại rằng một bao nội xạ của một môđun $M$ là một môđun nội xạ $E$ với $M \subseteq_e E$ (A6, @exr:injf-eckmannschopf1953). Chỉ ra rằng $R \subseteq_e Q$ khi xem chúng là các $R$-môđun trái, và $Q$ là một $R$-môđun trái nội xạ. Vậy $Q$ là một bao nội xạ của $R$.
:::

::: exercise exr:gold-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, hãy điền chứng minh. Đó là phần 1 của @prop:gold-essential-rules cho $N \subseteq E \subseteq M$. Giả thiết `hNE` nói rằng $N$ cốt yếu trong $E$, và `hE` nói rằng $E$ cốt yếu trong $M$.

```lean
example {R M : Type*} [Ring R] [AddCommGroup M] [Module R M]
    (N E : Submodule R M)
    (hNE : ∀ L : Submodule R M, L ≤ E → L ≠ ⊥ → N ⊓ L ≠ ⊥)
    (hE : ∀ L : Submodule R M, L ≠ ⊥ → E ⊓ L ≠ ⊥) :
    ∀ L : Submodule R M, L ≠ ⊥ → N ⊓ L ≠ ⊥ := by
  sorry
```
:::

## Cùng trao đổi

- Vì sao định lý Goldie đòi hỏi điều kiện dây chuyền trên các linh hóa tử trái, mà không đòi hỏi trên mọi iđêan trái?
- Vành $\mathbb{Z}/4$ là Noether trái, và nó không có vành các thương nửa đơn nào. Bước nào của chứng minh @thm:gold-goldie hỏng với vành này?
- So sánh chứng minh ở Chương 2 rằng một miền Noether trái là Ore trái với chứng minh trong @sec:gold-applications. Mỗi chứng minh dùng những gì?
- *Dạy lại cho người khác.* Giải thích cho một người bạn vì sao $M_2(\mathbb{Z})$ có chiều đều $2$, với hai cột là hai mảnh đều.
- Dự án: mở rộng `examples/A18/goldie` cho các iđêan trái có chỉ số hữu hạn trong $M_3(\mathbb{Z})$, và tìm trong mỗi iđêan một phần tử chính quy có định thức nhỏ nhất.

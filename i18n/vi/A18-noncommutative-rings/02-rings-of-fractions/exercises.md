---
title: "Bài tập"
source: content/A18-noncommutative-rings/02-rings-of-fractions/exercises.md
source_hash: "b87090b8"
translator: agent
reviewed_by: ""
---

::: exercise exr:oreq-x-d2 {level=1}
Viết $\partial^3 x$ theo thứ tự chuẩn trong $A_1(k)$. Dùng kết quả đó để tìm $u, v \in A_1(k)$ khác không sao cho $u x = v \partial^2$, và viết $x \partial^{-2}$ thành một thương trái trong $D_1(k)$.
:::

::: exercise exr:oreq-central {level=1}
Cho $S$ là một tập nhân của $R$ có các phần tử thuộc tâm. Chỉ ra rằng $S$ là một tập mẫu số trái.
:::

::: exercise exr:oreq-matrices {level=1}
Cho $R = M_2(\mathbb{Z})$ và cho $S$ là tập các ma trận $n I$ với $n$ là một số nguyên khác không. Chỉ ra rằng $S$ là một tập mẫu số trái và $S^{-1} R$ đẳng cấu với $M_2(\mathbb{Q})$.
:::

::: exercise exr:oreq-free-not-ore {level=1}
Trong đại số tự do $k\langle a, b \rangle$, chỉ ra rằng $R a \cap R b = 0$ và $a R \cap b R = 0$. Vậy nó không phải là miền Ore trái, cũng không phải là miền Ore phải.
:::

::: exercise exr:oreq-same-fraction {level=2}
Cho $S$ là một tập mẫu số trái của $R$, cho $s \in S$ và $r \in R$, và cho $t \in R$ sao cho $t s \in S$. Chỉ ra rằng $\varphi(t)$ là một phần tử khả nghịch của $S^{-1} R$ và hai cặp $(s, r)$ và $(t s, t r)$ cho cùng một thương.
:::

::: exercise exr:oreq-units {level=2}
Cho $R$ là một miền và $S$ là một tập mẫu số trái với $0 \notin S$. Chỉ ra rằng $S^{-1} R$ là một miền. Chỉ ra rằng $s^{-1} r$ là một phần tử khả nghịch của $S^{-1} R$ khi và chỉ khi $u r \in S$ với một $u \in R$ nào đó.
:::

::: exercise exr:oreq-plid {level=2}
Cho $R$ là một miền trong đó mọi iđêan trái đều có dạng $R d$ với một $d$ nào đó. Chỉ ra rằng $R$ là một miền Ore trái mà không dùng @prop:oreq-noetherian-domain. Gợi ý: nếu $R a \cap R b = 0$, viết $R a + R b = R d$ và tìm một phần tử $e$ với $e^2 = e$.
:::

::: exercise exr:oreq-left-not-right {level=2}
Cho $K$ là một trường và $\sigma : K \to K$ là một đồng cấu vành đơn ánh nhưng không toàn ánh. Dựng $R = K[t; \sigma]$ như trong @sec:oreq-free-embeds. Chỉ ra rằng $R$ là một miền Ore trái, và $t R \cap b t R = 0$ với mọi $b \in K$ không thuộc $\sigma(K)$.
:::

::: exercise exr:oreq-opposite {level=2}
Một tập nhân $S$ thỏa điều kiện Ore phải nếu với mọi $r \in R$ và $s \in S$, có $r' \in R$ và $s' \in S$ sao cho $r s' = s r'$. Nó thuận nghịch phải nếu $s r = 0$ với $s \in S$ kéo theo $r s' = 0$ với một $s' \in S$ nào đó. Chỉ ra rằng $S$ là một tập mẫu số trái của $R$ khi và chỉ khi $S$ thỏa cả hai điều kiện phải trong vành đối $R^{\mathrm{op}}$. Suy ra rằng một miền $R$ là Ore trái khi và chỉ khi $R^{\mathrm{op}}$ là Ore phải.
:::

::: exercise exr:oreq-intermediate {level=2}
Cho $R$ là một miền Ore trái với vành chia các thương trái $D$, và cho $T$ là một vành con của $D$ chứa $R$. Chỉ ra rằng $T$ là một miền Ore trái và $D$ là vành chia các thương trái của $T$.
:::

::: exercise exr:oreq-directed-union {level=2}
Cho $R$ là hợp của các vành con $R_i$, mỗi vành là một miền Ore trái, sao cho với mọi $i, j$, có một $R_l$ chứa cả $R_i$ và $R_j$. Chỉ ra rằng $R$ là một miền Ore trái.
:::

::: exercise exr:oreq-noetherian-reversible {level=2}
Cho $R$ là một vành Noether trái và $S$ là một tập nhân thỏa điều kiện Ore trái. Chỉ ra rằng $S$ thuận nghịch trái. Gợi ý: xét các iđêan trái $\{ x : x s^n = 0 \}$.
:::

::: exercise exr:oreq-compute {level=2 compute=true}
Dùng `CommonLeftMultiple` của `examples/A18/ore`, hoặc chương trình của riêng bạn với số học hữu tỉ chính xác. Lấy $100$ cặp $(a, b)$ gồm các phần tử của $B_3 \subset A_1(\mathbb{Q})$ với các hệ số nguyên nhỏ ngẫu nhiên. Với mỗi cặp, tìm $m$ nhỏ nhất sao cho $p a = q b$ với $p, q \in B_m$ nào đó, không đồng thời bằng $0$. Bao nhiêu lần cần đến $m = 6$? Vì sao $m = 6$ luôn đủ?
:::

::: exercise exr:oreq-finite-dim {level=3}
Cho $k$ là một trường và $R$ là một $k$-đại số có số chiều hữu hạn trên $k$ đồng thời là một miền. Chỉ ra rằng $R$ là một vành chia.
:::

::: exercise exr:oreq-countable {level=3}
Chỉ ra rằng các phần tử $a b, a b^2, a b^3, \dots$ của $k\langle a, b \rangle$ sinh ra một đại số tự do trên vô hạn đếm được chữ cái. Suy ra rằng một miền chứa một đại số tự do trên hai chữ cái thì chứa một đại số tự do trên vô hạn đếm được chữ cái.
:::

::: exercise exr:oreq-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, hãy điền hai chứng minh. Các thành phần của cấu trúc này nói rằng các phần tử không phải ước của không của một miền giao hoán lập thành một tập Ore, với $s' = s$ và $r' = r$ trong điều kiện Ore $s' r = r' s$.

```lean
example {R : Type*} [CommRing R] [IsDomain R] :
    OreLocalization.OreSet (nonZeroDivisors R) where
  ore_right_cancel r₁ r₂ s h := sorry
  oreNum r _ := r
  oreDenom _ s := s
  ore_eq r s := sorry
```
:::

## Cùng trao đổi

- Vì sao định nghĩa thương cần một bội chung trái, trong khi một vành giao hoán không cần?
- Ở chỗ nào trong chứng minh của @thm:oreq-localization, thứ tự của các thừa số làm thay đổi lập luận?
- Đại số tự do nằm trong một vành chia, nhưng nó không phải là Ore. Vậy điều kiện Ore đo điều gì?
- *Dạy lại cho người khác.* Giải thích cho một người bạn vì sao $x^{-1} \partial + \partial^{-1} x$ cần đẳng thức $x^2 \partial = (x \partial - 1) x$.
- Dự án: viết một chương trình cộng và nhân các thương trái trong $D_1(\mathbb{Q})$, dùng `CommonLeftMultiple` cho điều kiện Ore, và kiểm tra các tiên đề vành trên các thương ngẫu nhiên.

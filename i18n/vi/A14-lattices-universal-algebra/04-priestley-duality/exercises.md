---
title: "Bài tập"
source: content/A14-lattices-universal-algebra/04-priestley-duality/exercises.md
source_hash: "96259a5a"
translator: agent
reviewed_by: ""
---

::: exercise exr:prd-chain {level=1}
Cho $L$ là một xích có $n \ge 1$ phần tử. Chứng minh rằng $X(L)$ là một xích có $n - 1$ điểm.
:::

::: exercise exr:prd-square {level=1}
Chứng minh rằng $X(\mathbf{2} \times \mathbf{2})$ có hai điểm không so sánh được. Kiểm tra @thm:prd-recover (1) cho dàn này.
:::

::: exercise exr:prd-two-by-three {level=1}
Cho $\mathbf{3}$ là xích $0 < a < 1$. Tìm không gian đối ngẫu $X(\mathbf{2} \times \mathbf{3})$ cùng với thứ tự của nó, và kiểm tra rằng nó có sáu tập trên vừa mở vừa đóng.
:::

::: exercise exr:prd-closed-order {level=1}
Cho $X$ là một không gian Priestley. Chứng minh rằng tập các cặp $(x, y)$ với $x \le y$ là đóng trong $X \times X$.
:::

::: exercise exr:prd-ideals {level=2}
Cho $L$ là một dàn phân phối bị chặn. Chứng minh rằng $I \mapsto \bigcup_{a \in I} \widehat{a}$ là một song ánh từ tập các iđêan của $L$ lên tập các tập trên mở của $X(L)$. Chứng minh thêm rằng nó bảo toàn quan hệ bao hàm.
:::

::: exercise exr:prd-onto {level=2}
Cho $h \colon L \to M$ là một đồng cấu bị chặn sao cho $h^*$ là một phép nhúng thứ tự. Chứng minh rằng $h$ là toàn ánh.
:::

::: exercise exr:prd-finite-subsets {level=2}
Cho $L$ là tập các tập con hữu hạn của $\mathbb{N}$, cùng với $\mathbb{N}$, sắp thứ tự theo quan hệ bao hàm. Chứng minh rằng $L$ là một dàn phân phối bị chặn. Tìm $X(L)$ cùng với thứ tự và tôpô của nó.
:::

::: exercise exr:prd-compute {level=2 compute=true}
Với mỗi dàn phân phối có $8$ phần tử, tính tập sắp thứ tự $J(L)$ và dàn các tập trên của $J(L)$ với thứ tự đảo ngược. Kiểm tra rằng dàn này đẳng cấu với $L$, và sai khác một đẳng cấu, có $15$ dàn như thế. Dùng gói `examples/A14/priestley`.
:::

::: exercise exr:prd-open-heyting {level=2}
Cho $X$ là một không gian tôpô. Chứng minh rằng các tập mở của nó lập thành một đại số Heyting, với $U \to V$ là phần trong của $(X \setminus U) \cup V$.
:::

::: exercise exr:prd-heyting-distributive {level=2}
Chứng minh rằng mỗi đại số Heyting là một dàn phân phối.
:::

::: exercise exr:prd-spec-z {level=3}
Gọi $\operatorname{Spec} \mathbb{Z}$ là tập các iđêan nguyên tố của $\mathbb{Z}$. Các tập đóng của nó là các tập $V(I)$ gồm các iđêan nguyên tố chứa $I$, với $I$ chạy qua các iđêan của $\mathbb{Z}$; đây là tôpô Zariski.

1. Chứng minh rằng các tập mở là $\varnothing$ và các tập chứa $(0)$ và chỉ thiếu hữu hạn iđêan $(p)$.
2. Chứng minh rằng mỗi tập mở đều compact, và $\operatorname{Spec} \mathbb{Z}$ là một không gian phổ.
3. Tìm không gian Priestley của @thm:prd-spectral (2) cho $\operatorname{Spec} \mathbb{Z}$: tôpô và thứ tự của nó.
:::

::: exercise exr:prd-generators {level=3}
Cho $S$ là một tập. Với một tập hữu hạn $T \subseteq S$, đặt $e(T) = \bigcap_{s \in T} e(s)$, với $e(\varnothing) = 2^S$. Chứng minh rằng mỗi tập trên vừa mở vừa đóng của $2^S$ là một hợp hữu hạn của các tập $e(T)$. Suy ra rằng mỗi phần tử của dàn phân phối bị chặn tự do trên $S$ là một hội hữu hạn của các giao hữu hạn của các phần tử sinh.
:::

::: exercise exr:prd-products {level=3}
Cho $L$ là một dàn phân phối bị chặn. Chứng minh rằng $L$ đẳng cấu với một tích $L_1 \times L_2$ của hai dàn, mỗi dàn có ít nhất hai phần tử, khi và chỉ khi điều sau đúng. Không gian $X(L)$ là hợp của hai tập vừa mở vừa đóng khác rỗng rời nhau, và không điểm nào của tập này so sánh được với điểm nào của tập kia.
:::

::: exercise exr:prd-local-ring {level=4}
Cố định một số nguyên tố $p$. Cho $S$ là vành các số hữu tỉ $m/n$ với $p \nmid n$, như trong @ex:prd-two-point-spectrum. Cho $R$ là vành các cặp $(a, b) \in S \times S$ với $a - b \in pS$, với các phép toán theo từng tọa độ.

1. Chứng minh rằng $R$ là vành địa phương: các phần tử không khả nghịch của nó lập thành một iđêan $M$, và khi đó iđêan này là iđêan tối đại duy nhất của nó.
2. Chứng minh rằng $R$ chỉ có đúng ba iđêan nguyên tố.
3. Chứng minh rằng tập các iđêan nguyên tố của $R$ với tôpô Zariski đồng phôi với không gian phổ của @fig:prd-spectral.
:::

::: exercise exr:prd-lean {level=2 lean=true}
Trong Lean, chứng minh rằng một thứ tự bộ phận với tôpô rời rạc có tính chất tách của @def:prd-priestley-space. So sánh chứng minh của bạn với `exists_isClopen_upper_of_not_le`.

```lean
example {α : Type*} [PartialOrder α] [TopologicalSpace α] [DiscreteTopology α] {x y : α}
    (h : ¬x ≤ y) : ∃ U : Set α, IsClopen U ∧ IsUpperSet U ∧ x ∈ U ∧ y ∉ U := by
  sorry
```
:::

## Cùng trao đổi

- Chứng minh rằng $a \mapsto \widehat{a}$ là đơn ánh dùng định lý iđêan nguyên tố, và Chương 2 chứng minh định lý này bằng bổ đề Zorn. Chương 2 ghi chú rằng trường hợp của định lý cho các đại số Boole yếu hơn tiên đề chọn (@sec:mdi-next). Với những dàn nào của chương này, bạn có thể liệt kê mọi lọc nguyên tố mà không cần định lý đó?
- Một không gian Priestley mang một tôpô và một thứ tự, còn một không gian phổ mang một tôpô. Hãy thảo luận mỗi dạng làm cho điều gì trở nên dễ.
- *Dạy lại cho người khác.* Giải thích trên bảng đen vì sao $\mathbf{3}$ và $\mathbf{2} \times \mathbf{2}$ cần một thứ tự trên các không gian của chúng. Sau đó giải thích một tập trên vừa mở vừa đóng của $X(L)$ trở thành một phần tử của $L$ như thế nào.
- Dự án: Mở rộng gói để liệt kê các đồng cấu bị chặn giữa hai dàn phân phối hữu hạn. Kiểm tra rằng số các đồng cấu này bằng số các ánh xạ bảo toàn thứ tự giữa hai tập sắp thứ tự đối ngẫu.

---
title: "Bài tập"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/exercises.md
source_hash: "51ad00f3"
translator: agent
reviewed_by: ""
---

::: exercise exr:ntyp-small-props {level=1}
Chứng minh rằng $\mathbf{0}$ và $\mathbf{1}$ là các mệnh đề và $\mathbf{2}$ không phải là một mệnh đề. Kiểu nào trong ba kiểu này co rút được?
:::

::: exercise exr:ntyp-product-prop {level=1}
Cho $A$ và $B$ là các mệnh đề. Chứng minh rằng $A \times B$ là một mệnh đề. Chứng minh có dùng tính ngoại diên của hàm không?
:::

::: exercise exr:ntyp-sum-prop {level=1}
Cho $A$ và $B$ là các mệnh đề. Chứng minh rằng $A + B$ là một mệnh đề khi và chỉ khi $A \times B \to \mathbf{0}$ có một phần tử. Dùng @thm:pths-coproduct.
:::

::: exercise exr:ntyp-negation-prop {level=1}
Cho $A : \mathcal{U}_i$. Chứng minh rằng $\neg A$ là một mệnh đề. Hãy nói rõ bạn dùng @thm:uafe-funext ở đâu, và cho vũ trụ nào.
:::

::: exercise exr:ntyp-retract-set {level=1}
Cho $A$ là một cái co rút của một tập hợp $B$. Chứng minh rằng $A$ là một tập hợp mà không dùng @thm:ntyp-closure. Hãy theo chứng minh phần 1 của định lý đó, nhưng chỉ ở một bậc.
:::

::: exercise exr:ntyp-product-factor {level=2}
Cho $A \times B$ là một $n$-kiểu, và cho $b : B$. Chứng minh rằng $A$ là một $n$-kiểu. Sau đó hãy dùng ví dụ $\mathbf{2} \times \mathbf{0}$ để chỉ ra rằng phần tử $b$ là cần thiết, với $n = -1$.
:::

::: exercise exr:ntyp-stable-set {level=2}
Cho $A$ là một kiểu với một phần tử của $\prod_{x, y : A} \neg\neg(x = y) \to (x = y)$. Chứng minh rằng $A$ là một tập hợp. Bước nào dùng tính ngoại diên của hàm?
:::

::: exercise exr:ntyp-embedding-injective {level=2}
Cho $f : A \to B$ là một ánh xạ giữa các tập hợp. Chứng minh rằng $\mathrm{isEmb}(f)$ có một phần tử khi và chỉ khi $\mathrm{inj}(f)$ có một phần tử.
:::

::: exercise exr:ntyp-point-two {level=2}
Cho $f : \mathbf{1} \to \mathcal{U}_0$ có giá trị $\mathbf{2}$, như trong @sec:ntyp-subtypes.

1. Chứng minh rằng $\mathrm{inj}(f)$ có một phần tử.
2. Với $q : \mathbf{2} = \mathbf{2}$, chứng minh rằng thớ của $\mathrm{ap}_f : (\star = \star) \to (\mathbf{2} = \mathbf{2})$ trên $q$ tương đương với $\mathrm{refl}_{\mathbf{2}} = q$.
3. Tìm các thớ trên $\mathrm{refl}_{\mathbf{2}}$ và trên $\mathrm{ua}(\mathrm{exch})$. Từ đó kết luận rằng $f$ không phải là một phép nhúng.
:::

::: exercise exr:ntyp-prop-type-set {level=2}
Không dùng @thm:ntyp-type-of-types, hãy chứng minh rằng $\mathrm{hProp}_{\mathcal{U}_i}$ là một tập hợp, nhờ @prop:ntyp-prop-extensionality. Sau đó chứng minh rằng $\mathrm{pr}_1 : \mathrm{hProp}_{\mathcal{U}_i} \to \mathcal{U}_i$ là một phép nhúng.
:::

::: exercise exr:ntyp-nat-order {level=2}
Định nghĩa $\mathrm{le} : \mathbb{N} \to \mathbb{N} \to \mathcal{U}_0$ bằng đệ quy: $\mathrm{le}(0, n) := \mathbf{1}$, $\mathrm{le}(\mathrm{succ}(m), 0) := \mathbf{0}$ và $\mathrm{le}(\mathrm{succ}(m), \mathrm{succ}(n)) := \mathrm{le}(m, n)$. Đặt $R(m, n) := \mathrm{le}(m, n) \times \mathrm{le}(n, m)$.

1. Chứng minh rằng $\mathbb{N}$ là một tập hợp theo @thm:ntyp-relation-set, với quan hệ này. Không dùng @prop:pths-nat-codes, @ex:ntyp-nat-codes hay @thm:ntyp-hedberg.
2. Thứ tự $m \le n$ của @sec:ntyp-subtypes là $\sum_{k : \mathbb{N}} (m + k = n)$. Hãy giải thích vì sao quan hệ $(m \le n) \times (n \le m)$ khó dùng hơn trong phần 1.
:::

::: exercise exr:ntyp-truncated-compose {level=2}
Cho $f : A \to B$ và $g : B \to C$ là các ánh xạ $n$-chặt cụt. Chứng minh rằng $g \circ f$ là $n$-chặt cụt. Hãy bắt đầu với một tương đương
$$ \mathrm{fib}_{g \circ f}(z) \simeq \sum_{w : \mathrm{fib}_g(z)} \mathrm{fib}_f(\mathrm{pr}_1(w)). $$
:::

::: exercise exr:ntyp-set-loop-spaces {level=2}
Chứng minh rằng $A$ là một tập hợp khi và chỉ khi kiểu $a = a$ co rút được với mọi $a : A$. Dùng @lem:ntyp-set-loops, và không dùng tiên đề nào. Sau đó so sánh chứng minh của bạn với @prop:ntyp-loop-criterion tại $n = 0$, vốn dùng tiên đề cho vũ trụ chứa $A$.
:::

::: exercise exr:ntyp-lem-two {level=2}
1. Giả sử $\mathrm{LEM}_i$ có một phần tử. Chứng minh rằng $\mathrm{hProp}_{\mathcal{U}_i} \simeq \mathbf{2}$.
2. Giả sử $\mathrm{LEM}_{i+1}$ có một phần tử. Chứng minh rằng $\mathrm{PR}_i$ có một phần tử.
3. Hãy nói rõ các chứng minh của bạn dùng tiên đề cho những vũ trụ nào.
:::

::: exercise exr:ntyp-sets-groupoid {level=2}
Cho $\mathrm{Set}_{\mathcal{U}_0} := \mathcal{U}_0^{\leq 0}$ là kiểu của các tập hợp trong $\mathcal{U}_0$. Chứng minh rằng nó là một $1$-kiểu và không phải là một tập hợp.
:::

::: exercise exr:ntyp-local-hedberg {level=3}
Cho $a : A$, và cho $d : \prod_{x : A} (a = x) + \neg(a = x)$. Chứng minh rằng $a = x$ là một mệnh đề với mọi $x : A$. Sau đó hãy đưa ra một ví dụ về một kiểu không phải là một tập hợp, cùng với một điểm $a$ của kiểu ấy mà tại đó có một $d$ như thế.
:::

::: exercise exr:ntyp-groupoid-levels {level=2 compute=true}
Viết một chương trình tìm bậc của một grupoit hữu hạn, được cho bởi một danh sách các thành phần, mỗi thành phần kèm một bảng Cayley của nhóm vòng của nó. Bậc là $-2$ nếu có một thành phần với nhóm vòng tầm thường và là $-1$ nếu không có vật nào. Bậc là $0$ nếu mọi nhóm vòng đều tầm thường và có hai thành phần trở lên, và là $1$ trong các trường hợp còn lại. Kiểm tra quy tắc của @ex:ntyp-groupoid-product trên $1000$ cặp ngẫu nhiên. Chương trình trong `examples/F11/levels` làm việc này; hãy so sánh chương trình của bạn với nó.
:::

::: exercise exr:ntyp-lean-subsingleton {level=2 lean=true}
Trong Lean, chứng minh rằng hai chứng minh bất kỳ của một đẳng thức đều bằng nhau. Sau đó hãy nói rõ, theo @def:ntyp-n-type, từ đó mỗi kiểu của Lean có bậc nào, và vì sao các bậc trên $0$ không có nội dung gì trong Lean.

```lean
universe u

example {α : Sort u} (a b : α) : Subsingleton (a = b) := by
  sorry
```
:::

## Cùng trao đổi

- Trong lý thuyết tập hợp, “$x$ là một tập hợp” đúng với mọi vật. Trong chương này, đó là một tính chất mà một kiểu có thể không có. Hãy giải thích cho một người bạn vì sao $\mathcal{U}_0$ không có tính chất này, còn $\mathbb{N}$ thì có.
- Định lý Hedberg có một chứng minh dùng tính ngoại diên của hàm và một chứng minh không dùng nó. Hãy thảo luận vì sao người ta quan tâm đến việc dùng chứng minh nào, trong một lý thuyết kiểu không có tiên đề đơn trị.
- Chứng minh của @thm:ntyp-no-naive-negation dùng phép đổi chỗ của $\mathbf{2}$. Hãy thảo luận vì sao cùng ý tưởng đó không dùng được với một mệnh đề, và vì sao điều này làm cho $\mathrm{LEM}_i$ an toàn.
- *Dạy lại cho người khác.* Hãy giải thích trên bảng cách các bậc $-2$, $-1$, $0$ và $1$ của bốn grupoit trong @fig:ntyp-groupoids được suy ra từ định nghĩa. Vẽ mỗi grupoit và các kiểu đường của nó.
- Dự án: Mở rộng chương trình trong `examples/F11/levels` để nó liệt kê các thành phần của một tích cùng với cấp của mỗi nhóm vòng. Kiểm tra trên các cặp ngẫu nhiên rằng các thành phần của $G \times H$ là các cặp thành phần, và mỗi nhóm vòng của $G \times H$ là tích của hai nhóm vòng. Sau đó hãy giải thích quy tắc của @ex:ntyp-groupoid-product từ danh sách này.

---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/exercises.md
source_hash: "7c0ef835"
translator: agent
reviewed_by: ""
---

::: exercise exr:ttp-tree-cycle {level=1}
Chỉ ra rằng $T(G) = x^m$ với mọi rừng $G$ có $m$ cạnh, nên mọi cây có $m$ cạnh đều có cùng một đa thức. Chỉ ra rằng $T(C_n) = x^{n-1} + \dots + x^2 + x + y$ với chu trình $C_n$, trong đó $n \ge 2$.
:::

::: exercise exr:ttp-u24-activities {level=1}
Sắp thứ tự các phần tử của $U_{2,4}$ là $1 < 2 < 3 < 4$. Tìm $\operatorname{In}(B)$ và $\operatorname{Ex}(B)$ của mỗi cơ sở trong sáu cơ sở, và so sánh tổng của @thm:ttp-activities với bảng của @sec:ttp-recursion.
:::

::: exercise exr:ttp-double-side {level=1}
Cho $G$ là một tam giác có một cạnh được nhân đôi, nên $G$ có bốn cạnh. Tìm $T(G)$ từ @eq:ttp-tutte bằng cách đếm các tập theo từng hạng và từng kích thước. Sau đó đếm các định hướng không chu trình của $G$ bằng @prop:ttp-acyclic, và đếm trực tiếp.
:::

::: exercise exr:ttp-k23 {level=1}
Tìm $T(K_{2,3})$ bằng xóa và co. Kiểm tra rằng $T(K_{2,3}; 1, 1) = 12$ bằng cách đếm trực tiếp các cây khung của $K_{2,3}$.
:::

::: exercise exr:ttp-triangle-dual {level=1}
Vẽ tam giác trên mặt phẳng, và vẽ [[plane-dual-graph|đồ thị đối ngẫu]] của nó. Tìm đa thức của cả hai đồ thị, và kiểm tra @prop:ttp-duality.
:::

::: exercise exr:ttp-uniform {level=2}
Cho $0 \le r \le n$. Chỉ ra rằng
$$ T(U_{r,n}) = \sum_{k=0}^{r-1} \binom{n}{k} (x - 1)^{r - k} + \binom{n}{r} + \sum_{k=r+1}^{n} \binom{n}{k} (y - 1)^{k - r} . $$
:::

::: exercise exr:ttp-x-equals-y {level=2}
Cho $M$ là một matroid có ít nhất hai phần tử. Chỉ ra rằng hệ số của $x$ và hệ số của $y$ trong $T(M)$ bằng nhau. Gợi ý: dùng quy nạp theo $\lvert E \rvert$ và @thm:ttp-recursion, và trước hết chỉ ra rằng $T(M)$ có hạng tử tự do bằng $0$ khi $E$ khác rỗng.
:::

::: exercise exr:ttp-strong {level=2}
Tính $T(K_4; 0, 2)$. Sau đó chỉ ra trực tiếp rằng có chính xác $24$ trong số $64$ định hướng của $K_4$ là [[strong-orientation|định hướng mạnh]] (@def:dig-strong-orientation). Gợi ý: chỉ ra rằng một định hướng của $K_4$ không mạnh khi và chỉ khi nó có một đỉnh không có cung đi vào hoặc một đỉnh không có cung đi ra.
:::

::: exercise exr:ttp-theta-flows {level=2}
Cho $\Theta$ là đa đồ thị có hai đỉnh và ba cạnh song song. Đếm trực tiếp các $\mathbb{Z}_4$-luồng khác không khắp nơi và các $\mathbb{Z}_2 \times \mathbb{Z}_2$-luồng khác không khắp nơi của nó, và so sánh với @thm:ttp-flows.
:::

::: exercise exr:ttp-bridge-flow {level=2}
Chứng minh trực tiếp từ @def:ttp-flow, không dùng $T$, rằng một đa đồ thị có cầu không có luồng khác không khắp nơi nào. Gợi ý: cộng các điều kiện tại các đỉnh ở một phía của cầu.
:::

::: exercise exr:ttp-hyperbola {level=2}
Cho $(x - 1)(y - 1) = 1$. Chỉ ra rằng $T(M; x, y) = x^{\lvert E \rvert} (y - 1)^{\lvert E \rvert - r(E)}$ với mọi matroid $M$ trên $E$.
:::

::: exercise exr:ttp-series {level=2}
Cho $e$ là một cạnh của một đa đồ thị $G$, không là khuyên và cũng không là cầu. Cho $G'$ là đồ thị nhận được từ $G$ khi thay $e$ bằng một đường đi gồm hai cạnh qua một đỉnh mới. Chỉ ra rằng $T(G') = T(G) + x \, T(G \setminus e)$. Kiểm tra công thức với chu trình hai cạnh và với tam giác.
:::

::: exercise exr:ttp-compute {level=2 compute=true}
Dùng `matroid.Graphic` và `BySubsets` của `examples/D13/tutte` để tính $T$ cho mỗi đồ thị trong $21$ đồ thị đơn liên thông có năm đỉnh, sai khác một phép đẳng cấu. Tìm các nhóm đồ thị có cùng một đa thức. Giải thích mỗi nhóm bằng @prop:ttp-sum và nhận xét sau mệnh đề đó về các đồ thị có chung một đỉnh.
:::

::: exercise exr:ttp-largest {level=3}
Cố định một thứ tự toàn phần trên $E$, và cho $e$ là phần tử lớn nhất. Chứng minh các điều sau.

1. Nếu $e$ không là phần tử khuyên và cũng không là phần tử đối khuyên, thì một cơ sở $B$ của $M$ với $e \notin B$ có cùng một tập phần tử hoạt động khi xét trong $M$ và khi xét trong $M \setminus e$. Khi xét trong $M$, một cơ sở $B$ với $e \in B$ có các phần tử hoạt động giống như các phần tử hoạt động của $B \setminus \{e\}$ khi xét trong $M / e$, và $e$ không hoạt động.
2. Một phần tử khuyên $e$ là hoạt động ngoài đối với mọi cơ sở, và một phần tử đối khuyên $e$ là hoạt động trong đối với mọi cơ sở.

Từ đó suy ra @thm:ttp-activities bằng quy nạp theo $\lvert E \rvert$, không dùng các đoạn. Kết luận một lần nữa rằng thứ tự không ảnh hưởng đến số cơ sở có chính xác một phần tử hoạt động trong và không có phần tử hoạt động ngoài nào.
:::

::: exercise exr:ttp-fano-code {level=3}
Cho $C$ là mã trên $\mathbb{F}_2$ của matroid Fano trong @sec:ttp-codes. Đếm các tập con của matroid Fano theo kích thước và hạng. Thay các số đếm vào tổng theo $S$ trong chứng minh của @thm:ttp-codes, và nhận được $W_C(z) = 1 + 7z^4$ mà không cần liệt kê các từ mã. Sau đó chỉ ra rằng các từ mã có trọng số $3$ của $C^{\perp}$ có tập các tọa độ khác không chính là các đường thẳng của mặt phẳng Fano.
:::

::: exercise exr:ttp-bicycle {level=4}
Cho $C \subseteq \mathbb{F}_2^n$ là một mã có số chiều $r$ với matroid $M = M(C)$, và đặt $d = \dim(C \cap C^{\perp})$. Chỉ ra rằng
$$ T(M; -1, -1) = (-1)^{n} (-2)^{d} . $$
Gợi ý: viết $T(M; -1, -1)$ dưới dạng một phép đếm có dấu các cặp $(c, v) \in C \times C^{\perp}$ với $c + v = (1, \dots, 1)$. Về dấu, chỉ ra rằng $\operatorname{wt}(c) \equiv r - d \pmod 2$ với mọi $c$ như vậy.
:::

::: exercise exr:ttp-lean {level=2 lean=true}
Cho $M$ là một matroid trên $C \cup L$ trong đó mọi phần tử của $C$ là phần tử đối khuyên và mọi phần tử của $L$ là phần tử khuyên. Trong Lean, chứng minh công thức $T(M) = x^{\lvert C \rvert} y^{\lvert L \rvert}$ dưới dạng một tổng theo các tập con. Một tập $A = S \cup U$ với $S \subseteq C$ và $U \subseteq L$ có $r(A) = \lvert S \rvert$ và $\lvert A \rvert - r(A) = \lvert U \rvert$.

```lean
import Mathlib

open Finset

theorem tutte_loops_coloops {α R : Type*} [DecidableEq α] [CommRing R]
    (C L : Finset α) (x y : R) :
    ∑ S ∈ C.powerset, ∑ U ∈ L.powerset,
      (x - 1) ^ (C.card - S.card) * (y - 1) ^ U.card = x ^ C.card * y ^ L.card := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao lượt đi của @fig:ttp-tree cho cùng một đáp án với mọi cách chọn cạnh tiếp theo.
- *Dạy lại cho người khác.* Trình bày trên bảng đen cách tám tập con của một tam giác chia thành ba đoạn của @fig:ttp-intervals.
- Đa thức không xác định được đồ thị. Những tính chất nào của một đồ thị bạn có thể đọc ra từ $T(G)$: số cạnh, số đỉnh, số thành phần liên thông, số cầu?

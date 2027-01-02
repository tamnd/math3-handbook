---
title: "Bài tập"
source: content/G27-dimension-and-continua/05-inductive-dimensions/exercises.md
source_hash: "f42668e5"
translator: agent
reviewed_by: ""
---

::: exercise exr:indd-countable {level=1}
Cho $X$ là một không gian mêtric đếm được. Với $x \in X$, chỉ ra rằng các số $r > 0$ là khoảng cách $d(x, y)$ với $y \in X$ tạo thành một tập đếm được. Suy ra rằng các hình cầu $B(x, r)$ với $r$ không phải là một khoảng cách như vậy có biên rỗng, và rằng $\operatorname{ind} X \le 0$.
:::

::: exercise exr:indd-rational-plane {level=1}
Chỉ ra rằng $\operatorname{ind} \mathbb{Q}^n = 0$ và $\operatorname{ind} \mathbb{P}^n = 0$ với $n \ge 1$, trong đó $\mathbb{P}$ là tập các số vô tỉ. Dùng các khối lập phương mở có các đỉnh với tọa độ vô tỉ cho $\mathbb{Q}^n$, và với tọa độ hữu tỉ cho $\mathbb{P}^n$.
:::

::: exercise exr:indd-open-union {level=1}
Cho $X$ là một không gian chính quy và $X = X_1 \cup X_2$ với $X_1$ và $X_2$ mở và rời nhau. Chỉ ra rằng $\operatorname{ind} X = \max(\operatorname{ind} X_1, \operatorname{ind} X_2)$.
:::

::: exercise exr:indd-ind-closed {level=1}
Cho $X$ là một không gian chuẩn tắc và $F \subseteq X$ đóng. Chỉ ra rằng $\operatorname{Ind} F \le \operatorname{Ind} X$. Dùng quy nạp theo $n = \operatorname{Ind} X$, và với một tập mở $V'$ của $F$, dùng tập mở $V'' \cup (X \setminus F)$ của $X$, trong đó $V'' \cap F = V'$.
:::

::: exercise exr:indd-irrationals-nn {level=2}
Cho $\mathcal{N} = \mathbb{N}^{\mathbb{N}}$ là không gian Baire của các dãy (@def:cplt-baire-sequence-space).

1. Tìm một phép đồng phôi từ $\mathbb{R}$ lên $(0, 1)$ ánh xạ $\mathbb{Q}$ lên $\mathbb{Q} \cap (0, 1)$. Dùng các ánh xạ tuyến tính trên mỗi đoạn $[k, k + 1]$.
2. Từ @thm:cplt-nn-irrationals, suy ra rằng $\mathbb{P}$ đồng phôi với $\mathcal{N}$.
3. Chỉ ra trực tiếp rằng các tập trụ của $\mathcal{N}$ vừa mở vừa đóng và tạo thành một cơ sở, nên $\operatorname{ind} \mathcal{N} = 0$.

@thm:cplt-irrationals chỉ nói rằng $\mathbb{P}$ khả mêtric đầy đủ; phần 2 cho nhiều hơn thế.
:::

::: exercise exr:indd-cantor-square-brouwer {level=2}
Chứng minh lại rằng $C \times C$ đồng phôi với $C$, lần này bằng @prop:indd-cantor-unique. Chỉ ra rằng $C \times C$ compact và mêtric, có một cơ sở gồm các tập vừa mở vừa đóng, và không có điểm cô lập.
:::

::: exercise exr:indd-rn-pieces {level=2}
Với $0 \le k \le n$, cho $Z_k$ là tập các điểm của $\mathbb{R}^n$ có đúng $k$ tọa độ hữu tỉ.

1. Với một tập $S$ gồm $k$ chỉ số và $q \in \mathbb{Q}^S$, cho $Z_{S, q}$ là tập các điểm $x \in Z_k$ với $x_i = q_i$ khi $i \in S$. Chỉ ra rằng $Z_{S, q}$ đóng trong $Z_k$ và đồng phôi với $\mathbb{P}^{n-k}$.
2. Dùng @thm:indd-sum, suy ra rằng $\operatorname{ind} Z_k \le 0$, và rằng $\operatorname{ind} \mathbb{R}^n \le n$.
:::

::: exercise exr:indd-two-pieces {level=2}
Chỉ ra rằng $\mathbb{R}$ là hợp của hai không gian con 0 chiều, mặc dù $\operatorname{ind} \mathbb{R} = 1$. Chỉ ra rằng $\mathbb{R}$ không phải là một hợp đếm được của các không gian con đóng 0 chiều. Giả thiết nào của @thm:indd-sum không được thỏa với hợp thứ nhất?
:::

::: exercise exr:indd-exactly-one {level=2}
Cho $Z_1$ là tập các điểm của mặt phẳng có đúng một tọa độ hữu tỉ.

1. Cho $r$ hữu tỉ. Chỉ ra rằng các đường thẳng $x + y = r$ và $x - y = r$ không chứa điểm nào của $Z_1$.
2. Suy ra rằng $\operatorname{ind} Z_1 \le 0$, bằng các hình vuông mở có các cạnh nằm trên những đường thẳng như vậy [@hurewicz1941, Chapter II, Example II 6].
3. Chỉ ra rằng tập $Z_1 \cup \mathbb{Q}^2$ gồm các điểm có ít nhất một tọa độ hữu tỉ có $\operatorname{ind} = 1$.
:::

::: exercise exr:indd-erdos-clopen {level=2}
Cho $E$ là không gian Erdős. Chỉ ra rằng mỗi tập vừa mở vừa đóng khác rỗng của $E$ đều không bị chặn. Dùng chứng minh của @prop:indd-erdos, các phép tịnh tiến theo các điểm của $E$, và các ánh xạ $z \mapsto q z$ với $q$ hữu tỉ.
:::

::: exercise exr:indd-cantor-compute {level=2 compute=true}
Gói examples/G27/cantor làm việc với các từ hữu hạn gồm các chữ số 0 và 1. `Interval(w)` trả về đoạn của $C$ mà tập trụ $[w]$ cho qua $h$, với các đầu mút là các phân số có mẫu $3^L$ với $L = \lvert w \rvert$. `Split(w)` trả về từ gồm các chữ cái ở vị trí chẵn và từ gồm các chữ cái ở vị trí lẻ của $w$, và `Merge(x, y)` là hàm ngược của nó. `Cover(L)` liệt kê $2^L$ từ có độ dài $L$.

1. Chạy `Cover(6)`. Có bao nhiêu đoạn, tổng độ dài của chúng là bao nhiêu, và vì sao chúng tạo thành một phủ vừa mở vừa đóng của $C$ bởi các tập rời nhau?
2. Tìm `Interval` của $w = 010011$, và `Split(w)` cùng với các đoạn của hai nửa. Kiểm tra rằng ánh xạ chữ số xen kẽ biến $C \cap$ `Interval(w)` thành tích của hai đoạn giao với $C \times C$.
3. Giải thích vì sao phép kiểm thử của gói, phép kiểm tra `Merge(Split(w)) = w` với mọi $4096$ từ có độ dài $12$, cũng kiểm tra rằng $\alpha$ ánh xạ phủ ở tầng $12$ lên các tích của các phủ ở tầng $6$.
:::

::: exercise exr:indd-cantor-products {level=2}
Dùng @prop:indd-cantor-unique để chỉ ra rằng tích đếm được $C^{\mathbb{N}}$ và không gian $\{ 0, 1, 2 \}^{\mathbb{N}}$ đồng phôi với $C$. Để có tính compact, dùng @thm:cpt-countable-product.
:::

::: exercise exr:indd-erdos-square {level=3}
Cho $E$ là không gian Erdős. Chỉ ra rằng $(x, y) \mapsto (x_1, y_1, x_2, y_2, \dots)$ là một phép đồng phôi từ $E \times E$ lên $E$. Suy ra rằng $\operatorname{ind} (E \times E) = 1$. Vậy chiều của một tích có thể nhỏ hơn tổng các chiều của các nhân tử của nó.
:::

::: exercise exr:indd-fan-vertex {level=3}
Cho $F$ là quạt Cantor với đỉnh $v$ (@ex:indd-fan).

1. Chỉ ra rằng $F$ liên thông.
2. Chỉ ra rằng $\operatorname{ind} F = 1$. Tại $v$, dùng các tập $\{ (x, y) \in F : y > 1 - s \}$.
3. Chỉ ra rằng mỗi tập mở $U$ của $F$ với $v \in U$ và $\operatorname{diam} U < \frac12$ có biên không đếm được.
:::

::: exercise exr:indd-compact-zero {level=4 source=hurewicz1941}
Cho $X$ là một không gian mêtric compact. Chỉ ra rằng $\operatorname{ind} X \le 0$ khi và chỉ khi $X$ hoàn toàn không liên thông [@hurewicz1941, Chapter II, §4, Proposition A]. Với một điểm $p$, trước hết hãy chỉ ra rằng giao $Q$ của mọi tập vừa mở vừa đóng chứa $p$ là liên thông. Sau đó cho $B$ là một tập đóng với $p \notin B$, và giả sử rằng với mỗi $q \in B$ có một tập vừa mở vừa đóng chứa $q$ và không chứa $p$. Chỉ ra rằng có một tập vừa mở vừa đóng chứa $B$ và không chứa $p$.
:::

::: exercise exr:indd-lean-discrete {level=2 lean=true}
Một không gian rời rạc có một cơ sở gồm các tập vừa mở vừa đóng, đó là các tập một điểm. Hãy chứng minh trong Lean rằng nó là một `ZeroDimensionalSpace` theo nghĩa của Mathlib, một định nghĩa cũng cho phép không gian rỗng.

```lean
import Mathlib

example (X : Type*) [TopologicalSpace X] [DiscreteTopology X] :
    ZeroDimensionalSpace X := by
  sorry
```
:::

## Cùng trao đổi

- Mặt phẳng $\mathbb{R}^2$ là hợp của ba mảnh 0 chiều. Hãy giải thích cho một người bạn vì sao một hợp của hai tập 0 chiều có thể có chiều $1$, bằng $\mathbb{Q}$ và tập các số vô tỉ.
- *Dạy lại cho người khác.* Vẽ bốn tầng đầu của cây nhị phân lên bảng, và cho cả lớp tìm tập trụ $[0110]$ cùng ảnh của nó trong $C \times C$ qua ánh xạ chữ số xen kẽ.

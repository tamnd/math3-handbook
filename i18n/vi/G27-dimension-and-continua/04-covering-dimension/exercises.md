---
title: "Bài tập"
source: content/G27-dimension-and-continua/04-covering-dimension/exercises.md
source_hash: "b39be9ee"
translator: agent
reviewed_by: ""
---

::: exercise exr:covd-finite {level=1}
Cho $X$ là một không gian $T_1$ hữu hạn khác rỗng. Chỉ ra rằng $\dim X = 0$. Sau đó cho $S = \{ 0, 1 \}$ với các tập mở $\varnothing$, $\{ 1 \}$ và $S$, tức là không gian Sierpiński. Chỉ ra rằng mỗi phủ mở của $S$ có một phủ mịn hơn mở có cấp $0$, mặc dù $S$ liên thông. Điều kiện nào của @def:covd-dim mà $S$ không thỏa mãn?
:::

::: exercise exr:covd-discrete {level=1}
Chỉ ra rằng mỗi không gian rời rạc khác rỗng có chiều $0$. Sau đó chỉ ra rằng một không gian Hausdorff compact khác rỗng có một cơ sở gồm các tập vừa mở vừa đóng thì có chiều $0$.
:::

::: exercise exr:covd-circle {level=1}
Cho $S^1 = \{ (u, v) \in \mathbb{R}^2 : u^2 + v^2 = 1 \}$. Chỉ ra rằng $\dim S^1 = 1$. Hãy dùng hai nửa đường tròn đóng.
:::

::: exercise exr:covd-invariance {level=1}
Cho $h \colon X \to Y$ là một phép đồng phôi giữa các không gian chuẩn tắc. Chỉ ra rằng $\dim X = \dim Y$. Sau đó cho $\mathbb{R}_d$ là tập $\mathbb{R}$ với tôpô rời rạc. Chỉ ra rằng ánh xạ đồng nhất $\mathbb{R}_d \to \mathbb{R}$ là một song ánh liên tục, và so sánh chiều của hai không gian.
:::

::: exercise exr:covd-rationals {level=2}
Chỉ ra rằng $\dim \mathbb{Q} = 0$ và $\dim (\mathbb{R} \setminus \mathbb{Q}) = 0$, với các tôpô cảm sinh từ $\mathbb{R}$. Với một điểm $z$, hãy chọn một khoảng quanh $z$ có các đầu mút nằm ngoài không gian con.
:::

::: exercise exr:covd-finite-union {level=2}
Cho $X$ là một không gian chuẩn tắc và $X = F_1 \cup \dots \cup F_r$ với mỗi $F_j$ đóng. Chỉ ra rằng $\dim X = \max_j \dim F_j$. Chỉ ra bằng một ví dụ rằng đẳng thức sai khi các tập $F_j$ không đóng.
:::

::: exercise exr:covd-zero-dim {level=2}
Cho $X$ là một không gian chuẩn tắc khác rỗng. Chỉ ra rằng $\dim X = 0$ khi và chỉ khi với mỗi cặp tập đóng rời nhau $A$ và $B$, có một tập vừa mở vừa đóng $C$ với $A \subseteq C$ và $C \cap B = \varnothing$.
:::

::: exercise exr:covd-graph {level=2}
Cho $K$ là một phức đơn hình mà mỗi đơn hình của nó có không quá hai đỉnh, có ít nhất một cạnh, và trong đó mỗi đỉnh nằm trên hữu hạn cạnh. Trang bị cho $\lvert K \rvert$ tôpô mêtric của @def:pcpt-space. Chỉ ra rằng các đơn hình đóng tạo thành một phủ đóng hữu hạn địa phương của $\lvert K \rvert$, và rằng $\dim \lvert K \rvert = 1$.
:::

::: exercise exr:covd-open-stars {level=2}
Cho $K$ là một phức đơn hình hữu hạn.

1. Chỉ ra rằng cấp của phủ của $\lvert K \rvert$ bởi các sao mở $\operatorname{St} v$ của các đỉnh nhỏ hơn một đơn vị so với số đỉnh lớn nhất của một đơn hình.
2. Cho $\mathcal{U}$ là một phủ mở hữu hạn của một không gian chuẩn tắc $X$ bởi các tập khác rỗng, có cấp $n$, và cho $\varphi \colon X \to \lvert N(\mathcal{U}) \rvert$ là một ánh xạ chính tắc. Chỉ ra rằng các tập $\varphi^{-1}(\operatorname{St} s)$ tạo thành một phủ mịn hơn mở của $\mathcal{U}$ có cấp không quá $n$.
:::

::: exercise exr:covd-open-union {level=2}
Cho $X$ là một không gian chuẩn tắc và $X = G_1 \cup \dots \cup G_r$ với mỗi $G_j$ mở. Giả sử mỗi $G_j$ chuẩn tắc như một không gian con và $\dim G_j \le n$. Chỉ ra rằng $\dim X \le n$. Hãy bắt đầu bằng một phủ co đóng của phủ $(G_j)$.
:::

::: exercise exr:covd-grid-compute {level=2 compute=true}
Gói examples/G27/covers dựng các phủ của khối lập phương $[0, m]^n$. `Grid(n, m)` là phủ bởi các khối lập phương mở $\prod_i (k_i - 1, k_i + 1)$ với $k \in \{ 0, \dots, m \}^n$, lấy giao với $[0, m]^n$. `Bricks(n, m)` là một phủ bởi các viên gạch đóng xếp thành các lớp được dịch đi, như trong Mục 4.1. Dùng `Order` để tìm cấp của cả hai phủ với $n = 1, 2, 3, 4$ và $m = 3$. Hãy giải thích cấp của phủ lưới bằng tay, và giải thích cấp của phủ gạch với $n = 2$.
:::

::: exercise exr:covd-epsilon-compacta {level=2}
Cho $X$ là một compactum và $n \ge 0$. Giả sử với mỗi $\varepsilon > 0$ có một ε-ánh xạ từ $X$ vào một compactum $Y_\varepsilon$ với $\dim Y_\varepsilon \le n$. Chỉ ra rằng $\dim X \le n$.
:::

::: exercise exr:covd-product-polyhedra {level=3}
Cho $K$ và $L$ là các phức đơn hình hữu hạn sao cho mỗi đơn hình của $K$ có không quá $n + 1$ đỉnh và mỗi đơn hình của $L$ có không quá $m + 1$ đỉnh.

1. Chỉ ra rằng $\dim (\lvert K \rvert \times \lvert L \rvert) \le n + m$.
2. Cho $X$ và $Y$ là các compactum, và cho $f \colon X \to \lvert K \rvert$ và $g \colon Y \to \lvert L \rvert$ là các ε-ánh xạ. Trang bị cho $X \times Y$ khoảng cách $\max(d_X, d_Y)$. Chỉ ra rằng $f \times g$ là một ε-ánh xạ.
3. Suy ra @prop:covd-product cho các compactum từ phần 1, @thm:covd-epsilon-maps và @exr:covd-epsilon-compacta. Phần 1 vẫn còn cần kết quả nào của chương này?
:::

::: exercise exr:covd-sorgenfrey {level=3}
Cho $\mathbb{R}_{\ell}$ là đường thẳng Sorgenfrey, với cơ sở gồm các khoảng $[a, b)$.

1. Chỉ ra từ @def:covd-dim rằng $\dim \mathbb{R}_{\ell} = 0$. Hãy dùng việc $\mathbb{R}_{\ell}$ là một không gian Lindelöf (@prop:sax-sorgenfrey) và mỗi khoảng $[a, b)$ vừa mở vừa đóng.
2. Cho $Z \subseteq \mathbb{R}_{\ell}$ khác rỗng. Chỉ ra rằng mỗi phủ của $Z$ bởi các tập $[x, b_x) \cap Z$, một tập cho mỗi $x \in Z$, có một phủ con đếm được. Suy ra $Z$ chuẩn tắc và $\dim Z = 0$.
:::

::: exercise exr:covd-ostrand {level=4 source=engelking1978}
Cho $X$ là một không gian chuẩn tắc và $n \ge 0$. Chỉ ra rằng $\dim X \le n$ khi và chỉ khi với mỗi phủ mở hữu hạn $(U_1, \dots, U_k)$, có $n + 1$ họ tập mở $(V_{i, s})_{s = 1, \dots, k}$, $i = 1, \dots, n + 1$, có ba tính chất. Mỗi họ gồm các tập đôi một rời nhau, $V_{i, s} \subseteq U_s$, và tất cả các tập $V_{i, s}$ cùng nhau phủ $X$. Đây là định lý Ostrand (@rem:covd-ostrand) cho các phủ hữu hạn. Hãy bắt đầu từ một phân hoạch đơn vị $(\varphi_t)$ phụ thuộc một phủ mịn hơn có cấp không quá $n$, và so sánh các giá trị $\varphi_t(x)$.
:::

::: exercise exr:covd-order-lean {level=2 lean=true}
Chứng minh trong Lean phát biểu của @def:covd-order cho một tập chỉ số hữu hạn: mỗi điểm nằm trong không quá $n + 1$ phần tử khi và chỉ khi mỗi $n + 2$ phần tử có giao rỗng.

```lean
import Mathlib

open Classical in
theorem covd_order_iff {ι X : Type*} [Fintype ι] (U : ι → Set X) (n : ℕ) :
    (∀ x, (Finset.univ.filter (fun i => x ∈ U i)).card ≤ n + 1) ↔
      ∀ s : Finset ι, s.card = n + 2 → (⋂ i ∈ s, U i) = ∅ := by
  sorry
```

Với một hướng của phép tương đương, hãy so sánh các lực lượng bằng `Finset.card_le_card`. Với hướng kia, hãy lấy một tập con có số phần tử phù hợp bằng `Finset.exists_subset_card_eq`.
:::

## Cùng trao đổi

- Định nghĩa của $\dim$ đòi hỏi các phủ mịn hơn của mọi phủ mở hữu hạn, chứ không đòi hỏi một phủ tốt. Hãy giải thích cho một người bạn vì sao một phủ có cấp $0$ không nói lên điều gì, bằng phủ $\{ X \}$.
- Chứng minh của @thm:covd-spheres đẩy một ánh xạ ra khỏi một điểm. Chứng minh dùng ở đâu việc các không gian con afin có chiều không quá $n$, và điều gì hỏng với một ánh xạ lên một đĩa?
- Tích của hai phủ có cấp $1$ có cấp $3$ (@fig:covd-product). Vì sao chứng minh của @prop:covd-product vẫn cho $2$?
- *Dạy lại cho người khác.* Vẽ lên bảng một bức tường gạch tô ba màu, sao cho các viên gạch cùng màu không chạm nhau. Hãy giải thích các màu chứng minh định lý Ostrand cho phủ này như thế nào.
- Dự án: Mở rộng examples/G27/covers cho các phủ gạch của mặt xuyến $(\mathbb{R} / m \mathbb{Z})^2$, và tìm xem với những $m$ nào thì các hàng được dịch đi khép lại được.

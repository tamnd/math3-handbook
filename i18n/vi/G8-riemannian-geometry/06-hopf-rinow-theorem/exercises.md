---
title: "Bài tập"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/exercises.md
source_hash: "f6b0e24d"
translator: agent
reviewed_by: ""
---

::: exercise exr:hori-ball {level=1}
Cho $B$ là hình cầu đơn vị mở của $\mathbb{R}^n$ với mêtric của $\mathbb{R}^n$. Không gian $B$ có đầy đủ không? Với mỗi điều kiện (b), (c) và (d) của @thm:hori-hopf-rinow, cho một ví dụ cho thấy nó không đúng.
:::

::: exercise exr:hori-closed-subset {level=1}
Cho $N \subset \mathbb{R}^2$ là đồ thị của $y = \sin(1/x)$, $x > 0$, với mêtric cảm sinh. Chứng minh rằng $N$ đầy đủ, và nó không đóng trong $\mathbb{R}^2$.
:::

::: exercise exr:hori-lattice {level=1}
Cho $\Lambda \subset \mathbb{R}^2$ là dàn của các vectơ $(1, 0)$ và $(\frac12, 1)$. Tìm độ dài của các vòng kín ngắn nhất của $\mathbb{R}^2/\Lambda$ trong các lớp của hai vectơ này và của tổng của chúng. Độ dài nhỏ nhất của một vòng kín không nằm trong lớp tầm thường là bao nhiêu?
:::

::: exercise exr:hori-two-planes {level=1}
Tìm vô số mêtric đầy đủ trên $\mathbb{R}^2$ sao cho không có hai mêtric nào trong số đó đẳng cự với nhau.
:::

::: exercise exr:hori-bounded-distance {level=2}
Chứng minh rằng một đa tạp liên thông đầy đủ là compact khi và chỉ khi khoảng cách của nó bị chặn.
:::

::: exercise exr:hori-divergent {level=2}
Chứng minh @prop:hori-divergent.
:::

::: exercise exr:hori-product {level=2}
Chứng minh rằng tích của hai đa tạp Riemann khác rỗng là đầy đủ khi và chỉ khi cả hai nhân tử đều đầy đủ.
:::

::: exercise exr:hori-larger {level=2}
Cho $g$ và $g'$ là các mêtric trên $M$ với $g(v, v) \ge g'(v, v)$ với mọi $v \in TM$. Chứng minh: nếu $g'$ đầy đủ, thì $g$ đầy đủ.
:::

::: exercise exr:hori-killing {level=2}
Cho $X$ là một trường Killing trên một đa tạp đầy đủ $M$. Chứng minh rằng $|X|$ không đổi dọc theo mỗi đường cong tích phân, và dòng của $X$ xác định với mọi thời gian.
:::

::: exercise exr:hori-isotropic {level=3}
Cho $M$ là một đa tạp Riemann đẳng hướng liên thông (@def:rmet-homogeneous). Chứng minh rằng $M$ đầy đủ, rồi chứng minh rằng nó thuần nhất. (Một phép đẳng cự có thể đảo chiều một đường trắc địa tại một điểm của nó.)
:::

::: exercise exr:hori-no-conjugate {level=3}
Cho $M$ đầy đủ và đơn liên. Cho $p \in M$ là một điểm không có điểm liên hợp nào dọc theo bất kỳ đường trắc địa nào từ $p$ (@def:jac-conjugate). Chứng minh rằng $\exp_p \colon T_pM \to M$ là một vi phôi, và mỗi đường trắc địa có tốc độ đơn vị từ $p$ là một tia. (Dùng @thm:jac-conjugate-critical và mêtric $\exp_p^* g$ trên $T_pM$.)
:::

::: exercise exr:hori-line {level=3}
Cho $M$ đầy đủ và liên thông, và cho $K \subset M$ compact. Giả sử $M \setminus K$ có hai thành phần khác nhau $U$ và $V$ không bị chặn. Chứng minh rằng $M$ chứa một đường thẳng trắc địa.
:::

::: exercise exr:hori-deck {level=3}
Cho $M$ là một đa tạp Riemann liên thông compact và $\pi \colon \tilde{M} \to M$ là phủ phổ dụng của nó, với mêtric làm cho $\pi$ là một phép đẳng cự địa phương. Cho $\tau \ne 1$ là một phép biến đổi phủ.

1. Chứng minh rằng hàm $z \mapsto d(z, \tau(z))$ trên $\tilde{M}$ có một giá trị nhỏ nhất $\ell$, và $\ell > 0$.
2. Cho $z$ là một điểm mà tại đó giá trị là $\ell$, và cho $\gamma$ là một đường trắc địa ngắn nhất có tốc độ đơn vị với $\gamma(0) = z$ và $\gamma(\ell) = \tau(z)$. Chứng minh rằng $\tau(\gamma(t)) = \gamma(t + \ell)$ với mọi $t$.
:::

::: exercise exr:hori-unit-balls {level=3}
Có đa tạp Riemann liên thông nào không đầy đủ mà trong đó mỗi hình cầu đóng bán kính $1$ đều compact không?
:::

::: exercise exr:hori-every-metric {level=4 source=nomizuozeki1961}
(Nomizu và Ozeki [@nomizuozeki1961].) Cho $M$ là một đa tạp liên thông. Chứng minh rằng các điều sau tương đương với nhau: (i) $M$ compact; (ii) mỗi mêtric Riemann trên $M$ đều đầy đủ; (iii) mỗi mêtric Riemann trên $M$ đều có khoảng cách bị chặn.
:::

::: exercise exr:hori-ambrose {level=4 source=ambrose1956}
1. Cho $D \subset \mathbb{R}^2$ là đĩa mở bán kính $1$ quanh $0$, và cho $F \colon D \to \mathbb{R}^2/\mathbb{Z}^2$ là phép chiếu. Chứng minh rằng $F$ là một phép đẳng cự địa phương và là toàn ánh. Có bao nhiêu điểm nằm trên ảnh của $(0, 0)$ và trên ảnh của $(\frac12, \frac12)$? Ánh xạ $F$ có phải là một ánh xạ phủ không?
2. Cho $M$ đầy đủ và khác rỗng, $N$ liên thông, và $\dim M = \dim N$. Cho $F \colon M \to N$ là một ánh xạ trơn với $|dF v| \ge |v|$ với mọi $v \in TM$. Chứng minh rằng $N$ đầy đủ và $F$ là một ánh xạ phủ lên $N$.
:::

::: exercise exr:hori-bump {level=2 compute=true}
Lấy mặt xuyến có một chỗ nhô lên của @ex:hori-bump. Trong gói chương trình, mêtric của nó là `Bump(0.5)`.

1. Tính các vòng kín ngắn nhất của các lớp $(1, 0)$, $(0, 1)$ và $(1, 1)$ bằng `Shortest`, với $m = 6$ vòng kín xuất phát và $n = 12$ điểm.
2. Theo các tính đối xứng của $g$, những lớp nào khác có cùng độ dài ngắn nhất với lớp $(1, 1)$?
3. Không dùng chương trình, chứng minh rằng với một chỗ nhô lên có độ cao $H$ bất kỳ, độ dài ngắn nhất của lớp $(1, 1)$ không quá $2$.
:::

::: exercise exr:hori-lean {level=2 lean=true}
Cho $X$ là một không gian mêtric mà trong đó mỗi hình cầu đóng đều compact. Chứng minh trong Lean rằng mỗi tập đóng và bị chặn là compact, và $X$ đầy đủ.

```lean
example {X : Type*} [MetricSpace X]
    (h : ∀ (x : X) (r : ℝ), IsCompact (Metric.closedBall x r)) :
    (∀ s : Set X, IsClosed s → Bornology.IsBounded s → IsCompact s) ∧ CompleteSpace X := by
  sorry
```
:::

---
title: Bài tập
source: content/C4-optimization/01-convex-sets/exercises.md
source_hash: "d1292679"
translator: agent
reviewed_by: ""
---

::: exercise exr:cvxs-hyperbola-region {level=1}
Cho $C = \{ (x, y) \in \mathbb{R}^2 : xy \ge 1 , \ x > 0 \}$.

1. Chứng minh rằng $C = \{ (x, y) : x > 0 , \ y \ge 1/x \}$, và $y > 0$ tại mỗi điểm của $C$.
2. Chứng minh rằng $C$ lồi. Dùng việc $t \mapsto 1/t$ lồi trên $(0, \infty)$, hoặc chứng minh trực tiếp rằng $(1 - t)(x_1, y_1) + t (x_2, y_2)$ thỏa mãn $xy \ge 1$.
3. Tập $\{ (x, y) : xy \ge 1 \}$ có lồi không?
:::

::: exercise exr:cvxs-project-disc {level=1}
1. Tìm hình chiếu của $(3, 4)$ lên hình tròn đơn vị và khoảng cách từ nó đến hình tròn.
2. Tìm hình chiếu của $(3, 4)$ lên hình vuông $[-1, 1]^2$, và kiểm tra tiêu chuẩn @eq:cvxs-obtuse tại góc $(-1, -1)$.
3. Hình tròn nằm trong hình vuông. Phép chiếu lên hình tròn có phải là phép chiếu lên hình vuông rồi đến phép chiếu lên hình tròn không? Thử với điểm $(3, 0.5)$.
:::

::: exercise exr:cvxs-simplex-example {level=2}
1. Dùng @prop:cvxs-simplex-projection để tìm hình chiếu của $y = (0.5, 1.5, -1)$ lên $\Delta_3$. Chỉ ra danh sách đã sắp xếp và giá trị của $\tau$.
2. Kiểm tra đáp án bằng tiêu chuẩn của @thm:cvxs-projection: chứng minh rằng $\langle y - p, z - p \rangle \le 0$ với mỗi đỉnh $z = e_i$ của $\Delta_3$, và giải thích vì sao như vậy là đủ.
:::

::: exercise exr:cvxs-hull-five {level=2}
Cho $X$ là năm điểm $(\pm 1, \pm 1)$ và $(0, 2)$.

1. Vẽ $\operatorname{conv} X$ và tìm các điểm cực biên của nó. Viết nó thành tập nghiệm của năm bất đẳng thức tuyến tính.
2. Viết điểm $(0, 1.5)$ thành một tổ hợp lồi của ba điểm của $X$, như @thm:cvxs-caratheodory hứa hẹn.
3. Thêm điểm $(0, 3)$ vào $X$. Bây giờ bao có bao nhiêu điểm cực biên?
:::

::: exercise exr:cvxs-dual-wedge {level=2}
Với $c > 0$ đặt $K_c = \{ (x, y) \in \mathbb{R}^2 : |y| \le c x \}$.

1. Chứng minh rằng $K_c$ là nón sinh bởi $(1, c)$ và $(1, -c)$.
2. Tìm nón đối ngẫu $K_c^*$ bằng @eq:cvxs-dual-finite, và chứng minh rằng $K_c^* = K_{1/c}$.
3. Với $c$ nào thì $K_c$ tự đối ngẫu? Vẽ $K_2$ và $K_2^*$.
:::

::: exercise exr:cvxs-psd-not-polyhedral {level=2}
Đồng nhất ma trận đối xứng $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$ với điểm $(a, b, c) \in \mathbb{R}^3$.

1. Chứng minh rằng ma trận nửa xác định dương khi và chỉ khi $a \ge 0$, $c \ge 0$ và $ac \ge b^2$, và tập $\mathbb{S}^2_+$ các điểm này là một nón lồi đóng.
2. Chứng minh rằng lát cắt của $\mathbb{S}^2_+$ bởi mặt phẳng $a + c = 2$ là tập các điểm $(1 + u, b, 1 - u)$ với $u^2 + b^2 \le 1$, ảnh của một hình tròn qua một ánh xạ afin đơn ánh.
3. Một nón đa diện $\{ z : Gz \le 0 \}$ cắt mặt phẳng theo một tập đa diện. Dùng @prop:cvxs-extreme-active để chứng minh rằng $\mathbb{S}^2_+$ không phải là một nón đa diện.
:::

::: exercise exr:cvxs-caratheodory-boundary {level=3}
Cho $X \subseteq \mathbb{R}^n$.

1. Giả sử $X$ nằm trong một tập afin số chiều $d$. Chứng minh rằng mỗi điểm của $\operatorname{conv} X$ là một tổ hợp lồi của nhiều nhất $d + 1$ điểm của $X$. Làm theo chứng minh của @thm:cvxs-caratheodory.
2. Cho $x \in \operatorname{conv} X$ là một điểm không thuộc phần trong của $\operatorname{conv} X$. Chứng minh rằng $x$ là một tổ hợp lồi của nhiều nhất $n$ điểm của $X$. Dùng @thm:cvxs-supporting để tìm một siêu phẳng $H$ đi qua $x$, chứng minh rằng mọi điểm của $X$ có trọng số dương trong một tổ hợp cho $x$ đều nằm trong $H$, và áp dụng phần 1.
3. Chỉ ra bằng một ví dụ trong $\mathbb{R}^2$ rằng một điểm trong phần trong có thể cần $n + 1 = 3$ điểm.
:::

::: exercise exr:cvxs-farkas-inequality-form {level=3}
Chứng minh dạng sau của @thm:cvxs-farkas trực tiếp từ định lý tách: với một ma trận $A$ cỡ $m \times k$ và $b \in \mathbb{R}^m$, đúng một trong hai hệ

1. $Ax \le b$, $x \ge 0$,
2. $y \ge 0$, $A^{\mathsf T} y \ge 0$, $b^{\mathsf T} y < 0$,

có nghiệm. Dùng tập $\{ Ax + s : x \ge 0 , \ s \ge 0 \}$, nón sinh bởi các cột của $A$ và của $I$, cùng @prop:cvxs-cone-closed và @thm:cvxs-separation.
:::

::: exercise exr:cvxs-farkas-1902 {level=4 source=farkas1902}
Đọc bài báo năm 1902 của Farkas về lý thuyết các bất đẳng thức đơn. Farkas phát biểu bổ đề ở dạng "nếu mỗi nghiệm của $a_i^{\mathsf T} x \ge 0$, $i = 1, \dots, m$, thỏa mãn $c^{\mathsf T} x \ge 0$, thì $c = \sum_i \lambda_i a_i$ với $\lambda_i \ge 0$".

1. Chứng minh rằng dạng này tương đương với @thm:cvxs-farkas.
2. Phác thảo chứng minh của Farkas, và cho biết nó dùng giới hạn hay chỉ dùng đại số của một trường được sắp. So sánh nó với chứng minh của @sec:cvxs-farkas.
:::

::: exercise exr:cvxs-vertices-compute {level=2 compute=true}
Cho $P$ là hình lập phương $[0, 1]^3$ bị cắt bởi bất đẳng thức $x + y + z \le 2$.

1. Dùng `Vertices` của gói `examples/C4/convex` để liệt kê các đỉnh của $P$, và in các ràng buộc tích cực tại mỗi đỉnh.
2. Đếm các bộ ba hàng cho một đỉnh: các hàng độc lập tuyến tính và nghiệm khả thi. Vì sao số này lớn hơn số đỉnh?
3. Kiểm tra danh sách với bao. Với mỗi bất đẳng thức trong 7 bất đẳng thức, đếm các đỉnh mà tại đó nó tích cực, và kiểm tra rằng mỗi bất đẳng thức cho một mặt, với ít nhất 3 đỉnh không thẳng hàng. Tính số cạnh $E$ từ các số đếm này, và kiểm tra công thức Euler $V - E + F = 2$.
:::

::: exercise exr:cvxs-farkas-compute {level=2 compute=true}
Cho
$$ A = \begin{bmatrix} 1 & -1 & 0 & 2 \\ 2 & 1 & -1 & 0 \\ 0 & 1 & 1 & -1 \end{bmatrix} , \qquad b = \begin{bmatrix} 0 \\ -1 \\ 0 \end{bmatrix} . $$

1. Dùng `NNLS` của gói `examples/C4/convex` để chiếu $b$ lên nón sinh bởi các cột của $A$. In $x$, hình chiếu $p = Ax$ và khoảng cách $\lVert b - p \rVert$.
2. Dùng `Farkas` để tìm bằng chứng $y$, và kiểm tra bằng tay rằng $A^{\mathsf T} y \ge 0$ và $b^{\mathsf T} y < 0$. Viết $y$ bằng phân số chính xác.
3. Những cột nào được dùng trong $p$, và với những cột nào thì $(A^{\mathsf T} y)_j = 0$? Giải thích đáp án bằng các điều kiện của @eq:cvxs-nnls.
:::

::: exercise exr:cvxs-lean-inter {level=2 lean=true}
Mathlib viết `Convex ℝ s` cho một tập lồi `s` trong một không gian vectơ thực, và `Convex.inter` nói rằng giao của hai tập lồi là lồi. Dùng nó, cùng các sự kiện `convex_halfSpace_ge` và `convex_halfSpace_le` về nửa không gian, để chứng minh rằng tam giác $x \ge 0$, $y \ge 0$, $x + y \le 1$ là lồi. Trước hết viết tam giác thành giao của ba nửa mặt phẳng.

```lean
import Mathlib

theorem triangle_eq :
    {p : ℝ × ℝ | 0 ≤ p.1 ∧ 0 ≤ p.2 ∧ p.1 + p.2 ≤ 1} =
      {p : ℝ × ℝ | 0 ≤ p.1} ∩ {p : ℝ × ℝ | 0 ≤ p.2} ∩ {p : ℝ × ℝ | p.1 + p.2 ≤ 1} := by
  sorry

theorem convex_triangle :
    Convex ℝ {p : ℝ × ℝ | 0 ≤ p.1 ∧ 0 ≤ p.2 ∧ p.1 + p.2 ≤ 1} := by
  sorry
```
:::

::: lean exr:cvxs-lean-inter
:::

## Cùng trao đổi

- Một người bạn nói: "Một tập là lồi khi nó không có lỗ thủng." Tìm một tập không có lỗ thủng nhưng không lồi. Sau đó tìm một tập lồi trong mặt phẳng mà bạn sẽ mô tả là không có góc. Mỗi ví dụ kiểm tra phần nào của định nghĩa?
- @thm:cvxs-separation cần tập là đóng. Thảo luận xem điều gì hỏng với nửa mặt phẳng mở $y > 0$ và điểm $(0, 0)$, và với tập $\{ (x, y) : y > 0 \} \cup \{ (0, 0) \}$ và điểm $(1, 0)$.
- Bằng chứng của bổ đề Farkas có thể kiểm tra bằng vài phép nhân, trong khi tìm ra nó có thể khó. So sánh điều này với các nhân tử $(1, 1, 0)$ của bài toán khẩu phần ở đầu chương, và với những chỗ khác mà kiểm tra một đáp án dễ hơn tìm ra nó.

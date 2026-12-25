---
title: "Bài tập"
source: content/C4-optimization/05-linear-programming/exercises.md
source_hash: "62bdaf80"
translator: agent
reviewed_by: ""
---

::: exercise exr:lpsx-standard-form {level=1}
Viết ở dạng chuẩn @eq:lpsx-standard bài toán "cực đại hóa $2x_1 - x_2 + x_3$ với ràng buộc $x_1 + x_2 \ge 1$, $x_1 - x_3 \le 4$, $x_2 + x_3 = 3$, $x_1 \ge 0$, $x_3 \ge 0$, $x_2$ tự do". Cho $A$, $b$ và $c$, và nói biến nào là biến bù, biến thặng dư hay biến tách.
:::

::: exercise exr:lpsx-basic-solutions {level=1}
Với bài toán khẩu phần @eq:lpsx-diet-standard, tính các nghiệm cơ sở của sáu cơ sở không chấp nhận được. Mỗi nghiệm là một điểm nơi hai trong năm đường thẳng $x_1 = 0$, $x_2 = 0$ và $s_i = 0$ của @fig:lpsx-opening cắt nhau. Gọi tên hai đường thẳng đó, và nói điểm đó không đáp ứng những nhu cầu nào.
:::

::: exercise exr:lpsx-dual-max {level=1}
Viết bài toán đối ngẫu của "cực đại hóa $x_1 + x_2$ với ràng buộc $x_1 + 2x_2 \le 4$, $3x_1 + x_2 \le 6$, $x \ge 0$" bằng bảng của @sec:lpsx-duality. Giải bài toán gốc bằng hình vẽ, tìm nghiệm đối ngẫu bằng điều kiện bù, và kiểm tra rằng hai giá trị bằng nhau.
:::

::: exercise exr:lpsx-transport-small {level=2}
Hai nhà máy với lượng cung $10$ và $15$ phục vụ hai thị trường với nhu cầu $12$ và $13$, với chi phí đơn vị $c_{11} = 2$, $c_{12} = 4$, $c_{21} = 3$ và $c_{22} = 1$. Chứng tỏ rằng các phương án chấp nhận được tạo thành một đoạn thẳng với một tham số, và tìm phương án rẻ nhất. Sau đó tìm các giá $w$ và $v$ chứng minh tính tối ưu của nó theo @prop:lpsx-transport-dual.
:::

::: exercise exr:lpsx-phase-one-example {level=2}
Giải "cực tiểu hóa $x_1 + 2x_2 + x_3$ với ràng buộc $x_1 + x_2 + x_3 = 4$, $x_1 - x_2 + 2x_3 = 1$, $x \ge 0$" bằng phương pháp hai pha với quy tắc Dantzig. Cho các điểm và các giá trị của pha một, và điểm tối ưu của pha hai.
:::

::: exercise exr:lpsx-rps {level=2}
Trong một biến thể của oẳn tù tì, búa thắng kéo được $2$ thay vì $1$. Viết ma trận $P$, và chứng tỏ rằng giá trị vẫn là $0$. Tìm chiến lược tối ưu của người chơi hàng, và kiểm tra nó bằng @eq:lpsx-minimax.
:::

::: exercise exr:lpsx-complementary-check {level=2}
Với "cực tiểu hóa $5x_1 + 4x_2 + 6x_3$ với ràng buộc $x_1 + x_2 + 2x_3 \ge 4$, $2x_1 + x_2 + x_3 \ge 5$, $x \ge 0$", có người khẳng định rằng $x = (2, 0, 1)$ là tối ưu. Dùng điều kiện bù để tìm nghiệm đối ngẫu $y$ duy nhất có thể, kiểm tra rằng nó chấp nhận được đối với bài toán đối ngẫu, và kết luận.
:::

::: exercise exr:lpsx-beale-pivots {level=2}
Thực hiện ba phép xoay đầu tiên theo quy tắc Dantzig trên ví dụ của Beale @eq:lpsx-beale. Cho hàng các chi phí rút gọn sau mỗi phép xoay, và kiểm tra rằng điểm vẫn ở $(0, 0, 1, 0, 0, 0, 0)$. Ở cơ sở thứ tư, quy tắc Dantzig và quy tắc Bland đưa những biến nào vào cơ sở?
:::

::: exercise exr:lpsx-unique-dual {level=2}
Cho $B$ là một cơ sở tối ưu của @eq:lpsx-standard mà nghiệm cơ sở chấp nhận được của nó không suy biến. Chứng tỏ rằng $y = A_B^{-\mathsf T} c_B$ là nghiệm tối ưu duy nhất của bài toán đối ngẫu. Cho một ví dụ với một cơ sở tối ưu suy biến và hai nghiệm đối ngẫu.
:::

::: exercise exr:lpsx-dominance {level=2}
Trong một trò chơi ma trận, cột $k$ trội hơn cột $j$ nếu $P_{ik} \ge P_{ij}$ với mọi $i$. Chứng tỏ rằng người chơi cột có thể xóa cột $k$ mà không làm thay đổi giá trị của trò chơi. Dùng điều này để giải trò chơi với các hàng $(1, 3, 0)$ và $(0, 2, 2)$.
:::

::: exercise exr:lpsx-support {level=3}
Bài tập này chứng minh phần 2 của @thm:lpsx-fundamental mà không dùng định lý Minkowski-Weyl. Cho $x \in P$, và giả sử các cột $A_j$ với $x_j > 0$ phụ thuộc tuyến tính.

1. Chứng tỏ rằng có $z \ne 0$ với $Az = 0$ và $z_j = 0$ mỗi khi $x_j = 0$.
2. Giả sử $\langle c, z \rangle \ne 0$. Chứng tỏ rằng $x + tz$ có chi phí thấp hơn $x$ với $t$ nhỏ có một dấu thích hợp. Kết luận rằng $p^* = -\infty$, hoặc có một điểm của $P$ với ít thành phần dương hơn và chi phí thấp hơn.
3. Giả sử $\langle c, z \rangle = 0$. Tìm một điểm của $P$ có cùng chi phí và ít thành phần dương hơn.
4. Suy ra rằng nếu $p^*$ hữu hạn, thì với mọi $x \in P$ có một nghiệm cơ sở chấp nhận được $x'$ với $\langle c, x' \rangle \le \langle c, x \rangle$. Suy ra phần 2 của @thm:lpsx-fundamental.
:::

::: exercise exr:lpsx-farkas-from-duality {level=3}
Suy ra bổ đề Farkas (@thm:cvxs-farkas) từ @prop:lpsx-four-cases, áp dụng cho "cực tiểu hóa $\langle 0, x \rangle$ với ràng buộc $Ax = b$, $x \ge 0$". Giải thích vì sao điều này cho một chứng minh của bổ đề Farkas chỉ dùng phương pháp đơn hình, không dùng phép tách và không dùng giới hạn.
:::

::: exercise exr:lpsx-bland-reverse {level=3}
Thay đổi quy tắc Bland để chọn chỉ số lớn nhất ở cả hai chỗ. Biến vào cơ sở là biến có chỉ số lớn nhất trong các biến có $\bar c_s < 0$. Khi phép thử tỉ số có hòa, biến ra khỏi cơ sở là biến cơ sở có chỉ số lớn nhất. Chứng minh rằng phương pháp đơn hình với quy tắc này không bao giờ xoay vòng.
:::

::: exercise exr:lpsx-kantorovich {level=4 source=kantorovich1939}
Ví dụ đầu tiên của L. Kantorovich hỏi cách chia công việc của các máy giữa hai bộ phận của một sản phẩm. Máy $i$ làm được $a_i$ đơn vị bộ phận thứ nhất hoặc $b_i$ đơn vị bộ phận thứ hai trong một ngày. Nó dành phần $t_i$ của ngày cho bộ phận thứ nhất. Sản phẩm cần một đơn vị mỗi bộ phận, và nhà máy cực đại hóa số $z$ sản phẩm hoàn chỉnh.

1. Viết bài toán thành một bài toán quy hoạch tuyến tính theo $z$ và $t$, và viết bài toán đối ngẫu của nó. Chứng tỏ rằng bài toán đối ngẫu cực tiểu hóa $\sum_i \max(a_i \lambda, b_i \mu)$ trên $\lambda, \mu \ge 0$ với $\lambda + \mu = 1$.
2. Giải bài toán cho ba máy với $a = (4, 3, 1)$ và $b = (2, 3, 2)$. Chứng tỏ rằng các máy có tỉ số $a_i / b_i$ lớn làm bộ phận thứ nhất. Khi các tỉ số đôi một khác nhau, chứng tỏ rằng có nhiều nhất một máy chia thời gian trong ngày cho hai bộ phận.
3. Kantorovich gọi $\lambda$ và $\mu$ là các nhân tử giải. Tìm chúng cho ví dụ, và giải thích chúng như giá của hai bộ phận.
:::

::: exercise exr:lpsx-hitchcock {level=4 source=hitchcock1941}
F. Hitchcock phát biểu bài toán vận tải năm 1941 và đưa ra một phương pháp cho nó. Xét @eq:lpsx-transport với $p$ nhà máy và $q$ thị trường, và đồ thị của nó, đồ thị hai phía đầy đủ với một cạnh $ij$ cho mỗi tuyến đường.

1. Chứng tỏ rằng ma trận của các phương trình có hạng $p + q - 1$.
2. Bỏ đi một phương trình. Chứng tỏ rằng một tập $p + q - 1$ tuyến đường là một cơ sở khi và chỉ khi các cạnh của nó tạo thành một cây khung của đồ thị.
3. Suy ra rằng mọi nghiệm cơ sở là một vectơ nguyên khi lượng cung và nhu cầu là các số nguyên.
:::

::: exercise exr:lpsx-random-pivots {level=2 compute=true}
Giải các bài toán ngẫu nhiên "cực đại hóa $\langle c, x \rangle$ với ràng buộc $Ax \le b$, $x \ge 0$" với $m$ hàng và $m$ cột bằng phương pháp đơn hình trong số học hữu tỉ chính xác, với quy tắc Bland và với quy tắc Dantzig. Lấy các phần tử của $A$ từ $1$ đến $9$, của $b$ từ $10$ đến $99$ và của $c$ từ $1$ đến $9$. Với $m = 20$ đếm số phép xoay trên $20$ bài toán, và vẽ số trung bình theo $m$ với $m = 5, 10, \dots, 40$. So sánh với @fig:lpsx-pivots và với $\binom{2m}{m}$.
:::

::: exercise exr:lpsx-klee-minty-compute {level=2 compute=true}
Lập bài toán @eq:lpsx-klee-minty với $n = 3, \dots, 10$, và giải nó từ $x = 0$ với quy tắc Dantzig và với quy tắc Bland. Kiểm tra rằng quy tắc Dantzig cần $2^n - 1$ phép xoay, in các giá trị dọc theo đường đi với $n = 3$, và so sánh số phép xoay của quy tắc Bland với @fig:lpsx-klee-minty.
:::

::: exercise exr:lpsx-lean-weak {level=2 lean=true}
Đối ngẫu yếu cho bài toán quy hoạch tuyến tính, trong Lean. Ở đây `A.mulVec x` là $Ax$ và `u ⬝ᵥ v` là $\langle u, v \rangle$. Các bổ đề `dotProduct_comm`, `Matrix.dotProduct_mulVec`, `Matrix.mulVec_transpose` và `Finset.sum_le_sum` có ích. Chứng minh mệnh đề.

```lean
import Mathlib

theorem lp_weak_duality {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (b : Fin m → ℝ)
    (c x : Fin n → ℝ) (y : Fin m → ℝ) (hx : 0 ≤ x) (hAx : A.mulVec x = b)
    (hy : ∀ j, (A.transpose.mulVec y) j ≤ c j) :
    b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  sorry
```
:::

::: lean exr:lpsx-lean-weak
:::

---
title: Lời giải
source: content/C4-optimization/01-convex-sets/solutions.md
source_hash: "49666948"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cvxs-sets
1. $(2, 1) = \frac14 (0, 0) + \frac12 (4, 0) + \frac14 (0, 4)$.
2. Tập thứ nhất lồi: nếu $y_1 \ge x_1^2$ và $y_2 \ge x_2^2$, thì $(1 - t) y_1 + t y_2 \ge (1 - t) x_1^2 + t x_2^2 \ge ((1 - t) x_1 + t x_2)^2$, vì $x \mapsto x^2$ lồi. Tập thứ hai không lồi: nó chứa $(-1, 1)$ và $(1, 1)$ nhưng không chứa trung điểm $(0, 1)$ của chúng.
3. $F(C) = \{ (u, v) : u^2/4 + v^2 \le 1 \}$, hình elip với các bán trục 2 và 1, và $F^{-1}(C) = \{ x : 4x_1^2 + x_2^2 \le 1 \}$, hình elip với các bán trục $\frac12$ và 1. Cả hai đều lồi theo @prop:cvxs-operations, vì $F$ tuyến tính.
:::

::: answer chk:cvxs-hulls
1. Bao là tam giác với các góc $(0, 0)$, $(2, 0)$ và $(0, 2)$; điểm $(1, 1)$ nằm trên cạnh của nó. $(\frac12, \frac12) = \frac12 (0, 0) + \frac14 (2, 0) + \frac14 (0, 2)$.
2. Bao afin là mặt phẳng $x_1 + x_2 + x_3 = 1$. Phần trong tương đối là tập các điểm với $x_1 + x_2 + x_3 = 1$ và mọi $x_i > 0$. Phần trong trong $\mathbb{R}^3$ là rỗng.
:::

::: answer chk:cvxs-cones
1. $\{ y \ge |x| \}$ là một nón lồi. $\{ xy \ge 0 \}$ đóng với phép nhân với $t \ge 0$, nhưng nó không lồi: nó chứa $(1, 0)$ và $(0, -1)$ mà không chứa trung điểm của chúng. Tia $\{ x \ge 0 , \ y = 0 \}$ là một nón lồi.
2. Theo @eq:cvxs-dual-finite nón đối ngẫu là $\{ y : y_1 + 3y_2 \ge 0 , \ 3y_1 + y_2 \ge 0 \}$, nón sinh bởi $(3, -1)$ và $(-1, 3)$.
3. $(3, 1, 3) = (1, 1, 2) + (2, 0, 1)$, và hai vectơ này độc lập tuyến tính. Một đáp án khác là $(1, 0, 1) + (0, 1, 1) + (2, 0, 1)$.
:::

::: answer chk:cvxs-projection
1. Hộp cho $(1, 2)$. Điểm có chuẩn $\sqrt{13}$, nên hình tròn cho $\frac{2}{\sqrt{13}} (2, 3) = (4/\sqrt{13}, 6/\sqrt{13}) \approx (1.109, 1.664)$.
2. Với $a = (1, 1, 1)$, $\langle a, y \rangle = 6 > 3$, nên hình chiếu là $y - \frac{6 - 3}{3} a = (0, 1, 2)$.
3. Với $(2, 0, -1)$: $u_1 - (S_1 - 1)/1 = 1 > 0$ và $u_2 - (S_2 - 1)/2 = -\frac12$, nên $k^* = 1$, $\tau = 1$, và hình chiếu là $(1, 0, 0)$. Với $(0.4, 0.3, 0.2)$: $k^* = 3$ và $\tau = (0.9 - 1)/3 = -\frac{1}{30}$, nên hình chiếu là $(\frac{13}{30}, \frac{10}{30}, \frac{7}{30})$.
:::

::: answer chk:cvxs-separation
1. Hình chiếu của $(3, 0)$ lên hình tròn là $(1, 0)$, và $a = (2, 0)$. Đường thẳng qua trung điểm $(2, 0)$ với pháp tuyến $a$ là $x = 2$.
2. Tại $(1, 1)$ các đường thẳng tựa là $a_1 x + a_2 y = a_1 + a_2$ với $a_1, a_2 \ge 0$, không đồng thời bằng 0; trong số đó có $x = 1$, $y = 1$ và $x + y = 2$. Tại $(1, \frac12)$ đường thẳng tựa duy nhất là $x = 1$.
3. Đường thẳng $y = -\frac12$: mọi điểm của tập thứ nhất có $y \ge 0$, và mọi điểm của tập thứ hai có $y \le -1$.
:::

::: answer chk:cvxs-farkas
1. Với $A = (1 \ 2)$ và $b = -1$, vế trái $\ge 0$ khi $x \ge 0$, nên nó không thể bằng $-1$. Bằng chứng là $y = 1$: $A^{\mathsf T} y = (1, 2) \ge 0$ và $b^{\mathsf T} y = -1 < 0$.
2. $u = (1, 1)$: tổng của hai bất đẳng thức là $0 \le -1$. Nói bằng lời: $x$ không thể vừa nhiều nhất là 1 vừa ít nhất là 2.
3. Các hàng của $A$ là $(1, -1)$ và $(-1, 1)$, và $y = (1, 1)$ thỏa mãn $y \ge 0$, $y \ne 0$ và $A^{\mathsf T} y = 0$. Theo @cor:cvxs-gordan hệ vô nghiệm: tổng của hai vế trái là 0, còn tổng của hai số âm thì không.
:::

::: answer chk:cvxs-polyhedra
1. Tại $(0, 0)$ các ràng buộc $x \ge 0$ và $y \ge 0$ tích cực, và tại $(1, 0)$ là các ràng buộc $y \ge 0$ và $x + y \le 1$. Cả hai điểm có hai hàng tích cực độc lập tuyến tính và là điểm cực biên. Tại $(\frac12, \frac12)$ chỉ $x + y \le 1$ tích cực, nên nó không phải điểm cực biên.
2. Tập thứ nhất có điểm cực biên $(1, 0)$, nơi cả hai hàng $(1, 1)$ và $(1, -1)$ tích cực; chúng độc lập tuyến tính, nên tập không chứa đường thẳng nào. Nửa mặt phẳng $x + y \le 1$ không có điểm cực biên, vì nó chứa các đường thẳng theo hướng $(1, -1)$.
3. Hình lập phương $[-1, 1]^4$ có $2^4 = 16$ đỉnh và $2 \cdot 4 = 8$ mặt. Đa diện chéo trong $\mathbb{R}^4$ có 8 đỉnh và 16 mặt.
:::

## Bài tập

::: solution exr:cvxs-hyperbola-region
1. Nếu $xy \ge 1$ và $x > 0$, thì $y \ge 1/x > 0$, và ngược lại $y \ge 1/x$ với $x > 0$ cho $xy \ge 1$.
2. Hàm $f(t) = 1/t$ có $f''(t) = 2/t^3 > 0$ trên $(0, \infty)$, nên nó lồi ở đó. Cho $(x_1, y_1), (x_2, y_2) \in C$ và $0 \le t \le 1$, và đặt $x = (1 - t) x_1 + t x_2 > 0$. Khi đó $(1 - t) y_1 + t y_2 \ge (1 - t) f(x_1) + t f(x_2) \ge f(x)$, nên điểm này thuộc $C$.
3. Không. Nó chứa $(1, 1)$ và $(-1, -1)$ nhưng không chứa trung điểm $(0, 0)$ của chúng.
:::

::: solution exr:cvxs-project-disc
1. $(3, 4)$ có chuẩn 5, nên hình chiếu của nó là $(3, 4)/5 = (0.6, 0.8)$, và khoảng cách là $5 - 1 = 4$.
2. Hình chiếu lên hình vuông là $(1, 1)$, tính theo từng tọa độ. Với $y - p = (2, 3)$ và $z - p = (-2, -2)$ cho góc $z = (-1, -1)$, tích trong là $-4 - 6 = -10 \le 0$.
3. Không. Với $(3, 4)$ hai bước cho $(1, 1)/\sqrt2 \approx (0.707, 0.707)$ thay vì $(0.6, 0.8)$. Với $(3, 0.5)$ chúng cho $(1, 0.5)/\sqrt{1.25} \approx (0.894, 0.447)$, trong khi hình chiếu lên hình tròn là $(3, 0.5)/\sqrt{9.25} \approx (0.986, 0.164)$.
:::

::: solution exr:cvxs-simplex-example
1. Danh sách đã sắp xếp là $1.5, 0.5, -1$, với $S_1 = 1.5$, $S_2 = 2$, $S_3 = 1$. Ta có $u_1 = 1.5 > 0.5 = S_1 - 1$, $u_2 = 0.5$ không $> (S_2 - 1)/2 = 0.5$, và $u_3 = -1 < 0 = (S_3 - 1)/3$. Vậy $k^* = 1$ và $\tau = 0.5$, và hình chiếu là $(\max(0, 0), \max(1, 0), \max(-1.5, 0)) = (0, 1, 0)$.
2. $y - p = (0.5, 0.5, -1)$. Với $z = e_1$, $z - p = (1, -1, 0)$ và tích trong bằng 0. Với $z = e_2$ nó bằng 0, và với $z = e_3$, $z - p = (0, -1, 1)$ cho $-0.5 - 1 = -1.5$. Hàm $z \mapsto \langle y - p, z - p \rangle$ là afin, nên trên $\Delta_3 = \operatorname{conv} \{ e_1, e_2, e_3 \}$ các giá trị của nó là tổ hợp lồi của các giá trị tại các đỉnh, và đều $\le 0$. Theo @thm:cvxs-projection, $p = P_{\Delta_3}(y)$.
:::

::: solution exr:cvxs-hull-five
1. Cả năm điểm đều là điểm cực biên, và bao là ngũ giác $y \ge -1$, $x \le 1$, $x \ge -1$, $x + y \le 2$, $y - x \le 2$. Phép thử `TestHull2D` chạy trên năm điểm này cùng hai điểm nữa, và trả về năm điểm này làm các góc.
2. $(0, 1.5) = \frac12 (0, 2) + \frac14 (1, 1) + \frac14 (-1, 1)$.
3. Vẫn là năm. Điểm $(0, 2)$ bây giờ nằm trong tam giác với các góc $(0, 3)$, $(1, 1)$ và $(-1, 1)$, nên nó không phải điểm cực biên. Điểm $(1, 1)$ vẫn là điểm cực biên: cạnh từ $(0, 3)$ đến $(1, -1)$ đi qua $(\frac12, 1)$, nên $(1, 1)$ nằm ngoài bao của các điểm còn lại. Các điểm cực biên là $(0, 3)$ và $(\pm 1, \pm 1)$.
:::

::: solution exr:cvxs-dual-wedge
1. Nếu $|y| \le cx$, thì $x \ge 0$, và $(x, y) = \alpha (1, c) + \beta (1, -c)$ với $\alpha = \frac12 (x + y/c) \ge 0$ và $\beta = \frac12 (x - y/c) \ge 0$. Ngược lại mỗi tổ hợp như vậy có $x = \alpha + \beta$ và $|y| = c |\alpha - \beta| \le cx$.
2. Theo @eq:cvxs-dual-finite, $(a, b) \in K_c^*$ khi và chỉ khi $a + cb \ge 0$ và $a - cb \ge 0$, tức là $|b| \le a/c$. Vậy $K_c^* = K_{1/c}$.
3. $K_c$ tự đối ngẫu khi và chỉ khi $c = 1/c$, tức là $c = 1$: nón $|y| \le x$ với góc $90°$. $K_2$ có nửa góc $\arctan 2 \approx 63.4°$ và $K_2^*$ có nửa góc $\arctan \frac12 \approx 26.6°$; tổng của hai góc là $90°$.
:::

::: solution exr:cvxs-psd-not-polyhedral
1. Các giá trị riêng của ma trận có tổng $a + c$ và tích $ac - b^2$. Cả hai $\ge 0$ khi và chỉ khi cả hai giá trị riêng $\ge 0$. Nếu $ac \ge b^2$, thì $a$ và $c$ không trái dấu, nên $a + c \ge 0$ khi và chỉ khi $a, c \ge 0$. Với mỗi $v$ tập $\{ M : v^{\mathsf T} M v \ge 0 \}$ là một nửa không gian đóng qua 0 trong $\mathbb{R}^3$, vì $v^{\mathsf T} M v = a v_1^2 + 2 b v_1 v_2 + c v_2^2$ tuyến tính theo $(a, b, c)$. $\mathbb{S}^2_+$ là giao của các nửa không gian này, nên nó là một nón lồi đóng.
2. Trên mặt phẳng, $a = 1 + u$ và $c = 1 - u$ với một số $u$, và $ac - b^2 = 1 - u^2 - b^2$. Vậy điều kiện $ac \ge b^2$ là $u^2 + b^2 \le 1$, và nó cho $|u| \le 1$, nên $a, c \ge 0$. Ánh xạ $(u, b) \mapsto (1 + u, b, 1 - u)$ là afin và đơn ánh.
3. Nếu $\mathbb{S}^2_+ = \{ z : Gz \le 0 \}$, lát cắt là tập đa diện $\{ z : Gz \le 0 , \ a + c \le 2 , \ -a - c \le -2 \}$, có hữu hạn điểm cực biên theo @prop:cvxs-extreme-active. Nhưng một ánh xạ afin đơn ánh biến điểm cực biên thành điểm cực biên, và mỗi điểm của đường tròn $u^2 + b^2 = 1$ là một điểm cực biên của hình tròn, do tính lồi chặt của chuẩn Euclid. Vậy lát cắt có vô hạn điểm cực biên, mâu thuẫn.
:::

::: solution exr:cvxs-caratheodory-boundary
1. Trong chứng minh của @thm:cvxs-caratheodory, một tổ hợp của $k$ điểm với $k \ge d + 2$ có một phụ thuộc afin, vì $k - 1 \ge d + 1$ vectơ hiệu $x_i - x_1$ nằm trong không gian con $d$ chiều song song với tập afin. Bước đi dọc theo phụ thuộc này loại bỏ một điểm. Vậy phép quy nạp dừng ở $d + 1$ điểm.
2. Theo @thm:cvxs-supporting có $a \ne 0$ với $\langle a, z \rangle \le \langle a, x \rangle$ với mọi $z \in \operatorname{conv} X$. Cho $x = \sum_i \lambda_i x_i$ với $x_i \in X$ và $\lambda_i > 0$. Khi đó $\langle a, x \rangle = \sum_i \lambda_i \langle a, x_i \rangle$, một trung bình có trọng số của các số không vượt quá $\langle a, x \rangle$. Vậy tất cả chúng đều bằng nó, và mỗi $x_i$ nằm trong $H = \{ z : \langle a, z \rangle = \langle a, x \rangle \}$. Vậy $x \in \operatorname{conv}(X \cap H)$, và $X \cap H$ nằm trong $H$, có số chiều $n - 1$. Theo phần 1, $n$ điểm là đủ.
3. $X = \{ (0, 0), (1, 0), (0, 1) \}$ và $x = (\frac13, \frac13)$, một điểm trong của tam giác. Bao của hai trong ba điểm là một cạnh, và $x$ không nằm trên cạnh nào.
:::

::: solution exr:cvxs-farkas-inequality-form
Hai hệ không thể cùng có nghiệm. Nếu $x \ge 0$, $Ax \le b$, $y \ge 0$ và $A^{\mathsf T} y \ge 0$, thì $b^{\mathsf T} y \ge (Ax)^{\mathsf T} y = x^{\mathsf T} (A^{\mathsf T} y) \ge 0$, trong đó bước thứ nhất dùng $y \ge 0$.

Giả sử hệ thứ nhất vô nghiệm. Tập $K = \{ Ax + s : x \ge 0 , \ s \ge 0 \}$ là nón sinh bởi các cột của $A$ và của $I$, nên nó đóng theo @prop:cvxs-cone-closed, và $b \notin K$. Theo @thm:cvxs-separation có $a$ với $\langle a, z \rangle \le \langle a, P_K(b) \rangle < \langle a, b \rangle$ với mọi $z \in K$. Nếu $\langle a, z \rangle > 0$ với một $z \in K$ nào đó, thì $tz \in K$ với mọi $t > 0$, và $\langle a, tz \rangle$ không bị chặn. Vậy $\langle a, z \rangle \le 0$ trên $K$, và $\langle a, b \rangle > \langle a, P_K(b) \rangle \ge \langle a, 0 \rangle = 0$, vì $0 \in K$. Đặt $y = -a$. Khi đó $\langle y, z \rangle \ge 0$ trên $K$: các cột của $A$ cho $A^{\mathsf T} y \ge 0$, và các cột của $I$ cho $y \ge 0$. Và $b^{\mathsf T} y < 0$.
:::

::: solution exr:cvxs-farkas-1902
1. Cho $M$ là ma trận với các hàng $a_i^{\mathsf T}$. Dạng của Farkas nói: nếu $c \ne M^{\mathsf T} \lambda$ với mọi $\lambda \ge 0$, thì có $x$ với $Mx \ge 0$ và $c^{\mathsf T} x < 0$. Đây là @thm:cvxs-farkas với ma trận $A = M^{\mathsf T}$, có các cột là các $a_i$, vế phải $b = c$, và $y = x$. Nửa còn lại, rằng hai điều không thể cùng đúng, là phép tính $c^{\mathsf T} x = \lambda^{\mathsf T} M x \ge 0$.
2. Chứng minh của Farkas là đại số: nó làm việc với các phương trình tuyến tính và dấu của các nghiệm của chúng, và không dùng giới hạn nào. Nó chỉ cần các phép toán trường và thứ tự, nên nó đúng trên mọi trường được sắp, như chứng minh bằng phép khử trong F4. Chứng minh của @sec:cvxs-farkas dùng điểm gần nhất và tính đóng của một nón, vốn dựa trên tính đầy đủ của $\mathbb{R}$; nó ngắn hơn, và cho bức tranh hình học của @fig:cvxs-farkas.
:::

::: solution exr:cvxs-vertices-compute
Phép thử `TestExerciseCornerCut` của gói `convex` thực hiện phép tính.

1. Các đỉnh là $(0, 0, 0)$, $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 1)$, $(1, 1, 0)$, $(1, 0, 1)$ và $(0, 1, 1)$. Bốn đỉnh đầu có 3 ràng buộc tích cực. Ba đỉnh cuối nằm trên mặt phẳng $x + y + z = 2$ và có 4: tại $(1, 1, 0)$ các hàng $x \le 1$, $y \le 1$, $-z \le 0$ và $x + y + z \le 2$ tích cực.
2. 16 trong $\binom73 = 35$ bộ ba cho một đỉnh. Mỗi đỉnh trong bốn đỉnh có 3 ràng buộc tích cực đến từ một bộ ba. Tại mỗi đỉnh trong ba đỉnh có 4 ràng buộc tích cực, 3 hàng bất kỳ trong 4 hàng đều độc lập tuyến tính, nên nó đến từ $\binom43 = 4$ bộ ba: $4 + 3 \cdot 4 = 16$. Các đỉnh như vậy gọi là suy biến, và Chương 5 gặp lại chúng trong phương pháp đơn hình.
3. Các mặt $x = 1$, $y = 1$ và $z = 1$ là các tam giác với 3 đỉnh mỗi mặt, và các mặt $x = 0$, $y = 0$ và $z = 0$ là các hình vuông với 4 đỉnh. Mặt cắt $x + y + z = 2$ là tam giác với các góc $(1, 1, 0)$, $(1, 0, 1)$ và $(0, 1, 1)$. Trên mỗi mặt các đỉnh không thẳng hàng, nên mỗi bất đẳng thức cho một mặt. Mỗi mặt là một đa giác có số cạnh bằng số đỉnh, và mỗi cạnh nằm trên hai mặt, nên $E = \frac12 (3 \cdot 3 + 3 \cdot 4 + 3) = 12$, và $V - E + F = 7 - 12 + 7 = 2$.
:::

::: solution exr:cvxs-farkas-compute
Phép thử `TestExerciseFarkasCertificate` của gói `convex` thực hiện phép tính.

1. `NNLS` trả về $x = (0, 0, \frac59, \frac19)$, nên $p = \frac59 (0, -1, 1) + \frac19 (2, 0, -1) = (\frac29, -\frac59, \frac49)$, và $b - p = -\frac29 (1, 2, 2)$ có chuẩn $\frac23$.
2. $y = p - b = \frac29 (1, 2, 2)$. Khi đó $A^{\mathsf T} y = \frac29 (5, 3, 0, 0) = (\frac{10}{9}, \frac23, 0, 0) \ge 0$ và $b^{\mathsf T} y = -\frac49 < 0$. Bội $(1, 2, 2)$ là một bằng chứng với các phần tử nguyên.
3. Các cột 3 và 4 có trọng số dương, và $(A^{\mathsf T} y)_j = 0$ tại đúng các cột này. Đây là điều kiện sau @eq:cvxs-nnls: với $r = b - p = -y$, $A^{\mathsf T} r \le 0$, và mỗi cột với $x_j > 0$ có $(A^{\mathsf T} r)_j = 0$. Các cột 1 và 2 có $x_j = 0$ và $(A^{\mathsf T} r)_j < 0$: thêm chúng vào sẽ đẩy $p$ ra xa $b$.
:::

::: solution exr:cvxs-lean-inter
```lean
import Mathlib

theorem triangle_eq :
    {p : ℝ × ℝ | 0 ≤ p.1 ∧ 0 ≤ p.2 ∧ p.1 + p.2 ≤ 1} =
      {p : ℝ × ℝ | 0 ≤ p.1} ∩ {p : ℝ × ℝ | 0 ≤ p.2} ∩ {p : ℝ × ℝ | p.1 + p.2 ≤ 1} := by
  ext p
  simp [and_assoc]

theorem convex_triangle :
    Convex ℝ {p : ℝ × ℝ | 0 ≤ p.1 ∧ 0 ≤ p.2 ∧ p.1 + p.2 ≤ 1} := by
  rw [triangle_eq]
  refine (Convex.inter (Convex.inter ?_ ?_) ?_)
  · exact convex_halfSpace_ge (LinearMap.fst ℝ ℝ ℝ).isLinear 0
  · exact convex_halfSpace_ge (LinearMap.snd ℝ ℝ ℝ).isLinear 0
  · exact convex_halfSpace_le ((LinearMap.fst ℝ ℝ ℝ) + (LinearMap.snd ℝ ℝ ℝ)).isLinear 1
```

Trong định lý thứ nhất `simp` biến việc thuộc ba tập thành ba bất đẳng thức. Trong định lý thứ hai, mỗi nửa mặt phẳng là một tập $\{ p : r \le f(p) \}$ hoặc $\{ p : f(p) \le r \}$ với một ánh xạ tuyến tính $f$, tọa độ thứ nhất hoặc thứ hai hoặc tổng của chúng, và `convex_halfSpace_ge` cùng `convex_halfSpace_le` nói rằng một tập như vậy là lồi.
:::

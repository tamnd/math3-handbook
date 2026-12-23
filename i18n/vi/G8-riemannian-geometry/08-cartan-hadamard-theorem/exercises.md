---
title: "Bài tập"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/exercises.md
source_hash: "440544b4"
translator: agent
reviewed_by: ""
---

::: exercise exr:chad-which {level=1}
Trong các đa tạp $S^3$, $T^3$ và $\mathbb{R}P^3$, những đa tạp nào có một mêtric với $K \le 0$? Những đa tạp nào có một mêtric với $K < 0$?
:::

::: exercise exr:chad-hinge {level=1}
Hai cạnh có độ dài $2$ trong $\mathbb{H}^2$ tạo thành một góc vuông. Tìm cạnh thứ ba với bốn chữ số, và so sánh với mặt phẳng.
:::

::: exercise exr:chad-mobius {level=1}
Ma trận có các hàng $(2, 1)$ và $(1, 1)$ tác động lên nửa mặt phẳng trên bởi $\varphi(z) = \frac{2z + 1}{z + 1}$. Tìm trục và độ dời nhỏ nhất của nó. Kiểm tra độ dời của điểm $i$.
:::

::: exercise exr:chad-plane-rays {level=1}
1. Chứng minh rằng các tia $t \mapsto x + tu$ và $t \mapsto x' + tu'$ của $\mathbb{R}^n$ tiệm cận với nhau khi và chỉ khi $u = u'$.
2. Trong nửa mặt phẳng trên, cho $c_0(t) = ie^t$ và $c_1(t) = 1 + ie^t$. Tính $d(c_0(t), c_1(t))$. Nó có bị chặn với $t \ge 0$ không, và với $t \le 0$ thì sao?
:::

::: exercise exr:chad-sphere-square {level=2}
Cho $p \in S^2$, $r = d(p, \cdot)$ và $f = \frac{1}{2} r^2$. Tìm các trị riêng của $\operatorname{Hess} f$ với $0 < r < \pi$. Trên những hình cầu nào quanh $p$ thì $\operatorname{Hess} f \ge 0$? Với những $r$ nào thì nó không nhỏ hơn mêtric?
:::

::: exercise exr:chad-product {level=2}
Chứng minh rằng tích của hai đa tạp Hadamard là một đa tạp Hadamard. Chứng minh rằng một mêtric tích với các nhân tử có số chiều dương không bao giờ thỏa mãn $K < 0$.
:::

::: exercise exr:chad-ideal {level=2}
Cho $\alpha(a)$ là góc của tam giác trong $\mathbb{H}^2$ có cả ba cạnh bằng $a$. Chứng minh rằng $\tan^2 \frac{\alpha(a)}{2} = \frac{1}{1 + 2\cosh a}$. Tìm các giới hạn của tổng các góc khi $a \to 0$ và $a \to \infty$, và giới hạn của diện tích khi $a \to \infty$.
:::

::: exercise exr:chad-no-closed {level=2}
1. Chứng minh rằng một đa tạp Hadamard không có đường trắc địa đóng nào.
2. Cho $f \colon \mathbb{R} \to (0, \infty)$ là hàm trơn. Chứng minh rằng $dr^2 + f(r)^2 d\theta^2$ trên $\mathbb{R} \times S^1$ không có đường trắc địa đóng nào nếu $f' > 0$. Chứng minh rằng với $f = \cosh$, đường tròn $r = 0$ là đường trắc địa đóng duy nhất, sai khác tham số.
:::

::: exercise exr:chad-finite-motions {level=2}
1. Chứng minh rằng một nhóm hữu hạn các phép đẳng cự của $\mathbb{R}^n$ có một điểm bất động. Cho một chứng minh dùng tâm của một quỹ đạo và một chứng minh dùng trung bình cộng của nó.
2. Tìm tâm và trung bình cộng của tập $\{0, \frac{1}{4}, 1\}$ trong $\mathbb{R}$.
:::

::: exercise exr:chad-projection {level=3}
Cho $C \subseteq H$ đóng, lồi và khác rỗng. Chứng minh rằng $d(\pi_C(x), \pi_C(y)) \le d(x, y)$ với mọi $x, y \in H$.
:::

::: exercise exr:chad-quadrilateral {level=3}
Cho $x_1, x_2, x_3, x_4 \in H$, trong đó không có ba điểm nào nằm trên một đường trắc địa. Góc tại $x_i$ là góc giữa các đường trắc địa đến hai điểm kề của nó theo thứ tự vòng quanh. Chứng minh rằng tổng của bốn góc không lớn hơn $2\pi$. Giả sử dấu bằng xảy ra. Chứng minh rằng khi đó có một tứ giác lồi $Q$ trong mặt phẳng và một ánh xạ $\Phi \colon Q \to H$ với $d(\Phi(u), \Phi(v)) = |u - v|$ biến các đỉnh thành các điểm $x_i$.
:::

::: exercise exr:chad-centre-trivial {level=3}
Cho $M$ compact và liên thông có số chiều $n \ge 2$ với $K < 0$. Chứng minh rằng chỉ phần tử đơn vị giao hoán với mọi phần tử của $\pi_1(M)$.
:::

::: exercise exr:chad-normal {level=3}
Cho $M$ như trong @exr:chad-centre-trivial. Chứng minh rằng mỗi nhóm con abel chuẩn tắc của $\pi_1(M)$ đều tầm thường.
:::

::: exercise exr:chad-join {level=3}
Cho $H$ là một đa tạp Hadamard với $K \le -1$.

1. Chứng minh rằng $\cosh c \ge \cosh a \cosh b - \sinh a \sinh b \cos \gamma$ với một tam giác như trong @thm:chad-cosine.
2. Cho $\sigma$ và $\rho$ là các tia từ $p$ tạo với nhau góc $\theta > 0$. Chứng minh rằng với mỗi $s > 0$, khoảng cách $h$ từ $p$ đến đường trắc địa giữa $\sigma(s)$ và $\rho(s)$ thỏa mãn $\tanh h \le \cos \frac{\theta}{2}$.
3. Cho $\xi, \eta \in H(\infty)$ khác nhau. Chứng minh rằng có một đường trắc địa $c \colon \mathbb{R} \to H$ có tốc độ đơn vị với $c(t) \to \xi$ khi $t \to \infty$ và $c(t) \to \eta$ khi $t \to -\infty$. Điều này có nghĩa là hai nửa của nó là các tia trong hai lớp này. Chứng minh rằng $c$ là duy nhất, sai khác một phép dời tham số.
:::

::: exercise exr:chad-byers {level=4 source=byers1970}
Cho $M$ compact và liên thông với $K < 0$. Chứng minh rằng mỗi nhóm con giải được của $\pi_1(M)$ có nhiều hơn một phần tử đều là nhóm cyclic vô hạn.
:::

::: exercise exr:chad-milnor {level=4 source=milnor1968}
Cho $M$ compact và liên thông có số chiều $n \ge 2$ với $K < 0$. Cho $p$ là một điểm của phủ phổ dụng $H$, và cho $N(r)$ là số các phép biến đổi phủ $\gamma$ với $d(p, \gamma p) \le r$.

1. Chứng minh rằng có $C, \lambda > 0$ với $N(r) \ge Ce^{\lambda r}$ với mọi $r \ge 0$.
2. Cho $S$ là một tập sinh hữu hạn của $\pi_1(M)$. Xét số các phần tử là tích của không quá $k$ nhân tử lấy từ $S \cup S^{-1}$. Chứng minh rằng số này tăng ít nhất theo hàm mũ của $k$.
:::

::: exercise exr:chad-hundred-centres {level=2 compute=true}
Lấy $100$ tập, mỗi tập gồm mười điểm ngẫu nhiên của $\mathbb{H}^2$ cách một điểm cố định không quá $2$. Tính tâm của mỗi tập bằng hàm `Ball` của gói chương trình.

1. Bao nhiêu hình cầu trong số đó được xác định bởi hai điểm? Hàm `Ball` cần bao nhiêu vòng?
2. Cần bao nhiêu bước của @alg:chad-centre để từ đó trở đi khoảng cách đến tâm không quá $0.01$? So sánh với số bước mà @prop:chad-rate đòi hỏi.
:::

::: exercise exr:chad-lean {level=2 lean=true}
Cho $m$ là trung điểm của $x$ và $y$ trong một không gian tích trong. Chứng minh trong Lean trường hợp dấu bằng của @eq:chad-cat0 với $t = \frac{1}{2}$.

```lean
example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] (x y z : V) :
    ‖z - (1 / 2 : ℝ) • (x + y)‖ ^ 2 =
      1 / 2 * ‖z - x‖ ^ 2 + 1 / 2 * ‖z - y‖ ^ 2 - 1 / 4 * ‖x - y‖ ^ 2 := by
  sorry
```
:::

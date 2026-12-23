---
title: Bài tập
source: content/N2-multivariable-calculus/10-multiple-integrals/exercises.md
source_hash: "67d37ee5"
translator: agent
reviewed_by: ""
---

::: exercise exr:mult-box-practice {level=1}
Tính bằng tích phân lặp.

1. $\iint_{[0,2] \times [0,1]} (x^2 y + 3y^2) \, dA$.
2. $\iint_{[0,\pi] \times [0,\pi/2]} \sin x \cos y \, dA$.
3. $\iiint_{[0,1] \times [0,2] \times [0,3]} (x + y + z) \, dV$.
:::

::: exercise exr:mult-region-practice {level=1}
Vẽ miền và tính tích phân.

1. $\iint_D (x + y) \, dA$, trong đó $D$ là tam giác có các đỉnh $(0, 0)$, $(2, 0)$ và $(0, 2)$.
2. $\iint_D y \, dA$, trong đó $D$ được giới hạn bởi $y = \sqrt{x}$, $y = 0$ và $x = 4$.
3. Diện tích của miền nằm giữa các parabol $y = x^2$ và $y = 2 - x^2$.
:::

::: exercise exr:mult-sums-practice {level=1}
Cho $f(x, y) = x + 2y$ trên hình vuông $Q = [0, 2] \times [0, 2]$, và cho $P$ là phân hoạch của $Q$ thành bốn hình vuông đơn vị.

1. Tính tổng dưới $L(f, P)$ và tổng trên $U(f, P)$.
2. Tính tổng trung điểm, tức là tổng Riemann với điểm được chọn là tâm của mỗi hình vuông.
3. Tính $\iint_Q f \, dA$ bằng @thm:fubini-box. Kiểm tra rằng nó nằm giữa $L(f, P)$ và $U(f, P)$, và giải thích vì sao tổng trung điểm cho đúng giá trị đó.
:::

::: exercise exr:mult-mass-practice {level=1}
Một tấm mỏng phủ hình vuông $[0, 1]^2$ và có mật độ $\rho(x, y) = 1 + x$.

1. Tìm khối lượng của tấm.
2. Tìm khối tâm của nó (@def:centre-of-mass). Khối tâm nằm bên trái hay bên phải tâm của hình vuông, và vì sao?
3. Tìm mômen quán tính của nó đối với trục $z$, trục đi qua gốc tọa độ và vuông góc với tấm (@def:moment-of-inertia).
:::

::: exercise exr:mult-order-practice {level=2}
Đổi thứ tự lấy tích phân, rồi tính.

1. $\int_0^1 \int_{\sqrt y}^1 \sqrt{1 + x^3} \, dx \, dy$.
2. $\int_0^2 \int_{y/2}^1 e^{x^2} \, dx \, dy$.
3. $\int_0^1 \int_x^1 \frac{\sin y}{y} \, dy \, dx$.
:::

::: exercise exr:mult-cone {level=2}
1. Tính thể tích của tứ diện có các đỉnh $(0, 0, 0)$, $(1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$ như một tích phân lặp bội ba, theo thứ tự $dz \, dy \, dx$.
2. Một khối nón có chiều cao $h$ và đáy là một hình tròn bán kính $r$. Dùng các lát cắt song song với đáy và @eq:mult-slices để chứng minh rằng thể tích của nó là $\frac13 \pi r^2 h$. Bạn có thể dùng sự kiện hình tròn bán kính $\rho$ có diện tích $\pi \rho^2$.
3. Bằng cách tương tự, tìm thể tích của một khối chóp chiều cao $h$ có đáy là một hình vuông cạnh $s$.
:::

::: exercise exr:mult-centroid {level=2}
1. Tìm trọng tâm của miền nằm dưới một vòm của $y = \sin x$, với $0 \le x \le \pi$.
2. Tìm trọng tâm của nửa khối cầu đặc $x^2 + y^2 + z^2 \le 1$, $z \ge 0$. Dùng các lát cắt ở độ cao $z$, và thể tích $\frac23 \pi$ của nửa khối cầu.
:::

::: exercise exr:mult-parallel-axis {level=2}
Cho $D$ là một vật có khối lượng $m$ và khối tâm $\bar{\mathbf{x}}$. Cho $L$ là một trục và $L_0$ là trục song song với $L$ đi qua $\bar{\mathbf{x}}$, cách $L$ một khoảng $s$.

1. Chứng minh định lý trục song song: $I_L = I_{L_0} + m s^2$. Đặt $L_0$ trên trục $z$ và $L$ đi qua điểm $(s, 0, 0)$, và dùng $\int_D x \rho = 0$.
2. Với hình lập phương $[0, 1]^3$ có mật độ 1, tính mômen quán tính đối với cạnh nằm trên trục $z$ và đối với trục song song đi qua tâm của nó, và kiểm tra phần 1.
:::

::: exercise exr:mult-improper-practice {level=2}
Như trong @chk:mult-improper, tích phân của một hàm liên tục $f \ge 0$ trên $[1, \infty)^2$ là giới hạn của các tích phân của nó trên các hình vuông $[1, a]^2$ khi $a \to \infty$, nếu giới hạn này hữu hạn. Cho $p > 0$.

1. Chứng tỏ rằng $\iint_{[1,\infty)^2} (xy)^{-p} \, dA$ hữu hạn khi và chỉ khi $p > 1$, và khi đó hãy tìm giá trị của nó.
2. Chứng tỏ rằng $\iint_{[1,\infty)^2} (x + y)^{-p} \, dA$ hữu hạn khi $p > 2$, và nó bằng $\frac14$ với $p = 3$.
3. Chứng tỏ rằng tích phân trong phần 2 bằng vô cùng với $p = 2$, và do đó với mọi $p \le 2$. Dùng bất đẳng thức $x + y \le xy + 1 \le 2xy$ trên miền này để giải thích vì sao tích phân trong phần 2 cần một lũy thừa lớn hơn tích phân trong phần 1.
:::

::: exercise exr:mult-differentiate-under {level=3}
Cho $f$ và $\partial f/\partial x$ liên tục trên $[a, b] \times [c, d]$, và đặt $F(x) = \int_c^d f(x, y) \, dy$. Chứng minh rằng $F$ khả vi và
$$ F'(x) = \int_c^d \frac{\partial f}{\partial x}(x, y) \, dy . $$
Gọi $G$ là vế phải. Chứng minh rằng $G$ liên tục, tính $\int_a^x G(t) \, dt$ bằng @thm:fubini-box và định lý cơ bản của giải tích, rồi lấy đạo hàm. So sánh với @lem:tech-differentiate-under.
:::

::: exercise exr:mult-graph-content-zero {level=3}
1. Cho $f \colon [a, b] \to \mathbb{R}$ khả tích theo nghĩa của N1. Chứng minh rằng đồ thị của $f$ có thể tích không trong $\mathbb{R}^2$. Dùng một phân hoạch với $U(f, P) - L(f, P) < \varepsilon$, như trong @fig:mult-content-zero.
2. Cho $\boldsymbol{\gamma} \colon [0, 1] \to \mathbb{R}^2$ thỏa mãn $\lVert \boldsymbol{\gamma}(s) - \boldsymbol{\gamma}(t) \rVert \le K |s - t|$. Chứng minh rằng ảnh của $\boldsymbol{\gamma}$ có thể tích không. Chia $[0, 1]$ thành $k$ phần bằng nhau và phủ ảnh của mỗi phần bằng một hình vuông.
3. Cho $D_1$ và $D_2$ đo được Jordan. Chứng minh rằng $D_1 \cap D_2$ và $D_1 \setminus D_2$ đo được Jordan.
:::

::: exercise exr:mult-iterated-differ {level=3}
Cho $f(x, y) = \dfrac{x - y}{(x + y)^3}$ với $(x, y)$ trong $[0, 1]^2$ khác gốc tọa độ.

1. Chứng minh rằng $\frac{\partial}{\partial y} \frac{y}{(x + y)^2} = f(x, y)$, và tính $\int_0^1 \big( \int_0^1 f(x, y) \, dy \big) dx$.
2. Tính tích phân theo thứ tự kia. Tại sao điều này không mâu thuẫn với @thm:fubini-box?
3. Chứng minh rằng $\iint_{[\delta, 1]^2} f \, dA = 0$ với mỗi $\delta$ trong $(0, 1)$. Vậy giới hạn trên các hình vuông $[\delta, 1]^2$ bằng 0, một đáp số thứ ba.
:::

::: exercise exr:mult-cubature-compute {level=2 compute=true}
Dùng các hàm `Product`, `MidpointRule` và `MonteCarlo` của `examples/N2/cubature`.

1. Ước lượng $\iint_D e^{-(x^2 + y^2)} \, dA$ trên hình tròn đơn vị $D$, có giá trị đúng là $\pi(1 - e^{-1})$ theo Chương 11. Mở rộng hàm bằng 0 lên $[-1, 1]^2$. Lập bảng các sai số của công thức trung điểm và của phương pháp Monte Carlo với $N = k^2$ điểm, $k = 10, 30, 100, 300, 1000$.
2. Ước lượng $\int_{[0,1]^6} e^{x_1 + \dots + x_6} \, d\mathbf{x} = (e - 1)^6$ bằng công thức trung điểm với $k = 2, \dots, 6$, nên $N = k^6$, và bằng phương pháp Monte Carlo với cùng $N$. Vẽ các sai số tương đối theo $N$ trên thang lôgarit, và ước lượng các hệ số góc. Phương pháp nào thắng, và từ $N$ nào trở đi?
:::

::: exercise exr:mult-fubini-lean {level=2 lean=true}
Trong Mathlib, tích phân là tích phân Lebesgue (@rem:mult-lebesgue), và hình chữ nhật $[a, b] \times [c, d]$ là `Set.Icc a b ×ˢ Set.Icc c d`. Cho `f : ℝ × ℝ → ℝ` liên tục. Hãy chứng minh trong Lean rằng tích phân của `f` trên hình chữ nhật bằng tích phân lặp, bằng `MeasureTheory.setIntegral_prod`. Sau đó chứng minh rằng hai tích phân lặp bằng nhau, bằng `MeasureTheory.integral_integral_swap`. Trong cả hai trường hợp, trước hết hãy chứng minh rằng `f` khả tích trên hình chữ nhật, vì nó liên tục trên một tập compact.
:::

::: lean exr:mult-fubini-lean
:::

::: exercise exr:mult-basel {level=4 source=beukers1993}
Bài tập này chứng minh $\sum_{n=1}^\infty \frac{1}{n^2} = \frac{\pi^2}{6}$ bằng một tích phân kép, theo Beukers, Calabi và Kolk. Phần 4 dùng định lý đổi biến của Chương 11 (@thm:change-of-variables).

1. Cho $0 < a < 1$. Khai triển $\frac{1}{1 - xy}$ thành chuỗi hình học và chứng minh rằng $\iint_{[0,a]^2} \frac{dA}{1 - xy} = \sum_{n=1}^\infty \frac{a^{2n}}{n^2}$. Cho $a \to 1$ để được $\iint_{[0,1]^2} \frac{dA}{1 - xy} = \sum_{n \ge 1} \frac{1}{n^2}$ như một tích phân suy rộng.
2. Tương tự, chứng minh rằng $\iint_{[0,1]^2} \frac{dA}{1 - x^2 y^2} = \sum_{k \ge 0} \frac{1}{(2k + 1)^2}$.
3. Chứng minh rằng $\sum_{n \ge 1} \frac{1}{n^2} = \frac43 \sum_{k \ge 0} \frac{1}{(2k + 1)^2}$.
4. Cho $T$ là tam giác mở $u > 0$, $v > 0$, $u + v < \pi/2$. Chứng minh rằng $\Phi(u, v) = \big( \frac{\sin u}{\cos v}, \frac{\sin v}{\cos u} \big)$ ánh xạ $T$ một đối một lên hình vuông mở $(0, 1)^2$, và rằng định thức Jacobi của nó bằng $1 - x^2 y^2$ tại điểm ảnh $(x, y)$. Suy ra $\iint_{[0,1]^2} \frac{dA}{1 - x^2 y^2}$ là diện tích của $T$, bằng $\pi^2/8$.
5. Suy ra $\sum_{n \ge 1} \frac{1}{n^2} = \frac{\pi^2}{6}$.
:::

## Cùng trao đổi

- Trong @exr:mult-iterated-differ, hai tích phân lặp của cùng một hàm khác nhau. Giả thiết nào của @thm:fubini-box không thỏa mãn? Hãy trao đổi về việc một chương trình chỉ tính các tích phân lặp có thể cho một đáp số sai mà không có cảnh báo nào.
- Tập các điểm của hình vuông có cả hai tọa độ hữu tỉ không có diện tích theo nghĩa của chương này (@pit:mult-not-jordan), nhưng nó là một tập đếm được. Hãy thảo luận xem nó có nên có diện tích 0 hay không, và @rem:mult-lebesgue nói gì về điều này.
- Công thức trung điểm tích cần $k^n$ điểm trong số chiều $n$, còn Monte Carlo cần khoảng $\sigma^2 / \varepsilon^2$ điểm để có sai số chuẩn $\varepsilon$, trong mọi số chiều. Hãy trao đổi về số chiều mà từ đó Monte Carlo bắt đầu thắng.
- Hãy dạy một người bạn cách đổi thứ tự lấy tích phân trong @ex:mult-order-swap. Vẽ miền, cắt nó trước bằng các đường thẳng đứng rồi bằng các đường nằm ngang, và đọc các cận mới từ hình vẽ.
- Một dự án nhỏ: viết một chương trình phủ một miền của mặt phẳng bằng một lưới các hình vuông nhỏ và cộng diện tích của các hình vuông có tâm nằm trong miền. Dùng nó để ước lượng diện tích của hình tròn đơn vị và của miền nằm giữa $y = x^2$ và $y = 2 - x^2$, và cho thấy sai số giảm như thế nào khi các hình vuông nhỏ đi.

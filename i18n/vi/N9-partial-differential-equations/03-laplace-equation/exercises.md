---
title: "Bài tập"
source: content/N9-partial-differential-equations/03-laplace-equation/exercises.md
source_hash: "3726bd1e"
translator: agent
reviewed_by: ""
---

::: exercise exr:plp-which {level=1}
Hàm nào trong các hàm sau là điều hòa? Tính toán tử Laplace của mỗi hàm.

1. $x^3 - 3xy^2$ trên $\mathbb{R}^2$.
2. $e^{2x} \sin y$ trên $\mathbb{R}^2$.
3. $x^2 + y^2 - 2z^2$ trên $\mathbb{R}^3$.
4. $|x|^{-2}$ trên $\mathbb{R}^4 \setminus \{0\}$.
5. $|x|^{-1}$ trên $\mathbb{R}^2 \setminus \{0\}$.
:::

::: exercise exr:plp-constant {level=1}
Tìm hằng số $a$ sao cho $x^2 + y^2 + az^2$ điều hòa trên $\mathbb{R}^3$. Với những $a$ nào thì hàm này điều hòa dưới?
:::

::: exercise exr:plp-mean {level=1}
Tìm trung bình của $x^2 + 3y$ trên mặt cầu đơn vị của $\mathbb{R}^3$ mà không tính tích phân. Sau đó tìm trung bình của hàm này trên mặt cầu tâm $(1, 2, 0)$ bán kính $2$.
:::

::: exercise exr:plp-max-disc {level=1}
Tìm cực đại và cực tiểu của $x^2 - y^2$ trên hình tròn đơn vị đóng, cùng mọi điểm mà tại đó chúng đạt được.
:::

::: exercise exr:plp-radial {level=2}
Chứng minh @prop:plp-radial.

1. Suy ra @eq:plp-radial-laplacian.
2. Tính $\frac{d}{dr} \big( r^{n-1} \varphi'(r) \big)$, rồi tìm mọi $\varphi$.
:::

::: exercise exr:plp-square-harmonic {level=2}
Cho $u$ và $u^2$ điều hòa trên một tập mở liên thông $U$. Chứng minh rằng $u$ là hằng. Điều gì đúng nếu $U$ không liên thông?
:::

::: exercise exr:plp-ball-source {level=2}
Cho $-\Delta u = 1$ trên hình cầu đơn vị của $\mathbb{R}^n$ và $u = 0$ trên biên, với $u$ liên tục trên hình cầu đóng. Dùng @prop:plp-bound để chặn $u$ từ trên và từ dưới. Sau đó tìm $u$.
:::

::: exercise exr:plp-gradient-subharmonic {level=2}
Cho $u$ điều hòa trên $U$. Chứng minh rằng $|\nabla u|^2$ là điều hòa dưới. Trên một tập $U$ liên thông, $|\nabla u|$ có thể có cực đại ở đâu, nếu $u$ không afin?
:::

::: exercise exr:plp-positive {level=2}
Cho $u$ điều hòa trên $\mathbb{R}^n$ với $u > 0$. Chứng minh rằng $u$ là hằng. Suy ra rằng một hàm điều hòa trên $\mathbb{R}^n$ bị chặn trên là hằng.
:::

::: exercise exr:plp-gradient {level=3}
Chứng minh chặn $|\nabla u(x)| \le \frac{n}{r} \max_{\partial B(x, r)} |u|$ của @prop:plp-gradient bằng định lý divergence.

1. Với một vectơ đơn vị $e$, hãy áp dụng tính chất giá trị trung bình cho $e \cdot \nabla u$, rồi biến tích phân trên hình cầu thành một tích phân trên mặt cầu.
2. Giữ lại thừa số $|e \cdot \nu|$, và tìm hằng số tốt hơn $\frac{3}{2r}$ khi $n = 3$.
:::

::: exercise exr:plp-polynomial {level=3}
Cho $u$ điều hòa trên $\mathbb{R}^n$ với $|u(x)| \le C(1 + |x|)^k$ với mọi $x$, trong đó $k \ge 0$ là một số nguyên. Chứng minh rằng $u$ là một đa thức bậc không quá $k$.
:::

::: exercise exr:plp-removable {level=3}
Cho $n \ge 2$, và cho $u$ điều hòa và bị chặn khi $0 < |x| < R$. Chứng minh rằng $u$ thác triển được thành một hàm điều hòa trên $B(0, R)$. Bạn có thể dùng sự kiện bài toán Dirichlet trong một hình cầu có nghiệm với dữ kiện liên tục (N5 khi $n = 2$, Chương 4 với mọi $n$).

1. Cho $0 < \rho < R$, và cho $h$ là nghiệm của bài toán trong $B(0, \rho)$ với $h = u$ trên mặt cầu. So sánh $u - h$ với một bội nhỏ của một hàm điều hòa xuyên tâm bằng $0$ khi $|x| = \rho$.
2. Chứng minh dùng giả thiết $u$ bị chặn ở đâu? Điều kiện yếu hơn nào là đủ khi $n \ge 3$?
:::

::: exercise exr:plp-exterior {level=3}
Cho $E = \{ x \in \mathbb{R}^n : |x| > 1 \}$.

1. Với mỗi $n \ge 2$, tìm một hàm điều hòa trên $E$, liên tục trên $\bar E$, bằng $0$ khi $|x| = 1$ và không đồng nhất bằng $0$.
2. Cho $n \ge 3$. Chứng minh rằng với các giá trị cho trước trên $|x| = 1$ có nhiều nhất một nghiệm thỏa mãn $u(x) \to 0$ khi $|x| \to \infty$.
3. Cho $n = 2$. Chứng minh rằng có nhiều nhất một nghiệm bị chặn.
:::

::: exercise exr:plp-corner {level=3}
Cho $Q = (0, 1)^2$ và $u(x, y) = -xy$.

1. Chứng minh rằng $u$ điều hòa, đạt cực đại trên $\bar Q$ tại góc $0$, với $u < u(0)$ trong $Q$, và mọi đạo hàm theo hướng tại $0$ đều bằng $0$.
2. Chứng minh rằng không có hình cầu mở nào trong $Q$ có $0$ nằm trên biên của nó.
3. Cho $S$ là hình quạt $0 < r < 1$, $0 < \theta < \alpha$ trong tọa độ cực, với $\alpha < \pi$. Tìm một hàm điều hòa trên $S$ cho thấy cùng sự thất bại đó tại $0$.
:::

::: exercise exr:plp-harnack-1887 {level=4 source=harnack1887}
Trong cuốn sách năm 1887 về thế lôgarit, Harnack chứng minh bất đẳng thức của ông trong mặt phẳng. Cho $u$ điều hòa khi $|z| < R$, và viết $q(r) = \frac{R + r}{R - r}$.

1. Cho $u \ge 0$. Dùng công thức Poisson của N5 (@thm:harm-poisson-formula) để chứng minh rằng $\frac{1}{q(r)} u(0) \le u(z) \le q(r) u(0)$ khi $|z| = r < R$.
2. Cho $m \le u \le M$ khi $|z| < R$. Áp dụng phần 1 cho $M - u$ và $u - m$, rồi chứng minh rằng
$$ \max_{|z| \le r} u - \min_{|z| \le r} u \le \frac{2r}{R + r} (M - m) . $$
3. Cho $u$ điều hòa trên $\mathbb{R}^2$, và gọi $\omega(R)$ là hiệu giữa cận trên đúng và cận dưới đúng của nó khi $|z| < R$. Chứng minh rằng $u$ là hằng nếu $\omega(R)/R$ không luôn lớn hơn một số dương nào đó khi $R \to \infty$.
:::

::: exercise exr:plp-hopf-1952 {level=4 source=hopf1952}
Bài báo năm 1952 của Hopf xét các phương trình có hệ số biến thiên. Cho $Lu = \sum_{i,j} a_{ij} u_{x_i x_j} + \sum_i b_i u_{x_i}$ với các hàm $a_{ij} = a_{ji}$ và $b_i$ trên $U$. Giả sử có các hằng số $0 < \lambda \le \Lambda$ và $\beta \ge 0$ sao cho $\lambda |\xi|^2 \le \sum a_{ij}(x) \xi_i \xi_j \le \Lambda |\xi|^2$ và $|b(x)| \le \beta$ với mọi $x \in U$ và $\xi \in \mathbb{R}^n$.

1. Chứng minh rằng $Lw > 0$ trên $U$ loại trừ khả năng $w$ có một cực đại địa phương trong $U$.
2. Với hàm $v$ của @eq:plp-barrier, hãy tìm một $\alpha$ sao cho $Lv > 0$ khi $\frac{R}{2} < |x| < R$. Suy ra @thm:plp-hopf với $Lu \ge 0$ thay cho $\Delta u \ge 0$.
3. Cho $U$ liên thông, $u$ thuộc lớp $C^2$ với $Lu \ge 0$, và giả sử $u$ đạt cực đại trên $U$ tại một điểm của $U$. Chứng minh rằng $u$ là hằng. Chứng minh này không dùng các giá trị trung bình.
:::

::: exercise exr:plp-best-factor {level=2 compute=true}
Dùng @alg:plp-relax cho hình vuông có một cạnh nóng, với ngưỡng sai số $10^{-10}$. Với $N = 8, 16, 32$, hãy thử các thừa số $\omega = 1.00, 1.01, \dots, 1.99$ và tìm thừa số cần ít lượt quét nhất. Thừa số tốt nhất và số lượt quét thay đổi thế nào theo $N$? So sánh $\frac{2}{\omega} - 1$ với $\sin \frac{\pi}{N}$.
:::

::: exercise exr:plp-lean-add {level=1 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng tổng của hai hàm điều hòa trên một tập $U \subseteq \mathbb{R}^3$ là điều hòa trên $U$. Dùng `InnerProductSpace.HarmonicOnNhd.add`.
:::

## Cùng trao đổi

- Chương này có ba chứng minh của nguyên lý cực đại: bằng các giá trị trung bình, bằng $\varepsilon |x|^2$, và bằng vành khăn của Hopf. Chứng minh nào vẫn đứng vững cho $\Delta u + u_{x_1} = 0$, hay cho $\Delta u + u = 0$?
- Một bản đồ cho biết nhiệt độ trung bình của mỗi vùng. Nhiệt độ thực có thể điều hòa không, nếu một vùng nóng hơn mọi vùng láng giềng của nó? Bản đồ có thể cho biết gì về các nguồn nhiệt?
- Hãy giảng tính chất giá trị trung bình cho một người chỉ biết về số trung bình. Bắt đầu với lưới của @sec:plp-discrete và $N = 2$.
- Dự án: sửa chương trình để hình vuông có một lỗ được giữ ở nhiệt độ $1$. Kiểm tra nguyên lý cực đại rời rạc, và tìm xem thừa số tốt nhất thay đổi thế nào.

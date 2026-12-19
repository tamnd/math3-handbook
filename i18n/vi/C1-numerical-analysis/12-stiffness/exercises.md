---
title: "Bài tập"
source: content/C1-numerical-analysis/12-stiffness/exercises.md
source_hash: "e998a388"
translator: agent
reviewed_by: ""
---

::: exercise exr:stf-three-r {level=1}
Tìm hàm ổn định $R(z)$ của phương pháp Euler hiện, phương pháp Euler ẩn và phương pháp hình thang, từ chính các phương pháp và từ các bảng của chúng với @eq:stf-stability-function.
:::

::: exercise exr:stf-euler-step {level=1}
Áp dụng phương pháp Euler hiện cho $y' = -100 \, y$. Tìm bước $h$ lớn nhất để nghiệm tính được không tăng, và bước lớn nhất để nó không đổi dấu.
:::

::: exercise exr:stf-ab2-poly {level=1}
Viết đa thức ổn định $\rho(\zeta) - z \sigma(\zeta)$ của AB2, và tìm các nghiệm của nó với $z = -1$. Điểm $z = -1$ có nằm trong miền của AB2 không?
:::

::: exercise exr:stf-midpoint {level=1}
Phương pháp trung điểm hiện $y_1 = y_0 + h f(t_0 + \frac{1}{2} h, y_0 + \frac{1}{2} h f(t_0, y_0))$ có A-ổn định không? Công thức trung điểm ẩn của @sec:stf-implicit-rk có A-ổn định không?
:::

::: exercise exr:stf-rk4-r {level=2}
Tính $R(z)$ của RK4 từ bảng của nó với @eq:stf-stability-function. Sau đó tìm đầu trái của khoảng ổn định của nó trên trục thực, chính xác đến ba chữ số.
:::

::: exercise exr:stf-trapezoid-l {level=2}
Chứng tỏ rằng phương pháp hình thang là A-ổn định nhưng không L-ổn định. Áp dụng nó cho $y' = -10^{4} (y - \cos t) - \sin t$ với $y(0) = 2$ và $h = 0.1$, và mô tả sai số trong năm bước đầu.
:::

::: exercise exr:stf-am1-locus {level=2}
Tìm quỹ tích biên của AM1, tức phương pháp Euler ẩn xem như một phương pháp đa bước một bước. Miền ổn định tuyệt đối nằm ở phía nào của đường cong?
:::

::: exercise exr:stf-bdf2-a-stable {level=2}
Chứng tỏ rằng quỹ tích biên của BDF2 thỏa $\operatorname{Re} z(\theta) = (1 - \cos \theta)^{2}$. Dùng @prop:stf-boundary-locus để kết luận rằng BDF2 là A-ổn định.
:::

::: exercise exr:stf-gauss-one {level=2}
Tìm phương pháp Gauss một nấc từ @def:stf-collocation, và chứng tỏ rằng nó là công thức trung điểm ẩn. Bậc của nó là bao nhiêu?
:::

::: exercise exr:stf-rk4-robertson {level=2}
Tại $t = 40$, nghiệm của @eq:stf-robertson là $y \approx (0.7158, \, 9.186 \cdot 10^{-6}, \, 0.2842)$. Viết ma trận Jacobi tại đó và tìm các trị riêng của nó. Ước lượng bước ổn định lớn nhất của RK4, và số bước RK4 trên $[0, 40]$ nếu bước này đúng trên toàn khoảng.
:::

::: exercise exr:stf-robertson-compute {level=2 compute=true}
Dùng `Radau`, `BDF2`, `Robertson`, `RobertsonJac` từ `examples/C1/stiff/` và `DoPri` từ `examples/C1/ode/`.

1. Giải @eq:stf-robertson trên $[0, 40]$ bằng Radau IIA và BDF2 với các dung sai tương đối $10^{-6}$ và $10^{-8}$, và bằng Dormand-Prince với $10^{-6}$. Ghi lại số bước, số lần tính và số bước bị loại.
2. Giải thích bằng bậc của mỗi phương pháp ẩn vì sao số bước của nó thay đổi theo dung sai như vậy.
:::

::: exercise exr:stf-explicit-bound {level=3}
@thm:stf-explicit-not-a-stable nói rằng miền của một phương pháp Runge-Kutta hiện là bị chặn. Hãy định lượng điều này: nếu một phương pháp hiện $s$ nấc với bậc ít nhất 1 ổn định trên khoảng thực $[-\beta, 0]$ thì $\beta \le 2 s^{2}$. Chứng tỏ rằng $R(z) = T_s(1 + z/s^{2})$ đạt chặn này, với $T_s$ là đa thức Chebyshev.
:::

::: exercise exr:stf-pade {level=3}
Chứng tỏ rằng hàm ổn định của một phương pháp collocation $s$ nấc là một hàm hữu tỉ với các bậc không quá $s$ trên $s$. Chứng tỏ rằng với phương pháp Gauss, nó là xấp xỉ Padé của $e^{z}$ với các bậc $s$ và $s$, và với Radau IIA, nó là xấp xỉ với các bậc $s - 1$ và $s$.
:::

::: exercise exr:stf-barrier-two {level=3}
Chứng minh @thm:stf-second-barrier với $k = 2$ bằng tay. Chứng tỏ rằng các phương pháp 2 bước ẩn có bậc ít nhất 3 là $\rho(\zeta) = (\zeta - 1)(\zeta - a)$, $\sigma(\zeta) = \frac{1}{12} ((5 + a) \zeta^{2} + 8 (1 - a) \zeta - (1 + 5 a))$, và không phương pháp nào có tính ổn định không trong số đó là A-ổn định.
:::

::: exercise exr:stf-bdf3-angle {level=3}
Tính góc $\alpha$ của BDF3 từ quỹ tích biên của nó. Tìm giá trị $\theta$ tại đó $\lvert \arg(-z(\theta)) \rvert$ nhỏ nhất, và điểm $z$ tại đó.
:::

::: exercise exr:stf-dahlquist {level=4 source=dahlquist1963}
Đọc bài báo năm 1963 của Dahlquist. So sánh chứng minh rào cản thứ hai của ông với sáu bước của @sec:stf-second-barrier, và tìm chỗ ông dùng một tính chất của các hàm có phần thực dương.
:::

::: exercise exr:stf-order-stars {level=4 source=wanner1978}
Đọc cách Wanner, Hairer và Nørsett dùng sao bậc để quyết định xấp xỉ Padé nào của $e^{z}$ là A-ổn định. Giải thích lập luận của họ cho xấp xỉ có tử bậc 0 và mẫu bậc 3, và vẽ sao bậc của nó.
:::

## Cùng trao đổi

- @fig:stf-opening cho thấy cặp hiện lấy 30217 bước trên một nghiệm trơn. Bạn sẽ giải thích thế nào cho một đồng nghiệp vì sao một dung sai nhỏ hơn không sửa được điều này?
- Rào cản thứ hai đúng với các phương pháp đa bước nhưng không đúng với các phương pháp Runge-Kutta ẩn. Các phương pháp Runge-Kutta trả giá gì cho tính A-ổn định với bậc cao?
- Phương pháp hình thang có phải là một lựa chọn tốt cho một bài toán cứng không? Khi nào việc nó không L-ổn định trở nên quan trọng?
- Dự án nhỏ: thêm điều khiển cỡ bước và việc đổi bậc từ BDF1 đến BDF5 vào chương trình BDF. So sánh nó với Radau IIA trên bài toán Robertson và trên phương trình nhiệt @eq:stf-heat với $N = 100$.

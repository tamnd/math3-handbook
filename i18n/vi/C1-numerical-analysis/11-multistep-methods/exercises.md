---
title: "Bài tập"
source: content/C1-numerical-analysis/11-multistep-methods/exercises.md
source_hash: "b36344b1"
translator: agent
reviewed_by: ""
---

::: exercise exr:lmm-ab2 {level=1}
Dẫn ra các hệ số của AB2 từ @eq:lmm-ab: nội suy $f$ tại $t_n$ và $t_{n + 1}$ rồi lấy tích phân trên $[t_{n + 1}, t_{n + 2}]$. Sau đó tính $\gamma_2$ của @prop:lmm-adams-coefficients.
:::

::: exercise exr:lmm-am-polys {level=1}
Viết $\rho$ và $\sigma$ cho AM2 và AM3, và kiểm tra rằng cả hai phương pháp đều nhất quán.
:::

::: exercise exr:lmm-consistency-three {level=1}
Phương pháp nào sau đây là nhất quán, và phương pháp nào có tính ổn định không?

1. $y_{n + 2} - y_n = 2h f_{n + 2}$.
2. $y_{n + 3} - y_n = 3h f_{n + 1}$.
3. $y_{n + 2} - 2 y_{n + 1} + y_n = h (f_{n + 1} - f_n)$.
:::

::: exercise exr:lmm-bdf2-roots {level=1}
Tìm các nghiệm của $\rho$ cho BDF2. Giải hệ thức truy hồi của BDF2 cho $y' = 0$ với $y_0 = 1$ và $y_1 = 1 + \varepsilon$, và tìm giới hạn của $y_n$.
:::

::: exercise exr:lmm-leapfrog-order {level=2}
Tính $C_0, \dots, C_3$ cho công thức trung điểm hiện $y_{n + 2} - y_n = 2h f_{n + 1}$. Cho biết bậc và hằng số sai số của nó, và xét xem nó có tính ổn định không.
:::

::: exercise exr:lmm-error-constants {level=2}
Tính các hằng số sai số của AB2 và AM2 từ @eq:lmm-constants, và dùng chúng để giải thích thừa số 5 giữa hai đường bậc 2 trong @fig:lmm-adams-errors.
:::

::: exercise exr:lmm-double-root {level=2}
Tìm nghiệm tổng quát của $x_{n + 2} - 2 x_{n + 1} + x_n = 0$, và nghiệm với $x_0 = 1$, $x_1 = 1.1$. Sau đó giải thích vì sao phương pháp với $\rho(\zeta) = (\zeta - 1)^{2}$ không thể hội tụ.
:::

::: exercise exr:lmm-milne-stable {level=2}
Chứng minh rằng phương pháp Milne-Simpson có tính ổn định không. Sau đó tìm hai nghiệm của $\rho(\zeta) - h \lambda \sigma(\zeta)$ đến cấp một theo $h \lambda$.
:::

::: exercise exr:lmm-pece2 {level=2}
Thực hiện một bước PECE với AB2 và AM2 cho $y' = -y$, $h = 0.1$, $y_0 = 1$, $y_1 = e^{-0.1}$. So sánh ước lượng Milne @eq:lmm-milne với sai số thật của $y_2$.
:::

::: exercise exr:lmm-bdf3 {level=2}
Dẫn ra BDF3 từ @eq:lmm-bdf, và kiểm tra bằng @eq:lmm-constants rằng nó có bậc 3 và hằng số sai số $-\frac{1}{4}$.
:::

::: exercise exr:lmm-barrier-compute {level=2 compute=true}
Dùng `New`, `Order`, `ErrorConstant`, `RootCondition`, `AdamsMoulton` và `BDF` trong `examples/C1/multistep/`.

1. Tìm bậc và hằng số sai số của $y_{n + 3} - y_n = \frac{3h}{8} (f_{n + 3} + 3 f_{n + 2} + 3 f_{n + 1} + f_n)$.
2. Giải các điều kiện bậc cho phương pháp ẩn ba bước bậc 6 và phương pháp hiện bốn bước bậc 7 bằng phân số chính xác, và kiểm tra rằng không phương pháp nào trong hai phương pháp này có tính ổn định không.
3. Tìm bậc của AM5 (4 bước) và BDF4, và kiểm tra rằng cả hai thỏa mãn rào cản.
:::

::: exercise exr:lmm-repeated-root {level=3}
Chứng minh @thm:lmm-difference-equation mà không dùng dạng Jordan. Chứng minh rằng $n^{l} \zeta^{n}$ là nghiệm của @eq:lmm-difference khi $\zeta$ là một nghiệm bội $m > l$, và rằng $k$ dãy này độc lập tuyến tính.
:::

::: exercise exr:lmm-explicit-two {level=3}
Chứng minh rằng trong các phương pháp hiện hai bước có đúng một phương pháp bậc 3, là phương pháp của @prop:lmm-unstable-example, và rằng mọi phương pháp hiện hai bước có tính ổn định không thì có bậc không quá 2.
:::

::: exercise exr:lmm-wrong-equation {level=3}
Cho $\rho(1) = 0$, cho $\rho$ thỏa mãn điều kiện nghiệm và cho $\sigma(1) \ne 0$. Chứng minh rằng phương pháp $(\rho, \sigma)$ hội tụ đến nghiệm của $y' = K f(t, y)$ với $K = \sigma(1)/\rho'(1)$, và áp dụng điều này cho $y_{n + 2} - y_n = h f_{n + 1}$.
:::

::: exercise exr:lmm-leapfrog {level=3}
Áp dụng công thức trung điểm hiện cho $y' = -y$, $y(0) = 1$. Tìm các nghiệm $\zeta_1, \zeta_2$ của $\zeta^{2} + 2h \zeta - 1$, chứng minh rằng $\zeta_2 \approx -e^{h}$, và giải thích vì sao nghiệm tính được dao động với biên độ tăng như $e^{t}$. Kiểm tra điều này bằng chương trình Go với $h = 0.01$ đến $t = 20$.
:::

::: exercise exr:lmm-dahlquist {level=4 source=dahlquist1956}
Đọc chứng minh rào cản bậc trong bài báo của Dahlquist. Thực hiện chứng minh tổng quát đã phác thảo trong @sec:lmm-first-barrier, kể cả dấu của các hệ số của $z / \log \frac{1 + z}{1 - z}$.
:::

::: exercise exr:lmm-adams-history {level=4 source=bashforth1883}
Adams giải thích phương pháp của mình trong một cuốn sách năm 1883 của Bashforth về các giọt chất lỏng. Hãy tìm xem ông đã dùng bậc nào và khởi động phương pháp ra sao, và so sánh các công thức của ông với dạng sai phân lùi của các phương pháp Adams trong [@hairer1993, Chapter III].
:::

## Cùng trao đổi

- Phương pháp của @fig:lmm-opening có sai số địa phương nhỏ hơn AB2, nhưng nó vẫn thất bại. Bạn sẽ giải thích điều này thế nào cho một người tin vào bậc của phương pháp?
- Tính ổn định không chỉ phụ thuộc vào $\rho$, còn bậc phụ thuộc vào $\rho$ và $\sigma$. Vì sao rào cản vẫn liên quan đến cả hai?
- Một đồng nghiệp chạy phương pháp Milne-Simpson trên một bài toán có các nghiệm tắt dần và thấy các dao động dữ dội ở cuối lần chạy. Bạn sẽ đề nghị gì?
- Dự án nhỏ: viết một chương trình Adams PECE có điều khiển cỡ bước bằng mẹo Milne và đổi bước bằng nội suy, và so sánh nó với Dormand-Prince trên bài toán Kepler với $e = 0.5$ và $e = 0.9$.

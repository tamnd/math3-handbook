---
title: "Bài tập"
source: content/N9-partial-differential-equations/04-green-poisson/exercises.md
source_hash: "5a00631a"
translator: agent
reviewed_by: ""
---

::: exercise exr:pgn-harmonic {level=1}
Từ @eq:pgn-gradient, hãy tính $\partial_j \partial_i \Phi(x)$ với $x \ne 0$, và chứng minh rằng $\Delta \Phi = 0$ ở đó.
:::

::: exercise exr:pgn-cube-flux {level=1}
Chứng minh rằng thông lượng của $\nabla\Phi$ ra khỏi mặt cầu $\partial B(0, r)$ bằng $-1$. Sau đó tìm thông lượng của nó ra khỏi hình lập phương $(-1, 1)^3$ trong $\mathbb{R}^3$, và ra khỏi một mặt của hình lập phương.
:::

::: exercise exr:pgn-quarter-plane {level=1}
1. Chứng minh rằng hàm $G$ trong @eq:pgn-quarter-plane bằng $0$ trên cả hai trục.
2. Cạnh $x_2 = 0$ của góc phần tư có nhiệt độ $1$, và cạnh $x_1 = 0$ có nhiệt độ $0$. Tìm một hàm điều hòa bị chặn có các giá trị biên này, và giá trị của nó tại $(\sqrt3, 1)$.
:::

::: exercise exr:pgn-center {level=1}
Tìm nhân Poisson $K(0, y)$ của hình cầu $B(0, r)$ tại tâm của nó. Tại $x = 0$, công thức Poisson cho tính chất nào của các hàm điều hòa? Với những $x$ nào thì $K(x, y)$ như nhau với mọi $y$ trên mặt cầu?
:::

::: exercise exr:pgn-shell {level=2}
Một vỏ cầu $a < |x| < b$ trong $\mathbb{R}^3$ có mật độ $1$. Tìm thế vị Newton của nó trong ba miền $|x| \le a$, $a \le |x| \le b$ và $|x| \ge b$. Trường bằng $0$ ở đâu, và mạnh nhất ở đâu?
:::

::: exercise exr:pgn-symmetry {level=2}
Chứng minh @prop:pgn-symmetry.

1. Với phần 2, bỏ đi một hình cầu nhỏ quanh $x$ mà trên đó $G(x, \cdot) > 0$, và dùng nguyên lý cực đại.
2. Với phần 3, áp dụng @eq:pgn-green-second cho $v = G(x, \cdot)$ và $w = G(y, \cdot)$ trên $U$ đã bỏ đi các hình cầu nhỏ quanh $x$ và $y$.
:::

::: exercise exr:pgn-harnack-three {level=2}
Cho $u \ge 0$ điều hòa trên $B(0, 1) \subset \mathbb{R}^3$. Từ công thức Poisson, hãy chứng minh rằng $\frac29 u(0) \le u(x) \le 6 u(0)$ với $|x| = \frac12$. Hãy cho một hàm $u$ đạt được cả hai chặn, và tính giá trị của nó tại cả hai điểm.
:::

::: exercise exr:pgn-half-ball {level=2}
Gọi $B^+$ là phần $x_n > 0$ của hình cầu đơn vị. Cho $u$ liên tục trên $\bar B^+$, điều hòa trên $B^+$, và bằng $0$ khi $x_n = 0$.

1. Thác triển các giá trị của $u$ trên phần cong thành một hàm lẻ $g$ trên mặt cầu. Dùng tích phân Poisson của $g$, chứng minh rằng $u$ thác triển được thành một hàm điều hòa trên hình cầu.
2. Giả sử thêm rằng $\partial_n u = 0$ khi $x_n = 0$. Chứng minh rằng $u = 0$.
:::

::: exercise exr:pgn-half-ball-green {level=2}
Tìm hàm Green của nửa hình cầu $B^+$ trong $\mathbb{R}^3$ bằng phương pháp ảnh. Các điện tích nằm ở đâu, và chúng lớn bao nhiêu?
:::

::: exercise exr:pgn-kelvin {level=3}
Chứng minh @prop:pgn-kelvin. Đặt $\sigma(x) = \frac{x}{|x|^2}$. Tính ma trận $J$ các đạo hàm cấp một của $\sigma$, cùng với $J J^{\mathsf T}$ và $\Delta \sigma$. Sau đó tính $\Delta(|x|^{2-n} \, u(\sigma(x)))$ bằng quy tắc đạo hàm của tích.
:::

::: exercise exr:pgn-half-space {level=3}
Chứng minh @prop:pgn-half-space. Dùng sự kiện $P(x, y)$ bằng một hằng số nhân với $\partial_n \Phi(x - y)$.
:::

::: exercise exr:pgn-exterior-ball {level=3}
Cho $g$ liên tục trên mặt cầu đơn vị của $\mathbb{R}^3$.

1. Chứng minh rằng có nhiều nhất một hàm điều hòa $u$ trên $|x| > 1$ với các giá trị biên $g$ và $u(x) \to 0$ khi $|x| \to \infty$.
2. Dựng hàm đó bằng biến đổi Kelvin, và suy ra @eq:pgn-exterior với $n = 3$ và $r = 1$.
3. Tìm giới hạn của $|x| \, u(x)$ khi $|x| \to \infty$.
:::

::: exercise exr:pgn-punctured-disc {level=3}
1. Chứng minh rằng không có hàm nào liên tục trên hình tròn đơn vị đóng, điều hòa khi $0 < |x| < 1$, bằng $0$ trên đường tròn và bằng $1$ tại tâm.
2. Thay tâm bằng hình tròn nhỏ $|x| \le \delta$, được giữ ở giá trị $1$. Tìm nghiệm khi $\delta < |x| < 1$. Giá trị của nó tại $|x| = \frac12$ bằng bao nhiêu khi $\delta = 10^{-6}$?
:::

::: exercise exr:pgn-exterior-cone {level=3}
Cho $U \subset \mathbb{R}^2$ bị chặn và mở, với $0 \in \partial U$. Dùng tọa độ cực với $-\pi < \theta \le \pi$.

1. Giả sử với các số $\rho, \alpha > 0$ nào đó, tập $U$ không chứa điểm nào có $r < \rho$ và $|\theta| > \pi - \alpha$. Chứng minh rằng $r^s \cos(s\theta)$ là một hàm chắn gần $0$ với một $s$ thích hợp. Vậy $0$ chính quy.
2. Chứng minh rằng chỉ cần $U$ không chứa điểm nào của một đoạn thẳng có đầu mút tại $0$.
:::

::: exercise exr:pgn-green-essay {level=4 source=green1828}
Green làm việc trong không gian với thế $\frac{1}{|x - y|}$ của một điện tích đơn vị. Theo ký hiệu của ta, hàm của ông là $4\pi G$. Ông lấy sự tồn tại của nó từ vật lý: một vật dẫn nối đất bao quanh một điện tích sẽ nhận một điện tích làm cho thế bằng $0$.

1. Cho $\partial U$ trơn, và cho $h_x$ thuộc lớp $C^2$ trên một tập mở quanh $\bar U$. Điện tích trên thành có mật độ $\partial_\nu G(x, y)$ tại $y$. Chứng minh rằng mật độ này không dương ở bất cứ đâu, và tổng điện tích bằng $-1$.
2. Viết @eq:pgn-green-solution cho $u$ điều hòa bằng hàm Green. Công thức đó nói gì về điện tích trên thành?
3. Chứng minh rằng hình cầu thủng $0 < |y| < 1$ không có hàm Green theo nghĩa của @def:pgn-green. Vậy lập luận từ vật lý cần một điều kiện về thành.
:::

::: exercise exr:pgn-perron-1923 {level=4 source=perron1923}
Phương pháp Perron cũng có thể bắt đầu từ phía trên. Với $U$ mở bị chặn và $g$ liên tục trên $\partial U$, gọi $\bar u_g$ là cận dưới đúng của mọi hàm $w$ liên tục trên $\bar U$ và điều hòa trên trên $U$ với $w \ge g$ trên $\partial U$.

1. Chứng minh rằng $\bar u_g = -u_{-g}$, rằng $\bar u_g$ điều hòa, và rằng $u_g \le \bar u_g$.
2. Chứng minh rằng $u_g = \bar u_g$ nếu mọi điểm biên đều chính quy.
3. Chứng minh rằng $u_g = \bar u_g$ cũng đúng trong @ex:pgn-punctured-ball.
:::

::: exercise exr:pgn-ellipsoid-square {level=2 compute=true}
Cho $U$ là ellipsoid có tâm $0$ và các bán trục $1$, $0.8$ và $0.6$, và cho $g(x) = x_1^2$. Dùng @alg:pgn-charges với $k = 25, 50, 100, 200$ điện tích trên ellipsoid lớn gấp $s = 1.5, 2, 3, 4$ lần. Ghi lại sai số lớn nhất trên biên. Sau đó tìm nghiệm đúng dưới dạng $x_1^2 + c \, q(x)$ với một đa thức $q$ bằng $0$ trên $\partial U$, và ghi lại sai số lớn nhất ở bên trong.
:::

::: exercise exr:pgn-lean-radial {level=1 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng $w(r) = \frac1r$ thỏa mãn $w'' + \frac2r w' = 0$ với $r > 0$. Đây là phương trình của các hàm điều hòa xuyên tâm trong $\mathbb{R}^3$.
:::

## Cùng trao đổi

- Hàm Green đối xứng: một nguồn tại $x$ làm ấm $y$ đúng bằng một nguồn tại $y$ làm ấm $x$. Điều này có hợp lý với một điểm nằm trong một vịnh hẹp không? Bạn sẽ nói gì với một người không tin điều đó?
- Máy tính có thể giải bài toán Dirichlet cho hầu hết mọi miền. Vậy công thức Poisson vẫn còn có ích gì?
- Hãy giảng phương pháp ảnh cho một người bằng một tấm gương và một ngọn đèn. Tấm gương cho thấy đúng điều gì, và bức tranh sai ở đâu?
- Dự án: mở rộng chương trình cho một hình lập phương, và đặt các điện tích ở ngoài các đỉnh và các cạnh của nó. Sai số trên biên thay đổi thế nào, và nó lớn nhất ở đâu?

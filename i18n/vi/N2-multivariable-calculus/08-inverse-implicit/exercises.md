---
title: Bài tập
source: content/N2-multivariable-calculus/08-inverse-implicit/exercises.md
source_hash: "ff2cb6e5"
translator: agent
reviewed_by: ""
---

::: exercise exr:inv-exp-map {level=1}
Cho $\mathbf{f}(x, y) = (e^x \cos y, \ e^x \sin y)$, hàm mũ phức $z \mapsto e^z$ được viết theo các tọa độ thực.

1. Tính $D\mathbf{f}(x, y)$ và chứng tỏ rằng $\det D\mathbf{f}(x, y) = e^{2x}$, nên $\mathbf{f}$ là một vi phôi địa phương tại mọi điểm của mặt phẳng.
2. Chứng tỏ rằng $\mathbf{f}$ không là đơn ánh trên $\mathbb{R}^2$.
3. Cho $\mathbf{g}$ là ánh xạ ngược địa phương của $\mathbf{f}$ gần $\mathbf{f}(0, \pi/2) = (0, 1)$ với $\mathbf{g}(0, 1) = (0, \pi/2)$. Tìm $D\mathbf{g}(0, 1)$.
:::

::: exercise exr:inv-implicit-apply {level=1}
Với mỗi phương trình và điểm sau, hãy xác định xem định lý hàm ẩn có xác định $y$ như một hàm $\varphi$ thuộc lớp $C^1$ của $x$ gần điểm đó hay không. Nếu có, tìm $\varphi'$ tại điểm đó.

1. $x^3 + y^3 - 3xy = 0$ tại $(\tfrac32, \tfrac32)$.
2. $x^3 + y^3 - 3xy = 0$ tại $(0, 0)$.
3. $x e^y + y = 0$ tại $(0, 0)$.
:::

::: exercise exr:inv-regular-values {level=1}
Cho $F(x, y) = x^2 - y^2$.

1. Tìm các điểm tới hạn và các giá trị tới hạn của $F$. Những giá trị nào là chính quy?
2. Phác họa các tập mức $F = 1$, $F = 0$ và $F = -1$. Tập nào trong số đó là một đường cong trơn tại mỗi điểm của nó?
3. Tìm không gian tiếp xúc của tập mức $F = 1$ tại $(\sqrt2, 1)$.
:::

::: exercise exr:inv-contraction-practice {level=1}
Cho $\mathbf{g}(x, y) = \big(\tfrac14(1 + \cos y), \ \tfrac14 \sin x + \tfrac12\big)$.

1. Chứng tỏ rằng $\lVert D\mathbf{g}(x, y) \rVert \le \tfrac14$ tại mọi điểm, nên $\mathbf{g}$ là một ánh xạ co của $\mathbb{R}^2$.
2. Tính $\mathbf{x}_1$ và $\mathbf{x}_2$ từ $\mathbf{x}_0 = (0, 0)$.
3. @eq:inv-contraction-error đòi hỏi bao nhiêu bước để sai số nhỏ hơn $10^{-6}$?
:::

::: exercise exr:inv-newton-one-step {level=1}
Với hệ $x^2 + y^2 = 4$, $xy = 1$ của @ex:inv-newton-circle:

1. Thực hiện một bước Newton từ $(2, 0)$.
2. Giải thích vì sao phương pháp Newton không thể xuất phát tại $(1, 1)$. Các đường tròn $x^2 + y^2 = r^2$ và các hyperbol $xy = c$ gặp nhau thế nào trên đường thẳng $y = x$?
:::

::: exercise exr:inv-second-derivative {level=2}
Cho $F$ thuộc lớp $C^2$, với $F(a, b) = 0$ và $F_y(a, b) \ne 0$, và cho $\varphi$ là hàm ẩn của @thm:implicit-function-two-variables.

1. Chứng tỏ rằng $\varphi$ thuộc lớp $C^2$, và rằng
$$ \varphi'' = -\frac{F_{xx} F_y^2 - 2F_{xy} F_x F_y + F_{yy} F_x^2}{F_y^3} , $$
với các đạo hàm riêng được lấy tại $(x, \varphi(x))$.
2. Kiểm tra công thức với đường tròn $x^2 + y^2 = 1$ tại $(0.6, 0.8)$.
:::

::: exercise exr:inv-not-c1 {level=2}
Cho $f(x) = x + 2x^2 \sin(1/x)$ với $x \ne 0$ và $f(0) = 0$.

1. Chứng tỏ rằng $f$ khả vi trên $\mathbb{R}$ và $f'(0) = 1$.
2. Chứng tỏ rằng $f'(1/(2\pi k)) = -1$ và $f'(1/((2k + 1)\pi)) = 3$ với mỗi số nguyên dương $k$.
3. Chứng tỏ rằng $f$ không là đơn ánh trên bất kỳ khoảng $(-\delta, \delta)$ nào. Giả thiết nào của @thm:inverse-function không thỏa mãn?
:::

::: exercise exr:inv-polar-inverse {level=2}
Cho $\mathbf{P}(r, \theta) = (r\cos\theta, r\sin\theta)$ là ánh xạ tọa độ cực (@def:polar-map).

1. Dùng @prop:inverse-derivative-rn để tìm các đạo hàm riêng của $r$ và $\theta$ theo $x$ và $y$, biểu diễn qua $x$, $y$ và $r$.
2. Kiểm tra $\partial r/\partial x$ bằng cách lấy đạo hàm $r = \sqrt{x^2 + y^2}$.
3. Chứng tỏ rằng $\partial \theta / \partial x$ không bằng $1/(\partial x / \partial \theta)$, và giải thích vì sao.
:::

::: exercise exr:inv-space-curve {level=2}
Các mặt $x^2 + y^2 + z^2 = 3$ và $x^2 - y^2 + z = 1$ cắt nhau theo một đường cong đi qua $(1, 1, 1)$.

1. Chứng tỏ rằng $(1, 1, 1)$ là một điểm chính quy của $\mathbf{F}(x, y, z) = (x^2 + y^2 + z^2, \ x^2 - y^2 + z)$.
2. Tìm tiếp tuyến của đường cong tại $(1, 1, 1)$.
3. Những biến nào có thể dùng làm tham số của đường cong gần $(1, 1, 1)$? Tìm $dy/dx$ và $dz/dx$ tại đó.
:::

::: exercise exr:inv-one-variable {level=2}
Cho $f \colon \mathbb{R} \to \mathbb{R}$ thuộc lớp $C^1$ với $f'(x) \ne 0$ với mọi $x$. Chứng tỏ rằng $f$ là đơn ánh, $f(\mathbb{R})$ là một khoảng mở $J$, và $f$ là một vi phôi từ $\mathbb{R}$ lên $J$. So sánh với @exr:inv-exp-map: vì sao lập luận không đúng trong mặt phẳng?
:::

::: exercise exr:inv-cusp {level=2}
Cho $\mathbf{f}(x, y) = (x, \ y^3 + xy)$.

1. Tìm tập mà trên đó $\det D\mathbf{f} = 0$. Phác họa tập đó.
2. Với $t > 0$, tìm ba điểm có ảnh $(-t^2, 0)$. Suy ra rằng $\mathbf{f}$ không là đơn ánh trên bất kỳ hình tròn nào quanh gốc tọa độ.
3. Chứng tỏ rằng $\mathbf{f}$ là đơn ánh trên nửa mặt phẳng $x > 0$.
:::

::: exercise exr:inv-perturbation {level=2}
Cho $A$ là một ma trận khả nghịch cỡ $n \times n$, và cho $N$ là một ma trận cỡ $n \times n$ với $\lVert A^{-1} \rVert \, \lVert N - A \rVert \le \theta < 1$.

1. Chứng tỏ rằng $N$ khả nghịch và $\lVert N^{-1} \rVert \le \lVert A^{-1} \rVert / (1 - \theta)$.
2. Chứng tỏ rằng $\lVert N^{-1} - A^{-1} \rVert \le \lVert A^{-1} \rVert^2 \, \lVert N - A \rVert / (1 - \theta)$. Suy ra rằng ánh xạ $M \mapsto M^{-1}$ liên tục trên tập các ma trận khả nghịch.
:::

::: exercise exr:inv-newton-compute {level=2}
Dùng hàm Go `Solve` của @sec:inv-newton, hoặc một chương trình của riêng bạn, cho hệ
$$ x^2 + y^2 + z^2 = 6, \qquad x + y + z = 4, \qquad x = z^3 . $$

1. Chạy phương pháp Newton từ $(2, 2, 0)$ và từ $(2, 1, 1)$. Chứng tỏ rằng hai điểm xuất phát dẫn tới hai nghiệm khác nhau, và kiểm tra rằng $(1, 2, 1)$ là một trong hai nghiệm đó.
2. In ra các sai số $e_k = \lVert \mathbf{x}_k - \mathbf{p} \rVert$, vẽ đồ thị $\log_{10} e_k$ theo $k$, và kiểm tra rằng gần cuối, sai số gần như được bình phương sau mỗi bước.
3. Giải thích vì sao điểm xuất phát $(1.5, 1.5, 1.5)$ thất bại.
:::

::: exercise exr:inv-from-implicit {level=3}
@sec:inv-implicit suy ra định lý hàm ẩn từ định lý hàm ngược. Hãy chứng minh chiều ngược lại: suy ra @thm:inverse-function từ @thm:implicit-function. Cho $\mathbf{f} \colon U \to \mathbb{R}^n$ thuộc lớp $C^1$ với $D\mathbf{f}(\mathbf{a})$ khả nghịch, và áp dụng định lý hàm ẩn cho $\mathbf{F}(\mathbf{y}, \mathbf{x}) = \mathbf{f}(\mathbf{x}) - \mathbf{y}$ trên $\mathbb{R}^n \times U$, giải theo $\mathbf{x}$. Xây dựng các tập mở $V$ và $W$ của định lý hàm ngược, và chứng tỏ rằng $\mathbf{f}$ biến $V$ một đối một lên $W$ với ánh xạ ngược thuộc lớp $C^1$.
:::

::: exercise exr:inv-system-near {level=3}
Hệ
$$ x + y + z + u^2 = 0, \qquad x - y + z + u + z^3 = 0 $$
thỏa mãn tại gốc tọa độ của $\mathbb{R}^4$.

1. Chứng tỏ rằng gần gốc tọa độ, hệ xác định $x$ và $y$ như các hàm thuộc lớp $C^1$ của $(z, u)$, và tìm bốn đạo hàm riêng của chúng tại gốc tọa độ.
2. Dùng chúng để ước lượng nghiệm với $z = 0.1$ và $u = 0.2$, và so sánh với nghiệm chính xác.
3. Với những cặp biến nào thì định lý áp dụng được tại gốc tọa độ? Chứng minh rằng gần gốc tọa độ, hệ không xác định $x$ và $z$ như các hàm thuộc lớp $C^1$ của $(y, u)$.
:::

::: exercise exr:inv-global-lipschitz {level=3}
Cho $\mathbf{g} \colon \mathbb{R}^n \to \mathbb{R}^n$ thỏa mãn $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ với $L < 1$, và đặt $\mathbf{f}(\mathbf{x}) = \mathbf{x} + \mathbf{g}(\mathbf{x})$.

1. Chứng tỏ rằng $\mathbf{f}$ là một song ánh từ $\mathbb{R}^n$ lên $\mathbb{R}^n$, và ánh xạ ngược của nó thỏa mãn $\lVert \mathbf{f}^{-1}(\mathbf{y}) - \mathbf{f}^{-1}(\mathbf{y}') \rVert \le \lVert \mathbf{y} - \mathbf{y}' \rVert/(1 - L)$.
2. Giả sử thêm $\mathbf{g}$ thuộc lớp $C^1$. Chứng tỏ rằng $\lVert D\mathbf{g}(\mathbf{x}) \rVert \le L$, và suy ra rằng $\mathbf{f}$ là một vi phôi từ $\mathbb{R}^n$ lên $\mathbb{R}^n$.
:::

::: exercise exr:inv-open-map {level=3}
Cho $U \subseteq \mathbb{R}^n$ mở, và cho $\mathbf{F} \colon U \to \mathbb{R}^m$ thuộc lớp $C^1$ với $m \le n$. Giả sử mọi điểm của $U$ đều là điểm chính quy của $\mathbf{F}$. Chứng tỏ rằng $\mathbf{F}(O)$ mở với mỗi tập mở $O \subseteq U$. Gợi ý: gần một điểm, viết $\mathbf{F}$ thành ánh xạ $\mathbf{G}$ trong chứng minh của @thm:implicit-function theo sau bởi một phép chiếu.
:::

::: exercise exr:inv-kantorovich {level=4 source=ortega2000}
Bài tập này chứng minh định lý Kantorovich. Khác với @thm:newton-rn, nó không giả thiết có nghiệm: nó kiểm tra các điều kiện tại điểm xuất phát $\mathbf{x}_0$ và kết luận rằng có một nghiệm. Cho $U \subseteq \mathbb{R}^n$ mở, cho $\mathbf{F} \colon U \to \mathbb{R}^n$ khả vi, và cho $\mathbf{x}_0 \in U$ với $D\mathbf{F}(\mathbf{x}_0)$ khả nghịch. Cho $\beta$, $\gamma$ và $\eta$ là các số dương với
$$ \lVert D\mathbf{F}(\mathbf{x}_0)^{-1} \rVert \le \beta, \qquad \lVert D\mathbf{F}(\mathbf{x}_0)^{-1} \mathbf{F}(\mathbf{x}_0) \rVert \le \eta, \qquad K = \beta\gamma, \qquad h = K\eta \le \tfrac12 , $$
đặt $t^* = (1 - \sqrt{1 - 2h})/K$, và giả sử quả cầu đóng $\bar B = \bar B(\mathbf{x}_0, t^*)$ nằm trong $U$ và $\lVert D\mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{y}) \rVert \le \gamma \lVert \mathbf{x} - \mathbf{y} \rVert$ trên $\bar B$.

1. Chứng tỏ rằng $\lVert \mathbf{F}(\mathbf{y}) - \mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{x})(\mathbf{y} - \mathbf{x}) \rVert \le \tfrac{\gamma}{2} \lVert \mathbf{y} - \mathbf{x} \rVert^2$ với $\mathbf{x}, \mathbf{y}$ thuộc $\bar B$. Gợi ý: với một vectơ đơn vị $\mathbf{w}$, áp dụng định lý cơ bản của giải tích cho $\psi(t) = \mathbf{w} \cdot \big(\mathbf{F}(\mathbf{x} + t(\mathbf{y} - \mathbf{x})) - t \, D\mathbf{F}(\mathbf{x})(\mathbf{y} - \mathbf{x})\big)$.
2. Cho $\mathbf{x} \in \bar B$ với $\lVert \mathbf{x} - \mathbf{x}_0 \rVert \le t < 1/K$. Chứng tỏ rằng $D\mathbf{F}(\mathbf{x})$ khả nghịch với $\lVert D\mathbf{F}(\mathbf{x})^{-1} \rVert \le \beta/(1 - Kt)$. Dùng @exr:inv-perturbation.
3. Đặt $p(t) = \tfrac{K}{2} t^2 - t + \eta$, có nghiệm nhỏ hơn là $t^*$. Chứng tỏ rằng phương pháp Newton cho $p$ từ $t_0 = 0$ cho một dãy tăng $t_k < t^*$ hội tụ tới $t^*$.
4. Chứng minh bằng quy nạp rằng các điểm lặp Newton $\mathbf{x}_k$ của $\mathbf{F}$ được xác định và $\lVert \mathbf{x}_{k+1} - \mathbf{x}_k \rVert \le t_{k+1} - t_k$ và $\lVert \mathbf{x}_k - \mathbf{x}_0 \rVert \le t_k$ với mọi $k$.
5. Kết luận rằng các điểm lặp hội tụ tới một điểm $\mathbf{p}$ của $\bar B$ với $\mathbf{F}(\mathbf{p}) = \mathbf{0}$.
:::

---
title: "Bài tập"
source: content/N4-ordinary-differential-equations/11-phase-plane/exercises.md
source_hash: "4202ad2a"
translator: agent
reviewed_by: ""
---

::: exercise exr:phpl-nullclines-three {level=1}
Với mỗi hệ, hãy tìm các đường đẳng khuynh không và các điểm cân bằng, và cho biết dấu của $x'$ và $y'$ trong mỗi miền mà các đường đẳng khuynh không cắt mặt phẳng hoặc góc phần tư thành.

1. $x' = x - y$, $y' = 1 - x^2$.
2. $x' = y$, $y' = -x - y$.
3. $x' = x (1 - x - y)$, $y' = y (x - \frac12)$ trên góc phần tư đóng $x, y \ge 0$.
:::

::: exercise exr:phpl-pendulum-energy {level=1}
Xét con lắc $x'' + \sin x = 0$.

1. Chứng tỏ rằng $E = \frac12 y^2 - \cos x$ với $y = x'$ không đổi dọc theo mỗi nghiệm.
2. Con lắc xuất phát ở điểm thấp nhất, $x(0) = 0$, với vận tốc $y(0) = 1$. Nó đung đưa xa tới đâu?
3. Với những vận tốc $y(0)$ nào ở điểm thấp nhất thì nó quay qua đỉnh? Mức nào của $E$ chứa các đường phân lưu?
:::

::: exercise exr:phpl-saddle-index {level=1}
Cho $\gamma(s) = (\cos 2\pi s, \sin 2\pi s)$ là đường tròn đơn vị.

1. Tính $I_{\mathbf{f}}(\gamma)$ từ @def:phpl-index-curve với $\mathbf{f}(x, y) = (x, -y)$, bằng cách viết ra một góc liên tục của $\mathbf{f} \circ \gamma$.
2. Làm như vậy với $\mathbf{f}(x, y) = (y, x)$, một điểm yên ngựa có các đường phân lưu là các đường chéo.
3. So sánh cả hai kết quả với @prop:phpl-index-types.
:::

::: exercise exr:phpl-duffing-hand {level=2}
Xét phương trình Duffing không cản $x'' = x - x^3$, dưới dạng hệ $x' = y$, $y' = x - x^3$.

1. Tìm thế năng $V$, các điểm cân bằng và loại của chúng, và vẽ đồ thị của $V$.
2. Vẽ tay chân dung pha từ các mức năng lượng, như trong @fig:phpl-potential. Những quỹ đạo nào tạo thành hình số tám, và chúng gặp trục $x$ ở đâu?
3. Mô tả các quỹ đạo có $E < 0$ và có $E > 0$, và chuyển động của hòn bi trên chúng.
4. Vẽ chân dung pha bằng một chương trình, chẳng hạn bằng `Portrait` của gói Go `phase`, và so sánh. Sau đó thêm lực cản của @eq:phpl-duffing và so sánh với @fig:phpl-duffing.
:::

::: exercise exr:phpl-lv-averages {level=2}
Xét $x' = x(4 - 2y)$, $y' = y(-3 + x)$.

1. Tìm điểm cân bằng $\mathbf{p}$ trong góc phần tư mở và tích phân đầu $H$ của @eq:phpl-lv-integral.
2. Tìm giá trị trung bình của $x$ và $y$ dọc theo mỗi chu trình, và giải thích vì sao chúng không phụ thuộc vào chu trình.
3. Tìm ma trận Jacobi tại $\mathbf{p}$ và các trị riêng của nó, và ước lượng chu kỳ của các chu trình nhỏ.
4. Chứng tỏ rằng giá trị trung bình của $x'/x$ trên một chu kỳ bằng $0$, và dùng điều này để cho một chứng minh thứ hai về giá trị trung bình của $y$.
:::

::: exercise exr:phpl-dulac-find {level=2}
Xét $x' = y$, $y' = -x - y + x^2 + y^2$.

1. Tính độ phân kỳ của trường. Vì sao @thm:phpl-dulac với $B = 1$ không loại trừ được các quỹ đạo đóng?
2. Thử $B = e^{kx}$ và tìm $k$ sao cho $\operatorname{div}(B \mathbf{f})$ có một dấu trên toàn mặt phẳng.
3. Kết luận rằng hệ không có quỹ đạo đóng nào, và kiểm tra rằng các điểm cân bằng là một điểm tiêu ổn định và một điểm yên ngựa.
:::

::: exercise exr:phpl-small-period {level=2}
Cho $V$ là một thế năng có cực tiểu tại $0$, và cho $T$ là chu kỳ của quỹ đạo của $x'' = -V'(x)$ đi qua $(a, 0)$, cho bởi @eq:phpl-period.

1. Với $V(x) = \frac12 \omega^2 x^2$, chứng tỏ rằng $T = 2\pi / \omega$ với mọi biên độ $a > 0$.
2. Với $V(x) = \frac14 x^4$, chứng tỏ bằng phép thế $x = a u$ rằng $T = \frac{4\sqrt2}{a} \int_0^1 \frac{du}{\sqrt{1 - u^4}}$. Điều gì xảy ra với chu kỳ của các dao động nhỏ?
3. Với $V$ thuộc lớp $C^3$ có $V'(0) = 0$ và $V''(0) = \omega^2 > 0$, chứng tỏ rằng $T \to 2\pi/\omega$ khi $a \to 0$. Vì sao điều này không mâu thuẫn với phần 2?
:::

::: exercise exr:phpl-index-higher {level=2}
Tính chỉ số của điểm cân bằng $\mathbf{0}$ với mỗi trường, viết theo $z = x + iy$.

1. $\mathbf{f}(z) = \bar z^2$, tức là $(x^2 - y^2, -2xy)$.
2. $\mathbf{f}(z) = z^n$ và $\mathbf{f}(z) = \bar z^n$ với một số nguyên $n \ge 1$.
3. $\mathbf{f}(x, y) = (x^2, -y)$. Vẽ trường gần $\mathbf{0}$.
4. Vì sao không trường nào trong số này mâu thuẫn với @prop:phpl-index-types?
:::

::: exercise exr:phpl-lienard {level=2}
Xét $x'' + g(x) x' + x = 0$ với $g$ thuộc lớp $C^1$, dưới dạng hệ $x' = y$, $y' = -x - g(x) y$.

1. Chứng tỏ rằng không có quỹ đạo đóng nào khi $g > 0$ ở mọi nơi.
2. Phương trình Rayleigh $x'' - (1 - x'^2) x' + x = 0$ có hệ $x' = y$, $y' = -x + y - y^3$. Chứng tỏ rằng một quỹ đạo đóng phải bao quanh $\mathbf{0}$ và không thể nằm trong dải $|y| < 1/\sqrt3$.
3. Chứng tỏ rằng phương trình van der Pol và phương trình Rayleigh có liên hệ với nhau: nếu $x$ là nghiệm của phương trình Rayleigh, thì $u = \sqrt3 \, x'$ là nghiệm của $u'' - (1 - u^2) u' + u = 0$.
:::

::: exercise exr:phpl-compute {level=2 compute=true}
Vẽ chân dung pha của một hệ phẳng do bạn chọn, cùng với các đường đẳng khuynh không và các đường phân lưu của nó, bằng một chương trình: bộ giải Runge-Kutta của riêng bạn với @alg:phpl-portrait, hoặc gói Go `phase`. Một lựa chọn đầu tiên tốt là con lắc tắt dần $x' = y$, $y' = -\sin x - \frac12 y$ trên $[-2\pi, 2\pi] \times [-3.5, 3.5]$.

1. Tìm các điểm cân bằng, các ma trận Jacobi của chúng và loại của chúng.
2. Vẽ các đường đẳng khuynh không, các quỹ đạo từ một lưới, và bốn đường phân lưu của mỗi điểm yên ngựa, vạch ra từ điểm yên ngựa dọc theo các vectơ riêng, tiến và lùi theo thời gian.
3. Kiểm tra chỉ số của một đường tròn nhỏ quanh mỗi điểm cân bằng bằng `Index` và `Circle`.
4. Với con lắc tắt dần, tìm vận tốc $y_0$ nhỏ nhất sao cho con lắc xuất phát tại $(0, y_0)$ quay qua đỉnh.
:::

::: exercise exr:phpl-lean {level=2 lean=true}
Chứng minh trong Lean, bằng `HasDerivAt` và `ring`, rằng năng lượng $H(x, y) = \frac12 y^2 - \cos x$ của con lắc có đạo hàm $0$ dọc theo mỗi nghiệm của $x' = y$, $y' = -\sin x$. Suy ra rằng nó không đổi dọc theo mỗi nghiệm xác định trên $\mathbb{R}$.
:::

::: lean exr:phpl-lean
:::

::: exercise exr:phpl-lv-logistic {level=3}
Xét con mồi với một số hạng logistic, $x' = x(a - e x - b y)$, $y' = y(-c + d x)$ với $a, b, c, d, e > 0$ và $a d > c e$.

1. Chứng tỏ rằng hệ có đúng một điểm cân bằng $\mathbf{p} = (x^*, y^*)$ trong góc phần tư mở $Q$.
2. Đặt $H(x, y) = d(x - x^* \log x) + b(y - y^* \log y)$. Chứng tỏ rằng $\frac{d}{dt} H(x(t), y(t)) = -d e (x - x^*)^2$ dọc theo mỗi nghiệm trong $Q$.
3. Chứng tỏ rằng mỗi nghiệm xuất phát trong $Q$ ở lại trong một tập con compact của $Q$ và tồn tại với mọi $t \ge 0$.
4. Chứng tỏ bằng phần 2 rằng không có quỹ đạo đóng nào trong $Q$, mà không dùng @thm:phpl-dulac.
:::

::: exercise exr:phpl-fta {level=3}
Cho $p(z) = z^n + a_{n-1} z^{n-1} + \dots + a_0$ là một đa thức với hệ số phức và $n \ge 1$, được đọc như một trường trên $\mathbb{R}^2 = \mathbb{C}$.

1. Chứng tỏ rằng $|p(z) - z^n| < |z^n|$ trên đường tròn $|z| = R$ khi $R > 1 + |a_0| + \dots + |a_{n-1}|$.
2. Chứng tỏ bằng @thm:phpl-index-homotopy rằng đường tròn bán kính $R$ có chỉ số $n$ đối với $p$.
3. Suy ra từ @cor:phpl-index-disc rằng $p$ có một không điểm.
4. Với $p(z) = z^2 + 1$, tìm chỉ số của mỗi không điểm bằng @prop:phpl-index-types, và kiểm tra @thm:phpl-index-sum.
:::

::: exercise exr:phpl-orbit-count {level=3}
Cho $\mathbf{f}$ thuộc lớp $C^2$ trên $\mathbb{R}^2$ với hữu hạn điểm cân bằng, tất cả đều có $\det D\mathbf{f} \ne 0$.

1. Một quỹ đạo đóng $\Gamma$ chạy theo chiều kim đồng hồ. Cho $\gamma$ là phép tham số hóa của nó theo chiều ngược lại. Chứng tỏ rằng $I_{\mathbf{f}}(\gamma) = 1$.
2. Chứng tỏ rằng một quỹ đạo đóng bao quanh một số lẻ điểm cân bằng, trong đó số điểm có chỉ số $+1$ nhiều hơn đúng một so với số điểm có chỉ số $-1$.
3. Với $x' = y$, $y' = x - x^3$ của @exr:phpl-duffing-hand, một quỹ đạo đóng có thể bao quanh những tập điểm cân bằng nào? So sánh với các quỹ đạo đóng bạn đã tìm thấy ở đó.
4. Tìm các điểm cân bằng của $x' = x^2 - 1$, $y' = -y(x^2 + 1)$ và chỉ số của chúng. @thm:phpl-orbit-encloses vẫn cho phép những quỹ đạo đóng nào? Hãy loại trừ chúng.
:::

::: exercise exr:phpl-dulac-annulus {level=3}
Cho $D = \{ \mathbf{x} : r_1 < \lVert \mathbf{x} - \mathbf{c} \rVert < r_2 \}$ là một hình vành khăn trong $W$, và cho $B$ là một hàm Dulac của $\mathbf{f}$ trên $D$. Bạn có thể dùng sự kiện rằng hai đường cong đóng đơn rời nhau trong $D$ cùng bao quanh lỗ thì giới hạn một hình vành khăn $A \subset D$ nằm giữa chúng, và định lý Green đúng trên $A$ với cả hai đường cong biên.

1. Chứng tỏ rằng một quỹ đạo đóng trong $D$ bao quanh lỗ $\lVert \mathbf{x} - \mathbf{c} \rVert \le r_1$.
2. Chứng tỏ rằng $D$ chứa nhiều nhất một quỹ đạo đóng.
3. Chứng tỏ rằng đường tròn đơn vị là quỹ đạo đóng duy nhất của @eq:phpl-ring trong miền $r > 1/\sqrt2$.
:::

::: exercise exr:phpl-hopf {level=3}
Bài tập này chứng minh @lem:phpl-hopf bằng phương pháp của Hopf [@hopf1935]. Cho $\gamma \colon [0, 1] \to \mathbb{R}^2$ như trong bổ đề, được mở rộng lên $\mathbb{R}$ với chu kỳ $1$. Chọn tham số sao cho $\gamma(0)$ có tọa độ $y$ nhỏ nhất trên đường cong. Khi đó $\gamma'(0)$ nằm ngang. Xét trường hợp ngược chiều kim đồng hồ, trong đó $\gamma'(0)$ hướng sang phải. Đặt $T = \{ (s, t) : 0 \le s \le t \le 1 \}$, và đặt
$$ F(s, t) = \frac{\gamma(t) - \gamma(s)}{\lVert \gamma(t) - \gamma(s) \rVert} \ \text{với} \ s < t , \ (s, t) \ne (0, 1) , \qquad F(s, s) = \frac{\gamma'(s)}{\lVert \gamma'(s) \rVert} , \qquad F(0, 1) = -\frac{\gamma'(0)}{\lVert \gamma'(0) \rVert} . $$

1. Chứng tỏ rằng $F \colon T \to S^1$ liên tục.
2. Chứng tỏ rằng số vòng quấn của $\gamma'$ bằng độ thay đổi của một góc liên tục của $F$ dọc theo đường chéo từ $(0, 0)$ tới $(1, 1)$, chia cho $2\pi$. Chứng tỏ rằng nó bằng độ thay đổi dọc theo hai cạnh từ $(0, 0)$ tới $(0, 1)$ và từ $(0, 1)$ tới $(1, 1)$.
3. Chứng tỏ rằng trên cạnh thứ nhất $F$ nằm trong nửa mặt phẳng trên đóng và chạy từ $(1, 0)$ tới $(-1, 0)$, còn trên cạnh thứ hai nó nằm trong nửa mặt phẳng dưới đóng và chạy từ $(-1, 0)$ tới $(1, 0)$. Kết luận rằng số vòng quấn bằng $1$.
4. Trường hợp theo chiều kim đồng hồ suy ra như thế nào?
:::

::: exercise exr:phpl-volterra-paper {level=4 source=volterra1926}
Ghi chú của Volterra trên tạp chí Nature [@volterra1926] giải thích sản lượng cá đánh bắt ở biển Adriatic trong Chiến tranh thế giới thứ nhất.

1. Hãy đọc ghi chú đó và viết hai phương trình của ông cho con mồi và vật săn mồi theo ký hiệu của @def:phpl-lotka-volterra.
2. Phát biểu ba định luật của ông, và cho biết những phần nào của @thm:phpl-lotka-volterra chứng minh hai định luật đầu.
3. Việc đánh bắt lấy đi cả hai loài tỉ lệ với số lượng của chúng, với tốc độ $\varepsilon$ có $0 < \varepsilon < a$. Viết hệ mới, và chứng tỏ rằng giá trị trung bình của con mồi tăng từ $c/d$ lên $(c + \varepsilon)/d$ và của vật săn mồi giảm từ $a/b$ xuống $(a - \varepsilon)/b$. Đây là định luật thứ ba của ông.
4. Giải thích bằng phần 3 vì sao tỉ lệ vật săn mồi trong sản lượng đánh bắt tăng lên trong khi việc đánh bắt ít đi.
:::

::: exercise exr:phpl-lotka-paper {level=4 source=lotka1925}
Lotka xét một vật chủ và một ký sinh trùng trong Chương VIII của cuốn sách của ông [@lotka1925].

1. Hãy đọc chương đó và viết hai phương trình của ông theo ký hiệu của @def:phpl-lotka-volterra. Bốn hằng số có ý nghĩa gì đối với vật chủ và ký sinh trùng?
2. Lotka tìm các đường cong tích phân bằng cách tách biến. Hãy suy ra @eq:phpl-lv-integral theo cách này từ $\frac{dy}{dx} = \frac{y(-c + d x)}{x(a - b y)}$.
3. Ông tìm chu kỳ của các dao động nhỏ từ các phương trình tuyến tính gần $\mathbf{p}$. Chứng tỏ rằng nó bằng $2\pi / \sqrt{a c}$.
4. So sánh chu kỳ này với các chu kỳ của @ex:phpl-lv-numbers. Chu kỳ của một chu trình có phụ thuộc vào kích thước của nó không?
:::

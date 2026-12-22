---
title: "Bài tập"
source: content/N9-partial-differential-equations/06-wave-equation/exercises.md
source_hash: "5a37edaa"
translator: agent
reviewed_by: ""
---

::: exercise exr:pwv-sine {level=1}
Giải $u_{tt} = c^2 u_{xx}$ trên $\mathbb{R}$ với $u(x, 0) = \sin x$ và $u_t(x, 0) = 0$. Viết kết quả dưới dạng một tích. Những điểm nào không bao giờ chuyển động?
:::

::: exercise exr:pwv-cosine {level=1}
Giải $u_{tt} = c^2 u_{xx}$ trên $\mathbb{R}$ với $u(x, 0) = 0$ và $u_t(x, 0) = \cos x$.
:::

::: exercise exr:pwv-domain {level=1}
Cho $c = 1$ trên đường thẳng. Hãy tìm miền phụ thuộc của $(3, 2)$. Dữ kiện trên khoảng nào xác định $u$ trong tam giác có các đỉnh $(0, 0)$, $(6, 0)$ và $(3, 3)$? Vào những thời điểm nào dữ kiện trên $[0, 1]$ có thể làm thay đổi $u(4, t)$?
:::

::: exercise exr:pwv-spherical-waves {level=1}
Cho $F \in C^2(\mathbb{R})$ và $r = |x|$ với $x \in \mathbb{R}^3$.

1. Chứng minh rằng $u = \frac{F(r - t)}{r}$ là nghiệm của $u_{tt} = \Delta u$ khi $x \ne 0$.
2. Với những $F$ nào thì $u$ bị chặn gần $x = 0$ với mỗi $t \in \mathbb{R}$?
3. Với mọi $F$, hàm $\frac{F(r - t)}{r}$ có phải là nghiệm khi $x \ne 0$ trong $\mathbb{R}^2$ không?
:::

::: exercise exr:pwv-parallelogram {level=2}
Chứng minh @prop:pwv-parallelogram. Dùng các biến $\xi = x + ct$ và $\eta = x - ct$, và lấy tích phân trên một hình chữ nhật.
:::

::: exercise exr:pwv-free-end {level=2}
Một dây trên $[0, \infty)$ bắt đầu từ trạng thái nghỉ với hình dạng $g \in C^2([0, \infty))$, và đầu dây tự do: $u_x(0, t) = 0$ với $t \ge 0$.

1. Điều kiện nào của $g$ là cần để có một nghiệm lớp $C^2$? Hãy chứng minh rằng điều kiện đó là đủ, và tìm nghiệm khi $x \ge ct$ và khi $x \le ct$. Nghiệm có duy nhất không?
2. Một xung có độ cao $1$ chạy tới đầu tự do. Đầu dây nhô lên cao bao nhiêu?
:::

::: exercise exr:pwv-right-wave {level=2}
Cho $g \in C^2(\mathbb{R})$ và $h \in C^1(\mathbb{R})$. Với những dữ kiện nào thì nghiệm trên $\mathbb{R}$ có dạng $u(x, t) = G(x - ct)$, một sóng chạy sang phải mà không có sóng chạy sang trái?
:::

::: exercise exr:pwv-period {level=2}
Cho $u$ lớp $C^2$ trên $[0, \pi] \times [0, \infty)$ với $u_{tt} = u_{xx}$ và $u(0, t) = u(\pi, t) = 0$. Chứng minh rằng $u(x, t + \pi) = -u(\pi - x, t)$, và $u$ tuần hoàn theo $t$ với chu kỳ $2\pi$. Hãy cho một nghiệm có chu kỳ nhỏ hơn là $\pi$.
:::

::: exercise exr:pwv-duration {level=2}
Trong $\mathbb{R}^3$ với tốc độ $c$, cho $g$ và $h$ bằng $0$ bên ngoài một hình cầu bán kính $a$. Một người nghe đứng ở khoảng cách $d > a$ từ tâm của hình cầu.

1. Người nghe có thể nghe thấy gì đó trong khoảng giữa những thời điểm nào, và trong bao lâu? Khoảng thời gian này phụ thuộc vào $d$ ra sao?
2. Tốc độ âm thanh là $340 \, \mathrm{m/s}$. Hãy tìm các thời điểm đó với $a = 1 \, \mathrm{m}$ và $d = 100 \, \mathrm{m}$.
:::

::: exercise exr:pwv-epd {level=3}
1. Gấp sách lại và chứng minh @eq:pwv-darboux với $w \in C^2(\mathbb{R}^n)$ và $r > 0$, bằng định lý divergence trong hình cầu đơn vị. Sau đó chứng minh @eq:pwv-epd.
2. Chứng minh chiều đảo. Cho $u$ lớp $C^2$ trên $\mathbb{R}^n \times (0, T)$, và giả sử với mỗi $x$, hàm $M_u(x, r, t)$ thỏa mãn phương trình thứ nhất của @eq:pwv-epd khi $r > 0$. Khi đó $u_{tt} = \Delta u$.
:::

::: exercise exr:pwv-decay {level=3}
Chứng minh @prop:pwv-decay.

1. Gọi $S$ là phần của $\partial B(x, t)$ nằm trong $B(0, a)$. Chứng minh rằng diện tích của nó không quá $4\pi a^2$. Xem $S$ như một chỏm cầu với góc $\theta_0$ tại $x$, và xét riêng các trường hợp $\theta_0 \le \frac\pi2$ và $\theta_0 > \frac\pi2$.
2. Suy ra chặn khi $t \ge a$ và khi $t < a$.
3. Chứng minh khẳng định cuối bằng @eq:pwv-radial.
:::

::: exercise exr:pwv-telegraph {level=3}
Hiệu điện thế $u$ trong một dây cáp dài tuân theo phương trình điện báo $u_{tt} + 2u_t + u = u_{xx}$. Điều này đúng khi thời gian và độ dài được đo bằng những đơn vị thích hợp và dây cáp được cân bằng.

1. Chứng minh rằng $v = e^t u$ là nghiệm của phương trình sóng, và tìm $u$ với $u(x, 0) = g(x) \in C^2(\mathbb{R})$ và $u_t(x, 0) = h(x) \in C^1(\mathbb{R})$.
2. Cho $g$ và $h$ bằng $0$ bên ngoài một khoảng bị chặn. Với những $h$ nào thì $e^t u$ là tổng của hai xung chạy xa nhau, mỗi xung bằng $0$ bên ngoài một khoảng bị chặn? Với những $h$ nào thì mỗi xung bằng $\frac12 g$ tại $t = 0$? Sự tắt dần tác động thế nào đến một bức điện?
:::

::: exercise exr:pwv-five {level=3}
Cho $u$ là một nghiệm của $u_{tt} = \Delta u$ trong $\mathbb{R}^5$, lớp $C^3$ trên $\mathbb{R}^5 \times [0, \infty)$, với dữ kiện $g$ và $h$.

1. Đặt $M = M_u(x, r, t)$ và $v = 3rM + r^2 M_r$. Chứng minh rằng $v = \frac1r \partial_r (r^3 M)$ và $v_{tt} = v_{rr}$.
2. Suy ra rằng với $t > 0$
$$ u(x, t) = \frac13 \, \partial_t \Big( \frac1t \, \partial_t \big( t^3 M_g(x, t) \big) \Big) + \frac13 \cdot \frac1t \, \partial_t \big( t^3 M_h(x, t) \big) . $$ {#eq:pwv-five}
3. Những đạo hàm nào của $g$ và $h$ xuất hiện? Nguyên lý Huygens có đúng không? Hãy thử công thức với $g = 0$, $h(x) = |x|^2$.
:::

::: exercise exr:pwv-wall {level=3}
Không khí chiếm nửa không gian $x_3 > 0$ của $\mathbb{R}^3$, với $c = 1$. Cho $g \in C^3(\mathbb{R}^3)$ và $h \in C^2(\mathbb{R}^3)$ bằng $0$ bên ngoài hình cầu $B(p, a)$, trong đó $p = (0, 0, b)$ và $b > a$.

1. Hãy tìm nghiệm khi $x_3 \ge 0$ với dữ kiện này và $u = 0$ trên bức tường $x_3 = 0$. Chứng minh rằng đó là nghiệm duy nhất lớp $C^2$ đến tận bức tường.
2. Làm tương tự với $\partial u / \partial x_3 = 0$ trên bức tường. Không cần chứng minh tính duy nhất.
3. Một người nghe đứng tại $x$. Tiếng vọng bắt đầu khi nào? Với những $x$ nào thì có một khoảng im lặng giữa âm thanh và tiếng vọng?
:::

::: exercise exr:pwv-functions {level=4 source=dalembert1747}
D'Alembert tìm ra hai sóng năm 1747. Ông đòi hỏi $F$ và $G$ phải được cho bởi một công thức duy nhất. Euler muốn cho phép mọi đường cong mà bàn tay có thể vẽ, chẳng hạn hình dạng của một dây được gảy.

1. Cho $u$ liên tục trên $\mathbb{R}^2$ và thỏa mãn quy tắc hình bình hành @eq:pwv-parallelogram. Chứng minh rằng $u(x, t) = F(x + ct) + G(x - ct)$ với các hàm liên tục $F$ và $G$.
2. Chứng minh rằng một hàm như vậy là giới hạn đều, trên mỗi tập bị chặn, của các nghiệm lớp $C^2$.
3. Chứng minh chiều đảo: nếu các nghiệm lớp $C^2$ trên $\mathbb{R}^2$ dần tới $u$ đều trên các tập bị chặn thì $u$ liên tục và thỏa mãn quy tắc.
4. Ai đúng về dây được gảy?
:::

::: exercise exr:pwv-light-rays {level=4 source=kirchhoff1883}
Trong bài báo về các tia sáng, Kirchhoff tìm ánh sáng tại một điểm từ ánh sáng trên một mặt đóng bao quanh điểm đó. Cho $U \subseteq \mathbb{R}^3$ bị chặn và mở với biên trơn, $x \in U$, và cho $u$ là một nghiệm lớp $C^2$ của $u_{tt} = \Delta u$ trên $\mathbb{R}^3 \times \mathbb{R}$. Đặt $\varrho(y) = |y - x|$, và với một hàm $\varphi(y, t)$, đặt $[\varphi](y) = \varphi(y, t - \varrho(y))$. Chứng minh rằng
$$ u(x, t) = \frac{1}{4\pi} \int_{\partial U} \Big( \frac{[\partial_\nu u]}{\varrho} - [u] \, \partial_\nu \frac1\varrho + \frac{[u_t]}{\varrho} \, \partial_\nu \varrho \Big) dS . $$ {#eq:pwv-light-rays}

1. Chứng minh rằng trường $\frac1\varrho [\nabla u] - [u] \nabla \frac1\varrho + \frac1\varrho [u_t] \nabla\varrho$ có divergence bằng $0$ khi $y \ne x$.
2. Bỏ đi một hình cầu nhỏ quanh $x$, và hoàn tất chứng minh.
3. Công thức nào của chương này là trường hợp $U = B(x, t)$?
:::

::: exercise exr:pwv-order {level=2 compute=true}
Dùng @alg:pwv-leapfrog với $c = 1$.

1. Hàm $u = \sin \pi x \cos \pi t + \frac12 \sin 3\pi x \cos 3\pi t$ là nghiệm của phương trình trên $[0, 1]$ với hai đầu cố định. Lấy $\delta = \frac1N$ với $N = 20, 40, 80, 160$, và tính đến $t = \frac34$. Hãy tìm sai số lớn nhất tại thời điểm này với $\lambda = \frac12$ và với $\lambda = 1$, và tìm cấp hội tụ.
2. Với $\lambda = 1.05$, bắt đầu với $U_j^0 = U_j^1 = 1$ tại điểm giữa của một hàng với $N = 400$ và bằng $0$ ở những chỗ khác. Hãy tính $\lVert U^{k+1} \rVert / \lVert U^k \rVert$ với $k = 50$, $100$ và $150$, và so sánh với $q$.
:::

::: exercise exr:pwv-lean {level=2 lean=true}
Trong Lean với Mathlib, cho $F, G \colon \mathbb{R} \to \mathbb{R}$ khả vi hai lần. Chứng minh rằng $u(x, t) = F(x - t) + G(x + t)$ thỏa mãn $u_{tt} = u_{xx}$ tại mỗi điểm. Dùng `deriv_comp_const_sub` hoặc `HasDerivAt`.
:::

## Cùng trao đổi

- Vì sao một căn phòng có tường trơn làm cho lời nói khó nghe rõ, mặc dù một âm thanh trong $\mathbb{R}^3$ có điểm kết thúc rõ ràng?
- Phương trình truyền nhiệt làm trơn dữ kiện của nó, còn phương trình sóng thì không. Tính chất nào của các công thức nghiệm cho thấy điều này?
- Hai người nói với bạn rằng roi quất kêu đánh đét là do một tiêu điểm, hoặc do một đầu roi mảnh. Những sự kiện nào của chương này giúp bạn phân định?
- Dự án: hãy ghi âm một tiếng vỗ tay trong một hội trường lớn hoặc trước một bức tường. Tìm khoảng thời gian giữa tiếng vỗ tay và tiếng vọng đầu tiên trong bản ghi, rồi tính khoảng cách đến bức tường. Sau đó mô hình hóa hội trường như một hình hộp và tìm các ảnh gương của nguồn âm qua tối đa ba lần phản xạ. So sánh các thời điểm tính được với bản ghi.

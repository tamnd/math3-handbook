---
title: "Nửa đường thẳng"
source: content/N9-partial-differential-equations/05-heat-equation/04-pht-half-line.md
source_hash: "8879adcd"
translator: agent
reviewed_by: ""
---

## Phép phản xạ

Một thanh dài nằm dọc theo $x > 0$ với giá trị ban đầu $g$, và đầu mút $x = 0$ của nó được giữ ở nhiệt độ $0$. Ta thác triển $g$ lên cả đường thẳng thành một hàm lẻ, với $g(-y) = -g(y)$. Khi đó với mỗi giọt nóng tại $y > 0$ có một giọt lạnh tại $-y$, là ảnh phản xạ của nó, và tại $x = 0$ tác dụng của hai giọt triệt tiêu nhau.

::: proposition prop:pht-half-line (Một bức tường ở nhiệt độ cố định) {lean="none: needs the solution of the Cauchy problem for the heat equation with odd extension, which Mathlib does not have"}
Cho $g$ bị chặn và đo được trên $(0, \infty)$, và với $x \ge 0$ và $t > 0$ đặt
$$ u(x, t) = \int_0^\infty \big( K_t(x - y) - K_t(x + y) \big) g(y) \, dy . $$ {#eq:pht-half-line}
Khi đó $u$ liên tục trên $[0, \infty) \times (0, \infty)$ với $u(0, t) = 0$. Hàm này trơn trên $(0, \infty) \times (0, \infty)$ và giải $u_t = u_{xx}$ ở đó. Nếu $g$ liên tục tại $x_0 > 0$ thì $u(x, t) \to g(x_0)$ khi $(x, t) \to (x_0, 0)$. Với $g = 1$,
$$ u(x, t) = \operatorname{erf}\Big( \frac{x}{\sqrt{4t}} \Big) . $$ {#eq:pht-wall}
:::

::: proof
Đặt $\tilde g(y) = g(y)$ với $y > 0$, $\tilde g(y) = -g(-y)$ với $y < 0$ và $\tilde g(0) = 0$. Khi đó $\tilde g$ bị chặn và đo được, và
$$ (K_t * \tilde g)(x) = \int_0^\infty K_t(x - y) g(y) \, dy - \int_{-\infty}^0 K_t(x - y) g(-y) \, dy . $$
Phép đổi biến $y \to -y$ trong tích phân cuối cho @eq:pht-half-line. Vậy $u$ là thu hẹp của nghiệm trong @thm:pht-cauchy với dữ kiện $\tilde g$, và các phần 1 và 2 của định lý đó cho tính trơn, phương trình và giới hạn. Với $x = 0$ hai nhân bằng nhau, nên $u(0, t) = 0$.

Với $g = 1$ tích phân bằng $\int_{-\infty}^x K_t(z) \, dz - \int_x^\infty K_t(z) \, dz$. Vì $K_t$ là hàm chẵn nên đại lượng này bằng $\int_{-x}^x K_t(z) \, dz = \operatorname{erf}\big( \frac{x}{\sqrt{4t}} \big)$.
:::

Hàm @eq:pht-wall là một nghiệm tự đồng dạng với $\alpha = 0$. Theo tính tuyến tính, một vật có giá trị ban đầu $T_0$, với bức tường được giữ ở $T_1$ kể từ $t = 0$, có nhiệt độ
$$ T_1 + (T_0 - T_1) \operatorname{erf}\Big( \frac{x}{\sqrt{4kt}} \Big) , $$ {#eq:pht-wall-general}
giờ đây với hệ số khuếch tán $k$. Gradient của nó tại bức tường bằng $\frac{T_0 - T_1}{\sqrt{\pi k t}}$, vì $\operatorname{erf}'(0) = \frac{2}{\sqrt\pi}$. Với một đầu mút cách nhiệt, nơi $u_x(0, t) = 0$, ta dùng thác triển chẵn và tổng của hai nhân (@exr:pht-odd).

## Tuổi của Trái Đất

Trong một hầm mỏ, nhiệt độ tăng theo độ sâu. Nhiệt chảy ra khỏi Trái Đất, nên Trái Đất nguội dần. Năm 1862, William Thomson, về sau là Lord Kelvin, đã biến điều này thành một chiếc đồng hồ [@thomson1862]. Ông giả sử rằng Trái Đất từng là đá rắn ở nhiệt độ nóng chảy tại mọi nơi, và từ đó đến nay bề mặt luôn lạnh.

::: example ex:pht-kelvin (Tuổi Trái Đất theo Kelvin)
Cho đá có giá trị ban đầu $T_0 = 3900 \, \mathrm{K}$ trên nhiệt độ bề mặt, với hệ số khuếch tán $k = 1.2 \cdot 10^{-6} \, \mathrm{m^2/s}$. Gần bề mặt, gradient đo được là $G = 1 \, \mathrm{K}$ trên $27.4 \, \mathrm{m}$. Ta coi Trái Đất là một nửa không gian với $T_1 = 0$. Theo công thức cho gradient tại bức tường, ta có $G = T_0/\sqrt{\pi k t}$, nên
$$ t = \frac{T_0^2}{\pi k G^2} = \frac{(3900 \cdot 27.4)^2}{\pi \cdot 1.2 \cdot 10^{-6}} \, \mathrm{s} = 3.03 \cdot 10^{15} \, \mathrm{s} , $$
tức là $96$ triệu năm. Trong khoảng thời gian này độ dài $\sqrt{4kt}$ bằng $121 \, \mathrm{km}$, nhỏ so với bán kính $6371 \, \mathrm{km}$ của Trái Đất. Vậy nửa không gian là một xấp xỉ tốt.

Trái Đất có tuổi khoảng $4.5$ tỉ năm, lớn gần gấp $50$ lần. Phép tính đúng, nhưng mô hình sai. Mô hình bỏ qua nhiệt của các nguyên tố phóng xạ trong đá, một nguồn $f > 0$ mà năm 1862 chưa ai biết. Nó cũng bỏ qua việc đá nóng bên dưới chảy chậm và mang nhiệt lên lớp lạnh gần bề mặt. Điều này làm gradient tại bề mặt luôn lớn. Sau $4.5$ tỉ năm, mô hình chỉ cho gradient $5.3 \, \mathrm{K}$ mỗi kilômét, thay vì giá trị đo được $36.5$.
:::

## Một căn hầm

Nhiệt độ bề mặt lên xuống theo các mùa. Ở độ sâu bao nhiêu thì ta còn cảm nhận được điều này?

::: proposition prop:pht-cellar (Nhiệt độ bề mặt tuần hoàn)
Cho $B$ là một số thực, cho $\omega, k > 0$, và đặt $\beta = \sqrt{\frac{\omega}{2k}}$. Hàm
$$ u(x, t) = B e^{-\beta x} \cos(\omega t - \beta x) $$ {#eq:pht-cellar}
bị chặn trên $[0, \infty) \times \mathbb{R}$, giải $u_t = k u_{xx}$ và có các giá trị $u(0, t) = B \cos \omega t$ tại bề mặt.
:::

::: proof
Ta tìm một nghiệm dạng $e^{i\omega t - \mu x}$ với một số phức $\mu$. Phương trình thỏa mãn khi và chỉ khi $i\omega = k\mu^2$. Vì $(1 + i)^2 = 2i$ nên căn có phần thực dương là $\mu = (1 + i)\beta$. Phương trình tuyến tính với hệ số thực, nên phần thực của $B e^{i\omega t - (1 + i)\beta x}$ cũng là một nghiệm, và đó chính là @eq:pht-cellar.
:::

::: lean prop:pht-cellar
:::

Tại độ sâu $x$, biên độ dao động nhỏ hơn theo thừa số $e^{-\beta x}$, và nó đến muộn hơn một khoảng thời gian $\frac{\beta x}{\omega}$.

::: example ex:pht-cellar (Sóng theo năm)
Lại cho $k = 1.2 \cdot 10^{-6} \, \mathrm{m^2/s}$, và cho $\frac{2\pi}{\omega}$ là một năm. Biên độ dao động giảm theo thừa số $e$ qua độ sâu $\frac1\beta = 3.5 \, \mathrm{m}$.

Cho bề mặt lên xuống $12 \, \mathrm{K}$ quanh giá trị trung bình. Tại độ sâu $\frac{\pi}{2\beta} = 5.5 \, \mathrm{m}$, biên độ dao động là $12 \, e^{-\pi/2} = 2.5 \, \mathrm{K}$, trễ một phần tư năm. Tại $\frac{\pi}{\beta} = 10.9 \, \mathrm{m}$, biên độ là $0.5 \, \mathrm{K}$ và trễ nửa năm: căn hầm ấm nhất vào mùa đông. Với sóng theo ngày, $\frac1\beta$ chỉ bằng $0.18 \, \mathrm{m}$. @fig:pht-cellar cho thấy sóng theo năm.
:::

::: figure fig:pht-cellar {fig=n9-pht-cellar width=0.95}
Sóng theo năm @eq:pht-cellar với $B = 1$ và $\frac1\beta = 3.5 \, \mathrm{m}$. (a) Nhiệt độ tại các độ sâu $0$, $3.5$ và $7$ mét trong hai năm. (b) Nhiệt độ theo độ sâu tại các thời điểm $0$, $\frac14$, $\frac12$ và $\frac34$ năm, khi bề mặt có các giá trị $1$, $0$, $-1$ và $0$, nằm giữa các đường cong $\pm e^{-\beta x}$. Độ sâu tăng theo chiều đi xuống.
:::

Fourier đã xét bài toán này trong cuốn sách năm 1822 của ông [@fourier1822].

::: check chk:pht-half-line
1. Một bức tường dày ở $20$ độ được làm lạnh tại bề mặt xuống $0$ độ kể từ $t = 0$. Cho $k = 10^{-6} \, \mathrm{m^2/s}$. Nhiệt độ tại độ sâu $0.1 \, \mathrm{m}$ sau $10^4$ giây là bao nhiêu? Hãy dùng $\operatorname{erf}(0.5) = 0.5205$.
2. Tuổi theo Kelvin tỉ lệ với một lũy thừa của $T_0$. Đó là lũy thừa nào? Từ $T_0 = 1950 \, \mathrm{K}$ ta được tuổi bao nhiêu?
3. Với chu kỳ nào thì độ dài tắt dần $\frac1\beta$ bằng $35 \, \mathrm{m}$, với $k = 1.2 \cdot 10^{-6} \, \mathrm{m^2/s}$?
:::

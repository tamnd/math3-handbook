---
title: "Quỹ đạo tuần hoàn và chu trình giới hạn"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/01-pbt-cycles.md
source_hash: "745f460b"
translator: agent
reviewed_by: ""
---

Trong chương này $W$ là một tập mở trong $\mathbb{R}^2$, $\mathbf{f} \colon W \to \mathbb{R}^2$ thuộc lớp $C^1$, và ta nghiên cứu hệ ôtônôm
$$ \mathbf{x}' = \mathbf{f}(\mathbf{x}) $$ {#eq:pbt-system}
với dòng $\varphi$ của nó (@def:exu-flow). Chương 11 đã tìm thấy các quỹ đạo đóng thành từng họ, quanh các tâm của hệ bảo toàn và của hệ Lotka-Volterra. Mục này gặp các quỹ đạo đóng thuộc một loại khác, chúng hút các quỹ đạo ở gần.

## Quỹ đạo tuần hoàn

::: definition def:pbt-periodic-orbit (Quỹ đạo tuần hoàn)
Một nghiệm $\mathbf{x}$ của @eq:pbt-system là tuần hoàn nếu nó xác định trên $\mathbb{R}$, nó không là hằng, và có một $T > 0$ với $\mathbf{x}(t + T) = \mathbf{x}(t)$ với mọi $t$. Số $T$ nhỏ nhất như vậy là chu kỳ của nó, và quỹ đạo của nó là một **quỹ đạo tuần hoàn**, hay quỹ đạo đóng.
:::

::: lean def:pbt-periodic-orbit
:::

Theo @exr:exu-periodic, một nghiệm không hằng đi qua cùng một điểm tại hai thời điểm $t_1 < t_2$ thì tuần hoàn, và có một chu kỳ nhỏ nhất. Theo ký hiệu của dòng, $\boldsymbol{\xi}$ nằm trên một quỹ đạo tuần hoàn chu kỳ $T$ khi $\varphi_T(\boldsymbol{\xi}) = \boldsymbol{\xi}$, $\varphi_t(\boldsymbol{\xi}) \ne \boldsymbol{\xi}$ với $0 < t < T$. Trong Mathlib đây là `Function.IsPeriodicPt` cho ánh xạ $\varphi_T$. Một quỹ đạo tuần hoàn $\Gamma$ là ảnh của $[0, T]$, một đường cong đóng đơn thuộc lớp $C^1$ mà tiếp tuyến $\mathbf{f}$ của nó không bao giờ triệt tiêu. Theo @thm:phpl-orbit-encloses, phần bên trong của nó chứa một điểm cân bằng khi $\mathbf{f}$ thuộc lớp $C^2$ và phần bên trong nằm trong $W$.

Các quỹ đạo đóng của Chương 11 đến thành từng họ. Với con lắc và hệ Lotka-Volterra, mỗi quỹ đạo đóng là một đường mức của một tích phân đầu, và các đường mức ở gần cũng là quỹ đạo đóng. Điều đó cũng đúng với một tâm tuyến tính. Thật ra một hệ tuyến tính $\mathbf{x}' = A\mathbf{x}$ không bao giờ có một quỹ đạo đóng cô lập: nếu $\mathbf{x}(t)$ tuần hoàn thì $c\,\mathbf{x}(t)$ cũng vậy với mọi $c > 0$.

::: definition def:pbt-limit-cycle (Chu trình giới hạn)
Một quỹ đạo tuần hoàn $\Gamma$ là một **chu trình giới hạn** nếu có một lân cận của $\Gamma$ không chứa quỹ đạo tuần hoàn nào khác. Nó là *hút* nếu nó có một lân cận $U$ sao cho $\operatorname{dist}(\varphi_t(\boldsymbol{\xi}), \Gamma) \to 0$ khi $t \to \infty$ với mỗi $\boldsymbol{\xi} \in U$, và là *đẩy* nếu điều đó đúng khi $t \to -\infty$.
:::

::: lean def:pbt-limit-cycle
:::

## Một chu trình giới hạn ở dạng cực

Các chu trình giới hạn đơn giản nhất đến từ những hệ dễ viết trong tọa độ cực $x = r \cos \theta$, $y = r \sin \theta$. Lấy đạo hàm $r^2 = x^2 + y^2$ và $\tan \theta = y / x$ dọc theo một nghiệm với $r > 0$ ta được
$$ r r' = x x' + y y' , \qquad r^2 \theta' = x y' - y x' . $$ {#eq:pbt-polar-rules}

::: example ex:pbt-polar (Một đường tròn hút)
Xét
$$ x' = x (1 - x^2 - y^2) - y , \qquad y' = y (1 - x^2 - y^2) + x . $$ {#eq:pbt-polar}
Theo @eq:pbt-polar-rules, $r r' = r^2 (1 - r^2)$ và $r^2 \theta' = r^2$, nên với $r > 0$
$$ r' = r (1 - r^2) , \qquad \theta' = 1 . $$
Hai phương trình không ràng buộc nhau. Góc quay với tốc độ $1$, và $r$ giải một phương trình logistic theo $u = r^2$: $u' = 2u(1 - u)$, với nghiệm
$$ r(t) = \big( 1 + (r_0^{-2} - 1) e^{-2t} \big)^{-1/2} , \qquad r(0) = r_0 > 0 . $$ {#eq:pbt-polar-solution}
Với $r_0 = 1$ đây là nghiệm tuần hoàn $(\cos(t + \theta_0), \sin(t + \theta_0))$ trên đường tròn đơn vị $\Gamma$, với chu kỳ $2\pi$. Với $0 < r_0 < 1$ bán kính tăng tới $1$, và với $r_0 > 1$ nó giảm tới $1$. Vậy mọi quỹ đạo khác điểm cân bằng $\mathbf{0}$ đều xoắn về phía $\Gamma$, như @fig:pbt-polar cho thấy. Quỹ đạo tuần hoàn duy nhất là $\Gamma$, vì một quỹ đạo tuần hoàn có bán kính tuần hoàn, mà bán kính đơn điệu trên mỗi quỹ đạo khác $\Gamma$. Vậy $\Gamma$ là một chu trình giới hạn hút.
:::

::: figure fig:pbt-polar {fig=n4-pbt-polar panels=2 width=1.0}
Hệ @eq:pbt-polar. (a) Hai quỹ đạo xoắn về đường tròn đơn vị (màu nhấn), một quỹ đạo từ gần gốc tọa độ và một từ bên ngoài. (b) Bán kính $r(t)$ của @eq:pbt-polar-solution với vài bán kính ban đầu: nó tăng hoặc giảm tới $1$.
:::

Lập luận đó cũng dùng được cho $r' = r\,h(r)$, $\theta' = 1$ với mọi hàm $h$ thuộc lớp $C^1$. Mỗi không điểm $\rho > 0$ của $h$ cho một quỹ đạo tuần hoàn, là đường tròn $r = \rho$. Nó hút khi $h$ đổi dấu từ $+$ sang $-$ tại $\rho$, và nó đẩy khi $h$ đổi dấu từ $-$ sang $+$. Khi $h$ giữ nguyên dấu, nó hút từ một phía và đẩy từ phía kia. Chẳng hạn $r' = r(1 - r)(2 - r)$ có một đường tròn đẩy tại $r = 1$ và một đường tròn hút tại $r = 2$.

Chương 10 đã gặp chu trình giới hạn của $x_1' = x_2$, $x_2' = -x_1 + x_2(1 - x_1^2 - x_2^2)$ qua nguyên lý LaSalle (@ex:lyap-lasalle-circle), và Chương 9 đã tìm thấy những chu trình giới hạn nhỏ sinh ra khi một điểm tiêu mất tính ổn định (@thm:lzn-hopf). Trong tất cả các ví dụ này chu trình là một đường tròn, hoặc gần một đường tròn, và nó được biết trước. Với phương trình van der Pol thì không.

## Bộ dao động van der Pol

Cho $\mu > 0$. **Phương trình van der Pol** $x'' - \mu (1 - x^2) x' + x = 0$ là hệ
$$ x' = y , \qquad y' = -x + \mu (1 - x^2) y , $$ {#eq:pbt-van-der-pol}
mà Chương 11 đã gặp dưới dạng @eq:phpl-van-der-pol. Điểm cân bằng duy nhất của nó là $\mathbf{0}$, tại đó ma trận Jacobi $\begin{pmatrix} 0 & 1 \\ -1 & \mu \end{pmatrix}$ có vết $\mu > 0$ và định thức $1$. Cả hai trị riêng đều có phần thực dương, nên $\mathbf{0}$ đẩy (@prop:lzn-repelling): một điểm tiêu không ổn định khi $\mu < 2$ và một điểm nút không ổn định khi $\mu \ge 2$.

Năng lượng $E = \frac12 (x^2 + y^2)$ của bộ dao động không tắt dần giải thích phần còn lại. Dọc theo các nghiệm
$$ \frac{d E}{dt} = x y + y \big( -x + \mu (1 - x^2) y \big) = \mu (1 - x^2) y^2 . $$
Trong dải $|x| < 1$ ma sát bơm năng lượng vào, và bên ngoài dải đó ma sát lấy năng lượng ra. Một quỹ đạo nhỏ ở trong dải phần lớn thời gian và lớn dần; một quỹ đạo lớn ở ngoài dải phần lớn thời gian và nhỏ dần. Ở giữa chúng ta chờ đợi một quỹ đạo đóng mà trên đó phần được và phần mất cân bằng nhau sau một vòng. @fig:pbt-opening cho thấy nó với $\mu = 1$. @sec:pbt-trapping chứng minh rằng nó tồn tại với mọi $\mu > 0$ (@prop:pbt-van-der-pol), và @sec:pbt-poincare-map phát biểu rằng nó duy nhất và hút mọi quỹ đạo khác trừ $\mathbf{0}$.

Với $\mu$ nhỏ, chu trình gần đường tròn bán kính $2$, và chu kỳ của nó gần $2\pi$. Một phép cân bằng đơn giản cho thấy vì sao. Trên đường tròn $x = R \cos t$, $y = -R \sin t$, năng lượng nhận được trong một vòng là
$$ \int_0^{2\pi} \mu (1 - R^2 \cos^2 t) R^2 \sin^2 t \, dt = \mu \pi R^2 \Big( 1 - \frac{R^2}{4} \Big) , $$
và nó triệt tiêu khi $R = 2$. Các con số xác nhận điều này: chu trình đạt tới $|x| = 2.0001$ khi $\mu = 0.1$ và $|x| = 2.009$ khi $\mu = 1$. Với $\mu$ lớn, chu trình đổi hình dạng, như @sec:pbt-poincare-map cho thấy.

::: check chk:pbt-cycles
1. Tìm các quỹ đạo tuần hoàn của $r' = r (r^2 - 1)(4 - r^2)$, $\theta' = 1$, và cho biết quỹ đạo nào hút.
2. Vì sao một hệ tuyến tính $\mathbf{x}' = A\mathbf{x}$ không thể có chu trình giới hạn?
3. Dọc theo hệ van der Pol với $\mu = 1$, năng lượng $E$ tăng hay giảm tại điểm $(2, 1)$?
:::

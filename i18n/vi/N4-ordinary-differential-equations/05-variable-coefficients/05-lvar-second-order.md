---
title: Phương trình cấp hai
source: content/N4-ordinary-differential-equations/05-variable-coefficients/05-lvar-second-order.md
source_hash: "f3f6b9c8"
translator: agent
reviewed_by: ""
---

Các phương trình cấp hai $y'' + p(t) y' + q(t) y = 0$ là những phương trình tuyến tính hệ số biến thiên thường gặp nhất. Không có phương pháp tổng quát nào để giải chúng. Mục này đưa ra hai công cụ dùng được: một nghiệm thứ hai từ một nghiệm thứ nhất, và các phương trình Euler và Cauchy, mà một phép đổi biến biến chúng thành các phương trình hệ số hằng.

## Phương pháp hạ bậc

Nếu đã biết một nghiệm $y_1$, công thức Abel cho định thức Wronski của $y_1$ và một nghiệm thứ hai bất kỳ $y_2$, sai khác một hằng số. Tại những chỗ $y_1 \ne 0$, định thức Wronski này là $W = y_1 y_2' - y_1' y_2 = y_1^2 (y_2 / y_1)'$, một phương trình cấp một cho thương $y_2/y_1$.

::: proposition prop:lvar-reduction (Phương pháp hạ bậc)
Cho $y_1$ là nghiệm của $y'' + p y' + q y = 0$ và không có không điểm trên khoảng $I \subset J$. Cố định $t_0 \in I$ và đặt $w(t) = \exp\big(-\int_{t_0}^t p\big)$. Khi đó
$$ y_2(t) = y_1(t) \int_{t_0}^t \frac{w(s)}{y_1(s)^2} \, ds $$ {#eq:lvar-reduction}
là một nghiệm trên $I$ với $W(y_1, y_2) = w$, nên $y_1$, $y_2$ là một hệ nghiệm cơ bản trên $I$.
:::

::: proof
Đặt $v(t) = \int_{t_0}^t w/y_1^2$, nên $y_2 = y_1 v$ và $v' = w/y_1^2$. Vì $w' = -pw$,
$$ v'' = -\frac{p w}{y_1^2} - \frac{2 y_1' w}{y_1^3} = -\Big( p + \frac{2 y_1'}{y_1} \Big) v' . $$
Từ $y_2' = y_1' v + y_1 v'$ và $y_2'' = y_1'' v + 2 y_1' v' + y_1 v''$,
$$ y_2'' + p y_2' + q y_2 = v \, (y_1'' + p y_1' + q y_1) + y_1 v'' + (2 y_1' + p y_1) v' = 0 . $$
Định thức Wronski là $y_1 y_2' - y_1' y_2 = y_1^2 v' = w$, không có không điểm.
:::

Ta gọi cách tìm $y_2$ từ $y_1$ này là **phương pháp hạ bậc**. Tên gọi đến từ một dạng khác của phương pháp: phép thế $y = y_1 v$ cho một phương trình theo $v$ không chứa số hạng $v$, tức là một phương trình cấp một theo $v'$. Kết quả là như nhau.

::: example ex:lvar-legendre-q (Nghiệm thứ hai của phương trình Legendre)
Với $(1 - t^2) y'' - 2t y' + 2y = 0$ trên $(0, 1)$, ta biết $y_1 = t$. Ở đây $p = -2t/(1 - t^2)$, nên $\int p = \ln(1 - t^2)$ và $w = 1/(1 - t^2)$, sai khác một thừa số hằng. Khi đó
$$ v' = \frac{1}{t^2 (1 - t^2)} = \frac{1}{t^2} + \frac{1}{1 - t^2} , \qquad v = -\frac1t + \frac12 \ln \frac{1 + t}{1 - t} , $$
và $y_2 = t v = \frac{t}{2} \ln \frac{1 + t}{1 - t} - 1$. Đây là $Q_1$ của @ex:lvar-legendre. Công thức xuất phát từ khoảng $(0, 1)$, nơi $y_1 \ne 0$, nhưng $Q_1$ là nghiệm của phương trình trên toàn bộ $(-1, 1)$.
:::

Tích phân trong @eq:lvar-reduction thường tính được dưới dạng đóng, như ở đây, nhưng không phải lúc nào cũng vậy. Trong mọi trường hợp, phương pháp cho thấy nghiệm thứ hai có cùng kiểu dáng điệu với $\int w/y_1^2$. Ở những chỗ $y_1$ suy giảm nhanh, $y_2$ tăng.

## Phương trình Euler-Cauchy

Một phương trình dạng
$$ t^2 y'' + a t y' + b y = 0 , \qquad t > 0 , $$ {#eq:lvar-euler-cauchy}
với các hằng số thực $a$ và $b$ là một **phương trình Euler-Cauchy**. Mỗi số hạng giữ nguyên dạng dưới phép co giãn $t \mapsto ct$, vì $t^k \frac{d^k}{dt^k}$ không thay đổi. Điều này gợi ý thử một lũy thừa $y = t^r$. Nó cho $t^r \big( r(r - 1) + a r + b \big)$, nên $t^r$ là nghiệm đúng khi
$$ r(r - 1) + a r + b = 0 . $$ {#eq:lvar-indicial}

::: proposition prop:lvar-euler-cauchy (Nghiệm của phương trình Euler-Cauchy) {lean="none: chứng minh cần các nghiệm ứng với trường hợp nghiệm kép và trường hợp nghiệm phức của phương trình đặc trưng, cùng tính độc lập tuyến tính của chúng, mà thư viện này chưa phát biểu"}
Cho $r_1$, $r_2$ là các nghiệm của @eq:lvar-indicial. Một hệ nghiệm cơ bản của @eq:lvar-euler-cauchy trên $(0, \infty)$ là

1. $t^{r_1}$, $t^{r_2}$ nếu $r_1 \ne r_2$ là số thực;
2. $t^{r}$, $t^{r} \ln t$ nếu $r_1 = r_2 = r$;
3. $t^{\alpha} \cos(\beta \ln t)$, $t^{\alpha} \sin(\beta \ln t)$ nếu $r_{1,2} = \alpha \pm i\beta$ với $\beta \ne 0$.
:::

::: proof
Đặt $t = e^s$ và $u(s) = y(e^s)$. Khi đó $u'(s) = t y'(t)$ và $u''(s) = t^2 y''(t) + t y'(t)$, nên $t^2 y'' = u'' - u'$ và @eq:lvar-euler-cauchy trở thành
$$ u'' + (a - 1) u' + b u = 0 . $$
Đa thức đặc trưng $\lambda^2 + (a - 1)\lambda + b$ của nó chính là đa thức của @eq:lvar-indicial. Theo @thm:lsys-order-n-basis, một hệ nghiệm cơ bản là $e^{r_1 s}, e^{r_2 s}$, hoặc $e^{rs}, s e^{rs}$, hoặc $e^{\alpha s}\cos \beta s, e^{\alpha s} \sin \beta s$ trong ba trường hợp. Với $s = \ln t$, đó là các hàm trong danh sách. Ánh xạ $u \mapsto y = u \circ \ln$ là một song ánh tuyến tính giữa các không gian nghiệm, nên các hàm độc lập vẫn độc lập.
:::

Trên $(-\infty, 0)$, điều tương tự đúng với $|t|$ thay cho $t$. Tại $t = 0$, hệ số dẫn đầu $t^2$ triệt tiêu, và các nghiệm cho thấy điều gì có thể xảy ra tại một điểm như vậy. Chúng có thể trơn tại đó, như $t$ và $t^2$ với $t^2 y'' - 2ty' + 2y = 0$. Chúng có thể tiến ra vô cùng, như $t^{-1}$. Hoặc chúng có thể dao động vô hạn lần, như trong trường hợp thứ ba. Chương 6 cho thấy gần một điểm kỳ dị chính quy, mọi phương trình đều trông giống một phương trình Euler-Cauchy.

::: example ex:lvar-euler-double (Một nghiệm kép)
Với $t^2 y'' - t y' + y = 0$, @eq:lvar-indicial là $r^2 - 2r + 1 = 0$ với nghiệm kép $1$. Các nghiệm là $c_1 t + c_2 t \ln t$. Phương pháp hạ bậc từ $y_1 = t$ cho cùng kết quả: $p = -1/t$, $w = t$, $v' = t / t^2 = 1/t$ và $y_2 = t \ln t$.
:::

Với $t^2 y'' + t y' + y = 0$, các nghiệm của phương trình chỉ số là $\pm i$, và các nghiệm $\cos(\ln t)$ và $\sin(\ln t)$ dao động theo $\ln t$ với chu kỳ $2\pi$. @fig:lvar-euler-cauchy vẽ chúng theo $t$ và theo $\ln t$.

::: figure fig:lvar-euler-cauchy {fig=n4-lvar-euler-cauchy width=0.95}
Các nghiệm $\cos(\ln t)$ (nét liền) và $\sin(\ln t)$ (nét đứt) của $t^2 y'' + t y' + y = 0$. Trái: theo $t \in (0, 1.5]$; các không điểm dồn lại tại $t = 0$, tại các điểm $e^{-k\pi}$ và $e^{-k\pi - \pi/2}$. Phải: cùng các hàm đó theo $\ln t \in [-12, 0.5]$, khi đó chúng trở thành $\cos s$ và $\sin s$. Trong cả hai hình, các không điểm của hai hàm xen kẽ nhau.
:::

## Các không điểm của hai nghiệm xen kẽ nhau

Hình vẽ cho thấy một sự kiện tổng quát. Cho $y_1$, $y_2$ là một hệ nghiệm cơ bản của $y'' + p y' + q y = 0$ trên $J$. Khi đó giữa hai không điểm liên tiếp của $y_1$ trong $J$ có đúng một không điểm của $y_2$. Ta nói rằng các không điểm của $y_1$ và $y_2$ xen kẽ nhau. Chương 8 chứng minh điều này bằng các định lý Sturm, vốn cũng so sánh các không điểm của nghiệm của hai phương trình khác nhau. Với các hàm $\cos$ và $\sin$, đó là sự kiện quen thuộc rằng các không điểm của chúng xen kẽ nhau. Với $\mathrm{Ai}$ và $\mathrm{Bi}$ trong @fig:lvar-basis, các không điểm trên nửa trục âm xen kẽ nhau theo cùng cách.

::: check chk:lvar-second-order
1. Tìm một hệ nghiệm cơ bản của $t^2 y'' + 3t y' + y = 0$ trên $(0, \infty)$ từ @prop:lvar-euler-cauchy.
2. Một nghiệm của $y'' - 2y' + y = 0$ là $e^t$. Tìm một nghiệm thứ hai bằng phương pháp hạ bậc.
3. Những phương trình Euler-Cauchy nào có các nghiệm $t^2$ và $t^3$?
:::

---
title: Không điểm và độ lớn của các hàm Bessel
source: content/N4-ordinary-differential-equations/06-series-solutions/07-frob-bessel-zeros.md
source_hash: "a636ad01"
translator: agent
reviewed_by: ""
---

Các không điểm dương của $J_\nu$ quyết định các âm của một mặt trống và các dạng sóng trong một ống. Mục này chứng tỏ rằng có vô hạn không điểm như vậy, rằng các không điểm của các cấp kề nhau xen kẽ nhau, và chúng cách nhau bao xa. Mục này cũng phát biểu dạng của $J_\nu$ khi $x$ lớn và dùng nó cho mặt trống.

## Vô hạn không điểm

Số hạng $x y'$ trong phương trình Bessel có thể được khử. Theo @exr:lvar-normal-form, hàm $u = \sqrt{x} \, J_\nu(x)$ giải
$$ u'' + \Big( 1 + \frac{\frac14 - \nu^2}{x^2} \Big) u = 0 , \qquad x > 0 . $$ {#eq:frob-bessel-normal}
Thừa số $\sqrt{x}$ không có không điểm, nên $u$ và $J_\nu$ có cùng các không điểm dương. Khi $x$ lớn, hệ số gần bằng $1$, và phương trình gần với $u'' + u = 0$, mà các nghiệm $\sin(x - \varphi)$ có các không điểm cách nhau $\pi$. Định lý so sánh Sturm, được chứng minh ở Chương 8, làm điều này chính xác:

> Nếu $u'' + Q_1 u = 0$ và $v'' + Q_2 v = 0$ trên một khoảng với $Q_2 \ge Q_1$ liên tục, và $u$ là một nghiệm khác $0$ có các không điểm tại $a < b$, thì mọi nghiệm $v$ đều có một không điểm trong $[a, b]$.

Vậy hệ số lớn hơn nghĩa là dao động nhiều hơn. Với @eq:frob-bessel-normal, cho $0 < \kappa < 1$ và chọn $X$ đủ lớn để $1 + (\frac14 - \nu^2)/x^2 \ge \kappa^2$ với $x \ge X$. Hàm $\sin(\kappa(x - a))$ giải $v'' + \kappa^2 v = 0$ và có các không điểm $a$ và $a + \pi/\kappa$. Với mỗi $a \ge X$, định lý so sánh với $Q_1 = \kappa^2$ cho một không điểm của $u$ trong $[a, a + \pi/\kappa]$. Do đó $J_\nu$ có vô hạn không điểm dương $j_{\nu,1} < j_{\nu,2} < \cdots$, và với $k$ lớn, khoảng cách giữa chúng không quá $\pi/\kappa$, với mỗi $\kappa < 1$.

So sánh theo chiều ngược lại cho một chặn dưới. Nếu $\nu > \frac12$ thì hệ số của @eq:frob-bessel-normal nhỏ hơn $1$, và giữa hai không điểm của $u$, hàm $\sin(x - a)$ có một không điểm với mỗi $a$. Vậy hai không điểm liên tiếp của $J_\nu$ cách nhau ít nhất $\pi$. Nếu $0 \le \nu < \frac12$, cùng lập luận với vai trò đổi chỗ cho thấy chúng cách nhau nhiều nhất $\pi$. Với $\nu = \frac12$ khoảng cách đúng bằng $\pi$, theo @prop:frob-bessel-half. Trong mọi trường hợp, khoảng cách dần tới $\pi$.

## Các không điểm xen kẽ nhau

::: example ex:frob-interlace (Sự đan xen của các không điểm)
Giữa hai không điểm dương liên tiếp của $J_\nu$ có đúng một không điểm của $J_{\nu + 1}$, với $\nu \ge 0$. Theo @eq:frob-bessel-derivative, $(x^{-\nu} J_\nu)' = -x^{-\nu} J_{\nu+1}$. Nếu $a < b$ là hai không điểm liên tiếp của $J_\nu$ thì chúng là không điểm của $x^{-\nu} J_\nu$, và theo định lý Rolle đạo hàm của nó có một không điểm trong $(a, b)$, đó là một không điểm của $J_{\nu + 1}$. Tương tự, $(x^{\nu+1} J_{\nu+1})' = x^{\nu+1} J_\nu$ cho một không điểm của $J_\nu$ giữa hai không điểm của $J_{\nu + 1}$. Nếu $J_{\nu+1}$ có hai không điểm trong $(a, b)$ thì $J_\nu$ sẽ có một không điểm giữa chúng, điều này không xảy ra. Cuối cùng, $J_{\nu+1}$ không có không điểm nào trong $(0, j_{\nu,1})$: một không điểm $c$ như vậy sẽ cho một không điểm của $J_\nu$ trong $(0, c)$, theo định lý Rolle áp dụng cho $x^{\nu+1} J_{\nu+1}$ trên $[0, c]$.
:::

Các không điểm đầu tiên, tính bằng phương pháp chia đôi với hàm `BesselJ` của @alg:frob-bessel, nằm trong bảng. Mỗi cột xen kẽ với cột kế tiếp, như ví dụ đã chứng minh.

| $k$ | $j_{0,k}$ | $j_{1,k}$ | $j_{2,k}$ | $j_{3,k}$ |
|---|---|---|---|---|
| 1 | 2.40483 | 3.83171 | 5.13562 | 6.38016 |
| 2 | 5.52008 | 7.01559 | 8.41724 | 9.76102 |
| 3 | 8.65373 | 10.17347 | 11.61984 | 13.01520 |
| 4 | 11.79153 | 13.32369 | 14.79595 | 16.22347 |

## Độ lớn khi $x$ lớn

Định lý so sánh cho khoảng cách giữa các không điểm nhưng không cho vị trí của chúng. Vị trí cần đến pha của $J_\nu$ khi $x$ lớn, điều này đến từ một công thức tích phân cho $J_\nu$ và các phương pháp của N23. Ta phát biểu kết quả [@olver2026, 10.17.3]: khi $x \to \infty$,
$$ J_\nu(x) = \sqrt{\frac{2}{\pi x}} \Big( \cos\Big( x - \frac{\nu\pi}{2} - \frac{\pi}{4} \Big) + O\Big( \frac1x \Big) \Big) , $$ {#eq:frob-bessel-asymptotic}
và $Y_\nu$ có cùng dạng với $\sin$ thay cho $\cos$. Với $\nu = \frac12$ điều này là chính xác, theo @prop:frob-bessel-half. Biên độ $\sqrt{2/(\pi x)}$ đúng là điều mà @eq:frob-bessel-normal dự đoán: $u = \sqrt{x} J_\nu$ gần với một nghiệm của $u'' + u = 0$, với biên độ không đổi. @fig:frob-bessel-asymptotic so sánh $J_0$ với dạng của nó.

::: figure fig:frob-bessel-asymptotic {fig=n4-frob-bessel-asymptotic width=1.0}
Trái: $J_0$ (nét liền) và $\sqrt{2/(\pi x)} \cos(x - \pi/4)$ (nét đứt) với $0 < x \le 12$. Hai đường cong chỉ khác nhau rõ rệt khi $x < 3$. Phải: hiệu của hai hàm với $3 \le x \le 30$. Hiệu này không quá $0.0025$ với $x \ge 10$ và không quá $0.0007$ với $x \ge 25$, và nó giảm như $x^{-3/2}$, tức là độ lớn của số hạng $O(1/x)$ trong @eq:frob-bessel-asymptotic nhân với $\sqrt{2/(\pi x)}$.
:::

Các không điểm của hàm cosin trong @eq:frob-bessel-asymptotic cho xấp xỉ
$$ j_{\nu,k} \approx \Big( k + \frac{\nu}{2} - \frac14 \Big) \pi . $$
Với $\nu = 0$ nó cho $2.356$, $5.498$, $8.639$, $11.781$, so với các giá trị $2.405$, $5.520$, $8.654$, $11.792$ trong bảng. Sai số giảm như $1/k$.

## Mặt trống rung

Một mặt trống là một màng căng trên một đường tròn bán kính $a$ và được giữ cố định ở vành. Độ lệch $w(r, \theta, t)$ của nó trong tọa độ cực thỏa phương trình sóng $w_{tt} = c^2 \Delta w$, trong đó
$$ \Delta w = w_{rr} + \frac{1}{r} w_r + \frac{1}{r^2} w_{\theta\theta} $$
là toán tử Laplace trong tọa độ cực, và $w = 0$ khi $r = a$. Ta tìm các dao động có một tần số $\omega$ duy nhất, dạng $w = R(r) \cos(n\theta) \cos(\omega t)$ với một số nguyên $n \ge 0$. Khi đó phương trình sóng trở thành
$$ R'' + \frac{1}{r} R' + \Big( \frac{\omega^2}{c^2} - \frac{n^2}{r^2} \Big) R = 0 . $$
Với $x = \omega r / c$ đây là phương trình Bessel cấp $n$. Nghiệm phải bị chặn tại tâm, điều này loại trừ $Y_n$, nên $R(r) = J_n(\omega r/c)$ sai khác một thừa số. Điều kiện ở vành $J_n(\omega a/c) = 0$ chỉ cho phép các tần số
$$ \omega_{n,k} = \frac{c}{a} \, j_{n,k} , \qquad n \ge 0 , \quad k \ge 1 . $$
Trên một sợi dây, các tần số bằng $1, 2, 3, \dots$ lần tần số thấp nhất, và âm có một cao độ xác định. Trên mặt trống chúng bằng $j_{n,k}/j_{0,1}$ lần tần số thấp nhất, tức là $1$, $1.593$, $2.136$, $2.295$, $2.653$, $2.917$, v.v., không phải số nguyên. Đó là lý do tiếng trống nghe khác tiếng dây. Các đường nút, nơi màng đứng yên, là các đường tròn $r = a \, j_{n,l}/j_{n,k}$ với $l < k$ và $2n$ tia nơi $\cos(n\theta) = 0$. @fig:frob-opening cho thấy ba trong các dạng dao động đó.

::: check chk:frob-bessel-zeros
1. Chứng tỏ rằng hai không điểm liên tiếp của $J_1$ cách nhau ít nhất $\pi$, và kiểm tra điều đó trong bảng.
2. Dùng @eq:frob-bessel-asymptotic để ước lượng $J_0(100)$ và không điểm $j_{1,10}$.
3. Một mặt trống có tần số thấp nhất $100$ Hz. Tìm tần số của các dạng dao động $(1, 1)$ và $(0, 2)$.
:::

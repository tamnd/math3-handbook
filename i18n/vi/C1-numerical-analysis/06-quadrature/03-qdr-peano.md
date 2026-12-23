---
title: Nhân Peano
source: content/C1-numerical-analysis/06-quadrature/03-qdr-peano.md
source_hash: "a168befa"
translator: agent
reviewed_by: ""
---

N1 đã chứng minh rằng sai số hình thang trên một đoạn con là $\int w f''$ với một hàm trọng $w$ giữ một dấu (@lem:num-trapezoid-panel), và suy ra hằng số $\frac{1}{12}$. Chứng minh sai số của công thức Simpson cần một mẹo riêng. G. Peano nhận ra rằng một lập luận bao quát mọi công thức: một phiếm hàm sai số triệt tiêu trên các đa thức bậc $m$ là một tích phân của $f^{(m + 1)}$ với một hàm cố định. Hàm đó là chủ đề của mục này.

## Nhân

Cho $E(f) = I(f) - Q_n(f)$ là sai số của một công thức trên $[a, b]$ với các nút trong $[a, b]$. Với một số nguyên $m \ge 0$ và một điểm $t$, viết $(x - t)_+^{m}$ cho hàm của $x$ bằng $(x - t)^{m}$ khi $x > t$ và bằng $0$ trong trường hợp còn lại. Nó có $m - 1$ đạo hàm liên tục, và với $m = 0$, nó là một hàm bậc thang.

::: definition def:qdr-peano-kernel (Nhân Peano)
Cho $E$ là sai số của một công thức có bậc chính xác ít nhất $m$. **Nhân Peano** cấp $m$ của $E$ là
$$ K(t) = \frac{1}{m!} \, E\bigl( x \mapsto (x - t)_+^{m} \bigr) , \qquad a \le t \le b , $$
trong đó $E$ tác động lên $(x - t)_+^{m}$ như một hàm của $x$.
:::

::: lean def:qdr-peano-kernel
:::

::: theorem thm:qdr-peano (Định lý nhân Peano) {lean="none: chứng minh cần nhân Peano của một công thức và định lý Taylor với phần dư dạng tích phân, và nó dài"}
Cho $E$ là sai số của một công thức trên $[a, b]$ với các nút trong $[a, b]$ và bậc chính xác ít nhất $m$, và cho $f \in C^{m + 1}[a, b]$. Khi đó
$$ E(f) = \int_a^b K(t) \, f^{(m + 1)}(t) \, dt . $$ {#eq:qdr-peano}
Nếu $K$ không đổi dấu trên $[a, b]$ thì có một $\xi \in [a, b]$ với
$$ E(f) = \frac{E(x^{m + 1})}{(m + 1)!} \, f^{(m + 1)}(\xi) . $$ {#eq:qdr-peano-mean}
:::

::: proof
Công thức Taylor với phần dư dạng tích phân, suy ra từ định lý cơ bản của giải tích bằng $m$ lần tích phân từng phần, cho với $x \in [a, b]$
$$ f(x) = q(x) + \frac{1}{m!} \int_a^x (x - t)^{m} f^{(m + 1)}(t) \, dt = q(x) + \frac{1}{m!} \int_a^b (x - t)_+^{m} f^{(m + 1)}(t) \, dt , $$
trong đó $q$ là đa thức Taylor bậc $m$ tại $a$. Áp dụng $E$. Vì $E(q) = 0$, chỉ còn lại số hạng tích phân. Phần công thức của $E$ tính số hạng này tại các nút, cho $\sum_j w_j \frac{1}{m!} \int_a^b (x_j - t)_+^{m} f^{(m + 1)}(t) \, dt$. Phần tích phân cho một tích phân kép theo $x$ và $t$ của một hàm bị chặn, liên tục trừ trên đường $x = t$, nên có thể đổi thứ tự lấy tích phân. Trong cả hai phần, $E$ đi vào trong tích phân theo $t$, và
$$ E(f) = \int_a^b \frac{1}{m!} E\bigl( (x - t)_+^{m} \bigr) f^{(m + 1)}(t) \, dt = \int_a^b K(t) f^{(m + 1)}(t) \, dt . $$
Nếu $K$ giữ một dấu, định lý giá trị trung bình cho tích phân cho một $\xi$ với $E(f) = f^{(m + 1)}(\xi) \int_a^b K$. Để tìm $\int_a^b K$, áp dụng @eq:qdr-peano cho $f = x^{m + 1}/(m + 1)!$, đạo hàm cấp $m + 1$ của hàm này bằng 1: $\int_a^b K = E(x^{m + 1})/(m + 1)!$.
:::

Hằng số trong @eq:qdr-peano-mean không cần tích phân: nó là sai số của công thức trên một đơn thức. Khi $K$ đổi dấu, @eq:qdr-peano vẫn cho cận sắc $\lvert E(f) \rvert \le \max \lvert f^{(m + 1)} \rvert \int_a^b \lvert K \rvert$.

## Công thức hình thang và công thức Simpson

Với công thức hình thang trên $[0, 1]$ và $m = 1$,
$$ K(t) = \int_0^1 (x - t)_+ \, dx - \frac{1}{2} \bigl( (0 - t)_+ + (1 - t)_+ \bigr) = \frac{(1 - t)^{2}}{2} - \frac{1 - t}{2} = -\frac{t (1 - t)}{2} , $$
hàm này $\le 0$, với $\int_0^1 K = -\frac{1}{12}$. Vậy $E(f) = -\frac{1}{12} f''(\xi)$. Trên một đoạn con độ rộng $h$, phép đổi biến $x = c + sh$ nhân nhân với $h^{2}$ và nhân tích phân với $h$, nên $E = -\frac{h^{3}}{12} f''(\xi)$, và công thức ghép có
$$ I(f) - T_n(f) = -\frac{(b - a) h^{2}}{12} f''(\xi) , $$ {#eq:qdr-trapezoid-exact}
trong đó các giá trị $f''(\xi_k)$ trên các đoạn con được lấy trung bình thành một giá trị nhờ định lý giá trị trung gian. Điều này làm sắc @thm:trapezoidal-error từ một cận thành một đẳng thức.

Với công thức Simpson trên $[-1, 1]$, bậc là 3, nên lấy $m = 3$. Một phép tính trong @exr:qdr-simpson-kernel cho
$$ K(t) = -\frac{(1 - \lvert t \rvert)^{3} (1 + 3 \lvert t \rvert)}{72} , \qquad \int_{-1}^{1} K = -\frac{1}{90} . $$
Hằng số cũng suy ra từ @eq:qdr-peano-mean mà không cần nhân: $E(x^{4}) = \frac{2}{5} - \frac{1}{3}(1 + 0 + 1) = -\frac{4}{15}$, và $-\frac{4}{15}/4! = -\frac{1}{90}$. Trên một đoạn con kép có nửa độ rộng $h$, sai số là $-\frac{h^{5}}{90} f^{(4)}(\xi)$, và công thức ghép có $I - S_n = -\frac{(b - a) h^{4}}{180} f^{(4)}(\xi)$, cũng là một đẳng thức. @fig:qdr-peano-kernels vẽ cả hai nhân.

::: figure fig:qdr-peano-kernels {fig=c1-qdr-peano-kernels width=0.95}
Các nhân Peano của hai công thức. (a) Công thức hình thang trên $[0, 1]$ với $m = 1$: $K(t) = -t(1 - t)/2$, với giá trị nhỏ nhất $-\frac{1}{8}$. (b) Công thức Simpson trên $[-1, 1]$ với $m = 3$: $K(t) = -(1 - \lvert t \rvert)^{3}(1 + 3\lvert t \rvert)/72$, với giá trị nhỏ nhất $-\frac{1}{72}$, vẽ cao gấp 9 lần so với (a). Cả hai đều giữ một dấu, nên dạng giá trị trung bình @eq:qdr-peano-mean áp dụng được.
:::

Một phản ví dụ: công thức Simpson cũng chính xác với các hàm tuyến tính, nên nó có một nhân cấp $m = 1$. Với $0 \le t \le 1$, nhân đó là $\frac{(1 - t)^{2}}{2} - \frac{1 - t}{3} = \frac{(1 - t)(1 - 3t)}{6}$, đổi dấu tại $t = \frac{1}{3}$, và nó chẵn theo $t$. Dạng giá trị trung bình không đúng với nó. Tích phân của nó là $E(x^{2})/2 = 0$, nên dạng giá trị trung bình sẽ cho $E(f) = 0$ với mọi $f$, điều này sai, vì $E(x^{4}) = -\frac{4}{15}$. Nhân cấp cao nhất mới là nhân hữu ích.

## Dùng công thức sai số

Đẳng thức @eq:qdr-trapezoid-exact nói nhiều hơn một cận. Nếu $f'' > 0$ trên $[a, b]$ thì công thức hình thang cho giá trị quá lớn, và công thức trung điểm, có nhân dương (@exr:qdr-midpoint-kernel), cho giá trị quá nhỏ. Vậy hai công thức kẹp tích phân ở giữa. Với $\int_0^1 e^{x}$ và một đoạn con, công thức trung điểm cho $1.6487$, công thức hình thang cho $1.8591$, và $e - 1 = 1.7183$ nằm giữa chúng.

::: pitfall pit:qdr-peano-sign
Dạng giá trị trung bình @eq:qdr-peano-mean chỉ đúng khi nhân giữ một dấu. Với nhiều công thức bậc cao, điều này không xảy ra. Khi đó, hãy dùng cận với $\int \lvert K \rvert$, lớn hơn $\lvert \int K \rvert$, hoặc kiểm tra dấu của nhân bằng số trước khi đưa ra một hằng số sai số.
:::

::: check chk:qdr-peano
1. Tìm nhân cấp $m = 0$ của công thức $Q(f) = f(0)$ trên $[0, 1]$, và suy ra $E(f) = \frac{1}{2} f'(\xi)$.
2. Vì sao $\int_a^b K = E(x^{m + 1})/(m + 1)!$?
3. Dùng @eq:qdr-peano-mean để tìm hằng số sai số của công thức $\frac{3}{8}$ trên $[0, 3]$, biết rằng nhân cấp 3 của nó giữ một dấu.
:::

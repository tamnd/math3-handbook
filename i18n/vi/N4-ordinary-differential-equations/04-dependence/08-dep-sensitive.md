---
title: Sự phụ thuộc nhạy cảm
source: content/N4-ordinary-differential-equations/04-dependence/08-dep-sensitive.md
source_hash: "94d2a221"
translator: agent
reviewed_by: ""
---

Các định lý của chương này đúng trên mỗi khoảng thời gian bị chặn. Một thay đổi nhỏ của điểm xuất phát cho một thay đổi nhỏ của nghiệm cho tới một thời điểm $T$ cho trước. Một phương pháp với bước nhỏ cho một sai số nhỏ cho tới $T$. Cả hai chặn đều chứa thừa số $e^{LT}$. Mục này xem xét một phương trình mà ở đó thừa số này là có thật: các nghiệm tách xa nhau với tốc độ mũ, nhưng vẫn ở trong một tập bị chặn. Hình mở đầu của chương cho thấy hai nghiệm của nó.

## Phương trình Lorenz

Năm 1963 Lorenz nghiên cứu một mô hình đối lưu trong một lớp chất lưu được đun nóng từ bên dưới, rút gọn còn ba phương trình [@lorenz1963]:
$$ x' = \sigma (y - x) , \qquad y' = x (\rho - z) - y , \qquad z' = xy - \beta z , $$ {#eq:dep-lorenz}
với $\sigma = 10$, $\rho = 28$ và $\beta = 8/3$. Nói đại khái, $x$ đo tốc độ của chuyển động cuộn, còn $y$ và $z$ đo các chênh lệch nhiệt độ. Vế phải là một đa thức, nên dòng thuộc lớp $C^\infty$ (@cor:dep-ck) trên miền xác định của nó.

Các điểm cân bằng thỏa $y = x$, $x(\rho - 1 - z) = 0$ và $x^2 = \beta z$. Vậy chúng là gốc tọa độ và hai điểm
$$ C_\pm = \big( \pm\sqrt{\beta(\rho - 1)}, \, \pm\sqrt{\beta(\rho - 1)}, \, \rho - 1 \big) = \big( \pm\sqrt{72}, \, \pm\sqrt{72}, \, 27 \big) . $$
Tại gốc tọa độ ma trận Jacobi có khối $\begin{bmatrix} -10 & 10 \\ 28 & -1 \end{bmatrix}$ theo $(x, y)$, với vết $-11$ và định thức $-270$. Vậy nó có một trị riêng dương, khoảng $11.8$, và gốc tọa độ đẩy các nghiệm ra xa theo một hướng. Độ phân kỳ của trường là
$$ \operatorname{div} \mathbf{f} = -\sigma - 1 - \beta = -\tfrac{41}{3} $$
ở mọi nơi. Theo @prop:dep-volume mỗi miền các trạng thái ban đầu mất thể tích theo hệ số $e^{-41t/3}$.

Thể tích co lại, nhưng không phải mọi nghiệm đều đi tới một điểm cân bằng. Một nghiệm đi vòng quanh $C_+$ vài lần, băng qua để đi vòng quanh $C_-$ vài lần, và cứ thế, theo một kiểu không bao giờ lặp lại. @fig:dep-lorenz cho thấy một nghiệm trong mặt phẳng $(x, z)$. Nó ở lại trong một phần bị chặn của không gian, như mệnh đề tiếp theo chứng minh.

::: proposition prop:dep-lorenz-bounded (Các nghiệm Lorenz bị chặn)
Đặt $V(x, y, z) = x^2 + y^2 + (z - \sigma - \rho)^2$. Dọc theo mỗi nghiệm của @eq:dep-lorenz,
$$ \frac{d}{dt} V = -2 \big( \sigma x^2 + y^2 + \beta z^2 - \beta(\sigma + \rho) z \big) . $$
Có một số $M$ sao cho $V(\mathbf{x}(t)) \le \max\big(V(\mathbf{x}(0)), M\big)$ với mọi $t \ge 0$. Đặc biệt, mỗi nghiệm tồn tại với mọi $t \ge 0$ và bị chặn.
:::

::: proof
Đạo hàm của $V$ dọc theo một nghiệm là
$$ 2x \sigma(y - x) + 2y \big( x(\rho - z) - y \big) + 2(z - \sigma - \rho)(xy - \beta z) . $$
Các số hạng chứa $xy$ là $2\sigma xy + 2\rho xy - 2(\sigma + \rho) xy = 0$, và các số hạng $-2xyz$ và $2xyz$ triệt tiêu nhau. Phần còn lại là $-2\sigma x^2 - 2y^2 - 2\beta z^2 + 2\beta(\sigma + \rho)z$, chính là công thức trên.

Tập $E$ nơi $\sigma x^2 + y^2 + \beta z^2 \le \beta(\sigma + \rho) z$ là một ellipsoid, nên nó compact, và $V$ có một giá trị lớn nhất $M$ trên nó. Ngoài $E$, $\frac{d}{dt}V < 0$. Đặt $c = \max(V(\mathbf{x}(0)), M)$, và giả sử $V(\mathbf{x}(t)) > c$ với một $t > 0$ nào đó trong khoảng cực đại. Gọi $s$ là thời điểm cuối cùng trước $t$ với $V(\mathbf{x}(s)) = c$. Trên $(s, t]$, $V(\mathbf{x}) > c \ge M$, nên $\mathbf{x}$ nằm ngoài $E$, và $V$ giảm ở đó. Khi đó $V(\mathbf{x}(t)) < V(\mathbf{x}(s)) = c$, điều này sai. Vậy nghiệm ở lại trong tập compact $\{V \le c\}$, và theo @thm:exu-blowup nó tồn tại với mọi $t \ge 0$.
:::

::: lean prop:dep-lorenz-bounded
:::

::: figure fig:dep-lorenz {fig=n4-dep-lorenz width=0.55}
Một nghiệm của phương trình Lorenz với $0 \le t \le 40$, từ một điểm xuất phát gần tập hút, vẽ trong mặt phẳng $(x, z)$. Các chấm đánh dấu các điểm cân bằng $C_\pm$ với $z = 27$, mà nghiệm lần lượt đi vòng quanh. Gốc tọa độ là điểm cân bằng thứ ba.
:::

Mệnh đề nói rằng mỗi nghiệm đi vào miền $\{V \le M\}$ và bị chặn. Cùng với sự mất thể tích, điều này có nghĩa là các nghiệm dồn lên một tập bị chặn có thể tích $0$. Tập này được gọi là tập hút Lorenz, và hình vẽ cho thấy một phần của nó. Hình dạng của nó là chủ đề của N10.

## Hai điểm xuất phát

Hình mở đầu dùng điểm xuất phát $\boldsymbol{\xi} \approx (13.79, 12.95, 34.90)$, điểm mà nghiệm từ $(1, 1, 1)$ đạt tới tại thời điểm $20$, và điểm xuất phát thứ hai $\boldsymbol{\xi} + 10^{-8} \mathbf{e}_1$. Cả hai nghiệm được tính bằng phương pháp Runge-Kutta với $h = 0.001$. @fig:dep-error-growth cho thấy khoảng cách $d(t)$ của chúng trên thang lôgarit. Cho tới $d \approx 10^{-2}$, lôgarit của $d$ tăng dọc theo một đường thẳng, với nhiều gợn sóng nhỏ, và một đường thẳng khớp với phần này có hệ số góc $0.88$. Vậy trung bình khoảng cách tăng như $e^{0.88 t}$. Khoảng cách lần đầu đạt $1$ tại $t \approx 18.2$, với bước $0.001$ và với bước $0.0005$. Sau đó nó ngừng tăng, vì cả hai nghiệm ở lại trên tập hút bị chặn, và nó lên xuống trong khoảng từ chừng $1$ tới kích thước của tập hút.

::: figure fig:dep-error-growth {fig=n4-dep-error-growth width=0.8}
Khoảng cách $d(t)$ trong $\mathbb{R}^3$ giữa hai nghiệm Lorenz của hình mở đầu, xuất phát ở khoảng cách $10^{-8}$, trên thang lôgarit. Đường nét đứt có hệ số góc $0.88$ được khớp với phần mà $d < 10^{-2}$. Sau thời điểm $18$ khoảng cách có cỡ bằng kích thước của tập hút và ngừng tăng.
:::

Theo @eq:dep-two-starts khoảng cách có thể tăng nhiều nhất như $e^{Lt}$, với một hằng số Lipschitz $L$ trên một miền chứa tập hút. Dọc theo nghiệm đã tính, chuẩn toán tử $\lVert D\mathbf{f} \rVert$ đạt khoảng $30$, nên chặn này cho phép tăng nhiều hơn hẳn mức tăng quan sát được. Tốc độ thật đến từ phương trình biến phân. Dọc theo nghiệm, trung bình $X(t)$ kéo dãn một hướng khoảng $e^{0.88t}$ lần, trong khi $\det X(t) = e^{-41t/3}$ theo công thức Liouville.

Hành vi trong hình có một tên gọi.

::: definition def:dep-sensitive (Sự phụ thuộc nhạy cảm vào điều kiện ban đầu)
Cho $A$ là một tập bất biến của một dòng $\varphi$ mà trên đó mọi nghiệm tồn tại với $t \ge 0$. Dòng có **sự phụ thuộc nhạy cảm vào điều kiện ban đầu** trên $A$ nếu có một $\delta > 0$ với tính chất sau. Với mỗi $\boldsymbol{\xi} \in A$ và mỗi $\varepsilon > 0$ có một điểm $\boldsymbol{\eta} \in A$ với $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert < \varepsilon$ và một thời điểm $t \ge 0$ với $\lVert \varphi_t(\boldsymbol{\eta}) - \varphi_t(\boldsymbol{\xi}) \rVert \ge \delta$.
:::

::: lean def:dep-sensitive
:::

Định nghĩa này không mâu thuẫn với @prop:dep-flow-continuous. Tính liên tục cố định thời điểm $T$ trước, rồi mới đòi một $\varepsilon$ nhỏ. Sự phụ thuộc nhạy cảm cố định $\varepsilon$ trước, rồi để thời gian tăng. Theo @eq:dep-two-starts thời điểm $t$ trong định nghĩa ít nhất là $\tfrac1L \log(\delta/\varepsilon)$, nên nó chỉ tăng như lôgarit của độ chính xác.

Định nghĩa đáng quan tâm trên một tập bị chặn. Dòng $\varphi_t(\xi) = \xi e^t$ của $x' = x$ trên $\mathbb{R}$ có sự phụ thuộc nhạy cảm, nhưng các nghiệm của nó rời khỏi mọi tập bị chặn. Trong dòng Lorenz các nghiệm bị chặn, và các nghiệm gần nhau tách xa nhau. Từ các tính toán của mình Lorenz rút ra rằng các trạng thái ban đầu khác nhau chút ít có thể tiến triển thành các trạng thái khác nhau đáng kể [@lorenz1963]. Một chứng minh rằng dòng của ông có sự phụ thuộc nhạy cảm khó hơn nhiều và nằm ngoài phạm vi cuốn sách này.

## Tính toán có thể cho gì

Một phương pháp số mắc một sai số nhỏ ở mỗi bước, và trên tập hút Lorenz phương trình làm các sai số này tăng lên như một thay đổi của điểm xuất phát. Vậy một nghiệm tính được chỉ gần nghiệm chính xác trong một thời gian có hạn. Hai lần chạy từ $\boldsymbol{\xi}$ với các bước $0.001$ và $0.0005$ khác nhau $5.4 \cdot 10^{-6}$ tại thời điểm $10$, và khoảng cách của chúng đạt $1$ tại $t \approx 21.8$. Ngay cả sai số làm tròn, cỡ $10^{-16}$, cũng tăng tới cỡ $1$ trong một thời gian khoảng $40$ với tốc độ $0.88$. Không phương pháp nào trong số học dấu phẩy động tính được nghiệm từ $\boldsymbol{\xi}$ tại thời điểm $100$.

Cái còn lại là thống kê của chuyển động. Trên $[20, 220]$ trung bình theo thời gian của $z(t)$, tính từ ba điểm xuất phát với hai cỡ bước cho mỗi điểm, nằm giữa $23.49$ và $23.71$ trong cả sáu lần chạy, mặc dù sáu nghiệm khác nhau hoàn toàn.

Dung sai của một bộ giải như trong @sec:dep-step-control không thay đổi điều này. Nó kiểm soát sai số của mỗi bước, và khi đó sai số toàn cục khoảng $\mathrm{tol}$ nhân với hệ số tăng $e^{0.88t}$. Với lò xo của mục trước hệ số này khoảng $1$. Trên tập hút hệ số này khoảng $4 \cdot 10^{7}$ tại $t = 20$ và $10^{38}$ tại $t = 100$.

::: check chk:dep-sensitive
1. Hãy kiểm tra rằng $C_+ = (\sqrt{72}, \sqrt{72}, 27)$ là một điểm cân bằng của @eq:dep-lorenz.
2. Hai nghiệm của một hệ tách xa nhau với tốc độ $e^{0.9t}$. Điểm xuất phát được biết với độ chính xác $10^{-6}$, và nghiệm còn dùng được khi sai số dưới $0.1$. Nghiệm dùng được trong bao lâu? Bao lâu nếu điểm xuất phát được biết với độ chính xác $10^{-12}$?
3. Phép quay $x' = -y$, $y' = x$ có sự phụ thuộc nhạy cảm vào điều kiện ban đầu trên đường tròn đơn vị không? Tại sao?
:::

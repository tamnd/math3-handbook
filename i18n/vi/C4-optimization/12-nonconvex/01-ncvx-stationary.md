---
title: "Điểm dừng"
source: content/C4-optimization/12-nonconvex/01-ncvx-stationary.md
source_hash: "fdd6b8bb"
translator: agent
reviewed_by: ""
---

Với một hàm lồi, một điểm tại đó gradient triệt tiêu là một điểm cực tiểu toàn cục (@prop:cvxf-minimizers). Không có tính lồi thì mối liên hệ này bị phá vỡ, và mục này hỏi phương pháp hạ gradient còn hứa hẹn được điều gì.

## Các điểm tới hạn không phải là cực tiểu

Quy tắc Fermat nói rằng tại một điểm cực tiểu địa phương $x^*$ của một hàm khả vi, $\nabla f(x^*) = 0$ (@thm:fermat-rn). Một điểm với $\nabla f(x) = 0$ là một [[critical-point-rn|điểm tới hạn]]. Mệnh đề đảo của quy tắc Fermat sai theo hai cách, như @fig:ncvx-cubic cho thấy.

Hàm $f(x) = x^3$ có $f'(0) = 0$, nhưng $x^3 < 0$ với $x < 0$ và $x^3 > 0$ với $x > 0$. Vậy $0$ là một điểm tới hạn không phải cực tiểu cũng không phải cực đại. Hàm $f(x) = x^4 - x^2$ có $f'(x) = 2x(2x^2 - 1)$, với ba điểm tới hạn. Điểm $0$ là một cực đại địa phương, và $\pm 1/\sqrt2$ là các điểm cực tiểu toàn cục. Một phương pháp xuất phát tại $0$ và đi theo gradient sẽ không bao giờ di chuyển.

::: figure fig:ncvx-cubic {fig=c4-ncvx-cubic width=1}
Các điểm tới hạn không phải là cực tiểu. (a) $f(x) = x^3$ có $f'(0) = 0$ và đổi dấu tại $0$, nên $0$ không phải là một cực trị địa phương. (b) $f(x) = x^4 - x^2$ có các điểm tới hạn $0$, một cực đại địa phương, và $\pm 1/\sqrt2$, hai điểm cực tiểu toàn cục với giá trị $-\frac14$.
:::

Trong nhiều biến hơn có một loại điểm tới hạn thứ ba, [[saddle-point|điểm yên ngựa]], nơi $f$ đi lên theo một số hướng và đi xuống theo các hướng khác (@sec:ncvx-saddles). Ở đây ta đòi hỏi ít hơn một cực tiểu.

::: definition def:ncvx-eps-stationary (Điểm ε-dừng)
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ khả vi và cho $\varepsilon > 0$. Một điểm $x$ là một **điểm ε-dừng** của $f$ nếu $\lVert \nabla f(x) \rVert \le \varepsilon$.
:::

::: lean def:ncvx-eps-stationary
:::

Một điểm ε-dừng không nhất thiết nằm gần một điểm tới hạn. Hàm $f(x) = \arctan x$ bị chặn dưới bởi $-\pi/2$ và có $f'(x) = 1/(1 + x^2) > 0$, nên nó không có điểm tới hạn nào. Thế nhưng mọi $x$ với $\lvert x \rvert \ge \sqrt{1/\varepsilon - 1}$ đều là điểm ε-dừng.

## Phương pháp hạ gradient tìm được một điểm ε-dừng

Ta phát biểu lại @thm:gdes-nonconvex-rate cho mọi bước $t \in (0, 2/L)$ và chuyển nó thành một số đếm các bước, với $f_{\inf} = \inf f$.

::: theorem thm:ncvx-gd-stationary (Phương pháp hạ gradient tìm được các điểm ε-dừng)
Cho $f$ là L-trơn (@def:cvxf-l-smooth) và bị chặn dưới. Cho $x_{k+1} = x_k - t \nabla f(x_k)$ với một bước cố định $0 < t < 2/L$. Khi đó với mỗi $k \ge 1$
$$ \min_{0 \le j < k} \lVert \nabla f(x_j) \rVert^2 \le \frac{f(x_0) - f_{\inf}}{k \, t (1 - L t/2)} . $$ {#eq:ncvx-gd-stationary}
Với $t = 1/L$, vế phải là $2L(f(x_0) - f_{\inf})/k$. Khi đó với mỗi $\varepsilon > 0$ có một chỉ số $j \le 2L(f(x_0) - f_{\inf})/\varepsilon^2$ với $\lVert \nabla f(x_j) \rVert \le \varepsilon$.
:::

::: lean thm:ncvx-gd-stationary
:::

Kế hoạch của chứng minh giống như của @thm:gdes-nonconvex-rate, và @exr:ncvx-gd-stationary-proof yêu cầu các chi tiết.

1. Theo cận một bước @eq:gdes-one-step với $g = \nabla f(x_j)$, mỗi bước hạ $f$ ít nhất $t(1 - Lt/2) \lVert \nabla f(x_j) \rVert^2$.
2. Cộng các cận này với $j = 0, \dots, k - 1$. Các giá trị triệt tiêu lẫn nhau theo kiểu ống lồng, và $f(x_k) \ge f_{\inf}$.
3. Giá trị nhỏ nhất của $k$ số không vượt quá trung bình của chúng. Để đếm số bước, lấy số nguyên nhỏ nhất $k > 2L(f(x_0) - f_{\inf})/\varepsilon^2$.

Thừa số $t(1 - Lt/2)$ lớn nhất tại $t = 1/L$, nơi nó bằng $1/(2L)$. Định lý không nói gì về điểm $x_j$ ngoài gradient của nó.

Phương pháp dừng tại điểm lặp ε-dừng đầu tiên:

::: algorithm alg:ncvx-gd-stationary (Phương pháp hạ gradient tới một điểm ε-dừng) {lean="none: thủ tục làm việc với các số dấu phẩy động và một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: gradient $\nabla f$, một điểm xuất phát $x_0$, một bước $t > 0$ và một dung sai $\varepsilon > 0$.
1. với $k = 0, 1, 2, \dots$:
2. | đặt $g = \nabla f(x_k)$
3. | nếu $\lVert g \rVert \le \varepsilon$, trả về $x_k$
4. | đặt $x_{k+1} = x_k - t g$
:::

Hàm `GD` thực hiện các dòng 2 đến 4:

```go file=examples/C4/nonconvex/nonconvex.go region=gd-stationary
g := grad(x)
if Norm(g) <= eps {
    return x, k
}
for i := range x {
    x[i] -= t * g[i]
}
```

Lấy hàm $f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4$ của @sec:ncvx-saddles, với $L = 8$ trên miền mà các điểm lặp đi qua (@prop:ncvx-saddle-example), và $f_{\inf} = -\frac14$. Từ $(1, \frac12)$, nơi $f = 0.390625$, cận là $2 \cdot 8 \cdot 0.640625 / \varepsilon^2 = 10.25/\varepsilon^2$. Hàm `GD` với $t = \frac18$ dừng sau $18$, $35$ và $52$ bước với $\varepsilon = 10^{-1}$, $10^{-2}$ và $10^{-3}$, so với các cận $1025$, $102500$ và $1.025 \times 10^7$ (`TestGDStationary`). Gần điểm cực tiểu $(0, 1)$ ma trận Hesse xác định dương và sự hội tụ là tuyến tính, khoảng $17$ bước cho mỗi chữ số, điều mà cận này không thấy được.

## Cận này không thể cải thiện

Trên một hàm không may và với $\varepsilon$ nhỏ, bậc $1/\varepsilon^2$ là tốt nhất có thể cho mọi phương pháp chỉ dùng các giá trị và các gradient. Năm 2020, Y. Carmon, J. C. Duchi, O. Hinder và A. Sidford đã chứng minh rằng với mỗi phương pháp như vậy có một hàm L-trơn với $f(x_0) - f_{\inf} \le \Delta$ trong một không gian có số chiều cao. Trên hàm đó, phương pháp cần ít nhất $c L \Delta / \varepsilon^2$ gradient để đạt một điểm ε-dừng [@carmon2020]. Ở đây $c > 0$ là một hằng số tuyệt đối, và kết quả này cũng đúng cho các phương pháp có các lựa chọn ngẫu nhiên. Vậy trong các phương pháp bậc nhất, phương pháp hạ gradient là tối ưu cho mục đích này, sai khác một thừa số hằng.

## Các điểm giới hạn

Chứng minh của @thm:ncvx-gd-stationary cho thấy chuỗi $\sum_j \lVert \nabla f(x_j) \rVert^2$ hội tụ, nên $\nabla f(x_k) \to 0$.

::: proposition prop:ncvx-limit-points (Các điểm giới hạn là tới hạn)
Cho $f$ là L-trơn và bị chặn dưới, và cho $0 < t < 2/L$. Mọi điểm giới hạn của các điểm lặp của phương pháp hạ gradient với bước $t$ đều là một điểm tới hạn của $f$.
:::

::: proof
Cho $x_{k_i} \to \bar x$ theo một dãy con. Vì $\nabla f(x_k) \to 0$ và $\nabla f$ liên tục, $\nabla f(\bar x) = \lim_i \nabla f(x_{k_i}) = 0$.
:::

::: lean prop:ncvx-limit-points
:::

Mệnh đề này không nói rằng các điểm lặp hội tụ. Chúng có thể không có điểm giới hạn nào, như trên $\arctan x$. Chúng cũng có thể có nhiều điểm giới hạn. P.-A. Absil, R. Mahony và B. Andrews mô tả một hàm trơn có dạng một chiếc mũ, dương bên trong hình tròn đơn vị và bằng không bên ngoài nó [@absil2005]. Trên hàm đó, các điểm lặp của một phương pháp giảm đi theo đường xoắn ốc về phía đường tròn đơn vị, và mọi điểm của đường tròn đều là một điểm giới hạn. @sec:ncvx-pl đưa ra một điều kiện dưới đó các điểm lặp thực sự hội tụ, và @sec:ncvx-saddles hỏi chúng tìm được những điểm tới hạn nào.

::: check chk:ncvx-stationary
Cho $f(x) = \arctan x$. Chứng minh rằng $f$ là L-trơn với $L = 3\sqrt3/8$. Chạy phương pháp hạ gradient với $t = 1$ từ $x_0 = 0$. Vì sao các điểm lặp giảm, và vì sao chúng không có điểm giới hạn nào? @eq:ncvx-gd-stationary cho gì sau $k$ bước?
:::

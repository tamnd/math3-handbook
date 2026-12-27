---
title: "Sự tăng trưởng từ các cực điểm"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/01-melh-opening.md
source_hash: "8cb92b9a"
translator: agent
reviewed_by: ""
---

## Một bảng đòi hỏi một lý do

Ta viết $D(x) = \sum_{n \ge 1} d(n) e^{-nx}$ với $x > 0$. Chuỗi hội tụ, vì $d(n) \le n$. Bảng sau so sánh $D(x)$ với các xấp xỉ
$$ A_1(x) = \frac{\gamma - \ln x}{x} , \qquad A_2(x) = A_1(x) + \frac14 , \qquad A_3(x) = A_2(x) - \frac{x}{144} . $$ {#eq:melh-three-terms}

| $x$ | $D(x)$ | $A_1(x)$ | $A_2(x)$ | $A_3(x)$ |
| --- | --- | --- | --- | --- |
| $1$ | $0.8202595$ | $0.5772157$ | $0.8272157$ | $0.8202712$ |
| $0.1$ | $29.0473131229$ | $28.7980075790$ | $29.0480075790$ | $29.0473131345$ |
| $0.01$ | $518.488515645$ | $518.238585089$ | $518.488585089$ | $518.488515645$ |

Với $x = 0.1$, chín chữ số đầu của $D$ và $A_3$ trùng nhau. Với $x = 0.01$, hiệu $D - A_3$ là $-1.2 \cdot 10^{-11}$.

Số hạng đầu tiên có thể đoán được. Do tính đối xứng, $D(x)$ đếm các điểm nguyên $(k, m)$ với trọng số $e^{-kmx}$, và lấy tổng theo $k$ ta được $D(x) = \sum_{m \ge 1} \frac{1}{e^{mx} - 1}$. Với $mx$ nhỏ, một số hạng xấp xỉ bằng $\frac{1}{mx}$, còn các số hạng có $mx > 1$ thì nhỏ. Vậy $D(x)$ xấp xỉ bằng $\frac1x \sum_{m \le 1/x} \frac1m$, tức là khoảng $\frac1x \ln \frac1x$. Nhưng các số $\gamma$, $\frac14$ và $-\frac{1}{144}$ không đến từ một phép đoán như vậy.

## Từ tổng đến một tích

Ta dùng tích phân Euler dưới dạng $\int_0^\infty e^{-nx} x^{s-1} \, dx = n^{-s} \Gamma(s)$ với $\operatorname{Re} s > 0$. Ta nhân với $d(n)$ rồi cộng theo $n$. Với $\operatorname{Re} s > 1$, tổng các tích phân của các môđun là $\sum d(n) n^{-\operatorname{Re} s} \Gamma(\operatorname{Re} s) < \infty$, nên ta có thể đổi thứ tự của tổng và tích phân (@thm:fub-tonelli, @thm:fub-fubini). Vì $\sum d(n) n^{-s} = \zeta(s)^2$, ta được
$$ \int_0^\infty D(x) \, x^{s-1} \, dx = \Gamma(s) \, \zeta(s)^2 \qquad (\operatorname{Re} s > 1) . $$ {#eq:melh-divisor-transform}
Vế trái chỉ có nghĩa với $\operatorname{Re} s > 1$, nhưng vế phải là một hàm phân hình trên cả mặt phẳng. Tính từ bên phải, các cực điểm đầu tiên là $1$, $0$ và $-1$. Ta tính các thặng dư của $\Gamma(s) \zeta(s)^2 x^{-s}$ tại đó.

*Tại* $s = 1$. Đặt $w = s - 1$. Ta có $\Gamma(1 + w) = 1 - \gamma w + O(w^2)$ và $x^{-s} = \frac1x (1 - w \ln x + O(w^2))$. Trong @eq:gz-zeta-minus-pole, giá trị tại $s = 1$ là $\sum_n \big( \frac1n - \ln \frac{n+1}{n} \big) = \gamma$, nên $\zeta(1 + w) = \frac1w + \gamma + O(w)$. Do đó
$$ \Gamma(s) \zeta(s)^2 x^{-s} = \frac1x \Big( \frac{1}{w^2} + \frac{2\gamma}{w} + O(1) \Big) \big( 1 - (\gamma + \ln x) w + O(w^2) \big) , $$
và thặng dư là $\frac1x (2\gamma - \gamma - \ln x) = \frac{\gamma - \ln x}{x}$.

*Tại* $s = 0$ và $s = -1$. Ở đây $\Gamma$ có các thặng dư $1$ và $-1$ (@prop:gz-gamma-residues), và $\zeta(0) = -\frac12$, $\zeta(-1) = -\frac{1}{12}$ (@prop:gz-zeta-bernoulli). Các thặng dư là $\frac14$ và $-\frac{x}{144}$.

Đó là ba số hạng của @eq:melh-three-terms. Tại $s = -2$ hàm không có cực điểm, vì $\zeta(-2) = 0$. Tại $s = -3$ thặng dư là $-\frac16 \cdot \frac{1}{120^2} \, x^3 = -\frac{x^3}{86400}$. Với $x = 0.1$, số này là $-1.1574 \cdot 10^{-8}$, và nếu tính với nhiều chữ số hơn trong bảng thì $D - A_3 = -1.1575 \cdot 10^{-8}$. Vậy thặng dư này giải thích cả sai số.

Vì sao tổng các thặng dư cho $D(x)$? Ta cần một công thức đi ngược từ vế phải của @eq:melh-divisor-transform về $D$, như tích phân Bromwich làm đối với biến đổi Laplace. Khi đó ta có thể dời đường lấy tích phân qua các cực điểm. Và ta muốn biết trước rằng một số hạng $\frac{\ln x}{x}$ ứng với một cực điểm kép tại $1$. Ba mục tiếp theo làm việc này cho một hàm tổng quát.

::: check chk:melh-opening
1. Cực điểm của $\Gamma(s) \zeta(s)^2$ tại $s = -5$ cho số hạng nào? Dùng $\zeta(-5) = -\frac{1}{252}$.
2. Thay $d(n)$ bằng $1$. Bạn được hàm $D$ nào, và ba số hạng đầu của khai triển của hàm ấy tại 0 là gì? So sánh với các thặng dư của $\Gamma(s) \zeta(s) x^{-s}$.
:::

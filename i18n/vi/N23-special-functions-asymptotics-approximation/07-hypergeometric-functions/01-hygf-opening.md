---
title: "Con lắc và một chuỗi tổng quát"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/01-hygf-opening.md
source_hash: "dcb4ddb2"
translator: agent
reviewed_by: ""
---

## Một chu kỳ dưới dạng chuỗi

Một con lắc dao động giữa các góc $-\theta_0$ và $\theta_0$. Góc của con lắc thỏa mãn phương trình $\theta'' = -\frac gL \sin \theta$, và các dao động nhỏ có chu kỳ $T_0 = 2\pi \sqrt{L/g}$. Với các dao động lớn hơn, N5 đã tìm được chu kỳ chính xác từ năng lượng (@eq:ell-pendulum):
$$ \frac{T}{T_0} = \frac2\pi \, K \Big( \sin \frac{\theta_0}{2} \Big) , \qquad K(k) = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 - k^2 \sin^2 \varphi}} \quad (0 \le k < 1) . $$ {#eq:hygf-pendulum}
Trong chương này, đối số của $K$ luôn là *môđun* $k$. Nhiều bảng và nhiều chương trình dùng tham số $m = k^2$ thay cho $k$.

Ta tính $K$ bằng một chuỗi. Chuỗi nhị thức (@prop:cps-binomial) cho
$$ \frac{1}{\sqrt{1 - k^2 \sin^2 \varphi}} = \sum_{n=0}^{\infty} \frac{(\frac12)_n}{n!} \, k^{2n} \sin^{2n} \varphi , $$
với ký hiệu Pochhammer $(a)_n = a(a + 1) \cdots (a + n - 1)$ của @eq:gmfn-pochhammer. Với $k < 1$, chuỗi hội tụ đều theo $\varphi$, nên ta có thể lấy tích phân từng số hạng. Với $t = \sin^2 \varphi$ và @prop:gz-beta-gamma, ta có
$$ \int_0^{\pi/2} \sin^{2n} \varphi \, d\varphi = \frac12 \int_0^1 t^{n - 1/2} (1 - t)^{-1/2} \, dt = \frac{\Gamma(n + \frac12) \, \Gamma(\frac12)}{2 \, \Gamma(n + 1)} = \frac\pi2 \cdot \frac{(\frac12)_n}{n!} . $$
Kết quả là
$$ \frac2\pi \, K(k) = \sum_{n=0}^{\infty} \bigg( \frac{(\frac12)_n}{n!} \bigg)^2 k^{2n} = 1 + \frac{k^2}{4} + \frac{9 k^4}{64} + \frac{25 k^6}{256} + \cdots , \qquad 0 \le k < 1 . $$ {#eq:hygf-k-series}
Mọi số hạng đều dương, nên mỗi tổng riêng đều nhỏ hơn giá trị đúng. @fig:hygf-pendulum cho thấy hai tổng riêng.

::: figure fig:hygf-pendulum {fig=n23-hygf-pendulum width=0.8}
Tỉ số $T/T_0$ theo biên độ $\theta_0$ từ $0^\circ$ đến $175^\circ$ (nét đậm). Bên dưới là các tổng riêng $1 + \frac{k^2}{4}$ và $1 + \frac{k^2}{4} + \frac{9k^4}{64}$ của @eq:hygf-k-series với $k = \sin \frac{\theta_0}{2}$. Dấu chấm là giá trị $1.1803$ tại $90^\circ$.
:::

::: example ex:hygf-period (Chu kỳ tại 90 độ)
Với $\theta_0 = 90^\circ$, ta có $k^2 = \sin^2 45^\circ = \frac12$. Giá trị chính xác là $T/T_0 = 1.1803405990$. Hai số hạng của chuỗi cho $1 + \frac18 = 1.125$, và ba số hạng cho $1.160156$. Với các dao động nhỏ, $\sin^2 \frac{\theta_0}{2} \approx \frac{\theta_0^2}{4}$, và chuỗi trở thành quy tắc quen thuộc $T/T_0 \approx 1 + \frac{\theta_0^2}{16}$. Tại $\theta_0 = \frac\pi2$, quy tắc này cho $1.154213$, và sai số của quy tắc (giá trị theo quy tắc trừ giá trị đúng) là $-0.0261$.

Số hạng chứa $k^{2n}$ ở đây gần bằng $\frac{2^{-n}}{\pi n}$, và 31 số hạng cho một sai số dưới $10^{-11}$. Với $\theta_0 = 175^\circ$, ta có $k^2 = 0.998097$, và chuỗi cần hàng nghìn số hạng. @sec:hygf-connection tìm một công thức tốt hơn cho trường hợp này.
:::

## Tỉ số của hai số hạng

Chuỗi @eq:hygf-k-series thuộc loại nào? Tỉ số của hai số hạng liên tiếp là
$$ \frac{\text{số hạng } n + 1}{\text{số hạng } n} = \frac{(n + \frac12)(n + \frac12)}{(n + 1)(n + 1)} \, k^2 . $$
Đây là một hàm hữu tỉ của $n$, nhân với một số cố định. Một số chuỗi khác mà ta đã biết cũng có tính chất này.

| Hàm | Chuỗi | Tỉ số của số hạng $n + 1$ và số hạng $n$ |
| --- | --- | --- |
| $\frac1z \operatorname{Log}(1 + z)$ | $\sum \frac{(-1)^n z^n}{n + 1}$ | $\frac{(n + 1)(n + 1)}{(n + 2)(n + 1)} \cdot (-z)$ |
| $\frac1z \arcsin z$ | $\sum \frac{(1/2)_n}{n!} \cdot \frac{z^{2n}}{2n + 1}$ | $\frac{(n + 1/2)(n + 1/2)}{(n + 3/2)(n + 1)} \cdot z^2$ |
| $(1 - z)^{-a}$ | $\sum \frac{(a)_n}{n!} \, z^n$ | $\frac{(n + a)(n + b)}{(n + b)(n + 1)} \cdot z$ |

Trong hàng cuối, $b$ là một số bất kỳ không thuộc $\{0, -1, -2, \dots\}$. Một dạng chung chứa cả con lắc và ba hàng của bảng: với ba tham số $a$, $b$, $c$, tỉ số là
$$ \frac{(n + a)(n + b)}{(n + c)(n + 1)} \cdot z . $$ {#eq:hygf-quotient}
Biến $z$ thay cho $k^2$, $-z$, $z^2$ hoặc $z$. Nếu số hạng đầu tiên là 1 thì các tỉ số xác định toàn bộ chuỗi. Từ đó ta được một hàm của ba tham số và một biến. Một định lý về hàm này là một định lý đồng thời về lôgarit, arcsin, lũy thừa, tích phân eliptic và nhiều đa thức.

Chuỗi của hàm mũ có tỉ số $\frac{z}{n + 1}$. Tỉ số này không có thừa số nào chứa $n$ ở tử số, nên đây là một trường hợp giới hạn, và các hàm Bessel cũng vậy. @sec:hygf-confluent xét một họ nằm giữa hai loại này.

::: check chk:hygf-opening
1. Tính $T/T_0$ với $\theta_0 = 60^\circ$ bằng ba số hạng của @eq:hygf-k-series.
2. Các số $a$, $b$, $c$ nào ứng với chuỗi $\sum_{n \ge 0} \frac{z^n}{2n + 1}$?
3. Chuỗi $\sum_{n \ge 0} \frac{z^n}{n^2 + 1}$ có tỉ số dạng @eq:hygf-quotient hay không? Bạn được phép dùng các tham số phức và thêm một thừa số.
:::

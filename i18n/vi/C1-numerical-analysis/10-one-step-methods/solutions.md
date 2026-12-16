---
title: "Lời giải"
source: content/C1-numerical-analysis/10-one-step-methods/solutions.md
source_hash: "c8e302cd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:osm-ivp
1. Với $y_1 = u$, $y_2 = u'$, $y_3 = u''$: $y_1' = y_2$, $y_2' = y_3$, $y_3' = -y_1 y_3$, và $y(0) = (0, 0, 1)$.
2. $f(y) = (y_2, -\sin y_1)$, và $\lvert \sin y_1 - \sin z_1 \rvert \le \lvert y_1 - z_1 \rvert$, nên $\lvert f(y) - f(z) \rvert_\infty \le \lvert y - z \rvert_\infty$, và $L = 1$.
3. Theo @eq:osm-growth, không quá $e^{10} \cdot 10^{-8} \approx 2.2 \cdot 10^{-4}$.
:::

::: answer chk:osm-one-step
1. $\Phi(t, y; h) = f(t + \frac{1}{2} h, y + \frac{1}{2} h f(t, y))$ dần tới $f(t, y)$ khi $h \to 0$, vì $f$ liên tục.
2. Sai số xấp xỉ $C h^{3}$, nên nó giảm 8 lần, còn khoảng $1.25 \cdot 10^{-5}$.
3. Theo @lem:osm-discrete-gronwall với $h \Lambda = 0.01$: $a_{100} \le 10^{-6} (e - 1)/0.01 \approx 1.7 \cdot 10^{-4}$.
:::

::: answer chk:osm-taylor
1. $f^{[1]} = f_t + f_y f = 1 - (t - y) = 1 + y - t$, nên $y_{n + 1} = y_n + h (t_n - y_n) + \frac{1}{2} h^{2} (1 + y_n - t_n)$.
2. Với $f = y$, mọi $f^{[k]}$ đều bằng $y$, nên $\Phi = (1 + \frac{1}{2} h + \dots + h^{p - 1}/p!) \, y$, và $y_{n + 1} = y_n + h \Phi$ cho điều cần chứng minh.
3. $3 a_3 = 2 a_0 a_2 + a_1^{2} = 2 a_0^{4} + a_0^{4}$, nên $a_3 = a_0^{4}$, và $f^{[2]}/3! = 6 y^{4}/6 = y^{4}$.
:::

::: answer chk:osm-runge-kutta
1. $c = (0, \frac{1}{2})$, $a_{21} = \frac{1}{2}$, $b = (0, 1)$: $\sum b_i = 1$ và $\sum b_i c_i = \frac{1}{2}$.
2. Không. Đó là phương pháp Euler, vì $k_2$ có trọng số 0, và $\sum b_i c_i = 0 \ne \frac{1}{2}$.
3. $\log_2 (4.1 \cdot 10^{-6} / 2.6 \cdot 10^{-7}) = \log_2 15.8 \approx 3.98$, nên bậc 4.
:::

::: answer chk:osm-step-control
1. Theo @eq:osm-half-steps với $p = 4$: khoảng $3 \cdot 10^{-8} / 15 = 2 \cdot 10^{-9}$.
2. Bước bị loại, vì $\mathrm{err} > 1$. Khi đó $0.9 \cdot 32^{-1/5} = 0.9 \cdot 0.5 = 0.45$, nằm giữa $0.2$ và $5$, nên $h_{\mathrm{new}} = 0.45 h$.
3. Giá trị nấc cuối là $y_{n + 1}$ mới, nên $k_7$ là $k_1$ của bước tiếp theo, và một bước được chấp nhận chỉ cần 6 lần tính mới.
:::

::: answer chk:osm-implicit
1. Euler ẩn: $y_1 = 1 - 0.5 y_1$, nên $y_1 = \frac{2}{3} = 0.667$. Hình thang: $y_1 = 1 - 0.25 (1 + y_1)$, nên $y_1 = 0.75/1.25 = 0.6$. Nghiệm có $e^{-0.5} = 0.607$, nên các sai số là $0.060$ và $0.0065$.
2. Phép lặp $z \mapsto y_n - 1000 h z$ hội tụ khi và chỉ khi $1000 h < 1$, tức là $h < 10^{-3}$.
3. $G(z) = (I - hA) z - y_n$ là afin. Phương pháp Newton thay $G$ bằng tuyến tính hóa của nó, ở đây chính là $G$, nên $z^{(1)} = (I - hA)^{-1} y_n$ là nghiệm chính xác.
:::

::: answer chk:osm-long-time
1. $(1 + 10^{-4})^{1000} = e^{0.09995} \approx 1.105$, tức là tăng khoảng $10.5$ phần trăm.
2. $R(z) = 1/(1 - z)$ và $\lvert R(-ih) \rvert = 1/\sqrt{1 + h^{2}} < 1$, nên năng lượng giảm.
3. $p_1 = -h$ và $q_1 = 1 - h^{2}$, nên $p_1^{2} + q_1^{2} = 1 - h^{2} + h^{4} \ne 1$ với $0 < h < 1$.
:::

## Bài tập

::: solution exr:osm-by-hand
1. $y_1 = 1 + 0.5 (0 - 1) = 0.5$ và $y_2 = 0.5 + 0.5 (0.5 - 0.5) = 0.5$. Nghiệm có $y(1) = 2/e = 0.7358$, nên sai số là $0.236$.
2. $k_1 = f(0, 1) = -1$, $k_2 = f(0.5, 0.5) = 0$, $k_3 = f(0.5, 1) = -0.5$ và $k_4 = f(1, 0.5) = 0.5$. Vậy $y_1 = 1 + (-1 + 0 - 1 + 0.5)/6 = 0.75$, với sai số $0.0142$, nhỏ hơn sai số của phương pháp Euler khoảng 17 lần, với số lần tính gấp đôi.
:::

::: solution exr:osm-heun-tableau
1. $c = (0, 1)$, $a_{21} = 1$, $b = (\frac{1}{2}, \frac{1}{2})$. Khi đó $\sum b_i = 1$ và $\sum b_i c_i = \frac{1}{2}$. Điều kiện $\sum b_i c_i^{2} = \frac{1}{3}$ không được thỏa, vì tổng bằng $\frac{1}{2}$; ngoài ra $\sum b_i a_{ij} c_j = 0 \ne \frac{1}{6}$.
2. Đặt $k_2(y) = f(t + h, y + h f(t, y))$. Khi đó $\lvert k_2(y) - k_2(z) \rvert \le L (\lvert y - z \rvert + h L \lvert y - z \rvert)$. Vậy $\lvert \Phi(y) - \Phi(z) \rvert \le \frac{1}{2} (L + L + h L^{2}) \lvert y - z \rvert = L (1 + \frac{1}{2} h L) \lvert y - z \rvert$.
:::

::: solution exr:osm-midpoint-lte
1. Một bước cho $y_{n + 1} = (1 + h\lambda + \frac{1}{2} h^{2} \lambda^{2}) \, y_n$, nên $\tau_{n + 1} = (e^{h\lambda} - 1 - h\lambda - \frac{1}{2} h^{2} \lambda^{2}) \, y(t_n) = (\frac{1}{6} h^{3} \lambda^{3} + O(h^{4})) \, y(t_n)$.
2. Bước đi cộng thêm $h \cdot 3 (\frac{1}{2} h)^{2} = \frac{3}{4} h^{3}$, còn nghiệm cộng thêm $h^{3}$, nên $\tau_{n + 1} = \frac{1}{4} h^{3}$.

Cả hai sai số là $O(h^{3})$ chứ không phải $O(h^{4})$, đúng như bậc chính xác bằng 2 đòi hỏi.
:::

::: solution exr:osm-pendulum-system
Với $y_1 = u$ và $y_2 = u'$: $y_1' = y_2$, $y_2' = -\sin y_1$, $y(0) = (1, 0)$. Hằng số Lipschitz là hằng số của câu 2 phần tự kiểm tra trong @sec:osm-ivp. Dọc theo một nghiệm, $E' = y_2 y_2' + \sin y_1 \, y_1' = -y_2 \sin y_1 + y_2 \sin y_1 = 0$.
:::

::: solution exr:osm-two-stage-order
$\sum b_i = 1$ và $\sum b_i c_i = \frac{3}{4} \cdot \frac{2}{3} = \frac{1}{2}$, nên bậc ít nhất là 2. Trong các điều kiện của bậc 3, $\sum b_i c_i^{2} = \frac{3}{4} \cdot \frac{4}{9} = \frac{1}{3}$ được thỏa, nhưng $\sum b_i a_{ij} c_j = b_2 a_{21} c_1 = 0$ thì không. Vậy bậc là 2. Trên $y' = y$, $k_1 = y_n$, $k_2 = (1 + \frac{2}{3} h) y_n$ và $y_{n + 1} = (1 + h + \frac{1}{2} h^{2}) y_n$, thiếu số hạng $\frac{1}{6} h^{3}$ của $e^{h}$.
:::

::: solution exr:osm-two-stage-family
Với $c_2 = a_{21} = \alpha$, các điều kiện là $b_1 + b_2 = 1$ và $b_2 \alpha = \frac{1}{2}$. Vậy $\alpha \ne 0$, $b_2 = 1/(2\alpha)$ và $b_1 = 1 - 1/(2\alpha)$. Với $\alpha = 1$ ta được phương pháp Heun, và với $\alpha = \frac{1}{2}$ ta được phương pháp trung điểm. Không phương pháp nào trong họ có bậc 3, vì $\sum b_i a_{ij} c_j = b_2 a_{21} c_1 = 0$ do $c_1 = 0$.
:::

::: solution exr:osm-taylor-two
1. $f^{[1]} = f_t + f_y f = 1 + 2 y (t + y^{2})$, nên $y_{n + 1} = y_n + h (t_n + y_n^{2}) + \frac{1}{2} h^{2} \big( 1 + 2 y_n (t_n + y_n^{2}) \big)$.
2. Từ $(0, 0)$: $y_1 = 0 + 0 + 0.005 \cdot 1 = 0.005$.
3. $y(0.1) = 0.005 + 5 \cdot 10^{-7} + \dots$, nên sai số địa phương khoảng $5 \cdot 10^{-7}$, nhỏ hơn nhiều so với $h^{3} = 10^{-3}$. Cận có thừa số $y'''(\xi)/6$, và ở đây $y''' = 2 y'^{2} + 2 y y''$ bằng $0$ tại $t = 0$ và nhỏ trên $[0, 0.1]$.
:::

::: solution exr:osm-implicit-newton
1. $z = 1 - 0.1 z^{2}$, nên $0.1 z^{2} + z - 1 = 0$ và $z = (\sqrt{1.4} - 1)/0.2 = 0.9160798$.
2. Với $G(z) = z - 1 + 0.1 z^{2}$ và $G'(z) = 1 + 0.2 z$: $z^{(1)} = 1 - 0.1/1.2 = 0.9166667$, và $G(z^{(1)}) = 6.94 \cdot 10^{-4}$, nên $z^{(2)} = 0.9166667 - 6.94 \cdot 10^{-4}/1.18333 = 0.9160798$. Sai số giảm từ $5.9 \cdot 10^{-4}$ xuống dưới $10^{-7}$, một tốc độ bậc hai. Nghiệm có $y(0.1) = 0.9090909$, nên sai số địa phương của phương pháp, $7.0 \cdot 10^{-3}$, lớn hơn nhiều so với sai số của bước lặp Newton.
3. $\Phi(y) = f(t + h, y + h \Phi(y))$, nên $\lvert \Phi(y) - \Phi(z) \rvert \le L \lvert y - z \rvert + h L \lvert \Phi(y) - \Phi(z) \rvert$, và $\lvert \Phi(y) - \Phi(z) \rvert \le L \lvert y - z \rvert / (1 - hL)$.
:::

::: solution exr:osm-discrete-gronwall
Quy nạp. Với $n = 0$, khẳng định là $a_0 \le a_0$. Nếu nó đúng với $n$, thì với $1 + h_n \Lambda \le e^{h_n \Lambda}$
$$ a_{n + 1} \le e^{h_n \Lambda} e^{\Lambda (t_n - t_0)} \Big( a_0 + \sum_{j < n} \delta_j \Big) + \delta_n \le e^{\Lambda (t_{n + 1} - t_0)} \Big( a_0 + \sum_{j \le n} \delta_j \Big) , $$
vì $e^{\Lambda (t_{n + 1} - t_0)} \ge 1$. Với một bước cố định và $\delta_j = C h^{p + 1}$, tổng bằng $n C h^{p + 1} = (t_n - t_0) C h^{p}$, nên $a_n \le e^{\Lambda (t_n - t_0)} (a_0 + (t_n - t_0) C h^{p})$. Đây vẫn là bậc $h^{p}$. Hằng số kém hơn một chút so với trong @eq:osm-gronwall, vì $(e^{x} - 1)/x \le e^{x}$.
:::

::: solution exr:osm-half-steps
Viết $C = C(t_n)$. Một bước cho $y(t_n + h) - y_h = C h^{p + 1} + O(h^{p + 2})$. Hai nửa bước tạo ra hai sai số địa phương $C (h/2)^{p + 1} + O(h^{p + 2})$. Sai số thứ nhất được mang qua nửa bước thứ hai, việc này thay đổi nó theo một thừa số $1 + O(h)$, và $C(t_n + h/2) = C + O(h)$. Vậy $y(t_n + h) - w = 2 C (h/2)^{p + 1} + O(h^{p + 2})$. Trừ hai đẳng thức: $w - y_h = C h^{p + 1} (1 - 2^{-p}) + O(h^{p + 2})$. Do đó $y(t_n + h) - w = 2^{-p} C h^{p + 1} + O(h^{p + 2}) = (w - y_h)/(2^{p} - 1) + O(h^{p + 2})$, đó chính là @eq:osm-half-steps, và điều này cũng cho thấy $w + (w - y_h)/(2^{p} - 1)$ có sai số địa phương $O(h^{p + 2})$.
:::

::: solution exr:osm-arenstorf-work
Một lần chạy gói trên một máy chủ Linux cho các số sau.

1. RK4 với $20{,}000$ bước ($80{,}000$ lần tính) chỉ khép quỹ đạo đến $0.46$, và với $40{,}000$ bước ($160{,}000$ lần tính) đến $0.023$. Tỉ số $20$ gần với $2^{4} = 16$. Để có $10^{-6}$, sai số phải giảm thêm $23{,}000 \approx 12.3^{4}$ lần, nên cần khoảng $490{,}000$ bước, tức $2 \cdot 10^{6}$ lần tính.
2. `DoPri` với $\mathrm{tol} = 10^{-8}$ cần $2{,}113$ lần tính cho sai số $1.5 \cdot 10^{-4}$; với $10^{-10}$, cần $4{,}771$ lần tính cho $3.3 \cdot 10^{-6}$; với $10^{-11}$, cần $7{,}561$ lần tính cho $3.6 \cdot 10^{-7}$.
3. Để có sáu chữ số, cặp thích nghi cần khoảng $7{,}600$ lần tính, còn RK4 với bước cố định cần khoảng $2 \cdot 10^{6}$, nhiều hơn khoảng 260 lần. Bước cố định phải đủ nhỏ cho các lần đi qua gần Mặt Trăng ở mọi nơi. Cũng lưu ý rằng ở đây sai số toàn cục gấp khoảng 30,000 lần dung sai, như @pit:osm-tolerance đã cảnh báo: quỹ đạo nhạy với những thay đổi nhỏ ở gần Mặt Trăng.
:::

::: hint exr:osm-order-three
Bốn điều kiện của bậc 3 với $c = (0, \frac{1}{2}, 1)$ cho $b = (\frac{1}{6}, \frac{2}{3}, \frac{1}{6})$ từ ba điều kiện về $\sum b_i c_i^{k}$, sau đó $b_3 a_{32} c_2 = \frac{1}{6}$ cho $a_{32} = 2$, và $c_3 = a_{31} + a_{32}$ cho $a_{31} = -1$. Phương pháp là duy nhất. Với $f$ không phụ thuộc vào $y$, các trọng số $\frac{1}{6}, \frac{2}{3}, \frac{1}{6}$ tại $0, \frac{1}{2}, 1$ chính là công thức Simpson.
:::

::: hint exr:osm-stage-barrier
Trên $y' = y$, chứng minh bằng quy nạp theo $i$ rằng $k_i = P_i(h) y_n$ với một đa thức $P_i$ có bậc không quá $i - 1$. Khi đó $y_{n + 1} = P(h) y_n$ với $\deg P \le s$, và $e^{h} - P(h)$ có một số hạng $h^{s + 1}/(s + 1)!$ mà $P$ không thể triệt tiêu. Với bậc $s$, đa thức phải khớp với $e^{h}$ đến $h^{s}$.
:::

::: hint exr:osm-trapezoid-energy
Viết bước đi dưới dạng $y_{n + 1} - y_n = \frac{1}{2} h A (y_n + y_{n + 1})$, và nhân bên trái với $(y_n + y_{n + 1})^{\mathsf T}$ (trong câu 2, với $(y_n + y_{n + 1})^{\mathsf T} S$). Với câu 3, dùng $\lvert R(-ih) \rvert$ từ @sec:osm-long-time.
:::

::: hint exr:osm-step-formula
Giải $C h_{\mathrm{new}}^{q + 1} = 1$ với $C = \mathrm{err}/h^{q + 1}$. Theo mô hình chính xác, $\mathrm{err}$ tiếp theo là $0.9^{q + 1}$, bằng $0.59$ khi $q = 4$. Với $\mathrm{err}/h \approx C h^{q}$, số mũ trở thành $1/q$.
:::

::: hint exr:osm-rooted-trees
Trọng số của một cây là một tổng trên mọi cách gán nhãn các đỉnh của nó. Gốc mang $b_i$, và mỗi cạnh từ một đỉnh $j$ lên một đỉnh $k$ mang $a_{jk}$. Lấy tổng theo nhãn của một lá cho một thừa số $c_j$. Xem [@butcher1963] và [@hairer1993, Section II.2]. Có 9 cây có 5 đỉnh.
:::

::: hint exr:osm-dormand-prince
Dùng phân số trong một hệ đại số máy tính hoặc trong Python. Bài báo [@dormand1980] liệt kê các điều kiện phụ của bậc 5 mà $b$ thỏa, và giải thích vì sao các hệ số cực tiểu hóa sai số của phương pháp bậc 5.
:::

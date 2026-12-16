---
title: "Lời giải"
source: content/C1-numerical-analysis/01-floating-point/solutions.md
source_hash: "dd960ce7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:flp-numbers
1. Các số chuẩn $(1.d_1)_2 \cdot 2^{e}$ là $1/2, 3/4$ với $e = -1$, rồi đến $1, 3/2$ và $2, 3$. Số dưới chuẩn dương duy nhất là $(0.1)_2 \cdot 2^{-1} = 1/4$.
2. $\operatorname{ulp}(3) = 2^{1 - 52} = 2^{-51} \approx 4.4 \cdot 10^{-16}$. Vì $2^{9} \le 1000 < 2^{10}$, nên $\operatorname{ulp}(1000) = 2^{-43} \approx 1.1 \cdot 10^{-13}$. Số $2^{-1030}$ nằm dưới $2^{-1022}$, nên khoảng cách của nó là $2^{-1074}$.
3. $2^{24} + 1 = 16777217$. Mọi số nguyên đến $2^{24}$ có không quá 24 chữ số nhị phân, còn $2^{24} + 1$ cần 25.
:::

::: answer chk:flp-rounding
1. Trong $[2, 4)$ khoảng cách là $1/2$, nên $2.6$ được làm tròn thành $2.5$. Trong $[4, 8)$ khoảng cách là $1$, và $4.5$ cách đều $4 = (1.00)_2 \cdot 2^2$ và $5 = (1.01)_2 \cdot 2^2$. Chữ số cuối của $4$ là chẵn, nên $4.5$ được làm tròn thành $4$.
2. $1 + 3u$ nằm chính giữa $1 + 2u$ và $1 + 4u$, nên đây là trường hợp cách đều. Số nguyên $M$ là $2^{52} + 1$ với số thứ nhất và $2^{52} + 2$ với số thứ hai, nên $\operatorname{fl}(1 + 3u) = 1 + 4u = 1 + 2^{-51}$.
3. Không, $7 > 2 \cdot 3$. Nhưng $7 - 3 = 4$ thuộc mọi hệ nhị phân, nên kết quả vẫn chính xác: bổ đề là điều kiện đủ, không phải điều kiện cần.
:::

::: answer chk:flp-sums
1. $\gamma_{999999} = 999999 u / (1 - 999999 u) \approx 1.1 \cdot 10^{-10}$.
2. Các số hạng nhỏ trước: tổng của chúng giữ chính xác trong một thời gian dài, và theo @eq:flp-sum-partial các tổng riêng nhỏ cho sai số nhỏ. Nếu $1$ đứng đầu, $1 + 2^{-60}$ bị làm tròn thành $1$ mỗi lần.
3. Bước 1: $y = 1$, $t = 1$, $c = 0$, $s = 1$. Bước 2: $y = u$, $t = \operatorname{fl}(1 + u) = 1$, $c = (1 - 1) - u = -u$, $s = 1$. Bước 3: $y = u - (-u) = 2u$, $t = 1 + 2u$, $c = 2u - 2u = 0$, $s = 1 + 2u$, đúng bằng tổng chính xác.
:::

::: answer chk:flp-cancellation
1. $\sqrt{x^2 + 1} - x = 1/(\sqrt{x^2 + 1} + x)$.
2. $\cos 10^{-4} \approx 1 - 5 \cdot 10^{-9}$, nên thừa số khoảng $4 \cdot 10^{8}$: khoảng 8 trong 16 chữ số bị mất, như trong @fig:flp-cancellation.
3. Với $b > 0$. Khi đó $\sqrt{b^2 - 4ac} \approx b$, và $-b + \sqrt{b^2 - 4ac}$ trừ hai số gần bằng nhau.
:::

::: answer chk:flp-conditioning
1. Với $1/x$, $\kappa = \lvert x \cdot (-1/x^2) \cdot x \rvert = 1$. Với $\sin$, $\kappa = \lvert x \cos x / \sin x \rvert$. Tại $\operatorname{fl}(\pi)$ giá trị sin khoảng $1.22 \cdot 10^{-16}$, nên $\kappa \approx 2.6 \cdot 10^{16}$, và không thể mong đợi chữ số đúng nào của $\sin \pi = 0$.
2. Với $x$ gần 1, nơi $\lvert x/(x - 1) \rvert$ lớn.
3. $\Delta r \approx 2^{-23} \cdot 20^{19} / 19! \approx 5.1$. Nghiệm thật dịch đến $20.847$: một độ dịch $5$ nằm xa ngoài miền mà ước lượng bậc nhất còn đúng.
:::

::: answer chk:flp-stability
1. $\operatorname{fl}(xy) = xy(1 + \delta) = \bigl( x(1 + \delta) \bigr) y$, nên chỉ một thay đổi tương đối $\lvert \delta \rvert \le u$ của $x$ là đủ làm kết quả chính xác.
2. Cả hai sai số đều là $0$. Theo @lem:flp-sterbenz, hiệu $2^{-52}$ được tính chính xác, nên không cần thay đổi dữ liệu.
3. Theo @prop:flp-recurrence-unstable, nó không quá $\frac{1}{31} \cdot 10!/30! \approx 4.4 \cdot 10^{-28}$, nhỏ hơn rất nhiều so với các sai số làm tròn của các bước cuối.
:::

::: answer chk:flp-horner
1. $q_3 = 1$, $q_2 = -2$, $q_1 = (-2)(-2) - 2 = 2$, $q_0 = (-2)(2) + 5 = 1$. Vậy $p(-2) = 1$ và $p(x) = (x + 2)(x^2 - 2x + 2) + 1$.
2. Hai lần trong mỗi bước của $n$ bước, nên là $2n$: một tích và một tổng.
3. Mọi số hạng đều dương tại $x = 1$, nên $\operatorname{cond}(p, 1) = 3/3 = 1$. Một tổng các số hạng dương không bị triệt tiêu.
:::

## Bài tập

::: solution exr:flp-single
1. $\varepsilon_{\mathrm{mach}} = 2^{-23} \approx 1.19 \cdot 10^{-7}$ và $u = 2^{-24} \approx 5.96 \cdot 10^{-8}$. Số lớn nhất là $(2 - 2^{-23}) \cdot 2^{127} \approx 3.40 \cdot 10^{38}$, số chuẩn nhỏ nhất là $2^{-126} \approx 1.18 \cdot 10^{-38}$, và số dưới chuẩn nhỏ nhất là $2^{-126 - 23} = 2^{-149} \approx 1.40 \cdot 10^{-45}$.
2. Một bit cho dấu, 23 bit cho $d_1, \dots, d_{23}$, và 8 bit cho 254 số mũ cùng hai mẫu đặc biệt: tổng cộng 32 bit.
3. Khoảng $-\log_{10} u \approx 7.2$ chữ số thập phân.
:::

::: solution exr:flp-count
1. Có 16 số chuẩn dương và 3 số dưới chuẩn dương. Kể cả các số âm và $0$, có $2 \cdot 19 + 1 = 39$ số.
2. Một số chuẩn có $\beta - 1$ cách chọn $d_0$, $\beta$ cách chọn mỗi chữ số khác và $e_{\max} - e_{\min} + 1$ số mũ. Một số dưới chuẩn có $\beta^{p - 1} - 1$ cách chọn các chữ số $d_1, \dots, d_{p - 1}$ không đồng thời bằng không.
3. Độ chính xác kép có $2046 \cdot 2^{52}$ số chuẩn dương và $2^{52} - 1$ số dưới chuẩn dương, nên có $2(2047 \cdot 2^{52} - 1) + 1 = 2^{64} - 2^{53} - 1$ số. Phần chênh lệch là $2^{53}$ mẫu của các vô cực và NaN, cùng số không thứ hai $-0$.
:::

::: solution exr:flp-tenth
1. $0.1 = (0.0\,0011\,0011\,0011\ldots)_2$, và khối $0011$ lặp lại. Vậy $0.1 = (1.1001\,1001\,1001\ldots)_2 \cdot 2^{-4}$, với khối $1001$ sau dấu chấm.
2. Ta giữ 13 khối sau dấu chấm. Các chữ số theo sau, $1001\ldots$, lớn hơn nửa đơn vị ở vị trí cuối, nên khối cuối được làm tròn lên thành $1010$. Trong hệ thập lục phân, đó là `0x1.999999999999ap-4`.
3. Nó lớn hơn, vì ta đã làm tròn lên. Sai số tương đối $5.55 \cdot 10^{-17}$ khoảng $u/2$.
:::

::: solution exr:flp-exact
1. Chính xác: $3/2$, và $0.75 - 0.5$ theo @lem:flp-sterbenz. Không chính xác: $2^{60} + 1$ (khoảng cách tại $2^{60}$ là $2^{8}$), $1/3$ (khai triển nhị phân vô hạn), và $2^{-1075}$, một trường hợp cách đều được làm tròn thành $0$.
2. $x - y = k \cdot 2^{-1074}$ với một số nguyên $k \ne 0$, nên $\lvert x - y \rvert \ge 2^{-1074}$, và phép làm tròn giữ cận này, vì $2^{-1074}$ thuộc định dạng.
3. $x = 1.5 \cdot 2^{-1022}$ và $y = 2^{-1022}$ là số chuẩn, còn $x - y = 2^{-1023}$ là số dưới chuẩn. Khi bị đưa về $0$, nó cho $\operatorname{fl}(x - y) = 0$ với $x \ne y$.
:::

::: solution exr:flp-delta-sharp
Cho $x > 0$ và $\beta^{e} \le x < \beta^{e + 1}$, nên $\lvert \operatorname{fl}(x) - x \rvert \le \frac{1}{2} \beta^{e - p + 1} = u \beta^{e}$. Nếu $x \ge \beta^{e} (1 + u)$, thì $\lvert \delta \rvert \le u \beta^{e} / x \le u/(1 + u)$. Nếu $\beta^{e} \le x < \beta^{e}(1 + u)$, thì $x$ nằm trên $\beta^{e}$ chưa đến nửa khoảng cách, nên $\operatorname{fl}(x) = \beta^{e}$ và $\lvert \delta \rvert = 1 - \beta^{e}/x < 1 - 1/(1 + u) = u/(1 + u)$. Với $x = 1 + u$, trường hợp cách đều được làm tròn thành $1$, và $\lvert \delta \rvert = u/(1 + u)$ chính xác.
:::

::: solution exr:flp-product
1. Quy nạp theo $n$. Mọi thứ tự của $n - 1$ phép nhân đều tạo tích từ hai tích riêng, mỗi tích riêng có ít thừa số hơn. Một tích riêng của $m$ số mang không quá $m - 1$ thừa số $1 + \delta$, và phép nhân cuối thêm một thừa số nữa. Vậy cả tích mang $n - 1$ thừa số, và @lem:nla-gamma cho $\lvert \theta \rvert \le \gamma_{n - 1}$.
2. Viết mỗi phép toán ở dạng @eq:flp-model, kể cả phép chia: $\operatorname{fl}(a/b) = (a/b)(1 + \delta)$. Giá trị tính được là $\hat{z} = z(1 + \delta_1)(1 + \delta_2)(1 + \delta_3)$ với hai tích và thương, nên $\hat{z} = z(1 + \theta)$ với $\lvert \theta \rvert \le \gamma_3$.
3. Các sai số tương đối của các thừa số cộng lại với nhau đến bậc nhất, còn một tổng cộng các sai số tuyệt đối và có thể nhỏ hơn nhiều so với các số hạng của nó.
:::

::: solution exr:flp-sterbenz-fails
1. $x = 7$ và $y = 5/4$: $x - y = 23/4 = (101.11)_2$ cần năm chữ số, nên nó không thuộc hệ. Ở đây $x > 2y$.
2. $x = 7$ và $y = 5/2$: $2y = 5 < 7 \le 7.5 = 3y$, và $x - y = 9/2 = (100.1)_2$ cần bốn chữ số.
3. Chứng minh chỉ dùng việc $x$ và $y$ là các bội nguyên của $\beta^{e - p + 1}$ và $0 \le M_x - M_y \le M_y < \beta^{p}$. Cả hai điều đều đúng với mọi cơ số. Trong cơ số 10 với $p = 3$, lấy $x = 100$ và $y = 0.123$: $x - y = 99.877$ cần năm chữ số.
:::

::: solution exr:flp-rewrite
1. $\dfrac{1}{x + 1} - \dfrac{1}{x} = \dfrac{-1}{x(x + 1)}$.
2. $\sqrt{x^2 + 1} - 1 = \dfrac{x^2}{\sqrt{x^2 + 1} + 1}$.
3. $\sin(a + x) - \sin a = 2 \cos\bigl(a + \tfrac{x}{2}\bigr) \sin \tfrac{x}{2}$.

Các công thức mới không trừ các số gần bằng nhau. Tại $x = 10^{8}$, dạng thứ nhất của mục 1 cho $-1.0000000003187713 \cdot 10^{-16}$, sai ở chữ số thứ tám, còn dạng thứ hai cho $-9.999999900000002 \cdot 10^{-17}$, là giá trị đúng đã làm tròn.
:::

::: solution exr:flp-condition-examples
1. $\kappa = \lvert x \cdot (1/x) / \log x \rvert = 1/\lvert \log x \rvert$, lớn khi $x$ gần $1$, nơi $\log x$ gần $0$.
2. $\kappa = \lvert x \cdot n x^{n - 1} / x^{n} \rvert = n$, vì $(1 + \varepsilon)^{n} \approx 1 + n\varepsilon$.
3. Với $\lvert \Delta x_i \rvert \le \varepsilon \lvert x_i \rvert$ ta có $\lvert \sum_i \Delta x_i \rvert \le \varepsilon \sum_i \lvert x_i \rvert$, với dấu bằng khi $\Delta x_i = \varepsilon \lvert x_i \rvert \operatorname{sign}(s)$. Vậy $\kappa = \sum_i \lvert x_i \rvert / \lvert s \rvert$. Hàm số là tuyến tính, nên @thm:flp-forward-backward đúng với $C = 0$, và sai số ngược $\gamma_{n - 1}$ của @ex:flp-backward-sum cho @eq:flp-sum-forward chia cho $\lvert s \rvert$.
:::

::: solution exr:flp-backward-subtraction
1. $\operatorname{fl}(x - y) = (x - y)(1 + \delta) = x(1 + \delta) - y(1 + \delta)$ với $\lvert \delta \rvert \le u$. Mỗi dữ liệu thay đổi một lượng tương đối $\lvert \delta \rvert \le u$.
2. Ta cần $\hat{x} - y = (x - y)(1 + \delta)$, nên $\hat{x} = x + \delta(x - y)$, một thay đổi tương đối $\lvert \delta \rvert \lvert x - y \rvert / \lvert x \rvert$. Với $x = 2^{-60}$ và $y = 1$, kết quả $\operatorname{fl}(2^{-60} - 1) = -1$ có $\delta = 2^{-60}/(1 - 2^{-60})$, và thay đổi tương đối của $x$ khoảng $2^{-60} / 2^{-60} = 1$, lớn hơn $u$ rất nhiều.
3. Sai số ngược phụ thuộc vào việc dữ liệu nào được phép thay đổi, nên một khẳng định về tính ổn định ngược phải nói rõ dữ liệu nào.
:::

::: solution exr:flp-float32-sum
1. Tổng đệ quy có sai số tương đối gần $0.66$, vì lý do ở phần 2. Tổng theo cặp và tổng có bù có sai số gần $u = 2^{-24}$ hoặc nhỏ hơn.
2. Khi tổng đang chạy đạt $2^{24}$, khoảng cách là $2$ và một nửa của nó là $1$. Một số hạng dưới $1$ bị làm tròn mất, nên tổng dừng ở $2^{24} = 16777216$, trong khi tổng đúng gần $5 \cdot 10^{7}$.
3. Cận đệ quy $(n - 1)u \approx 6$ vô dụng ở đây. Sai số theo cặp dưới $\gamma_{31} \approx 1.8 \cdot 10^{-6}$, và sai số có bù nằm trong phạm vi $2u$.
:::

::: hint exr:flp-dekker
Với phần 1, $s \le s + y \le 2s$, và phép làm tròn giữ thứ tự cũng như các số $s$ và $2s$. Với phần 2, $t - s$ chính xác, nên $(t - s) - y = t - (s + y)$ là số đối của sai số làm tròn của $\operatorname{fl}(s + y)$, thuộc $F$ theo @lem:flp-two-sum. Khi đó phép trừ ở dòng 5 làm tròn một phần tử của $F$, và điều này không thay đổi gì.
:::

::: hint exr:flp-running-bound
Giữ $\lvert t_i \rvert \le \lvert x \rvert \lvert \hat{q}_{i + 1} \rvert / (1 - u)$ từ $t_i (1 + \epsilon_i) = x \hat{q}_{i + 1}$, và chặn $\lvert \hat{q}_i \rvert \le \lvert \hat{q}_i \rvert / (1 - u)$. Với ví dụ, $\hat{q}_2 = 1$, $\hat{q}_1 = -1 + 2^{-27}$ và $\hat{q}_0 = 0$, nên cận khoảng $3u \approx 3.3 \cdot 10^{-16}$, và sai số đúng $2^{-54} \approx 5.6 \cdot 10^{-17}$ nằm dưới nó.
:::

::: hint exr:flp-root-condition
Với phần 1, $p$ đổi dấu tại $r$ vì $p'(r) \ne 0$. Chọn $\rho > 0$ với $p(r - \rho) p(r + \rho) < 0$ và $p' \ne 0$ trên $[r - \rho, r + \rho]$. Với $\lvert t \rvert$ nhỏ, điều tương tự đúng với $p_t$, và định lý giá trị trung gian cùng tính đơn điệu cho đúng một nghiệm. Khi đó $0 = p_t(r(t)) - p(r) = p'(\xi)(r(t) - r) + t\, r(t)^{k}$ theo định lý giá trị trung bình; chia cho $t$ và cho $t \to 0$. Với phần 3, gần một nghiệm kép $p(x) \approx \frac{1}{2} p''(r)(x - r)^2$.
:::

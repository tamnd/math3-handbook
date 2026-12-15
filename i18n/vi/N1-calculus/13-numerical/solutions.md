---
title: Lời giải
source: content/N1-calculus/13-numerical/solutions.md
source_hash: "7ac5a051"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:num-floating
1. $10^6$ nằm trong $[2^{19}, 2^{20})$, nên khoảng cách là $2^{19 - 52} = 2^{-33} \approx 1.16 \cdot 10^{-10}$. $10^{-3}$ nằm trong $[2^{-10}, 2^{-9})$, vì $2^{-10} \approx 9.77 \cdot 10^{-4}$, nên khoảng cách là $2^{-62} \approx 2.17 \cdot 10^{-19}$.
2. Có: $1 + 2^{-52} = (2^{52} + 1) \cdot 2^{-52}$. Số $1 + 3 \cdot 2^{-54} = 1 + 0.75 \cdot 2^{-52}$ nằm giữa hai số kề nhau $1$ và $1 + 2^{-52}$, gần số thứ hai hơn, nên $\operatorname{fl}(1 + 3 \cdot 2^{-54}) = 1 + 2^{-52}$.
3. $2u/h = 2 \cdot 1.11 \cdot 10^{-16}/10^{-12} \approx 2.2 \cdot 10^{-4}$, gần với giá trị quan sát được $2.7 \cdot 10^{-4}$.
:::

::: answer chk:num-bisection
1. Ta cần $1/2^{n+1} < 10^{-9}$, tức là $2^{n+1} > 10^9$. Vì $2^{29} \approx 5.4 \cdot 10^8$ và $2^{30} \approx 1.07 \cdot 10^9$, đáp số là $n = 29$.
2. $\lvert e_1 \rvert \le 10 \cdot 10^{-4} = 10^{-3}$, $\lvert e_2 \rvert \le 10^{-5}$ và $\lvert e_3 \rvert \le 10^{-9}$.
3. $e_{n+1}/e_n = 3^{-(2n + 1)} \to 0$, nên sự hội tụ là tuyến tính với mọi tỉ số $C > 0$. Nó không phải là bậc hai: $e_{n+1}/e_n^2 = 3^{n^2 - 2n - 1} \to \infty$.
:::

::: answer chk:num-fixed-point
1. $\cos$ giảm trên $[0, 1]$, và $\cos 1 \approx 0.540$, nên nó ánh xạ $[0, 1]$ vào $[0.540, 1]$. Đạo hàm của nó thỏa mãn $\lvert -\sin x \rvert \le \sin 1 \approx 0.842$, nên @prop:num-derivative-contraction cho $L = 0.85$.
2. Ta cần $0.9^n/0.1 \le 10^{-6}$, tức là $n \ge 7/\log_{10}(1/0.9) \approx 152.98$, nên $n = 153$.
3. $x^2 = x$ cho $0$ và $1$. Vì $g'(0) = 0$, điểm 0 hút; vì $g'(1) = 2$, điểm 1 đẩy.
:::

::: answer chk:num-newton
1. $x_{n+1} = x_n - (x_n^2 - 5)/(2 x_n) = (x_n + 5/x_n)/2$. Vậy $x_1 = \tfrac94$ và $x_2 = \tfrac{161}{72}$.
2. $K \lvert e_3 \rvert \le (K \lvert e_0 \rvert)^8 = 0.2^8$, nên $\lvert e_3 \rvert \le 0.2^8/2 \approx 1.3 \cdot 10^{-6}$.
3. $x_1 = 1 - 2/2 = 0$, và $f'(0) = 0$, nên bước tiếp theo không xác định. Không có nghiệm thực nào để tìm.
:::

::: answer chk:num-quadrature
1. Với $h = 1$, $T_2 = 0/2 + 1 + 8/2 = 5$ và $S_2 = \tfrac13 (0 + 4 + 8) = 4$. Công thức Simpson cho giá trị đúng, vì nó đúng với các đa thức bậc ba.
2. Ta cần $h^2 \cdot 2/12 \le 10^{-4}$, tức là $n \ge \sqrt{1/(6 \cdot 10^{-4})} \approx 40.8$, nên $n = 41$.
3. Không. $\sin'' = -\sin \le 0$ trên $[0, \pi]$, nên mỗi $\int w f''$ trong @lem:num-trapezoid-panel không nhỏ hơn 0, và $T_n(f) \le \int_0^\pi \sin$.
:::

::: answer chk:num-richardson
1. $(4 \cdot \tfrac{17}{24} - \tfrac34)/3 = \tfrac{25}{36} = S_2$.
2. Với $p = 1$, @eq:num-richardson cho $2 A(h/2) - A(h)$.
3. $h = \tfrac12$, nên $T_2 - h^2/16 = \tfrac{17}{24} - \tfrac1{64} = \tfrac{133}{192} \approx 0.692708$, với sai số $-4.4 \cdot 10^{-4}$, so với $1.5 \cdot 10^{-2}$ của $T_2$.
:::

## Bài tập

::: solution exr:num-float-facts
1. $[1024, 2048) = [2^{10}, 2^{11})$, nên khoảng cách là $2^{10 - 52} = 2^{-42} \approx 2.3 \cdot 10^{-13}$.
2. $0.375 = 3 \cdot 2^{-3}$ là một số dấu phẩy động, với $m = 3 \cdot 2^{51}$ và $e = -54$. Số $0.2$ thì không, vì khai triển nhị phân của nó không dừng. $10^{20} = 5^{20} \cdot 2^{20}$, và $5^{20} \approx 9.5 \cdot 10^{13}$ nằm giữa $2^{46}$ và $2^{47}$, nên $m = 5^{20} \cdot 2^6$ và $e = 14$ thỏa mãn: nó là một số dấu phẩy động. $2^{-1050}$ thì không, vì số dương nhỏ nhất của định nghĩa là $2^{-1022}$; định dạng lưu nó như một trong các số nhỏ hơn có ít chữ số hơn.
:::

::: solution exr:num-contraction-check
1. $g'(x) = \tfrac12 - 1/x^2$ nằm trong $[-\tfrac12, \tfrac14]$ trên $I$. Giá trị nhỏ nhất của $g$ là $g(\sqrt 2) = \sqrt 2$ và giá trị lớn nhất là $g(1) = g(2) = \tfrac32$, nên $g(I) \subseteq I$. Đây là một ánh xạ co với $L = \tfrac12$; điểm bất động là $\sqrt 2$. Đây là phép lặp Heron.
2. $g$ ánh xạ $I$ vào $[0, \tfrac19]$, và $\lvert g' \rvert = 2x \le \tfrac23$. Đây là một ánh xạ co với $L = \tfrac23$ và điểm bất động 0.
3. $g$ giảm, với $g(\tfrac32) = \tfrac53$ và $g(2) = \tfrac32$, nên $g(I) \subseteq I$, và $\lvert g'(x) \rvert = 1/x^2 \le \tfrac49$. Đây là một ánh xạ co với $L = \tfrac49$; điểm bất động là $(1 + \sqrt 5)/2 \approx 1.618$.
4. Không phải ánh xạ co. $g$ ánh xạ $I$ vào $[-\tfrac38, \tfrac38]$, nhưng với $y = 0$ và $x = 1/n$, $\lvert g(x) - g(0) \rvert / \lvert x \rvert = 1 - 1/n^2$, lớn hơn mọi $L < 1$ khi $n$ lớn.
:::

::: solution exr:num-trapezoid-hand
1. $T_2 = \tfrac{31}{40} = 0.775$, $T_4 = \tfrac{5323}{6800} \approx 0.782794$ và $S_4 = \tfrac{8011}{10200} \approx 0.785392$.
2. Các sai số là $-1.04 \cdot 10^{-2}$, $-2.60 \cdot 10^{-3}$ và $-6.0 \cdot 10^{-6}$. Các chặn là $h^2/6 = \tfrac1{24} \approx 4.2 \cdot 10^{-2}$ cho $T_2$, $\tfrac1{96} \approx 1.0 \cdot 10^{-2}$ cho $T_4$, và $24 h^4/180 \approx 5.2 \cdot 10^{-4}$ cho $S_4$.
:::

::: solution exr:num-panels
Với $1/x$ trên $[1, 3]$, $M_2 = 2$ và $M_4 = 24$. Chặn của công thức hình thang là $2 h^2 \cdot 2/12 = h^2/3$, và $h^2/3 \le 10^{-8}$ với $h = 2/n$ đòi hỏi $n^2 \ge 4/(3 \cdot 10^{-8})$, tức là $n \ge 11548$. Chặn của công thức Simpson là $2 h^4 \cdot 24/180 = 4h^4/15$, đòi hỏi $h \le 0.013916$, tức là $n \ge 144$.
:::

::: solution exr:num-heron-newton
1. $f'(x) = -1/x^2$, nên $x - (1/x - a)/(-1/x^2) = x + x - a x^2 = x(2 - ax)$.
2. $1 - a x (2 - a x) = 1 - 2ax + a^2 x^2 = (1 - ax)^2$. Vậy $r_n = 1 - a x_n$ thỏa mãn $r_n = r_0^{2^n}$, dần tới 0 khi và chỉ khi $\lvert r_0 \rvert < 1$, tức là $0 < x_0 < 2/a$. Vì $e_n = -r_n/a$, ta có $e_{n+1} = -a e_n^2$.
:::

::: solution exr:num-exactness
1. Phép thế $t \mapsto t - c$ giữ nguyên bậc, nên lấy $c = 0$. Với $1$: $\int_{-h}^h 1 = 2h = \tfrac{h}{3}(1 + 4 + 1)$. Với $t$: cả hai vế bằng 0. Với $t^2$: $\int_{-h}^h t^2 = \tfrac{2h^3}{3} = \tfrac{h}{3}(h^2 + 0 + h^2)$. Cả hai vế đều tuyến tính theo hàm, nên công thức đúng với mọi $q = \alpha + \beta t + \gamma t^2$.
2. Với $t^3$ cả hai vế bằng 0, vì $t^3$ là hàm lẻ. Với $t^4$ vế trái là $\tfrac{2h^5}{5}$ và vế phải là $\tfrac{2h^5}{3}$.
:::

::: solution exr:num-cube-root
1. $x - (x^3 - 2)/(3x^2) = (2x^3 + 2)/(3x^2) = \tfrac13 (2x + 2/x^2)$.
2. $x_1 = \tfrac43$, $x_2 = \tfrac{91}{72}$, $x_3 = \tfrac{1126819}{894348}$, với các sai số $7.3 \cdot 10^{-2}$, $4.0 \cdot 10^{-3}$ và $1.2 \cdot 10^{-5}$. Bước lặp tiếp theo có sai số $1.2 \cdot 10^{-10}$.
3. Trên $(0, \infty)$, $f'(x) = 3x^2 > 0$ và $f''(x) = 6x > 0$. Với $x_0 \ge \sqrt[3]{2}$, @prop:num-newton-convex trên $[\sqrt[3]{2}, x_0]$ cho sự hội tụ. Với $0 < x_0 < \sqrt[3]{2}$, bất đẳng thức giữa trung bình cộng và trung bình nhân cho $x_1 = \tfrac13 (x_0 + x_0 + 2/x_0^2) \ge \sqrt[3]{x_0 \cdot x_0 \cdot 2/x_0^2} = \sqrt[3]{2}$, và trường hợp thứ nhất áp dụng từ $x_1$ trở đi.
:::

::: solution exr:num-richardson-difference
1. Định lý Taylor với phần dư cấp 5 cho $f(x \pm h) = f \pm h f' + \tfrac{h^2}{2} f'' \pm \tfrac{h^3}{6} f''' + \tfrac{h^4}{24} f^{(4)} \pm \tfrac{h^5}{120} f^{(5)}(\xi_\pm)$, với các đạo hàm lấy tại $x$. Trong hiệu, các số hạng chẵn triệt tiêu, và $D(h) = f'(x) + \tfrac{h^2}{6} f'''(x) + \tfrac{h^4}{240} (f^{(5)}(\xi_+) + f^{(5)}(\xi_-))$.
2. $D(0.1) = -1.0101010$, $D(0.05) = -1.0025063$, và $(4 D(0.05) - D(0.1))/3 = -0.9999747$. Các sai số là $1.0 \cdot 10^{-2}$, $2.5 \cdot 10^{-3}$ và $2.5 \cdot 10^{-5}$.
:::

::: solution exr:num-compute
1. Các bước lặp là $2.1$, $2.094568121104185$, $2.094551481698199$, $2.0945514815423265$, và bước thứ năm không thay đổi gì: bốn bước cho mọi chữ số. Phương pháp chia đôi trên $[2, 3]$ cần 51 bước cho tới khi hai đầu mút là hai số kề nhau.
2. $T_n$ có sai số $-1/(6n^2)$ tới nhiều chữ số, nên nó cần khoảng 41000 đoạn con. $S_n$ cần $n = 28$, với sai số $-8.2 \cdot 10^{-11}$. Sai số của nó giảm 64 lần mỗi khi $n$ tăng gấp đôi, vì $f'''(0) = f'''(1) = 0$ làm cho số hạng $h^4$ trong sai số của công thức hình thang bằng 0. Phương pháp Romberg đạt mục tiêu ở dòng 5, từ 33 giá trị của $f$; phần tử $R(5, 3)$ có sai số $2.4 \cdot 10^{-13}$.
:::

::: solution exr:num-simpson-sharp
Với $h = 1$, $S_2 = \tfrac13 (1 + 0 + 1) = \tfrac23$ và $\int_{-1}^1 x^4\,dx = \tfrac25$, nên sai số là $\tfrac4{15}$. Chặn là $(b - a) h^4 M_4/180 = 2 \cdot 24/180 = \tfrac4{15}$.
:::

::: hint exr:num-double-root
Với phần 1, tính $N(x) = x - f(x)/f'(x)$ với $f' = (x - p)(2q + (x - p) q')$, và tìm $(N(x) - p)/(x - p)$. Với phần 2, làm tương tự với thừa số 2. Với phần 3, $f$ không đổi dấu gần $p$, và $\lvert f(x) \rvert \le \eta$ đúng với mọi $x$ thỏa mãn $(x - p)^2 \lvert q(x) \rvert \le \eta$, một khoảng có nửa độ dài khoảng $\sqrt{\eta/\lvert q(p) \rvert}$.
:::

::: hint exr:num-midpoint
Trên một đoạn con $[c, d]$ có trung điểm $\bar t$, dùng trọng số $v(t) = (t - c)^2/2$ trên $[c, \bar t]$ và $(t - d)^2/2$ trên $[\bar t, d]$, và lấy tích phân từng phần hai lần như trong @lem:num-trapezoid-panel. Với phần 3, viết cả hai vế theo các giá trị tại các nút và tại các trung điểm.
:::

::: hint exr:num-secant
Với phần 2, viết bước lặp dưới dạng $x_{n+1} - p = (x_n - p)(x_{n-1} - p) \cdot \dfrac{f[x_{n-1}, x_n, p]}{f[x_{n-1}, x_n]}$ với các tỉ sai phân $f[x, y] = (f(y) - f(x))/(y - x)$ và $f[x, y, z] = (f[y, z] - f[x, y])/(z - x)$, và dùng @thm:mean-value hai lần. Với phần 3, thử $d_n = \alpha^n$.
:::

::: hint exr:num-kantorovich
Với phần 1, $\phi$ là một đa thức bậc hai lồi với $\phi(0) = \eta > 0$ và có nghiệm, vì $\kappa \le \tfrac12$; áp dụng @prop:num-newton-convex cho $\psi(s) = \phi(-s)$ trên $[-t^*, 0]$ xuất phát từ $s_0 = 0$; phương pháp Newton cho $\psi$ cho các bước lặp $-t_n$. Với phần 2, $f(x_{n+1}) = f(x_{n+1}) - f(x_n) - f'(x_n)(x_{n+1} - x_n)$, và $\lvert f'(x_{n+1}) \rvert \ge (1 - \beta\gamma t_{n+1})/\beta$.
:::

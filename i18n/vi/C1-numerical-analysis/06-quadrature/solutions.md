---
title: "Lời giải"
source: content/C1-numerical-analysis/06-quadrature/solutions.md
source_hash: "98233d8f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qdr-differences
1. $\frac{h}{2} f''(\xi) \approx \frac{10^{-3}}{2} e = 1.36 \cdot 10^{-3}$.
2. Tại $h = 10^{-12}$, phép trừ triệt tiêu khoảng 12 chữ số, và sai số làm tròn $u e/h \approx 3 \cdot 10^{-4}$ chiếm ưu thế. Tại $h = 10^{-4}$, sai số chặt cụt $e h^{2}/6 \approx 4.5 \cdot 10^{-9}$ chiếm ưu thế.
3. $\operatorname{Im}(1 + 0.1i)^{3} = 0.3 - 0.001 = 0.299$, nên bước phức cho $2.99 = 3 - h^{2}$, như $-\frac{h^{2}}{6} f'''(1) = -h^{2}$ dự đoán.
:::

::: answer chk:qdr-interpolatory
1. Nhờ tính đối xứng, $\alpha_0 = \alpha_3 = p$ và $\alpha_1 = \alpha_2 = q$, với $2p + 2q = 3$ và $9p + 5q = 9$. Vậy $p = \frac{3}{8}$ và $q = \frac{9}{8}$.
2. Công thức chính xác với $f = 1$, nên $\sum_j w_j = \int_a^b 1 = b - a$.
3. Không quá $10^{-10} \sum_j \lvert w_j \rvert$: $7.5 \cdot 10^{-10}$ với $n = 12$, và $10^{-10}$ với công thức Simpson.
:::

::: answer chk:qdr-peano
1. $K(t) = \int_0^1 (x - t)_+^{0} \, dx - (0 - t)_+^{0} = 1 - t$ với $0 < t \le 1$, với $\int_0^1 K = \frac{1}{2}$. Vậy $E(f) = \frac{1}{2} f'(\xi)$.
2. Áp dụng @eq:qdr-peano cho $f = x^{m + 1}/(m + 1)!$, đạo hàm cấp $m + 1$ của hàm này bằng 1.
3. $E(x^{4}) = \frac{243}{5} - \frac{3}{8}(0 + 3 + 48 + 81) = -0.9$, và $-0.9/4! = -\frac{3}{80}$. Vậy $E(f) = -\frac{3}{80} f''''(\xi)$ trên $[0, 3]$.
:::

::: answer chk:qdr-euler-maclaurin
1. $B_3 = x^{3} - \frac{3}{2} x^{2} + \frac{1}{2} x + c$ từ $B_3' = 3B_2$, và $\int_0^1 B_3 = c = 0$.
2. $T_1(x^{2}) - \frac{1}{3} = \frac{1}{6}$, và $\frac{B_2}{2}(f'(1) - f'(0)) = \frac{1}{12} \cdot 2 = \frac{1}{6}$.
3. Công thức cho $\frac{2\pi}{n} \sum_{j} e^{2\pi i jk/n}$, một tổng các căn của đơn vị, bằng 0 khi $n$ không chia hết $k$, giống như tích phân. Lấy phần thực.
:::

::: answer chk:qdr-gauss
1. Các nút $\frac{a + b}{2} + \frac{b - a}{2} x_j$ và các trọng số $\frac{b - a}{2} w_j$.
2. Theo Chương 4, các không điểm của $p_n$ nằm trong $(a, b)$. Vậy công thức không bao giờ tính $x^{-1/2} \cos x$ tại 0, nhưng nó hội tụ chậm.
3. Đa thức đặc trưng là $\lambda(\lambda^{2} - \frac{1}{3} - \frac{4}{15}) = \lambda(\lambda^{2} - \frac{3}{5})$, với các không điểm $0$ và $\pm \sqrt{3/5}$.
:::

::: answer chk:qdr-clenshaw-curtis
1. Với $b_1 = 1$: $w_0 = w_2 = \frac{1}{2}(1 - \frac{1}{3}) = \frac{1}{3}$ và $w_1 = 1 + \frac{1}{3} = \frac{4}{3}$, các trọng số Simpson.
2. $\frac{1 + 8 + 12 + 8 + 1}{15} = 2$.
3. Với hàm nguyên $e^{x}$, khi đó Gauss cần khoảng một nửa số giá trị. Với hai hàm còn lại, các sai số gần nhau, và Clenshaw-Curtis dùng lại các giá trị của nó khi $n$ gấp đôi.
:::

::: answer chk:qdr-adaptive
1. Khoảng $(0.74 - 0.75)/15 \approx -6.7 \cdot 10^{-4}$; giá trị đã cải thiện là $0.7393$.
2. Để các dung sai của các khoảng được chấp nhận, $\mathit{tol} \, \lvert J \rvert/(b - a)$, có tổng bằng $\mathit{tol}$.
3. $\sin^{2}(4\pi x)$, hàm này bằng không tại $0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$ và có tích phân $\frac{1}{2}$.
4. $5^{12} \approx 2.4 \cdot 10^{8}$.
:::

## Bài tập

::: hint exr:qdr-central-sin
Các sai số dự đoán là $-0.0900 \, h^{2}$.
:::

::: solution exr:qdr-central-sin
Các sai số là $-9.0005 \cdot 10^{-4}$, $-9.0050 \cdot 10^{-6}$ và $-9.0050 \cdot 10^{-8}$. Vì $-\frac{1}{6} \cos 1 = -0.090050$, dự đoán là $-9.0050 \cdot 10^{-4}$, $-9.0050 \cdot 10^{-6}$ và $-9.0050 \cdot 10^{-8}$.
:::

::: hint exr:qdr-midpoint-degree
Thử $1$, $x$ và $x^{2}$ trên $[-1, 1]$. Đa thức Legendre $P_1(x) = x$ có không điểm $0$.
:::

::: solution exr:qdr-midpoint-degree
1. Trên $[-1, 1]$, công thức là $2f(0)$. Nó cho $2$ và $0$ với $1$ và $x$, đều đúng, và cho $0$ với $x^{2}$, so với $\frac{2}{3}$. Bậc là 1.
2. Công thức Gauss với một nút có nút tại không điểm $0$ của $P_1$ và trọng số $\int_{-1}^{1} 1 = 2$, nên nó là $2f(0)$.
:::

::: hint exr:qdr-two-point-gauss
Nhờ tính đối xứng, các lũy thừa lẻ cho 0 ở cả hai vế.
:::

::: solution exr:qdr-two-point-gauss
1. Với $1$: $2 = \int 1$. Với $x$ và $x^{3}$: cả hai vế bằng 0. Với $x^{2}$: $\frac{1}{3} + \frac{1}{3} = \frac{2}{3} = \int x^{2}$.
2. Công thức cho $\frac{1}{9} + \frac{1}{9} = \frac{2}{9}$, và sai số là $\frac{2}{5} - \frac{2}{9} = \frac{8}{45}$.
3. Công thức cho $2 \cosh(1/\sqrt{3}) = 2.342696$, và $\int_{-1}^{1} e^{x} = 2 \sinh 1 = 2.350402$. Công thức nhỏ hơn một lượng $7.7 \cdot 10^{-3}$.
:::

::: hint exr:qdr-second-difference-step
Tử số có ba giá trị được làm tròn, với các hệ số $1, -2, 1$, nên sai số của nó không quá $4 \varepsilon M_0$.
:::

::: solution exr:qdr-second-difference-step
1. Tử số được tính là $f(x + h)(1 + \delta_+) - 2f(x)(1 + \delta_0) + f(x - h)(1 + \delta_-)$, khác tử số chính xác không quá $(1 + 2 + 1) \varepsilon M_0$. Chia cho $h^{2}$ và cộng sai số chặt cụt $\frac{h^{2}}{12} f^{(4)}(\xi)$ của @prop:qdr-central-error.
2. Cho $g(h) = \frac{M_4 h^{2}}{12} + \frac{4 \varepsilon M_0}{h^{2}}$. Khi đó $g'(h) = \frac{M_4 h}{6} - \frac{8 \varepsilon M_0}{h^{3}}$ triệt tiêu tại $h_*^{4} = 48 \varepsilon M_0/M_4$. Ở đó, hai số hạng của $g$ bằng nhau, và $g(h_*) = \frac{8 \varepsilon M_0}{h_*^{2}} = \frac{2}{\sqrt{3}} \sqrt{\varepsilon M_0 M_4}$, có cỡ $\sqrt{\varepsilon}$.
3. Với $\varepsilon = u = 1.1 \cdot 10^{-16}$ và $M_0 = M_4 = e$: $h_* = (48u)^{1/4} \approx 2.7 \cdot 10^{-4}$, và cận là $\frac{2}{\sqrt{3}} e \sqrt{u} \approx 3.3 \cdot 10^{-8}$. Vậy sai phân cấp hai cho khoảng 8 chữ số của $f''$.
:::

::: hint exr:qdr-open-two
Làm việc trên $[0, 3]$ với $h = 1$ và các nút $1$ và $2$. Với nhân, xét riêng ba khoảng $[0, 1]$, $[1, 2]$, $[2, 3]$.
:::

::: solution exr:qdr-open-two
1. Trên $[0, 3]$, các phương trình mômen là $w_1 + w_2 = 3$ và $w_1 + 2w_2 = \frac{9}{2}$, nên $w_1 = w_2 = \frac{3}{2}$. Co giãn sang độ rộng $3h$ cho $\frac{3h}{2}$.
2. Công thức chính xác với $1$ và $x$. Với $x^{2}$, nó cho $\frac{3}{2}(1 + 4) = 7.5$ so với $9$. Bậc là 1.
3. $K(t) = \frac{(3 - t)^{2}}{2} - \frac{3}{2} \bigl( (1 - t)_+ + (2 - t)_+ \bigr)$. Trên $[0, 1]$, nhân này là $\frac{(3 - t)^{2}}{2} - \frac{3}{2}(3 - 2t) = \frac{t^{2}}{2}$. Trên $[1, 2]$, nó là $\frac{(3 - t)^{2}}{2} - \frac{3}{2}(2 - t) = \frac{t^{2} - 3t + 3}{2}$, dương vì $9 - 12 < 0$. Trên $[2, 3]$, nó là $\frac{(3 - t)^{2}}{2}$. Vậy $K \ge 0$, và theo @eq:qdr-peano-mean, $E(f) = \frac{E(x^{2})}{2} f''(\xi) = \frac{9 - 7.5}{2} f''(\xi) = \frac{3}{4} f''(\xi)$. Trên một khoảng độ rộng $3h$, nhân được nhân với $h^{2}$ và tích phân được nhân với $h$, cho $\frac{3h^{3}}{4} f''(\xi)$.
:::

::: hint exr:qdr-midpoint-kernel
$K(t) = \int_0^1 (x - t)_+ \, dx - (\frac{1}{2} - t)_+$.
:::

::: solution exr:qdr-midpoint-kernel
$\int_0^1 (x - t)_+ \, dx = \frac{(1 - t)^{2}}{2}$. Với $t \ge \frac{1}{2}$, số hạng thứ hai bằng 0, nên $K(t) = \frac{(1 - t)^{2}}{2}$. Với $t < \frac{1}{2}$, $K(t) = \frac{(1 - t)^{2}}{2} - (\frac{1}{2} - t) = \frac{t^{2}}{2}$. Cả hai phần đều dương, và $\int_0^1 K = 2 \int_0^{1/2} \frac{t^{2}}{2} \, dt = \frac{1}{24}$. Ngoài ra, $E(x^{2})/2 = (\frac{1}{3} - \frac{1}{4})/2 = \frac{1}{24}$. Vậy $E(f) = \frac{1}{24} f''(\xi)$, dương với $f$ lồi: công thức trung điểm cho giá trị quá nhỏ.
:::

::: hint exr:qdr-simpson-kernel
Với $t \ge 0$, chỉ nút $1$ cho một giá trị khác không của $(x - t)_+^{3}$. Về tính đối xứng, dùng $(x - t)^{3} = (x - t)_+^{3} - (t - x)_+^{3}$ và sự kiện $E$ bằng không trên các đa thức bậc ba.
:::

::: solution exr:qdr-simpson-kernel
1. Với $0 \le t \le 1$, $\int_{-1}^{1} (x - t)_+^{3} \, dx = \frac{(1 - t)^{4}}{4}$, và công thức cho $\frac{1}{3}(1 - t)^{3}$. Vậy $K(t) = \frac{1}{6} \Bigl( \frac{(1 - t)^{4}}{4} - \frac{(1 - t)^{3}}{3} \Bigr) = \frac{(1 - t)^{3}}{6} \cdot \frac{3(1 - t) - 4}{12} = -\frac{(1 - t)^{3}(1 + 3t)}{72}$.
2. Vì $E$ triệt tiêu trên đa thức bậc ba $(x - t)^{3}$, $E((x - t)_+^{3}) = E((t - x)_+^{3})$. Công thức và tích phân không đổi dưới $x \mapsto -x$, nên $E((t - x)_+^{3}) = E((x + t)_+^{3})$, và đây là $6K(-t)$. Vậy $K(t) = K(-t)$. Khi đó, với $s = 1 - t$, $\int_{-1}^{1} K = -\frac{2}{72} \int_0^{1} s^{3}(4 - 3s) \, ds = -\frac{2}{72} \cdot \frac{2}{5} = -\frac{1}{90}$.
:::

::: hint exr:qdr-bernoulli-small
Viết ra @eq:qdr-bernoulli-recurrence lần lượt với $k = 1, 2, 3, 4$; mỗi bước có một ẩn mới.
:::

::: solution exr:qdr-bernoulli-small
1. $k = 1$: $1 + 2B_1 = 0$, nên $B_1 = -\frac{1}{2}$. $k = 2$: $1 + 3B_1 + 3B_2 = 0$, nên $B_2 = \frac{1}{6}$. $k = 3$: $1 + 4B_1 + 6B_2 + 4B_3 = 4B_3 = 0$, nên $B_3 = 0$. $k = 4$: $1 + 5B_1 + 10B_2 + 10B_3 + 5B_4 = \frac{1}{6} + 5B_4 = 0$, nên $B_4 = -\frac{1}{30}$.
2. $B_4(x) = x^{4} - 2x^{3} + x^{2} - \frac{1}{30}$, và $\int_0^1 B_4 = \frac{1}{5} - \frac{1}{2} + \frac{1}{3} - \frac{1}{30} = 0$.
3. Với $B_5 = 0$, trường hợp $k = 6$ là $1 - \frac{7}{2} + 21 \cdot \frac{1}{6} - 35 \cdot \frac{1}{30} + 7B_6 = -\frac{1}{6} + 7B_6 = 0$, nên $B_6 = \frac{1}{42}$.
:::

::: hint exr:qdr-three-point-gauss
Nhờ tính đối xứng, các trọng số tại $\pm \sqrt{3/5}$ bằng nhau.
:::

::: solution exr:qdr-three-point-gauss
1. $5x^{3} - 3x = x(5x^{2} - 3)$, với các không điểm $0$ và $\pm \sqrt{3/5}$.
2. Cho $w_0$ là trọng số tại 0 và $w_1$ là hai trọng số còn lại. Khi đó $w_0 + 2w_1 = 2$ và $2w_1 \cdot \frac{3}{5} = \frac{2}{3}$, nên $w_1 = \frac{5}{9}$ và $w_0 = \frac{8}{9}$.
3. Công thức cho $\frac{1}{9}(8 + 5e^{\sqrt{0.6}} + 5e^{-\sqrt{0.6}}) = 2.350337$, nhỏ hơn một lượng $6.5 \cdot 10^{-5}$.
:::

::: hint exr:qdr-gauss-weights
Với nút $1/\sqrt{3}$, $\ell(x) = (\sqrt{3} x + 1)/2$.
:::

::: solution exr:qdr-gauss-weights
1. $\int_{-1}^{1} \ell = 1$ và $\int_{-1}^{1} \ell^{2} = \frac{1}{4} \int (3x^{2} + 2\sqrt{3} x + 1) = \frac{1}{4}(2 + 2) = 1$.
2. $\ell_0(x) = \frac{x(x - 1)}{2}$. Khi đó $\int_{-1}^{1} \ell_0 = \frac{1}{3}$, là trọng số, nhưng $\int_{-1}^{1} \ell_0^{2} = \frac{1}{4} \int (x^{4} - 2x^{3} + x^{2}) = \frac{1}{4} \bigl( \frac{2}{5} + \frac{2}{3} \bigr) = \frac{4}{15}$. Đa thức $\ell_0^{2}$ có bậc 4, và công thức Simpson chỉ chính xác đến bậc 3, nên lập luận của @prop:qdr-gauss-weights-positive không áp dụng được.
:::

::: hint exr:qdr-adaptive-hand
Dùng $\sqrt{0.25} = 0.5$, $\sqrt{0.125} = 0.353553$, $\sqrt{0.375} = 0.612372$, $\sqrt{0.625} = 0.790569$ và $\sqrt{0.875} = 0.935414$.
:::

::: solution exr:qdr-adaptive-hand
1. $S_1 = \frac{1}{6}(0 + 4 \cdot 0.707107 + 1) = 0.638071$. Hai nửa cho $0.225592$ và $0.430934$, nên $S_2 = 0.656526$ và $\delta = 0.018455 > 15 \cdot 10^{-3}$. Chia đôi.
2. Trên $[0, \frac{1}{2}]$: $S_1 = 0.225592$, $S_2 = 0.232117$, $\delta = 0.006525 \le 15 \cdot 5 \cdot 10^{-4} = 0.0075$. Chấp nhận $0.232117 + 0.006525/15 = 0.232552$. Trên $[\frac{1}{2}, 1]$: $\delta = 2.8 \cdot 10^{-5}$, chấp nhận $0.430964$. Kết quả là $0.663516$.
3. Sai số là $\frac{2}{3} - 0.663516 = 3.2 \cdot 10^{-3}$, gấp ba lần dung sai. Gần như toàn bộ sai số đến từ $[0, \frac{1}{2}]$, ở đó sai số thật của $S_2$ là $3.6 \cdot 10^{-3}$ và ước lượng $\delta/15$ chỉ là $4.4 \cdot 10^{-4}$. Ước lượng giả thiết rằng chia đôi khoảng làm sai số giảm 16 lần. Với $\sqrt{x}$ trên $[0, h]$, sai số của Simpson là một hằng số nhân với $h^{3/2}$, nên chia đôi chỉ làm nó giảm $2^{3/2} \approx 2.8$ lần.
:::

::: hint exr:qdr-midpoint-euler-maclaurin
Công thức $T_{2n}$ dùng các nút cũ và các trung điểm, với bước $h/2$.
:::

::: solution exr:qdr-midpoint-euler-maclaurin
1. $T_{2n} = \frac{h}{2} \bigl( \frac{1}{2} f(a) + \sum_{k = 1}^{n - 1} f(a + kh) + \frac{1}{2} f(b) \bigr) + \frac{h}{2} \sum_{k = 0}^{n - 1} f(a + (k + \frac{1}{2})h) = \frac{1}{2}(T_n + M_n)$.
2. Viết $\Delta_k = f^{(2k - 1)}(b) - f^{(2k - 1)}(a)$. Theo @thm:qdr-euler-maclaurin với các bước $h/2$ và $h$,
$$ M_n - I = 2(T_{2n} - I) - (T_n - I) = \sum_{k = 1}^{m} \frac{B_{2k}}{(2k)!} \bigl( 2 \cdot 2^{-2k} - 1 \bigr) h^{2k} \Delta_k + 2R_m(h/2) - R_m(h) . $$
Phần dư không quá $C_m (b - a) \max \lvert f^{(2m)} \rvert \bigl( 2 \cdot 2^{-2m} h^{2m} + h^{2m} \bigr) \le 3 C_m (b - a) h^{2m} \max \lvert f^{(2m)} \rvert$.
3. Với $k = 1$, hệ số $2^{-1} - 1 = -\frac{1}{2}$ nhân với hệ số hình thang $\frac{B_2}{2}$. Vậy sai số chính của $M_n$ là $-\frac{h^{2}}{24} \Delta_1$, bằng trừ một nửa sai số chính $\frac{h^{2}}{12} \Delta_1$ của $T_n$.
:::

::: hint exr:qdr-no-degree-2n
Với phần 2, nhân đa thức nút với một đa thức bậc nhỏ hơn $n$ và áp dụng công thức.
:::

::: solution exr:qdr-no-degree-2n
1. Cho $q(x) = \prod_j (x - x_j)^{2}$, bậc $2n$. Công thức cho $0$, vì $q$ triệt tiêu tại mọi nút. Nhưng $q \ge 0$ và nó dương trừ tại $n$ điểm, nên $\int \omega q > 0$.
2. Cho $r(x) = \prod_j (x - x_j)$ và cho $p$ có bậc nhỏ hơn $n$. Khi đó $rp$ có bậc không quá $2n - 1$, nên $\int \omega rp = \sum_j w_j r(x_j) p(x_j) = 0$. Vậy $r$ là một đa thức đơn khởi bậc $n$ trực giao với mọi đa thức bậc thấp hơn, và theo tính duy nhất của Chương 4, nó là $p_n$. Các nút là các không điểm của $p_n$, và công thức chính xác trên mỗi $\ell_j$, nên $w_j = \int \omega \ell_j$: công thức là công thức Gauss.
:::

::: hint exr:qdr-golub-welsch-weights
Một ma trận vuông với $PP^{T} = I$ là khả nghịch, với nghịch đảo $P^{T}$.
:::

::: solution exr:qdr-golub-welsch-weights
1. Với $k, l < n$, $\pi_k \pi_l$ có bậc không quá $2n - 2$, nên công thức chính xác: $\sum_j w_j \pi_k(x_j) \pi_l(x_j) = \int \omega \pi_k \pi_l = \delta_{kl}$. Vế trái là $(PP^{T})_{kl}$.
2. $P$ là ma trận $n \times n$ và $PP^{T} = I$, nên $P^{T} = P^{-1}$ và $P^{T}P = I$. Phần tử đường chéo thứ $j$ của $P^{T}P$ là $w_j \sum_k \pi_k(x_j)^{2}$, nên nó bằng 1.
3. $\lVert \pi(x_j) \rVert^{2} = \sum_k \pi_k(x_j)^{2} = 1/w_j$, và $\pi_0 = (\int \omega)^{-1/2}$. Vậy $v^{(j)}_1 = \pi_0 \sqrt{w_j}$ và $(v^{(j)}_1)^{2} = w_j/\int \omega$.
:::

::: hint exr:qdr-complex-step-error
Các đạo hàm $f^{(k)}(x)$ là thực, và $i^{2j + 1} = (-1)^{j} i$.
:::

::: solution exr:qdr-complex-step-error
1. Với $0 < h < r$, chuỗi Taylor $f(x + ih) = \sum_k f^{(k)}(x) (ih)^{k}/k!$ hội tụ, và các hệ số của nó là thực. Phần ảo đến từ các $k = 2j + 1$ lẻ: $\operatorname{Im} f(x + ih) = \sum_{j \ge 0} (-1)^{j} f^{(2j + 1)}(x) h^{2j + 1}/(2j + 1)!$. Chia cho $h$.
2. Sai số là $\sum_{j \ge 1} (-1)^{j} f^{(2j + 1)}(x) h^{2j}/(2j + 1)!$, và mỗi số hạng có độ lớn không quá $M h^{2j}/r^{2j + 1}$. Tổng cấp số nhân là $\frac{M}{r} \cdot \frac{h^{2}/r^{2}}{1 - h^{2}/r^{2}} = \frac{M h^{2}}{r^{3}(1 - h^{2}/r^{2})}$.
:::

::: hint exr:qdr-compute-gauss-cc
Với phần 2, dùng $\rho = \lvert z + \sqrt{z^{2} - 1} \rvert$ tại $z = i/4$, với căn được chọn để cho $\rho > 1$.
:::

::: solution exr:qdr-compute-gauss-cc
1. Với $n = 64$, sai số Gauss khoảng $2 \cdot 10^{-14}$, ở mức làm tròn, và sai số Clenshaw-Curtis là $9.5 \cdot 10^{-13}$. Với $n = 128$, cả hai sai số đều ở mức làm tròn, cỡ vài lần $10^{-16}$ đến $10^{-15}$.
2. $\sqrt{z^{2} - 1} = i\sqrt{17}/4$, nên $\rho = \frac{1 + \sqrt{17}}{4} \approx 1.281$. Khi đó $\rho^{-2n}$ là $0.019$, $3.6 \cdot 10^{-4}$ và $1.3 \cdot 10^{-7}$ với $n = 8, 16, 32$, gần với các sai số Gauss $2.3 \cdot 10^{-2}$, $4.4 \cdot 10^{-4}$ và $1.6 \cdot 10^{-7}$. Ở đây, Clenshaw-Curtis cũng theo $\rho^{-2n}$, thấp hơn nhiều so với $\rho^{-n} = 3.6 \cdot 10^{-4}$ tại $n = 32$.
:::

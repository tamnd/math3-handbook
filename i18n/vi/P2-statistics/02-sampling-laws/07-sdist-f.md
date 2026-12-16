---
title: Phân phối F của Snedecor
source: content/P2-statistics/02-sampling-laws/07-sdist-f.md
source_hash: "c8b04d58"
translator: agent
reviewed_by: ""
---

Tom và Lan vận hành hai máy cắt thanh thép. Hai máy có cùng độ chính xác không? Mỗi người lấy một mẫu các thanh thép và tính một phương sai mẫu. Theo @thm:sdist-normal-sample, mỗi phương sai mẫu là một bội của một biến khi bình phương, và hai phương sai mẫu độc lập. Tỉ số của hai biến khi bình phương độc lập, mỗi biến chia cho số bậc tự do của nó, có phân phối $F$ của mục này. Chương 11 và 12 dùng cùng tỉ số đó.

## Định nghĩa và mật độ

::: definition def:sdist-f (Phân phối $F$)
Cho $U$ và $V$ độc lập, với $U \sim \chi^2(m)$ và $V \sim \chi^2(n)$. Phân phối của
$$ F = \frac{U / m}{V / n} $$
là **phân phối F** với $m$ và $n$ bậc tự do. Ta viết $F \sim F(m, n)$, và $F_{m,n,\alpha}$ cho điểm trên của nó, với $\mathbb{P}(F > F_{m,n,\alpha}) = \alpha$.
:::

Thứ tự của $m$ và $n$ là quan trọng: $m$ thuộc về tử số và $n$ thuộc về mẫu số. Mỗi đại lượng $\frac Um$ và $\frac Vn$ có kỳ vọng 1, nên $F$ gần 1 khi $m$ và $n$ lớn.

::: proposition prop:sdist-f-density (Mật độ của phân phối $F$ và liên hệ của nó với phân phối beta)
Cho $F \sim F(m, n)$. Khi đó $F$ có mật độ
$$ f_{m,n}(x) = \frac{(m/n)^{m/2}}{\mathrm{B}(\frac m2, \frac n2)} \, x^{m/2 - 1} \Big(1 + \frac{m}{n}x\Big)^{-(m+n)/2} , \qquad x > 0 , $$ {#eq:sdist-f-density}
và biến $Y = \frac{mF}{mF + n}$ có phân phối $\operatorname{Beta}(\frac m2, \frac n2)$.
:::

::: proof
Viết $F = \frac{U/m}{V/n}$ như trong định nghĩa. Cặp $(U, V)$ có mật độ $g_m(u) g_n(v)$ trên $(0, \infty)^2$, với $g_k$ như trong @eq:sdist-chi-squared-density. Đổi biến thành $x = \frac{nu}{mv}$ và $w = v$. Ánh xạ ngược là $u = \frac mn xw$, $v = w$, với định thức Jacobi $\frac mn w$. Theo @thm:jd-change-of-variables, $(F, W)$ có mật độ $g_m(\frac mn xw) \, g_n(w) \frac mn w$. Lấy tích phân theo $w$:
$$ f_{m,n}(x) = \frac{(m/n)^{m/2} x^{m/2 - 1}}{2^{(m+n)/2} \Gamma(\frac m2)\Gamma(\frac n2)} \int_0^\infty w^{\frac{m+n}{2} - 1} \exp\Big(-\frac w2\Big(1 + \frac mn x\Big)\Big) \, dw . $$
Tích phân gamma cho $\Gamma(\frac{m+n}{2}) \, 2^{(m+n)/2} (1 + \frac mn x)^{-(m+n)/2}$, và $\mathrm{B}(a, b) = \frac{\Gamma(a)\Gamma(b)}{\Gamma(a + b)}$ (@eq:cl-beta-gamma) cho @eq:sdist-f-density.

Với phân phối beta, để ý rằng $Y = \frac{mF}{mF + n} = \frac{U}{U + V}$. Ánh xạ $x \mapsto y = \frac{mx}{mx + n}$ tăng từ $(0, \infty)$ lên $(0, 1)$, với ánh xạ ngược $x = \frac nm \frac{y}{1 - y}$ và $\frac{dx}{dy} = \frac nm \frac{1}{(1 - y)^2}$. Ngoài ra $1 + \frac mn x = \frac{1}{1 - y}$. Vậy $Y$ có mật độ
$$ f_{m,n}\Big(\frac nm \frac{y}{1 - y}\Big) \frac nm \frac{1}{(1 - y)^2} = \frac{1}{\mathrm{B}(\frac m2, \frac n2)} \Big(\frac{y}{1 - y}\Big)^{m/2 - 1} (1 - y)^{(m+n)/2} \frac{1}{(1 - y)^2} = \frac{y^{m/2 - 1}(1 - y)^{n/2 - 1}}{\mathrm{B}(\frac m2, \frac n2)} , $$
và đây là mật độ của $\operatorname{Beta}(\frac m2, \frac n2)$ (@def:beta-law).
:::

@fig:sdist-f-densities cho thấy bốn trong số các mật độ này. Với $m = 1$ và $m = 2$, mật độ lớn nhất tại 0. Với $m \ge 3$, nó có một đỉnh tại $\frac{m - 2}{m} \frac{n}{n + 2}$, nhỏ hơn 1.

::: figure fig:sdist-f-densities {fig=p2-sdist-f-densities width=1}
Các mật độ của $F(1, 10)$, $F(3, 20)$, $F(10, 10)$ và $F(30, 60)$ trên $0 < x \le 5.2$. Điểm 5 phần trăm trên của mỗi phân phối được đánh dấu trên trục: 4.965, 3.098, 2.978 và 1.649. Khi cả hai số bậc tự do tăng, phân phối tập trung gần 1.
:::

## Hai đồng nhất thức

::: proposition prop:sdist-t-squared-f (Bình phương và nghịch đảo)
1. Nếu $T \sim t(k)$ thì $T^2 \sim F(1, k)$.
2. Nếu $F \sim F(m, n)$ thì $\frac1F \sim F(n, m)$.

Vậy $F_{1,k,\alpha} = t_{k,\alpha/2}^2$ và $F_{m,n,1-\alpha} = \frac{1}{F_{n,m,\alpha}}$.
:::

::: proof
Với phần 1, viết $T = \frac{Z}{\sqrt{V/k}}$. Khi đó $T^2 = \frac{Z^2/1}{V/k}$, trong đó $Z^2 \sim \chi^2(1)$ (@prop:sdist-chi-squared-additive) độc lập với $V \sim \chi^2(k)$. Đây chính là định nghĩa của $F(1, k)$. Với phần 2, $\frac1F = \frac{V/n}{U/m}$ là một tỉ số cùng dạng, với vai trò của $U$ và $V$ đổi chỗ cho nhau.

Về các điểm: $\mathbb{P}(T^2 > t_{k,\alpha/2}^2) = \mathbb{P}(|T| > t_{k,\alpha/2}) = \alpha$, theo tính đối xứng của $t(k)$. Và $\mathbb{P}(F < \frac{1}{F_{n,m,\alpha}}) = \mathbb{P}(\frac1F > F_{n,m,\alpha}) = \alpha$, nên $\frac{1}{F_{n,m,\alpha}}$ là điểm có xác suất $1 - \alpha$ ở phía trên nó.
:::

Chẳng hạn $t_{10,0.025}^2 = 2.2281^2 = 4.965 = F_{1,10,0.05}$. Các bảng $F$ chỉ cho các điểm trên với $\alpha$ nhỏ; phần 2 cho các điểm dưới.

## Tỉ số của hai phương sai mẫu

Cho $X_1, \ldots, X_{n_1}$ là i.i.d. có phân phối $\mathcal{N}(\mu_1, \sigma_1^2)$ và $Y_1, \ldots, Y_{n_2}$ là i.i.d. có phân phối $\mathcal{N}(\mu_2, \sigma_2^2)$, với hai mẫu độc lập. Theo @thm:sdist-normal-sample, $\frac{(n_1 - 1)S_1^2}{\sigma_1^2} \sim \chi^2(n_1 - 1)$ và $\frac{(n_2 - 1)S_2^2}{\sigma_2^2} \sim \chi^2(n_2 - 1)$, và chúng độc lập. Chia mỗi đại lượng cho số bậc tự do của nó:
$$ \frac{S_1^2 / \sigma_1^2}{S_2^2 / \sigma_2^2} \sim F(n_1 - 1, n_2 - 1) . $$ {#eq:sdist-variance-ratio}
Khi $\sigma_1 = \sigma_2$, tỉ số $\frac{S_1^2}{S_2^2}$ của hai phương sai mẫu có phân phối $F(n_1 - 1, n_2 - 1)$, bất kể giá trị chung của $\sigma$ và các kỳ vọng.

::: example ex:sdist-two-machines (So sánh hai máy)
Tom đo 10 thanh thép từ máy của mình và Lan đo 15 thanh thép từ máy của mình. Họ tìm được $s_1^2 = 0.042$ và $s_2^2 = 0.020$ milimét vuông, một tỉ số bằng 2.10. Nếu hai máy có cùng $\sigma$, tỉ số là một giá trị của $F(9, 14)$. Các điểm 2.5 phần trăm trên và dưới là $F_{9,14,0.025} = 3.209$ và $F_{9,14,0.975} = \frac{1}{F_{14,9,0.025}} = \frac{1}{3.798} = 0.263$. Giá trị 2.10 nằm giữa hai điểm này: $\mathbb{P}(F > 2.10) = 0.103$ với $F \sim F(9, 14)$.
:::

::: pitfall pit:sdist-f-order (Số bậc tự do nào đứng trước)
$F(9, 14)$ và $F(14, 9)$ là hai phân phối khác nhau: các điểm 2.5 phần trăm trên của chúng là 3.209 và 3.798. Số thứ nhất thuộc về phương sai ở tử số. Một lỗi thường gặp là đặt một mẫu ở tử số nhưng lại để số bậc tự do của mẫu kia đứng trước. Một lỗi khác là tra một điểm dưới trong bảng các điểm trên; hãy dùng $F_{m,n,1-\alpha} = \frac{1}{F_{n,m,\alpha}}$ với các bậc tự do đổi chỗ. Với dữ liệu có đuôi nặng, phân phối của tỉ số khác xa $F$, vì lý do của @pit:sdist-variance-not-robust.
:::

## Tính các hàm phân phối

Theo @prop:sdist-f-density, $\mathbb{P}(F \le x) = \mathbb{P}(Y \le \frac{mx}{mx + n})$ với một biến beta $Y$. Hàm phân phối của phân phối beta là hàm beta không đầy đủ chuẩn hóa
$$ I_x(a, b) = \frac{1}{\mathrm{B}(a, b)} \int_0^x t^{a-1}(1 - t)^{b-1} \, dt , \qquad 0 \le x \le 1 , $$
nên $\mathbb{P}(F \le x) = I_{mx/(mx+n)}(\frac m2, \frac n2)$. Với $t$, phần 1 của @prop:sdist-t-squared-f và tính đối xứng cho, với $x \ge 0$,
$$ \mathbb{P}(T > x) = \frac12 \mathbb{P}(F(1, k) > x^2) = \frac12 I_{k/(k + x^2)}\Big(\frac k2, \frac12\Big) , $$ {#eq:sdist-t-tail}
trong đó bước cuối dùng $1 - I_x(a, b) = I_{1-x}(b, a)$, suy ra từ phép thế $t \mapsto 1 - t$.

Để tính $I_x(a, b)$, ta dùng một liên phân số [@olver2026, §8.17(v)]:
$$ I_x(a, b) = \frac{x^a(1 - x)^b}{a \, \mathrm{B}(a, b)} \cdot \cfrac{1}{1 + \cfrac{d_1}{1 + \cfrac{d_2}{1 + \cdots}}} , $$ {#eq:sdist-beta-fraction}
với $d_{2m+1} = -\frac{(a + m)(a + b + m)x}{(a + 2m)(a + 2m + 1)}$ và $d_{2m} = \frac{m(b - m)x}{(a + 2m - 1)(a + 2m)}$. Nó hội tụ nhanh khi $x < \frac{a + 1}{a + b + 2}$, điểm gần kỳ vọng của phân phối beta. Với $x$ lớn hơn, ta tính $I_{1-x}(b, a)$ thay thế, để đưa đối số về phía thuận lợi.

::: algorithm alg:sdist-incomplete-beta (Hàm beta không đầy đủ chuẩn hóa)
Đầu vào: $a > 0$, $b > 0$ và $0 \le x \le 1$. Đầu ra: $I_x(a, b)$.

1. Nếu $x = 0$, trả về 0. Nếu $x = 1$, trả về 1.
2. Nếu $x \ge \frac{a + 1}{a + b + 2}$, trả về $1 - I_{1-x}(b, a)$, tính bằng các bước 3 đến 5 với $a$ và $b$ đổi chỗ và $1 - x$ thay cho $x$.
3. Đặt $w = \exp\big(\ln\Gamma(a + b) - \ln\Gamma(a) - \ln\Gamma(b) + a\ln x + b\ln(1 - x)\big)$, $C = 1$, $D = \frac{1}{1 + d_1}$ và $h = D$.
4. Với $m = 1, 2, \ldots$: với $d = d_{2m}$ rồi đến $d = d_{2m+1}$, đặt $D = \frac{1}{1 + dD}$, $C = 1 + \frac dC$ và $h = hCD$. Dừng khi $|CD - 1| < \varepsilon$.
5. Trả về $\frac{wh}{a}$.
:::

Như trong @alg:sdist-incomplete-gamma, một giá trị 0 của $C$ hay của $1 + dD$ được thay bằng $10^{-300}$. Mã Go trong `examples/P2/dist/incbeta.go` theo sát thuật toán từng dòng một, và các phép thử kiểm tra nó với $I_x(1, b) = 1 - (1 - x)^b$, $I_x(\frac12, \frac12) = \frac2\pi\arcsin\sqrt x$ và phân phối Cauchy $t(1)$.

## Tính các điểm

Một điểm trên là nghiệm của một phương trình như $\mathbb{P}(T > x) = \alpha$. Đuôi giảm theo $x$ và đạo hàm của nó là âm mật độ, nên phương pháp Newton áp dụng được, nhưng từ một điểm xuất phát kém, nó có thể nhảy ra ngoài miền. Phương pháp chia đôi luôn hội tụ, nhưng chậm. Thuật toán giữ một khoảng chứa nghiệm, thực hiện bước Newton khi bước đó rơi vào trong khoảng, và chia đôi khoảng trong trường hợp ngược lại.

::: algorithm alg:sdist-quantile (Tìm điểm bằng các bước Newton trong một khoảng kẹp)
Đầu vào: một hàm liên tục tăng $g$ trên $[\ell, \infty)$ với $g(\ell) \le 0$, đạo hàm $g'$ của nó và một điểm xuất phát $h > \ell$. Đầu ra: nghiệm $x$ của $g$.

1. Trong khi $g(h) < 0$: đặt $\ell = h$ và $h = 2h$. Đặt $x = \frac{\ell + h}{2}$.
2. Lặp lại:
3. | Tính $v = g(x)$. Nếu $v = 0$, trả về $x$. Nếu $v < 0$ thì đặt $\ell = x$, ngược lại đặt $h = x$.
4. | Đặt $x' = x - \frac{v}{g'(x)}$. Nếu $x'$ không nằm trong $(\ell, h)$, đặt $x' = \frac{\ell + h}{2}$.
5. | Nếu $|x' - x| \le 4 \cdot 10^{-16}|x'|$ hoặc $h - \ell \le 4 \cdot 10^{-16} h$, trả về $x'$. Ngược lại đặt $x = x'$.
:::

Với điểm trên $t_{k,\alpha}$, chương trình giải $g(x) = \alpha - \mathbb{P}(T > x) = 0$ trên $[0, \infty)$, với $g' = f_k$. Với $\chi^2$ và $F$, nó giải trên đuôi nhỏ hơn: với $\alpha = 10^{-10}$, phương trình $\mathbb{P}(V \le x) = 1 - 10^{-10}$ chỉ giữ được khoảng sáu chữ số của đuôi, vì $1 - 10^{-10}$ được lưu với sai số cỡ $10^{-16}$. Phương trình $\mathbb{P}(V > x) = 10^{-10}$ giữ được cả mười sáu chữ số. Gói `examples/P2/dist` xuất ra `UpperT`, `UpperChiSquared`, `UpperF` và `UpperZ`, các hàm phân vị `TQuantile`, `ChiSquaredQuantile` và `FQuantile`, và các hàm phân phối. Gói này cho $t_{10,0.025} = 2.2281388520$, $\chi^2_{1,0.05} = 3.8414588207$ và $F_{3,20,0.05} = 3.0983912121$. Các phép thử so sánh các điểm với các dạng đóng $t_{1,\alpha} = \cot(\pi\alpha)$, $\chi^2_{2,\alpha} = -2\ln\alpha$ và $F_{2,2,\alpha} = \frac{1 - \alpha}{\alpha}$, với $\alpha$ nhỏ đến $10^{-10}$, với sai số tương đối dưới $10^{-10}$.

::: check chk:sdist-f
1. Dùng $t_{20,0.025} = 2.086$ để tìm $F_{1,20,0.05}$.
2. Biết $F_{10,5,0.05} = 4.735$, tìm điểm $c$ với $\mathbb{P}(F < c) = 0.05$ cho $F \sim F(5, 10)$.
3. Cho $Y \sim \operatorname{Beta}(2, 3)$. $\frac{3Y}{2(1 - Y)}$ có phân phối $F$ nào?
:::

---
title: "Lời giải"
source: content/N8-fourier-analysis/04-series-at-work/solutions.md
source_hash: "d1f0648d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fwrk-examples
1. $\frac{\pi}{3} \cot \frac{\pi}{3} = \frac{\pi}{3\sqrt3} = 0.60460$. Một tam giác cạnh $s$ có $L = 3s$ và $A = \frac{\sqrt3}{4} s^2$, nên ta lại được $4\pi A/L^2 = \frac{\pi\sqrt3}{9} = 0.60460$.
2. Ba trong số chúng: $0.41421$, $0.24264$ và $0.07107$.
3. Chỉ có $\hat f(\pm 1) = \frac12$ là khác không, nên $u(\theta, t) = e^{-t} \cos\theta$.
:::

::: answer chk:fwrk-wirtinger
1. $\lVert \sin 2\theta \rVert_2^2 = \frac12$ và $f' = 2 \cos 2\theta$ có $\lVert f' \rVert_2^2 = 2$. Vậy $\frac12 \le 2$, và tỉ số của các chuẩn là $\frac12$.
2. Trung bình của nó là $1$, không phải $0$. Thật vậy, $\lVert f \rVert_2^2 = 1 + \frac12$ lớn hơn $\lVert f' \rVert_2^2 = \frac12$.
3. Với $\ell = 1$, hằng số là $\frac{1}{4\pi^2}$.
:::

::: answer chk:fwrk-isoperimetric
1. Chỉ có $c_{-1} = 1$ là khác không, nên $\mathcal{A}(z) = \pi \cdot (-1) \cdot 1 = -\pi$. Đường cong là đường tròn đơn vị được chạy theo chiều kim đồng hồ, và dấu ghi lại chiều chạy.
2. $z = (1 + \varepsilon) \cos\theta + i (1 - \varepsilon) \sin\theta$, với các bán trục $1 + \varepsilon$ và $1 - \varepsilon$. @eq:fwrk-area cho $\pi (1 - \varepsilon^2)$, tức là $\pi$ nhân với tích các bán trục.
3. Ở bước $n(n - 1) \ge 0$. Với $0 < n < 1$, tích này sẽ âm. Không có số nguyên nào nằm ngặt giữa $0$ và $1$.
:::

::: answer chk:fwrk-weyl
1. Các số hạng chỉ nhận mười giá trị $0, 0.1, \dots, 0.9$ modulo $1$. Khoảng $[0.01, 0.1)$ có độ dài $0.09$ nhưng không nhận số hạng nào, nên tỉ lệ là $0$.
2. Dùng điều kiện (3) của @thm:fwrk-weyl-criterion. Các trung bình cho $x_n + c$ bằng các trung bình cho $x_n$ nhân với $e^{2\pi i k c}$, số có giá trị tuyệt đối $1$, nên chúng vẫn tiến về $0$.
3. $\log_{10} 3 = 0.47712 \le 0.50515 < 0.60206 = \log_{10} 4$, nên chữ số là $3$. Thật vậy, $2^5 = 32$.
:::

::: answer chk:fwrk-heat
1. Ở đây $\hat f(0) = 2$ và $\hat f(\pm 1) = \pm \frac{1}{2i}$, nên $u = 2 + e^{-t} \sin\theta$. Nó tiến về trung bình $2$.
2. Tại một điểm cực đại bên trong của chính $u$, ta chỉ biết $u_t \ge 0$ và $u_{\theta\theta} \le 0$. Điều này phù hợp với $u_t = u_{\theta\theta}$ khi cả hai đều triệt tiêu, nên không có mâu thuẫn. Số hạng $-\varepsilon t$ làm cho $v_t - v_{\theta\theta} = -\varepsilon$ âm ngặt.
:::

::: answer chk:fwrk-heat-kernel
1. $\hat H_t(n) = e^{-n^2 t}$. Theo @thm:fser-convolution, $H_s * H_t$ có các hệ số $e^{-n^2 s} e^{-n^2 t} = e^{-n^2 (s + t)}$. Hai vế liên tục và có cùng các hệ số, nên chúng bằng nhau theo @thm:fser-uniqueness.
2. Chứng minh dùng $1 - \cos\theta \ge 1 - \cos\delta$ trên phần đuôi, và bỏ đi tích phân trên $|\theta| < \delta$. Cả hai bước đều cần hàm dưới dấu tích phân không âm. Chúng cũng cho phần đuôi của $|H_t|$, như @def:fejr-good-kernel đòi hỏi, chỉ vì $|H_t| = H_t$.
3. $\cos 2\theta$ có các hệ số $\frac12$ tại $\pm 2$, nên $H_t * f = e^{-4t} \cos 2\theta$.
:::

::: answer chk:fwrk-nowhere
1. Theo @eq:fwrk-vallee-poussin với $N = 2$, $\hat T_2(n) = 1$ khi $|n| \le 3$, rồi bằng $\frac23$, $\frac13$ và $0$ khi $|n| = 4, 5, 6$, và bằng $0$ sau đó. Vậy $T_2(0) = \sum_n \hat T_2(n) = 7 + 2 = 9$. Theo @prop:fejr-fejer-formula, $F_N(0) = N + 1$, và $2 F_5(0) - F_2(0) = 12 - 3 = 9$.
2. Các tần số $m$ với $b^n < |m| < 2b^n$. Chuỗi của $g$ không có tần số nào ở đó, vì $b^{n+1} \ge 2b^n$. Vậy các thừa số này chỉ gặp các hệ số bằng không.
3. Hai cận $C_1 (1 + b) n (ab)^{-n}$ và $2 C_1 n (ab)^{-n}$ tăng lên, và không cho mâu thuẫn nào. N3 chỉ ra rằng khi đó chuỗi các đạo hàm hội tụ đều, và $W$ khả vi tại mọi điểm.
:::

## Bài tập

::: solution exr:fwrk-ellipse
1. $2 \cos\theta + i \sin\theta = \frac32 e^{i\theta} + \frac12 e^{-i\theta}$, nên $c_1 = \frac32$, $c_{-1} = \frac12$, và các hệ số khác bằng $0$. Khi đó $A = \pi (\frac94 - \frac14) = 2\pi$.
2. $\frac{1}{2\pi} \int |z'|^2 = \frac94 + \frac14 = \frac52$. Theo bất đẳng thức Cauchy-Schwarz, $L = \int |z'| \le \sqrt{2\pi} \big( \int |z'|^2 \big)^{1/2} = 2\pi \sqrt{5/2} = 9.93459$. Dấu bằng sẽ đòi hỏi tốc độ hằng, nhưng $|z'|^2 = 4 \sin^2\theta + \cos^2\theta$ thay đổi.
3. $4\pi A/L^2 = 8\pi^2/9.68845^2 = 0.84117$, nhỏ hơn $1$, đúng như @thm:fwrk-isoperimetric khẳng định.
:::

::: solution exr:fwrk-third
Các số $e^{2\pi i k n/3}$ lặp lại với chu kỳ $3$ theo $n$. Nếu $3$ chia hết $k$, chúng đều bằng $1$, và các trung bình bằng $1$. Ngược lại, tổng của chúng trên một chu kỳ là $1 + \omega + \omega^2 = 0$ với $\omega = e^{2\pi i k/3} \ne 1$, nên các trung bình với $N = 3, 6, 9, \dots$ bằng $0$. Điều kiện (3) không thỏa mãn đúng với các bội khác không của $3$. Các phần lẻ là $0$, $\frac13$ và $\frac23$, và khoảng $[0.1, 0.3)$ không chứa số nào trong chúng.
:::

::: solution exr:fwrk-cos3
Chỉ có $\hat f(\pm 3) = \frac12$ là khác không, nên $u = e^{-9t} \cos 3\theta$, với giá trị lớn nhất $e^{-9t}$. Giá trị này nhỏ hơn $0.01$ khi $t > \frac{\log 100}{9} = 0.51169$. Với $\cos\theta$, nghiệm là $e^{-t} \cos\theta$, và cần $t > \log 100 = 4.60517$, lâu gấp chín lần. Các sóng nhanh tắt nhanh.
:::

::: solution exr:fwrk-digit-seven
Như trong chứng minh của @cor:fwrk-benford, $2^n$ bắt đầu bằng $7$ đúng khi phần lẻ của $n \log_{10} 2$ nằm trong $[\log_{10} 7, \log_{10} 8)$. Theo @thm:fwrk-equidistribution, tỉ lệ tiến về $\log_{10} \frac87 = 0.05799$. Với $n \ge 4$, $2^n$ bắt đầu bằng $12$ đúng khi $2^n = y \cdot 10^m$ với $1.2 \le y < 1.3$. Điều này xảy ra khi phần lẻ nằm trong $[\log_{10} 1.2, \log_{10} 1.3)$, và giới hạn là $\log_{10} \frac{13}{12} = 0.03476$.
:::

::: solution exr:fwrk-deltoid
1. $c_1 = 2$ và $c_{-2} = 1$, nên $A = \pi (1 \cdot 4 + (-2) \cdot 1) = 2\pi$.
2. $z' = 2i (e^{i\theta} - e^{-2i\theta}) = 2i e^{-i\theta/2} (e^{3i\theta/2} - e^{-3i\theta/2}) = -4 e^{-i\theta/2} \sin \frac{3\theta}{2}$, nên $|z'| = 4 |\sin \frac{3\theta}{2}|$. Hàm $|\sin \frac{3\theta}{2}|$ có chu kỳ $\frac{2\pi}{3}$, và tích phân của nó trên một chu kỳ là $\frac23 \int_0^\pi \sin u \, du = \frac43$. Vậy $L = 4 \cdot 3 \cdot \frac43 = 16$.
3. $4\pi A/L^2 = 8\pi^2/256 = \frac{\pi^2}{32} = 0.30843$. Chứng minh cần vận tốc khác không để tham số hóa theo độ dài cung $\gamma$ thuộc lớp $C^1$. Tại một điểm lùi, vectơ tiếp tuyến đơn vị đổi chiều, nên ở đây $\gamma$ chỉ liên tục và thuộc lớp $C^1$ từng khúc. Như vậy là đủ. Các chứng minh của @prop:fwrk-area và @eq:fwrk-deficit vẫn đúng cho các đường cong liên tục thuộc lớp $C^1$ từng khúc như $z$, với định lý Green của N2 (@thm:green-general) cho diện tích.
:::

::: solution exr:fwrk-wirtinger-neumann
Đặt $F(x) = f(|x|)$ trên $[-\pi, \pi]$ và thác triển với chu kỳ $2\pi$. Hai nửa khớp nhau tại $0$, và các giá trị tại $\pm\pi$ đều bằng $f(\pi)$. Vậy $F$ liên tục trên $\mathbb{T}$ và thuộc lớp $C^1$ từng khúc, có thể có điểm gãy tại $0$ và tại $\pi$. Trung bình của nó là $\frac1\pi \int_0^\pi f = 0$. Các tích phân của $F^2$ và $(F')^2$ trên $[-\pi, \pi]$ gấp đôi các tích phân của $f^2$ và $(f')^2$ trên $[0, \pi]$, và @thm:fwrk-wirtinger cho bất đẳng thức. Trong trường hợp dấu bằng $F = a \cos x + b \sin x$, và $F$ chẵn, nên $b = 0$ và $f = a \cos x$. Với các đầu mút bằng không, hằng số cũng là $1$, nhưng hàm cực trị là $\sin x$. Trên $[0, \pi]$, các hàm $\cos nx$ là các hàm riêng ứng với điều kiện $f'(0) = f'(\pi) = 0$, và điều kiện trung bình loại bỏ $\cos 0x$.
:::

::: solution exr:fwrk-squares
1. Cho $x_n = n^2 \alpha$ và $h \ge 1$. Khi đó $x_{n+h} - x_n = 2h\alpha \, n + h^2 \alpha$. Số $2h\alpha$ là vô tỉ, nên $2h\alpha \, n$ phân bố đều modulo $1$ theo @thm:fwrk-equidistribution. Theo phần 2 của @chk:fwrk-weyl, phép dịch của nó đi $h^2 \alpha$ cũng vậy. Định lý van der Corput cho khẳng định.
2. Gọi $P(d)$ là mệnh đề: với mọi đa thức thực $p$ bậc $d$ có hệ số cao nhất vô tỉ, $p(n)$ phân bố đều modulo $1$. Bước cơ sở $d = 1$: $p(n) = \alpha n + \beta$, phân bố đều theo @thm:fwrk-equidistribution và phần 2 của @chk:fwrk-weyl, như trong phần 1. Bước quy nạp: giả sử $P(d)$, và cho $p$ có bậc $d + 1$ và hệ số cao nhất $\alpha$. Với $h \ge 1$, $p(n + h) - p(n)$ là một đa thức theo $n$ bậc $d$ với hệ số cao nhất $(d + 1) h \alpha$, là số vô tỉ. Theo $P(d)$, các hiệu này phân bố đều, và định lý van der Corput cho $P(d + 1)$.
:::

::: solution exr:fwrk-log
Phần lẻ của $\log n$ nằm trong $[0, \frac12)$ đúng khi $e^j \le n < e^{j + 1/2}$ với một số nguyên $j \ge 0$. Khoảng này chứa $e^{j + 1/2} - e^j + r_j$ số nguyên, với $|r_j| \le 1$.

1. Với $N = \lfloor e^M \rfloor$, các khoảng với $j = 0, \dots, M - 1$ được tính, vì $N < e^M$. Vậy $c(N) = (\sqrt e - 1) \frac{e^M - 1}{e - 1} + O(M)$, và $N = e^M + O(1)$. Do đó $c(N)/N \to \frac{\sqrt e - 1}{e - 1} = \frac{1}{1 + \sqrt e} = 0.37754$.
2. Với $N = \lfloor e^{M + 1/2} \rfloor$, các khoảng với $j = 0, \dots, M$ được tính, khoảng cuối cùng sai khác $O(1)$. Vậy $c(N) = (\sqrt e - 1) \frac{e^{M+1} - 1}{e - 1} + O(M)$, và $c(N)/N \to \frac{(\sqrt e - 1) \sqrt e}{e - 1} = \frac{\sqrt e}{1 + \sqrt e} = 0.62246$. Hai giới hạn khác nhau, nên $c(N)/N$ không có giới hạn, và nói riêng không có giới hạn $\frac12$.
:::

::: solution exr:fwrk-energy
1. Theo @thm:fser-convolution, $u(\cdot, t)$ có các hệ số $e^{-n^2 t} \hat f(n)$. Theo đẳng thức Parseval, $\lVert u(\cdot, t) - \hat f(0) \rVert_2^2 = \sum_{n \ne 0} e^{-2n^2 t} |\hat f(n)|^2 \le e^{-2t} \sum_{n \ne 0} |\hat f(n)|^2 = e^{-2t} \lVert f - \hat f(0) \rVert_2^2$.
2. $\lVert u(\cdot, t) \rVert_2^2 = \sum_n e^{-2n^2 t} |\hat f(n)|^2$. Với $t \ge t_0 > 0$, các đạo hàm $-2n^2 e^{-2n^2 t} |\hat f(n)|^2$ bị chặn bởi các số khả tổng $2n^2 e^{-2n^2 t_0} \lVert f \rVert_2^2$. Vậy chuỗi các đạo hàm hội tụ đều theo @thm:weierstrass-m-test, và @thm:uniform-limit-derivative cho phép lấy đạo hàm từng số hạng, và đạo hàm là $-2 \sum n^2 e^{-2n^2 t} |\hat f(n)|^2 = -2 \lVert u_\theta \rVert_2^2$. Đặt $v = u - \hat f(0)$. Hàm này có trung bình $0$ và $v_\theta = u_\theta$, và $\lVert v \rVert_2^2 = \lVert u \rVert_2^2 - |\hat f(0)|^2$. Bất đẳng thức Wirtinger cho $\frac{d}{dt} \lVert v \rVert_2^2 = -2 \lVert v_\theta \rVert_2^2 \le -2 \lVert v \rVert_2^2$. Vậy $e^{2t} \lVert v(\cdot, t) \rVert_2^2$ giảm trên $(0, \infty)$. Khi $s \to 0$, $\lVert v(\cdot, s) \rVert_2^2 = \sum_{n \ne 0} e^{-2n^2 s} |\hat f(n)|^2 \to \lVert f - \hat f(0) \rVert_2^2$ theo định lý hội tụ đơn điệu, và điều này cho phần 1.
:::

::: solution exr:fwrk-block
Chứng minh của @thm:fwrk-nowhere chỉ ra $T_{b^n - 1} * g = s_n$ với mọi $n \ge 0$. Với $n \ge 1$, hiệu là $s_n - s_{n-1} = a^n \cos(b^n \theta)$. Tổng quát, tích chập từng số hạng cho $T_N * g = \sum_k a^k \hat T_N(b^k) \cos(b^k \theta)$. Theo @eq:fwrk-vallee-poussin, $\hat T_N(b^k)$ bằng $1$ khi $b^k \le N + 1$, bằng $0$ khi $b^k \ge 2N + 2$, và nằm ngặt giữa $0$ và $1$ khi $N + 1 < b^k < 2N + 2$. Nếu không có lũy thừa nào của $b$ nằm trong $(N + 1, 2N + 2)$ thì $T_N * g = s_m$ với $b^m \le N + 1 < b^{m+1}$. Nếu $b^k$ nằm ở đó, hệ số của $T_N * g$ tại $b^k$ là $\frac12 a^k \hat T_N(b^k)$. Hệ số này không bằng $0$ cũng không bằng $\frac12 a^k$, nên theo @thm:fser-uniqueness, $T_N * g$ không phải là tổng riêng nào.
:::

::: solution exr:fwrk-discrete-wirtinger
1. Cho $\omega = e^{2\pi i/n}$ và $X_m = \sum_{k} x_k \omega^{-km}$ với $m = 0, \dots, n - 1$. Đẳng thức Parseval rời rạc là $\sum_k |x_k|^2 = \frac1n \sum_m |X_m|^2$, và $X_0 = \sum_k x_k = 0$. Các hiệu $y_k = x_{k+1} - x_k$ có $Y_m = (\omega^m - 1) X_m$, và $|\omega^m - 1|^2 = 4 \sin^2 \frac{\pi m}{n}$. Với $1 \le m \le n - 1$, đại lượng này ít nhất là $4 \sin^2 \frac{\pi}{n}$, nên $\sum_k y_k^2 = \frac1n \sum_{m \ge 1} 4 \sin^2 \frac{\pi m}{n} |X_m|^2 \ge 4 \sin^2 \frac{\pi}{n} \sum_k x_k^2$. Dấu bằng xảy ra đúng khi $X_m = 0$ với $m \ne 1, n - 1$, tức là $x_k = a \cos \frac{2\pi k}{n} + b \sin \frac{2\pi k}{n}$.
2. Đặt $h = \frac{2\pi}{n}$, và trừ đi trung bình $\bar x$ của các $x_k$, đại lượng tiến về trung bình $0$ của $f$. Khi đó $\sum (x_{k+1} - x_k)^2$ gần với $h \int f'^2$, và $4 \sin^2 \frac{\pi}{n} \sum (x_k - \bar x)^2$ gần với $h^2 \cdot \frac1h \int f^2$. Chia cho $h$ và cho $n \to \infty$: $\int f'^2 \ge \int f^2$, vì $4 \sin^2(\pi/n)/h^2 \to 1$.
:::

::: solution exr:fwrk-stability
1. Với số nguyên $n \ge 2$, $n(n - 1) \ge 2 \cdot 1$. Với $n \le -1$, $n(n - 1) = |n| (|n| + 1) \ge 2$. Theo @eq:fwrk-deficit, $\sum_{n \ne 0, 1} |c_n|^2 \le \frac12 \sum_n (n^2 - n) |c_n|^2 = \frac{L^2 - 4\pi A}{8\pi^2}$.
2. $\frac{1}{n(n - 1)} = \frac{1}{n - 1} - \frac1n$, và tổng trên $n \ge 2$ rút gọn thành $1$. Với $n = -m \le -1$, $\frac{1}{n(n - 1)} = \frac{1}{m(m + 1)}$, và tổng trên $m \ge 1$ cũng bằng $1$.
3. Theo bất đẳng thức Cauchy-Schwarz và các phần 1 và 2,
$$ \sum_{n \ne 0, 1} |c_n| \le \Big( \sum_{n \ne 0, 1} (n^2 - n) |c_n|^2 \Big)^{1/2} \Big( \sum_{n \ne 0, 1} \frac{1}{n^2 - n} \Big)^{1/2} = \Big( \frac{L^2 - 4\pi A}{4\pi^2} \Big)^{1/2} \sqrt2 . $$
Vậy các hệ số của $z$ khả tổng, và $z$ là tổng của chuỗi của nó theo @thm:fser-absolute-convergence. Do đó $|z(\theta) - c_0 - c_1 e^{i\theta}| \le \sum_{n \ne 0, 1} |c_n| \le \frac{1}{2\pi} \sqrt{2 (L^2 - 4\pi A)}$.
:::

::: solution exr:fwrk-two-dimensions
1. Chứng minh của @thm:fwrk-weyl-criterion vẫn áp dụng được. Các hộp suy ra các hàm liên tục có chu kỳ $1$ theo từng biến, nhờ tính liên tục đều và các hàm bậc thang trên một lưới các hộp. Các hàm liên tục suy ra các sóng. Từ các sóng đến các hàm liên tục, các tích $K_N(x, y) = F_N(2\pi x) F_N(2\pi y)$ không âm với trung bình $1$ trên $[0, 1)^2$, và khối lượng của chúng bên ngoài một lân cận của $(0, 0)$ tiến về $0$. Vậy $K_N * f \to f$ đều, như trong chứng minh của @thm:fejr-good-kernel, và $K_N * f$ là một đa thức lượng giác hai biến. Từ các hàm liên tục đến các hộp, kẹp hàm chỉ thị của $[a, b) \times [c, d)$ giữa các tích $g_-(x) h_-(y)$ và $g_+(x) h_+(y)$ của các hàm một chiều trong chứng minh, tất cả đều nhận giá trị trong $[0, 1]$.
2. Nếu $(k, l) \ne (0, 0)$ thì $k\alpha + l\beta$ là số vô tỉ, vì nếu không thì $1$, $\alpha$, $\beta$ sẽ phụ thuộc tuyến tính. Các trung bình của $e^{2\pi i n (k\alpha + l\beta)}$ là tổng cấp số nhân và tiến về $0$ theo @eq:fwrk-geometric.
3. Với $k = 1$ và $l = -1$, $n\sqrt2 - n(\sqrt2 + 1) = -n$ là số nguyên, nên mọi số hạng đều bằng $1$ và các trung bình bằng $1$. Các điểm nằm trên đường thẳng $y = x$ modulo $1$.
:::

::: solution exr:fwrk-backward
1. Các hệ số $a_n(t)$ của $u(\cdot, t)$ phải thỏa mãn $a_n' = n^2 a_n$, vì $-u_{\theta\theta}$ có các hệ số $n^2 a_n$. Với $a_n(0) = \hat f(n)$, điều này cho $a_n(t) = e^{n^2 t} \hat f(n)$.
2. $|f_N| \le \frac1N$, nên $f_N \to 0$ đều. Nghiệm ngược là $\frac1N e^{N^2 t} \cos N\theta$, với giá trị lớn nhất $\frac1N e^{N^2}$ tại $t = 1$. Những thay đổi nhỏ của dữ liệu gây ra những thay đổi khổng lồ của nghiệm.
3. Đặt $g = u(\cdot, T)$. Theo phần 1, $\hat g(n) = e^{n^2 T} \hat f(n)$, và $|\hat g(n)| \le \lVert g \rVert_2$ theo bất đẳng thức Bessel. Vậy $|\hat f(n)| \le \lVert g \rVert_2 e^{-n^2 T}$. Khi đó $\sum |n|^k |\hat f(n)| < \infty$ với mọi $k$. Vậy $f$, một nhiệt độ ban đầu liên tục, là tổng của chuỗi của nó theo @thm:fser-absolute-convergence, và theo @thm:uniform-limit-derivative chuỗi có thể được lấy đạo hàm từng số hạng bao nhiêu lần cũng được. Với $|\theta|$, các hệ số $-\frac{2}{\pi n^2}$ với $n$ lẻ không phải là $O(e^{-n^2 T})$, và thật vậy $|\theta|$ không có đạo hàm tại $0$.
:::

::: solution exr:fwrk-weyl-differencing
1. Khai triển $\big| \sum_n u_n \big|^2 = \sum_{n, m} u_n \overline{u_m}$. Các số hạng với $n = m$ cho $\sum |u_n|^2 \le N$. Các số hạng với $n - m = h \ne 0$ cho $\sum_{h=1}^{N-1} 2 \operatorname{Re} \sum_{m=1}^{N-h} u_{m+h} \overline{u_m}$, và mỗi phần thực không vượt quá giá trị tuyệt đối.
2. $u_{n+h} \overline{u_n} = e^{2\pi i k ((n + h)^2 - n^2) \alpha} = e^{2\pi i k h^2 \alpha} r^n$ với $r = e^{4\pi i k h \alpha}$. Tổng bên trong có nhiều nhất $N$ số hạng có giá trị tuyệt đối $1$. Vì $r \ne 1$, nó không vượt quá $\frac{2}{|1 - r|} = \frac{1}{|\sin 2\pi k h \alpha|}$.
3. Cho $0 < \delta \le 1$ và $c = \frac1\pi \arcsin \delta$. Khi đó $|\sin 2\pi k h \alpha| < \delta$ đúng khi phần lẻ của $2kh\alpha$ nằm trong $[0, c) \cup (1 - c, 1)$, không kể các đầu mút. Theo @thm:fwrk-equidistribution cho số vô tỉ $2k\alpha$, tỉ lệ các $h \le N$ như vậy tiến về $2c$, và đại lượng này tiến về $0$ cùng với $\delta$. Chặn các $h$ xấu bởi $N$ và các số còn lại bởi $\frac1\delta$. Phần 1 cho $\frac{1}{N^2} \big| \sum_{n \le N} u_n \big|^2 \le \frac1N + 2 \cdot \frac{\#\{\text{chỉ số xấu } h\}}{N} + \frac{2}{N\delta}$. Giới hạn trên không vượt quá $4c$ với mọi $\delta$, nên các trung bình tiến về $0$, và @thm:fwrk-weyl-criterion áp dụng được.
:::

::: solution exr:fwrk-hurwitz
1. Tốc độ là $\frac{L}{2\pi}$, nên $\frac{1}{2\pi} \int (x'^2 + y'^2) = \frac{L^2}{4\pi^2}$. Đẳng thức Parseval cho chuỗi thực cho $\frac{1}{2\pi} \int x'^2 = \frac12 \sum n^2 (a_n^2 + b_n^2)$, và tương tự cho $y'$. Với diện tích, $A = \int x y' \, d\theta$ theo @prop:area-line-integral. Hàm $y'$ có hệ số $n d_n$ của $\cos n\theta$ và $-n c_n$ của $\sin n\theta$, và đẳng thức phân cực cho $\frac{1}{2\pi} \int x y' = \frac12 \sum n (a_n d_n - b_n c_n)$.
2. Khai triển vế phải. Các bình phương cho $n^2 (a_n^2 + b_n^2) - 2n (a_n d_n - b_n c_n) + c_n^2 + d_n^2$, và số hạng cuối cộng thêm $(n^2 - 1)(c_n^2 + d_n^2)$. Tổng là $n^2 (a_n^2 + b_n^2 + c_n^2 + d_n^2) - 2n (a_n d_n - b_n c_n)$, và phần 1 cho $L^2 - 4\pi A$.
3. Dấu bằng buộc $c_n = d_n = 0$ với $n \ge 2$, rồi $a_n = b_n = 0$ với $n \ge 2$, và $d_1 = a_1$, $c_1 = -b_1$. Khi đó $x = \frac{a_0}{2} + a_1 \cos\theta + b_1 \sin\theta$ và $y = \frac{c_0}{2} - b_1 \cos\theta + a_1 \sin\theta$, một đường tròn. Trong @eq:fwrk-deficit, cùng các điều kiện đó được viết là $c_n = 0$ với $n \ne 0, 1$. Dạng phức cần một số hạng cho mỗi $n$, dạng thực cần ba bình phương.
:::

::: solution exr:fwrk-counts-compute
1. Các số đếm là $501$ và $500002$. Phép kiểm tra bằng số nguyên của Mục 4.4 đếm các $n$ mà $\lfloor 2n\sqrt2 \rfloor = \lfloor \sqrt{8n^2} \rfloor$ là số chẵn, với một căn bậc hai nguyên chính xác, và cho cùng các số đó.
2. Các độ lệch là $0.0147186$, $0.0016944$, $0.000264698$, $3.17697 \cdot 10^{-5}$ và $3.76123 \cdot 10^{-6}$. Các giá trị của $N D_N / \log N$ là $0.3196$, $0.2453$, $0.2874$, $0.2759$ và $0.2722$. Chúng vẫn bị chặn: với $\sqrt2$, có liên phân số $[1; 2, 2, \dots]$, độ lệch có cấp $\log N / N$ [@kuipers1974, Chapter 2].
:::

::: solution exr:fwrk-lean
Bổ đề của Mathlib cho hệ số của $f$ kèm số hạng biên $f(b) - f(a)$. Giả thiết $f(b) = f(a)$ loại bỏ số hạng này, và `field_simp` khử các mẫu số, dùng $n \ne 0$ và $\pi \ne 0$.

```lean
import Mathlib.Analysis.Fourier.AddCircle

open Complex Real Set MeasureTheory
open scoped Interval

example {a b : ℝ} (hab : a < b) {f f' : ℝ → ℂ} {n : ℤ} (hn : n ≠ 0)
    (hf : ∀ x, x ∈ [[a, b]] → HasDerivAt f (f' x) x)
    (hf' : IntervalIntegrable f' volume a b) (hper : f b = f a) :
    fourierCoeffOn hab f n = (b - a) / (2 * π * I * n) * fourierCoeffOn hab f' n := by
  have hn' : (n : ℂ) ≠ 0 := Int.cast_ne_zero.mpr hn
  have hpi : (π : ℂ) ≠ 0 := ofReal_ne_zero.mpr pi_ne_zero
  rw [fourierCoeffOn_of_hasDerivAt hab hn hf hf', hper, sub_self, mul_zero, zero_sub]
  field_simp
```

Với $b - a = 2\pi$, thừa số là $\frac{1}{in}$, chính là quy tắc $\widehat{f'}(n) = in \hat f(n)$ được giải theo $\hat f(n)$. Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

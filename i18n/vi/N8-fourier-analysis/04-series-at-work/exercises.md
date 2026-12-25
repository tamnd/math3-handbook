---
title: "Bài tập"
source: content/N8-fourier-analysis/04-series-at-work/exercises.md
source_hash: "265c6ee2"
translator: agent
reviewed_by: ""
---

::: exercise exr:fwrk-ellipse {level=1}
Cho $z(\theta) = 2 \cos\theta + i \sin\theta$, elip với các bán trục $2$ và $1$.

1. Tìm các hệ số $c_n$ của $z$, và diện tích $A$ từ @eq:fwrk-area.
2. Tìm $\frac{1}{2\pi} \int_{-\pi}^{\pi} |z'|^2$ từ @eq:fwrk-area, và suy ra $L \le 2\pi \sqrt{5/2} = 9.93459$ bằng bất đẳng thức Cauchy-Schwarz. Vì sao đây không phải là một đẳng thức?
3. Độ dài là $L = 9.68845$. Tính $4\pi A/L^2$, và kiểm tra @thm:fwrk-isoperimetric.
:::

::: exercise exr:fwrk-third {level=1}
Cho $\alpha = \frac13$. Tính các trung bình $\frac1N \sum_{n=1}^{N} e^{2\pi i k n \alpha}$ với $N = 3, 6, 9, \dots$ và mọi số nguyên $k$. Với những $k$ nào thì điều kiện (3) của @thm:fwrk-weyl-criterion không thỏa mãn? Tìm một khoảng có độ dài $\frac15$ không chứa phần lẻ nào của $n/3$.
:::

::: exercise exr:fwrk-cos3 {level=1}
Tìm nghiệm của phương trình truyền nhiệt trên đường tròn xuất phát từ $f(\theta) = \cos 3\theta$. Sau thời gian bao lâu thì giá trị lớn nhất của nó nhỏ hơn $0.01$? So sánh với trường hợp xuất phát từ $\cos\theta$.
:::

::: exercise exr:fwrk-digit-seven {level=1}
Tìm giới hạn của tỉ lệ các $n \le N$ mà $2^n$ bắt đầu bằng chữ số $7$. Tìm giới hạn của tỉ lệ khi $2^n$ bắt đầu bằng hai chữ số $12$.
:::

::: exercise exr:fwrk-deltoid {level=2}
Cho $z(\theta) = 2 e^{i\theta} + e^{-2i\theta}$, một đường cong có ba điểm lùi.

1. Tìm diện tích có hướng của nó từ @eq:fwrk-area.
2. Chứng minh rằng $|z'(\theta)| = 4 |\sin \frac{3\theta}{2}|$, và tìm độ dài $L$ của nó.
3. Tính $4\pi A/L^2$. Vận tốc triệt tiêu tại các điểm lùi. Bước nào của chứng minh @thm:fwrk-isoperimetric cần một vận tốc không triệt tiêu, và vì sao bất đẳng thức vẫn đúng ở đây?
:::

::: exercise exr:fwrk-wirtinger-neumann {level=2}
Cho $f$ thuộc lớp $C^1$ trên $[0, \pi]$ với $\int_0^\pi f = 0$. Thác triển $f$ thành một hàm chẵn có chu kỳ $2\pi$, và chứng minh rằng $\int_0^\pi f^2 \le \int_0^\pi (f')^2$. Tìm các trường hợp dấu bằng, và so sánh với @prop:fwrk-wirtinger-interval, nơi các đầu mút bằng $0$ thay vào đó.
:::

::: exercise exr:fwrk-squares {level=2}
Định lý hiệu của van der Corput nói rằng: nếu với mọi số nguyên $h \ge 1$ dãy $x_{n+h} - x_n$ phân bố đều modulo $1$ thì $x_n$ cũng vậy [@kuipers1974, Chapter 1]. Hãy thừa nhận định lý này.

1. Chứng minh rằng $n^2 \alpha$ phân bố đều modulo $1$ với $\alpha$ vô tỉ. Dùng @chk:fwrk-weyl.
2. Chứng minh bằng quy nạp theo $d \ge 1$ rằng $p(n)$ phân bố đều modulo $1$ khi $p$ là một đa thức thực bậc $d$ có hệ số cao nhất vô tỉ. Phát biểu bước cơ sở và bước quy nạp.
:::

::: exercise exr:fwrk-log {level=2}
Cho $x_n = \log n$, lôgarit tự nhiên. Gọi $c(N)$ là số các $n \le N$ có phần lẻ $\log n - \lfloor \log n \rfloor$ nằm trong $[0, \frac12)$.

1. Chứng minh rằng $c(N)/N \to \frac{1}{1 + \sqrt e} = 0.37754$ dọc theo $N = \lfloor e^M \rfloor$, $M = 1, 2, \dots$
2. Chứng minh rằng $c(N)/N \to \frac{\sqrt e}{1 + \sqrt e} = 0.62246$ dọc theo $N = \lfloor e^{M + 1/2} \rfloor$. Kết luận rằng $\log n$ không phân bố đều modulo $1$.
:::

::: exercise exr:fwrk-energy {level=2}
Cho $f \in L^2(\mathbb{T})$ và $u(\cdot, t) = H_t * f$.

1. Chứng minh bằng đẳng thức Parseval rằng $\lVert u(\cdot, t) - \hat f(0) \rVert_2 \le e^{-t} \lVert f - \hat f(0) \rVert_2$.
2. Với $t > 0$, chứng minh rằng $\frac{d}{dt} \lVert u(\cdot, t) \rVert_2^2 = -2 \lVert u_\theta(\cdot, t) \rVert_2^2$, và dùng @thm:fwrk-wirtinger để đưa ra một chứng minh thứ hai cho phần 1.
:::

::: exercise exr:fwrk-block {level=2}
Cho $g(\theta) = \sum_{k \ge 0} a^k \cos(b^k \theta)$ với $0 < a < 1$ và một số nguyên $b \ge 2$. Chứng minh rằng $(T_{b^n - 1} - T_{b^{n-1} - 1}) * g = a^n \cos(b^n \theta)$ với $n \ge 1$. Chứng minh rằng $T_N * g$ là một tổng riêng của chuỗi của $g$ đúng khi khoảng $(N + 1, 2N + 2)$ không chứa lũy thừa nào của $b$.
:::

::: exercise exr:fwrk-discrete-wirtinger {level=3}
Cho $n \ge 3$, và cho $x_0, \dots, x_{n-1}$ là các số thực với $\sum_k x_k = 0$. Đặt $x_n = x_0$.

1. Dùng biến đổi Fourier rời rạc, chứng minh rằng $\sum_{k=0}^{n-1} (x_{k+1} - x_k)^2 \ge 4 \sin^2 \frac{\pi}{n} \sum_{k=0}^{n-1} x_k^2$. Tìm các trường hợp dấu bằng.
2. Lấy $x_k = f(2\pi k/n)$ với một hàm $f$ thuộc lớp $C^1$ có chu kỳ $2\pi$ và trung bình $0$. Cho $n \to \infty$ và tìm lại @thm:fwrk-wirtinger, giả sử rằng các tổng hội tụ về các tích phân.
:::

::: exercise exr:fwrk-stability {level=3}
Cho $C$, $L$, $A$ và $z$ như trong chứng minh của @thm:fwrk-isoperimetric.

1. Chứng minh rằng $n^2 - n \ge 2$ với mọi số nguyên $n \ne 0, 1$, và suy ra $\sum_{n \ne 0, 1} |c_n|^2 \le (L^2 - 4\pi A)/(8\pi^2)$.
2. Chứng minh rằng $\sum_{n \ne 0, 1} \frac{1}{n^2 - n} = 2$.
3. Chứng minh rằng $|z(\theta) - c_0 - c_1 e^{i\theta}| \le \frac{1}{2\pi} \sqrt{2 (L^2 - 4\pi A)}$ với mọi $\theta$. Vậy một đường cong có độ hụt nhỏ thì gần đều với một đường tròn.
:::

::: exercise exr:fwrk-two-dimensions {level=3}
Một dãy điểm $(x_n, y_n)$ của mặt phẳng được gọi là phân bố đều modulo $1$ nếu với mọi hộp $[a, b) \times [c, d) \subset [0, 1)^2$, tỉ lệ các $n \le N$ có các phần lẻ nằm trong hộp tiến về $(b - a)(d - c)$.

1. Chứng minh dạng tương tự của @thm:fwrk-weyl-criterion với các trung bình của $e^{2\pi i (k x_n + l y_n)}$, $(k, l) \ne (0, 0)$. Để có tính trù mật của các đa thức lượng giác hai biến, hãy dùng các tích $F_N(2\pi x) F_N(2\pi y)$ làm nhân tốt.
2. Cho $1$, $\alpha$ và $\beta$ độc lập tuyến tính trên $\mathbb{Q}$. Chứng minh rằng $(n\alpha, n\beta)$ phân bố đều modulo $1$.
3. Chứng minh rằng $(n\sqrt2, n(\sqrt2 + 1))$ không phân bố đều.
:::

::: exercise exr:fwrk-backward {level=3}
Phương trình truyền nhiệt ngược $u_t = -u_{\theta\theta}$ hỏi về nhiệt độ trong quá khứ.

1. Chứng minh rằng một nghiệm có dạng @eq:fwrk-heat-series sẽ cần các hệ số $e^{n^2 t} \hat f(n)$.
2. Cho $f_N(\theta) = \frac1N \cos N\theta$. Chứng minh rằng $f_N \to 0$ đều, trong khi các nghiệm ngược tại $t = 1$ có giá trị lớn nhất là $\frac1N e^{N^2}$.
3. Giả sử tồn tại một nghiệm với $u(\cdot, T) \in L^2(\mathbb{T})$ với một $T > 0$ nào đó. Chứng minh rằng $\hat f(n) = O(e^{-n^2 T})$, do đó $f$ có đạo hàm mọi cấp. Kết luận rằng với $f(\theta) = |\theta|$ trên $[-\pi, \pi]$ không có nghiệm ngược.
:::

::: exercise exr:fwrk-weyl-differencing {level=4 source=weyl1916}
Bài báo năm 1916 của Weyl chặn một tổng các số có giá trị tuyệt đối $1$ bởi các tổng của tích của chúng với các phép dịch.

1. Cho $|u_n| \le 1$. Chứng minh rằng $\big| \sum_{n=1}^{N} u_n \big|^2 \le N + 2 \sum_{h=1}^{N-1} \big| \sum_{n=1}^{N - h} u_{n+h} \overline{u_n} \big|$.
2. Cho $\alpha$ vô tỉ, $k \ne 0$ và $u_n = e^{2\pi i k n^2 \alpha}$. Chứng minh rằng các tổng bên trong là tổng cấp số nhân, với giá trị tuyệt đối không vượt quá $\min\big( N, 1/|\sin 2\pi k h \alpha| \big)$.
3. Cho $\delta > 0$, dùng @thm:fwrk-equidistribution để chứng minh rằng tỉ lệ các $h \le N$ với $|\sin 2\pi k h \alpha| < \delta$ tiến về một giới hạn, và giới hạn này tiến về $0$ cùng với $\delta$. Suy ra rằng $n^2 \alpha$ phân bố đều modulo $1$ mà không cần định lý van der Corput.
:::

::: exercise exr:fwrk-hurwitz {level=4 source=hurwitz1902}
Hurwitz viết chứng minh của mình bằng chuỗi thực. Cho một đường cong đóng đơn có độ dài $L$, bao một diện tích $A$, được chạy ngược chiều kim đồng hồ với tốc độ hằng trong thời gian $2\pi$, với $x = \frac{a_0}{2} + \sum_{n \ge 1} (a_n \cos n\theta + b_n \sin n\theta)$ và $y = \frac{c_0}{2} + \sum_{n \ge 1} (c_n \cos n\theta + d_n \sin n\theta)$.

1. Chứng minh rằng $L^2 = 2\pi^2 \sum_{n \ge 1} n^2 (a_n^2 + b_n^2 + c_n^2 + d_n^2)$ và $A = \pi \sum_{n \ge 1} n (a_n d_n - b_n c_n)$.
2. Suy ra đẳng thức Hurwitz $L^2 - 4\pi A = 2\pi^2 \sum_{n \ge 1} \big( (n a_n - d_n)^2 + (n b_n + c_n)^2 + (n^2 - 1)(c_n^2 + d_n^2) \big)$.
3. Tìm trường hợp dấu bằng từ đẳng thức này, và so sánh với @eq:fwrk-deficit.
:::

::: exercise exr:fwrk-counts-compute {level=2 compute=true}
Dùng chương trình của @alg:fwrk-equidistribution với $\alpha = \sqrt2$.

1. Đếm các phần lẻ của $n\sqrt2$, $n \le N$, nằm trong $[0, \frac12)$ với $N = 1000$ và $N = 10^6$. Kiểm tra các số đếm $501$ và $500002$ bằng số nguyên: phần lẻ của $n\sqrt2$ nằm trong $[0, \frac12)$ đúng khi $\lfloor 2n\sqrt2 \rfloor = \lfloor \sqrt{8n^2} \rfloor$ là số chẵn.
2. Sắp xếp các phần lẻ $x_{(1)} \le \dots \le x_{(N)}$ và tính $D_N = \max_i \max\big( \frac iN - x_{(i)}, x_{(i)} - \frac{i - 1}{N} \big)$ với $N = 10^2, 10^3, \dots, 10^6$. Đây là sai số lớn nhất của các số đếm trên các khoảng $[0, t)$. Lập bảng $N D_N / \log N$.
:::

::: exercise exr:fwrk-lean {level=2 lean=true}
Trong Lean với Mathlib, `fourierCoeffOn hab f n` là hệ số của $f$ trên một khoảng $[a, b]$, và `fourierCoeffOn_of_hasDerivAt` liên hệ các hệ số của $f$ và $f'$. Cho $f$ có đạo hàm $f'$ tại mọi điểm của $[a, b]$, cho $f'$ khả tích, và giả sử $f(b) = f(a)$. Với $n \ne 0$, hãy chứng minh `fourierCoeffOn hab f n = (b - a) / (2 * π * I * n) * fourierCoeffOn hab f' n`. Với $b - a = 2\pi$, đây là quy tắc $\widehat{f'}(n) = in \hat f(n)$ của @prop:fser-derivative, được dùng trong Mục 4.2 và 4.3.
:::

## Cùng trao đổi

- Chứng minh của Hurwitz dựa trên $n^2 \ge n$. Hãy giải thích cho một bạn học vì sao bất đẳng thức đơn giản này gánh toàn bộ định lý đẳng chu.
- Tiêu chuẩn Weyl đổi các khoảng lấy các sóng. Hãy thảo luận vì sao kiểm tra bằng sóng dễ hơn bằng khoảng.
- Phương trình truyền nhiệt làm trơn ngay lập tức và không thể chạy ngược. Hãy giải thích cả hai điều này bằng các thừa số $e^{-n^2 t}$.
- Dự án: vẽ hàm Weierstrass với $a = \frac12$ và $b = 2$, $3$ và $5$, rồi phóng to tại một điểm bạn chọn. Đo xem chiều cao của đồ thị trên một khoảng có bề rộng $h$ phụ thuộc vào $h$ như thế nào, và liên hệ số mũ với $\log a/\log b$.

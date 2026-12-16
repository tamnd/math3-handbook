---
title: "Lời giải"
source: content/C1-numerical-analysis/05-trigonometric-fft/solutions.md
source_hash: "c03217fc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tgi-interpolation
1. $F = (3, 3, 3)$, nên $\tilde{c}_{-1} = \tilde{c}_0 = \tilde{c}_1 = 1$ và $p(x) = 1 + e^{ix} + e^{-ix} = 1 + 2 \cos x$. Nó bằng $3$ tại $0$ và bằng $1 + 2 \cdot (-\frac{1}{2}) = 0$ tại hai điểm kia.
2. Với $k = N/2$, $\omega^{-jN/2} = e^{-i\pi j} = (-1)^{j}$, nên $\tilde{c}_{N/2} = \frac{1}{N} \sum_j (-1)^{j} f_j$.
3. $N = 6$ chẵn với $n = 3$, nên $\mathcal{T}_6$ được sinh bởi $e^{ikx}$ với $\lvert k \rvert \le 2$ và $\cos 3x$. Số chiều của nó là $5 + 1 = 6$.
:::

::: answer chk:tgi-aliasing
1. Các tần số $k \equiv 3 \pmod 8$: $-13$, $-5$, $3$, $11$ và $19$.
2. $\cos 9x = \frac{1}{2} e^{9ix} + \frac{1}{2} e^{-9ix}$, nên $c_9 = c_{-9} = \frac{1}{2}$. Khi đó $\tilde{c}_1 = c_9 = \frac{1}{2}$ và $\tilde{c}_{-1} = c_{-9} = \frac{1}{2}$, và mọi $\tilde{c}_k$ khác đều triệt tiêu. Đa thức nội suy là $\cos x$.
3. Sai số vào khoảng $4\pi \lvert c_N \rvert$, và $\lvert c_{12} \rvert / \lvert c_8 \rvert \approx 8! / (2^{4} \cdot 12!) \approx 5 \cdot 10^{-6}$. Vậy sai số vào khoảng $6 \cdot 10^{-12}$; giá trị đo được là $6.5 \cdot 10^{-12}$.
:::

::: answer chk:tgi-fft
1. Với 3 bit: $0 \to 0$, $1 \to 4$, $2 \to 2$, $3 \to 6$, $4 \to 1$, $5 \to 5$, $6 \to 3$, $7 \to 7$. Các điểm bất động là $0$, $2$, $5$ và $7$.
2. $\frac{16}{2} \cdot 4 = 32$ phép toán cánh bướm, và $16 - 1 = 15$ phép trong số đó có $w = 1$.
3. $E = (4, -2)$ và $O = (6, -2)$. Với $\omega_4^{-1} = -i$: $F_0 = 4 + 6 = 10$, $F_1 = -2 + (-i)(-2) = -2 + 2i$, $F_2 = 4 - 6 = -2$ và $F_3 = -2 - 2i$, như trong @ex:tgi-four.
:::

::: answer chk:tgi-convolution
1. $(1, 0, 0, 0) \circledast b = b$, và $(0, 1, 0, 0) \circledast b = (b_3, b_0, b_1, b_2)$, phép dịch vòng $b$ đi một vị trí.
2. Biến đổi của $(1, 0, \dots, 0)$ là $(1, 1, \dots, 1)$. Khi đó @eq:tgi-convolution nói rằng biến đổi của $(1, 0, \dots, 0) \circledast b$ là $\hat{b}$, khớp với phần 1.
3. $L + M - 1 = 128$, một lũy thừa của 2, nên nó chọn $N = 128$.
:::

::: answer chk:tgi-spectral
1. $\tilde{c}_2 = \tilde{c}_{-2} = \frac{1}{2}$ và các hệ số khác triệt tiêu. Nhân với $\pm 2i$ cho $i e^{2ix} - i e^{-2ix} = -2 \sin 2x$, nên đạo hàm phổ là $-2 \sin 2x_j$, và nó chính xác.
2. $(-\frac{1}{2}, 0, \frac{1}{2}, 0)$.
3. Khoảng $\varepsilon N \approx 10^{-5}$.
:::

::: answer chk:tgi-chebyshev
1. Các điểm là $\cos 0 = 1$, $\cos \frac{\pi}{2} = 0$ và $\cos \pi = -1$, nên $g = (1, 0, 1, 0)$. Biến đổi của nó là $G = (2, 0, 2, 0)$.
2. $c_0 = G_0/4 = \frac{1}{2}$, $c_1 = G_1/2 = 0$ và $c_2 = G_2/4 = \frac{1}{2}$.
3. $\overline{G_k} = \sum_j g_j \omega^{jk}$. Thay $j$ bằng $2n - j$, phép thay này hoán vị các chỉ số theo mod $2n$, và dùng $g_{2n - j} = g_j$, ta được lại $\sum_j g_j \omega^{-jk} = G_k$.
:::

::: answer chk:tgi-rounding
1. $10 \cdot 1.1 \cdot 10^{-16} \cdot 30 \approx 3.3 \cdot 10^{-14}$.
2. Ma trận $\begin{pmatrix} 1 & w \\ 1 & -w \end{pmatrix}$ với $\lvert w \rvert = 1$ có các cột trực giao độ dài $\sqrt{2}$, nên nó bằng $\sqrt{2}$ lần một ma trận unita. Một giai đoạn tác động lên các cặp rời nhau, nên nó cũng bằng $\sqrt{2}$ lần một ma trận unita, và nó nhân chuẩn của vectơ và chuẩn của sai số của vectơ với cùng một thừa số.
3. Sai số của mỗi phần tử có cỡ $u \lVert F \rVert_2 \ge 10^{3} u \approx 10^{-13}$, bằng một phần mười của $F_5$. Hãy kỳ vọng nhiều nhất một chữ số đúng, và có thể không có chữ số nào.
:::

## Bài tập

::: hint exr:tgi-dft-four
$F_k = \sum_j f_j (-i)^{jk}$. Hãy chờ đợi hai trong bốn giá trị bằng nhau.
:::

::: solution exr:tgi-dft-four
1. $F_0 = 4$, $F_1 = 2 + (-i) + 0 + i = 2$, $F_2 = 2 - 1 + 0 - 1 = 0$ và $F_3 = 2 + i + 0 - i = 2$.
2. $\tilde{c} = (1, \frac{1}{2}, 0, \frac{1}{2})$, nên $p(x) = 1 + \frac{1}{2} e^{ix} + \frac{1}{2} e^{-ix} = 1 + \cos x$. Nó nhận các giá trị $2, 1, 0, 1$.
3. $16 + 4 + 0 + 4 = 24 = 4 \cdot (4 + 1 + 0 + 1)$.
:::

::: hint exr:tgi-three-points
$\omega^{-1} = -\frac{1}{2} - \frac{\sqrt{3}}{2} i$, và $\tilde{c}_{-1} = \overline{\tilde{c}_1}$ với dữ liệu thực.
:::

::: solution exr:tgi-three-points
$\tilde{c}_0 = 1$ và $\tilde{c}_1 = \frac{1}{3}(1 + 2\omega^{-1}) = \frac{1}{3}(-\sqrt{3} \, i) = -\frac{i}{\sqrt{3}}$. Khi đó $p(x) = 1 + 2 \operatorname{Re}(-\frac{i}{\sqrt{3}} e^{ix}) = 1 + \frac{2}{\sqrt{3}} \sin x$. Nó bằng $1$ tại $0$, bằng $1 + 1 = 2$ tại $\frac{2\pi}{3}$ và bằng $1 - 1 = 0$ tại $\frac{4\pi}{3}$.
:::

::: hint exr:tgi-bit-reverse-13
$13 = 1101_2$. Với $N = 32$, viết nó bằng năm bit.
:::

::: solution exr:tgi-bit-reverse-13
1. Với $N = 16$, $1101 \to 1011$, nên $r(13) = 11$. Với $N = 32$, $01101 \to 10110$, nên $r(13) = 22$.
2. Đảo ngược danh sách các bit hai lần cho lại chính danh sách đó.
3. Một điểm bất động có các bit đọc xuôi hay ngược đều như nhau, nên nó được xác định bởi $\lceil p/2 \rceil$ bit đầu tiên của nó. Có $2^{2} = 4$ điểm với $N = 16$ và $2^{3} = 8$ điểm với $N = 32$.
:::

::: hint exr:tgi-circular-four
Trong phần 2, $\hat{b} = (2, 1 - i, 0, 1 + i)$.
:::

::: solution exr:tgi-circular-four
1. $(a \circledast b)_j = a_j + a_{j - 1}$ với các chỉ số theo mod 4, điều này cho $(1 + 4, 2 + 1, 3 + 2, 4 + 3) = (5, 3, 5, 7)$.
2. $\hat{a} = (10, -2 + 2i, -2, -2 - 2i)$ và $\hat{b} = (2, 1 - i, 0, 1 + i)$, nên tích là $(20, 4i, 0, -4i)$. Theo @eq:tgi-inverse, biến đổi ngược là $\frac{1}{4}(20 + 4i \cdot i^{j} - 4i \cdot i^{3j})$, bằng $5, 3, 5, 7$ với $j = 0, 1, 2, 3$.
3. Tích chập tuyến tính là $(1, 3, 5, 7, 4)$, độ dài 5. Trong tích chập vòng, phần tử cuối 4 đã quay vòng và được cộng vào phần tử đầu.
:::

::: hint exr:tgi-alias-trapezoid
Lấy tổng chuỗi hình học $\sum_{m \ne 0} r^{\lvert m \rvert N}$.
:::

::: solution exr:tgi-alias-trapezoid
1. $\tilde{c}_0 = \frac{1}{\sqrt{3}} \bigl(1 + 2 \sum_{m \ge 1} r^{mN}\bigr) = \frac{1}{\sqrt{3}} \bigl(1 + \frac{2 r^{N}}{1 - r^{N}}\bigr) = \frac{1}{\sqrt{3}} \frac{1 + r^{N}}{1 - r^{N}}$.
2. $T_N = 2\pi \tilde{c}_0$, nên $T_N - \frac{2\pi}{\sqrt{3}} = \frac{4\pi}{\sqrt{3}} \frac{r^{N}}{1 - r^{N}}$. Với $r^{4} = 5.16 \cdot 10^{-3}$ và $r^{8} = 2.66 \cdot 10^{-5}$, điều này cho $3.76 \cdot 10^{-2}$ và $1.93 \cdot 10^{-4}$.
3. Ta cần $7.26 \, r^{N} < 10^{-12}$, tức là $N > \log(1.38 \cdot 10^{-13})/\log r = 22.5$. Vậy $N = 23$.
:::

::: hint exr:tgi-cos5
Đưa mỗi tần số theo mod 8 về khoảng $-4, \dots, 4$, và nhớ đến số hạng cao nhất.
:::

::: solution exr:tgi-cos5
1. $5 \equiv -3$ và $-5 \equiv 3$, nên các mẫu là các mẫu của $\cos 3x$, và đa thức nội suy là $\cos 3x$.
2. $\sin 4x_j = \sin \pi j = 0$, nên đa thức nội suy là $0$.
3. $\cos 4x$ thuộc $\mathcal{T}_8$, nên đa thức nội suy chính là $\cos 4x$.
4. $12 \equiv 4$ và $9 \equiv 1$, nên đa thức nội suy là $\cos 4x + \sin x$.
:::

::: hint exr:tgi-count-1024
Dùng @thm:tgi-fft-count với $p = 10$, và số $N - 1$ các phép toán cánh bướm tầm thường.
:::

::: solution exr:tgi-count-1024
1. $512 \cdot 10 = 5120$ phép toán cánh bướm, trong đó $5120 - 1023 = 4097$ phép có $w \ne 1$.
2. Một phép toán cánh bướm tốn $6 + 2 \cdot 2 = 10$ phép toán thực, nên tổng cộng khoảng $5.1 \cdot 10^{4}$.
3. Tổng trực tiếp cần $N^{2} \approx 1.05 \cdot 10^{6}$ phép nhân phức và cùng số phép cộng, khoảng $8.4 \cdot 10^{6}$ phép toán thực, nhiều hơn 164 lần. Tỉ số thời gian đo được là 89.
:::

::: hint exr:tgi-padding
Làm theo chứng minh của @prop:tgi-zero-padding và xét các số hạng có $j - m < 0$.
:::

::: solution exr:tgi-padding
1. $N \ge 100 + 50 - 1 = 149$, và hàm Go chọn $256$.
2. Với $N = 128$, các số hạng có $j - m < 0$ là các số hạng của $l_{j + 128}$, chúng quay vòng và được cộng vào $l_j$. Vì $l$ có độ dài 149, điều này xảy ra với $j \le 20$: các phần tử đó bị sai, và $l_{128}, \dots, l_{148}$ bị mất.
:::

::: hint exr:tgi-sin-exact
Nếu các mẫu là các mẫu của một hàm trong $\mathcal{T}_N$ thì đa thức nội suy là chính hàm đó.
:::

::: solution exr:tgi-sin-exact
1. Với $n \ge 2$, $\sin x = \frac{1}{2i}(e^{ix} - e^{-ix})$ thuộc $\mathcal{T}_N$, nên theo @thm:tgi-interpolant, nó là đa thức nội suy của chính nó, và $p'(x_j) = \cos x_j$.
2. Với $1 \le k < n$, lập luận trên vẫn dùng được. Với $k > n$, các mẫu là các mẫu của một bí danh có tần số thấp hơn, và phương pháp lấy đạo hàm của bí danh đó, nên nói chung kết quả bị sai. Vậy đúng là khi $1 \le k \le n - 1$.
3. Các mẫu của $\sin nx$ đều bằng $0$, nên phương pháp trả về $0$, trong khi các giá trị chính xác là $n (-1)^{j}$. Sóng $\sin nx$ không nhìn thấy được trên lưới.
:::

::: hint exr:tgi-multiply
Sinh các chữ số bằng `math/rand`, và chuyển các xâu thập phân bằng `SetString` của `big.Int`.
:::

::: solution exr:tgi-multiply
1. Các tích khớp nhau, như trong phép thử của gói.
2. Với các thừa số ngẫu nhiên có 10,000 chữ số, các phần tử của tích chập nhỏ hơn khoảng $10^{9}$, và khoảng cách của chúng đến số nguyên gần nhất có cỡ $10^{-7}$, nhỏ hơn $\frac{1}{2}$ rất nhiều.
3. Thời gian tăng như $n \log n$: nhiều hơn 10 lần một chút khi số chữ số tăng 10 lần, so với 100 lần với phương pháp ở trường.
:::

::: hint exr:tgi-strip
Với $k > 0$, dời đường lấy tích phân xuống $\operatorname{Im} z = -b$, ở đó $\lvert e^{-ikz} \rvert = e^{-kb}$.
:::

::: solution exr:tgi-strip
Cho $k > 0$ và $0 < b < a$. Theo định lý Cauchy, tích phân của $g(z) = f(z) e^{-ikz}$ quanh hình chữ nhật có các đỉnh $0$, $2\pi$, $2\pi - ib$ và $-ib$ bằng không, và các cạnh thẳng đứng triệt tiêu nhau vì $g(z + 2\pi) = g(z)$. Vậy
$$ \int_0^{2\pi} f(x) e^{-ikx} \, dx = \int_0^{2\pi} f(x - ib) e^{-ik(x - ib)} \, dx . $$
Trên cạnh dưới, $\lvert e^{-ik(x - ib)} \rvert = e^{-kb}$ và $\lvert f \rvert \le M$, nên $\lvert c_k \rvert \le \frac{1}{2\pi} \cdot 2\pi M e^{-kb} = M e^{-kb}$. Cho $b \to a$, ta được $\lvert c_k \rvert \le M e^{-ak}$. Với $k < 0$, dời đường lên $\operatorname{Im} z = b$ theo cùng cách. Với $k = 0$, cận là $\lvert c_0 \rvert \le M$.
:::

::: hint exr:tgi-radix-3
$\omega_N^{-M} = \zeta$, và $A$, $B$, $C$ có chu kỳ $M$.
:::

::: solution exr:tgi-radix-3
1. Với $j = 3l + r$, $r = 0, 1, 2$, và $\omega_N^{3} = \omega_M$, tổng tách thành $F_k = \sum_r \omega_N^{-rk} \sum_l f_{3l + r} \omega_M^{-lk}$, đó là khẳng định.
2. Đặt $b = \omega_N^{-k} B_k$ và $c = \omega_N^{-2k} C_k$. Vì $\omega_N^{-(k + M)} = \zeta \omega_N^{-k}$, ta được $F_k = A_k + b + c$, $F_{k + M} = A_k + \zeta b + \zeta^{2} c$ và $F_{k + 2M} = A_k + \zeta^{2} b + \zeta c$. Đây là một biến đổi độ dài 3 của $(A_k, b, c)$.
3. Mỗi tầng dùng $2M = \frac{2N}{3}$ phép nhân với hệ số xoay và $M$ biến đổi độ dài 3, mỗi biến đổi có chi phí cố định. Vậy mỗi tầng tốn $O(N)$, có $q = \log_3 N$ tầng, và tổng cộng là $O(N \log N)$, với $\frac{2N}{3} \log_3 N$ phép nhân với hệ số xoay.
:::

::: hint exr:tgi-dct-half-length
Biến đổi $E$ của một vectơ thực thỏa mãn $\overline{E_{n - k}} = E_k$.
:::

::: solution exr:tgi-dct-half-length
1. Theo tính tuyến tính, $Z = E + iO$. Vì các mẫu chẵn và lẻ là thực, $\overline{E_{n - k}} = E_k$ và $\overline{O_{n - k}} = O_k$. Vậy $\overline{Z_{n - k}} = E_k - iO_k$, và cộng và trừ đẳng thức này với $Z_k = E_k + iO_k$ cho hai công thức.
2. Một FFT độ dài $n$ cho $Z$, phần 1 cho $E$ và $O$ với $O(n)$ phép toán, và @eq:tgi-butterfly cho $G_k$ và $G_{k + n}$ với thêm $n$ phép nhân. Với biến đổi côsin của @prop:tgi-chebyshev-dct, điều này thay một FFT phức độ dài $2n$ bằng một FFT độ dài $n$.
:::

::: hint exr:tgi-skew
Viết $D = \frac{1}{N} W^{*} \operatorname{diag}(d) W$, trong đó $W$ có các phần tử $\omega^{-jk}$.
:::

::: solution exr:tgi-skew
Theo @eq:tgi-coefficients và @prop:tgi-inverse, $D = \frac{1}{N} W^{*} \operatorname{diag}(d) W$, nên $D_{jl} = \frac{1}{N} \sum_k d_k \omega^{(j - l)k}$.

1. Các $d_k$ là thuần ảo với $d_{N - k} = -d_k$ khi $0 < k < N$, và $d_0 = d_n = 0$. Vậy $\overline{d_k} = d_{N - k}$, và $\overline{D_{jl}} = \frac{1}{N} \sum_k d_{N - k} \omega^{-(j - l)k} = D_{jl}$ sau phép thế $k \to N - k$.
2. $D$ thực, nên $D^{\mathsf T} = D^{*} = \frac{1}{N} W^{*} \operatorname{diag}(\overline{d}) W = -D$, vì $\overline{d} = -d$.
3. $\frac{1}{\sqrt{N}} W$ là unita, nên các cột của $W^{*}$ là các vectơ riêng của $D$ với các giá trị riêng $d_k$: $ik$ với $\lvert k \rvert < n$ và $0$ với $k = n$. Giá trị riêng 0 ứng với $k = 0$ và $k = n$, và $D$ chéo hóa được, nên hạng của nó là $N - 2$.
:::

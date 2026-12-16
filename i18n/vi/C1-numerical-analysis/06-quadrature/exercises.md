---
title: "Bài tập"
source: content/C1-numerical-analysis/06-quadrature/exercises.md
source_hash: "f38e4e96"
translator: agent
reviewed_by: ""
---

::: exercise exr:qdr-central-sin {level=1}
Tính sai phân trung tâm $\frac{\sin(1 + h) - \sin(1 - h)}{2h}$ với $h = 0.1$, $0.01$ và $0.001$, và sai số của nó so với $\cos 1$. Kiểm tra rằng các sai số gần với $-\frac{h^{2}}{6} \cos 1$, như @prop:qdr-central-error dự đoán.
:::

::: exercise exr:qdr-midpoint-degree {level=1}
Công thức trung điểm trên $[a, b]$ là $(b - a) f(\frac{a + b}{2})$.

1. Tìm bậc chính xác của nó.
2. Chứng minh rằng nó là công thức Gauss-Legendre với một nút, sau phép đổi biến sang $[-1, 1]$.
:::

::: exercise exr:qdr-two-point-gauss {level=1}
Công thức Gauss-Legendre với hai nút là $f(-1/\sqrt{3}) + f(1/\sqrt{3})$.

1. Kiểm tra bằng tính toán trực tiếp rằng nó chính xác với $1, x, x^{2}, x^{3}$.
2. Áp dụng nó cho $x^{4}$ và so sánh với $\int_{-1}^{1} x^{4} = \frac{2}{5}$.
3. Áp dụng nó cho $e^{x}$ và tìm sai số.
:::

::: exercise exr:qdr-second-difference-step {level=2}
Sai phân cấp hai $\frac{f(x + h) - 2f(x) + f(x - h)}{h^{2}}$ xấp xỉ $f''(x)$.

1. Với các giả thiết của @prop:qdr-best-step và $\lvert f^{(4)} \rvert \le M_4$, chứng minh rằng giá trị được tính có sai số không quá $\frac{M_4 h^{2}}{12} + \frac{4 \varepsilon M_0}{h^{2}}$.
2. Tìm bước tốt nhất và cận nhỏ nhất. Chứng minh rằng cận có cỡ $\sqrt{\varepsilon}$.
3. Tính cả hai với $e^{x}$ tại $1$ trong độ chính xác kép.
:::

::: exercise exr:qdr-open-two {level=2}
Chia $[a, b]$ thành ba phần bằng nhau độ rộng $h$, và dùng hai điểm trong $a + h$ và $a + 2h$ làm các nút.

1. Tìm công thức nội suy. Chứng minh rằng nó là $\frac{3h}{2} \bigl( f(a + h) + f(a + 2h) \bigr)$.
2. Tìm bậc chính xác của nó.
3. Tìm nhân Peano cấp 1 của nó trên $[0, 3]$, chứng minh rằng nhân giữ một dấu, và suy ra $E(f) = \frac{3h^{3}}{4} f''(\xi)$.
:::

::: exercise exr:qdr-midpoint-kernel {level=2}
Tìm nhân Peano cấp 1 của công thức trung điểm trên $[0, 1]$. Chứng minh rằng nó bằng $\frac{t^{2}}{2}$ với $t \le \frac{1}{2}$ và bằng $\frac{(1 - t)^{2}}{2}$ với $t \ge \frac{1}{2}$, rằng $\int_0^1 K = \frac{1}{24}$, và suy ra $E(f) = \frac{1}{24} f''(\xi)$.
:::

::: exercise exr:qdr-simpson-kernel {level=2}
1. Với công thức Simpson trên $[-1, 1]$, chứng minh rằng nhân cấp 3 là $K(t) = -\frac{(1 - t)^{3}(1 + 3t)}{72}$ với $0 \le t \le 1$.
2. Chứng minh rằng $K$ chẵn, và rằng $\int_{-1}^{1} K = -\frac{1}{90}$.
:::

::: exercise exr:qdr-bernoulli-small {level=2}
1. Dùng @eq:qdr-bernoulli-recurrence để tính $B_1, B_2, B_3, B_4$.
2. Tìm $B_4(x)$ từ $B_4(x) = \sum_j \binom{4}{j} B_j x^{4 - j}$, và kiểm tra rằng $\int_0^1 B_4 = 0$.
3. Tiếp tục hệ thức truy hồi để tìm $B_6$.
:::

::: exercise exr:qdr-three-point-gauss {level=2}
1. Tìm các không điểm của $P_3(x) = \frac{1}{2}(5x^{3} - 3x)$.
2. Tìm các trọng số từ các phương trình mômen với $1$ và $x^{2}$, dùng tính đối xứng.
3. Áp dụng công thức cho $\int_{-1}^{1} e^{x} \, dx$ và tìm sai số.
:::

::: exercise exr:qdr-gauss-weights {level=2}
@prop:qdr-gauss-weights-positive cho $w_j = \int \omega \ell_j^{2}$, và định nghĩa của một công thức nội suy cho $w_j = \int \omega \ell_j$.

1. Kiểm tra cả hai công thức với Gauss-Legendre và $n = 2$.
2. Với công thức Simpson trên $[-1, 1]$, tính $\int_{-1}^{1} \ell_0$ và $\int_{-1}^{1} \ell_0^{2}$, trong đó $\ell_0$ ứng với nút $-1$. Vì sao chúng khác nhau?
:::

::: exercise exr:qdr-adaptive-hand {level=2}
Chạy @alg:qdr-adaptive-simpson bằng tay, hoặc với máy tính bỏ túi, trên $\int_0^1 \sqrt{x} \, dx = \frac{2}{3}$ với $\mathit{tol} = 10^{-3}$, trong hai mức.

1. Tính $S_1$ và $S_2$ trên $[0, 1]$ và quyết định có chia hay không.
2. Làm tương tự trên $[0, \frac{1}{2}]$ và trên $[\frac{1}{2}, 1]$ với dung sai $5 \cdot 10^{-4}$, và lập kết quả.
3. So sánh sai số thật với dung sai, và giải thích sự khác biệt bằng @eq:qdr-adaptive-estimate.
:::

::: exercise exr:qdr-midpoint-euler-maclaurin {level=3}
Cho $M_n(f) = h \sum_{k = 0}^{n - 1} f(a + (k + \frac{1}{2})h)$ là công thức trung điểm ghép với $h = (b - a)/n$.

1. Chứng minh rằng $M_n = 2T_{2n} - T_n$.
2. Dùng @thm:qdr-euler-maclaurin để chứng minh rằng
$$ M_n(f) - \int_a^b f = \sum_{k = 1}^{m} \frac{(2^{1 - 2k} - 1) B_{2k}}{(2k)!} \, h^{2k} \bigl( f^{(2k - 1)}(b) - f^{(2k - 1)}(a) \bigr) + R , $$
với $\lvert R \rvert \le 3 C_m (b - a) h^{2m} \max \lvert f^{(2m)} \rvert$.
3. Suy ra rằng các sai số chính của công thức trung điểm và công thức hình thang trái dấu nhau, và sai số thứ nhất bằng một nửa sai số thứ hai.
:::

::: exercise exr:qdr-no-degree-2n {level=3}
1. Chứng minh rằng không công thức $\sum_{j = 1}^{n} w_j f(x_j)$ nào với $n$ nút chính xác với mọi đa thức bậc $2n$ trên $[a, b]$ với một hàm trọng dương $\omega$.
2. Chứng minh rằng nếu một công thức với $n$ nút chính xác đến bậc $2n - 1$ thì đa thức nút $\prod_j (x - x_j)$ trực giao với mọi đa thức bậc nhỏ hơn $n$, nên công thức là công thức Gauss.
:::

::: exercise exr:qdr-golub-welsch-weights {level=3}
Chứng minh công thức cho các trọng số trong @prop:qdr-golub-welsch.

1. Áp dụng công thức Gauss cho $\pi_k \pi_l$ với $k, l < n$, và chứng minh rằng ma trận $P$ với các phần tử $P_{kj} = \sqrt{w_j} \, \pi_k(x_j)$ thỏa mãn $P P^{T} = I$.
2. Suy ra $P^{T} P = I$, và do đó $w_j \sum_{k = 0}^{n - 1} \pi_k(x_j)^{2} = 1$.
3. Kết luận $w_j = (\int \omega) (v^{(j)}_1)^{2}$ với vectơ riêng đơn vị $v^{(j)} = \pi(x_j)/\lVert \pi(x_j) \rVert$.
:::

::: exercise exr:qdr-complex-step-error {level=3}
Cho $f$ giải tích trong đĩa $\lvert z - x \rvert < r$, với $\lvert f \rvert \le M$ ở đó, và thực trên trục thực.

1. Chứng minh rằng $\operatorname{Im} f(x + ih)/h = f'(x) - \frac{h^{2}}{6} f'''(x) + \frac{h^{4}}{120} f^{(5)}(x) - \dots$ với $0 < h < r$.
2. Dùng các ước lượng Cauchy $\lvert f^{(k)}(x) \rvert \le M k!/r^{k}$ để chứng minh rằng sai số không quá $\frac{M h^{2}}{r^{3}(1 - h^{2}/r^{2})}$.
:::

::: exercise exr:qdr-gauss-vs-cc-source {level=4 source=trefethen2008}
Làm theo bài báo của Trefethen về cầu phương Gauss và Clenshaw-Curtis. Giải thích bằng chồng phổ vì sao Clenshaw-Curtis chính xác gần như Gauss với các hàm giải tích trong một elip Bernstein, và phát biểu các cận của ông cho cả hai công thức theo $\rho$.
:::

::: exercise exr:qdr-jacobi-source {level=4 source=golub1969}
Làm theo bài báo của Golub và Welsch. Viết các ma trận Jacobi cho hàm trọng Laguerre $e^{-x}$ trên $[0, \infty)$ và hàm trọng Hermite $e^{-x^{2}}$ trên trục thực, và tính các công thức Gauss của chúng với $n = 10$. Giải thích vì sao chỉ cần các phần tử đầu tiên của các vectơ riêng.
:::

::: exercise exr:qdr-compute-gauss-cc {level=2 compute=true}
Chạy ví dụ Go của gói `quad`, ví dụ này in ra các sai số của Gauss-Legendre với $n$ nút và của Clenshaw-Curtis với $n + 1$ điểm cho $\int_{-1}^{1} \frac{dx}{1 + 16x^{2}} = \frac{1}{2} \arctan 4$.

1. Mở rộng bảng đến $n = 64$ và $128$.
2. Các cực của $f$ nằm tại $\pm i/4$. Tìm tham số $\rho$ của elip Bernstein đi qua chúng, và so sánh tốc độ giảm của cả hai sai số với $\rho^{-2n}$ và $\rho^{-n}$.
:::

## Cùng trao đổi

- Một người bạn nói: "Công thức Simpson chính xác với các đa thức bậc ba, và Gauss với hai nút cũng chính xác với các đa thức bậc ba, nên chúng tốt như nhau." Bạn sẽ trả lời thế nào?
- Vì sao một chương trình thích nghi đúng trên mọi tích phân thử vẫn không cho bảo đảm nào? Bằng chứng nào sẽ khiến bạn tin câu trả lời của nó?
- Sai phân hữu hạn mất một nửa số chữ số, còn bước phức không mất chữ số nào. Vì sao bước phức không được dùng ở mọi nơi?
- Dự án nhỏ: viết một chương trình Gauss-Kronrod thích nghi với cặp 7 và 15 nút và một danh sách toàn cục các khoảng, lấy các nút và trọng số từ một bảng đã công bố. So sánh nó với Simpson thích nghi trên năm tích phân của phép thử Go và trên gai nhọn của @fig:qdr-spike-miss.

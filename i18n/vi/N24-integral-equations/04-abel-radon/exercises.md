---
title: "Bài tập"
source: content/N24-integral-equations/04-abel-radon/exercises.md
source_hash: "eae1a7e3"
translator: agent
reviewed_by: ""
---

::: exercise exr:abeq-constant {level=1}
Cho $0 < \alpha < 1$. Giải phương trình Abel @eq:abeq-abel với $f(t) = 1$ và với $f(t) = t$. Kiểm tra nghiệm thứ nhất bằng cách thay nghiệm này vào phương trình.
:::

::: exercise exr:abeq-half-twice {level=1}
Tính $J^{1/2} 1$ rồi $J^{1/2} J^{1/2} 1$ từ định nghĩa @eq:abeq-order, không dùng @eq:abeq-semigroup.
:::

::: exercise exr:abeq-ring {level=1}
Cho $f(r) = 1$ với $1 \le r \le 2$ và bằng 0 trong các trường hợp khác. Tính biến đổi theo đường thẳng $F(p)$ với mọi $p \ge 0$. Tại $p$ nào thì $F$ lớn nhất?
:::

::: exercise exr:abeq-line-time {level=1}
Một sợi dây là một đường thẳng tạo với mặt đất góc $\vartheta$. Tính $S'$ và $T(h)$. Với góc nào thì hạt cần thời gian gấp đôi so với khi rơi tự do từ cùng độ cao?
:::

::: exercise exr:abeq-beta-integral {level=2}
Cho $0 < \alpha < 1$. Phép nghịch đảo dựa trên tích phân $I = \int_0^1 \tau^{-\alpha} (1 - \tau)^{\alpha - 1} \, d\tau$. Trong bài tập này, bạn tính tích phân ấy mà không dùng hàm $\Gamma$.

1. Chỉ ra rằng $I = \int_0^\infty \frac{w^{\alpha - 1}}{1 + w} \, dw$.
2. Lấy tích phân của $\frac{z^{\alpha - 1}}{1 + z}$ quanh nửa trục dương và dùng thặng dư tại $-1$ (@thm:res-residue-theorem). Chỉ ra rằng $I = \frac{\pi}{\sin \pi\alpha}$.
:::

::: exercise exr:abeq-unbounded {level=2}
Cho $f$ liên tục trên $[0, T]$, và cho $u \in L^1(0, T)$ thỏa mãn @eq:abeq-abel.

1. Chỉ ra rằng $f(0) = 0$ nếu $u$ bị chặn. Vậy với $f(0) \ne 0$, nghiệm không bị chặn.
2. Với mỗi $\alpha$, tìm một hàm $f$ có $f(0) = 0$ mà nghiệm vẫn không bị chặn.
:::

::: exercise exr:abeq-other-side {level=2}
Cho $0 < \alpha < 1$ và $f \in C^1[0, 1]$. Giải
$$ \int_t^1 \frac{u(s)}{(s - t)^\alpha} \, ds = f(t) , \qquad 0 < t < 1 , $$
với $u \in L^1(0, 1)$. Viết câu trả lời với $f'$ ở dưới dấu tích phân. Nghiệm $u$ là gì khi $f(t) = 1 - t$?
:::

::: exercise exr:abeq-disc-center {level=2}
Cho $0 < \varepsilon < b$.

1. Cho $f = c$ với $|x| < b$ và $f = 0$ với $|x| > b$. Tính $F_0(q)$ và vế phải của @eq:abeq-radon tại tâm $x = 0$. Hàm $f$ không liên tục. Công thức có còn cho $f(0)$ không?
2. Phần nào của giá trị này đến từ các đường thẳng có $q < \frac b2$?
3. Làm như trong câu 1 với hàm bằng $c$ khi $\varepsilon < |x| < b$ và bằng 0 ở các chỗ còn lại.
:::

::: exercise exr:abeq-moment-test {level=2}
1. Cho $f = 1$ trên hình tròn tâm $a$ bán kính $\rho$, và bằng 0 ở ngoài. Kiểm tra @eq:abeq-moments với $m = 0$ và $m = 1$ trực tiếp từ $Rf$.
2. Một máy quét cho $Rf(0, p)$ và $Rf(\frac\pi2, p)$ của một vật. Bạn tìm khối lượng và khối tâm của vật bằng cách nào?
3. Trong hai hàm $e^{-\pi p^2} (1 + p \cos \varphi)$ và $e^{-\pi p^2} (1 + p \cos 3\varphi)$, hàm nào không thể là $Rf$ với một hàm Schwartz $f$? Cả hai hàm đều thỏa mãn @eq:abeq-even.
:::

::: exercise exr:abeq-parabola {level=2}
Sợi dây là parabol $y = \frac{x^2}{4a}$ với $a > 0$.

1. Chỉ ra rằng $T(h) = \sqrt{\frac2g} \int_0^{\pi/2} \sqrt{a + h \sin^2 \psi} \, d\psi$.
2. Chỉ ra rằng $T(h)$ tăng theo $h$, và $T(h) \to \pi \sqrt{\frac{a}{2g}}$ khi $h \to 0$. Đường cycloid nào có thời gian này?
3. Khai triển đến cấp một theo $h$, và so sánh với bảng trong @sec:abeq-opening tại $h = 0.25$.
:::

::: exercise exr:abeq-cauchy-function {level=2}
Cho $f(r) = \frac{1}{1 + r^2}$.

1. Tính biến đổi theo đường thẳng $F(p)$.
2. Kiểm tra @eq:abeq-radial-inversion với hàm này bằng phép thế $p^2 = r^2 + q^2$.
:::

::: exercise exr:abeq-residues {level=2}
Cho $k \ge 1$ là một số nguyên và $p \ne 0$.

1. Với $k \ge 2$, tính $\int_{-\infty}^\infty \frac{dt}{(p + it)^k}$ bằng định lý thặng dư. Chọn nửa mặt phẳng nào thì đơn giản?
2. Với $k = 1$, tích phân không hội tụ tuyệt đối. Tính $\lim_{L \to \infty} \int_{-L}^L \frac{dt}{p + it}$.
3. Cho $c$ là một số phức và $k \ge 2$. Tích phân của $\frac{1}{(z - c)^k}$ trên những đường thẳng nào thì bằng 0? Nêu một hàm trên mặt phẳng bỏ đi 0 và 1 có tích phân bằng 0 trên mỗi đường thẳng không đi qua hai điểm này.
:::

::: exercise exr:abeq-decay {level=3}
Cho $f \in C^1[0, \infty)$ với $\int_0^\infty |f'(r)| \, dr < \infty$, và giả sử $|f(r)| \le \frac{c}{r^{1 + \varepsilon}}$ khi $r \ge 1$, với các số $c, \varepsilon > 0$ nào đó.

1. Chỉ ra rằng $F(p)$ trong @eq:abeq-radial-transform hội tụ tuyệt đối với mọi $p \ge 0$. Đặt $H(p) = 2p \int_p^\infty \frac{f'(r)}{\sqrt{r^2 - p^2}} \, dr$. Chỉ ra rằng $H$ khả tích trên mỗi khoảng $(p_1, p_2)$ với $0 \le p_1 < p_2$, và $F(p_2) - F(p_1) = \int_{p_1}^{p_2} H(p) \, dp$. Vậy $F' = H$ hầu khắp nơi.
2. Chỉ ra rằng $\int_r^\rho \frac{p \, dp}{\sqrt{(p^2 - r^2)(\rho^2 - p^2)}} = \frac\pi2$ với $0 \le r < \rho$.
3. Chứng minh @eq:abeq-radial-inversion với mọi $r \ge 0$, không dùng các kết quả của @sec:abeq-inversion.
4. Những hàm nào trong @ex:abeq-radial-table và trong @exr:abeq-cauchy-function thỏa mãn các giả thiết?
:::

::: exercise exr:abeq-cosine-kernel {level=3}
Cho $c > 0$, và xét phương trình
$$ \int_0^t \frac{\cos \big( c \sqrt{t^2 - s^2} \big)}{\sqrt{t^2 - s^2}} \, u(s) \, ds = f(t) , \qquad 0 < t < T . $$ {#eq:abeq-cosine-kernel}

1. Đưa phương trình này về dạng @eq:abeq-general với các biến $t^2$ và $s^2$. Chỉ ra rằng phương trình có nhiều nhất một nghiệm $u \in L^1(0, T)$.
2. Chỉ ra rằng với $0 \le s < x$,
$$ \int_s^x \frac{t \, \cosh \big( c \sqrt{x^2 - t^2} \big) \cos \big( c \sqrt{t^2 - s^2} \big)}{\sqrt{x^2 - t^2} \, \sqrt{t^2 - s^2}} \, dt = \frac\pi2 . $$ {#eq:abeq-cosine-identity}
Đặt $t^2 = s^2 + (x^2 - s^2) \sin^2 \psi$, và xét hàm $\cosh z$ trên một đường tròn.
3. Suy ra một công thức cho $\int_0^x u(s) \, ds$.
4. Giải phương trình với $f = 1$.
:::

::: exercise exr:abeq-three-space {level=3}
Cho $f \in C^2(\mathbb{R}^3)$ có giá compact. Với một vectơ đơn vị $\omega$ và $p \in \mathbb{R}$, gọi $P(\omega, p)$ là tích phân của $f$ trên mặt phẳng $x \cdot \omega = p$.

1. Cho $f$ xuyên tâm, $f(x) = h(|x|)$. Chỉ ra rằng $P(\omega, p) = 2\pi \int_{|p|}^\infty h(r) \, r \, dr$. Tìm $h(r)$ với $r > 0$ và $h(0)$ từ $P$, chỉ dùng đạo hàm mà không dùng tích phân.
2. Bây giờ cho $f$ tùy ý. Chỉ ra rằng
$$ f(x) = - \frac{1}{8\pi^2} \int_{S^2} \partial_p^2 P(\omega, x \cdot \omega) \, d\sigma(\omega) . $$ {#eq:abeq-three-space}
Ở đây $\sigma$ là diện tích trên mặt cầu đơn vị.
3. Bạn cần những mặt phẳng nào để tìm $f(x)$? So sánh với @thm:abeq-radon.
:::

::: exercise exr:abeq-step {level=3}
Cho $0 < \alpha < 1$, cho $k$ liên tục trên $0 \le s \le t \le 1$, và giả sử $|k(t, s) - k(t', s)| \le M_1 |t - t'|$ với mọi $s \le t, t'$. Đặt
$$ (Au)(t) = \int_0^t \frac{k(t, s)}{(t - s)^\alpha} \, u(s) \, ds . $$
Dùng các hàm bậc thang, chỉ ra rằng $A$ là một toán tử compact trên $L^2(0, 1)$, và $s_n(A) \le C n^{\alpha - 1}$ với mọi $n$. Nêu một số $C$ theo $\alpha$, $M_1$ và $M = \max |k|$.
:::

::: exercise exr:abeq-convex {level=4}
Cho $K$ là một tập lồi compact trong mặt phẳng.

1. Chỉ ra rằng với mỗi điểm $x \notin K$ có một hình tròn đóng chứa $K$ nhưng không chứa $x$.
2. Cho $f$ là một hàm liên tục có giá compact, và giả sử tích phân của $f$ bằng 0 trên mỗi đường thẳng không cắt $K$. Chỉ ra rằng $f = 0$ ở ngoài $K$.
3. Cho $f \in L^1(\mathbb{R}^2)$ có giá compact, và giả sử $Rf(\varphi, p) = 0$ với hầu khắp $(\varphi, p)$ mà đường thẳng tương ứng không cắt $K$. Chỉ ra rằng $f = 0$ hầu khắp nơi ở ngoài $K$.
4. Kết quả của phần 2 có đúng với mọi tập compact $K$ không?
:::

::: exercise exr:abeq-phantom {level=2 compute=true}
Một vật thử, gọi là *phantom*, là một hình trụ có $f = 1$ với $0.9 < r < 1$, $f = 0.4$ với $0.35 < r < 0.9$ và $f = 0.7$ với $r < 0.35$.

1. Viết ra $F(p)$.
2. Tính $f$ từ $n$ giá trị $F(\frac in)$ bằng @alg:abeq-rings với $n = 32$, $64$ và $128$. So sánh giá trị trên vành $j$ với $f$ tại điểm giữa của vành, và cho biết căn của sai số bình phương trung bình cùng với sai số lớn nhất. Các giá trị ở tâm và ở gần $r = 0.6$ tốt đến mức nào?
3. Vì sao sai số lớn nhất không tiến tới 0?
:::

::: exercise exr:abeq-lean {level=2 lean=true}
Cho $0 < \alpha < 1$. Chứng minh trong Lean rằng $\int_0^1 \tau^{-\alpha} (1 - \tau)^{\alpha - 1} \, d\tau = \frac{\pi}{\sin \pi\alpha}$.
:::

## Cùng trao đổi

1. Phương trình Abel có một công thức chính xác. Vì sao ta vẫn cần các phương pháp số cho phương trình này?
2. Một bác sĩ muốn có ảnh của một vùng nhỏ của cơ thể và muốn dùng càng ít tia càng tốt. Theo @ex:abeq-interior và @thm:abeq-support, có thể nói gì về mong muốn này?
3. Trong @thm:abeq-support có hai điều kiện dễ bị quên: $f$ liên tục và $f$ có giá compact. Điều kiện nào trong hai điều kiện này quan trọng hơn, và bạn sẽ giải thích điều đó thế nào cho một người chế tạo máy quét?

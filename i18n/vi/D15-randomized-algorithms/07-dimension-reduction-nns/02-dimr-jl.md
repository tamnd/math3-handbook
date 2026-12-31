---
title: "Bổ đề của Johnson và Lindenstrauss"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/02-dimr-jl.md
source_hash: "81cce974"
translator: agent
reviewed_by: ""
---

Mô hình tính toán là máy RAM theo từ của D12 với một đồng xu cân đối có chi phí đơn vị (@def:mcut-random-ram). Trong mục này và trong @sec:dimr-minhash, ta cũng cho phép rút một số chuẩn tắc với chi phí đơn vị; P1, Chương 13 tạo ra một số như vậy từ hai số phân phối đều bằng phép biến đổi của Box và Muller (@thm:box-muller). Bổ đề của Johnson và Lindenstrauss nói như sau: với $0 < \varepsilon < 1$ và $n$ điểm của $\mathbb{R}^d$, có một ánh xạ tuyến tính vào $\mathbb{R}^k$ với $k = O(\log n/\varepsilon^2)$ làm mọi bình phương khoảng cách giữa các điểm thay đổi theo một thừa số thuộc $[1 - \varepsilon, 1 + \varepsilon]$. Tập C5 Phân tích dữ liệu chứng minh bổ đề này trong chương về các phép chiếu ngẫu nhiên, và tập P8 Xác suất nhiều chiều chứng minh nó trong chương về sự tập trung trên mặt cầu và trong không gian Gauss. Chúng tôi chứng minh nó bằng các hàm sinh mômen, như Dasgupta và Gupta đã làm [@dasgupta2003].

Gọi $G$ là một ma trận $k \times d$ gồm các phần tử $\mathcal{N}(0, 1)$ độc lập, và đặt $f(x) = \frac{1}{\sqrt k} G x$. Cố định $x \ne 0$. Tọa độ thứ $i$ của $Gx$ là $\langle g_i, x \rangle$, trong đó $g_i$ là hàng thứ $i$ của $G$. Toàn bộ $kd$ phần tử của $G$ tạo thành một vectơ $W$ có các tọa độ chuẩn tắc độc lập, và $Gx = AW$ với một ma trận $A$ cỡ $k \times kd$. Hàng thứ $i$ của $A$ chứa các phần tử của $x$ tại các vị trí của hàng thứ $i$ của $G$, và chứa số $0$ ở các chỗ khác. Hai hàng của $A$ không có chung vị trí khác không nào, nên $AA^{\mathsf T} = \lVert x \rVert^2 I_k$, và theo phần 1 của @prop:lind-gaussian-linear, $Gx \sim \mathcal{N}(0, \lVert x \rVert^2 I_k)$. Theo @prop:lind-uncorrelated-independent, $k$ tọa độ này độc lập, và mỗi tọa độ có phân phối $\mathcal{N}(0, \lVert x \rVert^2)$. Theo @thm:normal-affine, $Z_i = \langle g_i, x \rangle/\lVert x \rVert$ có phân phối chuẩn tắc, và
$$ \lVert f(x) \rVert^2 = \frac{\lVert x \rVert^2}{k} \, Y , \qquad Y
    = Z_1^2 + \dots + Z_k^2 . $$ {#eq:dimr-length}
Vì $\mathbb{E}[Y] = k$, ta được $\mathbb{E} \lVert f(x) \rVert^2 = \lVert x \rVert^2$. Thừa số $1/\sqrt k$ được dùng ở chỗ này: nếu không có nó, bình phương độ dài sẽ tăng trung bình $k$ lần.

Phân phối của $Y$ là $\chi^2(k)$ (@def:cl-chi-squared), nhưng ta chỉ cần hàm sinh mômen của nó. Với $s < \frac12$, hàm $e^{s z^2} e^{-z^2/2}/\sqrt{2\pi}$ bằng $(1 - 2s)^{-1/2}$ nhân với mật độ của $\mathcal{N}(0, 1/(1 - 2s))$, nên
$$ \mathbb{E}\bigl[e^{s Z^2}\bigr] = (1 - 2s)^{-1/2} ,
    \qquad \mathbb{E}\bigl[e^{s Y}\bigr]
    = (1 - 2s)^{-k/2} , $$ {#eq:dimr-mgf}
trong đó công thức thứ hai suy ra từ @thm:mgf-sum-independent.

::: lemma lem:dimr-chi-square (Các đuôi của một tổng có phân phối khi bình phương) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Cho $Y = Z_1^2 + \dots + Z_k^2$ với các $Z_i$ chuẩn tắc độc lập, cho $0 < \varepsilon < 1$, và đặt $D = \varepsilon^2/2 - \varepsilon^3/3$. Khi đó
$$ \begin{aligned} \mathbb{P}\bigl(Y \ge (1 + \varepsilon)k\bigr)
    &\le \bigl((1 + \varepsilon) e^{-\varepsilon}\bigr)^{k/2}
    \le e^{-kD/2} , \\ \mathbb{P}\bigl(Y \le (1 - \varepsilon)k\bigr)
    &\le \bigl((1 - \varepsilon) e^{\varepsilon}\bigr)^{k/2}
    \le e^{-k\varepsilon^2/4} . \end{aligned} $$
:::

::: proof
Cho $0 < s < \frac12$. Theo @thm:markov-inequality áp dụng cho $e^{sY}$ và theo @eq:dimr-mgf,
$$ \mathbb{P}\bigl(Y \ge (1 + \varepsilon)k\bigr)
    \le \frac{\mathbb{E}[e^{sY}]}{e^{s(1 + \varepsilon)k}}
    = \Bigl( \frac{e^{-2s(1 + \varepsilon)}}{1 - 2s} \Bigr)^{k/2} . $$
Chọn $s = \varepsilon/(2(1 + \varepsilon))$. Khi đó $1 - 2s = 1/(1 + \varepsilon)$ và $2s(1 + \varepsilon) = \varepsilon$, và điều này cho cận thứ nhất. Với cận thứ hai, đặt $h(\varepsilon) = \varepsilon - \varepsilon^2/2 + \varepsilon^3/3 - \ln(1 + \varepsilon)$. Khi đó $h(0) = 0$ và $h'(\varepsilon) = 1 - \varepsilon + \varepsilon^2 - 1/(1 + \varepsilon) = \varepsilon^3/(1 + \varepsilon) \ge 0$. Vậy $\ln(1 + \varepsilon) - \varepsilon \le -D$, và cận này nhiều nhất là $e^{-kD/2}$.

Với đuôi dưới, cho $s > 0$. Theo bất đẳng thức Markov cho $e^{-sY}$ và theo @eq:dimr-mgf tại $-s$,
$$ \mathbb{P}\bigl(Y \le (1 - \varepsilon)k\bigr)
    \le \mathbb{E}[e^{-sY}] \, e^{s(1 - \varepsilon)k}
    = \Bigl( \frac{e^{2s(1 - \varepsilon)}}{1 + 2s} \Bigr)^{k/2} . $$
Chọn $s = \varepsilon/(2(1 - \varepsilon))$. Khi đó $1 + 2s = 1/(1 - \varepsilon)$ và $2s(1 - \varepsilon) = \varepsilon$. Với cận cuối cùng, hàm $u(\varepsilon) = -\varepsilon - \varepsilon^2/2 - \ln(1 - \varepsilon)$ có $u(0) = 0$ và $u'(\varepsilon) = \varepsilon^2/(1 - \varepsilon) \ge 0$. Vậy $\ln(1 - \varepsilon) + \varepsilon \le -\varepsilon^2/2$.
:::

Vì $\varepsilon^2/2 \ge D$, cả hai đuôi đều nhiều nhất là $e^{-kD/2}$. @fig:dimr-chi-square so sánh các cận với các đuôi chính xác khi $k = 100$. Với $k$ chẵn, lấy tích phân từng phần $k/2 - 1$ lần trong mật độ của @def:cl-chi-squared, ta được $\mathbb{P}(Y \ge y) = e^{-y/2} \sum_{j < k/2} (y/2)^j/j!$. Với $\varepsilon = \frac12$, đuôi trên chính xác $\mathbb{P}(Y \ge 150)$ là $9.039 \cdot 10^{-4}$, cận $((3/2)e^{-1/2})^{50}$ là $8.855 \cdot 10^{-3}$, và $e^{-50D} = e^{-50/12} = 0.0155$. Đuôi dưới $\mathbb{P}(Y \le 50)$ là $6.953 \cdot 10^{-6}$, so với cận $6.395 \cdot 10^{-5}$.

::: figure fig:dimr-chi-square {fig=d15-dimr-chi-square width=0.85}
Các đuôi của $Y \sim \chi^2(100)$ trên thang lôgarit. Nét liền: các giá trị chính xác $\mathbb{P}(Y \ge (1 + \varepsilon)100)$ và $\mathbb{P}(Y \le (1 - \varepsilon)100)$. Nét đứt: các cận $((1 \pm \varepsilon)e^{\mp\varepsilon})^{50}$ của @lem:dimr-chi-square. Nét chấm: $e^{-50D}$.
:::

::: theorem thm:dimr-jl (Bổ đề của Johnson và Lindenstrauss) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Cho $0 < \varepsilon < 1$, $D = \varepsilon^2/2 - \varepsilon^3/3$, và cho $x_1, \dots, x_n$ là $n \ge 2$ điểm của $\mathbb{R}^d$. Đặt $f(x) = Gx/\sqrt k$ với $G$ như trên. Xét biến cố mà với mọi $i$ và $j$,
$$ (1 - \varepsilon) \lVert x_i - x_j \rVert^2
    \le \lVert f(x_i) - f(x_j) \rVert^2
    \le (1 + \varepsilon) \lVert x_i - x_j \rVert^2 . $$ {#eq:dimr-jl}

1. Nếu $k \ge 4 \ln n/D$, thì @eq:dimr-jl đúng với xác suất ít nhất là $1/n$.
2. Nếu $k \ge 6 \ln n/D$, thì @eq:dimr-jl đúng với xác suất ít nhất là $1 - 1/n$.

Vậy với $k \ge 4 \ln n/D$, có một ánh xạ tuyến tính $f : \mathbb{R}^d \to \mathbb{R}^k$ thỏa mãn @eq:dimr-jl.
:::

Phần 1 hứa xác suất $1/n$, không phải $1 - 1/n$. Đây là dạng của Dasgupta và Gupta, hai người lặp lại phép rút $O(n)$ lần để tìm một ánh xạ tốt [@dasgupta2003]. Để tìm một ánh xạ tốt, hãy rút $G$, kiểm tra cả $\binom{n}{2}$ cặp, và rút lại cho tới khi mọi cặp đều đạt. Đây là một thuật toán Las Vegas. Theo phần 1, mỗi lần rút đạt với một xác suất $p \ge 1/n$, nên số lần rút có phân phối hình học với trung bình $1/p \le n$ (@prop:dl-geometric-mean-variance). Phần 2 là dạng của Achlioptas, với tham số $\beta = 1$ của ông [@achlioptas2003]. Chứng minh có bốn bước.

1. Với một vectơ $v$, $\lVert f(v) \rVert^2/\lVert v \rVert^2 = Y/k$ theo @eq:dimr-length; thừa số $1/\sqrt k$ làm cho trung bình của tỷ số này bằng $1$.
2. @lem:dimr-chi-square chặn xác suất để $Y/k$ rời khỏi $[1 - \varepsilon, 1 + \varepsilon]$.
3. Ánh xạ $f$ là tuyến tính, nên $f(x_i) - f(x_j) = f(x_i - x_j)$, và mỗi cặp là một vectơ.
4. Cận hợp trên $\binom{n}{2}$ cặp hoàn tất chứng minh.

::: proof
Cố định $i < j$ với $x_i \ne x_j$; khi $x_i = x_j$ thì không có gì để chứng minh. Đặt $v = x_i - x_j$. Theo tính tuyến tính, $f(x_i) - f(x_j) = f(v)$, và theo @eq:dimr-length, $\lVert f(v) \rVert^2 = \lVert v \rVert^2 Y/k$. Cặp này thất bại khi và chỉ khi $Y < (1 - \varepsilon)k$ hoặc $Y > (1 + \varepsilon)k$. Theo @lem:dimr-chi-square và $\varepsilon^2/4 \ge D/2$, điều này có xác suất nhiều nhất là $2e^{-kD/2}$.

Nếu $k \ge 4 \ln n/D$, thì $2e^{-kD/2} \le 2e^{-2 \ln n} = 2/n^2$. Theo @thm:union-bound trên $\binom{n}{2}$ cặp, có một cặp thất bại với xác suất nhiều nhất là $\frac{n(n-1)}{2} \cdot \frac{2}{n^2} = 1 - \frac{1}{n}$. Nếu $k \ge 6 \ln n/D$, thì mỗi cặp thất bại với xác suất nhiều nhất là $2/n^3$, và có một cặp thất bại với xác suất nhiều nhất là $(n - 1)/n^2 < 1/n$. Trong cả hai trường hợp, @eq:dimr-jl đúng với xác suất dương, nên có một ma trận $G$ cho một ánh xạ thỏa mãn @eq:dimr-jl.
:::

Các khoảng cách thay đổi ít hơn các bình phương khoảng cách: $\sqrt{1 + \varepsilon} \le 1 + \varepsilon$ và $\sqrt{1 - \varepsilon} \ge 1 - \varepsilon$. Vậy @eq:dimr-jl cũng giữ mỗi khoảng cách trong phạm vi các thừa số $1 \pm \varepsilon$. Số $k$ không phụ thuộc vào $d$. Việc tính $f(x)$ tốn $kd$ phép nhân, hoặc $k$ lần số tọa độ khác không của $x$.

::: example ex:dimr-ten-points (Mười điểm trong không gian 1000 chiều)
Rút $10$ tập gồm $50$ phần tử của $\{0, \dots, 999\}$ với hạt giống $(2026, 10)$, và một ma trận Gauss có $k = 50$ hàng với hạt giống $(2026, 1050)$. Bảng cho sự thay đổi của khoảng cách giữa mỗi điểm và điểm kế tiếp, và giữa điểm cuối và điểm đầu.

| Cặp | Thay đổi | Cặp | Thay đổi |
| --- | --- | --- | --- |
| 1, 2 | $+6.99\%$ | 6, 7 | $-2.06\%$ |
| 2, 3 | $-3.33\%$ | 7, 8 | $-11.53\%$ |
| 3, 4 | $+9.61\%$ | 8, 9 | $+3.19\%$ |
| 4, 5 | $+1.54\%$ | 9, 10 | $-2.35\%$ |
| 5, 6 | $+6.58\%$ | 10, 1 | $+3.29\%$ |

Trong cả $45$ cặp, $40$ cặp thay đổi ít hơn $10\%$ và mọi cặp thay đổi ít hơn $20\%$; thay đổi lớn nhất là $19.56\%$. @thm:dimr-jl không hứa điều gì ở đây. Vì $D < 1/6$ với mọi $\varepsilon < 1$, phần 1 cần $k > 24 \ln 10 = 55.26$. Định lý phải đúng với mọi tập điểm, nên nó đòi nhiều hàng hơn số hàng mà một tập cho trước có thể cần.
:::

::: check chk:dimr-jl

1. Với $n = 2$, phần 1 của @thm:dimr-jl hứa điều gì?
2. Chứng minh dùng tính tuyến tính của $f$ ở đâu?
:::

---
title: "Định lý phân bố đều của Weyl"
source: content/N8-fourier-analysis/04-series-at-work/04-fwrk-weyl.md
source_hash: "0b44c86a"
translator: agent
reviewed_by: ""
---

Mục này biến các phép đếm của Mục 4.1 thành một định lý. Công cụ là định lý Fejér, cho phép ta kiểm tra một dãy bằng các sóng $e^{2\pi i k x}$ thay vì bằng các khoảng. Trong mục này các hàm có chu kỳ $1$, và $x - \lfloor x \rfloor$ là phần lẻ của $x$.

## Tiêu chuẩn

::: definition def:fwrk-uniform-distribution (Phân bố đều modulo 1)
Một dãy số thực $x_1, x_2, \dots$ được gọi là phân bố đều modulo $1$ nếu với mọi $0 \le a < b \le 1$,
$$ \lim_{N \to \infty} \frac{1}{N} \, \# \{ 1 \le n \le N : x_n - \lfloor x_n \rfloor \in [a, b) \} = b - a . $$
:::

::: lean def:fwrk-uniform-distribution
:::

Mỗi khoảng nhận được phần các số hạng mà độ dài của nó dự đoán.

::: theorem thm:fwrk-weyl-criterion (Tiêu chuẩn Weyl) {lean="none: Mathlib has no uniform distribution modulo 1 and no Weyl criterion"}
Với một dãy số thực $x_1, x_2, \dots$, các điều sau là tương đương.

1. Dãy phân bố đều modulo $1$.
2. Với mọi hàm liên tục $f : \mathbb{R} \to \mathbb{C}$ có chu kỳ $1$, $\frac{1}{N} \sum_{n=1}^{N} f(x_n) \to \int_0^1 f(x) \, dx$.
3. Với mọi số nguyên $k \ne 0$, $\frac{1}{N} \sum_{n=1}^{N} e^{2\pi i k x_n} \to 0$.
:::

::: proof
Viết $\operatorname{av}_N(f) = \frac{1}{N} \sum_{n \le N} f(x_n)$ và $I(f) = \int_0^1 f$. Cả hai đều tuyến tính theo $f$, cả hai đều đơn điệu với $f$ thực, và $|\operatorname{av}_N(f)| \le \sup |f|$ và $|I(f)| \le \sup |f|$.

(1) suy ra (2). Chỉ cần xét $f$ thực. Với một hàm $s$ có chu kỳ $1$ và là hằng số trên mỗi khoảng $[\frac{j}{m}, \frac{j+1}{m})$, điều kiện (1) và tính tuyến tính cho $\operatorname{av}_N(s) \to I(s)$, vì $s(x_n)$ chỉ phụ thuộc vào $x_n - \lfloor x_n \rfloor$. Cho $\varepsilon > 0$. Hàm $f$ liên tục đều trên $[0, 1]$ theo @thm:heine-cantor, và do đó trên $\mathbb{R}$ nhờ tính tuần hoàn. Chọn $m$ sao cho $|f(x) - f(y)| < \varepsilon$ mỗi khi $|x - y| \le \frac1m$, và đặt $s = f(\frac jm)$ trên $[\frac jm, \frac{j+1}{m})$. Khi đó $|f - s| < \varepsilon$ ở mọi nơi, nên
$$ |\operatorname{av}_N(f) - I(f)| \le |\operatorname{av}_N(f - s)| + |\operatorname{av}_N(s) - I(s)| + |I(s - f)| < 2\varepsilon + |\operatorname{av}_N(s) - I(s)| . $$
Số hạng cuối tiến về $0$, và $\varepsilon$ là tùy ý.

(2) suy ra (3). Lấy $f(x) = e^{2\pi i k x}$, có tích phân trên $[0, 1]$ bằng $0$ khi $k \ne 0$.

(3) suy ra (2). Với một đa thức lượng giác $P(x) = \sum_{|k| \le K} a_k e^{2\pi i k x}$, điều kiện (3) cho $\operatorname{av}_N(P) \to a_0 = I(P)$. Cho $f$ liên tục có chu kỳ $1$ và $\varepsilon > 0$. Hàm $g(\theta) = f(\theta/2\pi)$ liên tục trên $\mathbb{T}$, và theo @thm:fejr-fejer các trung bình Fejér của nó hội tụ đều về $g$. Một trung bình Fejér của $g$ là một đa thức lượng giác theo $\theta$. Thay $\theta = 2\pi x$, ta được một đa thức lượng giác $P$ với $|f - P| < \varepsilon$ ở mọi nơi. Ước lượng của bước thứ nhất, với $P$ thay cho $s$, hoàn tất chứng minh.

(2) suy ra (1). Cố định $0 \le a < b \le 1$ và $\varepsilon > 0$. Trường hợp $a = 0$, $b = 1$ là hiển nhiên, nên giả sử $b - a < 1$. Gọi $E$ là tập các điểm $x$ với $x - \lfloor x \rfloor \in [a, b)$, và $\chi$ là hàm chỉ thị của nó. Gọi $d_+(x)$ là khoảng cách từ $x$ đến $E$, và $d_-(x)$ là khoảng cách từ $x$ đến phần bù của phần trong của $E$. Đặt
$$ g_+ = \max\Big(0, 1 - \frac{d_+}{\varepsilon}\Big) , \qquad g_- = \min\Big(1, \frac{d_-}{\varepsilon}\Big) . $$
Các hàm khoảng cách là liên tục, và các hàm này có chu kỳ $1$. Khi đó $g_- \le \chi \le g_+$, $g_+ = 0$ tại khoảng cách ít nhất $\varepsilon$ từ $E$, và $g_- = 1$ trên $[a + \varepsilon, b - \varepsilon]$. Vậy $I(g_+) \le b - a + 2\varepsilon$ và $I(g_-) \ge b - a - 2\varepsilon$. Theo tính đơn điệu, $\operatorname{av}_N(g_-) \le \frac1N \# \{ n \le N : x_n \in E \} \le \operatorname{av}_N(g_+)$. Cho $N \to \infty$ và dùng (2) cho $g_\pm$, mọi điểm giới hạn của số hạng ở giữa nằm trong $[b - a - 2\varepsilon, b - a + 2\varepsilon]$. Vì $\varepsilon$ là tùy ý, tỉ lệ tiến về $b - a$.
:::

Sự tương đương của (1) và (3) được gọi là **tiêu chuẩn Weyl** [@weyl1916]. Nó thay vô hạn khoảng bằng đếm được các tổng, và mỗi tổng có thể được ước lượng bằng đại số.

## Các bội của một số

::: theorem thm:fwrk-equidistribution (Sự phân bố đều của các bội) {lean="none: Mathlib has no uniform distribution modulo 1 of sequences"}
Dãy $x_n = n\alpha$ phân bố đều modulo $1$ đúng khi $\alpha$ là số vô tỉ.
:::

::: proof
Cho $\alpha$ vô tỉ và $k \ne 0$. Khi đó $k\alpha$ không phải là số nguyên, nên $r = e^{2\pi i k \alpha} \ne 1$. Tổng cấp số nhân cho
$$ \Big| \frac1N \sum_{n=1}^{N} e^{2\pi i k n \alpha} \Big| = \frac{1}{N} \Big| r \, \frac{r^N - 1}{r - 1} \Big| \le \frac{2}{N |r - 1|} = \frac{1}{N |\sin \pi k \alpha|} , $$ {#eq:fwrk-geometric}
và đại lượng này tiến về $0$. Theo @thm:fwrk-weyl-criterion, dãy phân bố đều. Cho $\alpha = p/q$ với các số nguyên $p$ và $q \ge 1$. Khi đó mọi phần lẻ $n\alpha - \lfloor n\alpha \rfloor$ là một trong các số $0, \frac1q, \dots, \frac{q-1}{q}$. Khoảng $[\frac{1}{2q}, \frac1q)$ có độ dài $\frac{1}{2q}$ không chứa số nào trong chúng.
:::

Với $\alpha = \sqrt2$, $N = 1000$ và $k = 1$, trung bình trong (3) có giá trị tuyệt đối $0.00064$, và cận @eq:fwrk-geometric là $0.00104$. Cận tăng lên khi $k\sqrt2$ gần một số nguyên: với $k = 12$, $12\sqrt2 = 16.97$, trung bình là $0.01062$ và cận là $0.01083$. Trong $10^6$ phần lẻ đầu tiên, có đúng $500002$ phần lẻ nằm trong $[0, \frac12)$.

Weyl đã chứng minh nhiều hơn thế vào năm 1916. Kết quả sau được phát biểu không kèm chứng minh.

::: proposition prop:fwrk-polynomial-sequences (Các dãy đa thức) {lean="none: Mathlib has no uniform distribution modulo 1 and no Weyl differencing"}
Cho $p(x) = a_d x^d + \dots + a_1 x + a_0$ có hệ số thực, và giả sử ít nhất một trong các số $a_1, \dots, a_d$ là vô tỉ. Khi đó $p(1), p(2), \dots$ phân bố đều modulo $1$ [@weyl1916].
:::

Với $p(x) = \alpha x^2$, các trung bình trong (3) không còn là tổng cấp số nhân. Chứng minh hiện đại dùng định lý hiệu của van der Corput [@kuipers1974, Chapter 1], và @exr:fwrk-squares áp dụng định lý này.

::: algorithm alg:fwrk-equidistribution (Phép đếm và tổng Weyl của các bội)
1. đầu vào: một số thực $\alpha$, một khoảng $[a, b) \subset [0, 1)$, một độ dài $N$ và một tần số lớn nhất $K$
2. $c \leftarrow 0$ và $S_k \leftarrow 0$ với $1 \le k \le K$
3. với $n = 1, \dots, N$: $x \leftarrow n\alpha - \lfloor n\alpha \rfloor$; nếu $a \le x < b$ thì $c \leftarrow c + 1$; với mỗi $k$, $S_k \leftarrow S_k + e^{2\pi i k x}$
4. trả về $c$ và $|S_k|/N$ với $1 \le k \le K$
:::

```go file=examples/N8/heat/heat.go region=equidistribution
count := 0
sums := make([]complex128, k+1)
for n := 1; n <= length; n++ {
    x := float64(n) * alpha
    x -= math.Floor(x)
    if a <= x && x < b {
        count++
    }
    for j := 1; j <= k; j++ {
        sums[j] += cmplx.Exp(complex(0, 2*math.Pi*float64(j)*x))
    }
}
```

## Chữ số đầu của các lũy thừa của hai

Các lũy thừa $2, 4, 8, 16, 32, 64, 128, 256, 512, 1024$ bắt đầu bằng $1$ ba lần trong mười. Trong $1000$ lũy thừa đầu tiên, có $301$ lũy thừa bắt đầu bằng $1$.

::: corollary cor:fwrk-benford (Chữ số đầu của các lũy thừa của hai) {lean="none: Mathlib has no uniform distribution modulo 1"}
Với mỗi chữ số $d \in \{1, \dots, 9\}$, tỉ lệ các $n \le N$ mà $2^n$ bắt đầu bằng $d$ tiến về $\log_{10}(1 + \frac1d)$ khi $N \to \infty$.
:::

::: proof
Số $2^n$ bắt đầu bằng $d$ đúng khi $d \cdot 10^m \le 2^n < (d + 1) 10^m$ với một số nguyên $m \ge 0$ nào đó. Lấy lôgarit, điều này nói rằng $\log_{10} d \le n \log_{10} 2 - m < \log_{10}(d + 1)$. Cả hai đầu mút nằm trong $[0, 1]$, nên $n \log_{10} 2 - m \in [0, 1)$, và điều này buộc $m = \lfloor n \log_{10} 2 \rfloor$. Vậy điều kiện là phần lẻ của $n \log_{10} 2$ nằm trong $[\log_{10} d, \log_{10}(d + 1))$. Số $\log_{10} 2$ là vô tỉ. Thật vậy, $\log_{10} 2 = p/q$ với các số nguyên $p, q \ge 1$ sẽ cho $2^q = 10^p$, nhưng $5$ chia hết $10^p$ và không chia hết $2^q$. Theo @thm:fwrk-equidistribution, tỉ lệ tiến về $\log_{10}(d + 1) - \log_{10} d$.
:::

Với $d = 1$ giới hạn là $\log_{10} 2 = 0.30103$, và với $d = 9$ nó là $0.04576$. Benford tìm thấy các tỉ lệ này trong hai mươi bảng dữ liệu, từ diện tích các lưu vực sông đến số nhà trên phố [@benford1938]. N10 gọi đây là luật Benford và chứng minh cùng kết quả này. @fig:fwrk-digits cho thấy cơ chế. Các phần lẻ của $n \log_{10} 2$ trải đều trên $[0, 1)$, và chữ số $d$ sở hữu một khoảng có độ dài $\log_{10}(1 + \frac1d)$.

::: figure fig:fwrk-digits {fig=n8-fwrk-digits panels=2 width=1.0}
(a)~Các phần lẻ của $n \log_{10} 2$ với $n = 1, \dots, 60$ trên $[0, 1)$, được cắt tại các điểm $\log_{10} d$ thành các khoảng của các chữ số từ $1$ đến $9$. (b)~Tỉ lệ các $n \le N$ mà $2^n$ bắt đầu bằng $1$, với $10 \le N \le 1000$ trên thang lôgarit, so với giới hạn $0.30103$. Tỉ lệ này bằng $0.3$ tại $N = 10$ và $N = 100$, và bằng $0.301$ tại $N = 1000$.
:::

::: check chk:fwrk-weyl
1. Vì sao dãy $x_n = 0.1 n$ không thỏa mãn @def:fwrk-uniform-distribution? Tìm một khoảng không nhận số hạng nào.
2. Chứng minh rằng nếu $x_n$ phân bố đều modulo $1$ thì $x_n + c$ cũng vậy với mọi số thực $c$.
3. Chữ số nào đứng đầu $2^n$ ứng với phần lẻ $0.50515$ của $5 \log_{10} 2$? Kiểm tra với $2^5$.
:::

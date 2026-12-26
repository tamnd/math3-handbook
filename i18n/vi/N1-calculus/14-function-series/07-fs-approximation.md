---
title: Xấp xỉ bằng đa thức
source: content/N1-calculus/14-function-series/07-fs-approximation.md
source_hash: "926a6c25"
translator: agent
reviewed_by: ""
---

Đa thức là những hàm mà máy tính có thể tính giá trị chỉ bằng phép cộng và phép nhân. Vì thế ta hỏi: mỗi hàm liên tục trên $[a, b]$ có thể được xấp xỉ đều bằng đa thức, với độ chính xác tùy ý, hay không? Đa thức Taylor, chủ đề của Chương 9, cần đến đạo hàm, mà $|x - \tfrac12|$ không có đạo hàm tại $\tfrac12$. Nhưng @sec:fs-continuity đã tìm được các đa thức $p_n(t^2)$ dần tới $|t|$ đều. Năm 1912, Sergei Bernstein đưa ra một công thức dùng được cho mọi hàm liên tục.

::: definition def:bernstein-polynomial (Đa thức Bernstein)
Cho $f : [0, 1] \to \mathbb{R}$ và $n \ge 1$. **Đa thức Bernstein** bậc $n$ của $f$ là
$$ B_n f(x) = \sum_{k=0}^n f\!\left(\frac kn\right) b_{n,k}(x) , \qquad b_{n,k}(x) = \binom nk x^k (1 - x)^{n-k} . $$
:::

::: lean def:bernstein-polynomial
:::

$B_n f$ chỉ dùng $n + 1$ giá trị $f(0), f(\tfrac1n), \dots, f(1)$, và nó là một đa thức bậc không quá $n$. Với $x \in [0, 1]$, các trọng số $b_{n,k}(x)$ đều không âm. Nếu bạn biết một chút xác suất: $b_{n,k}(x)$ là xác suất được đúng $k$ lần mặt ngửa khi tung $n$ lần một đồng xu có xác suất ra mặt ngửa bằng $x$. Khi đó số lần mặt ngửa gần $nx$, nên $k/n$ gần $x$, và $B_n f(x)$ là một trung bình của các giá trị $f(k/n)$ tại những điểm gần $x$. Bổ đề tiếp theo làm rõ chữ “gần”.

::: lemma lem:fs-bernstein-moments (Ba tổng)
Với $n \ge 1$ và mọi $x$,
$$ \sum_{k=0}^n b_{n,k}(x) = 1 , \qquad \sum_{k=0}^n \frac kn\, b_{n,k}(x) = x , \qquad \sum_{k=0}^n \left( \frac kn - x \right)^2 b_{n,k}(x) = \frac{x(1 - x)}{n} . $$ {#eq:fs-moments}
:::

::: proof
Tổng thứ nhất bằng $(x + (1 - x))^n = 1$ theo định lý nhị thức. Với các tổng còn lại, ta dùng $k\binom nk = n\binom{n-1}{k-1}$ và $k(k - 1)\binom nk = n(n - 1)\binom{n-2}{k-2}$. Với hai đẳng thức này và định lý nhị thức cho $n - 1$ và $n - 2$,
$$ \sum_{k=0}^n k\, b_{n,k}(x) = nx \sum_{j=0}^{n-1} b_{n-1,j}(x) = nx , \qquad \sum_{k=0}^n k(k-1)\, b_{n,k}(x) = n(n-1)x^2 . $$
Chia đẳng thức thứ nhất cho $n$, ta được tổng thứ hai. Với tổng thứ ba, $\sum k^2 b_{n,k} = n(n-1)x^2 + nx$, nên
$$ \sum_{k=0}^n (k - nx)^2 b_{n,k}(x) = n(n-1)x^2 + nx - 2nx \cdot nx + n^2x^2 = nx(1 - x) , $$
và ta chia cho $n^2$.
:::

::: lean lem:fs-bernstein-moments
:::

::: example ex:fs-bernstein-small (Đa thức Bernstein của các hàm đơn giản)
1. Theo @eq:fs-moments, $B_n 1 = 1$ và $B_n x = x$, nên $B_n f = f$ với mỗi hàm tuyến tính $f$.
2. Với $f(x) = x^2$, khai triển $(k/n)^2 = (k/n - x)^2 + 2x(k/n) - x^2$. Khi đó @eq:fs-moments cho $B_n f(x) = x^2 + x(1 - x)/n$. Sai số là $x(1 - x)/n$, lớn nhất tại $x = \tfrac12$, nên $\lVert B_n f - f \rVert = 1/(4n)$.
3. Với $f(x) = |x - \tfrac12|$ và $n = 2$, $B_2 f(x) = \tfrac12(1 - x)^2 + 0 + \tfrac12 x^2$, và $B_2 f(\tfrac12) = \tfrac14$.
:::

Ví dụ thứ hai cũng là một phản ví dụ theo một kiểu khác: $B_n$ không giữ nguyên các đa thức bậc 2, và sai số $1/(4n)$ giảm chậm. Đa thức Bernstein là công cụ để chứng minh và để vẽ đường cong, không phải xấp xỉ tốt nhất với một bậc cho trước. @fig:fs-bernstein vẽ chúng cho $|x - \tfrac12|$.

::: figure fig:fs-bernstein {fig=n1-bernstein width=1}
(a) $f(x) = |x - \tfrac12|$ (màu xám) và $B_n f$ với $n = 5$ (chấm chấm), $20$ (nét đứt) và $80$ (nét liền). Mỗi $B_n f$ nằm phía trên $f$. (b) Các sai số $B_n f - f$. Mỗi sai số lớn nhất tại $x = \tfrac12$, với các giá trị $0.1875$, $0.0881$ và $0.0445$. Tăng bậc lên bốn lần thì sai số giảm một nửa.
:::

::: theorem thm:weierstrass-approximation (Định lý xấp xỉ Weierstrass)
Cho $f$ liên tục trên $[a, b]$. Với mỗi $\varepsilon > 0$, có một đa thức $p$ với $\lVert f - p \rVert_{[a, b]} < \varepsilon$. Trên $[0, 1]$, $B_n f \to f$ đều.
:::

::: proof
Trước hết xét $[a, b] = [0, 1]$. Theo @lem:int-bounded, có một $M$ với $|f| \le M$ trên $[0, 1]$. Cho $\varepsilon > 0$. Theo @thm:heine-cantor, có một $\delta > 0$ với $|f(x) - f(y)| < \varepsilon/2$ mỗi khi $|x - y| < \delta$. Cố định $x \in [0, 1]$. Theo tổng thứ nhất của @eq:fs-moments,
$$ f(x) - B_n f(x) = \sum_{k=0}^n \left( f(x) - f\!\left(\frac kn\right) \right) b_{n,k}(x) . $$
Chia các chỉ số $k$ thành hai nhóm. Với $|k/n - x| < \delta$, thừa số $f(x) - f(k/n)$ có giá trị tuyệt đối nhỏ hơn $\varepsilon/2$, và tổng các trọng số này không vượt quá 1, nên nhóm này đóng góp không quá $\varepsilon/2$. Với $|k/n - x| \ge \delta$, ta có $1 \le (k/n - x)^2/\delta^2$, nên
$$ \left| f(x) - f\!\left(\frac kn\right) \right| \le 2M \le \frac{2M}{\delta^2} \left( \frac kn - x \right)^2 , $$
và theo tổng thứ ba của @eq:fs-moments, nhóm này đóng góp không quá $\dfrac{2M}{\delta^2} \cdot \dfrac{x(1 - x)}{n} \le \dfrac{M}{2n\delta^2}$. Vậy
$$ \lVert f - B_n f \rVert_{[0, 1]} \le \frac\varepsilon2 + \frac{M}{2n\delta^2} , $$ {#eq:fs-bernstein-bound}
và cận này nhỏ hơn $\varepsilon$ với mọi $n > M/(\varepsilon\delta^2)$. Cận không phụ thuộc vào $x$, nên $B_n f \to f$ đều.

Với một khoảng $[a, b]$ tổng quát, đặt $g(t) = f(a + t(b - a))$ với $t \in [0, 1]$. Khi đó $g$ liên tục, và phần đầu cho một đa thức $q$ với $\lVert g - q \rVert_{[0, 1]} < \varepsilon$. Hàm $p(x) = q\big((x - a)/(b - a)\big)$ là một đa thức, và với $x \in [a, b]$, số $t = (x - a)/(b - a)$ nằm trong $[0, 1]$, nên $|f(x) - p(x)| = |g(t) - q(t)| < \varepsilon$.
:::

::: lean thm:weierstrass-approximation
:::

Để tính $B_n f(x)$, ta không cần khai triển các hệ số nhị thức. Paul de Casteljau, một kỹ sư của hãng xe hơi Citroën, đã tìm ra năm 1959 một sơ đồ gồm các phép lấy trung bình lặp lại. Đây là cách chuẩn để vẽ đường cong Bézier trong đồ họa máy tính.

::: algorithm alg:bernstein (Thuật toán de Casteljau tính $B_n f(x)$)
1. cho các giá trị $c_k = f(k/n)$ với $k = 0, \dots, n$, và $x \in [0, 1]$
2. với $r = 1, 2, \dots, n$
3. | với $k = 0, 1, \dots, n - r$
4. | | đặt $c_k = (1 - x)c_k + x c_{k+1}$
5. trả về $c_0$
:::

::: lean alg:bernstein
:::

::: proposition prop:fs-de-casteljau (Thuật toán de Casteljau cho kết quả đúng)
Sau vòng $r$ của @alg:bernstein, $c_k = \sum_{j=0}^r f\big(\tfrac{k+j}n\big) b_{r,j}(x)$ với $k = 0, \dots, n - r$. Nói riêng, thuật toán trả về $B_n f(x)$.
:::

::: proof
Với $r = 0$, công thức là $c_k = f(k/n)$, chính là đầu vào. Đặt $b_{r,j} = 0$ khi $j < 0$ và khi $j > r$. Giả sử công thức đúng sau vòng $r$. Vòng $r + 1$ cho
$$ (1 - x)c_k + x c_{k+1} = \sum_{j=0}^{r+1} f\!\left(\frac{k + j}n\right) \big( (1 - x) b_{r,j}(x) + x\, b_{r,j-1}(x) \big) . $$
Theo quy tắc Pascal $\binom{r+1}{j} = \binom rj + \binom r{j-1}$, biểu thức trong ngoặc bằng $\big(\binom rj + \binom r{j-1}\big) x^j (1 - x)^{r+1-j} = b_{r+1,j}(x)$. Sau vòng $n$, công thức với $k = 0$ chính là định nghĩa của $B_n f(x)$.
:::

::: lean prop:fs-de-casteljau
:::

Thuật toán cần $n(n+1)/2$ bước, mỗi bước có hai phép nhân. Với $x \in [0, 1]$, mỗi bước thay hai số bằng một trung bình có trọng số của chúng, nên mọi giá trị trung gian đều nằm giữa giá trị nhỏ nhất và giá trị lớn nhất của các $f(k/n)$, và không có phép triệt tiêu giữa các số lớn. Bản Go đi theo @alg:bernstein từng dòng một.

```go file=examples/N1/bernstein/bernstein.go region=casteljau
b := make([]float64, len(c))
copy(b, c)
n := len(b) - 1
for r := 1; r <= n; r++ {
    for k := 0; k <= n-r; k++ {
        b[k] = (1-x)*b[k] + x*b[k+1] // weighted mean of two neighbours
    }
}
return b[0] // after n rounds one value is left: B_n f(x)
```

Các phép kiểm thử so sánh kết quả với tổng của @def:bernstein-polynomial, kiểm tra $B_n x^2 - x^2 = x(1 - x)/n$ tại 201 điểm, và đo sai số với $|x - \tfrac12|$ trên một lưới 2001 điểm. Lần chạy trên máy kiểm thử của chúng tôi in ra:

```text
    n        error         at x 1/sqrt(2pi n)
    5    0.1875000       0.5000    0.1784124
   20    0.0880985       0.5000    0.0892062
   80    0.0444639       0.5000    0.0446031
  320    0.0222841       0.5000    0.0223016
```

Sai số biến thiên giống như $1/\sqrt{2\pi n}$: muốn giảm nó một nửa, hãy nhân bậc lên 4 lần. @exr:fs-bernstein-lipschitz chứng minh cận $1/(2\sqrt n)$ cho hàm $f$ này.

::: pitfall pit:fs-weierstrass-domain
Định lý cần một khoảng đóng bị chặn. Trên $(0, 1]$, hàm $1/x$ liên tục, nhưng không có đa thức nào cách nó dưới 1: một đa thức $p$ bị chặn trên $[0, 1]$, chẳng hạn bởi $K$, và khi đó $1/x > K + 1$ với $0 < x < 1/(K + 1)$ cho $|1/x - p(x)| > 1$. Ngoài ra, định lý không cho một chuỗi lũy thừa duy nhất: các đa thức $B_n f$ với các $n$ khác nhau có các hệ số khác nhau, và chúng không phải là các tổng riêng của một chuỗi. Chương 15 chỉ ra rằng tổng của các chuỗi lũy thừa tạo thành một lớp hàm nhỏ hơn nhiều.
:::

::: check chk:fs-approximation
1. Tính $B_2 f$ và $B_3 f$ tại $x = \tfrac12$ với $f(x) = |x - \tfrac12|$.
2. Chạy @alg:bernstein bằng tay với $n = 2$, $(c_0, c_1, c_2) = (\tfrac12, 0, \tfrac12)$ và $x = \tfrac12$.
3. Dùng @eq:fs-moments để tìm $B_n f$ với $f(x) = 3 - 2x$.
:::

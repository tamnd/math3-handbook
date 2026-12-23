---
title: Tính toán với công thức
source: content/N5-complex-analysis/04-integral-formula/08-cif-computing.md
source_hash: "48a0062c"
translator: agent
reviewed_by: ""
---

Công thức @eq:cif-coefficients biến đạo hàm thành tích phân. Đạo hàm khó tính từ các giá trị, vì thương sai phân chia một hiệu nhỏ cho một bước nhỏ. Một tích phân trên đường tròn lấy trung bình các giá trị và không mất chữ số theo cách đó. Mục này tính các hệ số Taylor từ các giá trị của $f$ trên một đường tròn và tìm sai số.

## Công thức rời rạc

Đặt $\zeta = a + r e^{it}$ trong @eq:cif-coefficients. Khi đó $d\zeta = i r e^{it} \, dt$, và
$$ a_n = \frac{1}{2\pi r^n} \int_0^{2\pi} f(a + r e^{it}) \, e^{-int} \, dt . $$
Hàm dưới dấu tích phân tuần hoàn, và Chương 3 đã chứng tỏ rằng công thức hình thang @eq:cint-trapezoid là quy tắc tự nhiên cho các tích phân như vậy. Với $N$ bước bằng nhau và $\omega = e^{2\pi i/N}$, nó cho
$$ \tilde a_n = \frac{1}{N r^n} \sum_{k = 0}^{N - 1} f(a + r \omega^k) \, \omega^{-kn} \quad (0 \le n < N) . $$ {#eq:cif-discrete}
Tổng này là một biến đổi Fourier rời rạc của $N$ giá trị $f(a + r\omega^k)$. Nó cho tất cả $N$ hệ số cùng một lúc.

::: algorithm alg:cif-coefficients (Hệ số Taylor từ các giá trị trên một đường tròn)
Đầu vào: một hàm $f$, một tâm $a$, một bán kính $r > 0$, số điểm $N$ và một chỉ số $m < N$.

1. Với $k = 0, \dots, N - 1$, tính $v_k = f(a + r \omega^k)$.
2. Với $n = 0, \dots, m$, tính $\tilde a_n = \frac{1}{N r^n} \sum_k v_k \omega^{-kn}$.
3. Trả về $\tilde a_0, \dots, \tilde a_m$. Đạo hàm $f^{(n)}(a)$ xấp xỉ bằng $n! \, \tilde a_n$.
:::

Hàm Go dưới đây thực hiện bước 1 và bước 2. Nó rút gọn số mũ $jk$ theo môđun $N$ trước khi tính $\omega^{-jk}$, nên các góc luôn nhỏ.

```go file=examples/N5/cauchy/cauchy.go region=coefficients
vals := make([]complex128, n)
for k := 0; k < n; k++ {
    vals[k] = f(c + complex(r, 0)*cmplx.Rect(1, 2*math.Pi*float64(k)/float64(n)))
}
a := make([]complex128, m+1)
for j := 0; j <= m; j++ {
    var s complex128
    for k := 0; k < n; k++ {
        s += vals[k] * cmplx.Rect(1, -2*math.Pi*float64(j*k%n)/float64(n))
    }
    a[j] = s / complex(float64(n)*math.Pow(r, float64(j)), 0)
}
```

Các tổng trực tiếp tốn khoảng $N (m + 1)$ phép toán. Một biến đổi Fourier nhanh tốn khoảng $N \log N$ phép toán cho cả $N$ hệ số, nhưng với $N$ nhỏ thì các tổng trực tiếp là đủ.

## Sai số chồng phổ

Sai số của @eq:cif-discrete có một dạng chính xác. Hệ số $a_n$ dùng chung $N$ điểm mẫu với các hệ số $a_{n + N}, a_{n + 2N}, \dots$, và tổng không thể phân biệt chúng. Hiện tượng này gọi là [sự chồng phổ]{.idx}.

::: proposition prop:cif-trapezoid-error (Sai số của công thức rời rạc) {lean="none: needs the exchange of a power series with the sums over the roots of unity; the proof is long"}
Cho $f$ chỉnh hình trên $D(a, R)$, cho $0 < r < \rho < R$, và cho $M = \max_{C(a, \rho)} |f|$. Cho $f(z) = \sum_m a_m (z - a)^m$. Khi đó với $0 \le n < N$,
$$ \tilde a_n = \sum_{j = 0}^{\infty} a_{n + jN} \, r^{jN}, \qquad |\tilde a_n - a_n| \le \frac{M}{\rho^n} \, \frac{q^N}{1 - q^N}, \quad q = \frac{r}{\rho} . $$ {#eq:cif-aliasing}
:::

::: proof
Theo @thm:cif-analytic, $f(a + r\omega^k) = \sum_m a_m r^m \omega^{km}$, và chuỗi hội tụ tuyệt đối. Thay nó vào @eq:cif-discrete và đổi thứ tự của tổng hữu hạn và chuỗi:
$$ \tilde a_n = \frac{1}{r^n} \sum_{m = 0}^{\infty} a_m r^m \cdot \frac{1}{N} \sum_{k = 0}^{N - 1} \omega^{k(m - n)} . $$
Nếu $N$ chia hết $m - n$, mỗi số hạng của trung bình bên trong bằng $1$, nên trung bình bằng $1$. Nếu không thì $w = \omega^{m - n} \ne 1$ và $w^N = 1$, nên tổng hình học $\sum_k w^k = (w^N - 1)/(w - 1)$ bằng $0$. Với $m \ge 0$ và $0 \le n < N$, các số $m$ với $N \mid m - n$ là $m = n + jN$ với $j \ge 0$. Điều này cho công thức thứ nhất. Theo @thm:cif-estimates, $|a_{n + jN}| \le M \rho^{-n - jN}$, nên
$$ |\tilde a_n - a_n| \le \sum_{j = 1}^{\infty} M \rho^{-n} \Big( \frac{r}{\rho} \Big)^{jN} = \frac{M}{\rho^n} \, \frac{q^N}{1 - q^N} . $$
:::

Vậy sai số giảm theo cấp số nhân theo $N$, với công bội $q = r/\rho$, trong đó $\rho$ có thể là bất kỳ bán kính nào nhỏ hơn bán kính hội tụ. Với $f(z) = 1/(1 - z)$ và $a = 0$, mỗi $a_m$ bằng $1$, và công thức thứ nhất của @eq:cif-aliasing cho chính xác $\tilde a_n = 1/(1 - r^N)$. Với $r = 0.5$ và $N = 16$, sai số vào khoảng $1.5 \cdot 10^{-5}$.

::: example ex:cif-trapezoid (Một hàm có hai cực điểm)
Cho $f(z) = e^z/(1 + z^2)$. Hàm này chỉnh hình trên đĩa đơn vị và có cực điểm tại $\pm i$, nên bán kính hội tụ tại $0$ là $1$. Các hệ số thỏa $a_n + a_{n-2} = 1/n!$, từ $(1 + z^2) f(z) = e^z$, và chúng bắt đầu bằng
$$ 1, \quad 1, \quad -\tfrac12, \quad -\tfrac56, \quad \tfrac{13}{24}, \quad \tfrac{101}{120}, \quad -\tfrac{389}{720} . $$
Chương trình Go với $r = 0.5$ cho sai số $2.1 \cdot 10^{-3}$ ở $a_2$ với $N = 8$, rồi $8.2 \cdot 10^{-6}$ với $N = 16$ và $1.3 \cdot 10^{-10}$ với $N = 32$. Mỗi lần nhân đôi $N$ bình phương thừa số $q^N$, như @eq:cif-aliasing dự đoán với $q$ gần $r$. Với $r = 0.8$, sai số với $N = 64$ vẫn còn $3.4 \cdot 10^{-7}$. @fig:cif-trapezoid-error vẽ hai trường hợp này.
:::

::: figure fig:cif-trapezoid-error {fig=n5-cif-trapezoid-error width=0.7}
Sai số $e_N$ của hệ số $a_2$ của $e^z/(1 + z^2)$, tính từ $N$ giá trị trên đường tròn $|z| = r$, với $r = 0.5$ và $r = 0.8$. Các đường nét đứt có hệ số góc $\log_{10} r$, tốc độ của $r^N$ từ @eq:cif-aliasing với $\rho$ gần $1$. Với $r = 0.5$, sai số dừng ở gần $10^{-16}$, cỡ của sai số làm tròn.
:::

## Sai số làm tròn

Công thức rời rạc còn có một sai số thứ hai. Mỗi giá trị $f(a + r\omega^k)$ có một sai số làm tròn khoảng $\varepsilon \max_{C(a, r)} |f|$, với $\varepsilon \approx 1.1 \cdot 10^{-16}$ trong độ chính xác kép. Tổng trong @eq:cif-discrete là một trung bình, nên nó không làm sai số này lớn hơn, nhưng thừa số $1/r^n$ thì có. Do đó sai số làm tròn trong $\tilde a_n$ vào khoảng
$$ \frac{\varepsilon}{r^n} \max_{C(a, r)} |f| . $$ {#eq:cif-rounding}
Đây là ước lượng Cauchy @eq:cif-estimates với $\varepsilon$ thay cho $1$. Một bán kính nhỏ làm sai số chồng phổ nhỏ nhưng sai số làm tròn lớn, và một bán kính lớn thì ngược lại.

::: example ex:cif-best-radius (Bán kính tốt nhất cho $e^z$)
Cho $f = \exp$, $a = 0$, $n = 20$ và $N = 64$, sao cho $a_{20} = 1/20! \approx 4.1 \cdot 10^{-19}$. Sai số làm tròn tương đối từ @eq:cif-rounding là $\varepsilon \, e^r \, 20!/r^{20}$. Lôgarit $r - 20 \ln r$ của nó đạt cực tiểu tại $r = 20$, ở đó công thức Stirling cho $e^{20} \, 20!/20^{20} \approx \sqrt{40\pi} \approx 11$. Chương trình Go tìm được các sai số tương đối sau:

| $r$ | $0.1$ | $1$ | $5$ | $10$ | $20$ | $40$ |
|---|---|---|---|---|---|---|
| sai số | $7.8 \cdot 10^{21}$ | $1.5 \cdot 10^{2}$ | $9.1 \cdot 10^{-11}$ | $4.3 \cdot 10^{-14}$ | $2.5 \cdot 10^{-15}$ | $2.5 \cdot 10^{-6}$ |

Với $r = 0.1$, kết quả hoàn toàn là nhiễu. Gần $r = 20$, sai số gần $11 \varepsilon$. Với $r = 40$, số hạng chồng phổ $a_{84} r^{64}$ của @eq:cif-aliasing quay trở lại, và $40^{64} \, 20!/84! \approx 2.5 \cdot 10^{-6}$.
:::

Vậy bán kính tốt nhất cho hệ số thứ $n$ nằm gần bán kính tại đó $|f|$ trên đường tròn và $r^n$ tăng cùng tốc độ. Với một hàm nguyên, bán kính này tăng theo $n$. Với một hàm có bán kính hội tụ hữu hạn $R$, sai số giữ ở gần $\varepsilon \max |f| / r^n$ với $r$ gần $R$, và các hệ số bậc cao mất chữ số khi $R < 1$. Một phép đổi biến co giãn $z = R w$ chuyển bài toán về đĩa đơn vị.

::: pitfall
Công thức Cauchy không làm cho việc tính đạo hàm bằng số trở nên miễn phí. Bán kính phải nằm trong đĩa mà $f$ chỉnh hình trên đó, và $N$ phải lớn hơn hệ số cao nhất bạn muốn. Hàm Go trả về một lỗi khi $m \ge N$, vì tổng @eq:cif-discrete chỉ cho $N$ hệ số phân biệt.
:::

::: check chk:cif-computing
1. Tính $\tilde a_0$ và $\tilde a_1$ từ @eq:cif-discrete với $f(z) = z^2$, $a = 0$, $r = 1$ và $N = 2$. Hệ số $a_2$ chồng phổ với hệ số nào?
2. Với $f(z) = 1/(2 - z)$, $a = 0$ và $r = 1$, $N$ phải lớn bao nhiêu để sai số trong $a_0$ nhỏ hơn $10^{-10}$?
3. Vì sao bán kính $r = 0.1$ là một lựa chọn tồi cho $a_{20}$ của $e^z$, mặc dù @eq:cif-aliasing cho một sai số chồng phổ rất nhỏ?
:::

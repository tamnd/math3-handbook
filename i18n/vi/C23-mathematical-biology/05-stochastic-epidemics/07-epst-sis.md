---
title: Bệnh lưu hành địa phương và thời gian đến khi bệnh biến mất
source: content/C23-mathematical-biology/05-stochastic-epidemics/07-epst-sis.md
source_hash: "d591c0f4"
translator: agent
reviewed_by: ""
---

Một số bệnh lây nhiễm không để lại miễn dịch lâu dài: một người hồi phục lại trở thành người dễ nhiễm. Khi đó sự lây nhiễm có thể ở lại trong một quần thể trong một thời gian dài. Phương trình vi phân của một mô hình như vậy có một mức ổn định với một tỉ phần dương những người đang nhiễm. Xích có trạng thái hấp thụ 0, và trong xích sự lây nhiễm biến mất với xác suất 1. Sự lây nhiễm ở lại bao lâu, như một hàm của cỡ quần thể?

## Xích SIS

**Mô hình SIS** chia một quần thể đóng gồm $n$ người thành những người dễ nhiễm và những người đang nhiễm. Mỗi cặp gồm một người dễ nhiễm và một người đang nhiễm tiếp xúc với tốc độ $\lambda/n$, như trong @def:epst-standard, và mỗi người đang nhiễm hồi phục với tốc độ 1 và lại trở thành người dễ nhiễm. Vậy số $I(t)$ những người đang nhiễm là một xích Markov trên $\{0, 1, \dots, n\}$, với các tốc độ
$$ b_i = \frac{\lambda i (n - i)}{n} \ \text{ từ } i \text{ đến } i + 1 , \qquad d_i = i \ \text{ từ } i \text{ đến } i - 1 . $$
Ở đây $b_i$ và $d_i$ là các tốc độ của xích, không phải độ trôi $b$ của @sec:epst-kurtz, và các tổng $D_i$ dưới đây là các số, không phải các tập. Trạng thái 0 là trạng thái hấp thụ. Gọi $\tau_n$ là thời điểm mà $I$ đạt tới 0. Như trong @sec:epst-sellke và @sec:epst-kurtz, $\tau$ có chỉ số là một thời điểm ngẫu nhiên; ở đây nó là thời điểm sự lây nhiễm biến mất.

Đây là một xích phụ thuộc mật độ (@def:epst-density-dependent) với $L = \{1, -1\}$, $\beta_1(x) = \lambda x (1 - x)$ và $\beta_{-1}(x) = x$. Độ trôi là $b(x) = \lambda x (1 - x) - x$. Trên $D = [0, 1]$, tổng tốc độ nhiều nhất bằng $\lambda/4 + 1$, và $|b'| \le \lambda + 1$. Vậy phần 2 của @thm:epst-kurtz áp dụng được: trên mỗi khoảng cố định $[0, t_1]$, tỉ phần $I/n$ ở trong phạm vi $O(n^{-1/2})$ quanh nghiệm của
$$ x' = \lambda x (1 - x) - x = (\lambda - 1) x - \lambda x^2 . $$
Với $\lambda > 1$ và $x(0) > 0$, nghiệm dần tới mức $x^* = 1 - 1/\lambda$. Với $\lambda \le 1$ nó dần tới 0.

@fig:epst-sis cho thấy một lần chạy với $n = 100$ và $\lambda = 1.5$, xuất phát từ $33$ người đang nhiễm. Trong một thời gian dài lần chạy ở gần mức $100 x^* = 33.3$. Sau đó một chuỗi rủi ro đưa nó về 0.

::: figure fig:epst-sis {fig=c23-epst-sis width=0.8}
Một lần chạy của xích SIS với $n = 100$ và $\lambda = 1.5$, xuất phát từ $I(0) = 33$. Đường nét đứt là mức $n (1 - 1/\lambda) = 33.3$ của phương trình vi phân. Lần chạy ở gần mức đó, và sự lây nhiễm biến mất tại thời điểm $\tau_n = 917.8$. Lần chạy đến từ hạt giống cố định 20270104 của chương trình vẽ hình.
:::

## Thời gian trung bình đến khi sự lây nhiễm biến mất

::: proposition prop:epst-sis-exact (Thời gian trung bình đến khi sự lây nhiễm biến mất) {lean="none: chứng minh dùng martingale của một xích thời gian liên tục, điều này chưa có dạng Lean trong bộ sách này"}
Với $1 \le k \le n$, gọi $E_k$ là kỳ vọng với điểm xuất phát $I(0) = k$. Khi đó $E_k \tau_n = D_1 + \dots + D_k$, trong đó
$$ D_i = \sum_{j = i}^{n} \frac{b_i b_{i+1} \cdots b_{j-1}}{d_i d_{i+1} \cdots d_j} . $$
Nói riêng
$$ E_1 \tau_n = \sum_{i=1}^{n} \frac{\lambda^{i-1} (n - 1)!}{n^{i-1} (n - i)! \, i} . $$ {#eq:epst-sis-mean}
:::

::: proof
1\. Một phương trình. Đặt $h(0) = 0$ và $h(k) = D_1 + \dots + D_k$, để $h(i) - h(i - 1) = D_i$. Từ định nghĩa, $d_n D_n = 1$ và $d_i D_i = 1 + b_i D_{i+1}$ với $1 \le i < n$. Vì $b_n = 0$, điều này nói rằng
$$ b_i \big( h(i + 1) - h(i) \big) + d_i \big( h(i - 1) - h(i) \big) = -1 , \qquad 1 \le i \le n , $$
trong đó số hạng thứ nhất không có mặt khi $i = n$. Vậy $(Q h)(i) = -1$ với $i \ge 1$, và $(Q h)(0) = 0$.

2\. Một martingale. Theo @lem:epst-chain-martingale với $f = h$, quá trình $h(I(t)) - h(k) - \int_0^t (Q h)(I(s)) \, ds = h(I(t)) - h(k) + t \wedge \tau_n$ là một martingale. Vậy
$$ E_k [t \wedge \tau_n] = h(k) - E_k h(I(t)) \le h(k) . $$

3\. Giới hạn. Khi $t \to \infty$, định lý hội tụ đơn điệu cho $E_k \tau_n \le h(k) < \infty$, nên $\tau_n < \infty$ hầu chắc chắn. Khi đó $I(t) = 0$ với $t$ lớn, nên $h(I(t)) \to 0$, với $|h| \le h(n)$. Định lý hội tụ bị trội cho $E_k \tau_n = h(k)$.

4\. Công thức. Với $k = 1$ và $i \ge 1$, $b_1 \cdots b_{i-1} = \lambda^{i-1} (i - 1)! \, (n - 1)!/(n^{i-1} (n - i)!)$ và $d_1 \cdots d_i = i!$. Thương của chúng là số hạng của @eq:epst-sis-mean.
:::

::: example ex:epst-sis-numbers (Thời gian trung bình với $\lambda = 1.5$)
Tổng @eq:epst-sis-mean cho các giá trị sau, với thời gian lây nhiễm trung bình làm đơn vị thời gian.

| $n$ | $E_1 \tau_n$ | $\frac{1}{n} \ln E_1 \tau_n$ |
| --- | --- | --- |
| 10 | 3.28669 | 0.1190 |
| 50 | 31.744 | 0.0692 |
| 100 | 737.09 | 0.0660 |

Với $n = 100$, điểm xuất phát từ $33$ người cho $E_{33} \tau_{100} = 2379.21$. Số này khoảng 3 lần $E_1 \tau_{100}$. Từ một ca bệnh, sự lây nhiễm biến mất sớm với một xác suất gần $1/\lambda = 2/3$, như trong @cor:epst-extinction, và các lần chạy ngắn này làm giảm trung bình. Chương trình kiểm tra tổng này với nghiệm của các phương trình tuyến tính của bước 1.
:::

```go file=examples/C23/stochastic/chains.go region=sismean
// SISMean returns the mean time to extinction of the SIS chain from one infected person, by
// the sum of the exact formula.
func SISMean(n int, lambda float64) float64 {
    sum, term := 0.0, 1.0 // term = lambda^(i-1) (n-1)! / (n^(i-1) (n-i)!)
    for i := 1; i <= n; i++ {
        sum += term / float64(i)
        term *= lambda * float64(n-i) / float64(n)
    }
    return sum
}
```

## Biến mất nhanh và biến mất chậm

::: theorem thm:epst-sis (Thời gian đến khi sự lây nhiễm biến mất trong xích SIS) {lean="none: chứng minh dùng các giới hạn của các tổng số thực và công thức của mệnh đề, mà chứng minh của công thức đó cần các xích thời gian liên tục"}
1. Nếu $0 < \lambda < 1$, thì
$$ E_1 \tau_n \to \frac{1}{\lambda} \ln \frac{1}{1 - \lambda} . $$
2. Nếu $\lambda > 1$, thì
$$ \frac{1}{n} \ln E_1 \tau_n \to \kappa(\lambda) = \ln \lambda - 1 + \frac{1}{\lambda} . $$
:::

Ở đây $\kappa$ là một hàm, không phải phân phối $\kappa_a$ của @sec:epst-sellke. Giới hạn $\kappa(\lambda)$ dương với $\lambda > 1$, vì $\kappa(1) = 0$ và $\kappa'(\lambda) = (\lambda - 1)/\lambda^2 > 0$. Vậy dưới ngưỡng, thời gian trung bình vẫn bị chặn, và trên ngưỡng, thời gian trung bình tăng theo hàm mũ theo $n$. Chứng minh phần 2 so sánh tổng với số hạng lớn nhất của nó. Số hạng này có cỡ $e^{n \kappa}$, và tổng có nhiều nhất $n$ số hạng.

::: proof
Với $i \le n$, số hạng của @eq:epst-sis-mean là
$$ a_i = \frac{\lambda^{i-1}}{i} \prod_{j=1}^{i-1} \Big( 1 - \frac{j}{n} \Big) , $$
và ta đặt $a_i = 0$ với $i > n$.

1\. Phần 1. Với $i$ cố định, số hạng $a_i$ tăng theo $n$ tới $\lambda^{i-1}/i$. Theo định lý hội tụ đơn điệu cho chuỗi, $E_1 \tau_n = \sum_i a_i \to \sum_{i \ge 1} \lambda^{i-1}/i = -\ln(1 - \lambda)/\lambda$.

2\. Một hàm so sánh. Cho $\lambda > 1$ và $c_i = \lambda^i \prod_{j=0}^{i-1} (1 - j/n)$, để $a_i = c_i/(\lambda i)$. Đặt
$$ \psi(x) = x \ln \lambda + \int_0^x \ln(1 - u) \, du , \qquad 0 \le x \le 1 . $$
Khi đó $\psi'(x) = \ln(\lambda (1 - x))$ dương với $x < 1 - 1/\lambda$ và âm sau đó. Vậy giá trị lớn nhất của $\psi$ là $\psi(1 - 1/\lambda)$. Với $\int_0^x \ln(1 - u) \, du = -(1 - x) \ln(1 - x) - x$, giá trị này là $\kappa(\lambda)$.

3\. Các cận cho $c_i$. Trên $[j/n, (j + 1)/n]$ ta có $\ln(1 - u) \le \ln(1 - j/n)$, nên $\frac{1}{n} \ln c_i \ge \psi(i/n)$ với $1 \le i \le n$. Trên $[(j - 1)/n, j/n]$ ta có $\ln(1 - j/n) \le \ln(1 - u)$, nên
$$ \frac{1}{n} \sum_{j=1}^{i-1} \ln \Big( 1 - \frac{j}{n} \Big) \le \int_0^{(i-1)/n} \ln(1 - u) \, du \le \int_0^{i/n} \ln(1 - u) \, du + \frac{1 + \ln n}{n} . $$
Ở bước cuối, $|\ln(1 - u)|$ tăng, nên tích phân của nó trên một khoảng có độ dài $1/n$ nhiều nhất bằng tích phân của nó trên $[1 - 1/n, 1]$, tức là $(1 + \ln n)/n$. Do đó $\frac{1}{n} \ln c_i \le \psi(i/n) + (1 + \ln n)/n \le \kappa + (1 + \ln n)/n$.

4\. Phần 2. Vì $c_i/(\lambda n) \le a_i \le c_i/\lambda$ và có $n$ số hạng, với $i_n = \lceil (1 - 1/\lambda) n \rceil$
$$ \psi(i_n/n) - \frac{\ln(\lambda n)}{n} \le \frac{1}{n} \ln E_1 \tau_n \le \kappa + \frac{1 + \ln n}{n} + \frac{\ln n}{n} . $$
Khi $n \to \infty$, $\psi(i_n/n) \to \psi(1 - 1/\lambda) = \kappa$, vì $\psi$ liên tục. Cả hai cận đều dần tới $\kappa$.
:::

Định lý bỏ qua $\lambda = 1$. Ở đó $a_i$ tăng tới $1/i$ khi $n \to \infty$, nên $E_1 \tau_n \to \infty$. Nhưng $a_i \le 1/i$, nên $E_1 \tau_n \le H_n = 1 + 1/2 + \dots + 1/n$, và số này chỉ tăng như $\ln n$.

Với $\lambda = 1.5$ giới hạn là $\kappa = 0.072132$. Bảng của @ex:epst-sis-numbers tiến tới nó một cách chậm chạp, vì $E_1 \tau_n$ bằng $e^{n \kappa}$ nhân với một thừa số thay đổi chậm theo $n$. Với $\lambda < 1$ và một điểm xuất phát từ một số cố định $k$ người, thời gian trung bình cũng vẫn bị chặn khi $n \to \infty$. Điểm xuất phát từ $n$ người mất nhiều thời gian hơn: @exr:epst-sis-from-n cho thấy rằng $H_n \le E_n \tau_n \le H_n/(1 - \lambda)$. Với $\lambda = 0.5$, chương trình cho $E_n \tau_n = 7.7397$, $12.2208$ và $16.8058$ với $n = 100$, $1000$ và $10\,000$.

## Cỡ cộng đồng tới hạn

Với $\lambda > 1$, một bệnh lây nhiễm biến mất sớm trong một quần thể nhỏ và ở lại trong một thời gian dài trong một quần thể lớn. **Cỡ cộng đồng tới hạn** là cỡ quần thể phân chia hai trường hợp này. Sự chuyển tiếp diễn ra từ từ, nên mỗi định nghĩa của nó cần một lựa chọn.

Bartlett đặt ra câu hỏi này cho bệnh sởi trong các thị trấn ở Anh. Ông viết: "This notion of a critical size is difficult to discuss quantitatively" (khái niệm cỡ tới hạn này khó bàn luận một cách định lượng) [@bartlett1956, Section 7, page 97]. Lập luận thô của ông đòi hỏi trung bình khoảng 700 người đang nhiễm, điều này "would imply a rather larger town than Manchester" (sẽ đòi hỏi một thị trấn khá lớn hơn Manchester) [@bartlett1956, page 99]. Ông so sánh điều này với các số liệu ghi chép từ 1917 đến 1951. Trong các số liệu này, bệnh sởi không biến mất ở Manchester xét như một toàn thể, trong khi các thông báo ca bệnh vắng hẳn trong hơn hai tuần ở các thị trấn nhỏ hơn như Preston [@bartlett1956, page 99]. Trong phần nhận xét kết luận, ông viết rằng sự biến mất tạm thời (fade-out) "largely decides whether the deterministic approximation has any relevance or not" (phần lớn quyết định việc phép xấp xỉ tất định có ý nghĩa gì hay không) [@bartlett1956, page 107].

Britton và Pardoux [@brittonpardoux2018, pages 62 and 63] cho một phiên bản hiện đại cho mô hình SIR có sinh và tử, trong đó bệnh lưu hành địa phương. Họ yêu cầu rằng số trung bình những người đang nhiễm nằm trên 0 một khoảng 3 độ lệch chuẩn trong một phép xấp xỉ Gauss. Điều này cho công thức (4.1.4) của họ,
$$ N_c = \frac{9}{\varepsilon^2 (1 - 1/R_0)^2 R_0} , $$
trong đó $\varepsilon$ là độ dài của giai đoạn lây nhiễm so với độ dài của đời người. Với bệnh sởi trước khi có vắc-xin, họ lấy $R_0 \approx 15$, một giai đoạn lây nhiễm một tuần và một đời người 75 năm, nên $\varepsilon \approx 1/3750$. Họ bỏ thừa số $(1 - 1/R_0)^2 = 0.87$ và được $N_c \approx 9 \cdot 3750^2/15 \approx 8 \cdot 10^6$. Công thức đầy đủ cho $9.7 \cdot 10^6$, có cùng cỡ. Điều này phù hợp với quan sát rằng bệnh sởi vẫn lưu hành địa phương ở Vương quốc Anh nhưng biến mất nhanh chóng ở Iceland [@brittonpardoux2018, page 63].

Xích SIS cho thấy cơ chế này ở dạng đơn giản nhất. Theo @thm:epst-sis, thời gian trung bình bằng $e^{n \kappa}$ nhân với một thừa số có lôgarit nhỏ so với $n$. Với $\lambda = 1.5$, thêm một người nhân thời gian trung bình lên khoảng $e^{0.072}$ lần, nên thêm khoảng 14 người nhân nó lên $e$ lần.

::: pitfall pit:epst-sis-forever (Phương trình nói là mãi mãi)
Nghiệm của $x' = \lambda x (1 - x) - x$ ở gần $x^*$ mãi mãi, trong khi trong xích sự lây nhiễm biến mất với xác suất 1. Điều này không mâu thuẫn với @thm:epst-kurtz, định lý này đúng trên một khoảng cố định $[0, t_1]$ khi $n \to \infty$. Hai giới hạn không giao hoán: với $n$ cố định và $t \to \infty$ xích ở tại 0, và với $t$ cố định và $n \to \infty$ nó ở gần $x^*$. Thời điểm $\tau_n$ nằm sau mọi $t_1$ cố định, nhưng nó hữu hạn.
:::

::: check chk:epst-sis
1. Hãy tính $E_1 \tau_2$ từ @eq:epst-sis-mean, và kiểm tra nó bằng các tốc độ: từ 1 người đang nhiễm trong một quần thể 2 người, điều gì có thể xảy ra trước?
2. Trong chứng minh @thm:epst-sis, vì sao cận trên cần thừa số $n$, và vì sao nó không làm thay đổi giới hạn?
3. Cho $\lambda = 2$. Hãy tính $\kappa(2)$, và ước lượng cần thêm bao nhiêu người để nhân thời gian trung bình $E_1 \tau_n$ lên 10 lần.
:::

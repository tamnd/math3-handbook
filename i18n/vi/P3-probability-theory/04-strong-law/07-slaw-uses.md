---
title: Ứng dụng của luật mạnh
source: content/P3-probability-theory/04-strong-law/07-slaw-uses.md
source_hash: "e5e29073"
translator: agent
reviewed_by: ""
---

Luật mạnh biến một chuỗi dài các lần lặp lại một thí nghiệm thành một con số cố định. Mục này trình bày bốn tình huống mà con số đó chính là câu trả lời. Đó là tốc độ của một dòng biến cố, hình dạng của một phân phối, lượng thông tin trong một nguồn, và độ lớn của các dao động của một bước ngẫu nhiên.

## Số lần đổi mới

::: example ex:slaw-renewal-gamma (Một máy có phụ tùng thay thế)
Một bộ phận hỏng sau một thời gian ngẫu nhiên và được thay ngay bằng một bộ phận mới. Cho các tuổi thọ $T_1, T_2, \ldots$ độc lập cùng phân phối, có phân phối gamma với hình dạng $2$ và kỳ vọng $\mu = 2$, tức là tổng của hai thời gian có phân phối mũ với kỳ vọng $1$. Gọi $N_t$ là số lần thay thế tính đến thời điểm $t$. Với hạt giống $10$, chương trình in ra:

| $t$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ |
| --- | --- | --- | --- | --- | --- |
| $N_t / t$ | $0.4000$ | $0.4500$ | $0.5230$ | $0.5020$ | $0.4989$ |

Tốc độ tiến tới $1/\mu = 0.5$. Với các tuổi thọ có phân phối mũ với kỳ vọng $1$ và hạt giống $21$, các tốc độ là $1.0000$, $0.8000$, $0.9460$, $0.9812$ và $0.9979$, và chúng tiến tới $1$. @fig:slaw-renewal vẽ $N_t / t$ cho các tuổi thọ có phân phối gamma.
:::

::: figure fig:slaw-renewal {fig=p3-slaw-renewal width=1.0 panels=2}
Số lần đổi mới với các tuổi thọ có phân phối gamma với hình dạng $2$ và kỳ vọng $2$. (a) Số đếm $N_t$ với $t \le 20$, vẽ thành hình bậc thang, với một vạch tại mỗi thời điểm thay thế. (b) Tốc độ $N_t / t$ theo $\log_{10} t$ cho năm đường đi có hạt giống, cùng đường thẳng $1/\mu = 0.5$ (nét đứt).
:::

::: proposition prop:slaw-renewal (Số lần đổi mới)
Cho $T_1, T_2, \ldots$ độc lập cùng phân phối và dương, với kỳ vọng hữu hạn $\mu$. Đặt $S_n = T_1 + \cdots + T_n$ và $N_t = \max\{n \ge 0 : S_n \le t\}$, với $S_0 = 0$. Khi đó
$$ \frac{N_t}{t} \to \frac{1}{\mu} \quad \text{hầu chắc chắn, khi } t \to \infty . $$
:::

::: proof
Theo @prop:slaw-iid-truncation, $S_n / n \to \mu$ trên một biến cố $E$ có xác suất $1$. Cố định một điểm của $E$. Vì $\mu > 0$ nên $S_n \to \infty$, do đó $N_t$ hữu hạn. Mỗi $S_n$ đều hữu hạn, nên $N_t \ge n$ khi $t \ge S_n$, và $N_t \to \infty$. Theo định nghĩa của $N_t$,
$$ S_{N_t} \le t < S_{N_t + 1} , \quad \text{nên} \quad \frac{S_{N_t}}{N_t} \le \frac{t}{N_t} < \frac{S_{N_t + 1}}{N_t + 1} \cdot \frac{N_t + 1}{N_t} $$
với $N_t \ge 1$. Cả hai đầu đều tiến tới $\mu$, vì $N_t \to \infty$ chạy qua các số nguyên. Vậy $t / N_t \to \mu$.
:::

::: lean prop:slaw-renewal
:::

Tốc độ $1/\mu$ không cần thêm tính chất nào khác của phân phối của $T_1$. Việc nghiên cứu $N_t$ sâu hơn tốc độ của nó là lý thuyết đổi mới, mà P4 sẽ phát triển.

## Hàm phân phối thực nghiệm

Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với hàm phân phối $F$. Hàm phân phối thực nghiệm của $n$ giá trị đầu tiên là
$$ F_n(x) = \frac1n \, \#\{k \le n : X_k \le x\} . $$
Với mỗi $x$ cố định, các biến chỉ thị $\mathbf{1}\{X_k \le x\}$ độc lập cùng phân phối với kỳ vọng $F(x)$, nên $F_n(x) \to F(x)$ hầu chắc chắn. Định lý dưới đây làm cho sự hội tụ này đều theo $x$.

::: example ex:slaw-glivenko-uniform (Mẫu đều)
Lấy $F(x) = x$ trên $[0, 1]$ và đặt $D_n = \sup_x |F_n(x) - F(x)|$. Với hạt giống $6$, chương trình cho:

| $n$ | $10$ | $10^2$ | $10^3$ | $10^4$ |
| --- | --- | --- | --- | --- |
| $D_n$ | $0.1860$ | $0.0608$ | $0.0186$ | $0.0084$ |
| $\sqrt{n} \, D_n$ | $0.588$ | $0.608$ | $0.587$ | $0.841$ |

Khoảng cách tiến tới $0$, còn $\sqrt{n} \, D_n$ vẫn có bậc $1$. Vậy $D_n$ có bậc $1/\sqrt{n}$. @fig:slaw-glivenko vẽ $F_n$ và $F$ với ba giá trị của $n$.
:::

::: figure fig:slaw-glivenko {fig=p3-slaw-glivenko width=1.0 panels=3}
Các hàm phân phối thực nghiệm $F_n$ (bậc thang) của các mẫu đều so với $F(x) = x$ (nét đứt), với $n = 10$, $100$ và $1000$ trong các khung (a), (b) và (c). Một vạch đứng đánh dấu điểm tại đó $\lvert F_n - F \rvert$ lớn nhất, và tiêu đề của khung cho khoảng cách lớn nhất $D_n$ đó.
:::

::: proposition prop:slaw-glivenko-cantelli (Glivenko-Cantelli)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với hàm phân phối $F$. Khi đó
$$ D_n = \sup_{x \in \mathbb{R}} |F_n(x) - F(x)| \to 0 \quad \text{hầu chắc chắn.} $$
:::

::: proof
Viết $F(x-) = \mathbb{P}(X_1 < x)$, và gọi $F_n(x-)$ là tỉ lệ các $X_k$ có $X_k < x$. Với mỗi $x$ cố định, luật mạnh (@prop:slaw-iid-truncation) áp dụng cho các biến chỉ thị $\mathbf{1}\{X_k \le x\}$ và $\mathbf{1}\{X_k < x\}$ cho $F_n(x) \to F(x)$ và $F_n(x-) \to F(x-)$ hầu chắc chắn.

Cố định một số nguyên $m \ge 2$. Với $j = 1, \ldots, m - 1$, đặt $x_j = \inf\{x : F(x) \ge j/m\}$, rồi đặt $x_0 = -\infty$ và $x_m = \infty$, với $F_n$ và $F$ bằng $0$ tại $-\infty$, và $F_n(\infty-) = F(\infty-) = 1$. Mỗi $x_j$ với $1 \le j \le m - 1$ là một số thực, vì $F$ tiến tới $0$ và $1$ ở hai đầu. Vì $F$ liên tục phải nên $F(x_j) \ge j/m$. Với $x < x_{j+1}$ ta có $F(x) < (j+1)/m$, nên $F(x_{j+1}-) \le (j+1)/m$. Do đó
$$ F(x_{j+1}-) - F(x_j) \le \frac1m \quad \text{với } j = 0, \ldots, m - 1 . $$
Cho $x_j \le x < x_{j+1}$. Cả $F_n$ và $F$ đều tăng, nên
$$ F_n(x) - F(x) \le F_n(x_{j+1}-) - F(x_j) \le F_n(x_{j+1}-) - F(x_{j+1}-) + \frac1m , $$
$$ F_n(x) - F(x) \ge F_n(x_j) - F(x_{j+1}-) \ge F_n(x_j) - F(x_j) - \frac1m . $$
Vậy $D_n \le R_{n,m} + 1/m$, trong đó $R_{n,m}$ là số lớn nhất trong các số $|F_n(x_j) - F(x_j)|$ và $|F_n(x_j-) - F(x_j-)|$ với $1 \le j \le m - 1$. Hai đầu $j = 0$ và $j = m$ không đóng góp gì, vì $F_n$ và $F$ trùng nhau tại đó. Chỉ có hữu hạn điểm như vậy, nên $R_{n,m} \to 0$ hầu chắc chắn, và $\limsup_n D_n \le 1/m$ hầu chắc chắn. Lấy giao của các biến cố ứng với $m = 2, 3, \ldots$.
:::

::: lean prop:slaw-glivenko-cantelli
:::

Cận trên đúng trong $D_n$ lấy trên mọi $x$ thực, nhưng nó dễ tính. Với $F$ liên tục và các giá trị đã sắp xếp $X_{(1)} \le \cdots \le X_{(n)}$, khoảng cách lớn nhất đạt được tại một bước nhảy của $F_n$ hoặc ngay trước bước nhảy đó. Vậy
$$ D_n = \max_{1 \le i \le n} \max\Big( \frac{i}{n} - F(X_{(i)}), \; F(X_{(i)}) - \frac{i-1}{n} \Big) . $$
@alg:slaw-glivenko tính đại lượng này.

::: algorithm alg:slaw-glivenko (Khoảng cách sup của một phân phối thực nghiệm) {lean="none: được các phép thử Go kiểm tra"}
Sắp xếp mẫu, rồi lấy khoảng cách lớn nhất trước và sau mỗi bước nhảy.

```go file=examples/P3/series/series.go region=glivenko
ys := append([]float64(nil), xs...)
sort.Float64s(ys)
n := float64(len(ys))
d := 0.0
for i, y := range ys {
    f := F(y)
    d = max(d, float64(i+1)/n-f, f-float64(i)/n) // after and before the jump
}
return d
```
:::

## Entropy của một nguồn

::: example ex:slaw-entropy (Một nguồn bit lệch)
Một nguồn phát ra các bit độc lập, mỗi bit bằng $1$ với xác suất $p = 0.2$. Một thông điệp $x_1 \cdots x_n$ có $k$ chữ số một thì có xác suất $p(x_1 \cdots x_n) = 0.2^k \, 0.8^{n-k}$. Lượng thông tin trên mỗi bit của nó là
$$ -\frac1n \log_2 p(X_1 \cdots X_n) = -\frac1n \sum_{i \le n} \log_2 p(X_i) , $$
tức là trung bình của các số hạng độc lập cùng phân phối với kỳ vọng
$$ H = -0.2 \log_2 0.2 - 0.8 \log_2 0.8 = 0.7219 . $$
Với hạt giống $20$, chương trình in ra các trung bình $1.3219$, $0.7019$, $0.7519$, $0.7273$, $0.7236$ và $0.7216$ tại $n = 10, 10^2, \ldots, 10^6$. Theo luật mạnh, chúng tiến tới $H$ hầu chắc chắn.
:::

Số $H$ là entropy của nguồn. Ví dụ này có một hệ quả đối với các thông điệp. Cố định $\delta > 0$, và gọi một thông điệp là điển hình khi lượng thông tin trên mỗi bit của nó cách $H$ không quá $\delta$. Mỗi thông điệp điển hình có xác suất nằm giữa $2^{-n(H + \delta)}$ và $2^{-n(H - \delta)}$. Luật mạnh, và ngay cả luật yếu, cho thấy một thông điệp dài là điển hình với xác suất gần $1$. Vì tổng các xác suất của những thông điệp điển hình không vượt quá $1$, nên có nhiều nhất $2^{n(H + \delta)}$ thông điệp như vậy. Do đó khoảng $nH$ bit là đủ để gọi tên một thông điệp dài, chứ không cần $n$ bit. Với $p = 0.2$, cách này tiết kiệm được hơn một phần tư số bit. Đây là điểm khởi đầu của lý thuyết mã hóa của Shannon.

## Tốc độ của luật mạnh

Với các dấu cân đối, luật mạnh nói rằng $S_n / n \to 0$. Vậy bản thân $S_n$ lớn đến mức nào? Với mỗi $n$ cố định, bất đẳng thức Chebyshev cho thấy $|S_n|$ có bậc $\sqrt{n}$ với xác suất cao. Khi xét đồng thời mọi $n$, đường đi cứ quay lại các giá trị lớn hơn, và độ lớn của các dao động này lớn hơn $\sqrt{n}$ một chút.

::: example ex:slaw-lil-ratios (Dao động của một bước ngẫu nhiên)
Với các dấu cân đối, chương trình in ra $S_n / \sqrt{2 n \log \log n}$ tại $n = 10^2, 10^3, \ldots, 10^7$:

| hạt giống | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | $10^7$ |
| --- | --- | --- | --- | --- | --- | --- |
| $11$ | $-0.916$ | $0.129$ | $-0.778$ | $-0.383$ | $0.014$ | $-0.002$ |
| $12$ | $-0.801$ | $0.064$ | $-0.427$ | $-1.047$ | $0.571$ | $0.775$ |
| $13$ | $-0.229$ | $-0.354$ | $-0.351$ | $0.037$ | $0.175$ | $0.286$ |

Các tỉ số nằm trong khoảng từ chừng $-1$ đến $1$. Một giá trị, $-1.047$, nằm hơi ra ngoài. Định lý dưới đây cho phép điều này: với mỗi $\varepsilon > 0$, chỉ những giá trị có độ lớn vượt quá $1 + \varepsilon$ mới phải chấm dứt sau một thời gian hữu hạn. @fig:slaw-lil vẽ mười đường đi của tỉ số này.
:::

::: figure fig:slaw-lil {fig=p3-slaw-lil width=1.0}
Tỉ số $S_n / \sqrt{2 n \log \log n}$ cho mười đường đi có hạt giống của các dấu cân đối, theo $\log_{10} n$ với $n$ từ $10^2$ đến $10^6$, cùng các đường thẳng $\pm 1$ (nét đứt). Phần lớn thời gian các đường đi nằm trong dải. Một vài đường đi vượt qua $\pm 1$ trong một lúc, điều mà định lý cho phép tại các $n$ hữu hạn.
:::

::: proposition prop:slaw-lil (Luật lôgarit lặp) {lean="none: sách phát biểu luật này ở đây mà không chứng minh, và Mathlib không có nó"}
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với kỳ vọng $0$ và phương sai $\sigma^2 \in (0, \infty)$. Khi đó, hầu chắc chắn,
$$ \limsup_{n \to \infty} \frac{S_n}{\sqrt{2 \sigma^2 n \log \log n}} = 1 , \qquad \liminf_{n \to \infty} \frac{S_n}{\sqrt{2 \sigma^2 n \log \log n}} = -1 . $$
:::

Đây là **luật lôgarit lặp**. Khinchin chứng minh nó cho các dấu cân đối năm 1924, và Hartman và Wintner chứng minh nó cho mọi dãy độc lập cùng phân phối có phương sai hữu hạn năm 1941. Ta phát biểu nó mà không chứng minh. Chứng minh kết hợp bất đẳng thức cực đại của @sec:slaw-maximal với các cận chặt cho đuôi của $S_n$, và P4 chứng minh nó thông qua chuyển động Brown. Theo ngôn ngữ của luật mạnh, định lý nói rằng $S_n / n$ có độ lớn $\sqrt{2 \sigma^2 \log \log n / n}$ dọc theo những thời điểm tốt nhất, và không lớn hơn.

Thừa số $\log \log n$ tăng chậm đến mức một mô phỏng không thể thấy được nó: với $n = 10^7$ ta có $\log \log n = 2.78$. Các tỉ số trong @ex:slaw-lil-ratios phù hợp với định lý nhưng không thể xác nhận nó. Định lý nói về mọi thang đo cùng một lúc, còn một máy tính chỉ thấy được vài thang đo.

## Phân phối thực nghiệm trong thống kê {#sec:slaw-link-p2 link=P2}

Trong P2, [[empirical-distribution-function|hàm phân phối thực nghiệm]] là ước lượng đầu tiên của một phân phối chưa biết, và [[glivenko-cantelli-theorem|định lý Glivenko-Cantelli]] nói rằng nó gần phân phối đó một cách đều khi mẫu lớn. @prop:slaw-glivenko-cantelli chứng minh định lý này từ luật mạnh. Độ lớn $1/\sqrt{n}$ trong @ex:slaw-glivenko-uniform là câu hỏi tiếp theo. Kolmogorov đã tìm ra phân phối của $\sqrt{n} \, D_n$ khi $n$ lớn, và P2 dùng nó cho một kiểm định độ phù hợp.

Một [[consistent-estimator|ước lượng vững]] là một ước lượng tiến tới giá trị thật. Khi nó tiến tới hầu chắc chắn, lý do thường là luật mạnh. Trung bình mẫu là trung bình của các số hạng độc lập cùng phân phối, và mômen mẫu bậc hai cũng vậy. Phương sai mẫu là một hàm liên tục của hai đại lượng này, nên nó tiến tới $\sigma^2$ hầu chắc chắn mỗi khi $\mathbb{E}[X_1^2] < \infty$. Cũng vì lý do đó, phương pháp mômen của P2 vững theo nghĩa này.

::: check chk:slaw-uses
1. Một xe buýt đến sau mỗi $T_k$ phút, với các $T_k$ độc lập cùng phân phối, có phân phối đều trên $[5, 15]$. Khoảng bao nhiêu xe buýt đến trong $1000$ giờ?
2. Với một mẫu từ một phân phối có một nguyên tử tại $0$, chứng minh của @prop:slaw-glivenko-cantelli có cần $F_n(0-) \to F(0-)$ không, hay chỉ cần $F_n(0) \to F(0)$ là đủ?
3. Một nguồn phát ra các chữ cái $a$, $b$ và $c$ một cách độc lập với các xác suất $\frac12$, $\frac14$ và $\frac14$. Entropy $H$ của nó, tính bằng bit trên mỗi chữ cái, là bao nhiêu?
:::

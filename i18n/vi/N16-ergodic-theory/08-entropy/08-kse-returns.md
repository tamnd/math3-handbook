---
title: "Entropy từ một dãy"
source: content/N16-ergodic-theory/08-entropy/08-kse-returns.md
source_hash: "b63710f6"
translator: agent
reviewed_by: ""
---

Giả sử ta không biết độ đo. Ta thấy một dãy dài $x_0 x_1 \dots x_{N-1}$ của một nguồn dừng, chẳng hạn một văn bản. Ta có đọc được entropy từ dãy đó không? Ta có thể đếm các tần suất của các từ, hoặc đo xem một từ cần bao lâu để quay lại.

## Thời gian quay lại của một từ

Trong mục này $\mu$ là một độ đo xác suất ergodic bất biến với phép dịch, trên các dãy một phía của một bảng chữ cái có $k$ ký hiệu. Ta gọi $\xi$ là phân hoạch theo $x_0$, và đặt $h = h_\mu(\sigma)$. Gọi $R_n(x)$ là số $r \ge 1$ nhỏ nhất sao cho
$$ x_r x_{r+1} \dots x_{r+n-1} = x_0 x_1 \dots x_{n-1} . $$ {#eq:kse-return}
Hai từ này có thể chồng lên nhau. Theo @thm:prc-poincare hầu mọi $x$ có $R_n(x) < \infty$ với mọi $n$. Định lý Kac nói rằng trung bình của $R_n$ trên một tập trụ $C$ là $1 / \mu(C)$. Với một từ điển hình, $\mu(C)$ vào khoảng $e^{-nh}$, nên từ đó phải quay lại sau một thời gian khoảng $e^{nh}$.

::: theorem thm:kse-return-times (Wyner và Ziv, Ornstein và Weiss)
Với hầu mọi $x$ ta có $\frac1n \log R_n(x) \to h$.
:::

::: proof
Cố định $\varepsilon > 0$ và viết $w(x) = \xi_0^{n-1}(x)$ cho tập trụ của $n$ ký hiệu đầu tiên.

*Cận trên.* Trên một tập trụ $C$ có độ dài $n$, hàm $R_n$ là thời gian quay lại $C$. Vậy $\int_C R_n \, d\mu = 1$ theo @thm:prc-kac, và bất đẳng thức Markov cho
$$ \mu\Big( C \cap \Big\{ R_n > \frac{e^{n \varepsilon}}{\mu(C)} \Big\} \Big) \le e^{-n\varepsilon} \mu(C) . $$
Cộng theo các tập trụ $C$. Tổng của các số $e^{-n\varepsilon}$, lấy theo mọi $n$, là hữu hạn. Vậy theo @prop:mct-borel-cantelli hầu mọi $x$ có $\log R_n(x) \le n\varepsilon - \log \mu(w(x))$ với mọi $n$ đủ lớn. Theo @thm:kse-smb giới hạn trên của $\frac1n \log R_n(x)$ không quá $h + \varepsilon$.

*Cận dưới.* Gọi $\mathcal{G}_n$ là σ-đại số mà các ký hiệu về sau $x_n, x_{n+1}, \dots$ sinh ra. Cố định các ký hiệu về sau này, và cho $n$ ký hiệu đầu tiên chạy qua mọi từ. Khi đó mỗi $r$ là thời gian quay lại của không quá một từ. Thật vậy, nếu $R_n(x) = r$, thì $x_i = x_{i+r}$ với $i = n - 1, n - 2, \dots, 0$. Theo thứ tự này, mỗi chữ cái $x_i$ được xác định bởi các chữ cái về sau. Có $k^n$ từ, nên
$$ \sum_{C} \frac{1}{R_n} \le 1 + \frac12 + \dots + \frac{1}{k^n} \le 1 + n \log k , $$ {#eq:kse-one-word}
trong đó tổng chạy trên $n$ ký hiệu đầu tiên, còn các ký hiệu về sau được cố định. Gọi $D_n$ là tập các $x$ với $\mu(w(x) \mid \mathcal{G}_n)(x) \le e^{-n\varepsilon} / R_n(x)$. Độ đo của $D_n$ là tích phân của xác suất có điều kiện của nó theo $\mathcal{G}_n$. Xác suất này là một tổng của $\mu(C \mid \mathcal{G}_n)$, lấy trên các tập trụ $C$ mà các điểm của chúng với các ký hiệu về sau đã cho nằm trong $D_n$. Vậy theo @eq:kse-one-word ta có
$$ \mu(D_n) \le e^{-n\varepsilon} (1 + n \log k) . $$
Các số này có tổng hữu hạn. Vậy hầu mọi $x$ có $\log R_n(x) \ge -n\varepsilon + I(\xi_0^{n-1} \mid \mathcal{G}_n)(x)$ với mọi $n$ đủ lớn.

Đặt $g = I(\xi \mid \xi_1^\infty)$. Hàm này khả tích, và tích phân của nó là $h$ theo phần 2 của @prop:kse-rate và @thm:kse-kolmogorov-sinai. Các phần 2 và 6 của @thm:kse-entropy-rules, dùng $n$ lần, cho
$$ I(\xi_0^{n-1} \mid \mathcal{G}_n) = \sum_{j=0}^{n-1} I(\sigma^{-j}\xi \mid \mathcal{G}_{j+1}) = \sum_{j=0}^{n-1} g \circ \sigma^j . $$ {#eq:kse-later}
Theo @thm:bkh-birkhoff giới hạn dưới của $\frac1n \log R_n(x)$ không nhỏ hơn $h - \varepsilon$.
:::

Wyner và Ziv chứng minh sự hội tụ theo xác suất [@wynerziv1989], và Ornstein và Weiss chứng minh sự hội tụ hầu khắp nơi [@ornsteinweiss1993].

## Ba ước lượng

Ước lượng thứ nhất dùng các tần suất của các từ.

::: algorithm alg:kse-block-entropy (Entropy từ các khối)
*Đầu vào:* một dãy $x_0 \dots x_{N-1}$ và một độ dài $n$. *Đầu ra:* hai ước lượng của $h$.

1. Với mỗi từ $w$ có độ dài $n$, đếm các vị trí của nó trong $N - n + 1$ vị trí của dãy. Chia cho $N - n + 1$ để được tần suất $f(w)$.
2. Đặt $\widehat{H}_n = -\sum_w f(w) \log f(w)$, và tính $\widehat{H}_{n-1}$ theo cùng cách.
3. Trả về $\frac1n \widehat{H}_n$ và $\widehat{H}_n - \widehat{H}_{n-1}$.
:::

```go file=examples/N16/entropy/entropy.go region=block
// BlockEntropy returns the entropy of the frequencies of the words of
// length n in the sequence x.
func BlockEntropy(x []byte, n int) float64 {
    count := map[string]int{}
    total := len(x) - n + 1
    for i := range total {
        count[string(x[i:i+n])]++
    }
    h := 0.0
    for _, c := range count {
        h -= float64(c) * math.Log(float64(c)/float64(total))
    }
    return h / float64(total)
}
```

Với $n$ cố định, định lý ergodic cho $\widehat{H}_n \to H(\xi_0^{n-1})$ khi $N \to \infty$. Theo @prop:kse-rate khi đó hiệu $\widehat{H}_n - \widehat{H}_{n-1}$ là ước lượng tốt hơn. Nhưng độ dài $n$ không thể tăng tùy ý. Vì $\phi$ lõm, trung bình của $\phi(f(w))$ không quá $\phi$ của trung bình. Vậy kỳ vọng của $\widehat{H}_n$ không quá $H(\xi_0^{n-1})$: tính trung bình thì ước lượng này quá thấp. Sai số lớn ngay khi hầu hết các từ xuất hiện một lần hoặc không lần nào. Có không quá $N$ vị trí, nên $\widehat{H}_n \le \log N$. Với $n > \frac{\log N}{h}$, ước lượng $\frac1n \widehat{H}_n$ đo độ dài của dãy chứ không đo entropy.

Ước lượng thứ hai là trung bình của $\frac1n \log R_n$ trên nhiều vị trí bắt đầu. Ước lượng thứ ba đến từ việc nén dữ liệu. Hãy cắt dãy thành các cụm, từ trái sang phải: mỗi cụm là từ ngắn nhất chưa từng là một cụm trước đó. Dãy $0\,0\,1\,0\,1\,1\,0\,1\,0\,0$ trở thành $0 \mid 01 \mid 011 \mid 010 \mid 0$, trong đó cụm cuối cùng chưa hoàn chỉnh.

::: algorithm alg:kse-lempel-ziv (Entropy từ các cụm)
*Đầu vào:* một dãy $x_0 \dots x_{N-1}$. *Đầu ra:* một ước lượng của $h$.

1. Bắt đầu với danh sách chỉ có từ rỗng, và cho $w$ là từ rỗng.
2. Lần lượt với mỗi ký hiệu $s$: nếu từ $ws$ có trong danh sách, thay $w$ bằng $ws$. Nếu không, thêm $ws$ vào danh sách và cho $w$ là từ rỗng.
3. Gọi $c$ là số các từ đã được thêm vào, cộng $1$ nếu $w$ khác từ rỗng. Trả về $\frac{c \log c}{N}$.
:::

```go file=examples/N16/entropy/entropy.go region=phrases
// Phrases returns the number of phrases of x. Each phrase is the shortest
// word that was not a phrase before.
func Phrases(x []byte) int {
    type step struct {
        phrase int
        symbol byte
    }
    number := map[step]int{}
    at, count := 0, 0
    for _, s := range x {
        next := number[step{at, s}]
        if next == 0 {
            count++
            number[step{at, s}] = count
        }
        at = next
    }
    if at != 0 {
        count++
    }
    return count
}
```

Một máy tính có thể lưu một cụm bằng số thứ tự của một cụm trước đó và thêm một ký hiệu, với khoảng $\log_2 c$ bit. Đây là phương pháp nén năm 1978 của Ziv và Lempel [@zivlempel1978]. Với một nguồn ergodic có bảng chữ cái hữu hạn, ta có $\frac{c \log c}{N} \to h$ hầu khắp nơi khi $N \to \infty$. Ta phát biểu điều này mà không chứng minh; hãy xem [@shields1996].

::: example ex:kse-estimates (Một triệu ký hiệu)
Ta lấy ngẫu nhiên $N = 10^6$ ký hiệu của phép dịch Markov trong @ex:kse-rate, có entropy $0.5575$ bit (@fig:kse-returns). Các thời gian quay lại dùng $10^5$ vị trí đầu tiên làm điểm bắt đầu.

| $n$ | $\frac1n \widehat{H}_n$ | $\widehat{H}_n - \widehat{H}_{n-1}$ | trung bình của $\frac1n \log_2 R_n$ |
| --- | --- | --- | --- |
| $4$ | $0.5799$ | $0.5567$ | $0.4569$ |
| $8$ | $0.5683$ | $0.5566$ | $0.4800$ |
| $12$ | $0.5642$ | $0.5552$ | $0.4933$ |
| $16$ | $0.5606$ | $0.5445$ | $0.4979$ |
| $24$ | $0.5419$ | $0.4611$ | $0.4671$ |

Các hiệu là tốt nhất với $n$ nhỏ. Với $n = 24$ dãy này quá ngắn: cả ba con số đều giảm, và $12$ phần trăm các điểm bắt đầu không có lần quay lại nào. Các thời gian quay lại cho các giá trị thấp với mỗi $n$. Thật vậy, theo định lý Kac và bất đẳng thức Jensen, trung bình của $\log R_n$ không quá $H(\xi_0^{n-1})$. Trong dãy này, trung bình của $\log_2 R_n$ thấp hơn $H(\xi_0^{n-1}) / \log 2$ là $0.71$ bit với $n = 8$ và $1.05$ bit với $n = 16$. Vậy tại $n = 16$ trung bình đơn giản vẫn thấp hơn entropy $0.06$ bit, dù $\frac1{16}H(\xi_0^{15})$ cao hơn entropy. Ở đây một hiệu cũng có ích: trung bình của $\log_2 R_{16}$ trừ trung bình của $\log_2 R_8$, rồi chia cho $8$, là $0.5158$. Các cụm của $10^3, 10^4, 10^5, 10^6$ ký hiệu đầu tiên lần lượt cho $0.7459$, $0.7328$, $0.6851$ và $0.6556$ bit.
:::

::: figure fig:kse-returns {fig=n16-kse-returns width=0.85}
Các số $\frac1n \log_2 R_n$ với các vị trí bắt đầu $0, 1000, 2000, 3000, 4000$ của một dãy ngẫu nhiên của phép dịch Markov, và trung bình của chúng trên các vị trí $0, 100, \dots, 499900$ (đường đậm). Đường nằm ngang là entropy, $0.5575$ bit. Một đường cong nằm tại $0$ chừng nào $n + 1$ ký hiệu đầu tiên kể từ vị trí của nó còn bằng nhau, vì khi đó $R_n = 1$.
:::

::: check chk:kse-returns
1. Cho các ký hiệu độc lập và cân đối, với hai giá trị. Trung bình của $R_{10}$ là bao nhiêu?
2. Cắt $1\,1\,1\,1\,1\,1\,1\,1\,1\,1$ thành các cụm như trong @alg:kse-lempel-ziv. Số cụm của một dãy hằng có độ dài $N$ tăng thế nào, và ước lượng là gì khi $N$ lớn?
3. Một dãy có $10^4$ ký hiệu từ một bảng chữ cái gồm $27$ ký hiệu. Với những $n$ nào cận $\widehat{H}_n \le \log N$ nhỏ hơn $n \log 27$?
:::

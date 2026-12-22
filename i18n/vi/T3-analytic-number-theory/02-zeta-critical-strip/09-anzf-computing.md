---
title: "Tính hàm zeta"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/09-anzf-computing.md
source_hash: "b978a7b6"
translator: agent
reviewed_by: ""
---

Mục này nói cách tính $\zeta$ với một sai số đã được chứng minh và với ít công sức, và tìm mười không điểm đầu tiên.

## Chọn N và K

::: algorithm alg:anzf-euler-maclaurin (Hàm zeta với một cận cho sai số)
**Đầu vào:** một số phức $s \neq 1$ và các số nguyên $N \ge 1$, $K \ge 0$ với $\sigma > -2K - 1$.

1. Cộng các số hạng $n^{-s}$ ứng với $n = 1, \dots, N - 1$.
2. Cộng $\frac{N^{1 - s}}{s - 1}$ và $\frac12 N^{-s}$.
3. Đặt $c_1 = \frac{s}{2} N^{-s - 1}$. Với $k = 1, \dots, K$, cộng $B_{2k} c_k$, và đặt $c_{k + 1} = \frac{(s + 2k - 1)(s + 2k)}{(2k + 1)(2k + 2) N^2} \, c_k$.
4. Đặt $E = \frac{|s + 2K + 1|}{\sigma + 2K + 1} \, |B_{2K + 2} \, c_{K + 1}|$.

**Đầu ra:** tổng và cận $E$ cho sai số của nó, theo @thm:anzf-zeta-em.
:::

Trong chương trình, `Power(n, s)` là $n^{-s}$.

```go file=examples/T3/zeta/zeta.go region=em
x := float64(N)
for n := 1; n < N; n++ {
    value += Power(float64(n), s)
}
p := Power(x, s)
value += p*complex(x, 0)/(s-1) + p/2
c := p * s / complex(2*x, 0) // the term of index k without its Bernoulli number, here for k = 1
for k := 1; k <= K; k++ {
    value += complex(Bernoulli(2*k), 0) * c
    a := s + complex(float64(2*k-1), 0)
    c *= a * (a + 1) / complex(x*x*float64((2*k+1)*(2*k+2)), 0)
}
m := float64(2*K + 1)
next := math.Abs(Bernoulli(2*K+2)) * cmplx.Abs(c)
bound = next * cmplx.Abs(s+complex(m, 0)) / (real(s) + m)
return value, bound
```

Chi phí vào khoảng $N + K$ bước. Bảng cho $N$ nhỏ nhất mà với nó cận tại $\frac12 + 100i$ không vượt quá $10^{-10}$.

| $K$ | $1$ | $2$ | $3$ | $5$ | $10$ | $15$ | $20$ | $30$ |
|---|---|---|---|---|---|---|---|---|
| $N$ nhỏ nhất | $14831$ | $1125$ | $347$ | $115$ | $45$ | $33$ | $28$ | $24$ |

Sau vài số hạng $T_k$, phần lợi thêm là nhỏ, vì $N$ không thể xuống dưới khoảng $\frac{|t|}{2\pi} = 16$. Một quy tắc tốt là lấy $K$ từ $10$ tới $20$ và $N$ lớn hơn $\frac{|t|}{2}$ một chút. Mỗi số hạng trong $N$ số hạng còn có một sai số làm tròn, cỡ $10^{-16}$ trong số học thông thường, mà cận này không tính đến. Với $\sigma < 0$, các số hạng lớn, và dùng @eq:anzf-factor với một giá trị tại $1 - s$ thì tốt hơn.

## Các không điểm đầu tiên

Hàm $Z$ nhận giá trị thực và liên tục, và $|Z(t)| = |\zeta(\frac12 + it)|$. Vậy mỗi lần đổi dấu của $Z$ là một không điểm của $\zeta$ trên đường tới hạn (@fig:anzf-hardy-z).

::: figure fig:anzf-hardy-z {fig=t3-anzf-hardy-z width=0.95}
Hàm Hardy $Z(t)$ với $0 \le t \le 50$, trong đó $Z(0) = \zeta(\frac12) = -1.46$. Mười chấm là các không điểm của nó, và tại mỗi không điểm hàm đổi dấu.
:::

::: algorithm alg:anzf-sign-changes (Các không điểm trên đường tới hạn)
**Đầu vào:** các số $0 \le a < b$ và một bước $h > 0$.

1. Tính $Z(t) = e^{i\vartheta(t)} \zeta(\frac12 + it)$ tại $a, a + h, a + 2h, \dots, b$. Lấy $\zeta$ từ @alg:anzf-euler-maclaurin và $\vartheta$ từ @thm:anzf-stirling.
2. Với mỗi bước mà dấu của $Z$ thay đổi, chia đôi khoảng đó. Giữ lại nửa mà trên đó dấu thay đổi, và lặp lại cho tới khi khoảng đủ ngắn.

**Đầu ra:** một không điểm trong mỗi khoảng có đổi dấu. Hai không điểm trong cùng một khoảng thì bị bỏ sót.
:::

Với $h = 0.05$ trên $[0, 50]$, thuật toán tìm được mười không điểm:
$$ \begin{array}{ccccc} 14.134725 & 21.022040 & 25.010858 & 30.424876 & 32.935062 \\ 37.586178 & 40.918719 & 43.327073 & 48.005151 & 49.773832 \end{array} $$
Chứng minh các chữ số này khá ngắn. Tại hai điểm cách mỗi số $5 \cdot 10^{-7}$ về bên trái và về bên phải, các giá trị của $Z$ trái dấu nhau. Với $N = 40$ và $K = 10$, các cận cho sai số nhỏ hơn độ lớn của các giá trị này, và chương trình kiểm tra điều đó. Vậy mỗi số đúng tới sáu chữ số sau dấu chấm. Dưới $14$ không có không điểm nào khác theo @prop:anzf-no-low-zero. Để biết rằng mười số này là tất cả các không điểm tới $50$, ta cần một phép đếm, và phép đếm đó có ở Mục 7.3.

## Công thức Riemann-Siegel

Công thức Euler-Maclaurin tốn khoảng $|t|$ bước cho một giá trị, và như vậy là quá nhiều tại $t = 10^{12}$. Có một công thức với khoảng $\sqrt{t}$ bước. Cho $t > 0$, $m = \lfloor \sqrt{t/2\pi} \rfloor$ và $p = \sqrt{t/2\pi} - m$. Khi đó
$$ Z(t) = 2 \sum_{n \le m} \frac{\cos(\vartheta(t) - t \log n)}{\sqrt n} + (-1)^{m - 1} \Big( \frac{t}{2\pi} \Big)^{-1/4} \, \frac{\cos\big( 2\pi (p^2 - p - \frac1{16}) \big)}{\cos 2\pi p} + O(t^{-3/4}) . $$ {#eq:anzf-riemann-siegel}
Ta nêu công thức này không kèm chứng minh [@titchmarsh1986, Chương 4], [@edwards1974, Chương 7]. Siegel tìm thấy nó trong các bản thảo của Riemann và công bố nó vào năm 1932 [@siegel1932]. Bảng so sánh tổng, và tổng cùng với số hạng hiệu chỉnh, với giá trị đúng.

| $t$ | số số hạng | tổng | có hiệu chỉnh | $Z(t)$ |
|---|---|---|---|---|
| $100$ | $3$ | $2.23945$ | $2.68941$ | $2.69270$ |
| $3000$ | $21$ | $3.42545$ | $3.55975$ | $3.55969$ |

Tại $t = 100$, ba cosin cho $Z$ với sai số không quá $0.004$, trong khi phương pháp thứ nhất cần khoảng $20$ số hạng để đạt cùng sai số đó. Tại $t = 10^{12}$, tổng có $398942$ số hạng. Các phép tính lớn về các không điểm dùng công thức này. Một sai số $O(t^{-3/4})$ mà không nói rõ hằng số thì không chứng minh được chữ số nào, nên ở độ cao nhỏ phương pháp thứ nhất tốt hơn.

::: check chk:anzf-computing
1. Bạn muốn tính $\zeta(\frac12 + 2000i)$ tới mười chữ số. Trước tiên bạn thử $N$ và $K$ nào?
2. Chương trình không thấy lần đổi dấu nào của $Z$ trên một khoảng. Điều này có chứng minh rằng $\zeta$ không có không điểm ở đó không?
3. Tổng trong @eq:anzf-riemann-siegel tại $t = 1000$ có bao nhiêu số hạng?
:::

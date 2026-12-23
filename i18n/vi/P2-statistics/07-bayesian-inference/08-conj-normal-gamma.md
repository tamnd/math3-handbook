---
title: "Mô hình chuẩn với kỳ vọng và phương sai chưa biết"
source: content/P2-statistics/07-bayesian-inference/08-conj-normal-gamma.md
source_hash: "7946efa5"
translator: agent
reviewed_by: ""
---

Trong thực tế, hiếm khi ta biết phương sai của dữ liệu chuẩn. Với hai tham số chưa biết, tiên nghiệm là một phân phối trên nửa mặt phẳng $\{(\mu, \sigma^2)\}$. Các phép biến đổi đại số đơn giản hơn khi dùng độ chính xác $\tau = \frac{1}{\sigma^2}$.

## Tiên nghiệm chuẩn-gamma

Ta nói $(\mu, \tau)$ có phân phối chuẩn-gamma $\operatorname{NG}(\mu_0, \kappa_0, a_0, b_0)$, với $\kappa_0, a_0, b_0 > 0$, nếu $\tau \sim \operatorname{Gamma}(a_0, b_0)$ và, khi biết $\tau$, $\mu \sim \operatorname{N}(\mu_0, \frac{1}{\kappa_0 \tau})$. Như vậy phương sai tiên nghiệm của $\mu$ là một bội của phương sai của dữ liệu: $\kappa_0$ đóng vai trò số quan sát trước đó đứng sau $\mu_0$. Mật độ đồng thời là
$$ \pi(\mu, \tau) \propto \tau^{a_0 - 1} e^{-b_0 \tau} \cdot \tau^{1/2} \exp\Big( -\frac{\kappa_0 \tau (\mu - \mu_0)^2}{2} \Big) . $$

::: theorem thm:conj-normal-gamma (Hậu nghiệm chuẩn-gamma) {lean="none: needs a posterior law in two variables and the Student law as a mixture of normal laws; the proof is long"}
Cho $(\mu, \tau) \sim \operatorname{NG}(\mu_0, \kappa_0, a_0, b_0)$, và cho $X_1, \dots, X_n$ độc lập có phân phối $\operatorname{N}(\mu, \frac1\tau)$ khi biết $(\mu, \tau)$. Đặt $q = \sum_i (x_i - \bar x)^2$. Khi đó:

1. Khi biết dữ liệu, $(\mu, \tau) \sim \operatorname{NG}(\mu_n, \kappa_n, a_n, b_n)$ với
$$ \kappa_n = \kappa_0 + n , \quad \mu_n = \frac{\kappa_0 \mu_0 + n \bar x}{\kappa_n} , \quad a_n = a_0 + \frac n2 , \quad b_n = b_0 + \frac q2 + \frac{\kappa_0 n (\bar x - \mu_0)^2}{2 \kappa_n} . $$
2. Hậu nghiệm biên của $\mu$ là một phân phối $t$ đã dịch chuyển và co giãn: $\frac{\mu - \mu_n}{\sqrt{b_n / (a_n \kappa_n)}} \sim t(2a_n)$ khi biết dữ liệu.
:::

Chứng minh phần 1 là @exr:conj-normal-gamma-proof. Nó nhân tiên nghiệm với hàm hợp lý $\tau^{n/2}\exp\big(-\frac\tau2 (q + n(\bar x - \mu)^2)\big)$ và bù bình phương theo $\mu$, như trong chứng minh của @thm:conj-normal-normal.

::: proof
Phần 2. Khi biết dữ liệu, cho $(\mu, \tau)$ có phân phối hậu nghiệm. Khi đó $Z = \sqrt{\kappa_n \tau}(\mu - \mu_n)$ có phân phối $\operatorname{N}(0, 1)$ khi biết $\tau$. Phân phối có điều kiện của nó không phụ thuộc vào $\tau$, nên $Z$ có phân phối $\operatorname{N}(0, 1)$ và độc lập với $\tau$. Vì $\tau \sim \operatorname{Gamma}(a_n, b_n)$, biến $V = 2b_n\tau$ có phân phối $\operatorname{Gamma}(a_n, \frac12)$, tức là $\chi^2(2a_n)$ với mọi $a_n > 0$, theo quy tắc co giãn của các phân phối gamma. Theo @def:sdist-t,
$$ \frac{Z}{\sqrt{V / (2a_n)}} = \frac{\sqrt{\kappa_n \tau}(\mu - \mu_n)}{\sqrt{b_n \tau / a_n}} = \frac{\mu - \mu_n}{\sqrt{b_n/(a_n\kappa_n)}} $$
có phân phối $t(2a_n)$. Ở đây $2a_n$ có thể là một số thực dương bất kỳ, và @def:sdist-t mở rộng được cho nó với $\chi^2(k) = \operatorname{Gamma}(\frac k2, \frac12)$.
:::

Phép cập nhật có cùng khuôn mẫu như trước. Trọng số độ chính xác $\kappa$ đếm các quan sát, kỳ vọng hậu nghiệm $\mu_n$ là một trung bình có trọng số của $\mu_0$ và $\bar x$, và $b_n$ gom các bình phương độ lệch bên trong mẫu cùng khoảng cách giữa $\bar x$ và $\mu_0$. Phân phối $t$ có đuôi nặng hơn phân phối chuẩn, vì $\sigma$ là bất định.

Gói `examples/P2/bayes` thực hiện phép cập nhật trong vài dòng. `Update` đi theo phần 1 của định lý, và `CredibleMu` dùng phần 2 với phân vị $t$ của gói `examples/P2/dist`.

```go file=examples/P2/bayes/bayes.go region=normal-gamma
// Update returns the posterior after the data xs (thm:conj-normal-gamma).
func (d NormalGamma) Update(xs []float64) NormalGamma {
    n := float64(len(xs))
    xbar := mean(xs)
    q := 0.0
    for _, x := range xs {
        q += (x - xbar) * (x - xbar)
    }
    k := d.Kappa + n
    return NormalGamma{
        Mu:    (d.Kappa*d.Mu + n*xbar) / k,
        Kappa: k,
        A:     d.A + n/2,
        B:     d.B + q/2 + d.Kappa*n*(xbar-d.Mu)*(xbar-d.Mu)/(2*k),
    }
}

// MarginalMu returns the location, the scale and the degrees of freedom of
// the t law of mu: (mu - loc)/scale ~ t(df).
func (d NormalGamma) MarginalMu() (loc, scale, df float64) {
    return d.Mu, math.Sqrt(d.B / (d.A * d.Kappa)), 2 * d.A
}

// CredibleMu returns the equal-tailed credible interval for mu.
func (d NormalGamma) CredibleMu(level float64) (lo, hi float64) {
    loc, scale, df := d.MarginalMu()
    t := dist.UpperT((1-level)/2, df)
    return loc - t*scale, loc + t*scale
}
```

## Tiên nghiệm phẳng và khoảng $t$

Lấy tiên nghiệm phi chính quy $\pi(\mu, \sigma^2) \propto \frac{1}{\sigma^2}$, phẳng theo $\mu$ và theo $\ln \sigma$. Theo $\tau$, nó là $\pi(\mu, \tau) \propto \frac1\tau$, vì $d\sigma^2 = \tau^{-2} d\tau$ về giá trị tuyệt đối.

::: corollary cor:conj-flat-t (Khoảng tin cậy Bayes là khoảng $t$) {lean="none: rests on thm:conj-normal-gamma"}
Với tiên nghiệm $\pi(\mu, \tau) \propto \frac1\tau$ và $n \ge 2$, khi biết dữ liệu,
$$ \frac{\mu - \bar x}{s / \sqrt n} \sim t(n - 1) , \qquad s^2 = \frac{q}{n - 1} . $$
Vậy khoảng tin cậy Bayes đuôi bằng nhau $1 - \alpha$ cho $\mu$ là $\bar x \pm t_{n-1, \alpha/2} \frac{s}{\sqrt n}$, khoảng $t$ của @thm:cint-t-interval.
:::

::: proof
Hậu nghiệm tỉ lệ với $\tau^{-1} \cdot \tau^{n/2} \exp\big(-\frac\tau2(q + n(\mu - \bar x)^2)\big)$. Đây là dạng chuẩn-gamma với $\kappa_n = n$, $\mu_n = \bar x$, $a_n = \frac{n-1}{2}$ và $b_n = \frac q2$, vì $\tau^{n/2 - 1} = \tau^{a_n - 1} \cdot \tau^{1/2}$. Nó chính quy khi $a_n > 0$ và $b_n > 0$, tức là khi $n \ge 2$ và dữ liệu không bằng nhau hết. Khi đó $2a_n = n - 1$ và $\frac{b_n}{a_n \kappa_n} = \frac{q}{(n-1) n} = \frac{s^2}{n}$, và phần 2 của @thm:conj-normal-gamma cho khẳng định.
:::

::: example ex:conj-sleep (Dữ liệu giấc ngủ của Student)
Với mười hiệu số của dữ liệu giấc ngủ (@ex:desc-sleep-pairs), $\bar x = 1.58$ giờ và $s = 1.230$, nên $\frac{s}{\sqrt{10}} = 0.389$. Với $t_{9, 0.025} = 2.262$, khoảng tin cậy Bayes 95% là $[0.70, 2.46]$ giờ, đúng các con số của [[t-interval|khoảng $t$]] trong Chương 5. Ở đây người theo trường phái Bayes có thể nói rằng $\mu$ nằm trong $[0.70, 2.46]$ với xác suất 0.95. Xác suất hậu nghiệm để loại thuốc thứ hai có tác dụng là $P(\mu > 0 \mid x) = P(T_9 > -\frac{1.58}{0.389}) = P(T_9 < 4.06) = 0.9986$.
:::

Hai phương pháp đi đến cùng một khoảng bằng những lập luận khác nhau. Khoảng tin cậy coi $\mu$ là cố định và khoảng là ngẫu nhiên. Khoảng tin cậy Bayes coi khoảng là cố định và $\mu$ là ngẫu nhiên. Với riêng tiên nghiệm này, cả hai cách đọc đều đúng cùng một lúc. Một tiên nghiệm có tính chất này được gọi là một tiên nghiệm khớp xác suất.

::: check chk:conj-normal-gamma
1. Trong @thm:conj-normal-gamma, điều gì xảy ra với $\mu_n$ và $\kappa_n$ khi $\kappa_0 \to 0$?
2. Vì sao hậu nghiệm biên của $\mu$ là một phân phối $t$ chứ không phải một phân phối chuẩn?
:::

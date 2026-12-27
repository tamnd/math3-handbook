---
title: "Tính hàm gamma"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/09-gmfn-computing.md
source_hash: "96704c3b"
translator: agent
reviewed_by: ""
---

Các chương trình cần $\Gamma$ tại các điểm phức, với 15 chữ số đúng và trong thời gian ngắn. Mục này có ba phương pháp. Ở đây $n$ là *khối lượng tính toán*: số thừa số, số số hạng hoặc số nút.

## Các cận và phép dịch chuyển

**A. Phân thức Gauss.** Theo @eq:gz-gauss, $L_n(z) \to \Gamma(z)$ với mọi $z$ không phải là cực điểm. Với $x > 0$ thực, @exr:gmfn-gauss-error chỉ ra rằng $\Gamma(x) = L_n(x) \big( 1 + \frac{x(x + 1)}{2n} + O(n^{-2}) \big)$. Vậy sai số chỉ có cỡ $\frac1n$. Để có thêm một chữ số, ta cần khối lượng tính toán lớn gấp mười lần.

**B. Một phép dịch chuyển và một chuỗi lũy thừa.** Hàm $\operatorname{Log} \Gamma$ có chuỗi lũy thừa @eq:gmfn-taylor-integer tại số nguyên $c$, với bán kính $c$. Nếu $c$ lớn so với $w$, chuỗi hội tụ nhanh. Ta có thể dời mọi $z$ sang phải $m$ bước nhờ @eq:gmfn-log-gamma-shift. Với $z \in \mathbb{C} \setminus (-\infty, 0]$, một số nguyên $m \ge 0$ sao cho $m + \operatorname{Re} z > 0$, $c = m + \lceil \operatorname{Re} z \rceil$ và $w = z + m - c$,
$$ \operatorname{Log} \Gamma(z) = \operatorname{Log} \Gamma(c + w) - \sum_{j=0}^{m-1} \operatorname{Log}(z + j) . $$ {#eq:gmfn-shift-method}
Ở đây $-1 < \operatorname{Re} w \le 0$ và $\operatorname{Im} w = \operatorname{Im} z$. Chuỗi cần $|w| < c$. Số hạng thứ $k$ của chuỗi chứa số $T_k(c) = \sum_{j \ge c} j^{-k}$. Với $k \ge 2$ và $c \ge 2$, so sánh với tích phân của $x^{-k}$ trên $(c - 1, \infty)$ ta được
$$ T_k(c) \le \frac{(c - 1)^{1-k}}{k - 1} , \qquad \Big| \sum_{k > K} \frac{(-1)^k w^k}{k} T_k(c) \Big| \le \frac{c - 1}{K^2} \cdot \frac{q^{K+1}}{1 - q} \quad \text{với } q = \frac{|w|}{c - 1} < 1 . $$ {#eq:gmfn-shift-error}
Với $m$ và $K$ có cỡ $\frac n2$, số $q$ có cỡ $\frac{|w|}{n}$, nên sai số giảm nhanh hơn mọi cấp số nhân. Các số $T_k(c)$ không phụ thuộc vào $w$. Một chương trình chỉ tính chúng một lần.

::: algorithm alg:gmfn-shift (Log Γ bằng một phép dịch chuyển và một chuỗi lũy thừa)
**Đầu vào:** $z \in \mathbb{C} \setminus (-\infty, 0]$ và các số nguyên $m \ge 0$, $K \ge 2$ sao cho $m + \operatorname{Re} z > 0$, $c \ge 2$ và $|w| < c - 1$ đối với các số $c$ và $w$ của bước 1.

**Đầu ra:** một giá trị xấp xỉ của $\operatorname{Log} \Gamma(z)$ với sai số trong @eq:gmfn-shift-error.

1. Đặt $c = m + \lceil \operatorname{Re} z \rceil$ và $w = z + m - c$.
2. Đặt $s = \ln (c - 1)! + (H_{c-1} - \gamma) w$.
3. Với $k = 2, \dots, K$, cộng $\frac{(-1)^k w^k}{k} T_k(c)$ vào $s$.
4. Với $j = 0, \dots, m - 1$, trừ $\operatorname{Log}(z + j)$ khỏi $s$.
5. Trả về $s$.
:::

```go file=examples/N23/gammafn/gammafn.go region=shift
c := m + int(math.Ceil(real(z)))
w := z + complex(float64(m-c), 0)
sum, harmonic := complex(0, 0), 0.0
for j := 1; j < c; j++ {
    sum += complex(math.Log(float64(j)), 0)
    harmonic += 1 / float64(j)
}
sum += complex(harmonic-Euler, 0) * w
power := w
for k := 2; k <= K; k++ {
    power *= -w
    sum -= power * complex(tail(k, c)/float64(k), 0)
}
for j := 0; j < m; j++ {
    sum -= cmplx.Log(z + complex(float64(j), 0))
}
return sum
```

Cũng chương trình này cho $\psi(z)$ nếu ta lấy đạo hàm chuỗi từng số hạng. Đó là hàm `Digamma` của gói.

## Chu tuyến

**C. Quy tắc hình thang trên một parabol.** Tích phân @eq:gmfn-parabola có hàm dưới dấu tích phân chỉnh hình và giảm như $e^{-\mu u^2}$. Ta thay tích phân bằng một tổng với bước $h$ trên $n$ nút $u_k = (k + \frac12) h$, $-\frac n2 \le k < \frac n2$, với $n$ chẵn:
$$ \frac{1}{\Gamma(z)} \approx \frac{h \, \mu^{1-z}}{\pi} \sum_{k=-n/2}^{n/2-1} e^{\mu (1 + iu_k)^2} (1 + iu_k)^{1 - 2z} . $$ {#eq:gmfn-contour-rule}

```go file=examples/N23/gammafn/gammafn.go region=contour
sum := complex(0, 0)
for k := -n / 2; k < n/2; k++ {
    s := complex(1, (float64(k)+0.5)*h)
    sum += cmplx.Exp(complex(mu, 0)*s*s) * cmplx.Pow(s, 1-2*z)
}
return cmplx.Pow(complex(mu, 0), 1-z) * sum * complex(h/math.Pi, 0)
```

Tổng này có hai tham số. Với $\mu$ cố định và $h$ nhỏ, quy tắc là chính xác, nhưng các nút phải vươn tới những điểm mà tại đó $e^{\mu(1 - u^2)}$ nhỏ. Với $z$ gần trục thực, $\mu = \frac{\pi n}{24}$ và $h = \frac6n$ là một lựa chọn tốt. Khi đó nút cuối cùng gần $u = 3$, nơi thừa số mũ có môđun $e^{-8\mu} = e^{-\pi n/3}$. Với $n = 24$ ta có $\mu = \pi$ và $h = \frac14$, và quy tắc cho $1/\Gamma(\frac12)$ với sai số $7.1 \cdot 10^{-12}$. Với $z$ phức, các giá trị khác tốt hơn. Với $z = 2 + 3i$ và 24 nút, hai giá trị này cho sai số tuyệt đối $2.2 \cdot 10^{-7}$, nhưng $\mu = 5.45$ và $h = 0.185$ cho $8.0 \cdot 10^{-12}$. Vì sao một quy tắc với các trọng số bằng nhau lại chính xác đến thế ở đây là chủ đề của @sec:eums-trapezoid. Schmelzer và Trefethen so sánh một số chu tuyến thuộc loại này [@schmelzertrefethen2007].

Bảng dưới đây cho sai số tương đối, tính bằng độ chính xác kép, của $\Gamma(2 + 3i) = -0.0823952727 + 0.0917742874 \, i$ đối với ba phương pháp. Với phương pháp B, $m = K = \frac n2$. Dưới khoảng $10^{-14}$ các số chủ yếu là sai số làm tròn, và chúng thay đổi từ chương trình này sang chương trình khác. @fig:gmfn-errors cho thấy cùng sự so sánh ấy với các $n$ chẵn từ 4 đến 40.

| $n$ | A: phân thức Gauss | B: dịch chuyển và chuỗi | C: chu tuyến |
| --- | --- | --- | --- |
| 8 | $8.7 \cdot 10^{-1}$ | $1.2 \cdot 10^{-2}$ | $1.4 \cdot 10^{-1}$ |
| 16 | $4.6 \cdot 10^{-1}$ | $3.9 \cdot 10^{-6}$ | $7.2 \cdot 10^{-5}$ |
| 24 | $3.1 \cdot 10^{-1}$ | $2.6 \cdot 10^{-10}$ | $2.7 \cdot 10^{-8}$ |
| 32 | $2.4 \cdot 10^{-1}$ | $4.9 \cdot 10^{-15}$ | $8.6 \cdot 10^{-12}$ |
| 1000 | $7.6 \cdot 10^{-3}$ | | |

::: figure fig:gmfn-errors {fig=n23-gmfn-errors width=0.72}
Giá trị $\log_{10}$ của sai số tương đối của $\Gamma(2 + 3i)$ theo khối lượng tính toán $n$, đối với phân thức Gauss (A), phép dịch chuyển với chuỗi lũy thừa (B) và quy tắc chu tuyến (C). Đường nét đứt là sai số làm tròn $10^{-16}$ của một máy tính với độ chính xác kép.
:::

Mỗi phương pháp có chỗ dùng của nó. Phương pháp A không cần hằng số nào và có các cận đã được chứng minh ở cả hai phía với $0 < x \le 1$. Phương pháp B cho lôgarit, nên nó cũng dùng được ở nơi $\Gamma(z)$ quá lớn hoặc quá nhỏ đối với một số trong máy tính. Phương pháp C không cần bảng hằng số, và chỉ thay đổi ít khi dùng cho các hàm khác. Ví dụ tiếp theo cho thấy một thay đổi như vậy.

::: example ex:gmfn-erfc-contour (Hàm sai số bù trên cùng chu tuyến)
Với $x \ge 0$,
$$ e^{x^2} \operatorname{erfc}(x) = \frac{1}{2\pi i} \int_H \frac{e^t}{\sqrt t \, (\sqrt t + x)} \, dt , $$ {#eq:gmfn-erfc-contour}
trong đó $H$ là một chu tuyến Hankel $H_{r,\delta}$ với $0 < \delta < \frac\pi2$ và $\sqrt t$ là căn bậc hai chính. Vì $\operatorname{Re} \sqrt t > 0$, mẫu số khác 0.

*Chứng minh.* Gọi $G(x)$ là vế phải. Hàm $G$ khả vi với $x > 0$ và liên tục với $x \ge 0$, vì $|\sqrt t + x| \ge \operatorname{Re} \sqrt t$ cho một cận khả tích (@thm:mct-parameter-continuity và @thm:mct-parameter-derivative). Thứ nhất, $G(0) = \frac{1}{2\pi i} \int_H \frac{e^t}{t} \, dt = \frac{1}{\Gamma(1)} = 1$. Thứ hai, đạo hàm của $\frac{1}{\sqrt t + x}$ theo $t$ là $-\frac{1}{2 \sqrt t (\sqrt t + x)^2}$. Vậy một lần tích phân từng phần cho
$$ G'(x) = -\frac{1}{2\pi i} \int_H \frac{e^t \, dt}{\sqrt t \, (\sqrt t + x)^2} = -\frac{2}{2\pi i} \int_H \frac{e^t}{\sqrt t + x} \, dt . $$
Với $\frac{1}{\sqrt t + x} = \frac{1}{\sqrt t} - \frac{x}{\sqrt t (\sqrt t + x)}$ và $\frac{1}{\Gamma(1/2)} = \frac{1}{\sqrt\pi}$, ta được $G' = 2xG - \frac{2}{\sqrt\pi}$. Hàm $e^{x^2} \operatorname{erfc}(x)$ thỏa mãn cùng phương trình và có giá trị 1 tại 0. Vậy hai hàm bằng nhau.

Hàm dưới dấu tích phân trong @eq:gmfn-erfc-contour chỉnh hình trên mặt phẳng có vết cắt. Vì $\operatorname{Re} \sqrt t > 0$ và $x \ge 0$, ta có $|\sqrt t + x| \ge |\sqrt t|$, nên môđun của hàm dưới dấu tích phân không vượt quá $|e^t| / |t|$. Do đó các tích phân trên các cung tròn trong chứng minh của @thm:gmfn-hankel tiến tới 0 như trước, và ta có thể thay $H$ bằng một parabol như trong @ex:gmfn-parabola. Trên parabol $t = \mu (1 + iu)^2$ ta có $\sqrt t = \sqrt\mu \, (1 + iu)$, và tích phân trở thành $\frac{\sqrt\mu}{\pi} \int \frac{e^{\mu(1 + iu)^2}}{\sqrt\mu (1 + iu) + x} \, du$. Quy tắc hình thang với 32 nút cho $\operatorname{erfc}(3) = 2.20904969986 \cdot 10^{-5}$ và $\operatorname{erfc}(6) = 2.15197367125 \cdot 10^{-17}$. Không có chữ số nào triệt tiêu, mặc dù $1 - \operatorname{erf}(6)$ bằng $0$ trên một máy tính.
:::

::: pitfall pit:gmfn-log-branch (Log Γ không phải là lôgarit của Γ)
Một chương trình tính $\ln \Gamma$ trên mặt phẳng phức phải trả về $\operatorname{Log} \Gamma(z)$ chứ không phải $\operatorname{Log}(\Gamma(z))$. Với $z = 1 + 5i$ hai số này hơn kém nhau $2\pi i$ (@eq:gmfn-two-logs). Các phần thực bằng nhau, và $\exp$ cho cùng một số với cả hai. Vậy một phép thử chỉ xét $\Gamma(z)$ không phát hiện được lỗi này. Nhưng khi đó một tổng như $\operatorname{Log} \Gamma(z) + \operatorname{Log} \Gamma(w) - \operatorname{Log} \Gamma(z + w)$ sai lệch một bội của $2\pi i$, và một lũy thừa của $\Gamma(z)$ có bước nhảy dọc theo một đường cong mà trên đó $\Gamma(z)$ âm. Hãy thử chương trình bằng @eq:gmfn-log-gamma-shift tại một điểm có phần ảo lớn.
:::

Các phép thử của gói kiểm tra quy tắc chu tuyến tại $z = \frac12$ và tại $z = 2 + 3i$. Chỉ điểm thứ nhất thì không đủ, vì tại đó hàm dưới dấu tích phân có lũy thừa $(1 + iu)^0$.

::: check chk:gmfn-computing
1. Phương pháp A cần bao nhiêu thừa số để có sai số tương đối $10^{-6}$ tại $z = \frac12$?
2. Trong phương pháp B với $z = 2 + 3i$, số $m$ nào cho $|w|/c = \frac{3}{10}$?
3. Trong @eq:gmfn-contour-rule, chỉ ra rằng các nút ứng với $k$ và $-k - 1$ cho các số hạng liên hợp nếu $z$ thực. Điều này giúp ích gì?
:::

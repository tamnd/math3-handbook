---
title: "Tính các miền"
source: content/T3-analytic-number-theory/06-zero-free-regions/09-anzr-computing.md
source_hash: "dfbdd61d"
translator: agent
reviewed_by: ""
---

Các chứng minh cho một dải mỏng ở mọi độ cao. Một máy tính có thể kiểm tra rằng một tập lớn hơn nhiều, với độ cao bị chặn, không chứa không điểm.

## Không có không điểm trong một hình chữ nhật

Theo @thm:argp-argument-principle, số không điểm của $\zeta$ trong một hình chữ nhật không chứa $1$ bằng số vòng của $\zeta(s)$ quanh $0$ khi $s$ chạy một lần dọc theo biên. Các điểm mẫu không chứng minh được gì về số vòng nếu không có một cận của $\zeta'$ ở giữa chúng. Lấy đạo hàm của @eq:anzf-zeta-em với $K = 0$. Phần dư chỉnh hình với $\sigma > -1$, và @eq:cif-estimates trên đường tròn bán kính $\frac12$ quanh $s$ chặn đạo hàm của nó. Với $\sigma \ge 0$ và $N \ge 2$, ta được
$$ |\zeta'(s)| \le \sum_{n < N} \frac{\log n}{n^\sigma} + N^{1 - \sigma} \Big( \frac{\log N}{|s - 1|} + \frac{1}{|s - 1|^2} \Big) + \frac{\log N}{2N^\sigma} + \frac{(|s| + \frac12)(|s| + \frac32)}{6 (\sigma + \frac12) N^{\sigma + 1/2}} . $$ {#eq:anzr-derivative-bound}

::: algorithm alg:anzr-certificate (Không có không điểm trong một hình chữ nhật)
**Đầu vào:** một hình chữ nhật với $\sigma \ge 0$ và $t \ge 1$, và một cận $\varepsilon$ cho sai số của một giá trị của $\zeta$.

1. Bắt đầu với bốn cạnh, coi mỗi cạnh là một đoạn của biên.
2. Với một đoạn có trung điểm $m$ và nửa độ dài $r$, tính $\zeta(m)$ và một cận $D$ của $|\zeta'|$ trên đoạn đó từ @eq:anzr-derivative-bound.
3. Nếu $|\zeta(m)| > Dr + 3\varepsilon$, thì ảnh của đoạn này nằm trong một đĩa không chứa $0$. Cộng thêm độ thay đổi của góc trên đoạn. Nếu không, cắt đoạn thành hai nửa và quay lại bước 2.

**Đầu ra:** tổng của các góc chia cho $2\pi$. Đây là số không điểm trong hình chữ nhật.
:::

```go file=examples/T3/regions/certificate.go region=certificate
m, r := (a+b)/2, cmplx.Abs(b-a)/2
v, eps := value(m)
size := cmplx.Abs(m) + r
D := DerivativeBound(math.Min(real(a), real(b)), size, math.Min(imag(a), imag(b)), int(size)+10)
if cmplx.Abs(v) > D*r+3*eps {
    va, _ := value(a)
    vb, _ := value(b)
    angle += cmplx.Phase(v/va) + cmplx.Phase(vb/v)
    pieces++
    return true
}
return r > 1e-9 && walk(a, m) && walk(m, b)
```

Đoạn mã này là hàm `walk(a, b)` cho đoạn từ $a$ đến $b$. Thuật toán kết thúc nếu không có không điểm nào nằm trên biên. Với hình chữ nhật $0.51 \le \sigma \le 1$, $1 \le t \le 50$, thuật toán dùng $2323$ đoạn và đếm được $0$ vòng (@fig:anzr-argument). Với $0.4 \le \sigma \le 1$, thuật toán dùng $2005$ đoạn và đếm được $10$ vòng. Đó là mười không điểm của Mục 2.9. Do tính đối xứng qua $\sigma = \frac12$, hình chữ nhật $0 \le \sigma \le 0.49$ cũng không chứa không điểm.

Các cận của $\zeta'$ và của sai số cắt cụt đã được chứng minh. Các sai số làm tròn thì chưa: chương trình chấp nhận sai số $10^{-10}$ cho một giá trị mà không có chứng minh. Phép tính bằng số học khoảng sẽ lấp lỗ hổng này.

::: figure fig:anzr-argument {fig=t3-anzr-argument width=0.7}
Ảnh qua $\zeta$ của biên của hình chữ nhật $0.51 \le \sigma \le 1$, $1 \le t \le 20$. Ảnh của cạnh trái là nét liền, của cạnh phải là nét đứt, và của hai cạnh ngắn là chấm chấm. Đường cong đi gần dấu chéo tại $0$ nhưng không đi vòng quanh nó.
:::

## Không có không điểm thực

Với một đặc trưng thực $\chi$ modulo $q$, đặt $S(x) = \sum_{n \le x} \chi(n)$. Bằng phép lấy tổng từng phần, với $\sigma > 0$ và $\chi \neq \chi_0$,
$$ L(\sigma, \chi) = \sigma \int_1^\infty S(x) \, x^{-\sigma - 1} \, dx . $$ {#eq:anzr-l-integral}
Nếu không có $S(x)$ nào âm, thì $L(\sigma, \chi) > 0$ với mọi $\sigma > 0$. Các tổng của $\chi_{-7}$ là $1, 2, 1, 2, 1, 0$. Với $\chi_5$, chúng là $1, 0, -1, 0$, và cách kiểm tra này không cho kết luận.

Khi đó, ta đi từ $\frac12$ đến $1$ theo từng bước. Lấy đạo hàm của @eq:anzr-l-integral và dùng $|1 - \sigma \log x| \le 1 + \sigma \log x$. Ta được
$$ |L'(\sigma, \chi)| \le \int_1^\infty |S(x)| \, (1 + \sigma \log x) \, x^{-\sigma - 1} \, dx . $$ {#eq:anzr-slope}
Hàm dưới dấu tích phân giảm khi $\sigma$ tăng. Vậy một cận tại $\sigma$ đúng với mọi giá trị lớn hơn.

::: algorithm alg:anzr-real-zeros (Hàm L không có không điểm thực)
**Đầu vào:** một biệt thức cơ bản $D$, với $q = |D|$.

1. Tính $S(1), \dots, S(q - 1)$. Nếu không có tổng nào âm, dừng lại: $L(\sigma, \chi_D) > 0$ với $\sigma > 0$.
2. Đặt $\sigma = \frac12$.
3. Tính một cận dưới $v$ của $L(\sigma, \chi_D)$ bằng @alg:anch-l-value và một cận trên $B$ của vế phải của @eq:anzr-slope. Nếu $v$ không dương, dừng lại mà không có kết quả.
4. Thay $\sigma$ bằng $\sigma + 0.99 \frac vB$. Nếu $\sigma \le 1$, quay lại bước 3.

**Đầu ra:** một chứng minh rằng $L(\sigma, \chi_D) > 0$ với $\frac12 \le \sigma \le 1$, không kể sai số làm tròn.
:::

```go file=examples/T3/regions/realzeros.go region=realzeros
S, low, _ := PartialSums(D)
if low >= 0 {
    return 0, math.Inf(1), true
}
chi := characters.Quadratic(D)
least = math.Inf(1)
for sigma := 0.5; sigma <= 1; values++ {
    v, bound := characters.LValue(complex(sigma, 0), chi, 3, 6)
    least = math.Min(least, real(v))
    step := (real(v) - bound - Round) / SlopeBound(S, sigma)
    if step < 1e-7 {
        return values, least, false
    }
    sigma += 0.99 * step
}
return values, least, true
```

| $\lvert D \rvert \le$ | số biệt thức | chỉ cần bước 1 | số giá trị của $L$ | nhiều nhất cho một $D$ | giá trị nhỏ nhất |
|---|---|---|---|---|---|
| $200$ | $122$ | $42$ | $346$ | $30$ | $0.0671$ |
| $1000$ | $607$ | $158$ | $2074$ | $30$ | $0.0671$ |
| $10000$ | $6086$ | $1157$ | $27299$ | $80$ | $0.0223$ |

Trong hai hàng đầu, $D = -163$ cần nhiều giá trị nhất và có giá trị nhỏ nhất. Trong hàng cuối, đó lần lượt là $D = 7213$ và $D = -2787$. Không có trường hợp nào thất bại (@fig:anzr-real-zeros). Vậy $L(s, \chi_D)$ không có không điểm thực nào trên $[\frac12, 1]$ với $|D| \le 10^4$, và do đó, theo @prop:anch-zeros, không có không điểm nào trên $(0, 1)$. Nhận xét về sai số làm tròn cũng đúng ở đây.

::: figure fig:anzr-real-zeros {fig=t3-anzr-real-zeros width=0.85}
Các hàm $L(\sigma, \chi_D)$ trên $[\frac12, 1]$ với $122$ biệt thức cơ bản thỏa mãn $1 < |D| \le 200$. Đường cong nét đậm ứng với $D = -163$. Không có đường cong nào chạm tới $0$. Hình được cắt ở độ cao $3$.
:::

::: check chk:anzr-computing
1. @alg:anzr-certificate làm gì nếu một không điểm nằm trên một cạnh của hình chữ nhật?
2. Tìm các tổng riêng của $\chi_{-8}$ và chứng minh rằng $L(\sigma, \chi_{-8}) > 0$ với $\sigma > 0$.
3. Bảng này có chứng minh rằng không có không điểm ngoại lệ nào với $q \le 10^4$ không?
:::

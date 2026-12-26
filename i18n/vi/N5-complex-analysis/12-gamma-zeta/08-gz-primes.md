---
title: Không điểm và số nguyên tố
source: content/N5-complex-analysis/12-gamma-zeta/08-gz-primes.md
source_hash: "6b93f400"
translator: agent
reviewed_by: ""
---

Công trình của Riemann nối các không điểm của $\zeta$ trong dải tới hạn với các số nguyên tố. Cho $\pi(x)$ là số các số nguyên tố $p \le x$. Với $x$ lớn, $\pi(x)$ gần $x / \ln x$. Mục này chứng minh sự kiện về các không điểm cho ra quy luật này, và nó phát biểu quy luật đó cùng giả thuyết Riemann.

## Không có không điểm trên đường thẳng Re s = 1

Với $\operatorname{Re} s > 1$, nửa mặt phẳng là đơn liên và $\zeta$ không có không điểm ở đó, nên $\zeta$ có một lôgarit (@cor:cint-log-simply-connected). Tích Euler @eq:gz-euler-product và chuỗi $-\ln(1 - w) = \sum_{k \ge 1} w^k / k$ cho một lôgarit như vậy:
$$ \log \zeta(s) = \sum_p \sum_{k = 1}^{\infty} \frac{1}{k \, p^{ks}} . $$ {#eq:gz-log-zeta}
Phần thực của nó là $\ln |\zeta(s)|$. Với $s = \sigma + it$, phần thực của $p^{-kit}$ là $\cos(kt \ln p)$.

::: theorem thm:gz-no-zeros-line (Không có không điểm trên đường thẳng Re s = 1)
Với mọi $t \ne 0$ thực, $\zeta(1 + it) \ne 0$.
:::

::: proof
Với mọi $\phi$ thực,
$$ 3 + 4 \cos \phi + \cos 2\phi = 2 (1 + \cos \phi)^2 \ge 0 . $$
Cho $\sigma > 1$. Lấy phần thực của @eq:gz-log-zeta tại $\sigma$, tại $\sigma + it$ và tại $\sigma + 2it$, với các trọng số $3$, $4$ và $1$:
$$ \ln \big| \zeta(\sigma)^3 \zeta(\sigma + it)^4 \zeta(\sigma + 2it) \big| = \sum_p \sum_{k \ge 1} \frac{3 + 4 \cos \phi_{p,k} + \cos 2\phi_{p,k}}{k \, p^{k\sigma}} \ge 0 , $$
trong đó $\phi_{p,k} = kt \ln p$. Vậy tích $P(\sigma) = \zeta(\sigma)^3 \zeta(\sigma + it)^4 \zeta(\sigma + 2it)$ thỏa $|P(\sigma)| \ge 1$.

Giả sử $\zeta(1 + it) = 0$. Khi đó $\zeta$ có một không điểm cấp $m \ge 1$ nào đó tại $1 + it$, và $|\zeta(\sigma + it)| \le C (\sigma - 1)$ với $\sigma$ gần $1$. Theo @thm:gz-zeta-continuation, $|\zeta(\sigma)| \le \frac{2}{\sigma - 1}$ gần $1$. Vì $2t \ne 0$, $\zeta$ chỉnh hình tại $1 + 2it$, và $\zeta(\sigma + 2it)$ bị chặn. Vậy
$$ |P(\sigma)| \le \frac{8}{(\sigma - 1)^3} \cdot C^4 (\sigma - 1)^4 \cdot C' = 8 C^4 C' (\sigma - 1) , $$
và biểu thức này dần tới $0$ khi $\sigma \to 1^+$. Điều này mâu thuẫn với $|P(\sigma)| \ge 1$.
:::

::: lean thm:gz-no-zeros-line
:::

## Định lý số nguyên tố

::: theorem thm:gz-prime-number (Định lý số nguyên tố)
Khi $x \to \infty$,
$$ \pi(x) \sim \frac{x}{\ln x} , \quad \text{tức là,} \quad \lim_{x \to \infty} \frac{\pi(x) \ln x}{x} = 1 . $$
:::

::: lean thm:gz-prime-number
:::

Hadamard [@hadamard1896] và de la Vallée Poussin [@vallee1896] chứng minh định lý này năm 1896, độc lập với nhau. Cả hai chứng minh đều dựa trên @thm:gz-no-zeros-line, cùng với các cận của $\zeta$ gần đường thẳng $\operatorname{Re} s = 1$ và một tích phân chu tuyến của $\zeta'(s)/\zeta(s)$. Tập sách về lý thuyết số giải tích đưa ra một chứng minh đầy đủ. Tại $x = 10^6$, $\pi(x) = 78498$ và $x / \ln x \approx 72382$, nên tỉ số là $1.08$. Nó dần tới $1$ một cách chậm chạp.

## Giả thuyết Riemann

Riemann tính các không điểm đầu tiên trong dải và viết rằng nhiều khả năng tất cả chúng đều nằm trên đường tới hạn [@riemann1859]. Đây là **giả thuyết Riemann**: mọi không điểm của $\zeta$ trong dải tới hạn $0 < \operatorname{Re} s < 1$ có phần thực bằng $\frac12$. Tính đến tháng 12 năm 2026, chưa có chứng minh hay phản chứng nào của nó đã được bình duyệt. Một bản thảo của OpenAI, đề ngày 11 tháng 12 năm 2026, tuyên bố giả thuyết này cho $\zeta$ và cho hàm zeta của mọi trường số [@openai2026da]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Người ta biết rằng vô hạn không điểm nằm trên đường này, và các tính toán đã kiểm tra hơn $10^{12}$ không điểm đầu tiên nằm ở đó.

Trên đường tới hạn, phương trình hàm cho một hàm thực. Đặt $s = \frac12 + it$ với $t$ thực. Theo @eq:gz-functional-equation, $\Lambda(\frac12 + it) = \Lambda(\frac12 - it) = \overline{\Lambda(\frac12 + it)}$, nên $\Lambda(\frac12 + it)$ thực. Chia cho môđun của thừa số gamma. Hàm Hardy
$$ Z(t) = \frac{\pi^{1/4} \, \Lambda(\frac12 + it)}{|\Gamma(\frac14 + \frac{it}{2})|} = e^{i\vartheta(t)} \, \zeta\Big( \frac12 + it \Big) , \quad e^{i\vartheta(t)} = \frac{\pi^{-it/2} \, \Gamma(\frac14 + \frac{it}{2})}{|\Gamma(\frac14 + \frac{it}{2})|} , $$ {#eq:gz-hardy-z}
là thực và liên tục, và $|Z(t)| = |\zeta(\frac12 + it)|$. Mỗi lần đổi dấu của $Z$ trên một khoảng cho một không điểm của $\zeta$ trên đường tới hạn. Hình mở đầu của chương này cho thấy $|Z(t)|$ với $0 \le t \le 40$, với sáu không điểm $14.1347$, $21.0220$, $25.0109$, $30.4249$, $32.9351$ và $37.5862$.

## Tính hàm zeta

Chuỗi đan dấu @eq:gz-eta hội tụ với $\operatorname{Re} s > 0$, nhưng chậm. Borwein [@borwein2000] đưa ra các trọng số làm cho nó hội tụ nhanh. Với một số nguyên $n \ge 1$ đặt
$$ d_k = n \sum_{i = 0}^{k} \frac{(n + i - 1)! \, 4^i}{(n - i)! \, (2i)!} \quad (0 \le k \le n) . $$
Khi đó với $\operatorname{Re} s \ge \frac12$ tổng đan dấu là
$$ \sum_{m = 1}^{\infty} \frac{(-1)^{m + 1}}{m^s} = \frac{1}{d_n} \sum_{k = 0}^{n - 1} \frac{(-1)^k (d_n - d_k)}{(k + 1)^s} + e_n(s) , $$
và sai số trong $\zeta(s)$ không vượt quá $\frac{2}{(3 + \sqrt8)^n} \cdot \frac{1}{|\Gamma(s)| \, |1 - 2^{1 - s}|}$. Vì $1/|\Gamma(\frac12 + it)| = \sqrt{\cosh(\pi t)/\pi}$ (@exr:gz-gamma-critical), $n$ phải tăng tỉ lệ với $|t|$.

::: algorithm alg:gz-zeta (Hàm zeta bằng các trọng số Borwein)
1. cho $s \ne 1$ và số $n$
2. nếu $\operatorname{Re} s < \frac12$
3. | trả về $2^s \pi^{s - 1} \sin(\frac{\pi s}{2}) \, \Gamma(1 - s) \, \zeta(1 - s)$, với $\Gamma$ theo @alg:gz-lanczos
4. tính $d_0, \dots, d_n$, mỗi số hạng của tổng từ số hạng trước nó
5. đặt $\eta = \sum_{k = 0}^{n - 1} (-1)^k \frac{d_n - d_k}{d_n} (k + 1)^{-s}$
6. trả về $\eta / (1 - 2^{1 - s})$
:::

Bước 3 là @eq:gz-asymmetric với $s$ và $1 - s$ đổi chỗ cho nhau. Bước 5 là tổng.

```go file=examples/N5/zeta/zeta.go region=eta
d := weights(n)
var sum complex128
for k := 0; k < n; k++ {
    e := complex((d[n]-d[k])/d[n], 0)
    if k%2 == 1 {
        e = -e
    }
    sum += e * cmplx.Pow(complex(float64(k+1), 0), -s)
}
return sum
```

Các phép thử kiểm tra $\zeta(2) = \frac{\pi^2}{6}$, $\zeta(4)$, $\zeta(0) = -\frac12$, $\zeta(-1) = -\frac1{12}$ và $\zeta(-3) = \frac1{120}$, và sáu không điểm trên đường tới hạn với $0 < t < 40$. Với $n = 60$ các lần đổi dấu của $Z$ ở gần $14.13$, $21.02$ và $25.01$, và phương pháp chia đôi tìm ra chúng tới $10^{-9}$. @exr:gz-hardy-zeros yêu cầu phép tính này.

::: check chk:gz-primes
1. Kiểm tra đồng nhất thức $3 + 4 \cos \phi + \cos 2\phi = 2 (1 + \cos \phi)^2$.
2. Vì sao chứng minh của @thm:gz-no-zeros-line không dùng được tại $t = 0$?
3. Hàm Hardy đổi dấu gần $14.13$. Vì sao điều này cho một không điểm của $\zeta$ trên đường tới hạn, chứ không chỉ gần nó?
:::

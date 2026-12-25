---
title: "Mọi phương trình với hệ số hằng"
source: content/N9-partial-differential-equations/11-fourier-fundamental/05-pfs-malgrange.md
source_hash: "157b3842"
translator: agent
reviewed_by: ""
---

## Rời khỏi các không điểm

Các không điểm của ký hiệu nằm tại những điểm thực $\xi$. Phép nhân với một hàm mũ đưa toán tử ra xa chúng (@fig:pfs-shift). Với $\lambda \in \mathbb{R}$, $\eta \in \mathbb{R}^n$ và một phân bố $T$, quy tắc tích cho $\partial_l (e^{\lambda\eta \cdot x} T) = e^{\lambda\eta \cdot x} (\partial_l + \lambda\eta_l) T$. Ta lặp lại điều này và được
$$ P(\partial) \big( e^{\lambda\eta \cdot x} T \big) = e^{\lambda\eta \cdot x} \, P(\partial + \lambda\eta) T . $$ {#eq:pfs-shift}
Ký hiệu của $P(\partial + \lambda\eta)$ là $P(2\pi i\xi + \lambda\eta)$. Nói chung nó vẫn có không điểm với mỗi $\lambda$, nhưng chúng tạo thành một tập có độ đo $0$. Wagner không lấy nghịch đảo [@wagner2009]. Ông lấy thương $\overline{P}/P$ có môđun $1$. Thương này để lại một sai số, và ông kết hợp nhiều giá trị của $\lambda$ sao cho các sai số triệt tiêu nhau.

::: lemma lem:pfs-weights (Các trọng số)
Cho $\lambda_0, \dots, \lambda_m$ là các số thực khác nhau và $a_j = \prod_{l \ne j} \frac{1}{\lambda_j - \lambda_l}$, với $0 \le l \le m$. Khi đó $\sum_{j=0}^m a_j \lambda_j^q = 0$ với $q = 0, \dots, m - 1$, và $\sum_{j=0}^m a_j \lambda_j^m = 1$.
:::

::: proof
Cho $Q$ là một đa thức bậc không quá $m$. Khi đó $Q(\lambda) = \sum_j Q(\lambda_j) \prod_{l \ne j} \frac{\lambda - \lambda_l}{\lambda_j - \lambda_l}$, vì cả hai vế có bậc không quá $m$ và bằng nhau tại $m + 1$ điểm. Hệ số của $\lambda^m$ ở vế phải là $\sum_j a_j Q(\lambda_j)$. Lấy $Q(\lambda) = \lambda^q$.
:::

::: lean lem:pfs-weights
:::

## Định lý

::: theorem thm:pfs-malgrange (Định lý Malgrange-Ehrenpreis) {lean="none: Mathlib has no Malgrange-Ehrenpreis theorem and no operator P(D) on distributions"}
Cho $P$ là một đa thức $n$ biến với hệ số phức, khác đa thức không. Khi đó $P(\partial)$ có một nghiệm cơ bản $E \in \mathcal{D}'(\mathbb{R}^n)$.

Gọi $m$ là bậc của $P$ và $P_m = \sum_{|\alpha| = m} a_\alpha z^\alpha$. Chọn $\eta \in \mathbb{R}^n$ với $P_m(\eta) \ne 0$, các số thực khác nhau $\lambda_0, \dots, \lambda_m$, và các trọng số $a_j$ của @lem:pfs-weights. Khi đó
$$ E = \frac{1}{\overline{P_m(2\eta)}} \sum_{j=0}^m a_j \, e^{\lambda_j \eta \cdot x} \, T_j , \qquad \hat T_j(\xi) = \frac{\overline{P(2\pi i\xi + \lambda_j\eta)}}{P(2\pi i\xi + \lambda_j\eta)} , $$ {#eq:pfs-wagner}
là một nghiệm cơ bản.
:::

Khẳng định thứ nhất là **định lý Malgrange-Ehrenpreis**, mà N7 đã phát biểu không kèm chứng minh (@thm:lcvx-malgrange-ehrenpreis). Với đa thức không, định lý sai, vì $0 \ne \delta$.

::: proof
Kế hoạch: $P(\partial)$ của số hạng thứ $j$ là một đa thức theo $\lambda_j$, và các trọng số loại bỏ những lũy thừa thấp hơn của nó.

*Bước 1: tập không điểm của một đa thức khác không trên $\mathbb{R}^n$ có độ đo $0$.* Khi $n = 1$, chỉ có hữu hạn không điểm. Khi $n > 1$, sắp xếp đa thức theo các lũy thừa của $\xi_n$. Có một hệ số là đa thức khác không theo $\xi_1, \dots, \xi_{n-1}$. Theo quy nạp, hệ số này chỉ bằng $0$ trên một tập có độ đo không của $\mathbb{R}^{n-1}$. Với mọi $(\xi_1, \dots, \xi_{n-1})$ khác, có hữu hạn không điểm $\xi_n$, và định lý Fubini cho độ đo $0$. Nói riêng, có một $\eta$ với $P_m(\eta) \ne 0$.

*Bước 2: mẫu số.* Cố định $\lambda \in \mathbb{R}$. Hàm $p(\xi) = P(2\pi i\xi + \lambda\eta)$ là một đa thức theo $\xi$. Phần bậc $m$ của nó là $(2\pi i)^m P_m(\xi)$, nên $p$ khác đa thức không, và tập không điểm của nó có độ đo $0$.

*Bước 3: công thức có nghĩa.* Theo Bước 2, thương $\bar p/p$ xác định hầu khắp nơi. Nó đo được và có môđun $1$. Vậy nó là một phân bố ôn hòa (@prop:tdis-examples) và là biến đổi của đúng một $T_j \in \mathcal{S}'(\mathbb{R}^n)$ (@thm:tdis-isomorphism). Vì $e^{\lambda_j\eta \cdot x}$ trơn, $e^{\lambda_j\eta \cdot x} T_j$ là một phân bố. Nói chung nó không ôn hòa.

*Bước 4: một số hạng.* Cố định $j$ và viết $\lambda = \lambda_j$ và $T = T_j$. Theo @eq:pfs-symbol, biến đổi của $P(\partial + \lambda\eta)T$ bằng $p \cdot \frac{\bar p}{p} = \bar p$ hầu khắp nơi. Cho $\overline P$ là đa thức có các hệ số là liên hợp của các hệ số của $P$. Vì $\xi$, $\lambda$ và $\eta$ là thực, $\bar p(\xi) = \overline P(-2\pi i\xi + \lambda\eta)$. Đây là ký hiệu của $\overline P(-\partial + \lambda\eta)$, và $\hat\delta = 1$. Vậy $P(\partial + \lambda\eta)T = \overline P(\lambda\eta - \partial)\delta$.

Theo @eq:pfs-shift, $P(\partial)(e^{\lambda\eta \cdot x}T) = e^{\lambda\eta \cdot x} \, \overline P(\lambda\eta - \partial)\delta$. Ta chuyển hàm mũ sang bên phải. Theo quy tắc tích, $e^{\lambda\eta \cdot x} (\lambda\eta_l - \partial_l) S = (2\lambda\eta_l - \partial_l)(e^{\lambda\eta \cdot x} S)$ với mỗi phân bố $S$. Ngoài ra $e^{\lambda\eta \cdot x} \delta = \delta$. Do đó
$$ P(\partial) \big( e^{\lambda\eta \cdot x} T \big) = \overline P(2\lambda\eta - \partial) \delta . $$ {#eq:pfs-one-term}

*Bước 5: tổng.* Vế phải là một đa thức theo $\lambda$ bậc không quá $m$, có các hệ số là phân bố. Lũy thừa $\lambda^m$ chỉ đến từ các số hạng $\overline{a_\alpha} (2\lambda\eta)^\alpha$ với $|\alpha| = m$. Vậy hệ số của nó là $\overline{P_m(2\eta)} \, \delta$, với $P_m(2\eta) = 2^m P_m(\eta) \ne 0$. Ta nhân với $a_j$ và cộng theo $j$. Theo @lem:pfs-weights, chỉ còn lại hệ số của $\lambda^m$. Vậy $P(\partial)E = \delta$.
:::

::: figure fig:pfs-shift {fig=n9-pfs-shift width=0.75}
Toán tử $\frac{d^2}{dx^2} + 1$ với $\eta = 1$. Khi $\xi$ chạy trên $\mathbb{R}$, điểm $s = 2\pi i\xi + \lambda$ chạy trên đường thẳng đứng $\operatorname{Re} s = \lambda$. Đường thẳng $\lambda = 0$ chứa hai không điểm $\pm i$ của $s^2 + 1$. Ba đường thẳng $\lambda = 1, 2, 3$ tránh chúng, và các trọng số của ba đường thẳng này là $\frac12$, $-1$ và $\frac12$.
:::

::: example ex:pfs-wagner (Công thức Wagner cho hai toán tử trên đường thẳng)
Cho $\eta = 1$, và cho mọi $\lambda_j$ dương. Với $\lambda > 0$ và $s = 2\pi i\xi + \lambda$, hàm $\frac1s$ là biến đổi của $H(x)e^{-\lambda x}$.

Lấy $P(\partial) = \frac{d}{dx}$, với $m = 1$ và $\overline{P_1(2)} = 2$. Khi đó $\bar s = 2\lambda - s$, và $\bar s/s = -1 + \frac{2\lambda}{s}$. Vậy $e^{\lambda x} T = -\delta + 2\lambda H(x)$. Các trọng số loại bỏ $-\delta$, và @eq:pfs-wagner cho $E = \frac12 \cdot 2H = H$.

Lấy $P(\partial) = \frac{d^2}{dx^2} + 1$, với $m = 2$ và $\overline{P_2(2)} = 4$. Liên hợp của $s^2 + 1$ là $(2\lambda - s)^2 + 1$, nên thương là $1 + \frac{4\lambda^2 - 4\lambda s}{s^2 + 1}$. Các hàm $\frac{1}{s^2 + 1}$ và $\frac{s}{s^2 + 1}$ là biến đổi của $e^{-\lambda x} H(x) \sin x$ và $e^{-\lambda x} H(x) \cos x$. Vậy $e^{\lambda x} T = \delta + 4\lambda^2 H(x) \sin x - 4\lambda H(x) \cos x$. Chỉ $\lambda^2$ còn lại, và $E = H(x) \sin x$. Đây là nghiệm của @ex:pfs-oscillator.

Nếu mọi $\lambda_j$ đều âm, ta được $-H(-x) \sin x$. Vậy kết quả phụ thuộc vào cách chọn các $\lambda_j$.
:::

Theo @prop:lcvx-solve, mỗi phương trình $P(\partial)u = f$ với $P \ne 0$ và $f \in C_c^\infty(\mathbb{R}^n)$ có một nghiệm trơn trên $\mathbb{R}^n$. Nghiệm này không nhất thiết ôn hòa. Người ta biết rằng luôn tồn tại một nghiệm cơ bản ôn hòa. Đó là một định lý khó hơn của Hörmander [@hormander1958] và của Łojasiewicz [@lojasiewicz1959] mà ta không dùng. Với hệ số biến thiên, định lý sai ngay từ cấp $1$ (@exr:pfs-lewy1957).

::: algorithm alg:pfs-wagner (Các trọng số trong công thức Wagner)
Đầu vào: các số thực khác nhau $\lambda_0, \dots, \lambda_m$. Đầu ra: các trọng số $a_0, \dots, a_m$.

1. Với mỗi $j$, bắt đầu với $a_j = 1$, và chia cho $\lambda_j - \lambda_l$ với mỗi $l \ne j$.
2. Kiểm tra rằng $\sum_j a_j\lambda_j^q$ bằng $0$ khi $q < m$ và bằng $1$ khi $q = m$, sai khác sai số làm tròn.
:::

```go file=examples/N9/fourier/fourier.go region=wagner
// Weights returns the numbers a_j, the product of 1/(x_j - x_l) over l != j.
func Weights(x []float64) []float64 {
    a := make([]float64, len(x))
    for j := range x {
        a[j] = 1
        for l := range x {
            if l != j {
                a[j] /= x[j] - x[l]
            }
        }
    }
    return a
}
```

Các trọng số có dấu khác nhau và có thể lớn, nên các số $\lambda_j$ không nên nằm gần nhau.

::: check chk:pfs-malgrange
1. Công thức @eq:pfs-wagner cho gì khi $m = 0$, tức là $P = c \ne 0$?
2. Với $P(\partial) = \partial_t^2 - \Delta$ trên $\mathbb{R}^n \times \mathbb{R}$, ta có thể lấy $\eta = (e_1, 1)$ không? Hãy cho một $\eta$ được phép.
3. Chứng minh dùng ở đâu điều kiện các hệ số là hằng?
:::

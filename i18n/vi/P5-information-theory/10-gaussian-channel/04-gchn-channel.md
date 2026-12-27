---
title: "Kênh có nhiễu chuẩn"
source: content/P5-information-theory/10-gaussian-channel/04-gchn-channel.md
source_hash: "e980a415"
translator: agent
reviewed_by: ""
---

Bên nhận đọc một điện áp. Bên gửi đã đặt điện áp này bằng $x$, và nhiều nhiễu động nhỏ được cộng thêm vào trên đường đi. Định lý giới hạn trung tâm của P1 gợi ý rằng tổng của chúng có phân phối chuẩn. Đây là mô hình thông dụng nhất cho nhiễu trong một dây dẫn hoặc một máy thu vô tuyến.

Với $N > 0$, ta viết $\varphi_N(z) = \frac1{\sqrt{2 \pi N}} e^{-z^2/(2N)}$ cho mật độ của $\mathcal{N}(0, N)$.

::: definition def:gchn-gaussian-channel (Kênh Gauss) {lean="none: một liên kết mới, Mathlib có phân phối chuẩn"}
Cho $N > 0$ và $P > 0$. Trong **kênh Gauss** với công suất nhiễu $N$, mỗi đầu vào là một số thực. Từ đầu vào $x^n = (x_1, \ldots, x_n)$ cho các đầu ra
$$ Y_i = x_i + Z_i , \qquad i = 1, \ldots, n , $$ {#eq:gchn-channel}
trong đó $Z_1, \ldots, Z_n$ độc lập và có phân phối $\mathcal{N}(0, N)$.

Một mã $(n, M)$ gán cho mỗi thông điệp $m$ một từ $x^n(m) \in \mathbb{R}^n$. Bộ giải mã của mã này có các tập rời nhau $D_1, \ldots, D_M$ trong $\mathbb{R}^n$, và trả lời $m$ nếu đầu ra thuộc $D_m$. Mã thỏa mãn **ràng buộc công suất** $P$ nếu
$$ x_1(m)^2 + \cdots + x_n(m)^2 \le nP \qquad \text{với mỗi thông điệp } m . $$ {#eq:gchn-power}
Thương $\frac PN$ là **tỉ số tín hiệu trên nhiễu**.
:::

Tốc độ, sai số $\lambda_m = \mathbb{P}(Y^n \notin D_m)$, sai số trung bình và sai số lớn nhất được định nghĩa như trong @def:cnvs-code. Một tốc độ là đạt được với công suất $P$ nếu có thể chọn các mã của @def:cnvs-achievable sao cho chúng thỏa mãn @eq:gchn-power. Đối với các tập $D_m$, ta chỉ đòi hỏi rằng tích phân của các mật độ trên các tập này tồn tại. Các bộ giải mã trong các chứng minh của chúng ta so sánh hữu hạn tổng của các lôgarit của mật độ, và với các tập của những bộ giải mã này, các tích phân tồn tại.

Vì sao lại lấy bình phương? Công suất của một điện áp $x$ trong một điện trở tăng như $x^2$. Vậy @eq:gchn-power giới hạn công suất trung bình của mỗi từ. Một số riêng lẻ của từ có thể lớn, nếu các số khác nhỏ. Các kỹ sư viết tỉ số $\frac PN$ bằng đêxiben (dB), dưới dạng $10 \log_{10} \frac PN$. Tỉ số 10 là 10 dB, tỉ số 1000 là 30 dB, và tỉ số 2 là khoảng 3 dB.

## Thông tin của một lần dùng kênh

Cho $X$ là một đầu vào ngẫu nhiên độc lập với nhiễu $Z$. Ta cho phép hai loại đầu vào: biến $X$ nhận hữu hạn giá trị, hoặc $X$ có mật độ. Trong cả hai trường hợp, $Y = X + Z$ có mật độ.

::: lemma lem:gchn-output (Mật độ của đầu ra) {lean="none: chưa có trong Mathlib"}
Cho $Z$ có phân phối $\mathcal{N}(0, N)$, và cho $X$ độc lập với $Z$, nhận hữu hạn giá trị hoặc có mật độ, và có $\mathbb{E} X^2 < \infty$. Khi đó $Y = X + Z$ có mật độ
$$ q(y) = \mathbb{E} \, \varphi_N(y - X) . $$ {#eq:gchn-output}
Mật độ này dương, liên tục và không vượt quá $\frac1{\sqrt{2 \pi N}}$, và $\mathbb{E} Y^2 = \mathbb{E} X^2 + N$. Vậy $q$ là mật độ thuần, và $h(Y)$ tồn tại.
:::

::: proof
Giả sử $X$ nhận các giá trị $x$ với các xác suất $p(x)$. Khi đó $\mathbb{P}(Y \le t) = \sum_x p(x) \, \mathbb{P}(Z \le t - x)$. Vậy $\sum_x p(x) \varphi_N(y - x)$ là một mật độ của $Y$. Nếu $X$ có mật độ thì công thức chính là @thm:convolution-density. Hàm $\varphi_N$ dương, bị chặn bởi $\varphi_N(0)$, và có đạo hàm bị chặn, chẳng hạn $|\varphi_N'| \le L$. Phép lấy trung bình theo $X$ giữ hai tính chất đầu, và cho $|q(y) - q(y')| \le L \, |y - y'|$. Cuối cùng, $\mathbb{E}(X + Z)^2 = \mathbb{E} X^2 + 2 \, \mathbb{E} X \, \mathbb{E} Z + \mathbb{E} Z^2$ theo tính độc lập, và $\mathbb{E} Z = 0$.
:::

Với các chữ cái, thông tin là $I(X; Y) = H(Y) - H(Y \mid X)$. Nếu đầu vào là $x$ thì $Y = x + Z$ có entropy $h(Z)$ với mỗi $x$, theo @prop:gchn-scaling. Vậy với kênh này, ta đặt
$$ I(X; Y) = h(X + Z) - h(Z) . $$ {#eq:gchn-information}
Nếu $X$ nhận hữu hạn giá trị thì đây cũng là trung bình của một độ phân kỳ, như trong @eq:mutu-mean-divergence:
$$ I(X; Y) = \sum_x p(x) \int \varphi_N(y - x) \log \frac{\varphi_N(y - x)}{q(y)} \, dy . $$ {#eq:gchn-mean-divergence}
Để thấy điều đó, ta tách lôgarit. Phần thứ nhất cho $-h(Z)$ với mỗi $x$. Phần thứ hai cho $-\int q \log q = h(Y)$, theo @eq:gchn-output. Cả hai phần đều hội tụ: ta có $p(x) \varphi_N(y - x) \le q(y) \le \varphi_N(0)$ với mỗi giá trị $x$, nên $|\log q(y)|$ không vượt quá một đa thức bậc 2 theo $y$.

## Công thức dung lượng

::: theorem thm:gchn-capacity-formula (Công thức dung lượng) {lean="none: một liên kết mới, chưa có trong Mathlib"}
Cho $Z$ có phân phối $\mathcal{N}(0, N)$. Với mỗi $X$ độc lập với $Z$, nhận hữu hạn giá trị hoặc có mật độ, và thỏa mãn $\mathbb{E} X^2 \le P$, ta có
$$ h(X + Z) - h(Z) \le C = \frac12 \log \Big( 1 + \frac PN \Big) . $$ {#eq:gchn-capacity}
Dấu bằng xảy ra khi và chỉ khi $X$ có phân phối $\mathcal{N}(0, P)$.
:::

::: proof
Theo @lem:gchn-output, biến $Y = X + Z$ có mật độ thuần và $\mathbb{E} Y^2 \le P + N$. Vậy @thm:gchn-gaussian-maximum cho $h(Y) \le \frac12 \log(2 \pi e (P + N))$. Ta trừ $h(Z) = \frac12 \log(2 \pi e N)$ và được @eq:gchn-capacity.

Dấu bằng xảy ra khi và chỉ khi $Y$ có phân phối $\mathcal{N}(0, P + N)$. Nếu $X$ có phân phối $\mathcal{N}(0, P)$ thì điều này đúng theo @ex:jd-normal-sum. Ngược lại, giả sử $Y$ có phân phối này. Với mỗi số thực $t$, các biến dương độc lập $e^{tX}$ và $e^{tZ}$ thỏa mãn $\mathbb{E} e^{tX} \, \mathbb{E} e^{tZ} = \mathbb{E} e^{tY}$. Vậy theo @prop:mgf-normal, ta có $\mathbb{E} e^{tX} = e^{(P + N) t^2/2 - N t^2/2} = e^{P t^2/2}$. Theo @thm:mgf-uniqueness, biến $X$ có phân phối $\mathcal{N}(0, P)$.
:::

Số $C$ đóng vai trò của dung lượng trong Chương 7. Hai mục tiếp theo chứng minh rằng $C$ là ranh giới cho tốc độ của các mã.

| $\frac PN$ | tính bằng đêxiben | $C$ |
| --- | --- | --- |
| 1 | 0 | 0.500 |
| 3 | 4.8 | 1.000 |
| 15 | 11.8 | 2.000 |
| 100 | 20 | 3.329 |
| 1000 | 30 | 4.984 |

Khi công suất nhỏ, ta có $\ln(1 + t) \approx t$, nên $C$ vào khoảng $\frac{P}{2N} \log e$, và công suất gấp đôi cho số bit gần gấp đôi. Khi công suất lớn, công suất gấp đôi chỉ thêm khoảng nửa bit.

## Ít mức

Một đầu vào chuẩn nhận mọi giá trị thực. Các máy phát thật chỉ dùng một ít mức cố định. Lấy $m$ mức cách đều nhau, đối xứng qua 0 và có xác suất bằng nhau. Với trung bình bình phương $P$, các mức này là
$$ x_j = (2j - 1 - m) \sqrt{\frac{3P}{m^2 - 1}} , \qquad j = 1, \ldots, m . $$ {#eq:gchn-levels}
Theo @thm:gchn-capacity-formula, các mức này mất một phần so với $C$. Phần bị mất là bao nhiêu?

Thông tin @eq:gchn-mean-divergence là một tích phân mà ta phải tính bằng chương trình. Thay $y = x + z$. Khi đó tích phân theo $z$ có thừa số trơn $\varphi_N(z)$ và một lôgarit tăng chậm. Chương trình cộng các giá trị trên một lưới mịn. Một cận cho đạo hàm cấp hai khống chế sai số, và @exr:gchn-many-levels suy ra cận này. Với bước 0.001, tổng khác tích phân ít hơn 0.0001 trong bảng dưới đây. Việc làm tròn bên trong máy tính không được tính vào cận này.

```go file=examples/P5/gaussian/gaussian.go region=information
// Information returns I(X; Y) in bits for Y = X + Z with normal noise Z of
// the power 1. The input has the values x with the chances p. The integral
// over the noise z is a sum with the given step from -10 to 10.
func Information(x, p []float64, step float64) float64 {
    sum := 0.0
    for i := -int(10 / step); i <= int(10/step); i++ {
        z := float64(i) * step
        density := math.Exp(-z*z/2) / math.Sqrt(2*math.Pi)
        for j := range x {
            q := 0.0
            for k := range x {
                d := x[j] - x[k]
                q += p[k] * math.Exp(-d*d/2-d*z)
            }
            sum -= density * p[j] * math.Log2(q)
        }
    }
    return sum * step
}
```

::: example ex:gchn-levels (Hai, bốn và tám mức)
Bảng cho $I(X; Y)$ với công suất nhiễu 1 và các mức có xác suất bằng nhau @eq:gchn-levels.

| $\frac PN$ theo dB | 2 mức | 4 mức | 8 mức | $C$ |
| --- | --- | --- | --- | --- |
| 0 | 0.486 | 0.495 | 0.496 | 0.500 |
| 5 | 0.859 | 0.987 | 0.996 | 1.029 |
| 10 | 0.997 | 1.582 | 1.634 | 1.730 |
| 15 | 1.000 | 1.964 | 2.341 | 2.514 |
| 20 | 1.000 | 2.000 | 2.901 | 3.329 |

Tại 0 dB, hai mức mất ít hơn 3 phần trăm. Tại 20 dB, hai mức vô dụng cho các tốc độ cao, vì hai mức không bao giờ mang hơn 1 bit. Tổng quát, $m$ mức có xác suất bằng nhau mang không quá $\log m$ bit, vì $q(y) \ge \frac1m \varphi_N(y - x)$ làm cho mỗi lôgarit trong @eq:gchn-mean-divergence không vượt quá $\log m$.
:::

@fig:gchn-capacity vẽ chính các đường cong này. Với mỗi số mức, đường cong đi sát $C$ một đoạn rồi trở nên nằm ngang. Vì vậy một modem tốt thay đổi tập mức của mình khi nhiễu thay đổi.

::: figure fig:gchn-capacity {fig=p5-gchn-capacity width=1.0}
Dung lượng $C = \frac12 \log(1 + \frac PN)$ theo tỉ số tín hiệu trên nhiễu tính bằng đêxiben, và thông tin cho hai, bốn và tám mức có xác suất bằng nhau với cùng công suất, tất cả tính bằng bit cho mỗi lần dùng kênh.
:::

::: check chk:gchn-channel
1. Một mã có độ dài 4 có ràng buộc công suất $P = 1$. Mã này được phép dùng những từ nào trong các từ $(1, 1, 1, 1)$, $(2, 0, 0, 0)$ và $(2, 1, 0, 0)$?
2. Tỉ số tín hiệu trên nhiễu là 20 dB. Tỉ số $\frac PN$ là bao nhiêu, và $C$ thay đổi thế nào nếu công suất nhiễu giảm một nửa?
3. Vì sao $h(X + Z) - h(Z)$ vẫn là số đó nếu mọi điện áp được đo bằng milivôn?
4. Các mức $-3, -1, 1, 3$ có xác suất bằng nhau và $N = 1$. Tính $P$ và $C$.
:::

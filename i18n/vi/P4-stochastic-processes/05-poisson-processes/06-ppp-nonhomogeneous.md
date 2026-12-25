---
title: Cường độ thay đổi theo thời gian
source: content/P4-stochastic-processes/05-poisson-processes/06-ppp-nonhomogeneous.md
source_hash: "3ddb7ba6"
translator: agent
reviewed_by: ""
---

Tệp dữ liệu về các thảm họa mỏ than ở Anh ghi ngày tháng của $191$ vụ nổ trong khoảng từ $1851$ đến $1962$ làm chết từ mười người trở lên [@jarrett1979; @canty2025]. Trong số đó, $125$ vụ xảy ra trong $40$ năm đầu và $66$ vụ trong $72$ năm cuối. Một cường độ hằng số không mô tả được điều này. Ta cần một cường độ $\lambda(t)$ phụ thuộc vào thời gian.

Cho $\lambda \colon [0, \infty) \to [0, \infty)$ là đo được, với $m(t) = \int_0^t \lambda(s) \, ds < \infty$ với mỗi $t$. Một quá trình điểm Poisson trên $[0, \infty)$ với cường độ $\lambda(t) \, dt$ là một **quá trình Poisson không thuần nhất** với hàm cường độ $\lambda$. Số điểm trong $(s, t]$ có phân phối $\operatorname{Poisson}(m(t) - m(s))$. Các điểm có thời điểm phân biệt, vì cường độ không có nguyên tử.

## Phép đổi thời gian

::: proposition prop:ppp-time-change (Phép đổi thời gian) {lean="none: chứng minh cần phần của định lý ánh xạ nói rằng các điểm ảnh phân biệt, mà Lean chưa có"}
Đặt $m(\infty) = \lim_{t \to \infty} m(t) \in [0, \infty]$.

1. Cho $(M_t)_{t \ge 0}$ là một quá trình Poisson cường độ $1$. Khi đó $N_t = M_{m(t)}$ đếm, hầu chắc chắn với mọi $t$, các điểm tính đến $t$ của một quá trình Poisson không thuần nhất với hàm cường độ $\lambda$.
2. Cho $T_1 < T_2 < \cdots$ là các điểm của một quá trình Poisson không thuần nhất với hàm cường độ $\lambda$. Khi đó $m(T_1), m(T_2), \ldots$ là các điểm của một quá trình Poisson thuần nhất cường độ $1$ trên $[0, m(\infty))$.
:::

::: proof
@exr:ppp-time-change chứng minh phần 1. Với phần 2, lưu ý rằng $m$ liên tục và tăng, với $m(0) = 0$. Với $0 \le y < m(\infty)$, gọi $t$ là số lớn nhất có $m(t) = y$. Khi đó $\{s : m(s) \le y\} = [0, t]$, và khối lượng của nó là $m(t) = y$. Các tập $[0, y]$ tạo thành một π-hệ, nên ảnh của $\lambda(s) \, ds$ qua $m$ là độ đo Lebesgue trên $[0, m(\infty))$, theo @prop:salg-sigma-finite-uniqueness. Nếu $m(\infty) < \infty$ thì tập trên đó $m(s) = m(\infty)$ có khối lượng $0$, nên hầu chắc chắn nó không chứa điểm nào, và ta bỏ nó đi. Bây giờ @thm:ppp-mapping cho khẳng định cần chứng minh. Hàm $m$ bảo toàn thứ tự của các điểm, và các ảnh phân biệt hầu chắc chắn.
:::

Phần 1 cho một cách lấy mẫu thứ hai, bên cạnh @alg:ppp-thin. Phần 2 cho một cách kiểm tra một mô hình: với $m$ đúng, các khoảng cách giữa các giá trị $m(T_i)$ độc lập với phân phối $\operatorname{Exp}(1)$ khi $m(\infty) = \infty$.

## Hàm hợp lý

Giả sử quá trình được quan sát trên một cửa sổ $[a, b)$, với các điểm $x_1 < \cdots < x_n$, và đặt $m = \int_a^b \lambda(s) \, ds$. Theo @prop:ppp-conditional, khi biết số $n$, các điểm là $n$ lần rút độc lập từ mật độ $\lambda / m$, xếp theo thứ tự tăng. Vậy các điểm đã sắp thứ tự có mật độ
$$ e^{-m} \frac{m^n}{n!} \cdot n! \prod_{i=1}^{n} \frac{\lambda(x_i)}{m} = e^{-m} \prod_{i=1}^{n} \lambda(x_i) , $$ {#eq:ppp-likelihood}
trong đó đã tính cả thừa số $\mathbb{P}(N = n)$. Một phép khớp chọn hàm cường độ trong một họ sao cho @eq:ppp-likelihood lớn nhất với các điểm quan sát được. Đây là phương pháp hợp lý cực đại.

Với cường độ hằng $r$, lôgarit là $n \ln r - r (b - a)$, đạt giá trị lớn nhất tại $r = n/(b - a)$. Xét một cường độ có giá trị $r_1$ trước một thời điểm $c$ và $r_2$ từ $c$ trở đi, và gọi $n_1$ và $n_2$ là số điểm trước và sau $c$. Với $c$ cố định, các cường độ tốt nhất là $r_1 = n_1/(c - a)$ và $r_2 = n_2/(b - c)$, và khi đó lôgarit là
$$ \ell(c) = n_1 \ln \frac{n_1}{c - a} + n_2 \ln \frac{n_2}{b - c} - n . $$ {#eq:ppp-profile}
Giữa hai điểm kề nhau, $n_1$ và $n_2$ không đổi, và $\ell$ lồi theo $c$ vì $-\ln$ là hàm lồi. Vậy giá trị lớn nhất của nó nằm ở một đầu mút của khoảng cách. Do đó ta chỉ cần thử các điểm $x_i$, một lần với $x_i$ được tính trước thời điểm thay đổi và một lần sau.

::: algorithm alg:ppp-changepoint (Khớp một cường độ có một lần thay đổi) {lean="none: thư viện này chưa phát biểu vòng lặp qua các thời điểm thay đổi"}
```go file=examples/P4/pointproc/pointproc.go region=changepoint
// TwoLevel is a fitted rate with the value R1 on [a, C) and R2 on [C, b].
type TwoLevel struct {
    C, R1, R2 float64
    N1, N2    int     // the numbers of points before C and from C on
    Gain      float64 // log-likelihood minus that of a constant rate
}

// level returns n ln(n/s), the largest value of n ln(r) - r s + n over r.
func level(n int, s float64) float64 {
    if n == 0 {
        return 0
    }
    return float64(n) * math.Log(float64(n)/s)
}

// FitTwoLevel maximizes the likelihood of a two-level rate on [a, b] for
// sorted points x inside (a, b). It tries each x[i] as the change time, with
// x[i] counted after the change or before it.
func FitTwoLevel(x []float64, a, b float64) TwoLevel {
    n := len(x)
    best := TwoLevel{Gain: math.Inf(-1)}
    for i, c := range x {
        for k := i; k <= i+1; k++ {
            gain := level(k, c-a) + level(n-k, b-c) - level(n, b-a)
            if gain > best.Gain {
                best = TwoLevel{c, float64(k) / (c - a), float64(n-k) / (b - c), k, n - k, gain}
            }
        }
    }
    return best
}
```
:::

::: example ex:ppp-coal (Khi nào các mỏ than trở nên an toàn hơn?)
Ta lấy cửa sổ từ đầu năm $1851$ đến cuối năm $1962$, tức là $112$ năm. Cường độ hằng khớp tốt nhất là $191/112 = 1.705$ thảm họa mỗi năm. Phép khớp hai mức có thời điểm thay đổi ngay sau thảm họa ngày $10$ tháng Ba năm $1890$. Các cường độ của nó là $125/39.19 = 3.190$ mỗi năm trước đó và $66/72.81 = 0.906$ mỗi năm sau đó. Vậy cường độ giảm khoảng $3.5$ lần (@fig:ppp-coal).

Họ hai mức chứa các cường độ hằng, nên hàm hợp lý tốt nhất của nó không bao giờ nhỏ hơn. Mức tăng của lôgarit là $36.56$. Mức này có lớn hơn những gì sự ngẫu nhiên tạo ra không? Phép thử Go mô phỏng $10^4$ quá trình với cường độ hằng $1.705$ trên cùng cửa sổ, với hạt giống $6$, và khớp một thời điểm thay đổi cho mỗi quá trình. Mức tăng lớn nhất trong các lần chạy này là $13.69$. Vậy một cường độ hằng không giải thích được dữ liệu. Trong $2000$ quá trình mô phỏng từ cường độ hai mức đã khớp, thời điểm thay đổi được khớp có độ lệch chuẩn $2.0$ năm.
:::

::: figure fig:ppp-coal {fig=p4-ppp-coal width=1.0}
Số thảm họa mỏ than tính đến mỗi ngày từ $1851$ đến $1962$, và trung bình $m(t)$ của cường độ hai mức đã khớp, với các độ dốc $3.190$ và $0.906$ mỗi năm. Đường nét đứt là cường độ hằng $1.705$.
:::

Cường độ thực có thể đã thay đổi dần qua nhiều năm, và dữ liệu không cho biết số thợ mỏ hay số mỏ.

::: check chk:ppp-nonhomogeneous
1. Khách hàng tới với cường độ $\lambda(t) = 6t$ mỗi giờ trong giờ đầu tiên. Hãy tìm xác suất để không ai tới trong nửa giờ đầu, và phân phối của thời điểm đến của một khách hàng khi biết rằng có đúng một người tới trong giờ đó.
2. Làm thế nào để lấy mẫu các thời điểm đến của câu 1 từ các khoảng cách mũ?
3. Trong @eq:ppp-profile, tại sao tập dữ liệu về các thảm họa không cho phép $c \to a$ thắng nhờ một cường độ $n_1/(c - a)$ tiến tới vô cùng?
:::

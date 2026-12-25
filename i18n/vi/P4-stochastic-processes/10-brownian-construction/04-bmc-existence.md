---
title: Chuyển động Brown từ định lý Kolmogorov
source: content/P4-stochastic-processes/10-brownian-construction/04-bmc-existence.md
source_hash: "7e1f9c67"
translator: agent
reviewed_by: ""
---

Chương 1 cho một quá trình có các phân phối đúng, và mục trước sửa lại các quỹ đạo của nó. Chỉ còn thiếu một mômen. Cho $Z \sim N(0, 1)$. Tích phân từng phần cho $\mathbb{E}[Z^{2m}] = (2m - 1) \, \mathbb{E}[Z^{2m - 2}]$, nên
$$ \mathbb{E}[Z^{2m}] = (2m - 1)!! = 1 \cdot 3 \cdot 5 \cdots (2m - 1) . $$ {#eq:bmc-double-factorial}
Nếu $X_t - X_s \sim N(0, \lvert t - s \rvert)$, thì số gia có phân phối của $\lvert t - s \rvert^{1/2} Z$, và
$$ \mathbb{E} \lvert X_t - X_s \rvert^{2m} = (2m - 1)!! \, \lvert t - s \rvert^m . $$ {#eq:bmc-increment-moments}

::: theorem thm:bmc-existence (Sự tồn tại của chuyển động Brown) {lean="none: một chuyển động Brown liên tục cần định lý Kolmogorov-Chentsov, và Mathlib có IsBrownianReal nhưng không có cách dựng"}
Có một không gian xác suất với một chuyển động Brown $(B_t)_{t \ge 0}$ sao cho $B_0 = 0$ và mọi quỹ đạo đều liên tục.
:::

::: proof
Hàm $\min(s, t)$ nửa xác định dương trên $[0, \infty)$ (@eq:brown-min-psd). Vậy theo @cor:kext-existence có một quá trình Gauss $X$ với kỳ vọng $0$ và hiệp phương sai $\min(s, t)$. Các số gia của nó thỏa mãn $\operatorname{Var}(X_t - X_s) = t + s - 2 \min(s, t) = \lvert t - s \rvert$. Theo @eq:bmc-increment-moments với $m = 2$,
$$ \mathbb{E} \lvert X_t - X_s \rvert^4 = 3 \lvert t - s \rvert^2 . $$ {#eq:bmc-fourth}
Đây là @eq:bmc-moment với $\alpha = 4$, $\beta = 1$ và $C_T = 3$. Vậy @thm:bmc-kolmogorov-chentsov cho một bản sửa đổi $\tilde X$ có mọi quỹ đạo liên tục. Nó có cùng các phân phối hữu hạn chiều với $X$, nên nó là một chuyển động Brown. Đặc biệt $\tilde X_0 = 0$ hầu chắc chắn. Đặt $B_t = \tilde X_t - \tilde X_0$. Quá trình này không phân biệt được với $\tilde X$, nó bắt đầu tại $0$, và mọi quỹ đạo của nó đều liên tục.
:::

Mômen bậc hai là không đủ: $\mathbb{E} \lvert X_t - X_s \rvert^2 = \lvert t - s \rvert$ có số mũ $1$, như với quá trình Poisson. Hai quá trình có các số gia cùng phương sai khi cường độ bằng $1$. Mômen bậc bốn phân biệt chúng, vì một bước nhảy hiếm cỡ $1$ giữ mọi mômen của nó ở cỡ $\lvert t - s \rvert$.

Với $\alpha = 4$ và $\beta = 1$, các quỹ đạo có các bậc Hölder nhỏ hơn $\frac14$. Các mômen bậc cao hơn cho kết quả tốt hơn.

::: corollary cor:bmc-holder (Các bậc Hölder nhỏ hơn 1/2) {lean="none: chứng minh dựa vào định lý Kolmogorov-Chentsov, mà Lean chưa có"}
Cho $B$ là một chuyển động Brown. Hầu chắc chắn, với mỗi $\gamma \in (0, \frac12)$ và mỗi $T > 0$, quỹ đạo của $B$ liên tục Hölder bậc $\gamma$ trên $[0, T]$.
:::

::: proof
Cho $m \ge 2$. Theo @eq:bmc-increment-moments, @eq:bmc-moment đúng với $\alpha = 2m$ và $\beta = m - 1$. Vậy $B$ có một bản sửa đổi $\tilde B^{(m)}$ mà các quỹ đạo liên tục Hölder trên mỗi $[0, T]$ với mỗi bậc nhỏ hơn $\frac{m - 1}{2m} = \frac12 - \frac1{2m}$. Hầu hết mọi quỹ đạo của $B$ đều liên tục. Vậy theo @prop:bmc-indistinguishable, $B$ không phân biệt được với $\tilde B^{(m)}$, và có một biến cố $\Omega_m$ có xác suất $1$ trên đó hai quỹ đạo bằng nhau. Trên $\bigcap_{m \ge 2} \Omega_m$, quỹ đạo của $B$ liên tục Hölder trên $[0, T]$ với mỗi bậc nhỏ hơn $\frac12$, vì $\frac12 - \frac{1}{2m} \to \frac12$.
:::

Một chương trình không thể kiểm tra mọi cặp $s, t$ của một lưới mịn, nhưng nó có thể kiểm tra các bước của mọi lưới nhị phân. Theo @eq:bmc-chain, số
$$ K_n(\gamma) = \max_{j \le n} 2^{j \gamma} M_j $$ {#eq:bmc-dyadic-quotient}
khống chế thương Hölder của quỹ đạo trên $D_n$, sai khác một thừa số chỉ phụ thuộc vào $\gamma$. Và bản thân $K_n(\gamma)$ là một cực đại của các thương Hölder. @fig:bmc-holder vẽ nó cho một quỹ đạo.

::: figure fig:bmc-holder {fig=p4-bmc-holder width=1.0}
Thương Hölder nhị phân $K_n(\gamma)$ của một quỹ đạo mô phỏng với $2^{20}$ bước, với hạt giống numpy $2$, cho các bậc $\gamma = 0.4$, $0.5$ và $0.6$. Với $\gamma = 0.4$, nó giữ giá trị $2.38$ từ $n = 3$ trở đi. Từ $n = 4$ đến $n = 20$, nó tăng từ $2.93$ lên $5.59$ khi $\gamma = 0.5$, và từ $3.61$ lên $22.38$ khi $\gamma = 0.6$.
:::

## Hai cách dựng

Đây là cách dựng thứ hai của chuyển động Brown, sau cách dựng của Lévy. Cách dựng của Lévy là một tổng các hàm tường minh với các hệ số chuẩn độc lập, và một chương trình có thể làm theo nó. Mỗi mức điền các trung điểm của mức trước.

::: algorithm alg:bmc-levy (Các trung điểm của Lévy) {lean="none: thư viện này chỉ có các hiệp phương sai của một bước, chưa có phân phối đồng thời"}
Biết các giá trị tại hai đầu mút của một khoảng độ dài $h$, giá trị tại trung điểm là trung bình của chúng cộng một biến $N(0, h/4)$ độc lập. Sau $n$ mức, quỹ đạo được biết tại các thời điểm $k 2^{-n}$, với đúng phân phối đồng thời.

```go file=examples/P4/brownian/brownian.go region=levy
// LevyPath returns a Brownian path at the times k/2^n. Level j fills the
// midpoints of the intervals of length h = 2^(1-j): the mean of the two ends
// plus a normal variable with the variance h/4.
func LevyPath(rng *rand.Rand, n int) []float64 {
    size := 1 << n
    b := make([]float64, size+1)
    b[size] = rng.NormFloat64()
    for gap := size; gap > 1; gap /= 2 {
        sd := math.Sqrt(float64(gap)/float64(size)) / 2
        for k := 0; k < size; k += gap {
            b[k+gap/2] = (b[k]+b[k+gap])/2 + sd*rng.NormFloat64()
        }
    }
    return b
}
```
:::

Cách dựng của mục này không cho một công thức như vậy. Bù lại, nó chỉ cần các phân phối và một cận mômen, nên nó dùng được cho mọi quá trình của Mục 10.8. Hai quá trình có cùng phân phối trên không gian các hàm liên tục, vì một phân phối ở đó được xác định bởi các phân phối hữu hạn chiều của nó. Phân phối này là độ đo Wiener (@def:brown-wiener-measure).

::: check chk:bmc-existence
1. Hãy tìm $\mathbb{E} \lvert B_t - B_s \rvert^6$, và các bậc Hölder mà nó cho.
2. Bạn cần mômen bậc nào để định lý Kolmogorov-Chentsov cho bậc $0.45$?
3. Vì sao chứng minh của @cor:bmc-holder không thể lấy ngay $m = \infty$?
:::

---
title: "Tính toán"
source: content/P7-mathematical-statistics/01-models-sufficiency/09-smod-computing.md
source_hash: "d1c298c9"
translator: agent
reviewed_by: ""
---

## Có giá trị lớn nhất hay không?

Cho $x_1, \ldots, x_n$ là một mẫu từ một họ mũ đủ hạng với $\Xi_0 = \Xi$ mở. Hàm log hợp lý là $n \ell(\eta)$ cộng với một số hạng không chứa $\eta$, trong đó $\ell(\eta) = \langle \eta, \bar t \rangle - A(\eta)$ và $\bar t = \frac1n \sum_i T(x_i)$. Một điểm của $\Xi$ mà tại đó $\ell$ lớn nhất là một [[maximum-likelihood-estimator|ước lượng hợp lý cực đại]]. Gọi $K$ là *giá lồi*: tập lồi đóng nhỏ nhất có $P_\eta(T \in K) = 1$. Nó là như nhau với mọi $\eta$. Do họ đủ hạng, $K$ không nằm trong siêu phẳng afin nào, nên phần trong $K^\circ$ của nó khác rỗng.

::: proposition prop:smod-mle (Sự tồn tại của ước lượng hợp lý cực đại) {lean="none: Mathlib không có họ mũ"}
Hàm $\ell$ có giá trị lớn nhất trên $\Xi$ khi và chỉ khi $\bar t \in K^\circ$. Khi đó giá trị lớn nhất đạt tại đúng một điểm $\hat\eta$, và $\hat\eta$ là nghiệm duy nhất của
$$ \nabla A(\eta) = \bar t . $$ {#eq:smod-likelihood}
:::

::: proof
Với $\eta \in \Xi$, một vectơ $a$ và $s \ge 0$ có $\eta + sa \in \Xi$, ta có
$$ \ell(\eta + sa) - \ell(\eta) = -\ln E_\eta \, e^{s \langle a, T - \bar t \rangle} . $$ {#eq:smod-ray}

*Ở ngoài phần trong.* Cho $\bar t \notin K^\circ$. Theo @thm:hahn-separation-open có $a \ne 0$ với $\langle a, t \rangle \le \langle a, \bar t \rangle$ với mọi $t \in K^\circ$, và do đó với mọi $t \in K$. Vậy $\langle a, T - \bar t \rangle \le 0$ hầu chắc chắn, và do họ đủ hạng, nó không phải là hầu chắc chắn bằng $0$. Với mọi $\eta \in \Xi$ và $s > 0$, kỳ vọng trong @eq:smod-ray nhỏ hơn $1$. Vậy $\eta + sa \in \Xi$ và $\ell(\eta + sa) > \ell(\eta)$. Không điểm nào là điểm đạt giá trị lớn nhất.

*Ở trong.* Cho $\bar t \in K^\circ$ và cố định $\eta_0 \in \Xi$. Ta khẳng định rằng có $\varepsilon, \delta > 0$ với $P_{\eta_0}(\langle a, T - \bar t \rangle > \varepsilon) \ge \delta$ với mọi vectơ đơn vị $a$. Nếu không, có các vectơ đơn vị $a_j$ với $P_{\eta_0}(\langle a_j, T - \bar t \rangle > \frac1j) < \frac1j$, và ta có thể giả sử $a_j \to a$. Ở nơi $\langle a, T - \bar t \rangle > 0$, ta có $\langle a_j, T - \bar t \rangle > \frac1j$ với mọi $j$ đủ lớn. Vậy theo bổ đề Fatou, $P_{\eta_0}(\langle a, T - \bar t \rangle > 0) = 0$. Khi đó $K$ nằm trong nửa không gian $\langle a, t - \bar t \rangle \le 0$, và $\bar t$ không thuộc phần trong của $K$, mâu thuẫn.

Theo khẳng định này và @eq:smod-ray, $\ell(\eta_0 + sa) \le \ell(\eta_0) - s\varepsilon - \ln \delta$ với mọi vectơ đơn vị $a$ và $s > 0$. Nói riêng, $\sup \ell \le \ell(\eta_0) - \ln \delta < \infty$. Ngoài ra $\ell < \ell(\eta_0)$ ở ngoài một hình cầu quanh $\eta_0$. Lấy các điểm $\eta_j$ của hình cầu này với $\ell(\eta_j) \to \sup \ell$ và $\eta_j \to \eta^*$. Theo bổ đề Fatou, $e^{A(\eta^*)} \le \liminf_j e^{A(\eta_j)}$, và vế phải hữu hạn, vì $A(\eta_j) = \langle \eta_j, \bar t \rangle - \ell(\eta_j)$ bị chặn. Vậy $\eta^* \in \Xi$ và $\ell(\eta^*) \ge \sup \ell$.

Theo @thm:smod-cumulants, $\ell$ lõm ngặt, nên nó có nhiều nhất một điểm đạt giá trị lớn nhất. Vì $\Xi$ mở, $\nabla \ell = \bar t - \nabla A = 0$ tại đó. Ngược lại, một không điểm của gradient của một hàm lõm là một điểm đạt giá trị lớn nhất.
:::

Với phân phối nhị thức có $r$ phép thử, $K = [0, r]$, và một mẫu chỉ có giá trị $0$ không có ước lượng nào trong $\mathbb{R}$. Với phân phối Poisson không có giá trị $0$, ta có $K = [1, \infty)$. Nếu mỗi số đếm của mẫu bằng $1$, thì hàm hợp lý tăng khi $\lambda \to 0$, và không $\lambda > 0$ nào là tốt nhất.

## Phương pháp Newton

Phương trình @eq:smod-likelihood đòi hỏi một không điểm của $\bar t - A'(\eta)$. Trong trường hợp một chiều, bước Newton là $d = (\bar t - A'(\eta))/A''(\eta)$. Nó cùng dấu với hệ số góc của $\ell$, nên một bước ngắn theo hướng này làm tăng $\ell$.

::: algorithm alg:smod-newton (Phương pháp Newton cho phương trình hợp lý)
```go file=examples/P7/expfamily/expfamily.go region=newton
// MLE solves A'(eta) = t by Newton's method from a start eta in the parameter
// space. It halves a step that does not raise the likelihood enough. The slack
// allows for the rounding of l near the solution.
func (f Family) MLE(t, eta, tol float64) (path []float64, ok bool) {
    l := func(e float64) float64 { return e*t - f.A(e) }
    for range 100 {
        path = append(path, eta)
        g := t - f.DA(eta)
        if math.Abs(g) <= tol {
            return path, true
        }
        d := g / f.D2A(eta)
        slack := 1e-15 * (1 + math.Abs(eta*t) + math.Abs(f.A(eta)))
        for l(eta+d) < l(eta)+g*d/4-slack {
            d /= 2
        }
        eta += d
    }
    return path, false
}
```
:::

Tăng đủ nghĩa là tăng ít nhất $gd/4$, một phần tư của mức tăng $gd$ mà hệ số góc $g$ hứa hẹn.

::: example ex:smod-newton (Các số đếm không có giá trị 0)
Lấy @ex:smod-truncated với $\bar t = 2.5$ và điểm xuất phát $\lambda = e^\eta = 2.5$. Các giá trị của $\lambda$ là $2.5$, $2.24919$, $2.23170$, $2.231612$, và các bước sau không làm thay đổi chữ số nào được in ra. Vậy $\hat\eta = \ln 2.231612 = 0.8027$. Phương sai của $T$ tại điểm này là $A''(\hat\eta) = 1.829$. Phương pháp Newton cho cùng phương trình với ẩn $\lambda$ đi theo một dãy khác, $2.5$, $2.2357$, $2.23161$, đến cùng giới hạn.
:::

## Mẫu mới và một kiểm định độ phù hợp

Chương trình tiếp theo là chiếc máy của Ben trong @sec:smod-opening, cùng với một kiểm định cho mô hình. Gọi $D$ là một thống kê có giá trị lớn khi mô hình sai, chẳng hạn phương sai của mười số đếm.

::: algorithm alg:smod-resample (Các số đếm mới với cùng tổng, và một kiểm định độ phù hợp)
```go file=examples/P7/expfamily/expfamily.go region=resample
// Resample throws s particles into m boxes and returns the counts.
func Resample(s, m int, rng *rand.Rand) []int {
    x := make([]int, m)
    for range s {
        x[rng.IntN(m)]++
    }
    return x
}

// FitP returns the p-value of a test of fit that rejects for large d. It
// compares the counts x with b new sets of counts that have the same sum.
func FitP(x []int, d func([]int) float64, b int, rng *rand.Rand) float64 {
    s, hits := 0, 1
    for _, v := range x {
        s += v
    }
    for range b {
        if d(Resample(s, len(x), rng)) >= d(x) {
            hits++
        }
    }
    return float64(hits) / float64(b+1)
}
```
:::

Nếu mô hình đúng, thì khi biết tổng, $B + 1$ bộ số đếm, gồm bộ quan sát được và $B$ bộ mới, là độc lập với cùng một phân phối, dù cường độ là bao nhiêu. Giá trị $p$ của chương trình là tỉ lệ các bộ có $D$ ít nhất bằng $D$ quan sát được. Nhiều nhất $\alpha (B + 1)$ bộ có thể có tỉ lệ không quá $\alpha$. Vậy xác suất để giá trị $p$ không quá $\alpha$ là không quá $\alpha$, với mọi cường độ và mọi $B$. @exr:smod-fit-compute làm điều này cho mười số đếm.

::: check chk:smod-computing
1. Với những mẫu nào thì phân phối mũ với $\Xi = (-\infty, 0)$ có một ước lượng hợp lý cực đại?
2. Làm một bước của phương pháp Newton cho phân phối Poisson với $\bar t = 2$ từ $\eta = 0$. Bước này có quá dài không?
3. Chương trình trả về ít nhất $\frac{1}{B + 1}$. Vì sao giá trị $0$ sẽ sai?
:::

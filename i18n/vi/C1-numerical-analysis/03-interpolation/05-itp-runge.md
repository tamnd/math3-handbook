---
title: Hiện tượng Runge và các điểm Chebyshev
source: content/C1-numerical-analysis/03-interpolation/05-itp-runge.md
source_hash: "63f611fe"
translator: agent
reviewed_by: ""
---

Ví dụ Go nội suy hàm Runge $f(x) = 1/(1 + 25 x^2)$ trên $[-1, 1]$ với bậc $n = 10, 20, 40$. Nó in ra $n$, sai số lớn nhất trên các nút cách đều, sai số lớn nhất trên các điểm Chebyshev, và hai số $\Lambda_n$ mà mục này định nghĩa, mỗi số cho một tập nút:

```text
10  1.916e+00  1.322e-01  2.990e+01  2.4210
20  5.982e+01  1.774e-02  1.099e+04  2.8678
40  1.046e+05  3.399e-04  4.692e+09  3.3105
```

Trên các nút cách đều, sai số tăng không giới hạn, dù $f$ giải tích trên cả đường thẳng thực. Sự phân kỳ này ở gần hai đầu khoảng là **hiện tượng Runge** [@runge1901]. Công thức sai số @eq:itp-error cho thấy một phần nguyên nhân: các đạo hàm của $f$ tăng như $(n + 1)! \, 5^{n + 1}$, và $\lvert \ell \rvert$ lớn ở các khoảng hai đầu. Phần còn lại là phép nội suy cách đều khuếch đại mọi sai số trong dữ liệu của nó, kể cả sai số của xấp xỉ tốt nhất và các sai số làm tròn.

## Hằng số Lebesgue

::: definition def:itp-lebesgue-constant (Hàm Lebesgue và hằng số Lebesgue)
Cho $x_0, \dots, x_n$ là các điểm phân biệt của $[a, b]$ với cơ sở Lagrange $\ell_0, \dots, \ell_n$. **Hàm Lebesgue** của các điểm là $\lambda_n(x) = \sum_{j = 0}^{n} \lvert \ell_j(x) \rvert$, và **hằng số Lebesgue** là $\Lambda_n = \max_{x \in [a, b]} \lambda_n(x)$.
:::

::: lean def:itp-lebesgue-constant
:::

Cho $I_n f$ là đa thức nội suy của $f$ tại các điểm. Nếu mỗi giá trị $f_j$ thay đổi không quá $\varepsilon$, thì $I_n f$ thay đổi một lượng $\sum_j \delta_j \ell_j$, có độ lớn không quá $\Lambda_n \varepsilon$, và một cách chọn dấu nào đó đạt được giá trị này. Vậy $\Lambda_n$ là chuẩn của ánh xạ tuyến tính $I_n$ trên $C[a, b]$ với chuẩn đều: nó là số điều kiện của phép nội suy. Vì $\sum_j \ell_j = 1$, luôn có $\Lambda_n \ge 1$. Với hai điểm $a, b$, các hàm $\ell_0, \ell_1$ dương trên $[a, b]$, nên $\Lambda_1 = 1$.

::: theorem thm:itp-lebesgue (Bất đẳng thức Lebesgue)
Cho $p^*$ là một xấp xỉ tốt nhất của $f \in C[a, b]$ trong $\mathcal{P}_n$ theo chuẩn đều. Khi đó
$$ \lVert f - I_n f \rVert_\infty \le (1 + \Lambda_n) \, \lVert f - p^* \rVert_\infty . $$ {#eq:itp-lebesgue}
:::

::: proof
Ánh xạ $I_n$ giữ nguyên $\mathcal{P}_n$, nên $I_n p^* = p^*$. Khi đó $f - I_n f = (f - p^*) - I_n (f - p^*)$, và $\lVert I_n g \rVert_\infty \le \Lambda_n \lVert g \rVert_\infty$ với mọi $g$.
:::

::: lean thm:itp-lebesgue
:::

Theo định lý Weierstrass (@thm:weierstrass-approximation), $\lVert f - p^* \rVert_\infty \to 0$. Vậy phép nội suy gần tốt bằng xấp xỉ tốt nhất khi $\Lambda_n$ nhỏ. @fig:itp-lebesgue so sánh các hàm Lebesgue của hai tập 10 điểm.

::: figure fig:itp-lebesgue {fig=c1-itp-lebesgue width=0.9}
Các hàm Lebesgue của 10 điểm trên $[-1, 1]$. Màu đen: các điểm cách đều, với $\Lambda_9 = 17.85$ đạt được ở các khoảng hai đầu. Màu nhấn: các điểm Chebyshev, với $\Lambda_9 = 2.36$ và các vòm có độ cao gần bằng nhau. Cả hai hàm đều bằng $1$ tại các nút của chúng.
:::

Khi $n$ tăng, hai hằng số hành xử theo những cách khác nhau [@trefethen2019, Chapter 15]. Với các điểm cách đều
$$ \Lambda_n \sim \frac{2^{n + 1}}{e \, n \log n} , $$
và với các điểm Chebyshev của tiểu mục tiếp theo
$$ \Lambda_n = \frac{2}{\pi} \log n + 0.9625 + O(n^{-1}), \qquad \Lambda_n \le \frac{2}{\pi} \log(n + 1) + 1 . $$
@fig:itp-lebesgue-growth cho thấy cả hai. Không tập điểm nào tốt hơn nhiều so với các điểm Chebyshev: với $n + 1$ điểm bất kỳ, $\Lambda_n \ge \frac{2}{\pi} \log(n + 1) + 0.52$. Vậy $\Lambda_n \to \infty$ với mọi cách chọn nút, và với mọi họ nút cố định có một hàm liên tục $f$ mà các đa thức nội suy của nó không hội tụ. Điều này không mâu thuẫn với định lý Weierstrass: các đa thức tốt tồn tại, nhưng phép nội suy trên các nút cố định không nhất thiết tìm ra chúng.

::: figure fig:itp-lebesgue-growth {fig=c1-itp-lebesgue-growth width=0.9}
Hằng số Lebesgue $\Lambda_n$ theo $n$, trên thang lũy thừa của mười. Các chấm đen: các điểm cách đều, khoảng $4 \cdot 10^{12}$ tại $n = 50$. Các chấm màu nhấn: các điểm Chebyshev, dưới $3.5$. Các đường cong nét đứt là hai công thức tiệm cận.
:::

## Các điểm Chebyshev

::: definition def:itp-chebyshev-points (Điểm Chebyshev)
Các **điểm Chebyshev** bậc $n$ là $x_j = \cos(j \pi/n)$, $j = 0, \dots, n$, trên $[-1, 1]$. Trên $[a, b]$, chúng là $\frac{a + b}{2} + \frac{b - a}{2} \cos(j \pi/n)$.
:::

::: lean def:itp-chebyshev-points
:::

Chúng là hình chiếu xuống trục của $n + 1$ điểm cách đều trên nửa trên của đường tròn đơn vị, như @fig:itp-chebyshev-points cho thấy. Chúng cũng là các điểm tại đó đa thức Chebyshev $T_n(\cos \theta) = \cos n \theta$ đạt các giá trị cực trị $\pm 1$. Gần hai đầu, các khoảng cách vào cỡ $\pi^2/(2 n^2)$; ở giữa, chúng vào cỡ $\pi/n$.

::: figure fig:itp-chebyshev-points {fig=c1-itp-chebyshev-points width=0.7}
Các điểm Chebyshev với $n = 10$. Mười một điểm chia nửa trên đường tròn thành các cung $\pi/10$; các hình chiếu của chúng (màu nhấn) dồn về phía $\pm 1$.
:::

::: proposition prop:itp-weights-chebyshev (Đa thức nút và trọng số của các điểm Chebyshev) {lean="none: phát biểu dùng các trọng số trọng tâm của các điểm Chebyshev, mà thư viện này chưa phát biểu"}
Với các điểm Chebyshev bậc $n \ge 1$ và $x = \cos \theta$,
$$ \ell(x) = -2^{1 - n} \sin \theta \, \sin n \theta , $$
nên $\lvert \ell(x) \rvert \le 2^{1 - n}$ trên $[-1, 1]$. Các trọng số trọng tâm tỉ lệ với $(-1)^{j} \delta_j$, với $\delta_0 = \delta_n = \frac{1}{2}$ và $\delta_j = 1$ trong các trường hợp khác.
:::

::: proof
Hàm $U(\cos \theta) = \sin n \theta/\sin \theta$ là một đa thức theo $\cos \theta$ bậc $n - 1$ với hệ số cao nhất $2^{n - 1}$, bằng quy nạp từ $\sin (k + 1) \theta + \sin (k - 1) \theta = 2 \cos \theta \sin k \theta$. Các không điểm của nó là $x_1, \dots, x_{n - 1}$. Vậy $\ell(x) = 2^{1 - n} (x^2 - 1) \, U(x)$, và $x^2 - 1 = -\sin^2 \theta$ cho công thức. Tiếp theo, $dx/d\theta = -\sin \theta$ cho
$$ \ell'(x) = 2^{1 - n} \, \frac{\cos \theta \, \sin n \theta + n \sin \theta \cos n \theta}{\sin \theta} . $$
Tại $\theta_j = j \pi/n$ với $0 < j < n$, ta có $\sin n \theta_j = 0$ và $\cos n \theta_j = (-1)^{j}$, nên $\ell'(x_j) = 2^{1 - n} n (-1)^{j}$. Khi $\theta \to 0$, phân thức tiến đến $2n$, và khi $\theta \to \pi$ nó tiến đến $2n (-1)^{n}$. Vì $w_j = 1/\ell'(x_j)$, mọi trọng số bằng $2^{n - 1}/n$ nhân với $(-1)^{j} \delta_j$.
:::

Thừa số chung bị giản ước trong công thức trọng tâm thứ hai @eq:itp-bary, nên các trọng số $(-1)^{j} \delta_j$ không tốn công tính và không bao giờ bị tràn số. Cận $2^{1 - n}$ là độ cao của vòm Chebyshev cao nhất trong @fig:itp-node-polynomial. Chương trình tạo các điểm từ 1 xuống $-1$; `ChebyshevWeights` trả về $(-1)^{j} \delta_j$.

```go file=examples/C1/interp/interp.go region=chebyshev-points
x := make([]float64, n+1)
for j := 0; j <= n; j++ {
    x[j] = math.Cos(float64(j) * math.Pi / float64(n))
}
return x
```

Các trọng số cũng cho một chứng minh rằng $\Lambda_n$ chỉ tăng như $\log n$.

::: proposition prop:itp-chebyshev-log (Một cận lôgarit) {lean="none: chứng minh cần chặn một tổng các côtang bởi một lôgarit, và nó dài"}
Với các điểm Chebyshev bậc $n \ge 1$, $\Lambda_n \le 2 \log n + 2 + 2\pi$.
:::

::: proof
Cho $x = \cos \theta$ với $0 \le \theta \le \pi$. Theo @eq:itp-lj-from-ell và mệnh đề ở trên, $\lvert \ell_j(x) \rvert = \delta_j \lvert \sin \theta \sin n \theta \rvert / (n \lvert \cos \theta - \cos \theta_j \rvert)$. Viết $\cos \theta - \cos \theta_j = -2 \sin \frac{\theta + \theta_j}{2} \sin \frac{\theta - \theta_j}{2}$. Vì $\sin$ lõm trên $[0, \pi]$, nên $\sin \frac{\theta + \theta_j}{2} \ge \frac{1}{2} \sin \theta$. Cùng với $\lvert \sin (t/2) \rvert \ge \lvert t \rvert/\pi$ khi $\lvert t \rvert \le \pi$, điều này cho
$$ \lvert \ell_j(x) \rvert \le \frac{\pi \lvert \sin n \theta \rvert}{n \lvert \theta - \theta_j \rvert} . $$
Ngoài ra $\lvert \sin n \theta \rvert = \lvert \sin n (\theta - \theta_j) \rvert \le n \lvert \theta - \theta_j \rvert$. Đặt $s = n \theta/\pi$; khi đó $\lvert \ell_j(x) \rvert \le \min(\pi, 1/\lvert s - j \rvert)$. Hai chỉ số $j$ kề $s$ cho không quá $2\pi$. Ở mỗi phía, các chỉ số khác có $\lvert s - j \rvert \ge 1, 2, \dots$, nên chúng cho không quá $2 (1 + \frac{1}{2} + \dots + \frac{1}{n}) \le 2 (1 + \log n)$.
:::

Chương trình tìm $\Lambda_n$ bằng cách lấy mẫu $\lambda_n$ trong mọi khoảng giữa hai nút và tinh chỉnh mẫu lớn nhất bằng phép tìm kiếm lát cắt vàng.

```go file=examples/C1/interp/interp.go region=lebesgue
w := Weights(x)
f := func(t float64) float64 { return LebesgueFunction(x, w, t) }
for i := 0; i+1 < len(x); i++ {
    h := (x[i+1] - x[i]) / float64(m)
    best := 1
    for k := 1; k < m; k++ {
        if f(x[i]+float64(k)*h) > f(x[i]+float64(best)*h) {
            best = k
        }
    }
    a, b := x[i]+float64(best-1)*h, x[i]+float64(best+1)*h
    g := (math.Sqrt(5) - 1) / 2
    for b-a > 1e-13*(1+math.Abs(a)) { // golden section on [a, b]
        c, d := b-g*(b-a), a+g*(b-a)
        if f(c) > f(d) {
            b = d
        } else {
            a = c
        }
    }
    if v := f((a + b) / 2); v > lam {
        lam, at = v, (a+b)/2
    }
}
return lam, at
```

## Sự hội tụ trên các điểm Chebyshev

Trên các điểm Chebyshev, hiện tượng Runge biến mất. Nếu $f$ giải tích trong một lân cận của $[-1, 1]$, sai số giảm như $\rho^{-n}$, trong đó $\rho > 1$ phụ thuộc vào khoảng cách đến điểm kỳ dị gần nhất; Chương 4 chứng minh điều này. Với hàm Runge, các cực điểm tại $\pm i/5$ cho $\rho = \frac{1}{5} + \sqrt{1 + 1/25} \approx 1.22$. Với một hàm kém trơn hơn, @eq:itp-lebesgue và tốc độ của xấp xỉ tốt nhất vẫn cho sự hội tụ: với $f(x) = \lvert x \rvert$, sai số khoảng $0.6/n$. @fig:itp-convergence cho thấy ba trường hợp.

::: figure fig:itp-convergence {fig=c1-itp-convergence width=0.9}
Sai số lớn nhất của phép nội suy bậc $n$ trên $[-1, 1]$, trên thang lũy thừa của mười. Các chấm đen: hàm Runge trên các điểm cách đều, trên $10^{8}$ tại $n = 60$. Các chấm màu nhấn: hàm Runge trên các điểm Chebyshev, giảm theo độ dốc của đường nét đứt $\rho^{-n}$ đến mức làm tròn gần $10^{-15}$. Các chấm rỗng: $\lvert x \rvert$ trên các điểm Chebyshev, khoảng $0.6/n$.
:::

Một phản ví dụ: thêm điểm không nhất thiết có ích, kể cả trên các điểm Chebyshev. Vì $\Lambda_n \to \infty$ với mọi họ nút, có một hàm liên tục $f$ mà các đa thức nội suy của nó trên các điểm Chebyshev không hội tụ. Một hàm $f$ như vậy không thể liên tục Lipschitz, theo @eq:itp-lebesgue, @prop:itp-chebyshev-log và cận $\lVert f - p^* \rVert_\infty = O(1/n)$ với $f$ Lipschitz (định lý Jackson). Với các hàm trong thực hành, công thức trọng tâm trên các điểm Chebyshev ổn định với $n$ đến hàng nghìn [@higham2004], và đó là cách chuẩn để nội suy trên một khoảng.

::: pitfall pit:itp-equispaced-data
Dữ liệu trên một lưới cách đều rất phổ biến. Đừng khớp một đa thức bậc cao qua dữ liệu đó: $\Lambda_n$ tăng như $2^{n}$, nên ngay cả các sai số làm tròn của dữ liệu cũng bị khuếch đại $10^{9}$ lần tại $n = 40$. Thay vào đó, hãy dùng một spline (@sec:itp-splines) hoặc một đa thức bậc thấp trên mỗi đoạn.
:::

::: check chk:itp-runge
1. Chứng minh rằng $\Lambda_n \ge 1$ với mọi tập điểm.
2. Cho biết các điểm Chebyshev bậc 2 và các trọng số trọng tâm của chúng, và viết đa thức nội suy của $f$ tại các điểm đó.
3. Theo @eq:itp-lebesgue, phép nội suy trên 41 điểm Chebyshev có thể kém hơn xấp xỉ tốt nhất bậc 40 bao nhiêu?
:::

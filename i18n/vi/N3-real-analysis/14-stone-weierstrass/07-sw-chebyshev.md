---
title: Xấp xỉ tốt nhất
source: content/N3-real-analysis/14-stone-weierstrass/07-sw-chebyshev.md
source_hash: "1b792c0e"
translator: agent
reviewed_by: ""
---

Định lý Weierstrass nói rằng các đa thức đến gần tùy ý mỗi $f \in C[a, b]$. Nó không nói một đa thức có bậc cho trước có thể đến gần tới mức nào. Trong mục này, $P_n$ là không gian các đa thức thực bậc nhiều nhất là $n$, một không gian con tuyến tính của $C[a, b]$ có số chiều $n + 1$, và $\lVert \cdot \rVert$ là chuẩn max trên $[a, b]$.

## Sự tồn tại

::: definition def:sw-best-approximation (Xấp xỉ đều tốt nhất)
Cho $f \in C[a, b]$ và $n \ge 0$. Số
$$ E_n(f) = \inf_{p \in P_n} \lVert f - p \rVert $$
là sai số của xấp xỉ tốt nhất bậc $n$. Một đa thức $p^* \in P_n$ với $\lVert f - p^* \rVert = E_n(f)$ là một **xấp xỉ đều tốt nhất** bậc $n$ của $f$.
:::

::: lean def:sw-best-approximation
:::

Các số $E_n(f)$ giảm khi $n$ tăng, vì $P_n \subseteq P_{n+1}$, và chúng tiến tới $0$ theo định lý Weierstrass.

::: proposition prop:sw-best-exists (Xấp xỉ tốt nhất tồn tại)
Với mỗi $f \in C[a, b]$ và $n \ge 0$ có một xấp xỉ đều tốt nhất bậc $n$ của $f$.
:::

::: proof
Đặt $B = \{ p \in P_n : \lVert p \rVert \le 2 \lVert f \rVert \}$. Không gian $P_n$ hữu hạn chiều, nên tập đóng và bị chặn $B$ là compact theo @cor:nsp-finite-dim. Ánh xạ $p \mapsto \lVert f - p \rVert$ liên tục, nên nó đạt giá trị nhỏ nhất trên $B$ tại một $p^*$ nào đó (@thm:mcont-extreme-value). Với $p \notin B$,
$$ \lVert f - p \rVert \ge \lVert p \rVert - \lVert f \rVert > \lVert f \rVert = \lVert f - 0 \rVert \ge \lVert f - p^* \rVert , $$
vì $0 \in B$. Vậy $p^*$ là điểm nhỏ nhất trên toàn bộ $P_n$.
:::

Với $n = 0$, câu trả lời là tường minh. Cho $M$ và $m$ là giá trị lớn nhất và giá trị nhỏ nhất của $f$. Hằng số tốt nhất là $c = (M + m)/2$, với sai số $E_0(f) = (M - m)/2$. Sai số $f - c$ nhận giá trị $E_0(f)$ tại một điểm mà $f = M$ và giá trị $-E_0(f)$ tại một điểm mà $f = m$. Định lý Chebyshev nói rằng sự xen kẽ dấu như vậy đặc trưng cho xấp xỉ tốt nhất với mỗi $n$.

## Dao động đều

::: proposition prop:sw-vallee-poussin (Một cận dưới của de la Vallée Poussin)
Cho $f \in C[a, b]$ và $p \in P_n$. Giả sử tại $n + 2$ điểm $a \le x_0 < x_1 < \dots < x_{n+1} \le b$, các giá trị $f(x_i) - p(x_i)$ khác không và đổi dấu xen kẽ. Khi đó
$$ E_n(f) \ge \min_{0 \le i \le n+1} |f(x_i) - p(x_i)| . $$
:::

::: proof
Cho $\mu$ là giá trị nhỏ nhất ở vế phải, và giả sử có một $q \in P_n$ với $\lVert f - q \rVert < \mu$. Khi đó $r = q - p = (f - p) - (f - q)$ thuộc $P_n$. Tại mỗi $x_i$, số hạng $(f - p)(x_i)$ có giá trị tuyệt đối ít nhất là $\mu$, và $|(f - q)(x_i)| < \mu$. Vậy $r(x_i)$ cùng dấu với $(f - p)(x_i)$, và các dấu này xen kẽ. Theo định lý giá trị trung gian (@thm:intermediate-value), $r$ có một nghiệm trong mỗi khoảng trong số $n + 1$ khoảng $(x_{i-1}, x_i)$. Một đa thức bậc nhiều nhất là $n$ có $n + 1$ nghiệm thì bằng $0$, nhưng $r(x_0) \ne 0$. Vậy $\lVert f - q \rVert \ge \mu$ với mọi $q \in P_n$.
:::

::: theorem thm:sw-equioscillation (Định lý dao động đều Chebyshev)
Cho $f \in C[a, b]$ và $p \in P_n$, và đặt $E = \lVert f - p \rVert$. Khi đó $p$ là một xấp xỉ đều tốt nhất bậc $n$ của $f$ khi và chỉ khi có $n + 2$ điểm $a \le x_0 < x_1 < \dots < x_{n+1} \le b$ và một dấu $\sigma \in \{1, -1\}$ với
$$ f(x_i) - p(x_i) = \sigma (-1)^i E \qquad (i = 0, 1, \dots, n + 1) . $$
:::

Điều kiện nói rằng sai số đạt giá trị tuyệt đối lớn nhất của nó $n + 2$ lần, với dấu xen kẽ. Đó là tính **dao động đều**. @fig:sw-remez-error cho thấy điều này với $e^x$ và $n = 3$.

::: proof
Nếu $E = 0$, thì $f = p$, và cả hai vế đều đúng với mọi điểm. Cho $E > 0$, và đặt $e = f - p$.

Trước hết giả sử các điểm tồn tại. Theo @prop:sw-vallee-poussin, $E_n(f) \ge E = \lVert f - p \rVert$, nên $p$ là một xấp xỉ tốt nhất.

Ngược lại, cho $p$ là một xấp xỉ tốt nhất, và giả sử không có $n + 2$ điểm nào như trong định lý. Ta dựng $q \in P_n$ và $\lambda > 0$ với $\lVert e - \lambda q \rVert < E$. Khi đó $p + \lambda q$ là một xấp xỉ tốt hơn, điều này không thể xảy ra.

Theo @thm:mcont-heine-cantor có một $\delta > 0$ với $|e(s) - e(t)| < E/2$ khi $|s - t| < \delta$. Chia $[a, b]$ thành các khoảng đóng có độ dài nhỏ hơn $\delta$. Đánh dấu một khoảng khi nó chứa một điểm $t$ với $|e(t)| = E$. Trên một khoảng được đánh dấu, $|e| > E/2$, nên $e$ giữ một dấu ở đó. Hai khoảng được đánh dấu có dấu ngược nhau không thể có chung một đầu mút, vì tại đó $e$ sẽ vừa lớn hơn $E/2$ vừa nhỏ hơn $-E/2$.

Đi từ trái sang phải, và gom các khoảng được đánh dấu thành các dãy liên tiếp cực đại cùng một dấu, bỏ qua các khoảng không được đánh dấu. Gọi các nhóm là $G_1, \dots, G_k$. Dấu của chúng xen kẽ, và $k \ge 1$ vì $|e|$ đạt giá trị $E$. Nếu $k \ge n + 2$, mỗi nhóm trong $n + 2$ nhóm đầu cho một điểm với $|e| = E$, và các điểm này là các điểm như trong định lý. Vậy $k \le n + 1$.

Giữa khoảng cuối cùng của $G_j$ và khoảng đầu tiên của $G_{j+1}$ có ít nhất một khoảng không được đánh dấu. Chọn một điểm $z_j$ bên trong khoảng đó, với $j = 1, \dots, k - 1$, và đặt
$$ q(t) = \sigma \prod_{j=1}^{k-1} (z_j - t) , $$
với $\sigma = \pm 1$ được chọn sao cho $q$ cùng dấu với $e$ trên $G_1$. Khi đó $q \in P_n$, vì $k - 1 \le n$. Dấu của $q$ đổi đúng tại các điểm $z_j$, nên $q$ cùng dấu với $e$ trên mỗi khoảng được đánh dấu, và $q \ne 0$ ở đó.

Các khoảng không được đánh dấu tạo thành một tập compact trên đó $|e| < E$, nên $|e| \le E'$ ở đó với một $E' < E$ nào đó. Chọn $\lambda > 0$ với $\lambda \lVert q \rVert < E - E'$ và $\lambda \lVert q \rVert < E/2$. Trên một khoảng không được đánh dấu, $|e - \lambda q| \le E' + \lambda \lVert q \rVert < E$. Trên một khoảng được đánh dấu mà $e > 0$, ta có $q > 0$, nên
$$ 0 < \frac E2 - \lambda \lVert q \rVert < e - \lambda q < e \le E , $$
và điều tương tự đúng với các dấu đảo ngược ở chỗ $e < 0$. Vậy $|e - \lambda q| < E$ tại mỗi điểm. Giá trị lớn nhất của $|e - \lambda q|$ đạt được tại một điểm nào đó (@thm:mcont-extreme-value), nên $\lVert e - \lambda q \rVert < E$.
:::

Với $f(x) = e^x$ trên $[-1, 1]$ và $n = 1$, sai số của một đường thẳng $c + sx$ là hàm lồi. Vậy nó chỉ có thể dao động đều tại $-1$, tại một điểm trong $x_1$ và tại $1$. Tại $x_1$, sai số có giá trị nhỏ nhất, nên $e^{x_1} = s$. Các phương trình $e(-1) = E$, $e(x_1) = -E$ và $e(1) = E$ cho
$$ s = \sinh 1 = 1.17520 , \qquad x_1 = \ln s = 0.16144 , \qquad E = \tfrac12 \big( e^{-1} + s x_1 \big) = 0.27880 , $$
và $c = e^{-1} + s - E = 1.26428$. @exr:sw-unique cho thấy xấp xỉ tốt nhất là duy nhất.

## Các đa thức Chebyshev

::: definition def:sw-chebyshev-polynomial (Đa thức Chebyshev)
Với $n \ge 0$, **đa thức Chebyshev** $T_n$ là hàm trên $[-1, 1]$ với
$$ T_n(\cos \theta) = \cos n\theta \qquad (0 \le \theta \le \pi) . $$
:::

::: lean def:sw-chebyshev-polynomial
:::

Công thức $\cos (n + 1)\theta + \cos (n - 1)\theta = 2 \cos\theta \cos n\theta$ cho hệ thức truy hồi
$$ T_0(x) = 1 , \qquad T_1(x) = x , \qquad T_{n+1}(x) = 2x T_n(x) - T_{n-1}(x) . $$ {#eq:sw-chebyshev-recurrence}
Vậy $T_n$ là một đa thức bậc $n$, và hệ số cao nhất của nó là $2^{n-1}$ với $n \ge 1$. Chẳng hạn, $T_2(x) = 2x^2 - 1$ và $T_3(x) = 4x^3 - 3x$. Trên $[-1, 1]$ ta có $|T_n| \le 1$, và
$$ T_n\Big( \cos \frac{k\pi}{n} \Big) = (-1)^k \qquad (k = 0, 1, \dots, n) . $$
Vậy $T_n$ đạt giá trị tuyệt đối lớn nhất $1$ của nó tại $n + 1$ điểm với dấu xen kẽ (@fig:sw-chebyshev). Các nghiệm của nó là $n$ điểm $\cos\big( (2k - 1)\pi / (2n) \big)$ với $k = 1, \dots, n$.

::: figure fig:sw-chebyshev {fig=n3-sw-chebyshev width=0.85}
Đa thức Chebyshev $T_5(x) = 16x^5 - 20x^3 + 5x$ trên $[-1, 1]$. Nó nhận các giá trị $\pm 1$ tại sáu điểm $\cos(k\pi/5)$ với dấu xen kẽ (các chấm), và nó có năm nghiệm. Các điểm dồn lại gần $\pm 1$.
:::

::: proposition prop:sw-chebyshev-minimal (Các đa thức Chebyshev có chuẩn nhỏ nhất)
Cho $n \ge 1$. Mỗi đa thức bậc $n$ có hệ số cao nhất bằng $1$, $p(x) = x^n + \dots$, thỏa mãn $\max_{[-1, 1]} |p| \ge 2^{1-n}$. Đẳng thức xảy ra với $p = 2^{1-n} T_n$.
:::

::: proof
Viết $p = x^n - r$ với $r \in P_{n-1}$. Khi đó $\max |p| = \lVert x^n - r \rVert \ge E_{n-1}(x^n)$. Đa thức $r_0 = x^n - 2^{1-n} T_n$ thuộc $P_{n-1}$, vì các số hạng bậc cao nhất triệt tiêu nhau. Sai số $x^n - r_0 = 2^{1-n} T_n$ nhận các giá trị $\pm 2^{1-n}$ với dấu xen kẽ tại $n + 1 = (n - 1) + 2$ điểm $\cos(k\pi/n)$. Theo @thm:sw-equioscillation, $r_0$ là một xấp xỉ tốt nhất bậc $n - 1$, và $E_{n-1}(x^n) = 2^{1-n}$.
:::

Vậy $2^{1-n} T_n$ là đa thức bậc $n$ có hệ số cao nhất bằng $1$ nằm gần $0$ nhất trên $[-1, 1]$. Trong công thức sai số của phép nội suy đa thức tại các điểm $x_0, \dots, x_n$ có xuất hiện tích $(x - x_0) \cdots (x - x_n)$. Tích này có bậc $n + 1$ và hệ số cao nhất bằng $1$, và chuẩn của nó nhỏ nhất khi các $x_i$ là các nghiệm của $T_{n+1}$. Vì lý do này, phép nội suy tại các điểm đó cho kết quả gần với xấp xỉ tốt nhất, như bảng dưới đây cho thấy.

## Thuật toán Remez

Với $n \ge 2$, xấp xỉ tốt nhất của $e^x$ không có dạng đóng. Năm 1934, Evgeny Remez đưa ra một thuật toán tìm các điểm của @thm:sw-equioscillation bằng các bước trao đổi liên tiếp. Một tập gồm $n + 2$ điểm $x_0 < \dots < x_{n+1}$ được gọi là một tập tham chiếu.

::: algorithm alg:sw-remez (Thuật toán trao đổi Remez)
Đầu vào: $f \in C[-1, 1]$, bậc $n$, một lưới gồm $m + 1$ điểm và một dung sai $\tau > 0$. Đầu ra: $p \in P_n$ và hai cận $|E| \le E_n(f) \le \lVert f - p \rVert$, trong đó chuẩn được tính trên lưới.

1. Dùng lưới $-1 + 2j/m$ với $j = 0, \dots, m$.
2. Bắt đầu với tập tham chiếu $x_i = -\cos\big( i\pi/(n + 1) \big)$, các điểm mà tại đó $T_{n+1} = \pm 1$.
3. Giải hệ $n + 2$ phương trình tuyến tính $p(x_i) + (-1)^i E = f(x_i)$ để tìm $n + 1$ hệ số của $p$ và số $E$.
4. Tính $e = f - p$ trên lưới. Chia lưới thành các dãy liên tiếp mà trên đó $e$ giữ một dấu, và lấy một điểm có $|e|$ lớn nhất trong mỗi dãy. Khi còn nhiều hơn $n + 2$ điểm, bỏ đi điểm đầu mút có $|e|$ nhỏ hơn.
5. Vì $e$ đổi dấu xen kẽ trên tập tham chiếu, $|E| \le E_n(f)$ theo @prop:sw-vallee-poussin. Dừng khi $\lVert f - p \rVert \le (1 + \tau)|E|$.
6. Nếu không, các điểm của bước 4 tạo thành tập tham chiếu mới. Quay lại bước 3.
:::

```go file=examples/N3/approx/approx.go region=remez
for it := 1; it <= 50; it++ {
    c, level := levelled(f, ref) // step 3: the levelled equations
    worst := 0.0
    for i, x := range xs {
        e[i] = f(x) - ChebVal(c, x)
        worst = math.Max(worst, math.Abs(e[i]))
    }
    res = Result{c, math.Abs(level), worst, ref, it}
    if worst <= (1+tol)*math.Abs(level) { // step 5: |E| <= E(n)(f) <= worst
        break
    }
    next := extremes(e, xs, n) // step 4: one extreme in each run of one sign
    if len(next) < n+2 {
        break // the grid is too coarse to see n+2 runs
    }
    ref = next // step 6: the exchange
}
```

Chương trình lưu $p$ bằng các hệ số của nó trong cơ sở $T_0, \dots, T_n$, điều này giữ cho các hệ tuyến tính có điều kiện tốt. Với $f(x) = e^x$, một lưới gồm $200001$ điểm và $\tau = 10^{-9}$, chương trình kiểm thử in ra các số của bảng này. Cột “nội suy” cho sai số của đa thức nội suy $e^x$ tại các nghiệm của $T_{n+1}$.

| $n$ | sai số tốt nhất | số vòng | nội suy | tỉ số |
| --- | --- | --- | --- | --- |
| 1 | $2.7880 \cdot 10^{-1}$ | 2 | $3.7225 \cdot 10^{-1}$ | 1.335 |
| 2 | $4.5017 \cdot 10^{-2}$ | 3 | $5.6468 \cdot 10^{-2}$ | 1.254 |
| 3 | $5.5284 \cdot 10^{-3}$ | 3 | $6.6569 \cdot 10^{-3}$ | 1.204 |
| 4 | $5.4667 \cdot 10^{-4}$ | 3 | $6.3970 \cdot 10^{-4}$ | 1.170 |
| 5 | $4.5206 \cdot 10^{-5}$ | 3 | $5.1796 \cdot 10^{-5}$ | 1.146 |
| 6 | $3.2109 \cdot 10^{-6}$ | 3 | $3.6201 \cdot 10^{-6}$ | 1.127 |

Ở đây ba vòng của bước 3 là đủ, vì tập tham chiếu ban đầu đã gần tập cuối cùng. Với $n = 1$, sai số tốt nhất khớp với $E = 0.27880$ ở trên. Với $n = 3$, tập tham chiếu cuối cùng là $-1$, $-0.6822$, $0.0495$, $0.7317$ và $1$, và @fig:sw-remez-error cho thấy sai số.

::: figure fig:sw-remez-error {fig=n3-sw-remez-error width=0.85}
Sai số $e^x - p_3^*(x)$ của xấp xỉ tốt nhất bậc $3$ của $e^x$ trên $[-1, 1]$, với $p_3^*(x) = 0.99458 + 0.99567x + 0.54297x^2 + 0.17953x^3$. Nó nhận các giá trị $\pm 0.0055284$ (các đường nét đứt) tại năm điểm $-1$, $-0.6822$, $0.0495$, $0.7317$ và $1$, với dấu xen kẽ.
:::

Trong bảng này, đa thức nội suy tại các nghiệm của $T_{n+1}$ không kém xấp xỉ tốt nhất quá $1.34$ lần, và nó không cần phép lặp nào. Trong thực tế, như vậy thường là đủ tốt.

::: check chk:sw-chebyshev
1. Tìm xấp xỉ tốt nhất bậc $0$ của $x^2$ trên $[-1, 2]$, và các điểm dao động đều.
2. Dùng @eq:sw-chebyshev-recurrence để tính $T_4$, và kiểm tra rằng $T_4(\cos(\pi/4)) = -1$.
3. Giá trị nhỏ nhất của $\max_{[-1, 1]} |x^3 + a x^2 + b x + c|$ là bao nhiêu?
:::

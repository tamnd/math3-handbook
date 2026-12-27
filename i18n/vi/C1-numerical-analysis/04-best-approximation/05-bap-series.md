---
title: Chuỗi Chebyshev
source: content/C1-numerical-analysis/04-best-approximation/05-bap-series.md
source_hash: "b163379c"
translator: agent
reviewed_by: ""
---

$E_n(f)$ giảm nhanh đến mức nào? Với $e^{x}$, ví dụ Go của @sec:bap-near-best cho $E_8 = 1.1 \cdot 10^{-8}$; với $\lvert x \rvert$, ta đã tìm được $E_{10} = 0.028$. Hàm Runge $1/(1 + 25 x^2)$ giải tích trên cả đường thẳng thực, vậy mà sai số của nó giảm chậm hơn nhiều so với sai số của $e^{x}$. Các hệ số của khai triển theo đa thức Chebyshev cho thấy cả ba tốc độ trong một cái nhìn, như @fig:bap-coefficients cho thấy.

::: figure fig:bap-coefficients {fig=c1-bap-coefficients width=0.95}
Các hệ số Chebyshev $\lvert a_k \rvert$ theo $k$, trên thang lũy thừa của mười, cho $e^{x}$ (các chấm đen), hàm Runge $1/(1 + 25 x^2)$ (màu nhấn) và $\lvert x \rvert$ (các chấm rỗng). Các hệ số lẻ của hai hàm chẵn bằng $0$ và không được vẽ. Các hệ số của $e^{x}$ đạt $10^{-15}$ khi $k = 14$, các hệ số của hàm Runge đi theo đường nét đứt $\rho^{-k}$ với $\rho = 1.2198$, và các hệ số của $\lvert x \rvert$ giảm như $k^{-2}$.
:::

## Chuỗi

Qua phép đổi biến $x = \cos \theta$, một hàm $f \in C[-1, 1]$ trở thành $F(\theta) = f(\cos \theta)$, là hàm chẵn và tuần hoàn chu kỳ $2\pi$. Chuỗi Fourier của nó chỉ có các côsin, và $\cos k\theta = T_k(x)$.

::: definition def:bap-chebyshev-series (Chuỗi Chebyshev)
Các hệ số Chebyshev của $f \in C[-1, 1]$ là
$$ a_k = \frac{2}{\pi} \int_{-1}^{1} \frac{f(x) T_k(x)}{\sqrt{1 - x^2}} \, dx = \frac{2}{\pi} \int_0^{\pi} f(\cos \theta) \cos k\theta \, d\theta \qquad (k \ge 1) , $$ {#eq:bap-cheb-coeff}
và $a_0$ bằng một nửa biểu thức này với $k = 0$. **Chuỗi Chebyshev** của $f$ là $\sum_{k \ge 0} a_k T_k(x)$, và $f_n = \sum_{k = 0}^{n} a_k T_k$ là chuỗi cắt cụt bậc $n$ của nó.
:::

::: lean def:bap-chebyshev-series
:::

Các $a_k$ là các [[fourier-coefficient|hệ số Fourier]] của $F$, dạng liên tục của các hệ số rời rạc trong A1 (@def:fourier-coefficient). Theo @eq:bap-chebyshev-orth, chúng cũng là các hệ số @eq:bap-ls-orth của cơ sở trực giao $T_k$, nên $f_n$ là xấp xỉ tốt nhất bậc $n$ theo chuẩn 2 với hàm trọng $(1 - x^2)^{-1/2}$. Ví dụ, $a_k = 2 I_k(1)$ với $e^{x}$, trong đó $I_k$ là hàm Bessel:
$$ e^{x} = 1.2661 + 1.1303 \, T_1(x) + 0.2715 \, T_2(x) + 0.0443 \, T_3(x) + 0.0055 \, T_4(x) + \cdots . $$
Một phản ví dụ: các hệ số Taylor của $e^{x}$, $1, 1, \frac{1}{2}, \frac{1}{6}, \frac{1}{24}$, giảm chậm hơn. Chuỗi Taylor là khai triển tốt nhất gần một điểm, còn chuỗi Chebyshev trải đều độ chính xác trên khoảng.

Trong thực tế, ta tính các hệ số từ các mẫu. Công thức hình thang theo $\theta$ với $n + 1$ điểm $\theta_j = j\pi/n$ cho
$$ c_k = \frac{2}{n} \sum_{j = 0}^{n}{}'' f(\cos \theta_j) \cos k\theta_j , $$ {#eq:bap-coeff-sum}
trong đó dấu phẩy kép chia đôi các số hạng $j = 0$ và $j = n$, và $c_0$ và $c_n$ cũng được chia đôi. Theo tính trực giao rời rạc của các côsin tại các điểm $\theta_j$, đây chính là các hệ số đúng của đa thức nội suy $f$ tại các điểm Chebyshev: $\sum_k c_k T_k$ có các giá trị $f(\cos \theta_j)$. Hàm Go tính tổng một cách trực tiếp, với $O(n^2)$ phép toán; Chương 5 tính nó với $O(n \log n)$ phép toán bằng FFT.

```go file=examples/C1/approx/approx.go region=chebyshev-coeffs
fx := make([]float64, n+1)
for j := range fx {
    fx[j] = f(math.Cos(float64(j) * math.Pi / float64(n)))
}
c := make([]float64, n+1)
for k := 0; k <= n; k++ {
    s := 0.0
    for j := 0; j <= n; j++ {
        term := fx[j] * math.Cos(float64(j*k)*math.Pi/float64(n))
        if j == 0 || j == n {
            term /= 2 // the end points count half
        }
        s += term
    }
    c[k] = 2 * s / float64(n)
}
c[0] /= 2
c[n] /= 2
return c
```

## Tốc độ giảm và độ trơn

Tốc độ thứ nhất liên quan đến các hàm chỉ có hữu hạn đạo hàm. Với một hàm $g$ khả vi liên tục trên $[-1, 1]$ trừ tại hữu hạn điểm, nơi nó có thể có bước nhảy, ta đặt $V(g)$ bằng $\int_{-1}^{1} \lvert g' \rvert \, dx$ cộng với tổng độ lớn của các bước nhảy. Đây là biến phân toàn phần của $g$.

::: proposition prop:bap-bv-decay (Tốc độ giảm khi độ trơn có hạn) {lean="none: Mathlib không có chuỗi Chebyshev, và chứng minh cần tích phân từng phần theo một hàm có biến phân bị chặn"}
Cho $\nu \ge 0$, cho $f, f', \dots, f^{(\nu - 1)}$ liên tục trên $[-1, 1]$, và cho $f^{(\nu)}$ thuộc loại nói trên với biến phân toàn phần $V$. Khi đó với $k > \nu$
$$ \lvert a_k \rvert \le \frac{2V}{\pi \, k (k - 1) \cdots (k - \nu)} . $$
:::

::: proof
Ta chứng minh trường hợp $\nu = 0$; trường hợp $\nu = 1$ là một bài tập và trường hợp tổng quát là [@trefethen2019, Theorem 7.1]. Cho $G(\theta) = f(\cos \theta)$ và cho $0 < \theta_1 < \dots < \theta_m < \pi$ là ảnh của các điểm nơi $f$ có bước nhảy hoặc $f'$ không tồn tại. Trên mỗi mảnh giữa chúng, lấy tích phân từng phần:
$$ \int G(\theta) \cos k\theta \, d\theta = \Bigl[ G(\theta) \frac{\sin k\theta}{k} \Bigr] - \frac{1}{k} \int G'(\theta) \sin k\theta \, d\theta . $$
Tại $\theta = 0$ và $\pi$, sin bằng $0$, nên các số hạng biên cộng lại thành $-\frac{1}{k} \sum_i J_i \sin k\theta_i$, trong đó $J_i$ là bước nhảy của $G$ tại $\theta_i$. Vì $\lvert \sin \rvert \le 1$,
$$ \lvert a_k \rvert \le \frac{2}{\pi k} \Bigl( \sum_i \lvert J_i \rvert + \int_0^{\pi} \lvert G'(\theta) \rvert \, d\theta \Bigr) = \frac{2V}{\pi k} . $$
Bước cuối đúng vì $x = \cos \theta$ đơn điệu: các bước nhảy không đổi, và $\int_0^{\pi} \lvert G' \rvert \, d\theta = \int_{-1}^{1} \lvert f' \rvert \, dx$.
:::

Với $\lvert x \rvert$, ta có thể lấy $\nu = 1$: đạo hàm là $\operatorname{sign} x$, với một bước nhảy độ lớn $2$ và $V = 2$. Cận là $4/(\pi k (k - 1))$, và các hệ số chẵn thật có độ lớn $4/(\pi (k^2 - 1))$. Với $\nu = 0$, cận chỉ cho $4/(\pi k)$.

## Hàm giải tích

Hàm Runge trơn trên $[-1, 1]$, nhưng các hệ số của nó chỉ giảm với tốc độ cấp số nhân $\rho^{-k}$. Tốc độ này được quyết định bởi các cực $\pm i/5$ trong mặt phẳng phức, thông qua các đường cong sau.

::: definition def:bap-bernstein-ellipse (Elip Bernstein)
Với $\rho > 1$, **elip Bernstein** $E_\rho$ là ảnh của đường tròn $\lvert z \rvert = \rho$ qua ánh xạ $x = \frac{1}{2}(z + z^{-1})$. Nó là một elip với các tiêu điểm $\pm 1$ và các bán trục $\frac{1}{2}(\rho + \rho^{-1})$ và $\frac{1}{2}(\rho - \rho^{-1})$.
:::

::: lean def:bap-bernstein-ellipse
:::

Ánh xạ này biến đường tròn đơn vị thành $[-1, 1]$, hai lần, và biến hình vành khăn $1 < \lvert z \rvert < \rho$ thành miền bên trong $E_\rho$ bỏ đi khoảng đó. Một điểm $x_0$ nằm trên $E_\rho$ với $\rho = \lvert x_0 + \sqrt{x_0^2 - 1} \rvert$, trong đó căn được chọn để giá trị này ít nhất bằng $1$. Với $x_0 = i/5$, điều này cho $\rho = \frac{1}{5} + \sqrt{1.04} = 1.2198$, như @fig:bap-bernstein-ellipses cho thấy.

::: figure fig:bap-bernstein-ellipses {fig=c1-bap-bernstein-ellipses width=0.7}
Các elip Bernstein $E_\rho$ với $\rho = 1.22$, $1.5$ và $2$ quanh khoảng $[-1, 1]$ (nét đậm). Các cực $\pm i/5$ của hàm Runge (các chấm) nằm trên elip với $\rho = 1.2198$ (màu nhấn).
:::

::: theorem thm:bap-analytic-decay (Tốc độ giảm với hàm giải tích) {lean="none: chứng minh cần chuỗi Chebyshev và một tích phân đường trên elip Bernstein, mà Mathlib không có"}
Cho $f$ giải tích trong miền mở giới hạn bởi $E_\rho$, với $\lvert f \rvert \le M$ ở đó. Khi đó

1. $\lvert a_k \rvert \le 2M \rho^{-k}$ với $k \ge 1$;
2. $\lVert f - f_n \rVert_\infty \le \dfrac{2M \rho^{-n}}{\rho - 1}$ với chuỗi cắt cụt $f_n$;
3. $\lVert f - p_n \rVert_\infty \le \dfrac{4M \rho^{-n}}{\rho - 1}$ với đa thức nội suy $p_n$ tại các điểm Chebyshev $\cos(j\pi/n)$.
:::

::: proof
1. Hàm $\Phi(z) = f\bigl( \frac{1}{2}(z + z^{-1}) \bigr)$ giải tích trong hình vành khăn $\rho^{-1} < \lvert z \rvert < \rho$, với $\lvert \Phi \rvert \le M$ và $\Phi(z) = \Phi(1/z)$. Trên đường tròn đơn vị, $\Phi(e^{i\theta}) = f(\cos \theta)$ là hàm chẵn theo $\theta$, nên
$$ a_k = \frac{1}{\pi} \int_{-\pi}^{\pi} \Phi(e^{i\theta}) e^{-ik\theta} \, d\theta = \frac{1}{\pi i} \oint_{\lvert z \rvert = 1} \Phi(z) \, z^{-k - 1} \, dz . $$
Theo định lý Cauchy, tích phân không đổi nếu thay đường tròn $\lvert z \rvert = 1$ bằng $\lvert z \rvert = s$ với $1 < s < \rho$. Trên đường tròn đó, hàm dưới dấu tích phân không vượt quá $M s^{-k - 1}$ và độ dài là $2\pi s$, nên $\lvert a_k \rvert \le 2M s^{-k}$. Cho $s \to \rho$.
2. Phần 1 chỉ ra rằng chuỗi hội tụ đều, và tổng của nó là $f$, vì $F$ là tổng của chuỗi Fourier của nó. Vì $\lvert T_k \rvert \le 1$, ta có $\lVert f - f_n \rVert_\infty \le \sum_{k > n} 2M \rho^{-k} = 2M \rho^{-n}/(\rho - 1)$.
3. Tại các điểm $x_j = \cos(j\pi/n)$, với $k = 2mn \pm r$ và $0 \le r \le n$, ta có $T_k(x_j) = \cos(k j\pi/n) = \cos(r j\pi/n) = T_r(x_j)$. Vậy với $k > n$, đa thức nội suy của $T_k$ là một $T_r$ nào đó với $r \le n$; đây là hiện tượng chồng phổ. Phép nội suy là tuyến tính và chuỗi hội tụ tại các nút, nên $p_n = f_n + \sum_{k > n} a_k T_{r(k)}$ và $f - p_n = \sum_{k > n} a_k (T_k - T_{r(k)})$. Mỗi số hạng không vượt quá $2 \lvert a_k \rvert$, và phần 1 cho cận.
:::

Định lý giải thích các chấm màu nhấn của @fig:bap-coefficients và sự hội tụ của phép nội suy Chebyshev trong @fig:itp-convergence. Với hàm Runge, $M$ tăng không bị chặn khi $\rho \to 1.2198$, nhưng mọi $\rho$ nhỏ hơn đều dùng được, và sai số quan sát được của $p_n$ gần với $\rho^{-n}$: $2.26 \cdot 10^{-9}$ với $n = 100$, so với $1.2198^{-100} = 2.35 \cdot 10^{-9}$. Với một hàm nguyên như $e^{x}$, mọi $\rho$ đều dùng được, nên các hệ số giảm nhanh hơn mọi cấp số nhân. Một phản ví dụ: $\lvert x \rvert$ không giải tích tại $0$, điểm này nằm bên trong mọi $E_\rho$, nên định lý không áp dụng được, và các hệ số chỉ giảm theo lũy thừa.

::: pitfall pit:bap-complex-poles
Độ trơn trên khoảng không quyết định tốc độ. Hàm Runge và $1/(1 + x^2)$ đều giải tích trên đường thẳng thực, nhưng các cực $\pm i$ của hàm thứ hai cho $\rho = 1 + \sqrt{2}$, tức là khoảng $0.38$ chữ số cho mỗi bậc, so với $0.086$ của hàm Runge. Hãy tìm điểm kỳ dị gần nhất trong mặt phẳng phức, được đo bằng các elip $E_\rho$, chứ không phải bằng khoảng cách đến khoảng.
:::

::: check chk:bap-series
1. Tìm các hệ số Chebyshev của $x^3$ từ $T_3 = 4x^3 - 3x$.
2. $\rho$ bằng bao nhiêu với $f(x) = 1/(x - 2)$ trên $[-1, 1]$, và mỗi bậc thêm vào cho khoảng bao nhiêu chữ số?
3. Dùng @prop:bap-bv-decay với $\nu = 0$ để chặn các hệ số của $\operatorname{sign} x$, và so sánh với $\lvert x \rvert$.
:::

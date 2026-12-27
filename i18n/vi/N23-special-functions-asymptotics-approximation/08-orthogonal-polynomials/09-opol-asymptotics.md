---
title: "Bậc lớn và tính toán"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/09-opol-asymptotics.md
source_hash: "d74456b7"
translator: agent
reviewed_by: ""
---

## Các đa thức Legendre bậc lớn

Chứng minh của @prop:opol-legendre-spacing đã so sánh $\sqrt{\sin\theta} \; P_n(\cos\theta)$ với một hàm sin có tần số $n + \frac12$. Bây giờ ta tìm biên độ và pha. @fig:opol-legendre cho thấy kết quả với bậc 20.

::: theorem thm:opol-legendre-asymptotic (Các đa thức Legendre bậc lớn) {lean="none: Mathlib không có dạng tiệm cận nào của các đa thức Legendre"}
Cho $0 < \varepsilon < \frac\pi2$. Có một số $C$ chỉ phụ thuộc $\varepsilon$ sao cho với mọi $n \ge 1$ và mọi $\theta \in [\varepsilon, \pi - \varepsilon]$
$$ \Big| P_n(\cos\theta) - \sqrt{\frac{2}{\pi n \sin\theta}} \; \cos \Big( \big( n + \tfrac12 \big) \theta - \frac\pi4 \Big) \Big| \le \frac{C}{n^{3/2}} . $$ {#eq:opol-legendre-asymptotic}
:::

Tích phân Laplace là một tích phân thuộc loại của @sec:sdpt-stationary, trong đó các đầu mút có đóng góp. Các định lý ở mục đó có một số mũ cố định, còn ở đây $\theta$ là một tham số. Vì vậy ta tự làm các ước lượng và thấy rằng chúng đều theo $\theta$.

::: proof
*Một dạng mới của tích phân.* Trong @prop:sdpt-legendre-integral ta lấy $x = \cos\theta$ và $r = i \sin\theta$. Ký hiệu $v$ là côsin trong tích phân, ta có
$$ P_n(\cos\theta) = \frac1\pi \int_{-1}^1 \frac{(\cos\theta + i v \sin\theta)^n}{\sqrt{1 - v^2}} \, dv = \frac2\pi \operatorname{Re} \int_0^1 \frac{(\cos\theta + i v \sin\theta)^n}{\sqrt{1 - v^2}} \, dv , $$
vì $-v$ cho liên hợp phức. Ta đặt $v = 1 - u$. Khi đó $\cos\theta + iv\sin\theta = e^{i\theta} (1 - qu)$ với $q = i \sin\theta \, e^{-i\theta}$, và
$$ P_n(\cos\theta) = \frac2\pi \operatorname{Re} \big( e^{in\theta} A \big) , \qquad A = \int_0^1 \frac{(1 - qu)^n}{\sqrt{u (2 - u)}} \, du . $$ {#eq:opol-legendre-endpoint}
Ở đây $|q| = \sin\theta \le 1$ và $\operatorname{Re} q = \sin^2\theta \ge \sigma$ với $\sigma = \sin^2\varepsilon$. Với $0 \le u \le 1$
$$ |1 - qu|^2 = \cos^2\theta + (1 - u)^2 \sin^2\theta = 1 - u(2 - u) \sin^2\theta \le 1 - \sigma u \le e^{-\sigma u} . $$ {#eq:opol-legendre-decay}

*Ba phép thay thế.* Ta so sánh $A$ với $\int_0^\infty e^{-nqu} \, \frac{du}{\sqrt{2u}}$. Mọi hằng số dưới đây chỉ phụ thuộc $\sigma$.

1. Với $0 < u \le 1$ ta có $0 \le \frac{1}{\sqrt{u(2 - u)}} - \frac{1}{\sqrt{2u}} \le \sqrt u$. Vậy việc thay căn gây ra sai số không vượt quá
$$ \int_0^\infty \sqrt u \; e^{-n\sigma u/2} \, du = \Gamma \big( \tfrac32 \big) \Big( \frac{2}{n\sigma} \Big)^{3/2} . $$
2. Ta thay $(1 - qu)^n$ bằng $e^{-nqu}$. Cả $|1 - qu|$ và $|e^{-qu}|$ đều không vượt quá $e^{-\sigma u/2}$. Với $\operatorname{Re} z \ge 0$ ta có $|e^{-z} - 1 + z| \le \frac{|z|^2}{2}$. Từ $|a^n - b^n| \le n \, |a - b| \max(|a|, |b|)^{n-1}$ ta được
$$ \big| (1 - qu)^n - e^{-nqu} \big| \le \frac{n u^2}{2} \, e^{-(n-1)\sigma u/2} \le n u^2 e^{-n\sigma u/2} . $$
Vậy phép thay này gây ra sai số không vượt quá $n \int_0^\infty u^{3/2} e^{-n\sigma u/2} \, du = n \, \Gamma(\frac52) \big( \frac{2}{n\sigma} \big)^{5/2}$, lại là một hằng số nhân với $n^{-3/2}$.
3. Ta thay đầu mút 1 của khoảng bằng $\infty$. Phép thay này gây ra sai số không vượt quá $\int_1^\infty e^{-n\sigma u} \, du = \frac{e^{-n\sigma}}{n\sigma}$, và sai số đó nhỏ hơn một hằng số nhân với $n^{-3/2}$.

*Số hạng chính.* Với $\operatorname{Re} s > 0$ ta có $\int_0^\infty e^{-su} \frac{du}{\sqrt u} = \sqrt{\pi/s}$ với căn chính. Vậy
$$ A = \sqrt{\frac{\pi}{2nq}} + O(n^{-3/2}) $$
đều theo $\theta$. Ta có $q = \sin\theta \, e^{i(\pi/2 - \theta)}$ và $|\frac\pi2 - \theta| < \frac\pi2$, nên $q^{-1/2} = (\sin\theta)^{-1/2} e^{i(\theta/2 - \pi/4)}$. Cùng với @eq:opol-legendre-endpoint, số hạng chính là
$$ \frac2\pi \sqrt{\frac{\pi}{2n \sin\theta}} \; \operatorname{Re} e^{i(n\theta + \theta/2 - \pi/4)} = \sqrt{\frac{2}{\pi n \sin\theta}} \; \cos \Big( \big( n + \tfrac12 \big) \theta - \frac\pi4 \Big) . $$
:::

::: figure fig:opol-legendre {fig=n23-opol-legendre width=0.95}
Hàm $P_{20}(\cos\theta)$ và dạng tiệm cận @eq:opol-legendre-asymptotic của hàm này (nét đứt), với $0 < \theta < \pi$. Hai đường cong gần nhau, trừ ở gần hai đầu, nơi dạng tiệm cận không bị chặn.
:::

::: example ex:opol-legendre-values (Giá trị tại một phần hai)
Với $x = \frac12$ ta có $\theta = \frac\pi3$.

| $n$ | $P_n(\frac12)$ | dạng tiệm cận | hiệu nhân với $n^{3/2}$ |
|---|---|---|---|
| 10 | $-0.188229$ | $-0.191717$ | $0.110$ |
| 50 | $-0.031059$ | $-0.031382$ | $0.114$ |
| 200 | $-0.0156505$ | $-0.0156912$ | $0.115$ |

Cột cuối vẫn bị chặn, như @thm:opol-legendre-asymptotic khẳng định.
:::

Kết quả này cũng cho giới hạn của hàm Christoffel trong @fig:opol-christoffel. Theo @eq:opol-legendre-asymptotic, với $x = \cos\theta$ và $\theta \in (0, \pi)$ cố định,
$$ p_j(x)^2 = \big( j + \tfrac12 \big) P_j(x)^2 = \frac{1}{\pi \sin\theta} \Big( 1 + \cos \big( (2j + 1) \theta - \tfrac\pi2 \big) \Big) + O \Big( \frac1j \Big) . $$
Ta lấy tổng theo $j < n$. Tổng của các côsin vẫn bị chặn, vì đó là các tổng của cấp số nhân với công bội $e^{2i\theta} \ne 1$. Vậy $\frac1n K_n(x, x) \to \frac{1}{\pi \sin\theta}$, và $n \, \lambda_n(x) \to \pi \sqrt{1 - x^2}$ với $-1 < x < 1$.

## Ở gần đầu của khoảng

Dạng tiệm cận không còn đúng khi $\theta$ có cỡ $\frac1n$. Ở vùng đó, khoảng cách từ các không điểm đến đầu $\theta = 0$ có cỡ $\frac1n$, và ta dùng biến $z = n\theta$.

Gọi $J_\alpha$ là [[bessel-function|hàm Bessel]] của @def:frob-bessel. Đây không phải là ma trận Jacobi $J_n$ của @sec:opol-zeros, vốn không có đối số. Hàm $(z/2)^{-\alpha} J_\alpha(z)$ là tổng của một chuỗi lũy thừa theo $z^2$, không có lũy thừa phân số nào, nên là một hàm nguyên:
$$ (z/2)^{-\alpha} J_\alpha(z) = \sum_{k=0}^\infty \frac{(-1)^k}{k! \; \Gamma(\alpha + k + 1)} \Big( \frac z2 \Big)^{2k} \qquad (z \in \mathbb{C}) . $$ {#eq:opol-bessel-entire}

::: theorem thm:opol-mehler-heine (Công thức Mehler-Heine) {lean="none: Mathlib không có đa thức Jacobi và cũng không có hàm Bessel"}
Cho $\alpha > -1$ và $\beta \in \mathbb{R}$. Với $\beta \le -1$, gọi $P_n^{(\alpha,\beta)}$ là đa thức của @eq:opol-hypergeometric. Khi đó, khi $n \to \infty$,
$$ n^{-\alpha} \, P_n^{(\alpha,\beta)} \Big( \cos \frac zn \Big) \to (z/2)^{-\alpha} J_\alpha(z) $$ {#eq:opol-mehler-heine}
đều trên mỗi tập con compact của $\mathbb{C}$.
:::

::: proof
Ta có $\frac12 (1 - \cos\frac zn) = \sin^2 \frac{z}{2n}$. Vậy theo @eq:opol-hypergeometric
$$ P_n^{(\alpha,\beta)} \Big( \cos \frac zn \Big) = \frac{(\alpha + 1)_n}{n!} \sum_{k=0}^n t_{n,k}(z) , \qquad t_{n,k}(z) = \frac{(-n)_k \, (n + \alpha + \beta + 1)_k}{(\alpha + 1)_k \, k!} \, \sin^{2k} \frac{z}{2n} . $$

*Từng số hạng.* Với $k$ cố định ta có $\frac{(-n)_k}{n^k} \to (-1)^k$, $\frac{(n + \alpha + \beta + 1)_k}{n^k} \to 1$, và $n \sin\frac{z}{2n} \to \frac z2$ đều với $|z| \le R$. Vậy $t_{n,k}(z) \to \frac{(-1)^k}{(\alpha + 1)_k \, k!} (\frac z2)^{2k}$ đều với $|z| \le R$.

*Một cận cho mọi số hạng.* Cho $|z| \le R$, $0 \le k \le n$ và đặt $c = |\alpha + \beta + 1|$. Khi đó $|(-n)_k| \le n^k$ và $|(n + \alpha + \beta + 1)_k| \le ((2 + c) n)^k$. Chuỗi lũy thừa của hàm sin cho $|\sin w| \le |w| e^{|w|}$, nên $|\sin\frac{z}{2n}|^2 \le \frac{R^2 e^R}{4n^2}$. Vậy
$$ |t_{n,k}(z)| \le \frac{1}{(\alpha + 1)_k \, k!} \Big( \frac{(2 + c) R^2 e^R}{4} \Big)^k . $$
Cận này không phụ thuộc $n$ và $z$, và tổng của các cận theo $k$ hội tụ.

*Giới hạn.* Phần đuôi của các tổng theo $k$ nhỏ đều, và trong phần còn lại mỗi số hạng hội tụ đều. Vậy tổng hội tụ đều với $|z| \le R$ đến $\sum_k \frac{(-1)^k}{(\alpha + 1)_k k!} (\frac z2)^{2k}$. Theo @cor:eums-ratio
$$ n^{-\alpha} \, \frac{(\alpha + 1)_n}{n!} = \frac{n^{-\alpha}}{\Gamma(\alpha + 1)} \cdot \frac{\Gamma(n + \alpha + 1)}{\Gamma(n + 1)} \to \frac{1}{\Gamma(\alpha + 1)} . $$
Vì $\Gamma(\alpha + 1) (\alpha + 1)_k = \Gamma(\alpha + k + 1)$ nên tích của hai giới hạn là @eq:opol-bessel-entire.
:::

Đây là **công thức Mehler-Heine**. Với $\alpha = \beta = 0$, công thức nói rằng $P_n(\cos\frac zn) \to J_0(z)$, và @fig:opol-heine cho thấy điều đó.

::: figure fig:opol-heine {fig=n23-opol-heine width=0.85}
Các hàm $P_n(\cos\frac zn)$ với $n = 5$, $10$ và $40$, và giới hạn $J_0(z)$ của chúng (nét đứt), với $0 \le z \le 10$.
:::

::: example ex:opol-heine (Tốc độ hội tụ)
Tại $z = 2$, các giá trị ứng với $n = 10$, $40$ và $50$ là $0.166711$, $0.209508$ và $0.212379$, và $J_0(2) = 0.223891$. Sai số có cỡ $\frac1n$. Một thay đổi nhỏ làm cho sai số nhỏ hơn nhiều. Trong @eq:opol-legendre-angle, tần số tự nhiên là $n + \frac12$. Nếu ta chia cho $n + \frac12$ thay vì cho $n$ thì ta được $P_{50}(\cos\frac{2}{50.5}) = 0.223901$.
:::

Sự hội tụ là đều trên các tập compact, nên theo định lý Hurwitz (@thm:argp-hurwitz) các không điểm cũng hội tụ. Gọi $\theta_1$ là không điểm nhỏ nhất của $P_n(\cos\theta)$ trong $(0, \pi)$. Khi đó $n\theta_1$ hội tụ đến không điểm dương đầu tiên $2.404826$ của $J_0$. Với $n = 50$ ta có $n\theta_1 = 2.380976$ và $(n + \frac12) \theta_1 = 2.404786$. Vậy không điểm lớn nhất của $P_n$ cách đầu 1 một khoảng $1 - \cos\theta_1 \approx \frac{2.89}{n^2}$.

## Các nút và các trọng số từ một ma trận

Khi $n$ nhỏ, ta có thể tìm các không điểm của $p_n$ bằng phương pháp nào cũng được. Khi $n$ lớn, ma trận Jacobi là điểm xuất phát tốt nhất. Theo @prop:opol-jacobi-matrix, các trị riêng của ma trận này là các nút. Các vectơ riêng cho các trọng số.

::: proposition prop:opol-golub-welsch (Trọng số từ các vectơ riêng) {lean="none: Mathlib không có cầu phương Gauss"}
Gọi $x_1, \dots, x_n$ là các trị riêng của ma trận Jacobi $J_n$ của $\mu$, và gọi $u_1, \dots, u_n$ là các vectơ riêng tương ứng có phần tử thực và độ dài 1. Khi đó các trọng số của quy tắc Gauss là
$$ w_k = \mu(\mathbb{R}) \cdot (\text{phần tử đầu của } u_k)^2 . $$ {#eq:opol-golub-welsch}
:::

::: proof
Theo @prop:opol-jacobi-matrix, vectơ $v(x_k) = (p_0, p_1(x_k), \dots, p_{n-1}(x_k))^T$ sinh ra không gian riêng ứng với $x_k$, và $|v(x_k)|^2 = 1/\lambda_n(x_k) = 1/w_k$. Vậy $u_k = \pm \sqrt{w_k} \; v(x_k)$. Phần tử đầu của $u_k$ có bình phương $w_k \, p_0^2 = w_k / \mu(\mathbb{R})$.
:::

::: example ex:opol-three-weights (Ba trọng số)
Trong @ex:opol-three-nodes, các vectơ riêng có phần tử đầu bằng 1 có bình phương độ dài $\frac94$ và $\frac{18}5$. Vậy bình phương các phần tử đầu của các vectơ có độ dài 1 là $\frac49$ và $\frac5{18}$. Khối lượng toàn phần là 2, và các trọng số là $\frac89$ và $\frac59$.
:::

Golub và Welsch đã biến kết quả này thành một thuật toán [@golubwelsch1969]. Phép lặp QR, hoặc biến thể QL của phép lặp này, làm cho các số bên cạnh đường chéo nhỏ dần bằng các phép quay. Ta chỉ cần các phần tử đầu của các vectơ riêng. Vì vậy chương trình áp dụng mỗi phép quay cho một hàng gồm các số, và chi phí là một hằng số nhân với $n^2$, không phải $n^3$. Phương thức sau đây là phép lặp QL. Đối tượng nhận `r` có các số $a_{k+1}$ trong `r.A`, $b_k$ trong `r.B` và $\mu(\mathbb{R})$ trong `r.Mass`.

```go file=examples/N23/orthopoly/recurrence.go region=gauss
// Gauss returns the nodes and the weights of the Gauss rule with n nodes. The
// nodes are not sorted.
func (r Recurrence) Gauss(n int) (x, w []float64, err error) {
    d := append([]float64(nil), r.B[:n]...)              // the diagonal
    e := append(append([]float64(nil), r.A[:n-1]...), 0) // beside the diagonal
    z := make([]float64, n)                              // first row of the eigenvectors
    z[0] = 1
    for l := range n {
        for step := 0; ; step++ {
            m := l // find a small number beside the diagonal
            for m < n-1 && math.Abs(e[m]) > 1e-16*(math.Abs(d[m])+math.Abs(d[m+1])) {
                m++
            }
            if m == l {
                break // d[l] is an eigenvalue
            }
            if step == 60 {
                return nil, nil, errors.New("orthopoly: no convergence")
            }
            g := (d[l+1] - d[l]) / (2 * e[l])
            g = d[m] - d[l] + e[l]/(g+math.Copysign(math.Hypot(g, 1), g))
            s, c, p := 1.0, 1.0, 0.0
            for i := m - 1; i >= l; i-- { // rotations of the rows i and i+1
                f, b := s*e[i], c*e[i]
                h := math.Hypot(f, g)
                e[i+1] = h
                if h == 0 {
                    s, c = 0, 1
                } else {
                    s, c = f/h, g/h
                }
                g = d[i+1] - p
                h = (d[i]-g)*s + 2*c*b
                p = s * h
                d[i+1] = g + p
                g = c*h - b
                z[i], z[i+1] = c*z[i]-s*z[i+1], s*z[i]+c*z[i+1]
            }
            d[l] -= p
            e[l], e[m] = g, 0
        }
    }
    for k := range z {
        z[k] *= r.Mass * z[k]
    }
    return d, z, nil
}
```

Chương trình cần các số $a_n$ và $b_n$. Đối với các hàm trọng cổ điển, @sec:opol-classical có các công thức. Đối với các hàm trọng khác, ta có thể tìm các số này từ các mômen $s_0, \dots, s_{2n-1}$ bằng quá trình của @thm:opol-recurrence. Nhưng ánh xạ này có số điều kiện lớn, và các sai số của mômen tăng nhanh theo $n$. Hàm `FromMoments` của gói dùng các phân số chính xác, nên hàm này an toàn nếu các mômen chính xác. Đối với độ đo của @ex:opol-gap, hàm cho $a_1^2 = \frac73$ và $a_2^2 = \frac{34}{105}$. Cuốn sách của Gautschi trình bày các phương pháp tốt hơn [@gautschi2004].

::: pitfall pit:opol-coefficients (Tìm không điểm từ các hệ số)
Có vẻ tự nhiên khi ta tính các hệ số của $p_n$ rồi đưa chúng cho một chương trình tìm không điểm của đa thức. Khi $n$ lớn, cách này thất bại. Giả sử ta cần quy tắc với 30 nút trên $[0, 1]$. Đa thức $P_{30}(2x - 1)$ có các hệ số nguyên đan dấu, và hệ số lớn nhất khoảng $1.6 \cdot 10^{21}$. Ta làm tròn mỗi hệ số thành một số có độ chính xác kép, với sai số tương đối không vượt quá $1.1 \cdot 10^{-16}$, và ta không gây ra sai số nào khác. Khi đó, bằng các phân số chính xác, ta thấy rằng đa thức đã làm tròn chỉ có 16 không điểm thực. Còn lại là 14 không điểm phức. Hai trong số đó là $0.939 \pm 0.136 \, i$. Không chương trình nào có thể sửa được điều này, vì thông tin đã mất.

Trên $[-1, 1]$, hệ số lớn nhất của $P_{30}$ là $6.9 \cdot 10^9$, và sự mất mát nhỏ hơn. Các không điểm của đa thức đã làm tròn đều thực, nhưng một số không điểm có sai số đến $6 \cdot 10^{-9}$. Các nút mà chương trình của ta tính từ $J_{30}$ có sai số dưới $10^{-12}$. Hệ thức truy hồi là cách đúng để lưu trữ một đa thức trực giao.
:::

Khi $n$ cỡ hàng nghìn, có một cách khác. Các công thức tiệm cận của mục này cho mỗi không điểm với một sai số nhỏ, và một hoặc hai bước của phương pháp Newton hoàn tất công việc. Nếu các công thức tiệm cận cũng cho các giá trị của $P_n$ và $P_n'$ trong các bước này thì chi phí là một hằng số nhân với $n$.

::: check chk:opol-asymptotics
1. Số hạng chính của @eq:opol-legendre-asymptotic có các không điểm $\theta$ nào, và khoảng cách giữa chúng là bao nhiêu? So sánh với @prop:opol-legendre-spacing.
2. Khi $\alpha = \beta = -\frac12$, @eq:opol-mehler-heine nói điều gì? Hãy dùng @ex:opol-chebyshev.
3. Vì sao chương trình cần $\mu(\mathbb{R})$ chứ không chỉ cần ma trận?
:::

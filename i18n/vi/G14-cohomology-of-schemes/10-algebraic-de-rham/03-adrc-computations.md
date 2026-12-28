---
title: "Các tính toán"
source: content/G14-cohomology-of-schemes/10-algebraic-de-rham/03-adrc-computations.md
source_hash: "d3edb9d6"
translator: agent
reviewed_by: ""
---

## Đường thẳng bỏ đi một số điểm

::: example ex:adrc-line (Đường thẳng bỏ đi một số điểm)
Cho $k$ có đặc số $0$, và cho $X = \mathbb{A}^1 \smallsetminus \{a_1, \dots, a_r\}$ với các $a_i \in k$ khác nhau và $r \geq 0$. Theo phép phân tích thành các phân thức đơn giản, các hàm trên $X$ có cơ sở gồm $z^m$ với $m \geq 0$ và $(z - a_i)^{-j}$ với $j \geq 1$. Mỗi hàm trong số đó, khi nhân với $dz$, đều có một tích phân, trừ $(z - a_i)^{-1}$. Không vi phân nào của một hàm chứa một hạng tử $(z - a_i)^{-1}\,dz$. Theo @prop:adrc-cech,
$$ H^0_{\mathrm{dR}}(X/k) = k , \qquad H^1_{\mathrm{dR}}(X/k) = \bigoplus_{i=1}^r k \cdot \Bigl[\frac{dz}{z - a_i}\Bigr] . $$ {#eq:adrc-line}
Vậy $\mathbb{A}^1$ chỉ có $H^0_{\mathrm{dR}} = k$, và $\mathbb{G}_m$ có hai nhóm số chiều $1$. Số Betti thứ nhất của một mặt phẳng bỏ đi $r$ điểm cũng là $r$.
:::

Trong đặc số $\ell > 0$, ta có $d(z^{\ell m}) = 0$. Vậy $H^0_{\mathrm{dR}}(\mathbb{A}^1/k) = k[z^\ell]$, và $H^1_{\mathrm{dR}}(\mathbb{A}^1/k)$ có cơ sở gồm $z^{\ell m-1}\,dz$ với $m \geq 1$. Cả hai đều có số chiều vô hạn.

## Tính bất biến đồng luân

Tích với một đường thẳng không làm thay đổi tôpô. Mệnh đề sau đây là dạng đại số của điều này.

::: proposition prop:adrc-homotopy (Tính bất biến đồng luân) {lean="none: phát biểu dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $k$ có đặc số $0$, và cho $X$ trơn trên $k$. Phép chiếu $\pi : X \times \mathbb{A}^1 \to X$ cảm sinh các đẳng cấu $H^n_{\mathrm{dR}}(X/k) \cong H^n_{\mathrm{dR}}(X \times \mathbb{A}^1/k)$ với mọi $n$. Với mỗi $a \in k$, ánh xạ ngược là phép kéo lùi dọc theo $x \mapsto (x, a)$.
:::

::: proof
*Các mảnh afin.* Cho $X = \operatorname{Spec} B$ và gọi $t$ là tọa độ của $\mathbb{A}^1$. Khi đó $\Omega_{B[t]/k} = \Omega_{B/k}[t] \oplus B[t]\,dt$. Vậy một dạng bậc $p$ trên $X \times \mathbb{A}^1$ viết được theo đúng một cách thành một tổng các hạng tử $t^m\alpha$ và $t^m\,dt \wedge \beta$, với $m \geq 0$ và các dạng $\alpha$, $\beta$ trên $X$ có bậc lần lượt là $p$ và $p - 1$. Ta lấy tích phân dọc theo đường thẳng:
$$ h(t^m\alpha) = 0 , \qquad h(t^m\,dt \wedge \beta) = \frac{t^{m+1}}{m+1}\,\beta . $$ {#eq:adrc-homotopy}
Các mẫu số là chỗ duy nhất ta cần đặc số $0$. Gọi $e$ là ánh xạ đặt $t = 0$ và $dt = 0$. Ta khẳng định rằng $dh + hd = 1 - e$. Với $\alpha$, điều này là hiển nhiên. Với $t^m\alpha$ mà $m \geq 1$, ta có $hd(t^m\alpha) = h(mt^{m-1}\,dt \wedge \alpha) = t^m\alpha$. Cuối cùng,
$$ dh(t^m\,dt \wedge \beta) = t^m\,dt \wedge \beta + \frac{t^{m+1}}{m+1}\,d\beta , \qquad hd(t^m\,dt \wedge \beta) = h(-t^m\,dt \wedge d\beta) = -\frac{t^{m+1}}{m+1}\,d\beta . $$
Vậy phép bao hàm $\Omega^\bullet_{B/k} \to \Omega^\bullet_{B[t]/k}$ là một tựa đẳng cấu.

*Trường hợp tổng quát.* Lấy một phủ afin hữu hạn $(U_i)$ của $X$ và phủ $(U_i \times \mathbb{A}^1)$ của $X \times \mathbb{A}^1$. Với $q$ cố định, ánh xạ $\pi^\ast$ của các phức kép @eq:adrc-double là một tích hữu hạn của các ánh xạ ở bước thứ nhất. Vậy $\pi^\ast$ là một tựa đẳng cấu trên các phức toàn phần (@cor:chcx-rows-qis). Nếu $s(x) = (x, a)$ thì $\pi \circ s = 1$, nên $s^\ast\pi^\ast = 1$ và $s^\ast$ là ánh xạ ngược.
:::

Bằng quy nạp, trong đặc số $0$, $H^n_{\mathrm{dR}}(\mathbb{A}^m/k)$ là $k$ với $n = 0$ và là $0$ với $n > 0$. Trong đặc số $\ell$, mệnh đề này sai ngay cả khi $X$ là một điểm.

## Không gian xạ ảnh

Gọi $\Omega^{\geq p}_X$ là phức con của $\Omega^\bullet_X$ với các số hạng $\Omega^j_X$ khi $j \geq p$, và $0$ ở các bậc thấp hơn. Có các dãy khớp ngắn các phức
$$ 0 \to \Omega^{\geq p+1}_X \to \Omega^{\geq p}_X \to \Omega^p_X[-p] \to 0 , $$ {#eq:adrc-truncation}
trong đó $\Omega^p_X[-p]$ là bó $\Omega^p_X$ đặt ở bậc $p$. Ta có $H^n(X, \Omega^p_X[-p]) = H^{n-p}(X, \Omega^p_X)$. Vậy một dãy khớp dài đưa ta từ một bước sang bước tiếp theo.

::: theorem thm:adrc-projective-space (Không gian xạ ảnh) {lean="none: phát biểu dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $k$ là một trường bất kỳ và $n \geq 0$. Khi đó
$$ \dim_k H^m_{\mathrm{dR}}(\mathbb{P}^n_k/k) = \begin{cases} 1 & \text{nếu } m \text{ chẵn và } 0 \leq m \leq 2n , \\ 0 & \text{trong các trường hợp còn lại.} \end{cases} $$ {#eq:adrc-projective-space}
:::

::: proof
Với $n = 0$, lược đồ là một điểm. Cho $n \geq 1$ và $X = \mathbb{P}^n_k$. Theo công thức Bott (@thm:cpsp-bott), $H^q(X, \Omega^p_X)$ là $k$ với $q = p$ và là $0$ với $q \neq p$. Vậy $H^m(X, \Omega^p_X[-p])$ là $k$ với $m = 2p$ và là $0$ trong các trường hợp còn lại.

Ta chỉ ra bằng quy nạp giảm theo $p$ rằng $H^m(X, \Omega^{\geq p}_X)$ có số chiều $1$ với $m = 2p, 2p + 2, \dots, 2n$ và số chiều $0$ với mọi $m$ khác. Với $p = n + 1$, phức này bằng $0$. Giả sử khẳng định đúng với $p + 1$. Nhóm $H^m(X, \Omega^{\geq p+1}_X)$ bằng $0$ với $m = 2p$ và $m = 2p + 1$. Trong dãy khớp dài của @eq:adrc-truncation, số hạng thứ ba khác $0$ chỉ khi $m = 2p$. Vậy $H^{2p}(X, \Omega^{\geq p}_X) \cong k$, và với $m \neq 2p$, ta được $H^m(X, \Omega^{\geq p+1}_X) \cong H^m(X, \Omega^{\geq p}_X)$. Trường hợp $p = 0$ chính là định lý.
:::

Đây là các số Betti của $\mathbb{P}^n(\mathbb{C})$.

## Một đường cong eliptic

Cho $k$ có đặc số khác $2$. Cho $E \subset \mathbb{P}^2$ là đường cong $y^2 = x^3 + ax + b$, trong đó $f = x^3 + ax + b$ không có nghiệm bội trong một bao đóng đại số của $k$. Khi đó $E$ trơn. Điểm $O$ ở vô cực là điểm duy nhất nằm ngoài $U_0 = E \smallsetminus \{O\}$. Ta lấy mảnh afin thứ hai là $U_1 = \{y \neq 0\}$, mảnh này chứa $O$. Trên $U_1$, ta có các hàm $w = x/y$ và $v = 1/y$, và
$$ v = w^3 + awv^2 + bv^3 . $$ {#eq:adrc-at-infinity}
Vậy $w$ là một tham số địa phương tại $O$, và $v = w^3 + aw^7 + \cdots$. Điều này cho ta các khai triển $y = w^{-3} + \cdots$ và $x = w^{-2} - aw^2 + \cdots$. Dạng
$$ \omega = \frac{dx}{y} = (-2 + \cdots)\,dw $$
là chính quy tại $O$. Trên $U_0$, ta cũng có $\omega = \frac{2\,dy}{f'(x)}$, và $y$, $f'(x)$ không đồng thời bằng $0$ tại điểm nào. Vậy $\omega$ là chính quy trên $U_0$, và nó sinh ra $\Omega^1_E$ ở đó, vì $dx = y\,\omega$ và $dy = \frac{1}{2}f'(x)\,\omega$. Theo @cor:smo-hypersurface, $\Omega^1_E \cong \mathcal{O}_E$, nên $\omega$ là một cơ sở của $H^0(E, \Omega^1_E)$.

Dạng $x\omega$ là chính quy trên $U_0$. Tại $O$, nó có khai triển $(-2w^{-2} + \cdots)\,dw$ với một cực điểm kép. Ta loại bỏ cực điểm này bằng một dạng khớp. Hàm $x^2/y = w^{-1} + \cdots$ là chính quy trên $U_0 \cap U_1$, và
$$ x\omega - 2\,d\Bigl(\frac{x^2}{y}\Bigr) = \Bigl(x - 4x + \frac{x^2(3x^2 + a)}{y^2}\Bigr)\omega = -(2aw^2 + 3bwv)\,\omega . $$ {#eq:adrc-second-kind}
Với bước cuối cùng, hãy thay $-3x$ bằng $-3xy^2/y^2$ và $y^2$ bằng $f$. Vế phải là chính quy trên $U_1$. Vậy theo @eq:adrc-two-sets, ta có hai đối chu trình đối với phủ $U_0$, $U_1$:
$$ [\omega] = (\omega, \omega; 0) , \qquad [\eta] = \Bigl(x\omega,\ -(2aw^2 + 3bwv)\,\omega;\ -\frac{2x^2}{y}\Bigr) . $$ {#eq:adrc-elliptic-basis}

::: proposition prop:adrc-elliptic (Một đường cong eliptic) {lean="none: phát biểu dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $k$ có đặc số khác $2$, và cho $E$ như ở trên. Khi đó $H^0_{\mathrm{dR}}(E/k)$, $H^1_{\mathrm{dR}}(E/k)$ và $H^2_{\mathrm{dR}}(E/k)$ có số chiều lần lượt là $1$, $2$, $1$, và các lớp $[\omega]$ và $[\eta]$ tạo thành một cơ sở của $H^1_{\mathrm{dR}}(E/k)$.
:::

::: proof
Với $p = 0$, dãy @eq:adrc-truncation là $0 \to \Omega^1_E[-1] \to \Omega^\bullet_E \to \mathcal{O}_E \to 0$. Dãy này cho ta
$$ \begin{aligned} 0 &\to H^0_{\mathrm{dR}}(E/k) \to H^0(E, \mathcal{O}_E) \xrightarrow{d} H^0(E, \Omega^1_E) \to H^1_{\mathrm{dR}}(E/k) \\ &\xrightarrow{\ \varepsilon\ } H^1(E, \mathcal{O}_E) \xrightarrow{\delta} H^1(E, \Omega^1_E) \to H^2_{\mathrm{dR}}(E/k) \to 0 . \end{aligned} $$ {#eq:adrc-curve-sequence}
Cả bốn nhóm đối đồng điều của các bó đều có số chiều $1$: ta có $h^0(\mathcal{O}_E) = h^1(\mathcal{O}_E) = 1$ theo @prop:cpsp-hypersurface với bậc $3$ trong $\mathbb{P}^2$, và $\Omega^1_E \cong \mathcal{O}_E$. Ánh xạ $d$ đầu tiên bằng $0$ trên các hằng số.

Ánh xạ $\varepsilon$ gửi một bộ ba $(\alpha_0, \alpha_1; g)$ đến lớp của $g$. Ta khẳng định rằng $g = -2x^2/y$ khác $0$ trong $H^1(E, \mathcal{O}_E)$. Nếu không, $g = f_1 - f_0$ với $f_i$ chính quy trên $U_i$. Khi đó $f_0$ có một cực điểm cấp đúng bằng $1$ tại $O$, vì $g$ có một cực điểm như vậy còn $f_1$ thì không có cực điểm; ở đây ta dùng $2 \neq 0$. Nhưng $f_0 \in k[x] \oplus k[x]y$, và $x^i$, $x^iy$ có các cực điểm cấp lần lượt là $2i$ và $2i + 3$. Các số này đều khác nhau, và không số nào bằng $1$. Đây là một mâu thuẫn.

Vậy $\varepsilon([\eta]) \neq 0$ và $\varepsilon$ là toàn ánh. Do đó $\delta = 0$, và @eq:adrc-curve-sequence cho ta mọi số chiều và cơ sở.
:::

Chứng minh này cũng dùng được trong đặc số $3$.

## Một đường cong afin giống 2

::: example ex:adrc-genus-two (Đường cong $y^2 = x^5 + 1$)
Cho $k$ có đặc số $0$ và $B = k[x, y]/(y^2 - x^5 - 1)$. Khi đó $2y\,dy = 5x^4\,dx$. Dạng $\omega = y\,dx - \frac{2}{5}x\,dy$ thỏa mãn $y\omega = dx$ và $\frac{5}{2}x^4\omega = dy$. Vậy $\omega = dx/y$ sinh ra $\Omega_{B/k}$. Môđun này là tự do địa phương hạng $1$, nên $\omega$ là một cơ sở của nó. Do đó mỗi dạng viết được theo đúng một cách thành $(P(x) + Q(x)y)\,\omega$ với các đa thức $P$, $Q$. Ta có
$$ d(x^m) = mx^{m-1}y\,\omega , \qquad d(x^my) = \Bigl(\bigl(m + \tfrac{5}{2}\bigr)x^{m+4} + mx^{m-1}\Bigr)\omega . $$ {#eq:adrc-reduction}
Quy tắc thứ nhất chỉ ra rằng mọi dạng $Q(x)y\,\omega$ đều khớp. Trong quy tắc thứ hai, nhân tử $m + \frac{5}{2}$ không bao giờ bằng $0$. Vậy ta có thể hạ mọi bậc $\geq 4$ của $P$, và một $P$ khác $0$ có bậc $\leq 3$ không bao giờ cho một dạng khớp. Do đó $H^1_{\mathrm{dR}}$ có cơ sở gồm $x^i\,dx/y$ với $i = 0, 1, 2, 3$. Với $m = 1$, ta đọc ra $x^5\omega \sim -\frac{2}{7}\omega$, trong đó $\sim$ có nghĩa là bằng nhau sai khác một dạng khớp.
:::

Số chiều này là $4 = 2g$ với giống $g = 2$. Chương trình của chương này thực hiện phép *hạ cấp của cực điểm* này cho mọi đường cong $y^r = f(x)$ (@exr:adrc-pole-order).

```go file=examples/G14/derham/derham.go region=reduce
// Reduce writes x^n dx/y^j on y^r = f(x) in the basis x^i dx/y^j with 0 <= i < deg f - 1, up to exact forms.
// The entry f[i] is the coefficient of x^i, f has no multiple root, and 0 < j < r.
func Reduce(f []int64, r, j, n int) []*big.Rat {
    e := len(f) - 1
    v := make([]*big.Rat, max(n+1, e-1))
    for i := range v {
        v[i] = new(big.Rat)
    }
    v[n].SetInt64(1)
    for ; n >= e-1; n-- { // subtract c d(x^m y^(r-j)), so that the term x^n goes away
        m := n - e + 1
        term := func(i int) *big.Rat { return big.NewRat(int64(m*r+i*(r-j))*f[i], int64(r)) }
        c := new(big.Rat).Quo(v[n], term(e))
        for i := range f {
            if m+i > 0 {
                w := v[m+i-1]
                w.Sub(w, new(big.Rat).Mul(c, term(i)))
            }
        }
    }
    return v[:e-1]
}
```

::: check chk:adrc-computations

1. Tìm $H^n_{\mathrm{dR}}(\mathbb{G}_m \times \mathbb{A}^1/k)$ với mọi $n$ trong đặc số $0$.
2. Trong @ex:adrc-genus-two, viết $x^4\,\omega$ và $x^6\,\omega$ theo cơ sở.
3. Vì sao chứng minh của @thm:adrc-projective-space không cần điều kiện nào về đặc số?
4. Trong @prop:adrc-elliptic, bước nào thất bại trong đặc số $2$ đối với một đường cong $y^2 = f(x)$, trước khi ta đi đến đối đồng điều?
:::

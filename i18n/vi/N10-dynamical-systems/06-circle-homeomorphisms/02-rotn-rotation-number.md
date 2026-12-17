---
title: Số quay
source: content/N10-dynamical-systems/06-circle-homeomorphisms/02-rotn-rotation-number.md
source_hash: "049d3813"
translator: agent
reviewed_by: ""
---

Một phép quay $R_\alpha$ dời mọi điểm một đoạn $\alpha$. Một đồng phôi đường tròn dời các điểm khác nhau những đoạn khác nhau, nhưng Poincaré nhận thấy rằng dù vậy nó vẫn có một độ quay trung bình, như nhau cho mọi quỹ đạo. Mục này chứng minh rằng trung bình đó tồn tại, tính nó với một cận cho sai số, và chứng tỏ rằng nó không đổi qua phép liên hợp và phụ thuộc liên tục vào ánh xạ.

## Độ dời trung bình

Cho $F$ là một phép nâng của một đồng phôi đường tròn. Điểm $x$ bị dời một đoạn $F^n(x) - x$ sau $n$ bước, nên $(F^n(x) - x)/n$ là độ dời trung bình của nó trên mỗi bước. Nhận xét đầu tiên là hai điểm không bao giờ trôi xa nhau tới cả một vòng.

::: lemma lem:rotn-displacement (Các độ dời ở gần nhau)
Với mọi $x, y \in \mathbb{R}$ và $n \ge 0$,
$$ \big| (F^n(x) - x) - (F^n(y) - y) \big| < 1 . $$
:::

::: proof
Cả hai độ dời đều có chu kỳ $1$ theo biến của chúng, nên ta có thể giả sử $y \le x < y + 1$. Vì $F^n$ tăng, $F^n(y) \le F^n(x) < F^n(y + 1) = F^n(y) + 1$. Vậy $F^n(x) - F^n(y)$ và $x - y$ đều nằm trong $[0, 1)$, và hiệu của chúng nằm trong $(-1, 1)$.
:::

::: theorem thm:rotn-rotation-number (Sự tồn tại của số quay)
Cho $F$ là một phép nâng của một đồng phôi đường tròn. Giới hạn
$$ \rho(F) = \lim_{n \to \infty} \frac{F^n(x) - x}{n} $$ {#eq:rotn-rotation-number}
tồn tại với mọi $x \in \mathbb{R}$, và không phụ thuộc vào $x$. Với mọi $x$ và mọi $n \ge 1$,
$$ |F^n(x) - x - n \rho(F)| < 1 . $$ {#eq:rotn-error}
Hơn nữa $\rho(F + k) = \rho(F) + k$ với mọi số nguyên $k$.
:::

::: proof
Gọi $M_n$ và $m_n$ là giá trị lớn nhất và giá trị nhỏ nhất của độ dời $F^n(x) - x$. Chúng tồn tại vì độ dời liên tục và có chu kỳ $1$, và $M_n - m_n < 1$ theo @lem:rotn-displacement. Với $n, k \ge 1$,
$$ F^{n + k}(x) - x = \big( F^n(F^k(x)) - F^k(x) \big) + \big( F^k(x) - x \big) , $$
nên $M_{n + k} \le M_n + M_k$ và $m_{n + k} \ge m_n + m_k$. Dãy $(M_n)$ dưới cộng tính và dãy $(m_n)$ trên cộng tính.

Ta chứng minh rằng $M_n/n$ dần tới $\rho^+ = \inf_k M_k/k$. Cận dưới đúng này hữu hạn, vì $M_k \ge m_k \ge k m_1$. Cố định $k$ và viết $n = jk + r$ với $0 \le r < k$. Tính dưới cộng tính cho $M_n \le j M_k + M_r$, với $M_0 = 0$. Chia cho $n$ và cho $n \to \infty$. Khi đó $j/n \to 1/k$, và $M_r$ chỉ nhận hữu hạn giá trị, nên $\limsup M_n/n \le M_k/k$. Vì $k$ tùy ý, $\limsup M_n/n \le \rho^+ \le \liminf M_n/n$. Tương tự, $m_n/n$ dần tới $\rho^- = \sup_k m_k/k$.

Vì $0 \le M_n - m_n < 1$, hai giới hạn bằng nhau; ta gọi chúng là $\rho(F)$. Khi đó $m_n \le n\rho(F) \le M_n$ với mỗi $n$, theo định nghĩa của cận dưới đúng và cận trên đúng. Độ dời $F^n(x) - x$ cũng nằm trong $[m_n, M_n]$, một khoảng có độ dài nhỏ hơn $1$, và điều đó chứng minh @eq:rotn-error. Chia @eq:rotn-error cho $n$ ta được giới hạn @eq:rotn-rotation-number với mọi $x$. Cuối cùng, $(F + k)^n(x) = F^n(x) + nk$ theo @lem:rotn-lift, và điều đó cho $\rho(F + k) = \rho(F) + k$.
:::

Các phép nâng của $f$ khác nhau những số nguyên, nên các giới hạn của chúng cũng vậy. Do đó lớp của $\rho(F)$ theo modulo $1$ chỉ phụ thuộc vào $f$.

::: definition def:rotn-rotation-number (Số quay)
**Số quay** của một đồng phôi đường tròn $f$ là điểm $\rho(f) = \pi(\rho(F)) \in \mathbb{S}$, trong đó $F$ là một phép nâng bất kỳ của $f$. Số thực $\rho(F)$ là *số tịnh tiến* của phép nâng.
:::

Ta thường viết $\rho(f)$ là số trong $[0, 1)$ đại diện cho nó. Phép quay $R_\alpha$ có $\rho(R_\alpha) = \alpha \bmod 1$, vì $F^n(x) - x = n\alpha$ với phép nâng $F(x) = x + \alpha$. Với phép nâng $x + 0.2 + 0.1 \sin 2\pi x$ của @fig:rotn-lift, độ dời nằm trong $[0.1, 0.3]$ ở mỗi bước, nên $\rho$ cũng nằm trong $[0.1, 0.3]$. Một đồng phôi đường tròn có một điểm bất động $p$ thì có $\rho(f) = 0$: một phép nâng có $F(p) = p + k$, và khi đó $F^n(p) = p + nk$, nên $\rho(F) = k$.

@fig:rotn-subadditive cho thấy dải của @eq:rotn-error. Độ dời của ba điểm tăng với cùng một hệ số góc, bên trong một dải rộng $2$ quanh đường thẳng $n\rho$.

::: figure fig:rotn-subadditive {fig=n10-rotn-subadditive panels=2 width=1.0}
Các độ dời của phép nâng $F_{\omega, K}$ của @eq:rotn-arnold với $\omega = 0.3$ và $K = 0.8$, có số quay $\rho = 0.2813$. (a) Độ dời $F^n(x) - x$ với $x = 0$, $\frac13$ và $\frac23$ và $0 \le n \le 30$, bên trong dải $|y - n\rho| < 1$ (tô bóng). (b) Các tỉ số $M_n/n$ và $m_n/n$ của độ dời lớn nhất và nhỏ nhất, với $1 \le n \le 60$. Chúng dần tới $\rho$ từ trên và từ dưới, và $M_n - m_n < 1$.
:::

## Tính số quay

Cận @eq:rotn-error biến định nghĩa thành một thuật toán có sai số được bảo đảm. Một quỹ đạo là đủ, và phần nguyên của $F^n(0)$ có thể được giữ riêng với phần lẻ, vì $F(y + j) = F(y) + j$.

::: algorithm alg:rotn-number (Số quay từ một quỹ đạo)
1. đầu vào: một phép nâng $F$ của một đồng phôi đường tròn và một số bước $n \ge 1$
2. $x \leftarrow 0$, $m \leftarrow 0$
3. lặp $n$ lần: $y \leftarrow F(x)$, $j \leftarrow \lfloor y \rfloor$, $m \leftarrow m + j$, $x \leftarrow y - j$
4. trả về giá trị ước lượng $r = (m + x)/n$ và cận $1/n$, với $|r - \rho(F)| < 1/n$
:::

Sau bước 3 ta có $m + x = F^n(0)$, nên cận sai số là @eq:rotn-error với $x = 0$. Hàm `Number` của gói Go `rotation` làm theo thuật toán này.

```go file=examples/N10/rotation/rotation.go region=number
x, m := 0.0, 0.0
for k := 0; k < n; k++ {
    y := f(x)
    j := math.Floor(y)
    m += j
    x = y - j
}
// Now F^n(0) = m + x, and |F^n(0) - n rho| < 1.
return (m + x) / float64(n), 1 / float64(n)
```

Nói chung cận $1/n$ không thể cải thiện, nhưng một quỹ đạo có thể cho biết nhiều hơn. Nếu thuật toán gặp một điểm $x$ với $F^q(x) = x + p$, thì $\rho(F) = p/q$ chính xác, như với một điểm bất động ở trên. Một chương trình làm việc với số dấu phẩy động chỉ có thể tìm một điểm như vậy một cách gần đúng; @sec:rotn-staircase tìm các tham số có một quỹ đạo tuần hoàn theo một cách khác.

## Phép liên hợp và tính liên tục

Số quay không nhận ra một phép đổi tọa độ trên đường tròn.

::: proposition prop:rotn-conjugacy (Các ánh xạ liên hợp có cùng số quay)
Cho $f$ và $h$ là các đồng phôi đường tròn. Khi đó $\rho(h \circ f \circ h^{-1}) = \rho(f)$.
:::

::: proof
Cho $F$ và $H$ là các phép nâng của $f$ và $h$. Khi đó $G = H \circ F \circ H^{-1}$ là một phép nâng của $g = h \circ f \circ h^{-1}$, và $G^n = H \circ F^n \circ H^{-1}$. Các hàm $H(x) - x$ và $H^{-1}(x) - x$ liên tục và có chu kỳ $1$, nên chúng bị chặn bởi một hằng số $C$. Đặt $y = H^{-1}(x)$. Khi đó
$$ |G^n(x) - F^n(x)| \le |H(F^n(y)) - F^n(y)| + |F^n(y) - F^n(x)| \le C + |y - x| + 1 \le 2C + 1 , $$
trong đó bước giữa dùng @lem:rotn-displacement ở dạng $|F^n(y) - F^n(x)| < |y - x| + 1$. Chia cho $n$ và cho $n \to \infty$: các giới hạn của $(G^n(x) - x)/n$ và $(F^n(x) - x)/n$ trùng nhau.
:::

Vậy số quay là một bất biến của phép liên hợp. Hai phép quay $R_\alpha$ và $R_\beta$ với $\alpha \not\equiv \beta$ không liên hợp qua bất kỳ đồng phôi đường tròn nào. Chúng có thể liên hợp qua một phép phản xạ, phép này đổi $\rho$ thành $-\rho$ (@exr:rotn-rotations-conjugate). Ánh xạ Prüfer của @sec:rotn-homeomorphisms có một số quay đếm các không điểm: trung bình một nghiệm của phương trình tuần hoàn có $\rho(F)$ không điểm trên mỗi chu kỳ.

Số quay cũng có dáng điệu tốt khi ánh xạ thay đổi. Ta đo khoảng cách giữa hai phép nâng bằng $\| F - G \| = \sup_x |F(x) - G(x)|$, một số hữu hạn vì $F - G$ có chu kỳ $1$.

::: proposition prop:rotn-continuity (Tính đơn điệu và tính liên tục)
Cho $F$ và $G$ là các phép nâng của các đồng phôi đường tròn.

1. Nếu $F(x) \le G(x)$ với mọi $x$, thì $\rho(F) \le \rho(G)$.
2. Với mọi $\varepsilon > 0$ có một $\delta > 0$ sao cho $\| F - G \| < \delta$ kéo theo $|\rho(F) - \rho(G)| < \varepsilon$.
:::

::: proof
1. Nếu $F^k(x) \le G^k(x)$, thì $F^{k + 1}(x) = F(F^k(x)) \le F(G^k(x)) \le G(G^k(x))$, vì $F$ tăng. Vậy $F^n \le G^n$ với mọi $n$, và các giới hạn @eq:rotn-rotation-number tại $x = 0$ thỏa mãn $\rho(F) \le \rho(G)$.
2. Chọn $n$ với $3/n < \varepsilon$. Ánh xạ $F$ liên tục đều trên $\mathbb{R}$, vì $F(x) - x$ liên tục và có chu kỳ $1$. Ta chứng minh bằng quy nạp theo $j$ rằng với mọi $\eta > 0$ có một $\delta > 0$ sao cho $\| F - G \| < \delta$ kéo theo $|G^j(0) - F^j(0)| < \eta$. Với $j = 0$ không có gì để chứng minh. Cho bước quy nạp, ta viết
$$ |G^{j}(0) - F^{j}(0)| \le |G(G^{j-1}(0)) - F(G^{j-1}(0))| + |F(G^{j-1}(0)) - F(F^{j-1}(0))| . $$
Số hạng thứ nhất nhỏ hơn $\| F - G \|$. Chọn $\eta' > 0$ sao cho $|F(a) - F(b)| < \eta/2$ mỗi khi $|a - b| < \eta'$. Nếu $\delta \le \eta/2$ và $\delta$ cũng dùng được cho $j - 1$ và $\eta'$, thì cả hai số hạng đều nhỏ hơn $\eta/2$. Lấy $\eta = 1$ và $j = n$. Với @eq:rotn-error cho $F$ và cho $G$,
$$ |n\rho(F) - n\rho(G)| \le |n\rho(F) - F^n(0)| + |F^n(0) - G^n(0)| + |G^n(0) - n\rho(G)| < 3 , $$
nên $|\rho(F) - \rho(G)| < 3/n < \varepsilon$.
:::

Với họ Arnold, $F_{\omega, K}$ tăng theo $\omega$, và $\| F_{\omega, K} - F_{\omega', K'} \| \le |\omega - \omega'| + |K - K'|/2\pi$. Vậy hàm $(\omega, K) \mapsto \rho(F_{\omega, K})$ liên tục, và không giảm theo $\omega$. Mathlib định nghĩa số tịnh tiến của một phép nâng đơn điệu là `CircleDeg1Lift.translationNumber`, và chứng minh tính bất biến qua phép liên hợp là `CircleDeg1Lift.translationNumber_conj_eq`.

::: check chk:rotn-rotation-number
1. Tìm $\rho(F)$ với phép nâng $F(x) = x + 3.25$, và số quay của ánh xạ đường tròn mà nó xác định.
2. Một phép nâng có $F^{100}(0) = 41.7$. Hỏi $\rho(F)$ nằm trong khoảng nào?
3. Chứng minh rằng $\rho(F^k) = k \rho(F)$ với mọi $k \ge 1$.
:::

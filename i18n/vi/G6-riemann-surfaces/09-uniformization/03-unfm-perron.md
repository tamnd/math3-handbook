---
title: "Phương pháp Perron"
source: content/G6-riemann-surfaces/09-uniformization/03-unfm-perron.md
source_hash: "efb99344"
translator: agent
reviewed_by: ""
---

Một phép hiệu chỉnh Poisson nâng một hàm điều hòa dưới lên và làm cho nó điều hòa trên một đĩa. Ý tưởng của Perron là lấy bao trên của cả một họ cho phép bước này trên mọi đĩa. Bao trên đó không thể được nâng lên thêm nữa, và nó điều hòa.

## Định lý

::: definition def:unfm-perron-family (Họ Perron)
Cho $W$ là một tập con mở liên thông của một mặt Riemann. Một **họ Perron trên một mặt Riemann** là một tập khác rỗng $\mathcal{F}$ gồm các hàm điều hòa dưới trên $W$ sao cho

1. nếu $u, v \in \mathcal{F}$ thì $\max(u, v) \in \mathcal{F}$;
2. nếu $u \in \mathcal{F}$ và $B \subset W$ là một đĩa tọa độ đóng thì $u_B \in \mathcal{F}$.

*Bao trên* của họ là hàm $\sup \mathcal{F}$ có giá trị $\sup_{u \in \mathcal{F}} u(x) \in (- \infty, \infty]$ tại $x$.
:::

::: lean def:unfm-perron-family
:::

::: theorem thm:unfm-perron (Phương pháp Perron) {lean="none: chứng minh cần phép hiệu chỉnh Poisson và nguyên lý Harnack, mà Mathlib không có"}
Cho $\mathcal{F}$ là một họ Perron trên $W$. Khi đó bao trên $\sup \mathcal{F}$ điều hòa trên $W$, hoặc bằng $\infty$ tại mọi điểm của $W$.
:::

::: proof
Đặt $s = \sup \mathcal{F}$, cho $B \subset W$ là một đĩa tọa độ đóng, và cho $x_0 \in \operatorname{int} B$. Chọn $v_n \in \mathcal{F}$ với $v_n(x_0) \to s(x_0)$, và đặt
$$ w_n = \big( \max(v_1, \dots, v_n) \big)_B . $$
Theo @prop:unfm-poisson-modification, $w_n \in \mathcal{F}$, $v_n \leq w_n \leq s$ và $w_1 \leq w_2 \leq \cdots$, và $w_n$ điều hòa trên $\operatorname{int} B$. Theo nguyên lý Harnack (@thm:harm-harnack-principle), $w = \lim w_n$ điều hòa trên $\operatorname{int} B$, hoặc bằng $\infty$ tại mọi điểm ở đó. Ta có $w \leq s$ và $w(x_0) = s(x_0)$.

Nếu $s(x_0) = \infty$ thì $w = \infty$ trên $\operatorname{int} B$, và $s$ cũng vậy. Bây giờ giả sử $s(x_0) < \infty$. Khi đó $w$ điều hòa. Ta chứng minh rằng $w = s$ trên $\operatorname{int} B$. Cho $x_1 \in \operatorname{int} B$, và chọn $v_n' \in \mathcal{F}$ với $v_n'(x_1) \to s(x_1)$. Đặt
$$ w_n' = \big( \max(v_1, \dots, v_n, v_1', \dots, v_n') \big)_B , \qquad w' = \lim w_n' . $$
Như trên, $w_n \leq w_n' \leq s$, nên $w \leq w' \leq s$, và $w'(x_1) = s(x_1)$. Tại $x_0$ cả ba hàm bằng nhau và hữu hạn. Vậy $w'$ điều hòa, và $w' - w \geq 0$ là một hàm điều hòa có giá trị $0$ tại $x_0$. Theo @prop:unfm-maximum, hàm này bằng $0$ trên $\operatorname{int} B$, nên $w(x_1) = w'(x_1) = s(x_1)$.

Vậy trên $\operatorname{int} B$, hàm $s$ hoặc điều hòa hoặc bằng $\infty$ tại mọi điểm. Các tập $\operatorname{int} B$ phủ $W$. Vậy $\{ s = \infty \}$ và $\{ s < \infty \}$ là các tập mở, và một trong hai tập là rỗng, vì $W$ liên thông.
:::

Chứng minh ngắn vì họ có nhiều phần tử. Dãy thứ hai là cần thiết: các hàm $w_n$ được chọn chỉ cho điểm $x_0$, và đẳng thức $w = s$ cần được chứng minh tại các điểm khác.

Đây là *phương pháp Perron*. Để tìm một hàm điều hòa có một tính chất cho trước, hãy lấy các hàm điều hòa dưới có một dạng yếu hơn của tính chất đó. Kiểm tra rằng chúng tạo thành một họ Perron, chặn chúng tại một điểm, và nghiên cứu bao trên tại biên.

## Thế vị trên các phần của một mặt

Trước hết ta dùng phương pháp này cho một bài toán biên. Cho $X$ là một mặt Riemann không compact, và cho $D$ là đĩa tọa độ đóng $\{ |z| \leq r \}$ của một bản đồ có ảnh chứa $\{ |z| \leq R \}$, với $R > r$. Ta tìm một hàm điều hòa bằng $1$ trên $\partial D$ và bằng $0$ ở xa. Biên ở xa phải có dáng điệu tốt, nên ta chọn nó một cách cẩn thận.

::: lemma lem:unfm-domains (Các miền có biên tốt) {lean="none: chứng minh dựng một dãy vét cạn mặt bằng các miền có biên là các đĩa tọa độ, một cách dựng bằng phủ mà Mathlib không có"}
Cho $X$ là một mặt Riemann không compact và $K \subset X$ là một tập compact. Có một tập mở liên thông $\Omega \supseteq K$ có bao đóng compact và các đĩa tọa độ đóng $B_1, \dots, B_k$ không giao $\Omega$, sao cho $\varnothing \neq \partial \Omega \subseteq \partial B_1 \cup \dots \cup \partial B_k$.
:::

::: proof
Phủ $K$ bằng hữu hạn đĩa tọa độ đóng và nối chúng bằng các đường đi. Ta được một tập compact liên thông $K' \supseteq K$. Phần trong của hữu hạn đĩa tọa độ đóng phủ $K'$. Cho $V$ là hợp của chúng, một tập mở có bao đóng compact. Tập $\partial V$ compact và không giao $K'$, nên có hữu hạn đĩa tọa độ đóng $B_i \subset X \setminus K'$ mà phần trong của chúng phủ $\partial V$. Cho $\Omega$ là thành phần liên thông của tập mở $O = V \setminus (B_1 \cup \dots \cup B_k)$ chứa $K'$.

Bao đóng của nó compact. Vì $X$ liên thông và không compact nên $\Omega \neq X$ có một điểm biên. Cho $x \in \partial \Omega$. Không có điểm nào của $\Omega$ nằm trong tập mở $\operatorname{int} B_i$, nên $x \notin \operatorname{int} B_i$ với mỗi $i$. Vậy $x \notin \partial V$, và $x \in V$. Nếu $x \in O$ thì thành phần liên thông của $O$ chứa $x$ là tập mở và giao $\Omega$, nên nó chính là $\Omega$, điều này sai vì $x \notin \Omega$. Vậy $x \in B_i \setminus \operatorname{int} B_i$ với một $i$ nào đó.
:::

::: lemma lem:unfm-potential (Thế vị của một đĩa) {lean="none: chứng minh dùng phương pháp Perron và dãy vét cạn bằng các miền tốt, mà Mathlib không có"}
Cho $X$, $D$ và $R$ như trên, và cho $\Omega$ như trong @lem:unfm-domains với một tập compact chứa $\{ |z| \leq R \}$. Có đúng một hàm liên tục $\omega_\Omega$ trên $\bar{\Omega} \setminus \operatorname{int} D$ điều hòa trên $\Omega \setminus D$, bằng $1$ trên $\partial D$ và bằng $0$ trên $\partial \Omega$. Trên $\Omega \setminus D$, các giá trị của nó nằm giữa $0$ và $1$. Nếu $\Omega'$ là một tập thứ hai như vậy và $\Omega \subseteq \Omega'$ thì $\omega_\Omega \leq \omega_{\Omega'}$ trên $\Omega \setminus D$.
:::

::: proof
Tập $W = \Omega \setminus D$ liên thông, vì một phần của một đường đi nằm trong $\{ |z| < R \}$ có thể được dời vào hình vành khăn $r < |z| < R$. Cho $\mathcal{F}$ là tập các hàm điều hòa dưới $v \leq 1$ trên $W$ với $\limsup_{x \to y} v(x) \leq 0$ tại mỗi $y \in \partial \Omega$. Tập này chứa $0$. Theo @prop:unfm-max-subharmonic và @prop:unfm-poisson-modification, nó là một họ Perron, vì $v_B = v$ bên ngoài tập compact $B$ và $v_B \leq 1_B = 1$. Vậy $\omega = \sup \mathcal{F}$ điều hòa trên $W$, với $0 \leq \omega \leq 1$.

*Tại $\partial D$.* Hàm
$$ v(z) = \max \Big( 0, \; 1 - \frac{\log(|z|/r)}{\log(R/r)} \Big) \text{ khi } |z| < R , \qquad v = 0 \text{ ở những chỗ khác} , $$ {#eq:unfm-inner-barrier}
liên tục trên $W$. Hàm này điều hòa dưới theo phép thử địa phương, vì tại các điểm có $|z| = R$ nó có giá trị $0$ và không âm ở gần đó. Vậy $v \in \mathcal{F}$ và $v \leq \omega \leq 1$, và $\omega(x) \to 1$ khi $x$ dần tới $\partial D$.

*Tại $\partial \Omega$.* Cho $y \in \partial \Omega$ nằm trên $\partial B_i$, trong đó $B_i = \{ |\zeta| \leq \rho \}$ trong một bản đồ $\zeta$. Với $\rho' > \rho$ đủ gần $\rho$, đĩa $\{ |\zeta| \leq \rho' \}$ nằm trong bản đồ và không giao $D$. Trên $A = \Omega \cap \{ \rho < |\zeta| < \rho' \}$, hàm $b = \log(|\zeta|/\rho) / \log(\rho'/\rho)$ điều hòa và dương. Một điểm biên của $A$ hoặc nằm trong $\partial \Omega$, hoặc nằm trong $\Omega$ với $|\zeta| = \rho'$, nơi $b = 1$. Vậy với $v \in \mathcal{F}$, nguyên lý so sánh cho $v \leq b$ trên $A$. Khi đó $0 \leq \omega \leq b$ trên $A$, và $\omega(x) \to 0$ khi $x \to y$.

Tính duy nhất và bất đẳng thức $\omega_\Omega \leq \omega_{\Omega'}$ suy ra từ nguyên lý so sánh trên $W$. Hàm $\omega$ không phải là hằng, nên theo @prop:unfm-maximum, nó không nhận các giá trị $0$ và $1$ trên $W$.
:::

@fig:unfm-perron vẽ họ này với một đĩa $\Omega$ trong mặt phẳng, khi đó $\omega_\Omega$ là một bội của một hàm lôgarit.

::: figure fig:unfm-perron {fig=g6-unfm-perron width=0.85}
Phương pháp Perron với $\Omega = \mathbb{D}$ và $D = \{ |z| \leq \frac{1}{5} \}$ trên trục thực. Ba đường cong nét đứt là các phần tử của họ, các hàm của @eq:unfm-inner-barrier với $R = 0.35$, $0.5$ và $0.7$. Đường cong liền nét là bao trên $\omega_\Omega = - \log |z| / \log 5$.
:::

Bây giờ cho $\Omega$ lớn dần. Theo @def:rsurf-riemann-surface, $X$ có một cơ sở đếm được, nên nó là hợp của các tập compact $K_1 \subset K_2 \subset \cdots$ (@lem:pou-compact-exhaustion). Áp dụng @lem:unfm-domains trước hết cho $K_1 \cup \{ |z| \leq R \}$, rồi lần lượt cho $K_{n + 1} \cup \bar{\Omega}_n$. Ta được các tập $\Omega_1 \subset \Omega_2 \subset \cdots$ với $\bar{\Omega}_n \subset \Omega_{n + 1}$ và $\bigcup \Omega_n = X$. Ta cố định một *dãy vét cạn* như vậy. Theo @lem:unfm-potential, các hàm $\omega_{\Omega_n}$ tăng và không lớn hơn $1$. Theo nguyên lý Harnack trong các đĩa tọa độ, giới hạn của chúng
$$ \omega = \lim_{n \to \infty} \omega_{\Omega_n} $$ {#eq:unfm-omega}
điều hòa trên $X \setminus D$, với $0 < \omega \leq 1$. Vì $\omega_{\Omega_1} \leq \omega \leq 1$, hàm này liên tục trên $X \setminus \operatorname{int} D$ với giá trị $1$ trên $\partial D$. Một dãy tăng các hàm liên tục có giới hạn liên tục thì hội tụ đều trên các tập compact (@prop:nsp-dini). Vậy sự hội tụ trong @eq:unfm-omega là đều trên các tập con compact của $X \setminus \operatorname{int} D$.

Chứng minh của @thm:unfm-perron và của nguyên lý so sánh không dùng cơ sở đếm được của $X$. Vậy phương pháp Perron cho hàm điều hòa mà @exr:rsurf-rado đòi hỏi. Cho $\mathcal{F}$ là tập các hàm điều hòa dưới $v \leq r$ trên $X \setminus D$ với $\limsup_{x \to y} v(x) \leq \operatorname{Re} z(y)$ tại mỗi $y \in \partial D$. Đó là một họ Perron chứa $-r$, nên bao trên $u$ của nó điều hòa với $|u| \leq r$. Lấy $C$ với $C \log(R/r) \geq R + r$. Khi đó hàm $\max(-r, \operatorname{Re} z - C \log(|z|/r))$ với $|z| < R$, được kéo dài bởi $-r$, thuộc $\mathcal{F}$. Theo nguyên lý so sánh trên hình vành khăn $r < |z| < R$, mỗi $v \in \mathcal{F}$ không lớn hơn $\operatorname{Re} z + C \log(|z|/r)$ ở đó. Vậy $u$ có giá trị biên $\operatorname{Re} z$ trên $\partial D$, và nó không phải là hằng.

## Phương pháp Perron trên một lưới

Phương pháp này cũng là một thuật toán. Lấy một lưới các hình vuông phủ một miền phẳng bị chặn, với giá trị $0$ tại các điểm ngoài. Với hàm Green có cực điểm tại một điểm lưới $c$, ta muốn một hàm $g$ mà tại mỗi điểm trong khác $c$, giá trị của nó bằng trung bình của bốn điểm lân cận. Quanh một cực điểm dạng $- \log |z|$, thông lượng qua một đường cong đóng bằng $2 \pi$, nên trên lưới, bốn hiệu $g(c) - g(\text{điểm lân cận})$ phải có tổng bằng $2 \pi$. Tức là $g(c)$ bằng trung bình của các điểm lân cận cộng $\frac{\pi}{2}$.

::: algorithm alg:unfm-discrete-perron (Phương pháp Perron rời rạc cho hàm Green) {lean="none: chứng minh rằng phép lặp trên lưới hội tụ tới hàm Green cần một nguyên lý cực đại rời rạc, mà Mathlib không có"}
Đầu vào: một số chẵn $n$, một phép thử cho biết những điểm nào của hình vuông $[-1, 1]^2$ thuộc miền, và một dung sai. Miền chứa $0$. Một điểm lưới là điểm trong nếu nó thuộc miền và không nằm trên cạnh của hình vuông. Đầu ra: các giá trị xấp xỉ của hàm Green với cực điểm $0$ tại các điểm của lưới có bước $2/n$, và số lượt quét.

1. Bắt đầu với giá trị $0$ tại mỗi điểm.
2. Đi qua các điểm trong theo thứ tự. Thay mỗi giá trị bằng trung bình của bốn giá trị lân cận, cộng thêm $\frac{\pi}{2}$ tại tâm.
3. Lặp lại bước 2 cho tới khi không giá trị nào tăng quá dung sai.
:::

```go file=examples/G6/uniformize/uniformize.go region=perron
// Green works on the grid of (n+1) x (n+1) points of the square [-1, 1]^2,
// with the pole at the centre; n must be even. A point is inner if inside
// says so and it is not on the edge of the square. Green returns the values
// and the number of sweeps. No value changes by more than tol in the last one.
func Green(n int, inside func(x, y float64) bool, tol float64) ([][]float64, int) {
    h := 2 / float64(n)
    v := make([][]float64, n+1)
    var inner [][2]int
    for i := range v {
        v[i] = make([]float64, n+1)
        for j := range v[i] {
            if 0 < i && i < n && 0 < j && j < n && inside(float64(i)*h-1, float64(j)*h-1) {
                inner = append(inner, [2]int{i, j})
            }
        }
    }
    for sweep := 1; ; sweep++ {
        move := 0.0
        for _, p := range inner {
            i, j := p[0], p[1]
            m := (v[i-1][j] + v[i+1][j] + v[i][j-1] + v[i][j+1]) / 4
            if i == n/2 && j == n/2 {
                m += math.Pi / 2
            }
            move = max(move, m-v[i][j])
            v[i][j] = m
        }
        if move <= tol {
            return v, sweep
        }
    }
}
```

Gọi một hàm lưới $v$ là thấp nếu tại mỗi điểm trong, giá trị của nó không lớn hơn giá trị mới ở bước 2. Hàm $0$ là thấp. Một bước làm tăng một giá trị của một hàm thấp, và hàm mới vẫn thấp, vì các trung bình khác không giảm. Hệ phương trình cho $g$ có nghiệm. Thật vậy, nếu bỏ đi các số hạng $\frac{\pi}{2}$ thì một nghiệm đạt cực đại và cực tiểu tại các điểm ngoài, nên nó bằng $0$. Một hệ tuyến tính vuông có tính chất này luôn giải được. Nghiệm $g$ cũng đạt giá trị nhỏ nhất tại một điểm ngoài, vì tại một điểm trong, nó không nhỏ hơn trung bình của các điểm lân cận. Vậy $g \geq 0$. Nếu $v \leq g$ trước một bước thì $v \leq g$ sau bước đó, vì trung bình của $v$ không lớn hơn trung bình của $g$. Vậy các giá trị tăng và bị chặn, và chúng hội tụ tới một nghiệm của hệ phương trình, chính là $g$. Đây là một bản sao rời rạc của chứng minh ở trên.

Giới hạn $g$ gần với hàm Green khi bước lưới nhỏ, nhưng ta chưa chứng minh một cận sai số. Với đĩa đơn vị, ta so sánh với $- \log |z|$. Tại $|z| = \frac{1}{2}$ trên trục, giá trị phải là $\log 2 = 0.6931$. Các phép kiểm thử tìm được các sai số $0.0256$, $0.0147$ và $0.0081$ với $n = 20$, $40$ và $80$. Với $n = 200$ và dung sai $10^{-7}$, chương trình cần $28594$ lượt quét và sai số là $0.0032$. Trong các lần chạy này, sai số giảm gần như tỉ lệ với bước lưới. Đường tròn đi qua giữa các điểm lưới, nên giá trị biên bằng không bị đặt vào một chỗ sai, cách chỗ đúng tối đa một bước.

::: check chk:unfm-perron
1. Cho $\mathcal{F}$ là tập mọi hàm điều hòa dưới trên $\mathbb{D}$ không lớn hơn $5$. Hàm $\sup \mathcal{F}$ là gì?
2. Tập mọi hàm điều hòa dưới trên $W$ có phải là một họ Perron không? Bao trên của nó là gì?
3. Tìm $\omega_\Omega$ với $\Omega = \{ |z| < \rho \}$ và $D = \{ |z| \leq r \}$ trong $\mathbb{C}$, và giới hạn của nó khi $\rho \to \infty$.
:::

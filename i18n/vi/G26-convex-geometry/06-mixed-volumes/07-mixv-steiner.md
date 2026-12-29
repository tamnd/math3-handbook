---
title: "Công thức Steiner"
source: content/G26-convex-geometry/06-mixed-volumes/07-mixv-steiner.md
source_hash: "c5384565"
translator: agent
reviewed_by: ""
---

Trong @ex:mixv-cube, thể tích của vật thể song song của một hình lập phương là một đa thức theo $t$. Điều này đúng với mọi vật thể lồi, và các hệ số là những thể tích hỗn hợp có chứa các bản sao của hình cầu.

## Các tích phân quermass

::: theorem thm:mixv-steiner (Công thức Steiner) {lean="none: Mathlib không có công thức Steiner"}
Cho $K$ là một vật thể lồi trong $\mathbb{R}^n$. Với mọi $t \ge 0$,
$$ \operatorname{vol}(K + tB) = \sum_{j=0}^n \binom{n}{j} W_j(K) \, t^j , \qquad W_j(K) = V(K[n - j], B[j]) . $$ {#eq:mixv-steiner}
:::

::: proof
Đặt $s = 1$ và $L = B$ trong @eq:mixv-binomial, và viết $j$ cho số bản sao của $B$.
:::

::: definition def:mixv-quermassintegral (Các tích phân quermass và đa thức Steiner) {lean="none: Mathlib không có thể tích hỗn hợp"}
Số $W_j(K)$ trong @eq:mixv-steiner là **tích phân quermass** thứ $j$ của $K$, và đa thức ở vế phải là **đa thức Steiner** của $K$. Diện tích mặt của $K$ là $S(K) = nW_1(K) = nV(K, \dots, K, B)$.
:::

Ở đây $W_0(K) = \operatorname{vol}(K)$ và $W_n(K) = \operatorname{vol}(B) = \kappa_n$. Theo @eq:mixv-ball-measure, $W_{n-1}(K) = V(B, \dots, B, K) = \kappa_n w(K)/2$. Với hình lập phương đơn vị, @ex:mixv-cube cho $W_1 = 2$, $W_2 = \pi$ và $S(Q) = 6$, tổng diện tích của sáu mặt.

@fig:mixv-steiner cho thấy trường hợp phẳng với tam giác $T = \operatorname{conv}\{0, (2, 0), (0, 1)\}$. Các hình chữ nhật trên các cạnh có tổng diện tích $(3 + \sqrt{5}) t$, và các hình quạt tại các đỉnh lấp đầy một hình tròn bán kính $t$. Vậy đa thức Steiner của $T$ là $1 + (3 + \sqrt{5}) t + \pi t^2$. Chương trình vẽ hình kiểm tra điều này bằng cách đếm các điểm của một lưới mịn.

::: figure fig:mixv-steiner {fig=g26-mixv-steiner width=0.85}
Vật thể song song $T + tB$ của một tam giác. (a) Tam giác, một hình chữ nhật chiều cao $t$ trên mỗi cạnh và một hình quạt tại mỗi góc. (b) Ba hình quạt ghép thành hình tròn $tB$.
:::

Diện tích mặt được định nghĩa cho mọi vật thể lồi, kể cả vật thể không có điểm trong. Theo phần 3 của @thm:mixv-area-measure, $S(K) = S_K(S^{n-1})$. Với một đa diện lồi $P$ có điểm trong, @eq:mixv-polytope-measure cho $S(P) = \sum_{u \in U(P)} |F(P, u)|_{n-1}$, tổng diện tích của các mặt tối đa. Công thức Steiner cho $(\operatorname{vol}(K + sB) - \operatorname{vol}(K))/s \to nW_1(K)$ khi $s \downarrow 0$. Vậy $S(K)$ là dung lượng Minkowski $\mathcal{M}(K)$ của @def:brmk-content, và @prop:brmk-content cho bất đẳng thức đẳng chu $S(K) \ge n \kappa_n^{1/n} \operatorname{vol}(K)^{(n-1)/n}$ đối với các vật thể lồi. @thm:mixv-first với $L = B$ cũng cho bất đẳng thức này. Mục 8.2 cho thấy $S(K)$ đo biên của $K$.

::: proposition prop:mixv-flat (Vật thể dẹt) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $n \ge 2$, và cho $K$ là một vật thể lồi có số chiều $n - 1$ nằm trong một siêu phẳng trực giao với vectơ đơn vị $u$. Khi đó $S_K = |K|_{n-1} (\delta_u + \delta_{-u})$ và $S(K) = 2|K|_{n-1}$.
:::

::: proof
Theo phần 3 của @thm:mixv-rules và tính duy nhất trong @thm:mixv-area-measure, $S_K$ không đổi qua các phép tịnh tiến, nên cho $K \subseteq u^\perp$. Cho $P$ là một đa diện lồi trong $u^\perp$. Nếu $\dim P = n - 1$, thì $U(P) = \{u, -u\}$, $F(P, \pm u) = P$ và $v(P, \dots, P) = |P|_{n-1}$ theo phần 3 của @prop:mixv-alternating. Nếu $\dim P < n - 1$, thì $U(P)$ rỗng và $|P|_{n-1} = 0$. Trong cả hai trường hợp, @eq:mixv-polytope-measure cho $S_P = |P|_{n-1} (\delta_u + \delta_{-u})$. Theo @thm:cbod-polytopes, có các đa diện lồi $P_k \subseteq K$ với $P_k \to K$. Khi đó $S_{P_k} \to S_K$ theo nghĩa yếu nhờ phần 5 của @thm:mixv-area-measure, và $|P_k|_{n-1} \to |K|_{n-1}$ theo @prop:cbod-volume trong $u^\perp$.
:::

## Các thể tích nội tại

::: definition def:mixv-intrinsic-volume (Các thể tích nội tại) {lean="none: Mathlib không có thể tích nội tại"}
Với một vật thể lồi $K$ trong $\mathbb{R}^n$ và $j = 0, \dots, n$, **thể tích nội tại** thứ $j$ của $K$ là
$$ V_j(K) = \binom{n}{j} \frac{W_{n-j}(K)}{\kappa_{n-j}} . $$
:::

Khi đó công thức Steiner có dạng $\operatorname{vol}(K + tB) = \sum_{j=0}^n \kappa_{n-j} V_j(K) \, t^{n-j}$. Ta có $V_n(K) = \operatorname{vol}(K)$, $V_0(K) = 1$, và $V_{n-1}(K) = S(K)/2$ vì $\kappa_1 = 2$. Theo @eq:mixv-ball-measure,
$$ V_1(K) = \frac{n W_{n-1}(K)}{\kappa_{n-1}} = \frac{n \kappa_n}{2 \kappa_{n-1}} \, w(K) . $$ {#eq:mixv-first-intrinsic}

Cho $Q = [0, a_1] \times \dots \times [0, a_n]$ là một hộp. Chứng minh của @ex:mixv-cube với các cạnh $a_i$ thay cho $1$ cho $\operatorname{vol}(Q + tB) = \sum_J \kappa_{|J|} t^{|J|} \prod_{i \notin J} a_i$, tổng lấy trên mọi $J \subseteq \{1, \dots, n\}$. Vậy $V_j(Q)$ là hàm đối xứng sơ cấp $e_j(a_1, \dots, a_n)$, tổng các tích của $j$ cạnh khác nhau. Với hình chữ nhật $[0, 1] \times [0, 2]$, ta tìm được $V_0 = 1$, $V_1 = 3$ và $V_2 = 2$. Xem như một hộp dẹt $1 \times 2 \times 0$ trong không gian, nó có $e_1 = 3$, $e_2 = 2$ và $e_3 = 0$: cùng các số đó, và thêm một số $0$ ở cuối. Tên gọi "nội tại" nói rằng điều này luôn xảy ra.

::: proposition prop:mixv-intrinsic (Thể tích nội tại không phụ thuộc vào không gian) {lean="none: Mathlib không có thể tích nội tại"}
Cho $K$ là một vật thể lồi trong $\mathbb{R}^n$, và đồng nhất $\mathbb{R}^n$ với $\mathbb{R}^n \times \{0\} \subseteq \mathbb{R}^{n+1}$. Khi đó với $j \le n$, $V_j(K)$ như nhau trong $\mathbb{R}^n$ và trong $\mathbb{R}^{n+1}$, và $V_{n+1}(K) = 0$ trong $\mathbb{R}^{n+1}$. Do đó nếu $K$ nằm trong một không gian con afin $E$ có số chiều $k$, thì với $j \le k$, $V_j(K)$ là thể tích nội tại của $K$ trong $E$, $V_k(K) = |K|_k$, và $V_j(K) = 0$ với $j > k$.
:::

::: proof
Viết $B'$ cho hình cầu đơn vị của $\mathbb{R}^{n+1}$ và $W_i'$ cho các tích phân quermass trong $\mathbb{R}^{n+1}$. Một điểm $(x, s)$ nằm trong $K + tB'$ khi và chỉ khi $|s| \le t$ và $x \in K + \sqrt{t^2 - s^2} \, B$. Theo @thm:fub-tonelli và @eq:mixv-steiner,
$$ \operatorname{vol}_{n+1}(K + tB') = \int_{-t}^{t} \operatorname{vol}(K + \sqrt{t^2 - s^2} \, B) \, ds = \sum_{j=0}^n \binom{n}{j} W_j(K) \int_{-t}^{t} (t^2 - s^2)^{j/2} \, ds . $$
Cùng phép tính đó cho hình cầu $tB_{j+1}$ của $\mathbb{R}^{j+1}$, với $\operatorname{vol}(rB_j) = \kappa_j r^j$, cho $\int_{-t}^{t} (t^2 - s^2)^{j/2} \, ds = t^{j+1} \kappa_{j+1}/\kappa_j$. Vế trái bằng $\sum_{i=0}^{n+1} \binom{n+1}{i} W_i'(K) t^i$. Cả hai vế là đa thức theo $t > 0$, nên các hệ số của chúng bằng nhau: $W_0'(K) = 0$, và
$$ \binom{n+1}{j+1} \frac{W_{j+1}'(K)}{\kappa_{j+1}} = \binom{n}{j} \frac{W_j(K)}{\kappa_j} \qquad (0 \le j \le n) . $$
Với $m = n - j$, vế trái là $V_m(K)$ trong $\mathbb{R}^{n+1}$, và vế phải là $V_m(K)$ trong $\mathbb{R}^n$. Ngoài ra $V_{n+1}(K) = W_0'(K) = 0$.

Để chứng minh khẳng định cuối, ta thấy $V_j$ không đổi qua các ánh xạ $x \mapsto gx + y$ với $g \in O(n)$, theo phần 3 và phần 4 của @thm:mixv-rules và $gB = B$. Một ánh xạ như vậy mang $E$ lên $\mathbb{R}^k \times \{0\}$. Áp dụng phần đầu $n - k$ lần, và dùng $V_k = \operatorname{vol}_k$ trong $\mathbb{R}^k$.
:::

Một phép thử: đoạn thẳng $K = [0, (1, 0)]$ trong mặt phẳng có $w_K(u) = |u_1|$ và $w(K) = \frac{1}{2\pi} \int_0^{2\pi} |\cos \theta| \, d\theta = 2/\pi$. Khi đó @eq:mixv-first-intrinsic cho $V_1(K) = \frac{2\pi}{2 \cdot 2} \cdot \frac{2}{\pi} = 1$, độ dài của $K$, như @prop:mixv-intrinsic khẳng định.

::: example ex:mixv-tetrahedron (Bề rộng trung bình của một tứ diện đều)
Cho $P \subseteq \mathbb{R}^3$ là một tứ diện đều có cạnh $1$, viết dưới dạng $\{x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, 4\}$ với các vectơ đơn vị $a_i$. Với các đỉnh $(1, 1, 1)$, $(1, -1, -1)$, $(-1, 1, -1)$, $(-1, -1, 1)$, nhân với $1/(2\sqrt{2})$, các pháp tuyến ngoài bằng đối của các đỉnh chia cho $\sqrt{3}$, nên $\langle a_i, a_k \rangle = -1/3$ với $i \ne k$. Gọi $\theta = \arccos(1/3)$ là góc giữa hai mặt.

Gọi $p(x)$ là điểm của $P$ gần $x$ nhất (@prop:cvxh-nearest). Tiêu chuẩn ở đó nói rằng $x - p(x)$ nằm trong nón pháp tuyến $N(P, p(x))$. Ngược lại, nếu $y \in P$, $v \in N(P, y)$ và $0 < |v| \le t$, thì $p(y + v) = y$. Vậy $(P + tB) \setminus P$ là hợp rời nhau của các tập $y + v$ với $y \in P$, $v \in N(P, y)$ và $0 < |v| \le t$. Xếp các điểm $y$ theo tập tích cực $I(y)$ của chúng. Theo @lem:pltp-normal-cone, $N(P, y) = \operatorname{pos}\{a_i : i \in I(y)\}$, và theo phần 2 của @prop:pltp-faces, các điểm có $I(y) = I$ lập thành phần trong tương đối của một mặt.

- $|I(y)| = 1$: bốn mặt tối đa cho thể tích bằng $t$ lần tổng diện tích của các mặt tối đa.
- $|I(y)| = 2$: với một cạnh nằm trong các mặt tối đa $i$ và $k$, nón $\operatorname{pos}\{a_i, a_k\}$ là một góc phẳng trực giao với cạnh, có độ mở $\arccos(-1/3) = \pi - \theta$. Theo @thm:fub-tonelli và @prop:cvar-rotation, sáu cạnh cho $6 \cdot \frac{(\pi - \theta) t^2}{2}$.
- $|I(y)| = 3$: tại một đỉnh $y$, tập này là $N(P, y) \cap tB$ bỏ đi $0$, tức là $t$ lần một tập cố định. Các đỉnh cho $c \, t^3$.

Khi so sánh với @eq:mixv-steiner, ta được $3W_2(P) = 3(\pi - \theta)$. Vậy
$$ V_1(P) = \frac{3 W_2(P)}{\kappa_2} = \frac{3(\pi - \arccos(1/3))}{\pi} = 1.8245\ldots , $$
và theo @eq:mixv-first-intrinsic, bề rộng trung bình là $w(P) = V_1(P)/2 = 0.9123$. Chương trình `examples/G26/mixed` tính $w(P)$ từ @eq:cbod-mean-width bằng một công thức cầu phương trên mặt cầu, và nó tìm được cùng giá trị đến bốn chữ số.
:::

```go file=examples/G26/mixed/mixed.go region=meanwidth
// MeanWidth returns the mean width (1/(4 pi)) * integral of h(u) + h(-u)
// over the unit sphere, for the polytope with the given corners in space.
// The rule uses k layers of equal area in z = cos(theta) and 2k angles phi.
func MeanWidth(corners [][3]float64, k int) float64 {
    h := func(u [3]float64) float64 {
        m := math.Inf(-1)
        for _, c := range corners {
            m = math.Max(m, c[0]*u[0]+c[1]*u[1]+c[2]*u[2])
        }
        return m
    }
    sum := 0.0
    for i := 0; i < k; i++ {
        z := -1 + (float64(i)+0.5)*2/float64(k)
        r := math.Sqrt(1 - z*z)
        for j := 0; j < 2*k; j++ {
            phi := (float64(j) + 0.5) * math.Pi / float64(k)
            u := [3]float64{r * math.Cos(phi), r * math.Sin(phi), z}
            v := [3]float64{-u[0], -u[1], -u[2]}
            sum += h(u) + h(v)
        }
    }
    // Each point carries the area 4 pi / (2 k^2), and the mean divides by 4 pi.
    return sum / (2 * float64(k) * float64(k))
}
```

Với thể tích $1$, tứ diện đều có $V_1 = 3.7214$, hình lập phương có $V_1 = 3$, và hình cầu có $V_1 = 4r = 2.4814$ với $r = (3/(4\pi))^{1/3}$. Bất đẳng thức Urysohn trong Mục 8.5 nói rằng trong mọi vật thể lồi có cùng một thể tích cho trước, hình cầu có bề rộng trung bình nhỏ nhất.

::: check chk:mixv-steiner

1. Tìm đa thức Steiner của hình chữ nhật $[0, a] \times [0, b]$, và đọc ra $W_1$ và $V_1$.
2. Tìm $V_0, \dots, V_3$ của hình vuông $[0, 1]^2 \times \{0\}$ trong $\mathbb{R}^3$.
3. Dùng $\operatorname{vol}(rB + tB) = \kappa_3 (r + t)^3$ để tìm $V_1$ và $V_2$ của một hình cầu bán kính $r$ trong $\mathbb{R}^3$.
:::

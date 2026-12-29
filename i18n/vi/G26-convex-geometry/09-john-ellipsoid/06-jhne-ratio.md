---
title: "Tỉ số thể tích"
source: content/G26-convex-geometry/09-john-ellipsoid/06-jhne-ratio.md
source_hash: "8cbd447e"
translator: agent
reviewed_by: ""
---

## Tỉ số

::: definition def:jhne-volume-ratio (Tỉ số thể tích) {lean="none: Mathlib không có ellipsoid John"}
**Tỉ số thể tích** của một vật thể lồi $K$ có điểm trong là $\operatorname{vr}(K) = \operatorname{vol}(K) / \operatorname{vol}(\mathcal{E}_K)$.
:::

Nhiều tài liệu lấy căn bậc $n$ của số này, ví dụ [@ball1991]. Trong sách này tỉ số thể tích không có căn. Với một ánh xạ afin khả nghịch $T$, theo @eq:jhne-affine và @thm:det-volume, cả hai thể tích được nhân với $|\det T|$, nên $\operatorname{vr}(TK) = \operatorname{vr}(K)$. Vậy để chặn $\operatorname{vr}(K)$, ta có thể giả thiết $\mathcal{E}_K = B$. Khi đó $\operatorname{vr}(K) = \operatorname{vol}(K) / \kappa_n$, và @thm:jhne-john cho các điểm tiếp xúc $u_i$ và các trọng số $c_i$. Theo @lem:jhne-contact, $h_K(u_i) = 1$, nên $K$ nằm trong tập các $x$ với $\langle x, u_i \rangle \le 1$ với mọi $i$.

## Vật thể đối xứng

::: theorem thm:jhne-ball-symmetric (Hình lập phương có tỉ số lớn nhất) {lean="none: Mathlib không có ellipsoid John"}
Cho $K = -K$ là một vật thể lồi với $\mathcal{E}_K = B$. Khi đó $\operatorname{vol}(K) \le 2^n$. Vậy $\operatorname{vr}(K) \le 2^n / \kappa_n$ với mọi vật thể lồi đối xứng $K$, và dấu bằng xảy ra với hình lập phương.
:::

::: proof
Vì $K = -K$ và $B = -B$, mỗi $-u_i$ cũng là một điểm tiếp xúc, nên $K$ nằm trong tập các $x$ với $|\langle x, u_i \rangle| \le 1$ với mọi $i$. Gọi $f_i$ là hàm chỉ thị của $[-1, 1]$. Khi đó $\mathbf{1}_K(x) \le \prod_i f_i(\langle x, u_i \rangle)^{c_i}$, và @thm:jhne-brascamp-lieb cùng $\sum_i c_i = n$ cho
$$ \operatorname{vol}(K) \le \prod_i \Big( \int f_i \Big)^{c_i} = 2^{\sum_i c_i} = 2^n . $$
Hình lập phương $[-1, 1]^n$ có ellipsoid John là $B$ (Mục 9.3) và có thể tích $2^n$.
:::

## Mọi vật thể

Cận cho mọi vật thể đến từ một phép nâng lên $\mathbb{R}^{n+1}$, theo [@ball1991]. @fig:jhne-lift cho thấy ý tưởng này cho một tam giác.

::: theorem thm:jhne-ball-general (Đơn hình có tỉ số lớn nhất) {lean="none: Mathlib không có ellipsoid John"}
Cho $K$ là một vật thể lồi với $\mathcal{E}_K = B$. Khi đó
$$ \operatorname{vol}(K) \le \frac{n^{n/2} (n + 1)^{(n+1)/2}}{n!} , $$ {#eq:jhne-simplex-volume}
và vế phải là thể tích của đơn hình đều $P$ với $\mathcal{E}_P = B$. Vậy trong mọi vật thể lồi trong $\mathbb{R}^n$, đơn hình đều có tỉ số thể tích lớn nhất.
:::

::: proof
Trong $\mathbb{R}^{n+1} = \mathbb{R}^n \times \mathbb{R}$, đặt
$$ v_i = \sqrt{\frac{n}{n+1}} \Big( -u_i, \frac{1}{\sqrt{n}} \Big) , \qquad d_i = \frac{n + 1}{n} c_i . $$
Khi đó $|v_i|^2 = \frac{n}{n+1} (1 + \frac{1}{n}) = 1$. Dùng $\sum_i c_i u_i u_i^T = I$, $\sum_i c_i u_i = 0$ và $\sum_i c_i = n$, ta được
$$ \sum_i d_i v_i v_i^T = \sum_i c_i \begin{pmatrix} u_i u_i^T & -u_i / \sqrt{n} \\ -u_i^T / \sqrt{n} & 1/n \end{pmatrix} = I , \qquad \sum_i d_i v_i = \big( 0, \sqrt{n + 1} \big) . $$
Đặt $f(t) = e^{-t}$ với $t \ge 0$ và $f(t) = 0$ với $t < 0$, khi đó $\int f = 1$. Với $y = (x, r)$, ta có $\langle y, v_i \rangle = \sqrt{n/(n+1)} \, (r/\sqrt{n} - \langle x, u_i \rangle)$. Nếu $r \ge 0$ và $x \in (r/\sqrt{n}) K$, thì $\langle x, u_i \rangle \le r/\sqrt{n}$ với mọi $i$, và
$$ \prod_i f(\langle y, v_i \rangle)^{d_i} = e^{-\langle y, \sum_i d_i v_i \rangle} = e^{-\sqrt{n+1} \, r} . $$
Vậy @thm:jhne-brascamp-lieb trong $\mathbb{R}^{n+1}$ và @thm:fub-tonelli cho
$$ 1 \ge \int_0^\infty e^{-\sqrt{n+1} \, r} \operatorname{vol}\Big( \frac{r}{\sqrt{n}} K \Big) dr = \frac{\operatorname{vol}(K)}{n^{n/2}} \int_0^\infty r^n e^{-\sqrt{n+1} \, r} \, dr = \frac{\operatorname{vol}(K) \, n!}{n^{n/2} (n+1)^{(n+1)/2}} , $$
vì $\int_0^\infty r^n e^{-ar} dr = n!/a^{n+1}$ theo phép tích phân từng phần. Đây là @eq:jhne-simplex-volume.

Bây giờ cho $u_0, \dots, u_n$ là các đỉnh của một đơn hình đều mà mọi đỉnh nằm trên mặt cầu đơn vị, khi đó $\langle u_i, u_j \rangle = -1/n$ với $i \ne j$. Theo Mục 9.3, $P = \{ x : \langle x, u_j \rangle \le 1 \}$ có $\mathcal{E}_P = B$ và có các đỉnh $w_j = -n u_j$. Ma trận Gram của $w_1 - w_0, \dots, w_n - w_0$ có các phần tử $n^2 (\langle u_i, u_j \rangle + 2/n + 1)$, tức là ma trận này bằng $n(n+1)(I + J)$, với $J$ là ma trận gồm toàn số $1$. Vì $\det(I + J) = n + 1$, ma trận $A$ có các cột này thỏa $(\det A)^2 = (n(n+1))^n (n+1)$ theo @thm:det-product. Ta có $P = w_0 + A(\Delta)$ với đơn hình $\Delta = \{ t : t_j \ge 0, \ \sum_j t_j \le 1 \}$, và đơn hình này có thể tích $1/n!$ theo @thm:fub-tonelli và quy nạp theo $n$. Vậy @thm:det-volume cho $\operatorname{vol}(P) = |\det A| / n!$, và đây là vế phải của @eq:jhne-simplex-volume.
:::

::: figure fig:jhne-lift {fig=g26-jhne-lift width=0.8}
Phép nâng với $n = 2$. Ba điểm tiếp xúc $u_i$ của một tam giác đều $K$ trở thành các vectơ đơn vị $v_i$ trong không gian. Các thiết diện của hình nón $\{ (x, r) : x \in (r/\sqrt{2}) K \}$ là các bản sao co giãn của $K$, và trọng số $e^{-\sqrt{3} r}$ giảm khi độ cao $r$ tăng.
:::

Chương trình sau tính hai cận của tỉ số thể tích.

```go file=examples/G26/john/john.go region=ratios
// Ball returns the volume kappa_n of the unit ball of R^n.
func Ball(n int) float64 {
    return math.Pow(math.Pi, float64(n)/2) / math.Gamma(float64(n)/2+1)
}

// Ratios returns the volume ratios of the cube, 2^n / kappa_n, and of the
// regular simplex, n^{n/2} (n + 1)^{(n + 1)/2} / (n! kappa_n).
func Ratios(n int) (cube, simplex float64) {
    f := float64(n)
    cube = math.Pow(2, f) / Ball(n)
    vol := math.Pow(f, f/2) * math.Pow(f+1, (f+1)/2) / math.Gamma(f+1)
    simplex = vol / Ball(n)
    return cube, simplex
}
```

| $n$ | hình lập phương $2^n / \kappa_n$ | đơn hình đều |
|---|---|---|
| 2 | $4/\pi \approx 1.2732$ | $3\sqrt{3}/\pi \approx 1.6540$ |
| 3 | $6/\pi \approx 1.9099$ | $6\sqrt{3}/\pi \approx 3.3080$ |
| 4 | $32/\pi^2 \approx 3.2423$ | $\approx 7.5520$ |

## Diện tích mặt

Gọi $S(K) = n V(K[n-1], B)$ là diện tích mặt của $K$ (@def:mixv-quermassintegral). Thương $S(K)^n / \operatorname{vol}(K)^{n-1}$ không đổi khi co giãn. Bất đẳng thức đẳng chu của Chương 8 nói rằng các hình cầu làm thương này nhỏ nhất. Không có vật thể nào làm nó lớn nhất, vì các hình hộp dẹt làm nó lớn tùy ý. Theo kết quả tiếp theo, ta luôn có thể làm thương này nhỏ bằng cách thay vật thể bằng một ảnh afin thích hợp của nó.

::: corollary cor:jhne-reverse (Bất đẳng thức đẳng chu ngược) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $K$ là một vật thể lồi với $\mathcal{E}_K = B$. Khi đó $S(K) \le n \operatorname{vol}(K)$, và do đó
$$ \frac{S(K)^n}{\operatorname{vol}(K)^{n-1}} \le n^n \operatorname{vol}(K) \le n^n \frac{n^{n/2} (n+1)^{(n+1)/2}}{n!} , $$
với $n^n 2^n$ ở cuối nếu $K = -K$. Mọi bất đẳng thức này trở thành đẳng thức với đơn hình đều $P$ có $\mathcal{E}_P = B$ và, nếu $K = -K$, với hình lập phương $[-1, 1]^n$. Mỗi vật thể lồi có một ảnh afin $TK$ với $\mathcal{E}_{TK} = B$, nên các cận này đúng cho $TK$.
:::

Cận cho $S(TK)^n / \operatorname{vol}(TK)^{n-1}$ trong @cor:jhne-reverse là **bất đẳng thức đẳng chu ngược**.

::: proof
Vì $B \subseteq K$, phần 1 và phần 6 của @thm:mixv-rules cho $V(K[n-1], B) \le V(K[n-1], K)$, và $V(K[n-1], K) = \operatorname{vol}(K)$ theo phần 2 và phần 3 của @prop:mixv-alternating. Nâng $S(K) \le n \operatorname{vol}(K)$ lên lũy thừa $n$, chia cho $\operatorname{vol}(K)^{n-1}$, rồi dùng @thm:jhne-ball-general hoặc @thm:jhne-ball-symmetric.

Xét trường hợp dấu bằng. Cho $Q$ là một đa diện lồi với $\mathcal{E}_Q = B$ mà mọi mặt tối đa đều chạm $B$, tức là $h_Q(u) = 1$ với mỗi pháp tuyến đơn vị hướng ra ngoài $u$ của một mặt tối đa. Hình lập phương và $P$ là các đa diện lồi như vậy. Gọi $Q_0$ là bao lồi của các pháp tuyến này. Khi đó $Q_0 \subseteq B$ và $h_{Q_0}(u) = 1$ với mỗi pháp tuyến $u$. Theo @lem:mixv-first-variation và @prop:mixv-cone-formula, cả $nV(Q[n-1], Q_0)$ và $n \operatorname{vol}(Q)$ đều bằng tổng diện tích của các mặt tối đa. Vậy phần 6 của @thm:mixv-rules cho $S(Q) \ge nV(Q[n-1], Q_0) = n \operatorname{vol}(Q)$.
:::

Với hình vuông $[-1, 1]^2$, thương này là $8^2/4 = 16 = 2^2 \cdot 2^2$, và với tam giác đều có cạnh $2\sqrt{3}$, nó là $(6\sqrt{3})^2 / (3\sqrt{3}) = 12\sqrt{3} = 4 \cdot 3\sqrt{3}$.

::: check chk:jhne-ratio

1. Tính tỉ số thể tích của hình tròn và của hình chữ nhật $[0, 2] \times [0, 1]$.
2. Kiểm tra @eq:jhne-simplex-volume với $n = 1$.
3. Vì sao $\sum_i d_i = n + 1$ trong chứng minh của @thm:jhne-ball-general?
:::

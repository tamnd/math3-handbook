---
title: "Tính một phép nâng"
source: content/G12-lie-groups/04-lie-correspondence/09-lcor-computing.md
source_hash: "3947f498"
translator: agent
reviewed_by: ""
---

Máy tính chỉ biết giá trị của một đường tại hữu hạn điểm. Ta nâng nó từng bước, và mỗi bước phải đủ nhỏ. Gói chương trình là `examples/G12/lifting`.

## Phép nâng của một đường gồm các phép quay

Một phép quay một góc nhỏ hơn $180°$ có $\operatorname{tr} A > -1$. Trên tập mở $U$ gồm các phép quay này, cho $\sigma(A) = (a, b, c, d)$ là quaternion đơn vị của @eq:lgp-section, với
$$ a = \tfrac12\sqrt{1 + \operatorname{tr} A} , \qquad (b, c, d) = \frac{1}{4a}(A_{32} - A_{23}, \; A_{13} - A_{31}, \; A_{21} - A_{12}) . $$ {#eq:lcor-section}
Trong hai quaternion nằm trên $A$, nó là quaternion có phần thực dương.

::: algorithm alg:lcor-lift (Phép nâng của một đường gồm các phép quay)
Đầu vào: các phép quay $A_0 = I, A_1, \dots, A_m$ sao cho mỗi $A_{k-1}^TA_k$ có vết lớn hơn $-1$. Đầu ra: các quaternion đơn vị $q_0, \dots, q_m$ với $\rho(q_k) = A_k$.

1. Đặt $q_0 = 1$.
2. Với $k = 1, \dots, m$, tính $s = \sigma(A_{k-1}^TA_k)$ và đặt $q_k = q_{k-1}s$.
3. Trả về $q_0, \dots, q_m$.
:::

::: proposition prop:lcor-lift-correct (Thuật toán cho phép nâng) {lean="none: phát biểu dùng ánh xạ phủ từ SU(2) lên SO(3), mà thư viện này chưa định nghĩa"}
Cho $A \colon [0, 1] \to SO(3)$ là một đường liên tục với $A(0) = I$, và cho $\tilde A$ là phép nâng của nó lên $SU(2)$ từ $1$. Cho $0 = t_0 < \dots < t_m = 1$ sao cho $\operatorname{tr}(A(t_{k-1})^TA(t)) > -1$ với $t_{k-1} \le t \le t_k$ và với mỗi $k$. Khi đó @alg:lcor-lift với $A_k = A(t_k)$ cho $q_k = \tilde A(t_k)$. Với mỗi đường đều có một phép chia như vậy.
:::

::: proof
Giả sử $q_{k-1} = \tilde A(t_{k-1})$. Trên $[t_{k-1}, t_k]$, đường $q_{k-1}\sigma(A(t_{k-1})^TA(t))$ liên tục, nó bắt đầu tại $q_{k-1}$, và $\rho$ biến nó thành $A(t_{k-1})A(t_{k-1})^TA(t) = A(t)$. Vậy nó là $\tilde A$ ở đó, vì các phép nâng là duy nhất (@prop:covr-unique-lift). Hàm $(s, t) \mapsto \operatorname{tr}(A(s)^TA(t))$ liên tục đều và bằng $3$ với $s = t$. Vậy mọi bước đủ nhỏ đều được phép.
:::

```go file=examples/G12/lifting/lifting.go region=lift
// Section returns the unit quaternion with positive real part over a rotation by less than 180 degrees.
func Section(m Mat3) (Quat, error) {
    t := 1 + m[0][0] + m[1][1] + m[2][2]
    if t < 1e-12 {
        return Quat{}, errStep
    }
    a := math.Sqrt(t) / 2
    return Quat{a, (m[2][1] - m[1][2]) / (4 * a), (m[0][2] - m[2][0]) / (4 * a), (m[1][0] - m[0][1]) / (4 * a)}, nil
}

// Lift returns the lift of a path of rotations that starts at the identity.
func Lift(path []Mat3) ([]Quat, error) {
    q := []Quat{{1, 0, 0, 0}}
    for k := 1; k < len(path); k++ {
        s, err := Section(TransposeMul(path[k-1], path[k]))
        if err != nil {
            return nil, err
        }
        q = append(q, QuatMul(q[k-1], s))
    }
    return q, nil
}
```

::: example ex:lcor-lift-turns (Một vòng và hai vòng)
Lấy các phép xoay quanh trục $\mathbf{e}_3$ theo từng bước $30°$. Mỗi bước cho $s = \cos 15° + \sin 15° \, k \approx 0.9659 + 0.2588k$. Từ $0°$ đến $360°$ có $12$ bước, và $q_{12} = s^{12} = \cos 180° + \sin 180° \, k = -1$. Vậy phép nâng là một đường từ $1$ đến $-1$. Từ $0°$ đến $720°$ có $24$ bước, và $q_{24} = 1$: phép nâng đóng.
:::

::: pitfall pit:lcor-coarse (Các bước quá dài)
Thuật toán không thể nhận ra một bước quá dài. Lấy một vòng trong hai bước $180°$: khi đó $\operatorname{tr} = -1$ và $\sigma$ không xác định. Lấy một phép xoay $450°$ trong một bước: thuật toán thấy một phép xoay $90°$ và cho $\cos 45° + \sin 45° \, k$. Phép nâng kết thúc tại $\cos 225° + \sin 225° \, k$, tức là phần tử đối của kết quả ấy.
:::

## Số vòng quấn trong $SL(2, \mathbb{R})$

Cho $g = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in SL(2, \mathbb{R})$ và cho $g = R(\theta)P$ với $P$ đối xứng và xác định dương. Với $P = \begin{pmatrix} x & y \\ y & z \end{pmatrix}$, một phép nhân cho
$$ a + d = (x + z)\cos\theta , \qquad c - b = (x + z)\sin\theta . $$ {#eq:lcor-polar-angle}
Vì $x + z > 0$, góc $\theta$ của nhân tử cực là góc của vectơ $(a + d, c - b)$, vốn không bao giờ bằng $0$. Khi đó một đường đóng $\gamma$ trong $SL(2, \mathbb{R})$ cho một đường đóng trong mặt phẳng bỏ đi gốc. Cho $w(\gamma)$ là [[winding-number|số vòng quấn]] của đường này quanh gốc.

Theo @thm:gsub-polar và @cor:gsub-components, $[\gamma] \mapsto w(\gamma)$ là đẳng cấu $\pi_1(SL(2, \mathbb{R})) \cong \mathbb{Z}$ đưa đường gồm các phép xoay từ $0$ đến $2\pi$ đến $1$. Vậy hai đường đóng tại $I$ có thể biến dạng thành nhau trong $SL(2, \mathbb{R})$ đúng khi chúng có cùng số vòng quấn. Theo @prop:lcor-pi1-abelian
$$ w(t \mapsto \gamma(t)\delta(t)) = w(\gamma) + w(\delta) . $$ {#eq:lcor-winding-sum}

::: algorithm alg:lcor-winding (Số vòng quấn của một đường đóng)
Đầu vào: các ma trận $g_0, g_1, \dots, g_m = g_0$ trong $SL(2, \mathbb{R})$, sao cho góc $\theta$ thay đổi ít hơn $\pi$ từ mỗi ma trận đến ma trận tiếp theo. Đầu ra: số vòng quấn.

1. Với mỗi $k$, tính $z_k = (a + d) + i(c - b)$ từ các phần tử của $g_k$.
2. Cho $\delta_k$ là argument của $z_k\bar z_{k-1}$ trong $(-\pi, \pi)$.
3. Trả về $(\delta_1 + \dots + \delta_m)/(2\pi)$.
:::

```go file=examples/G12/lifting/lifting.go region=winding
// Winding returns the winding number of a closed path in SL(2, R).
func Winding(path []Mat2) (int, error) {
    sum, prev := 0.0, complex(0, 0)
    for k, g := range path {
        z := complex(g.A+g.D, g.C-g.B)
        if k > 0 {
            sum += cmplx.Phase(z * cmplx.Conj(prev))
        }
        prev = z
    }
    w := sum / (2 * math.Pi)
    if math.Abs(w-math.Round(w)) > 1e-6 {
        return 0, errors.New("lifting: the path is not closed")
    }
    return int(math.Round(w)), nil
}
```

::: example ex:lcor-winding (Một đường với hai nhân tử)
Cho $D = \operatorname{diag}(3, \frac13)$ và $\gamma(t) = R(4\pi t) \, D R(-2\pi t)D^{-1}$ với $0 \le t \le 1$. Nhân tử thứ hai có thể biến dạng thành $R(-2\pi t)$, nếu ta di chuyển $D$ đến $I$ qua $\operatorname{diag}(s, 1/s)$. Vậy @eq:lcor-winding-sum cho $w(\gamma) = 2 - 1 = 1$. @fig:lcor-winding cho thấy đường này. Thuật toán với $24$ bước cũng cho $1$.
:::

::: figure fig:lcor-winding {fig=g12-lcor-winding width=1.0}
(a) Các điểm $\frac12(a + d, c - b)$ ứng với đường đóng của @ex:lcor-winding. Chúng ở ngoài đĩa đơn vị mở, vì $(a + d)^2 + (c - b)^2 = (a - d)^2 + (b + c)^2 + 4$. (b) Góc $\theta$ dọc theo đường, được nâng lên $\mathbb{R}$. Nó đi từ $0$ đến $2\pi$, nên số vòng quấn là $1$, mặc dù ban đầu góc giảm.
:::

::: check chk:lcor-computing
1. Một đường gồm các phép quay đi từ $0°$ đến $1080°$ quanh một trục. Phép nâng của nó kết thúc ở đâu?
2. Tìm góc $\theta$ của nhân tử cực của $\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$.
3. Cho $\gamma$ là một đường đóng trong $SL(2, \mathbb{R})$ gồm các ma trận đối xứng xác định dương. Số vòng quấn của nó là bao nhiêu?
:::

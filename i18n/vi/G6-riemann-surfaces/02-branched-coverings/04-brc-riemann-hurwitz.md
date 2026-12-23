---
title: Công thức Riemann-Hurwitz
source: content/G6-riemann-surfaces/02-branched-coverings/04-brc-riemann-hurwitz.md
source_hash: "0a299b72"
translator: agent
reviewed_by: ""
---

Một ánh xạ phủ có $n$ lá nhân đặc trưng Euler lên $n$ lần (@prop:cell-covering-euler). Một phủ rẽ nhánh cũng làm như vậy, chỉ khác là mỗi điểm phân nhánh $p$ bớt đi $e_p - 1$ điểm khỏi một thớ. Mục này biến phép đếm đó thành một công thức cho giống.

## Công thức

::: theorem thm:brc-riemann-hurwitz (Riemann-Hurwitz) {lean="none: Mathlib không có giống hay đặc trưng Euler của một mặt, cũng không có bậc của một ánh xạ chỉnh hình"}
Cho $f \colon X \to Y$ là một phủ rẽ nhánh bậc $n$, trong đó $X$ có giống $g$ và $Y$ có giống $h$. Khi đó **công thức Riemann-Hurwitz**
$$ 2g - 2 = n (2h - 2) + \sum_{p \in X} (e_p - 1) $$ {#eq:brc-riemann-hurwitz}
đúng. Tổng là hữu hạn, vì chỉ các điểm phân nhánh mới đóng góp.
:::

::: proof
Chứng minh có ba bước.

1. Tam giác phân $Y$ sao cho các điểm rẽ nhánh là đỉnh và mỗi tam giác đều nhỏ.
2. Nâng mỗi tam giác lên thành $n$ tam giác của $X$.
3. Đếm các ô của $X$.

Cho $B$ là tập rẽ nhánh. Với mỗi $b \in B$, chọn một đĩa $D_b$ như trong @eq:brc-over-disc, sao cho các đĩa đôi một rời nhau.

*Một phép tam giác phân của $Y$.* Theo @prop:rsurf-orientable, $Y$ là một mặt trơn compact, nên nó có một phép tam giác phân hữu hạn theo @thm:pou-triangulation. Nếu $b \in B$ nằm trong một tam giác, ta nối nó với ba đỉnh, việc này cắt tam giác thành ba. Nếu $b$ nằm trong một cạnh, ta nối nó với các đỉnh đối diện của hai tam giác có chung cạnh đó. Sau các bước này, mỗi điểm của $B$ là một đỉnh. Phép chia trọng tâm không làm mất các đỉnh, và nó làm các đơn hình nhỏ đi (@lem:exc-diameter). Xét số Lebesgue của phủ mở của $Y$ bởi $Y \setminus B$ và các đĩa $D_b$ (@thm:cpt-lebesgue-number). Sau đủ nhiều lần chia, mỗi tam giác đóng nằm trong một trong các tập này. Một tam giác đóng chỉ gặp $B$ tại các đỉnh của nó. Vậy một tam giác đóng có một đỉnh $b \in B$ nằm trong $D_b$, còn các tam giác khác nằm trong $Y \setminus B$.

*Nâng các đơn hình.* Cho $T$ là một tam giác đóng hoặc một cạnh đóng không có đỉnh nào trong $B$. Nó đơn liên và nằm trong $Y \setminus B$. Vậy theo @prop:brc-covering-off-branch và @cor:covr-simply-connected-lift, phép nhúng của $T$ có $n$ phép nâng lên $X$, mỗi phép nâng đi qua một điểm phía trên một điểm của $T$. Một phép nâng liên tục và đơn ánh trên tập compact $T$, nên nó là một đồng phôi lên ảnh của nó. Bây giờ cho $T$ có đỉnh $b \in B$. Tập $T \setminus \{ b \}$ đơn liên, và nó nằm trong $D_b \setminus \{ b \}$. Theo @eq:brc-over-disc, $f^{-1}(D_b \setminus \{ b \})$ là hợp của các đĩa thủng $U_i \setminus \{ p_i \}$, trên đó $f$ là phép phủ $z_i \mapsto z_i^{k_i}$. Vậy $T \setminus \{ b \}$ có $k_i$ phép nâng vào $U_i$, và tổng cộng có $n$ phép nâng. Mỗi phép nâng mở rộng liên tục lên $T$ bởi $b \mapsto p_i$, vì $|z_i| = |w|^{1/k_i}$ dần tới $0$ cùng với $w$. Một lần nữa, mỗi phép nâng là đơn ánh (@fig:brc-lifted-triangulation).

*Đếm.* Các đỉnh, các cạnh mở và các tam giác mở được nâng lên là các ô của một cấu trúc CW hữu hạn trên $X$. Các tam giác đóng được nâng lên là các ô $2$ chiều đóng của cấu trúc này. Cho $Y$ có $V$ đỉnh, $E$ cạnh và $F$ tam giác. Mỗi cạnh mở và mỗi tam giác mở có $n$ phép nâng. Một đỉnh ở ngoài $B$ có $n$ điểm phía trên nó, còn $b \in B$ có
$$ |f^{-1}(b)| = n - \sum_{p \in f^{-1}(b)} (e_p - 1) . $$
Do đó $\chi(X) = n V - n E + n F - \sum_{p} (e_p - 1) = n \chi(Y) - \sum_p (e_p - 1)$, theo @thm:cell-euler-invariance. Với $\chi = 2 - 2g$ từ @eq:rsurf-euler-genus, đây chính là @eq:brc-riemann-hurwitz.
:::

::: figure fig:brc-lifted-triangulation {fig=g6-brc-lifted-triangulation width=0.8}
Bên phải là các tam giác của $Y$ quanh một điểm rẽ nhánh $b$, vẽ thành một hình lục giác gồm sáu tam giác. Bên trái là phép nâng của chúng qua một ánh xạ với $e_p = 2$ phía trên $b$: mười hai tam giác quanh $p$, vì mỗi tam giác có hai phép nâng, còn đỉnh $b$ có một.
:::

Theo phần 1 của @prop:brc-monodromy-product, đóng góp của một điểm rẽ nhánh $b$ bằng $n$ trừ đi số chu trình của đơn đạo địa phương của nó. Gói Go `monodromy` làm đúng việc này.

::: algorithm alg:brc-genus (Giống từ đơn đạo)
Đầu vào: bậc $n$, giống $h$ của $Y$, và các đơn đạo địa phương $\sigma_b \in S_n$ với $b \in B$ của một phủ rẽ nhánh, sao cho $X$ liên thông.

1. Với mỗi $b$, đếm số chu trình $c(\sigma_b)$ của $\sigma_b$, kể cả các điểm bất động.
2. Đặt $R = \sum_b (n - c(\sigma_b))$.
3. Nếu $R$ lẻ, dừng lại: dữ liệu này không phải của một phủ rẽ nhánh. Nếu không, trả về $g = 1 + n (h - 1) + R/2$.
:::

::: lean alg:brc-genus
:::

Thuật toán không kiểm tra tính liên thông. Với $h = 0$, các $\sigma_b$ phải sinh ra một nhóm bắc cầu: danh sách $(1 \, 2)$, $(1 \, 2)$ trong $S_3$ cho $g = -1$.

```go file=examples/G6/monodromy/genus.go region=genus
// Genus returns the genus g of a branched covering of degree n of a surface
// of genus h with the local monodromies sigmas, by the Riemann-Hurwitz
// formula 2g - 2 = n(2h - 2) + R with R = sum of n - cycles(sigma).
func Genus(n, h int, sigmas [][]int) (int, error) {
    if n < 1 || h < 0 {
        return 0, fmt.Errorf("monodromy: degree %d and genus %d", n, h)
    }
    R := 0
    for _, s := range sigmas {
        if len(s) != n {
            return 0, fmt.Errorf("monodromy: %v is not in S_%d", s, n)
        }
        c, err := Cycles(s)
        if err != nil {
            return 0, err
        }
        R += n - c
    }
    if R%2 != 0 {
        return 0, fmt.Errorf("monodromy: R = %d is odd", R)
    }
    return 1 + n*(h-1) + R/2, nil
}
```

Với hình xuyến và $\wp$, @prop:brc-wp-degree cho $n = 2$, $h = 0$ và bốn điểm với $e = 2$. Công thức nói rằng $2g - 2 = 2(-2) + 4 = 0$, nên $g = 1$, đúng như mong đợi. Với $z \mapsto z^n$, nó nói rằng $-2 = n(-2) + 2(n - 1)$. Vì tổng trong @eq:brc-riemann-hurwitz không âm, công thức cho $g \ge h$ với mọi phủ rẽ nhánh.

## Mặt siêu eliptic

::: definition def:brc-hyperelliptic (Mặt siêu eliptic) {lean="none: định nghĩa dùng giống của một mặt compact, mà Mathlib không có"}
Một mặt Riemann compact giống $g \ge 2$ là một **mặt Riemann siêu eliptic** nếu nó có một phủ rẽ nhánh bậc $2$ lên $\mathbb{P}^1$.
:::

Cho $h \in \mathbb{C}[x]$ có bậc $N \ge 1$ và $N$ nghiệm phân biệt, và cho $m = \lceil N/2 \rceil$. Cho $X$ là đường cong afin $y^2 = h(x)$, dán với đường cong afin $v^2 = k(u)$, trong đó $k(u) = u^{2m} h(1/u)$, dọc theo $x \ne 0$, $u \ne 0$, bởi $u = 1/x$ và $v = y/x^m$. Đây là cách dựng của @eq:rsurf-second-chart cho $x^5 - 1$.

::: proposition prop:brc-hyperelliptic-genus (Giống của $y^2 = h(x)$) {lean="none: chứng minh cần công thức Riemann-Hurwitz và các bản đồ của đường cong y² = h(x), và Mathlib không có cả hai"}
Mặt $X$ compact, hàm $x$ là một phủ rẽ nhánh $X \to \mathbb{P}^1$ bậc $2$ với $2m$ điểm rẽ nhánh, và $X$ có giống $m - 1$. Vậy với $N = 2g + 1$ hoặc $N = 2g + 2$ và $g \ge 2$, $X$ là mặt siêu eliptic giống $g$.
:::

::: proof
Đa thức $k$ có các nghiệm $1/a$ ứng với các nghiệm $a \ne 0$ của $h$, và thêm nghiệm đơn $0$ khi $N$ lẻ. Vậy $k$ có các nghiệm phân biệt, đường cong afin thứ hai trơn, và $X$ compact như trong Mục 1.7. Nó liên thông, vì cả hai đường cong afin đều liên thông theo @prop:rsurf-hyperelliptic-chart và chúng chồng lên nhau. Phía trên $x_0 \in \mathbb{C}$ có hai điểm nếu $h(x_0) \ne 0$. Phía trên mỗi nghiệm của $h$ có một điểm với $e = 2$, theo phép tính của Mục 2.1. Nếu $N$ chẵn, $k(0)$ là hệ số cao nhất của $h$, nên $u = 0$ cho hai điểm $v = \pm \sqrt{k(0)}$ và không có phân nhánh. Nếu $N$ lẻ, $u = 0$ là một nghiệm đơn của $k$, nên có một điểm phía trên $\infty$, với $e = 2$. Trong cả hai trường hợp, có $2m$ điểm phân nhánh với $e = 2$. Khi đó @eq:brc-riemann-hurwitz cho $2g - 2 = 2(-2) + 2m$, nên $g = m - 1$.
:::

Mặt của $y^2 = x^5 - 1$ có giống $2$. Các trường hợp $N = 3$ và $N = 4$ cho giống $1$; đường bậc ba $y^2 = 4x^3 - g_2 x - g_3$ của @thm:ell-differential-equation là một trong số đó. @fig:brc-hyperelliptic-cuts dựng cùng mặt đó từ hai mặt cầu bị cắt. Mỗi mặt siêu eliptic là mặt của một phương trình như vậy, nhưng chứng minh cần dạng đại số của định lý tồn tại ở Mục 2.6, mà Chương 8 sẽ chứng minh.

::: figure fig:brc-hyperelliptic-cuts {fig=g6-brc-hyperelliptic-cuts width=0.85}
Hai bản sao của $\mathbb{P}^1$, mỗi bản bị cắt dọc ba cung nối từng cặp trong sáu điểm rẽ nhánh của $y^2 = x^5 - 1$, với một cung kết thúc tại $\infty$. Các cạnh được đánh cùng một chữ cái được dán chéo nhau. Kết quả là hai mặt cầu nối với nhau bởi ba ống, một mặt giống $2$.
:::

::: check chk:brc-riemann-hurwitz
1. Kiểm tra @eq:brc-riemann-hurwitz cho $z \mapsto z^2 + 1/z^2$, với các điểm phân nhánh của @chk:brc-degree.
2. Tìm giống của mặt của $y^2 = x^7 - x$, và số điểm của nó phía trên $\infty$.
3. Một mặt giống $1$ có thể có một phủ rẽ nhánh bậc $3$ lên một mặt giống $2$ không?
:::

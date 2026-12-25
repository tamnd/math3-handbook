---
title: Phủ rẽ nhánh và đơn đạo
source: content/G6-riemann-surfaces/02-branched-coverings/03-brc-coverings.md
source_hash: "6f27ee82"
translator: agent
reviewed_by: ""
---

Bên ngoài các điểm rẽ nhánh, một ánh xạ chỉnh hình khác hằng giữa các mặt compact là một ánh xạ phủ theo nghĩa của G5. Vậy một đường đóng tránh các điểm rẽ nhánh sẽ hoán vị các điểm của một thớ. Mục này chứng tỏ rằng các hoán vị đó quyết định cách các lá gặp nhau phía trên mỗi điểm rẽ nhánh.

## Phép phủ bên ngoài các điểm rẽ nhánh

::: definition def:brc-branched-covering (Phủ rẽ nhánh)
Cho $X$ và $Y$ là các mặt Riemann compact. Một **phủ rẽ nhánh** của $Y$ là một ánh xạ chỉnh hình khác hằng $f \colon X \to Y$. Số lá của nó là $\deg f$, và tập rẽ nhánh của nó là tập hữu hạn $B \subset Y$ gồm các điểm rẽ nhánh của nó.
:::

::: lean def:brc-branched-covering
:::

Vì $B$ hữu hạn và $X$, $Y$ là các mặt liên thông, các tập $Y \setminus B$ và $X \setminus f^{-1}(B)$ liên thông và mở.

::: proposition prop:brc-covering-off-branch (Phép phủ bên ngoài các điểm rẽ nhánh) {lean="none: chứng minh dùng bậc của một ánh xạ chỉnh hình giữa các mặt compact, mà Mathlib không có"}
Cho $f \colon X \to Y$ là một phủ rẽ nhánh bậc $n$ với tập rẽ nhánh $B$. Khi đó thu hẹp của $f$ là một ánh xạ phủ $X \setminus f^{-1}(B) \to Y \setminus B$ có $n$ lá, theo nghĩa của @def:covr-covering.
:::

::: proof
Cho $q \in Y \setminus B$, với thớ $\{ p_1, \dots, p_r \}$. Mỗi $e_{p_i}$ bằng $1$, nên $r = n$. Lấy các tập $U_i$ và $V$ trong chứng minh của @thm:brc-degree, với $V$ là một đĩa mở trong bản đồ $w$ không chứa điểm nào của $B$. Mỗi $k_i$ bằng $1$, nên $f$ biến $U_i \cap f^{-1}(V)$ đồng phôi lên $V$. Có $n$ tập như vậy, chúng rời nhau, và hợp của chúng là $f^{-1}(V)$. Vậy $V$ được phủ đều.
:::

Phía trên một đĩa nhỏ quanh một điểm rẽ nhánh, ta thấy bức tranh của @fig:brc-opening, lặp lại nhiều lần. Cho $b \in B$, với một bản đồ $w$ tại $b$, $w(b) = 0$, và cho $D$ là đĩa $|w| < \delta$, không chứa điểm nào khác của $B$. Nếu $\delta$ nhỏ, chứng minh của @thm:brc-degree cho
$$ f^{-1}(D) = U_1 \sqcup \dots \sqcup U_r , $$ {#eq:brc-over-disc}
trong đó $U_i$ là một đĩa quanh điểm $p_i$ phía trên $b$ với một bản đồ $z_i$, và $f$ là $z_i \mapsto z_i^{k_i}$ trên $U_i$, với $k_i = e_{p_i}$.

## Đơn đạo

Cố định một điểm gốc $y_0 \in Y \setminus B$, và đánh số các điểm của thớ $F = f^{-1}(y_0)$ của nó là $1, \dots, n$. Với một đường đóng $\gamma$ trong $Y \setminus B$ tại $y_0$ và một điểm $x \in F$, gọi $x \cdot [\gamma]$ là điểm cuối của phép nâng của $\gamma$ xuất phát từ $x$ (@cor:covr-path-lifting). Theo @eq:covr-fiber-action, đây là một tác động phải của $\pi_1(Y \setminus B, y_0)$ trên $F$. Ta cũng cho các hoán vị tác động bên phải, và viết $x^\sigma$ cho ảnh của $x$ qua $\sigma$. Tích $\sigma \tau$ nghĩa là $\sigma$ trước, rồi đến $\tau$.

::: definition def:brc-monodromy (Đơn đạo)
**Biểu diễn đơn đạo** của $f$ là đồng cấu
$$ \rho \colon \pi_1(Y \setminus B, y_0) \to S_n , \qquad x^{\rho [\gamma]} = x \cdot [\gamma] . $$ {#eq:brc-monodromy}
Ảnh của nó là **nhóm đơn đạo** của $f$.
:::

::: lean def:brc-monodromy
:::

Vì tích của các đường đóng nâng lên thành tích của các phép nâng, ta có $\rho([\gamma][\delta]) = \rho[\gamma] \, \rho[\delta]$. Đổi cách đánh số $F$ thì $\rho$ bị liên hợp với một hoán vị. Một đường đi tới một điểm gốc khác cũng có tác dụng như vậy, qua phép nâng. Nhóm đơn đạo bắc cầu, vì $X \setminus f^{-1}(B)$ liên thông đường, như trong chứng minh của @prop:covr-sheets.

Bây giờ cho $Y = \mathbb{P}^1$ và $B = \{ b_1, \dots, b_m \}$. Chọn các đĩa đóng rời nhau $D_i$ quanh các $b_i$, và các cung $c_i$ từ $y_0$ tới một điểm của đường tròn $\partial D_i$. Các cung chỉ gặp nhau tại $y_0$, chúng rời $y_0$ theo thứ tự $c_1, \dots, c_m$ ngược chiều kim đồng hồ, và chúng chỉ gặp các đĩa tại các đầu mút của chúng. Cho $\gamma_i$ là đường đóng chạy dọc $c_i$, đi một vòng quanh $\partial D_i$ ngược chiều kim đồng hồ, rồi quay lại dọc $c_i$. Đây là các đường đóng chuẩn cho $B$ (@fig:brc-monodromy). Đơn đạo địa phương tại $b_i$ là $\sigma_i = \rho[\gamma_i]$.

::: proposition prop:brc-monodromy-product (Đơn đạo địa phương) {lean="none: Mathlib không xem mặt cầu Riemann là một đa tạp phức và không có các phần tử sinh của nhóm cơ bản của mặt cầu bỏ đi hữu hạn điểm"}
Cho $f \colon X \to \mathbb{P}^1$ là một phủ rẽ nhánh bậc $n$ có tập rẽ nhánh nằm trong $B = \{ b_1, \dots, b_m \}$, và cho $\sigma_1, \dots, \sigma_m$ là các đơn đạo địa phương của nó.

1. Hoán vị $\sigma_i$ có một chu trình cho mỗi điểm $p$ phía trên $b_i$, với độ dài $e_p$.
2. Ta có $\sigma_1 \sigma_2 \cdots \sigma_m = 1$.
3. Các hoán vị $\sigma_1, \dots, \sigma_m$ sinh ra nhóm đơn đạo, nên chúng sinh ra một nhóm con bắc cầu của $S_n$.
:::

::: proof
1. Lấy $D_i$ nằm trong một đĩa $D$ như trong @eq:brc-over-disc, và cho $y_1$ là đầu mút của $c_i$, với $w(y_1) = c \ne 0$. Trong $U_j$, các điểm phía trên $y_1$ là $k_j$ nghiệm của $z_j^{k_j} = c$. Khi $w$ chạy quanh đường tròn $|w| = |c|$, phép nâng xuất phát từ nghiệm $a$ chạy tới $a e^{2 \pi i / k_j}$. Vậy đường đóng quanh $\partial D_i$ hoán vị thớ phía trên $y_1$ với một chu trình độ dài $k_j$ cho mỗi $j$. Việc nâng $c_i$ mang thớ phía trên $y_0$ tới thớ phía trên $y_1$, nên $\sigma_i$ liên hợp với hoán vị này và có cùng các độ dài chu trình.

2. Cho $E$ là một đĩa đóng trong $\mathbb{P}^1$ chứa các $D_i$ và các cung, với $y_0$ nằm trên đường tròn biên của nó. Đường đóng $\gamma_1 \cdots \gamma_m$ đồng luân trong $E \setminus B$ với biên của $E$, chạy một lần từ $y_0$: ta đẩy nó ra ngoài qua các miền của $E$ nằm giữa các cung liên tiếp. Biên của $E$ cũng là biên của đĩa đóng $\mathbb{P}^1 \setminus \operatorname{int} E$, đĩa này không chứa điểm nào của $B$. Vậy nó đồng luân không trong $\mathbb{P}^1 \setminus B$, và $\sigma_1 \cdots \sigma_m = \rho(1) = 1$.

3. Tập $\mathbb{P}^1 \setminus B$ đồng phôi với mặt phẳng bỏ đi $m - 1$ điểm, qua một ánh xạ Möbius biến $b_m$ thành $\infty$. Như trong @ex:svk-figure-eight, mặt phẳng bỏ đi $m - 1$ điểm có nhóm cơ bản tự do, sinh bởi các đường đóng quanh từng điểm một (@prop:svk-wedge). Sai khác một đồng luân, các đường đóng này là $\gamma_1, \dots, \gamma_{m-1}$, nên các $\sigma_i$ sinh ra ảnh của $\rho$.
:::

Chứng minh còn cho thấy nhiều hơn: $\pi_1(\mathbb{P}^1 \setminus B, y_0)$ là nhóm tự do trên $\gamma_1, \dots, \gamma_{m-1}$, và $\gamma_m = (\gamma_1 \cdots \gamma_{m-1})^{-1}$. Phần 1 đúng với mọi $Y$: kiểu chu trình của đơn đạo địa phương tại $b$ liệt kê các bội phía trên $b$.

::: figure fig:brc-monodromy {fig=g6-brc-monodromy width=0.62}
Sáu điểm rẽ nhánh của $x$ trên mặt của $y^2 = x^5 - 1$, nhìn trong mặt phẳng $x$: các căn bậc năm của đơn vị, và $\infty$ nằm ngoài hình vẽ. Các đường đóng chuẩn $\gamma_1, \dots, \gamma_5$ từ $y_0 = 0$ đi quanh các nghiệm, và $\gamma_6$ đi quanh $\infty$. Mỗi đường đóng đổi chỗ hai giá trị của $y$.
:::

::: example ex:brc-monodromy-examples (Đơn đạo của bốn ánh xạ)
Với $z \mapsto z^n$, lấy $B = \{ 0, \infty \}$ và đánh số thớ phía trên $1$ bởi $\zeta^j \mapsto j + 1$. Khi đó đường đóng quanh $0$ cho chu trình độ dài $n$ là $\sigma_0 = (1 \, 2 \, \cdots \, n)$, như trong Mục 2.1. Phần 2 cho $\sigma_\infty = \sigma_0^{-1}$.

Với $x$ trên mặt của $y^2 = x^5 - 1$, thớ phía trên $y_0 = 0$ là $\{ (0, i), (0, -i) \}$. Phía trên mỗi điểm trong sáu điểm rẽ nhánh có một điểm với $e = 2$, nên mỗi $\sigma_i$ là chuyển vị $(1 \, 2)$, và thật vậy $(1 \, 2)^6 = 1$. Hàm $\wp$ cũng có $\sigma_i = (1 \, 2)$, tại bốn điểm rẽ nhánh.

Với đường cong Fermat $C_d$, thớ phía trên $x = 0$ là $\{ (0 : \omega^j : 1) \}$ với $\omega = e^{2 \pi i / d}$. Gần $x = \zeta$ với $\zeta^d = 1$, hàm $1 - x^d$ có một không điểm đơn. Vậy dọc $\gamma_k$ quanh $\zeta^k$, giá trị $y = (1 - x^d)^{1/d}$ được nhân với $\omega$. Mỗi $\sigma_k$ là phép dịch $j \mapsto j + 1$ modulo $d$, một chu trình độ dài $d$, và tích của $d$ phép dịch bằng $1$.
:::

Gói Go `monodromy` tính các hoán vị này bằng cách theo dõi các nghiệm $y$ của $F(x, y) = 0$ dọc các đường đóng $\gamma_i$, với phép thác triển của @alg:rsurf-continue.

::: algorithm alg:brc-monodromy (Đơn đạo bằng thác triển) {lean="none: chứng minh rằng phương pháp đúng cần các cận cho khoảng cách giữa các nghiệm dọc đường đi, mà Mathlib không có"}
Đầu vào: một đa thức $F(x, y)$ bậc $n$ theo $y$, một điểm gốc $x_0$, và một đường đóng đa giác $\gamma$ tại $x_0$ tránh các giá trị rẽ nhánh.

1. Tính $n$ nghiệm $y_1, \dots, y_n$ của $F(x_0, y) = 0$, và đặt $Y_j = y_j$.
2. Đi dọc $\gamma$ theo các bước từ $x$ tới $x'$, đủ ngắn để các nghiệm di chuyển ít hơn một nửa khoảng cách nhỏ nhất giữa chúng. Ở mỗi bước, thay mỗi $Y_j$ bằng nghiệm của $F(x', y) = 0$ gần nó nhất, được làm chính xác thêm bằng phương pháp Newton.
3. Ở cuối, $Y_j$ là một nghiệm $y_{\sigma(j)}$ của $F(x_0, y) = 0$. Trả về hoán vị $j \mapsto \sigma(j)$.
:::

```go file=examples/G6/monodromy/monodromy.go region=loop
// Monodromy follows the roots of F(x, y) = 0 along the closed polygon
// loop[0], loop[1], ..., loop[0] and returns the permutation sigma with
// sigma[j] = k when the root roots[j] at loop[0] ends at roots[k].
func Monodromy(F Curve, loop []complex128) (sigma []int, roots []complex128, err error) {
    roots, err = Roots(F(loop[0]))
    if err != nil {
        return nil, nil, err
    }
    Y := append([]complex128(nil), roots...)
    for s := range loop {
        p, q := loop[s], loop[(s+1)%len(loop)]
        for t, h := 0.0, 1.0/16; t < 1; {
            h = math.Min(h, 1-t)
            a := F(p + complex(t+h, 0)*(q-p))
            Z, ok := make([]complex128, len(Y)), true
            for j := range Y {
                Z[j], ok = newton(a, Y[j])
                if !ok || cmplx.Abs(Z[j]-Y[j]) >= minDist(Y)/2 {
                    ok = false
                    break
                }
            }
            if !ok {
                if h /= 2; h < 1e-12 {
                    x := p + complex(t, 0)*(q-p)
                    return nil, nil, fmt.Errorf("monodromy: the loop meets a branch value near %v", x)
                }
                continue
            }
            Y, t, h = Z, t+h, 2*h
        }
    }
    return match(Y, roots)
}
```

::: check chk:brc-coverings
1. Ánh xạ $z \mapsto z^2 + 1/z^2$ của @chk:brc-degree là một ánh xạ phủ phía trên những điểm nào? Các kiểu chu trình của các đơn đạo địa phương của nó là gì?
2. Một phủ rẽ nhánh bậc $3$ của $\mathbb{P}^1$ có các đơn đạo địa phương $(1 \, 2)$, $(2 \, 3)$ và $\sigma_3$. Tìm $\sigma_3$ và các bội phía trên điểm rẽ nhánh thứ ba.
3. Vì sao nhóm đơn đạo của một phủ rẽ nhánh bậc $n$ với $m = 2$ điểm rẽ nhánh là nhóm cyclic?
:::

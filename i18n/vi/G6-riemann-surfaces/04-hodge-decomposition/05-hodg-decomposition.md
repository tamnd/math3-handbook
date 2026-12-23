---
title: "Phân tích Hodge"
source: content/G6-riemann-surfaces/04-hodge-decomposition/05-hodg-decomposition.md
source_hash: "895ef4db"
translator: agent
reviewed_by: ""
---

Theo @prop:hodg-smooth-parts, ba phần trong @eq:hodg-three-spaces của một dạng trơn có chuẩn hữu hạn đều là các dạng trơn. Chỉ còn một bước: một phần tử trơn của bao đóng $E$ có dạng $df$ với một hàm $f$ trên toàn bộ $X$.

## Dạng khớp

::: lemma lem:hodg-exact (Các phần tử trơn của E là khớp) {lean="none: chứng minh cần các dạng bình phương khả tích và các chu kỳ của dạng đóng trên một mặt, mà Mathlib không có"}
Cho $X$ là một mặt Riemann, compact hoặc không, và cho $e \in E$ là một dạng trơn trên $X$. Khi đó $e = dF$ với một hàm trơn $F$ trên $X$.
:::

::: proof
Chọn $f_n \in C^\infty_c(X)$ với $\| df_n - e \| \to 0$. Theo @prop:hodg-smooth-parts, dạng $e$ là đóng. Phủ $X$ bằng các hình vuông bản đồ $S_i$, và theo bổ đề Poincaré (@thm:drc-poincare-lemma), cho $F_i$ là một hàm trơn trên $S_i$ với $dF_i = e$. Ta có thể lấy mỗi $S_i$ nằm trong một hình vuông bản đồ lớn hơn mà trên đó $F_i$ xác định.

*Một cận cho hình vuông.* Cho $S$ là một hình vuông cạnh $s$ trong mặt phẳng, và cho $g$ là một hàm trơn trên $\bar S$ có giá trị trung bình $c$. Khi đó
$$ \int_S |g - c|^2 \, dA \le s^2 \int_S (|g_x|^2 + |g_y|^2) \, dA . $$ {#eq:hodg-poincare}
Với $(x, y)$ và $(x', y')$ trong $S$, đi từ điểm thứ nhất đến điểm thứ hai dọc theo $(t, y)$ rồi dọc theo $(x', t)$. Theo bất đẳng thức Cauchy-Schwarz cho tích phân,
$$ |g(x, y) - g(x', y')|^2 \le 2 s \int |g_x(t, y)|^2 \, dt + 2 s \int |g_y(x', t)|^2 \, dt . $$
Lấy tích phân theo cả hai điểm. Ở vế phải, hai tích phân xuất hiện với hệ số $2 s \cdot s^3$. Ở vế trái, tích phân bằng $2 s^2 \int_S |g - c|^2 \, dA$, vì tích phân của các số hạng chéo của $g - c$ bằng $0$. Đây chính là @eq:hodg-poincare.

*Các hằng số.* Áp dụng @eq:hodg-poincare cho $g = f_n - F_i$ trên $S_i$. Vế phải dần tới $0$, vì theo Bước 5 của chứng minh @thm:hodg-weyl ta có $\int_{S_i} (df_n - e) \wedge \star \overline{(df_n - e)} \le \| df_n - e \|^2$. Vậy có các hằng số $c_{n, i}$ thỏa
$$ \int_{S_i} |f_n - F_i - c_{n, i}|^2 \, dA \to 0 \qquad (n \to \infty) . $$ {#eq:hodg-local-constants}
Cho $W$ là một đĩa nhỏ có bao đóng nằm trong $S_i \cap S_j$. Ở đó, các phần tử diện tích của hai bản đồ sai khác nhau một thừa số bị chặn. Trên $W$, hàm $F_i - F_j$ là một hằng số $k_W$, vì $d(F_i - F_j) = 0$. Theo @eq:hodg-local-constants cho $i$ và $j$, các hằng số $F_i + c_{n, i} - F_j - c_{n, j} = k_W + c_{n, i} - c_{n, j}$ dần tới $0$. Vậy $c_{n, i} - c_{n, j} \to - k_W$. Vế trái không phụ thuộc vào $W$, nên $F_i - F_j$ là cùng một hằng số trên toàn bộ $S_i \cap S_j$.

*Dán.* Cố định một chỉ số $0$. Vì $X$ liên thông nên mỗi $S_i$ được nối với $S_0$ bởi một chuỗi các hình vuông, trong đó hai hình vuông kề nhau thì giao nhau. Vậy $c_{n, i} - c_{n, 0}$ hội tụ về một số $c_i$. Trên $S_i \cap S_j$, ta được $F_i + c_i - F_j - c_j = \lim (F_i + c_{n, i} - F_j - c_{n, j}) = 0$. Vậy các hàm $F_i + c_i$ ghép lại thành một hàm trơn $F$ trên $X$ với $dF = e$.
:::

## Định lý

::: theorem thm:hodg-decomposition (Phân tích Hodge) {lean="none: chứng minh cần bổ đề Weyl và các dạng bình phương khả tích trên một mặt, mà Mathlib không có"}
Cho $X$ là một mặt Riemann, và cho $\mathcal{H}(X)$ là không gian các vi phân điều hòa có chuẩn hữu hạn trên $X$.

1. Ta có $L^2(X) = E \oplus E^\star \oplus \mathcal{H}(X)$, với ba không gian con đóng trực giao với nhau.
2. Với mỗi $1$-dạng trơn $\omega$ trên $X$ có $\| \omega \| < \infty$, có các hàm trơn $f$ và $g$ trên $X$ và một $h \in \mathcal{H}(X)$ thỏa
$$ \omega = h + df + \star dg , \qquad df \in E , \quad \star dg \in E^\star . $$ {#eq:hodg-decomposition}
Các dạng $h$, $df$ và $\star dg$ là duy nhất, và $\| \omega \|^2 = \| h \|^2 + \| df \|^2 + \| \star dg \|^2$.
3. Trong phần 2, $\omega$ đóng khi và chỉ khi $\star dg = 0$, và $\star \omega$ đóng khi và chỉ khi $df = 0$.
:::

::: proof
1. Đây là @eq:hodg-three-spaces cùng với @thm:hodg-weyl.
2. Cho $e$, $e^\star$ và $h$ là các phần của $\omega$. Theo @prop:hodg-smooth-parts với $U = X$, các dạng $e$ và $e^\star$ trơn. Theo @lem:hodg-exact, $e = df$. Dạng $\star e^\star$ là một phần tử trơn của $E$, nên $\star e^\star = - dg$ với một hàm trơn $g$, và $e^\star = - \star \star e^\star = \star dg$. Các phần là duy nhất và trực giao với nhau.
3. Nếu $\star dg = 0$ thì $\omega = h + df$ là đóng. Nếu $\omega$ đóng thì theo @eq:hodg-by-parts nó trực giao với $E^\star$, nên phần $\star dg$ của nó bằng $0$. Với khẳng định thứ hai, áp dụng điều này cho $\star \omega = \star h - dg + \star df$.
:::

Trên một mặt compact, mọi dạng trơn đều có chuẩn hữu hạn, và $C^\infty_c(X)$ là không gian của mọi hàm trơn. Khi đó phép tách @eq:hodg-decomposition của mọi $1$-dạng trơn là **phân tích Hodge trên mặt compact**.

::: proposition prop:hodg-closed-split (Dạng đóng) {lean="none: chứng minh dùng phân tích Hodge trên một mặt, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact và $\omega$ là một $1$-dạng đóng trên $X$. Có đúng một vi phân điều hòa $h$ sao cho $\omega - h$ là khớp. Trong mọi dạng $\omega + df$ với $f$ trơn, $h$ có chuẩn nhỏ nhất.
:::

::: proof
*Sự tồn tại.* Theo @thm:hodg-decomposition, $\omega = h + df$.

*Tính duy nhất.* Nếu $\omega - h$ và $\omega - h'$ là khớp thì vi phân điều hòa $h - h'$ bằng $dF$ với một hàm trơn $F$. Khi đó $d \star dF = 0$, nên $F$ điều hòa trên mặt compact $X$, và theo @lem:hodg-harmonic-constant nó là hằng. Vậy $h = h'$.

*Chuẩn.* Mỗi dạng $\omega + df_1$ bằng $h + df_2$ với $df_2 \in E$, nên bình phương chuẩn của nó bằng $\| h \|^2 + \| df_2 \|^2 \ge \| h \|^2$.
:::

Tính compact là cần thiết cho tính duy nhất. Trên đĩa đơn vị $\mathbb{D}$, dạng $dz$ là điều hòa, có chuẩn $\sqrt{2 \pi}$, và là khớp. Vậy một dạng điều hòa khớp không nhất thiết bằng $0$, và $dz$ không thuộc không gian $E$ của $\mathbb{D}$.

## Số chiều

::: theorem thm:hodg-dimension (Vi phân điều hòa và giống) {lean="none: chứng minh cần phân tích Hodge và giống của một mặt, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $g$.

1. Mỗi lớp trong $H^1(X; \mathbb{C})$ chứa đúng một vi phân điều hòa, và $\dim_{\mathbb{C}} \mathcal{H}(X) = 2g$.
2. Ta có $\mathcal{H}(X) = \Omega(X) \oplus \overline{\Omega(X)}$, một tổng trực giao, và $\dim_{\mathbb{C}} \Omega(X) = g$.
3. Mỗi đồng cấu $H_1(X, \mathbb{Z}) \to \mathbb{C}$ cho các chu kỳ của đúng một dạng $\alpha + \bar\beta$ với $\alpha, \beta \in \Omega(X)$.
:::

::: proof
1. Khẳng định thứ nhất là @prop:hodg-closed-split. Vậy $\mathcal{H}(X) \to H^1(X; \mathbb{C})$ là một đẳng cấu. Số chiều phức của vế phải bằng số chiều thực của $H^1(X)$. Theo định lý de Rham (@thm:drc-de-rham), số chiều này bằng hạng của $H_1(X, \mathbb{Z})$, và hạng đó bằng $2g$ theo @eq:rsurf-euler-genus.
2. Theo @prop:hodg-harmonic-split, mỗi vi phân điều hòa viết được dưới dạng $\alpha + \bar\beta$ theo đúng một cách. Theo @prop:sdf-orthogonal, hai phần này trực giao với nhau. Phép liên hợp biến $\Omega(X)$ thành $\overline{\Omega(X)}$ và biến một cơ sở thành một cơ sở. Vậy hai không gian có cùng số chiều $d$, và $2d = 2g$.
3. Theo định lý de Rham, mỗi đồng cấu là ánh xạ chu kỳ của một dạng đóng, và theo @thm:sdf-period-map lớp của dạng này là duy nhất. Theo phần 1, lớp đó chứa đúng một vi phân điều hòa, và phần 2 cho ta $\alpha$ và $\beta$.
:::

G4 phát biểu định lý de Rham mà không chứng minh. Chúng tôi dùng nó cho số chiều của $H^1(X)$ và cho sự tồn tại của một dạng đóng có các chu kỳ cho trước, và không dùng nó ở chỗ nào khác trong các chứng minh tồn tại.

Vậy tôpô của $X$ quyết định số vi phân chỉnh hình. Giống $0$ cho $\Omega(\mathbb{P}^1) = 0$, và một xuyến có $\Omega = \mathbb{C} \, dz$. Mặt $X_{a, b}$ của @ex:hodg-l-shape có một vi phân chỉnh hình không phải là bội của $dz$. Trên một mặt siêu eliptic, $g$ vi phân $x^k \, dx/y$, $0 \le k \le g - 1$, tạo thành một cơ sở, vì chúng độc lập (@prop:sdf-hyperelliptic-differentials). Với $y^2 = x^5 - 1$, đó là $dx/y$ và $x \, dx/y$.

::: corollary cor:hodg-dbar (Khi nào một dạng là ∂̄f) {lean="none: chứng minh cần phân tích Hodge và các toán tử Dolbeault trên một mặt, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact và $\eta$ là một dạng trơn kiểu $(0, 1)$ trên $X$. Khi đó $\eta = \bar\partial f$ với một hàm trơn $f$ trên $X$ khi và chỉ khi $\int_X \eta \wedge \omega = 0$ với mọi $\omega \in \Omega(X)$.
:::

::: proof
Với $\omega \in \Omega(X)$ và $f$ trơn, ta có $\bar\partial f \wedge \omega = df \wedge \omega = d(f \omega)$, vì $\partial f \wedge \omega = 0$ và $d\omega = 0$. Vậy theo định lý Stokes, $\int_X \bar\partial f \wedge \omega = 0$.

Ngược lại, lấy các phần kiểu $(0, 1)$ trong $\eta = h + df_1 + \star df_2$. Phần của $h$ là $\bar\theta$ với $\theta \in \Omega(X)$, và $\star$ nhân phần $\bar\partial f_2$ của $df_2$ với $i$. Vậy $\eta = \bar\theta + \bar\partial (f_1 + i f_2)$. Nếu $\int_X \eta \wedge \theta = 0$ thì theo phần đầu, $\int_X \bar\theta \wedge \theta = 0$. Nhưng theo @thm:sdf-positivity, $i \int_X \theta \wedge \bar\theta = \| \theta \|^2$, nên $\theta = 0$.
:::

Vậy các dạng kiểu $(0, 1)$ modulo các dạng $\bar\partial f$ tạo thành một không gian có số chiều $g$. Chương 6 dùng cách đếm này cho định lý Riemann-Roch.

## Một mô hình rời rạc

Cùng một phép đại số như vậy áp dụng được cho một mặt dán từ các hình vuông. Gọi $N_0$, $N_1$ và $N_2$ là số đỉnh, số cạnh và số hình vuông, với một hướng cho mỗi cạnh. Một hàm rời rạc có một giá trị tại mỗi đỉnh, và một $1$-dạng rời rạc có một giá trị trên mỗi cạnh. Cho $d_0$ biến một hàm $f$ thành các hiệu $f(\text{cuối}) - f(\text{đầu})$ của nó dọc theo các cạnh, và cho $d_1$ biến một $1$-dạng thành các tổng có dấu của nó quanh các hình vuông. Khi đó $d_1 d_0 = 0$. Với tích trong thông thường của $\mathbb{R}^{N_1}$, các không gian con $\operatorname{im} d_0$ và $\operatorname{im} d_1^{\mathsf T}$ trực giao với nhau, và phần trực giao với cả hai là $\ker d_1 \cap \ker d_0^{\mathsf T}$, tức là các dạng điều hòa rời rạc. Vậy

$$ \mathbb{R}^{N_1} = \operatorname{im} d_0 \oplus \operatorname{im} d_1^{\mathsf T} \oplus (\ker d_1 \cap \ker d_0^{\mathsf T}) . $$ {#eq:hodg-discrete}

Trên một mặt compact liên thông có định hướng, $\ker d_0$ và $\ker d_1^{\mathsf T}$ là các hằng. Vậy các hạng bằng $N_0 - 1$ và $N_2 - 1$, và các dạng điều hòa có số chiều $N_1 - (N_0 - 1) - (N_2 - 1) = 2 - \chi = 2g$.

::: algorithm alg:hodg-discrete-hodge (1-dạng điều hòa rời rạc)
Đầu vào: một mặt dán từ các hình vuông, cho bởi bốn cạnh có hướng của mỗi hình vuông và hai đầu mút của mỗi cạnh. Đầu ra: số chiều của không gian các $1$-dạng điều hòa rời rạc.

1. Lập các ma trận $d_0$ cỡ $N_1 \times N_0$ và $d_1$ cỡ $N_2 \times N_1$, và kiểm tra rằng $d_1 d_0 = 0$.
2. Xếp $d_1$ chồng lên $d_0^{\mathsf T}$ thành một ma trận $M$ có $N_1$ cột.
3. Tính hạng $r$ của $M$ bằng phép khử với phân số chính xác. Trả về $N_1 - r$.
:::

::: lean alg:hodg-discrete-hodge
:::

```go file=examples/G6/harmonic/harmonic.go region=hodge
// HarmonicDim returns the dimension of the space of the discrete harmonic
// 1-forms: the number of edges minus the rank of d_1 stacked on the
// transpose of d_0.
func HarmonicDim(s Surface) (int, error) {
    m := make([][]*big.Rat, len(s.Squares)+s.Vertices)
    for i := range m {
        m[i] = make([]*big.Rat, len(s.Edges))
        for e := range m[i] {
            m[i][e] = new(big.Rat)
        }
    }
    add := func(row, e int, v int64) {
        m[row][e].Add(m[row][e], big.NewRat(v, 1))
    }
    for i, sq := range s.Squares {
        sum := make([]int, s.Vertices) // d_0^T applied to row i of d_1
        for _, k := range sq {
            e, sign := k, 1
            if k < 0 {
                e, sign = ^k, -1
            }
            add(i, e, int64(sign))
            sum[s.Edges[e][1]] += sign
            sum[s.Edges[e][0]] -= sign
        }
        for _, v := range sum {
            if v != 0 {
                return 0, fmt.Errorf("harmonic: the sides of square %d do not close up", i)
            }
        }
    }
    for e, ends := range s.Edges {
        add(len(s.Squares)+ends[1], e, 1)
        add(len(s.Squares)+ends[0], e, -1)
    }
    return len(s.Edges) - rank(m), nil
}
```

Trên lưới $n \times n$ của xuyến, $N_0 = N_2 = n^2$ và $N_1 = 2n^2$, nên số chiều bằng $2n^2 - 2(n^2 - 1) = 2$. Trên mặt $X_{1, 1}$ của @ex:hodg-l-shape, khi mỗi hình vuông đơn vị được cắt thành $k^2$ hình vuông, ta có $N_1 = 6k^2$, $N_2 = 3k^2$ và $N_0 = 3k^2 - 2$. Số chiều bằng $6k^2 - (3k^2 - 3) - (3k^2 - 1) = 4$. Các bài kiểm thử của gói xác nhận cả hai kết quả.

::: check chk:hodg-decomposition
1. Hãy tìm vi phân điều hòa trong lớp của $\omega = (1 + \cos 2 \pi x) \, dx + 2 \, dy$ trên xuyến vuông, và chuẩn của nó.
2. Dùng $dz$, hãy chỉ ra rằng phần 1 của @thm:hodg-dimension không đúng cho mặt không compact $\mathbb{D}$. Ba phần của định lý nói gì cho $\mathbb{P}^1$?
3. Trên mặt cầu dán từ sáu hình vuông của một hình lập phương, hãy tính số chiều của không gian các $1$-dạng điều hòa rời rạc.
:::

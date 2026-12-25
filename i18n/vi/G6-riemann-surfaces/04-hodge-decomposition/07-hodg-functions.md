---
title: "Hàm phân hình tồn tại"
source: content/G6-riemann-surfaces/04-hodge-decomposition/07-hodg-functions.md
source_hash: "58b0e1b9"
translator: agent
reviewed_by: ""
---

Một vi phân phân hình có dạng $df$ với một hàm phân hình $f$ khi mọi chu kỳ của nó bằng $0$. Trên một mặt compact giống $g$, đó là $2g$ điều kiện tuyến tính. Mục trước cho ta bao nhiêu tham số cũng được.

## Đếm tham số

::: theorem thm:hodg-functions-exist (Sự tồn tại của hàm phân hình) {lean="none: chứng minh cần các vi phân có kỳ dị cho trước và phép đếm các vi phân điều hòa theo giống, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $g$, cho $p_1, \dots, p_k$ là các điểm phân biệt của $X$, và cho $n_1, \dots, n_k \ge 1$. Cho $V$ là không gian các hàm phân hình trên $X$ chỉnh hình ngoài $p_1, \dots, p_k$ và tại mỗi $p_i$ có một cực điểm cấp không quá $n_i$ hoặc không có cực điểm. Khi đó

$$ \dim_{\mathbb{C}} V \ge n_1 + \dots + n_k + 1 - g . $$ {#eq:hodg-riemann-inequality}

Đặc biệt, với mỗi $p \in X$, có một hàm phân hình khác hằng trên $X$ mà cực điểm duy nhất của nó là $p$, với cấp không quá $g + 1$.
:::

::: proof
Đặt $N = n_1 + \dots + n_k$, và cho $z_i$ là một bản đồ tại $p_i$ với $z_i(p_i) = 0$. Theo @thm:hodg-singularities, với $1 \le m \le n_i$ có một vi phân phân hình $\sigma_{i, m}$ có cực điểm duy nhất là $p_i$, với phần chính $dz_i / z_i^{m+1}$. Cho $W$ là không gian sinh bởi $\Omega(X)$ và mọi $\sigma_{i, m}$. Trong một tổng $\alpha + \sum c_{i, m} \sigma_{i, m}$ với $\alpha \in \Omega(X)$, các số $c_{i, m}$ là các hệ số của các phần chính. Vậy tổng này chỉ bằng $0$ khi mọi $c_{i, m} = 0$ và $\alpha = 0$. Theo @thm:hodg-dimension, $\dim W = N + g$.

*Dạng đóng trên toàn bộ $X$.* Cho $D_i$ là các đĩa bản đồ rời nhau tại các điểm $p_i$, và cho $\chi_i \in C^\infty_c(D_i)$ bằng $1$ gần $p_i$. Mỗi $\sigma \in W$ có thặng dư $0$ tại $p_i$. Vậy trên $D_i$, chuỗi Laurent của nó có một nguyên hàm $G_i$, một hàm phân hình trên $D_i$ có cực điểm duy nhất là $p_i$. Dạng
$$ \tilde\sigma = \sigma - \sum_i d(\chi_i G_i) $$ {#eq:hodg-smooth-representative}
bằng $0$ gần mỗi $p_i$. Vậy nó là một $1$-dạng đóng trơn trên $X$. Một cách chọn khác của $G_i$ cộng thêm một hằng số $c$ vào hàm đó và cộng $- d(c \chi_i)$ vào $\tilde\sigma$, nên lớp $[\tilde\sigma] \in H^1(X; \mathbb{C})$ chỉ phụ thuộc vào $\sigma$. Ánh xạ $\sigma \mapsto [\tilde\sigma]$ là tuyến tính, đi từ một không gian có số chiều $N + g$ vào một không gian có số chiều $2g$. Gọi $W_0$ là hạt nhân của nó. Khi đó $\dim W_0 \ge N - g$.

*Trở lại các hàm.* Cho $\sigma \in W_0$. Khi đó $\tilde\sigma = dS$ với $S$ trơn trên $X$, và ngoài các điểm $p_i$ ta có $\sigma = df$ với $f = S + \sum_i \chi_i G_i$. Vì $\sigma$ có kiểu $(1, 0)$ nên $\bar\partial f = 0$, do đó $f$ chỉnh hình ngoài các $p_i$. Gần $p_i$, hàm $f - G_i$ là hằng, nên $f$ phân hình tại $p_i$. Vì $\sigma$ có một cực điểm cấp không quá $n_i + 1$, hoặc không có cực điểm, nên $f \in V$. Vậy ảnh của ánh xạ tuyến tính $d$ trên $V$ chứa $W_0$. Hạt nhân của nó là không gian các hằng, nên $\dim V \ge (N - g) + 1$.

Với khẳng định cuối, lấy $k = 1$, $p_1 = p$ và $n_1 = g + 1$. Khi đó $\dim V \ge 2$, nên $V$ chứa một hàm khác hằng. Theo @thm:rsurf-compact-constant, hàm này không chỉnh hình trên $X$, nên nó có một cực điểm tại $p$.
:::

Bất đẳng thức @eq:hodg-riemann-inequality là nửa phần của Riemann trong định lý Riemann-Roch. Chương 6 tính hiệu giữa hai vế của nó.

Với $g = 0$, hàm này có một cực điểm đơn, nên nó là một ánh xạ song chỉnh hình $X \to \mathbb{P}^1$ (@cor:brc-simple-pole). Mọi mặt Riemann compact giống $0$ đều là $\mathbb{P}^1$. Với $g = 1$, cấp bằng $2$, như với $\wp$. Theo cùng hệ quả đó, cấp $1$ là không thể khi $g \ge 1$. Trên mặt giống $2$ của $y^2 = x^5 - 1$, hàm $x$ có một cực điểm cấp $2$ tại $\infty$, thấp hơn cận $3$. Với hầu hết các điểm của mặt này, cần đến cấp $3$, như Chương 6 sẽ chỉ ra.

Một số kết quả của Chương 2 và Chương 3, chẳng hạn @thm:sdf-degree, được phát biểu cho các mặt compact có một hàm phân hình khác hằng. Giờ đây chúng đúng cho mọi mặt Riemann compact.

## Điểm và bản đồ

::: proposition prop:hodg-separate (Các hàm tách điểm và cho bản đồ) {lean="none: chứng minh cần các vi phân có kỳ dị cho trước trên một mặt, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact.

1. Với $p \ne q$ trong $X$, có một hàm phân hình $f$ trên $X$ với $f(p) \ne f(q)$ trong $\mathbb{P}^1$.
2. Với mỗi $p \in X$, có một hàm phân hình trên $X$ có một không điểm đơn tại $p$. Hàm này là một bản đồ gần $p$.
:::

::: proof
1. Một hàm khác hằng có cực điểm duy nhất là $p$ thỏa $f(p) = \infty \ne f(q)$.
2. Cho $V_n$ là không gian các hàm phân hình có cực điểm duy nhất là $p$, với cấp không quá $n$, cùng với các hằng. Nếu $f_1, f_2 \in V_n$ có cực điểm cấp $n$ thì $f_1 - c f_2 \in V_{n-1}$ với một $c$ nào đó. Vậy $\dim V_n - \dim V_{n-1}$ bằng $1$ nếu có một hàm có cực điểm cấp đúng bằng $n$ tại $p$ và không có cực điểm nào khác, và bằng $0$ trong trường hợp ngược lại. Ta có $\dim V_0 = 1$ và theo @eq:hodg-riemann-inequality thì $\dim V_{2g + 2} \ge g + 3$. Vậy có ít nhất $g + 2$ trong các cấp $1, \dots, 2g + 2$ xuất hiện. Các số này tạo thành $g + 1$ cặp $(1, 2), (3, 4), \dots, (2g + 1, 2g + 2)$. Vậy cả hai số $m$ và $m + 1$ của một cặp nào đó đều xuất hiện, với các hàm $f_m$ và $f_{m+1}$. Thương $f_m / f_{m+1}$ có một không điểm cấp $(m + 1) - m = 1$ tại $p$.
:::

Vậy một mặt Riemann compact có nhiều hàm phân hình như một đường cong cho bởi các phương trình. Chương 8 dùng điều này để chỉ ra rằng mọi mặt Riemann compact đều là một đường cong đại số.

## Nguyên lý Dirichlet

::: definition def:hodg-energy (Năng lượng Dirichlet)
Cho $u$ là một hàm thực trơn trên $\bar{\mathbb{D}}$, tức là thu hẹp của một hàm trơn trên một đĩa lớn hơn. *Năng lượng* của nó là $E(u) = \int_{\mathbb{D}} (u_x^2 + u_y^2) \, dx \, dy = \int_{\mathbb{D}} du \wedge \star du$.
:::

::: lean def:hodg-energy
:::

Năng lượng không đổi dưới một phép đổi tọa độ song chỉnh hình, vì $\star$ không đổi. Không nên nhầm số $E(u)$ với không gian $E$.

::: proposition prop:hodg-dirichlet-principle (Nguyên lý Dirichlet trên đĩa) {lean="none: chứng minh cần công thức Green trên đĩa, và Mathlib chỉ có định lý phân kỳ trên các hộp chữ nhật"}
Cho $g$ là một hàm thực trơn trên đường tròn đơn vị, và cho $u$ là nghiệm của bài toán Dirichlet trong $\mathbb{D}$ với giá trị biên $g$. Nếu $u$ trơn trên $\bar{\mathbb{D}}$ theo nghĩa của @def:hodg-energy thì với mỗi hàm thực trơn $v$ trên $\bar{\mathbb{D}}$ thỏa $v = g$ trên đường tròn, ta có

$$ E(v) = E(u) + E(v - u) \ge E(u) , $$ {#eq:hodg-dirichlet-principle}

với dấu bằng chỉ khi $v = u$.
:::

::: proof
Đặt $w = v - u$, khi đó $w = 0$ trên đường tròn. Ta có $dw \wedge \star du = d(w \star du) - w \, d \star du = d(w \star du)$, vì $u$ điều hòa. Theo định lý Stokes trên đĩa đóng, $\int_{\mathbb{D}} dw \wedge \star du = \int_{\partial \mathbb{D}} w \star du = 0$. Vậy các số hạng hỗn hợp trong $E(u + w)$ triệt tiêu, và $E(v) = E(u) + E(w)$. Nếu $E(w) = 0$ thì $dw = 0$, và $w$ là hằng và bằng $0$ trên đường tròn.
:::

Đây là **nguyên lý Dirichlet** cho đĩa: trong các hàm có giá trị biên cho trước, hàm điều hòa có năng lượng nhỏ nhất. Với một đa thức lượng giác $g(\theta) = \sum_{|n| \le N} c_n e^{in\theta}$, nghiệm là đa thức $u = \sum_{|n| \le N} c_n r^{|n|} e^{in\theta}$ theo $x$ và $y$, nên mệnh đề áp dụng được. Với một hàm $g$ chỉ liên tục, hàm điều hòa $u$ vẫn tồn tại (@thm:harm-dirichlet-disc), nhưng năng lượng của nó có thể vô hạn. Với $g(\theta) = \sum_{k \ge 1} 2^{-k} \cos(4^k \theta)$, năng lượng của $u$ trên $|z| < r$ bằng $\pi \sum_k 4^k \cdot 4^{-k} r^{2 \cdot 4^k}$, và nó dần tới $\infty$ khi $r \to 1$. Vậy năng lượng nhỏ nhất không thể dùng làm định nghĩa của $u$ với mọi $g$ liên tục.

::: example ex:hodg-energy (Năng lượng của hai họ hàm)
Cho $u = x^2 - y^2 = r^2 \cos 2 \theta$. Khi đó $|\nabla u|^2 = 4 r^2$ và $E(u) = 2 \pi \int_0^1 4 r^3 \, dr = 2 \pi$. Các hàm $v_t = u + t (1 - r^2)$ có cùng giá trị biên, và $E(v_t) = 2 \pi + t^2 \cdot 2 \pi \int_0^1 4 r^3 \, dr = 2 \pi (1 + t^2)$. Với $k > 0$ thực, hàm $r^k \cos 2 \theta$ trơn ở ngoài $0$, và tích phân năng lượng của nó bằng

$$ \pi \int_0^1 (k^2 + 4) \, r^{2k - 1} \, dr = \pi \, \frac{k^2 + 4}{2k} . $$

Khi $k \ne 2$, tích phân này lớn hơn $2 \pi$, vì $(k - 2)^2 > 0$. Khi $k = 2$, nó bằng $E(u)$ (@fig:hodg-energy).
:::

::: figure fig:hodg-energy {fig=g6-hodg-energy width=0.9}
Năng lượng của các hàm trên đĩa có giá trị biên $\cos 2 \theta$. (a) $E(v_t)$ với $v_t = u + t (1 - r^2)$. (b) Năng lượng của $r^k \cos 2 \theta$ như một hàm của $k$. Cả hai đường cong có giá trị nhỏ nhất $2 \pi$, tại hàm điều hòa $u = r^2 \cos 2 \theta$.
:::

Định lý hình chiếu chính là nguyên lý này trên một mặt: khi $\omega$ đóng, dạng $h$ trong @thm:hodg-decomposition là dạng $\omega - df$ có chuẩn nhỏ nhất. Trên một lưới, năng lượng nhỏ nhất được đạt tới vì một lý do đơn giản, đó là chỉ có hữu hạn số chưa biết.

::: algorithm alg:hodg-relax (Bài toán Dirichlet rời rạc bằng cách lấy trung bình) {lean="none: chứng minh rằng phép lấy trung bình hội tụ cần một nguyên lý cực đại rời rạc và một cận co, mà Mathlib không có"}
Đầu vào: các giá trị tại các điểm biên của một lưới hình vuông, và một dung sai. Đầu ra: một hàm trên lưới mà giá trị tại mỗi điểm trong gần với trung bình của bốn điểm kề nó.

1. Bắt đầu với giá trị $0$ tại mỗi điểm trong.
2. Lần lượt đi qua các điểm trong. Thay mỗi giá trị bằng trung bình của bốn giá trị kề nó.
3. Lặp lại bước 2 cho đến khi không có giá trị nào thay đổi quá dung sai.
:::

```go file=examples/G6/harmonic/harmonic.go region=relax
// Relax changes the values u[i][j] at the inner points of a rectangular grid
// until no value moves by more than tol in a sweep. The values at the
// boundary stay. It returns the number of sweeps.
func Relax(u [][]float64, tol float64) int {
    for sweep := 1; ; sweep++ {
        move := 0.0
        for i := 1; i < len(u)-1; i++ {
            for j := 1; j < len(u[i])-1; j++ {
                m := (u[i-1][j] + u[i+1][j] + u[i][j-1] + u[i][j+1]) / 4
                move = max(move, math.Abs(m-u[i][j]))
                u[i][j] = m
            }
        }
        if move <= tol {
            return sweep
        }
    }
}
```

Năng lượng rời rạc là tổng bình phương các hiệu dọc theo các cạnh. Việc thay một giá trị bằng trung bình của các giá trị kề nó làm cực tiểu năng lượng theo riêng biến này. Vậy năng lượng không bao giờ tăng. Với giá trị biên lấy từ $u = x$, kết quả là $x$ tại mọi điểm, sai khác không quá dung sai.

::: check chk:hodg-functions
1. Với $g = 1$ và $n = 3$, hãy tìm không gian $V$ của @thm:hodg-functions-exist cho một điểm $p = 0$ trên một xuyến $\mathbb{C}/\Lambda$, và số chiều của nó.
2. Trên $y^2 = x^5 - 1$, các hàm $x$ và $y$ có cực điểm cấp $2$ và $5$ tại $\infty$ và không có cực điểm nào khác. Hãy tìm một thương của hai đơn thức $x^i y^j$ có một không điểm đơn tại $\infty$.
3. Hãy tính năng lượng của $u = \operatorname{Re} z^n$ trên $\mathbb{D}$.
:::

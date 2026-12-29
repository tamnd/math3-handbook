---
title: "Tìm ellipsoid"
source: content/G26-convex-geometry/09-john-ellipsoid/07-jhne-algorithm.md
source_hash: "a60975ef"
translator: agent
reviewed_by: ""
---

## Trọng số trên các điểm

Cho $p_1, \dots, p_m \in \mathbb{R}^n$ là các điểm có bao afin là $\mathbb{R}^n$, và đặt $q_i = (p_i, 1) \in \mathbb{R}^{n+1}$. Các vectơ $q_i$ sinh ra $\mathbb{R}^{n+1}$. Với các trọng số $\alpha_i > 0$ có $\sum_i \alpha_i = 1$, đặt
$$ X = \sum_i \alpha_i q_i q_i^T , \qquad \rho_i = q_i^T X^{-1} q_i , \qquad \rho = \max_i \rho_i . $$
Ma trận $X$ xác định dương. Ngoài ra $\sum_i \alpha_i \rho_i = \operatorname{tr}(X^{-1} X) = n + 1$, nên $\rho \ge n + 1$. Đặt $c = \sum_i \alpha_i p_i$ và $S = \sum_i \alpha_i (p_i - c)(p_i - c)^T$. Với ma trận $L$ có các khối $I$, $c$ ở hàng thứ nhất và $0$, $1$ ở hàng thứ hai, ta có
$$ X = L \begin{pmatrix} S & 0 \\ 0 & 1 \end{pmatrix} L^T , \qquad L^{-1} (p, 1) = (p - c, 1) . $$
Vậy $S$ xác định dương, $\det X = \det S$, và
$$ (p, 1)^T X^{-1} (p, 1) = 1 + (p - c)^T S^{-1} (p - c) . $$ {#eq:jhne-lifted}
Do đó mọi điểm nằm trong ellipsoid $E = \{ x : (x - c)^T S^{-1} (x - c) \le \rho - 1 \}$.

## Phương pháp

Phương pháp bắt đầu với $\alpha_i = 1/m$ và lặp lại một bước. Gọi $j$ là một chỉ số với $\rho_j = \rho$. Nếu $\rho \le (1 + \varepsilon)(n + 1)$, dừng lại và trả về $E$. Nếu không, đặt
$$ \varepsilon' = \frac{\rho}{n + 1} - 1 , \qquad \beta = \frac{\varepsilon'}{\rho - 1} , \qquad \alpha \leftarrow (1 - \beta) \alpha + \beta e_j . $$
Bước này chuyển trọng số đến một điểm nằm xa tâm, đo theo ellipsoid hiện tại. Vì $\varepsilon' > 0$ và $\rho - 1 = n + (n+1)\varepsilon'$, ta có $0 < \beta < 1$, và các trọng số vẫn dương. Tao, Zhang và Lu mô tả nó là phương pháp Frank-Wolfe với điểm bắt đầu của Khachiyan, và họ tìm thấy độ dài bước này trong thuật toán của Khachiyan [@taozhanglu2017]. Ta gọi nó là phương pháp Khachiyan.

::: theorem thm:jhne-khachiyan (Phương pháp Khachiyan) {lean="none: Mathlib có Matrix.det và không có ellipsoid"}
Cho $0 < \varepsilon \le 1$. Phương pháp Khachiyan dừng sau không quá $8(n+1) \log m + 64(n+1)/\varepsilon$ bước. Ellipsoid $E$ mà nó trả về chứa $p_1, \dots, p_m$, và
$$ \operatorname{vol}(E) \le \Big( 1 + \frac{(n + 1)\varepsilon}{n} \Big)^{n/2} \operatorname{vol}(\mathcal{L}) $$
với $\mathcal{L}$ là ellipsoid Löwner của bao lồi của các điểm.
:::

::: proof
*Thể tích.* Ta có $\operatorname{vol}(E) = \kappa_n (\rho - 1)^{n/2} (\det S)^{1/2}$ theo @thm:det-volume. Cho $\{ x : |Ax - b| \le 1 \}$ là một ellipsoid bao quanh các điểm, với $A$ xác định dương. Thể tích của nó là $\kappa_n / \det A$. Vì $\sum_i \alpha_i (p_i - c) = 0$,
$$ 1 \ge \sum_i \alpha_i |A p_i - b|^2 = \operatorname{tr}(A S A) + |Ac - b|^2 \ge \operatorname{tr}(ASA) . $$
Bất đẳng thức giữa trung bình cộng và trung bình nhân cho các trị riêng của $ASA$ (@thm:spectral-real, @prop:lag-am-gm) cho $(\det A)^2 \det S \le (\operatorname{tr}(ASA)/n)^n \le n^{-n}$. Vậy mọi ellipsoid bao quanh các điểm có thể tích ít nhất là $\kappa_n n^{n/2} (\det S)^{1/2}$, và $\operatorname{vol}(E) / \operatorname{vol}(\mathcal{L}) \le ((\rho - 1)/n)^{n/2}$. Khi phương pháp dừng, $\rho - 1 \le n + (n+1)\varepsilon$.

*Lượng tăng của một bước.* Đặt $X' = (1 - \beta) X + \beta q q^T$ với $q = q_j$. Với một vectơ $w$, ma trận $I + ww^T$ có trị riêng $1 + |w|^2$ trên $w$ và trị riêng $1$ trên $w^\perp$. Với $w = t^{1/2} X^{-1/2} q$ và @thm:det-product, ta có $\det(X + t qq^T) = (1 + t\rho) \det X$. Vậy $\det X' = (1 - \beta)^n (1 + \beta(\rho - 1)) \det X = (1 - \beta)^n (1 + \varepsilon') \det X$. Theo bất đẳng thức $\log(1 - \beta) \ge -\beta/(1 - \beta)$,
$$ \log \det X' - \log \det X = \log(1 + \varepsilon') + n \log(1 - \beta) \ge \log(1 + \varepsilon') - \frac{n\beta}{1 - \beta} , $$
và $1 - \beta = n(1 + \varepsilon')/(\rho - 1)$ cho $n\beta/(1 - \beta) = \varepsilon'/(1 + \varepsilon')$. Vậy vế phải là $\log(1 + \varepsilon') - \varepsilon'/(1 + \varepsilon') = g(\varepsilon')$ với $g(\varepsilon') = \int_0^{\varepsilon'} t (1 + t)^{-2} \, dt$. Do đó $g(\varepsilon') \ge \varepsilon'^2 / 8$ nếu $\varepsilon' \le 1$, và $g(\varepsilon') \ge \log 2 - 1/2 > 0.19$ nếu $\varepsilon' > 1$.

*Độ chênh.* Gọi $D$ là cận trên đúng của $\log \det X(\alpha^*)$ trên mọi bộ trọng số $\alpha^* \ge 0$ có tổng bằng $1$. Nó hữu hạn, vì các ma trận $X(\alpha^*)$ này lập thành một tập compact. Với một bộ $\alpha^*$ như vậy, ma trận $Y = X^{-1/2} X(\alpha^*) X^{-1/2}$ nửa xác định dương với $\operatorname{tr} Y = \sum_i \alpha^*_i \rho_i \le \rho$. Bất đẳng thức giữa trung bình cộng và trung bình nhân cho các trị riêng của nó cho $\det Y \le (\rho/(n+1))^{n+1}$. Vậy độ chênh $\Delta = D - \log \det X$ thỏa
$$ \Delta \le (n + 1) \log(1 + \varepsilon') \le (n + 1) \varepsilon' . $$ {#eq:jhne-gap}
Lúc bắt đầu, $X - m^{-1} q_j q_j^T$ nửa xác định dương. Với $w = X^{-1/2} q_j$, ma trận $I - m^{-1} ww^T$ cũng nửa xác định dương, nên $\rho_j = |w|^2 \le m$ và $\Delta \le (n + 1) \log m$.

*Đếm số bước.* Độ chênh không bao giờ tăng, và nó luôn ít nhất là $0$. Các bước với $\varepsilon' > 1$ làm nó giảm hơn $0.19$, nên có không quá $(n+1) \log m / 0.19 < 8(n+1) \log m$ bước như vậy. Cố định $k \ge 1$ và xét các bước với $2^{-k} < \varepsilon' \le 2^{-k+1}$. Tại bước đầu tiên trong số đó, $\Delta \le (n+1) 2^{-k+1}$ theo @eq:jhne-gap, và mỗi bước trong số đó làm $\Delta$ giảm hơn $2^{-2k}/8$. Vậy có không quá $16(n+1) 2^k$ bước như vậy. Mỗi bước có $\varepsilon' > \varepsilon$, nên chỉ các $k$ với $2^k < 2/\varepsilon$ xuất hiện, và tổng của $16(n+1)2^k$ trên các $k$ này nhỏ hơn $32(n+1) \cdot 2/\varepsilon$.
:::

Nếu $\rho$ đúng bằng $n + 1$, thì $E$ là ellipsoid Löwner. Thật vậy, $\sum_i \alpha_i \rho_i = n + 1$ buộc $\rho_i = n + 1$ với mọi $i$. Đặt $y_i = (nS)^{-1/2} (p_i - c)$. Theo @eq:jhne-lifted, $|y_i| = 1$, và các trọng số $n\alpha_i$ thỏa $\sum_i n\alpha_i y_i y_i^T = I$ và $\sum_i n\alpha_i y_i = 0$. Vậy theo @prop:jhne-lowner-test, $B$ là ellipsoid Löwner của bao lồi của các $y_i$, và ánh xạ afin $y \mapsto c + (nS)^{1/2} y$ mang $B$ đến $E$. Một ánh xạ afin khả nghịch nhân mọi thể tích với cùng một hệ số, nên nó mang ellipsoid Löwner của một tập đến ellipsoid Löwner của ảnh. Với $\varepsilon$ nhỏ, chương trình dùng các trọng số $n\alpha_i$ làm các trọng số xấp xỉ của một phân tích. Cận của @thm:jhne-khachiyan chỉ nói về thể tích của $E$, và nó không nói gì về khoảng cách từ các trọng số này đến các trọng số của một phân tích.

```go file=examples/G26/john/john.go region=khachiyan
// Khachiyan starts with equal weights and moves weight to the point
// with the largest rho_i, with the step of Section 9.7, until
// rho <= (1 + eps)(n + 1). It returns the weights, the number of steps and
// the ellipsoid of the weights with R = rho - 1, which contains all points.
// The points must not lie in one hyperplane. With maxSteps >= 0 it stops
// after at most maxSteps steps.
func Khachiyan(pts [][]float64, eps float64, maxSteps int) (
    Ellipsoid, []float64, int, error) {
    m, d := len(pts), float64(len(pts[0])+1)
    alpha := make([]float64, m)
    for i := range alpha {
        alpha[i] = 1 / float64(m)
    }
    for steps := 0; ; steps++ {
        r, err := rho(pts, alpha)
        if err != nil {
            return Ellipsoid{}, nil, steps, err
        }
        j := 0
        for i := range r {
            if r[i] > r[j] {
                j = i
            }
        }
        if r[j] <= (1+eps)*d || steps == maxSteps {
            return Shape(pts, alpha, r[j]-1), alpha, steps, nil
        }
        beta := (r[j]/d - 1) / (r[j] - 1)
        for i := range alpha {
            alpha[i] *= 1 - beta
        }
        alpha[j] += beta
    }
}
```

Với bốn điểm $(0, 0)$, $(4, 0)$, $(5, 3)$, $(1, 2)$, máy thử của chúng tôi cho các số dưới đây. @fig:jhne-khachiyan cho thấy các hình elip sau $0$, $2$ và $8$ bước. Diện tích có thể tăng trong một bước, như bước đầu tiên ở đây cho thấy; chỉ $\det X$ là phải tăng.

| số bước | $\rho$ | tâm $c$ | diện tích của $E$ | cận $((\rho - 1)/2)$ |
|---|---|---|---|---|
| 0 | 3.4815 | (2.5000, 1.2500) | 18.9460 | 1.2407 |
| 1 | 3.5316 | (2.5970, 1.1692) | 19.4752 | 1.2658 |
| 2 | 3.2091 | (2.7652, 1.2973) | 17.1482 | 1.1046 |
| 8 | 3.0705 | (2.8131, 1.2574) | 16.1289 | 1.0353 |

Hình elip Löwner được tính riêng, không bằng phương pháp này: nó là đường cônic có diện tích nhỏ nhất đi qua bốn điểm. Nó có diện tích $15.5952$ và đi qua cả bốn điểm. Vậy sau $8$ bước, thương là $16.1289/15.5952 \approx 1.0342$, nhỏ hơn cận $1.0353$. Khi chạy lâu, các trọng số dần tới khoảng $0.234$, $0.302$, $0.291$ và $0.173$, và cả bốn $\rho_i$ dần tới $3$. Với $\varepsilon = 0.001$, phương pháp dừng sau $42$ bước, trong khi cận của @thm:jhne-khachiyan vào khoảng $192{,}000$.

::: figure fig:jhne-khachiyan {fig=g26-jhne-khachiyan width=0.8}
Phương pháp Khachiyan cho bốn điểm. Các hình elip sau $0$, $2$ và $8$ bước có diện tích $18.95$, $17.15$ và $16.13$. Hình elip Löwner có diện tích $15.60$ và đi qua cả bốn điểm.
:::

::: check chk:jhne-algorithm

1. Tính $X$, $S$ và $\rho$ cho ba đỉnh $(0, 0)$, $(1, 0)$, $(0, 1)$ của tam giác, với các trọng số bằng nhau.
2. Vì sao phương pháp dừng ngay lập tức với các đỉnh của một hình vuông?
3. Cho $m = n + 1$. Chứng minh rằng $\rho_i = 1/\alpha_i$, nên phương pháp dừng ngay lập tức.
:::

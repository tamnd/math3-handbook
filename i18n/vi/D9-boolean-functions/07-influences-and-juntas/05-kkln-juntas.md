---
title: "Các junta"
source: content/D9-boolean-functions/07-influences-and-juntas/05-kkln-juntas.md
source_hash: "730fc625"
translator: agent
reviewed_by: ""
---

Định lý Friedgut ở @sec:kkln-friedgut nói rằng một hàm có tổng độ ảnh hưởng nhỏ thì gần một hàm của ít bit. Mục này định nghĩa chính xác các cụm từ “gần” và “một hàm của ít bit”. Mục này cũng tìm hàm tốt nhất của các bit cho trước và khoảng cách của nó đến $f$.

::: definition def:kkln-junta (Junta) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$ và $J \subseteq [n]$.

1. Hàm $f$ *chỉ phụ thuộc vào $J$* nếu $f(x) = f(y)$ với mọi $x$ và $y$ có $x_j = y_j$ với mỗi $j \in J$.
2. Với một số nguyên $k \ge 0$, $f$ là một **junta** của $k$ bit, hay một *$k$-junta*, nếu nó chỉ phụ thuộc vào một tập $J$ nào đó với $|J| \le k$.
3. Với $\varepsilon \ge 0$, một hàm Boole $f$ là *$\varepsilon$-gần một $k$-junta* nếu $\operatorname{dist}(f, g) \le \varepsilon$ với một $k$-junta Boole $g$ nào đó, với khoảng cách của @def:tlrn-distance.
:::

Một $0$-junta là một hằng số, và một hàm độc tài $x_i$ là một $1$-junta. Hàm $\mathrm{Tribes}_{w, s}$ là một $ws$-junta và không phải là junta của ít bit hơn, vì cả $ws$ độ ảnh hưởng của nó đều dương. Một hàm chỉ phụ thuộc vào $J$ là một hàm của các giá trị $x_j$ với $j \in J$. Ta thường viết nó như một hàm trên $\{-1, 1\}^J$.

Có hai cách kiểm tra $f$ có chỉ phụ thuộc vào $J$ hay không. Thứ nhất, điều này đúng khi và chỉ khi $\operatorname{Inf}_i[f] = 0$ với mỗi $i \notin J$. Một chiều là định nghĩa của độ ảnh hưởng. Với chiều kia, lấy $x$ và $y$ trùng nhau trên $J$. Đổi lần lượt từng tọa độ bên ngoài $J$ từ giá trị của $x$ sang giá trị của $y$. Mỗi bước đổi một bit $i \notin J$, và $\operatorname{Inf}_i[f] = \mathbb{E}[(D_i f)^2] = 0$ nghĩa là phép đổi này không bao giờ làm thay đổi $f$. Thứ hai, điều kiện này đúng khi và chỉ khi $\hat{f}(S) = 0$ với mỗi $S \not\subseteq J$. Một chiều là nhận xét của @sec:tlrn-one-norm. Chiều kia đúng vì mỗi $\chi_S$ với $S \subseteq J$ chỉ phụ thuộc vào $J$. @exr:kkln-lean-junta yêu cầu chứng minh chiều thứ nhất trong Lean. Vậy một $k$-junta có bậc không quá $k$.

## Junta tốt nhất trên các bit cho trước

Cố định $J$. Trong các hàm Boole chỉ phụ thuộc vào $J$, hàm nào gần $f$ nhất? Viết $\bar{J} = [n] \setminus J$. Theo @prop:wcub-averaging, trung bình theo các tọa độ trong $\bar{J}$ là

$$ h = \mathbb{E}_{\bar{J}} f = \sum_{S \subseteq J} \hat{f}(S) \, \chi_S , $$ {#eq:kkln-mean}

và $h$ chỉ phụ thuộc vào $J$. Giá trị $h(x)$ là trung bình của $f$ trên các điểm trùng với $x$ trên $J$. Cho $W_{\not\subseteq J}[f] = \sum_{S \not\subseteq J} \hat{f}(S)^2$ là trọng lượng bên ngoài $J$. Với một số thực $t$, đặt $\operatorname{sgn} t = 1$ nếu $t \ge 0$ và $-1$ nếu $t < 0$.

::: proposition prop:kkln-best-junta (Junta tốt nhất trên các bit cho trước) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$, cho $J \subseteq [n]$, cho $h = \mathbb{E}_{\bar{J}} f$ và cho $g = \operatorname{sgn} h$. Khi đó $g$ là hàm Boole và chỉ phụ thuộc vào $J$, và mỗi hàm Boole $g'$ chỉ phụ thuộc vào $J$ có

$$ \operatorname{dist}(f, g') \ge \operatorname{dist}(f, g) = \tfrac{1}{2} - \tfrac{1}{2} \mathbb{E}|h| . $$

Với $W = W_{\not\subseteq J}[f]$,

$$ \tfrac{1}{4} W \le \tfrac{1}{2} \big( 1 - \sqrt{1 - W} \big) \le \operatorname{dist}(f, g) \le \tfrac{1}{2} W . $$ {#eq:kkln-best-junta}
:::

::: proof
Hàm $g$ có các giá trị $\pm 1$ và chỉ phụ thuộc vào $J$, vì $h$ chỉ phụ thuộc vào $J$. Cho $g'$ là hàm Boole và chỉ phụ thuộc vào $J$. Theo @prop:wcub-distance, $\operatorname{dist}(f, g') = \frac{1}{2} - \frac{1}{2} \mathbb{E}[f g']$. Cố định các tọa độ trong $J$, và lấy trung bình theo các tọa độ trong $\bar{J}$. Thừa số $g'$ là hằng trong trung bình này, và trung bình của $f$ là $h$. Vậy $\mathbb{E}[f g'] = \mathbb{E}[h g']$. Vì $|g'| = 1$, ta có $h g' \le |h|$ tại mỗi điểm, với dấu bằng tại những điểm có $g' = \operatorname{sgn} h$ hoặc $h = 0$. Vậy $\mathbb{E}[f g'] \le \mathbb{E}|h| = \mathbb{E}[h g]$, và khẳng định thứ nhất được suy ra.

Theo @eq:kkln-mean và đẳng thức Parseval, $\mathbb{E}[h^2] = \sum_{S \subseteq J} \hat{f}(S)^2 = 1 - W$, vì tổng các trọng lượng của một hàm Boole là $1$. Các giá trị của $h$ là trung bình của các giá trị $\pm 1$, nên $|h| \le 1$ và $h^2 \le |h|$. Vậy $\mathbb{E}|h| \ge 1 - W$, và $\operatorname{dist}(f, g) \le \frac{1}{2} W$. Theo @thm:cauchy-schwarz-expectation, $\mathbb{E}|h| \le \sqrt{\mathbb{E}[h^2]} = \sqrt{1 - W}$, và điều này cho bất đẳng thức thứ hai. Bất đẳng thức thứ nhất là $\sqrt{1 - W} \le 1 - \frac{1}{2} W$, và nó đúng vì $(1 - \frac{1}{2} W)^2 = 1 - W + \frac{1}{4} W^2$.
:::

Một trường hợp hòa $h(x) = 0$ nghĩa là $f$ bằng $1$ trên một nửa số điểm trùng với $x$ trên $J$. Khi đó cả hai giá trị có thể của $g$ đều sai trên một nửa số điểm này, nên mọi cách chọn ở đó đều tốt như nhau. Quy ước $\operatorname{sgn} 0 = 1$ chỉ để $g$ là duy nhất.

Cận trên của @eq:kkln-best-junta là một đẳng thức khi $h$ chỉ có các giá trị $-1$, $0$ và $1$, vì khi đó $|h| = h^2$. Cận dưới $\frac{1}{4} W$ cho thấy trọng lượng bên ngoài $J$ là đại lượng đo đúng: $W_{\not\subseteq J}[f]$ nằm giữa $2 \operatorname{dist}(f, g)$ và $4 \operatorname{dist}(f, g)$. Trọng lượng $W_{\not\subseteq J}[f] = \mathbb{E}[(f - h)^2]$ là bình phương của một khoảng cách $L^2$. Với các hàm Boole $f$ và $g$, $\mathbb{E}[(f - g)^2] = 4 \operatorname{dist}(f, g)$, vì $(f - g)^2$ bằng $4$ tại những điểm hai hàm khác nhau và bằng $0$ tại các điểm khác.

## Một ví dụ chi tiết

Cho $f$ trên $\{-1, 1\}^4$ bằng $\mathrm{Maj}(x_2, x_3, x_4)$ nếu $x_1 = 1$, và bằng $x_2$ nếu $x_1 = -1$. Ở đây $x_1$ chọn một hàm đa số hoặc một hàm độc tài. Đây không phải là hàm chọn của @ex:wcub-selector. Với $\mathrm{Maj}(x_2, x_3, x_4) = \frac{1}{2}(x_2 + x_3 + x_4 - x_2 x_3 x_4)$,

$$ \begin{aligned} f &= \tfrac{1 + x_1}{2} \, \mathrm{Maj}(x_2, x_3, x_4) + \tfrac{1 - x_1}{2} \, x_2 \\ &= \tfrac{1}{4} \big( 3 x_2 + x_3 + x_4 - x_1 x_2 + x_1 x_3 + x_1 x_4 - x_2 x_3 x_4 - x_1 x_2 x_3 x_4 \big) . \end{aligned} $$

Các độ ảnh hưởng là $\frac{1}{4}$, $\frac{3}{4}$, $\frac{1}{4}$ và $\frac{1}{4}$, và $\mathbf{I}[f] = \frac{3}{2}$. Chẳng hạn, $x_1$ là một tọa độ then chốt khi và chỉ khi $\mathrm{Maj}(x_2, x_3, x_4) \ne x_2$, tức là khi $x_3 = x_4 = -x_2$.

Lấy $J = \{1, 2\}$. Theo @eq:kkln-mean, $h = \frac{3}{4} x_2 - \frac{1}{4} x_1 x_2$. Vậy $h = \frac{1}{2} x_2$ nếu $x_1 = 1$, và $h = x_2$ nếu $x_1 = -1$. Khi đó $g = x_2$, $\mathbb{E}|h| = \frac{3}{4}$ và $\operatorname{dist}(f, g) = \frac{1}{8}$. Trọng lượng bên ngoài $J$ là $W = 1 - \frac{9}{16} - \frac{1}{16} = \frac{3}{8}$. Vậy @eq:kkln-best-junta trở thành $0.094 \le 0.105 \le \frac{1}{8} \le 0.1875$.

Hàm tốt nhất của các bit trong $\{1, 2\}$ không dùng $x_1$, tức là bit làm nhiệm vụ chọn. Chương trình `BestJunta` của mã nguồn tìm hàm tốt nhất của mỗi cặp:

| $J$ | $\{1, 2\}$ | $\{2, 3\}$ | $\{2, 4\}$ | $\{1, 3\}$ | $\{1, 4\}$ | $\{3, 4\}$ |
| --- | --- | --- | --- | --- | --- | --- |
| khoảng cách nhỏ nhất | $\frac{1}{8}$ | $\frac{1}{8}$ | $\frac{1}{8}$ | $\frac{3}{8}$ | $\frac{3}{8}$ | $\frac{3}{8}$ |

Với $J = \{1\}$, ta có $h = \hat{f}(\emptyset) = 0$, một trường hợp hòa tại mỗi điểm, và khoảng cách là $\frac{1}{2}$ với cả hai hằng số. Với $k = 1, 2, 3$, $k$-junta tốt nhất có khoảng cách $\frac{1}{8}$, nhờ $g = x_2$, và với $k = 4$ khoảng cách là $0$. Vậy các bit thêm vào chỉ có ích khi có đủ tất cả các bit đó. Với $J = \{1, 2, 3\}$, hàm $h$ có các giá trị $-1$, $0$ và $1$, và $\operatorname{dist}(f, g) = \frac{1}{8} = \frac{1}{2} W$, nên ở đó cận trên của @eq:kkln-best-junta là một đẳng thức.

```go file=examples/D9/kkl/kkl.go region=best-junta
sum := make(map[int]int64) // 2^(n - |J|) E[f | x_J] for each value x & j of the bits in J
for x, y := range v {
    sum[x&j] += y
}
g := make([]int64, len(v))
wrong := 0
for x, y := range v {
    g[x] = 1
    if sum[x&j] < 0 {
        g[x] = -1
    }
    if g[x] != y {
        wrong++
    }
}
return wrong, g
```

Chương trình cộng các giá trị của $f$ trên mỗi lớp các điểm trùng nhau trên $J$, được $2^{n - |J|} h$, rồi lấy dấu.

## Junta và việc học

Một $k$-junta có bậc không quá $k$, nên nó là $0$-tập trung đến bậc $k$ theo nghĩa của @def:tlrn-concentration. Do đó thuật toán bậc thấp của @thm:tlrn-low-degree học được nó, như @sec:tlrn-one-norm đã nhận xét. Một hàm $\varepsilon$-gần một $k$-junta $g$ có $\mathbb{E}[(f - g)^2] \le 4 \varepsilon$, nên trọng lượng của nó ở các bậc lớn hơn $k$ không vượt quá $4 \varepsilon$. Thật vậy, trọng lượng của $f - g$ ở các bậc lớn hơn $k$ bằng trọng lượng của $f$ ở các bậc đó, và nó không vượt quá $\mathbb{E}[(f - g)^2]$. Định lý Friedgut cho một hàm $g$ như vậy với mỗi $f$ có tổng độ ảnh hưởng nhỏ.

::: check chk:kkln-juntas

1. $\mathrm{Maj}_3$ có phải là một $2$-junta không? Tìm $1$-junta tốt nhất của nó và khoảng cách.
2. Trong @prop:kkln-best-junta, tại sao $\mathbb{E}[f g'] = \mathbb{E}[h g']$?
3. Với $J = \emptyset$, $h$, $g$ và khoảng cách là gì? So sánh với @eq:kkln-best-junta.
:::

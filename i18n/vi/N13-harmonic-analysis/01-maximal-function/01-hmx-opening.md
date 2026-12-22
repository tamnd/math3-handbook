---
title: "Trung bình lớn nhất"
source: content/N13-harmonic-analysis/01-maximal-function/01-hmx-opening.md
source_hash: "66f9a962"
translator: agent
reviewed_by: ""
---

Với $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, [[hardy-littlewood-maximal-function|hàm cực đại]] của N6 là
$$ Mf(x) = \sup_{r > 0} \frac{1}{|B_r(x)|} \int_{B_r(x)} |f(y)| \, dy . $$ {#eq:hmx-centred}
Các hình cầu của nó có tâm tại $x$. Nếu $x$ được phép nằm ở bất kỳ chỗ nào bên trong hình cầu, ta có hàm cực đại không tâm
$$ \widetilde{M}f(x) = \sup_{B \ni x} \frac{1}{|B|} \int_{B} |f(y)| \, dy , $$ {#eq:hmx-uncentred}
ở đó $B$ chạy qua các hình cầu mở chứa $x$. Cận trên đúng thứ hai lấy trên nhiều hình cầu hơn, nên $Mf \le \widetilde{M}f$. Theo chiều ngược lại, một hình cầu $B$ bán kính $r$ chứa $x$ thì nằm trong $B_{2r}(x)$, có độ đo $2^n |B|$. Vậy
$$ Mf(x) \le \widetilde{M}f(x) \le 2^n Mf(x) . $$ {#eq:hmx-two-means}

## Khối

Cho $n = 1$ và $f = 1_{[0, 1]}$. Cho $x > 1$. Khoảng $(x - r, x + r)$ gặp khối khi $r > x - 1$. Với $x - 1 < r \le x$, trung bình là $\frac12 - \frac{x - 1}{2r}$, và số này tăng theo $r$. Với $r \ge x$ nó là $\frac{1}{2r}$, và số này giảm. Vậy $r = x$ là bán kính tốt nhất, và $Mf(x) = \frac{1}{2x}$. Với $0 < x < 1$ một khoảng ngắn nằm trong khối, nên $Mf(x) = 1$. Theo tính đối xứng, $Mf(x) = Mf(1 - x)$.

Cho $\alpha < \frac12$. Với $x > 1$ ta có $Mf(x) > \alpha$ đúng khi $x < \frac{1}{2\alpha}$. Cùng với phần đối xứng, tập $\{Mf > \alpha\}$ là khoảng từ $1 - \frac{1}{2\alpha}$ đến $\frac{1}{2\alpha}$, có độ dài $\frac1\alpha - 1$.

Với hàm không tâm và $x > 1$, một khoảng chứa $x$ và có một phần độ dài $s \le 1$ nằm trong khối thì dài hơn $x - 1 + s$. Tỉ số $\frac{s}{x - 1 + s}$ tăng theo $s$, nên cận trên đúng là $\frac1x$. Các khoảng $(0, x + \varepsilon)$ tiến gần tới nó. Vậy $\widetilde{M}f(x) = \frac1x$ với $x > 1$, và $|\{\widetilde{M}f > \alpha\}| = \frac2\alpha - 1$ với $0 < \alpha < 1$. Tại $\alpha = \frac14$ hai độ dài là $3$ và $7$, như trong @fig:hmx-opening.

## Khối cho thấy điều gì

Chuẩn của khối trong $L^1$ là $1$. Vậy một [[weak-type-inequality|bất đẳng thức kiểu yếu]] $|\{Mf > \alpha\}| \le \frac{C}{\alpha} \lVert f \rVert_1$ cần $C \ge 1$ với các khoảng có tâm $x$, và $C \ge 2$ với mọi khoảng. Ta sẽ chứng minh rằng $2$ là đủ với mọi khoảng. Với các khoảng có tâm $x$, hằng số tốt nhất cũng đã biết, và nó là một số kỳ lạ: @exr:hmx-melas.

Ở đây tích phân của $Mf$ trên đường thẳng là vô hạn. Theo @prop:ldiff-maximal-not-integrable điều này xảy ra với mỗi $f \ne 0$. Vậy $M$ không đưa một $f \ne 0$ nào của $L^1$ vào $L^1$.

Ba câu hỏi dẫn dắt cả chương.

1. *Những trung bình nào?* Các hình lập phương, các hình lập phương nhị phân, các hình chữ nhật hay một nhân giảm có thay được các hình cầu không?
2. *Độ đo nào?* Chứng minh của N6 và @eq:hmx-two-means dùng $|B_{2r}| = 2^n |B_r|$, còn một độ đo tổng quát không có tính chất nào như vậy.
3. *Còn lại gì tại $p = 1$?* Chặn yếu vẫn còn, nhưng với những $f$ nào thì $Mf$ khả tích trên một hình cầu?

::: check chk:hmx-opening
1. Tìm $Mf(x)$ và $\widetilde{M}f(x)$ tại $x = 5$ với $f = 1_{[0, 1]}$.
2. Cho $f = 1_{[0, 1]}$. Với những $x$ nào thì $Mf(x) = f(x)$?
3. Cho $g(x) = f(rx)$ với $r > 0$. Biểu diễn $Mg$ qua $Mf$. Chặn yếu cho $f$ nói gì về $g$?
:::

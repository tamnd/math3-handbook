---
title: "Bất đẳng thức Poincaré"
source: content/D9-boolean-functions/02-influences/04-infl-poincare.md
source_hash: "b90204ad"
translator: agent
reviewed_by: ""
---

Một hàm hằng có phương sai $0$ và tổng độ ảnh hưởng $0$. Một hàm có giá trị thay đổi phải có một tọa độ nào đó làm giá trị của nó thay đổi. **Bất đẳng thức Poincaré trên hình lập phương Boole** nói rõ mức độ: tổng độ ảnh hưởng ít nhất bằng phương sai.

::: theorem thm:infl-poincare (Bất đẳng thức Poincaré) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Với mỗi $f \colon \{-1, 1\}^n \to \mathbb{R}$,

$$ \operatorname{Var}(f) \le \mathbf{I}[f] , $$

và dấu bằng xảy ra khi và chỉ khi $\deg f \le 1$. Nếu $f$ là hàm Boole thì có một tọa độ $i$ với $\operatorname{Inf}_i[f] \ge \operatorname{Var}(f) / n$.
:::

::: proof
Theo @prop:wcub-mean-variance và @prop:infl-fourier,

$$ \operatorname{Var}(f) = \sum_{S \ne \emptyset} \hat{f}(S)^2 \le \sum_{S \ne \emptyset} |S| \, \hat{f}(S)^2 = \mathbf{I}[f] . $$

Hiệu của hai vế là $\sum_{|S| \ge 2} (|S| - 1) \hat{f}(S)^2$. Mỗi số hạng ít nhất bằng $0$, và số hạng của $S$ là dương khi $\hat{f}(S) \ne 0$. Vậy hiệu bằng $0$ khi và chỉ khi $\hat{f}(S) = 0$ với mọi $|S| \ge 2$, tức là khi $\deg f \le 1$. Cuối cùng, số lớn nhất trong $n$ số ít nhất bằng trung bình của chúng, nên $\max_i \operatorname{Inf}_i[f] \ge \mathbf{I}[f] / n \ge \operatorname{Var}(f) / n$.
:::

Khẳng định cuối cùng cũng đúng với $f$ thực. Một hàm Boole công bằng có $\mathbb{E}[f] = 0$ và $\operatorname{Var}(f) = 1$. Vậy mỗi quy tắc bỏ phiếu công bằng cho một người bỏ phiếu nào đó độ ảnh hưởng ít nhất là $\frac{1}{n}$, và tổng độ ảnh hưởng của nó ít nhất là $1$. Hàm độc tài $x_1$ có $\mathbf{I} = 1$, nên cận $\mathbf{I}[f] \ge 1$ là chặt. Nhưng hàm độc tài có một độ ảnh hưởng bằng $1$ và mọi độ ảnh hưởng khác bằng $0$. Cận $\operatorname{MaxInf}[f] \ge \frac{1}{n}$ thì còn rất xa mới chặt: không hàm công bằng nào trên $5$ bit xuống dưới $\frac{3}{8}$ (@exr:infl-balanced-search), và Chương 7 chứng minh rằng bậc đúng là $\ln n / n$.

Với $f$ là hàm Boole, trường hợp dấu bằng rất hẹp. Một hàm Boole có bậc không quá $1$ là một hằng số, một hàm độc tài $x_i$ hoặc phủ định $-x_i$ của nó (@exr:infl-mean-zero). Với các hàm thực thì có nhiều hơn hẳn, chẳng hạn $(x_1 + x_2) / \sqrt{2}$.

## Một chứng minh bằng đường đi

Với các hàm Boole, chứng minh thứ hai chỉ dùng các cạnh của hình lập phương: nếu giá trị thay đổi giữa hai điểm ngẫu nhiên thì nó phải thay đổi trên một cạnh nào đó của một đường đi giữa hai điểm ấy.

Cho $x$ và $y$ là hai điểm độc lập, cùng có phân phối đều. Với $f$ là hàm Boole, $(f(x) - f(y))^2$ bằng $4$ khi $f(x) \ne f(y)$ và bằng $0$ trong trường hợp ngược lại. Trung bình của nó là $\mathbb{E}[f(x)^2] - 2 \, \mathbb{E}[f(x)] \, \mathbb{E}[f(y)] + \mathbb{E}[f(y)^2] = 2 \operatorname{Var}(f)$. Vậy

$$ \operatorname{Var}(f) = 2 \Pr[f(x) \ne f(y)] . $$ {#eq:infl-two-points}

Bây giờ hãy đi từ $x$ đến $y$, mỗi lần một tọa độ. Với $0 \le i \le n$, gọi $z^{(i)}$ là điểm có $i$ tọa độ đầu của $y$ và các tọa độ còn lại của $x$:

$$ z^{(i)} = (y_1, \dots, y_i, x_{i+1}, \dots, x_n) . $$

Vậy $z^{(0)} = x$ và $z^{(n)} = y$. Hai điểm $z^{(i-1)}$ và $z^{(i)}$ chỉ có thể khác nhau ở tọa độ $i$.

::: example ex:infl-path-square (Đường đi trên một hình vuông)
Lấy $f = \mathrm{AND}_2$, hàm chỉ có giá trị $-1$ tại $(-1, -1)$. Hai điểm $x$ và $y$ có giá trị khác nhau khi một điểm là $(-1, -1)$ và điểm kia thì không: $\Pr[f(x) \ne f(y)] = 2 \cdot \frac{1}{4} \cdot \frac{3}{4} = \frac{3}{8}$. Còn $\operatorname{Var}(f) = 4 \cdot \frac{1}{4} \cdot \frac{3}{4} = \frac{3}{4}$, tức là $2 \cdot \frac{3}{8}$, đúng như @eq:infl-two-points nói. Với $x = (1, 1)$ và $y = (-1, -1)$, đường đi trong @fig:infl-path là $(1, 1)$, $(-1, 1)$, $(-1, -1)$. Giá trị chỉ thay đổi ở bước thứ hai. Mỗi bước làm thay đổi giá trị với xác suất $\frac{1}{2} \operatorname{Inf}_i[f] = \frac{1}{4}$. Tổng của hai bước là $\frac{1}{2}$, lớn hơn $\frac{3}{8}$, vì có những cặp làm giá trị thay đổi hai lần.
:::

::: figure fig:infl-path {fig=d9-infl-path width=0.5}
Hình vuông $\{-1, 1\}^2$ với $\mathrm{AND}_2$: đỉnh $(-1, -1)$ được tô kín. Các mũi tên là đường đi $x = z^{(0)}$, $z^{(1)}$, $z^{(2)} = y$ từ $x = (1, 1)$ đến $y = (-1, -1)$. Giá trị thay đổi ở bước thứ hai, bước đi theo một trong hai cạnh đậm có hai giá trị.
:::

::: proof (Chứng minh thứ hai của @thm:infl-poincare, với $f$ là hàm Boole)
Nếu $f(x) \ne f(y)$ thì $f(z^{(i-1)}) \ne f(z^{(i)})$ với một $i$ nào đó, vì các giá trị không thể bằng nhau dọc theo cả đường đi mà lại khác nhau ở hai đầu. Theo cận hợp,

$$ \Pr[f(x) \ne f(y)] \le \sum_{i=1}^n \Pr\big[ f(z^{(i-1)}) \ne f(z^{(i)}) \big] . $$

Cố định $i$ và đặt $z = z^{(i-1)}$. Các tọa độ của nó là $y_1, \dots, y_{i-1}, x_i, \dots, x_n$, nên điểm $z$ có phân phối đều, và $y_i$ độc lập với $z$. Nếu $y_i = x_i$ thì $z^{(i)} = z$. Nếu $y_i \ne x_i$ thì $z^{(i)} = z^{\oplus i}$. Khi biết $z$, trường hợp thứ hai có xác suất $\frac{1}{2}$. Vậy

$$ \Pr\big[ f(z^{(i-1)}) \ne f(z^{(i)}) \big] = \frac{1}{2} \Pr_z\big[ f(z) \ne f(z^{\oplus i}) \big] = \frac{1}{2} \operatorname{Inf}_i[f] . $$

Cùng với @eq:infl-two-points, $\operatorname{Var}(f) = 2 \Pr[f(x) \ne f(y)] \le \sum_i \operatorname{Inf}_i[f] = \mathbf{I}[f]$.
:::

Vì sao chứng minh này cần $f$ là hàm Boole? Với $f$ thực, cùng đường đi đó cho $f(x) - f(y) = \sum_i \big( f(z^{(i-1)}) - f(z^{(i)}) \big)$. Cận hợp không có dạng tương tự cho bình phương của một tổng. Bất đẳng thức Cauchy-Schwarz cho $(f(x) - f(y))^2 \le n \sum_i \big( f(z^{(i-1)}) - f(z^{(i)}) \big)^2$. Trung bình của số hạng thứ $i$ là $\frac{1}{2} \mathbb{E}[(2 D_i f)^2] = 2 \operatorname{Inf}_i[f]$, theo cùng lập luận như trong chứng minh. Vậy đường đi chỉ cho $\operatorname{Var}(f) \le n \, \mathbf{I}[f]$, tức là mất một thừa số $n$. Chứng minh cho hàm Boole tránh được điều này, vì biến cố “giá trị thay đổi ở đâu đó” đếm mỗi cặp $(x, y)$ một lần, dù có bao nhiêu bước làm thay đổi giá trị. Chứng minh bằng các hệ số không mất gì như vậy với bất kỳ $f$ nào.

::: check chk:infl-poincare

1. Tìm $\operatorname{Var}(f)$ và $\mathbf{I}[f]$ với $f = \mathrm{AND}_3$. Hai vế cách nhau bao nhiêu?
2. Với những $c$ nào thì $\operatorname{Var}(f) = \mathbf{I}[f]$, khi $f = x_1 + c \, x_1 x_2$?
3. Một hàm Boole $f$ trên $10$ bit có $\Pr[f = -1] = \frac{1}{10}$. @thm:infl-poincare nói gì về độ ảnh hưởng lớn nhất của nó?
:::

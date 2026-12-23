---
title: "Mỗi lần một số hạng"
source: content/P8-high-dimensional-probability/07-matrix-concentration/04-mci-ahlswede-winter.md
source_hash: "c7bf66c7"
translator: agent
reviewed_by: ""
---

Bất đẳng thức Golden-Thompson cho một cận đầu tiên của mômen mũ của một tổng. Ta cần thêm một kết quả nữa. Với các ma trận nửa xác định dương $P$ và $Q$
$$ 0 \le \operatorname{tr}(PQ) \le \lVert Q \rVert \operatorname{tr} P , $$ {#eq:mci-trace-norm}
theo phần 4 của @lem:mci-order-rules, vì $0 \preceq Q \preceq \lVert Q \rVert I$.

::: theorem thm:mci-ahlswede-winter (Ahlswede và Winter) {lean="none: dựa trên bất đẳng thức Golden-Thompson"}
Cho $X_1, \ldots, X_N$ là các ma trận ngẫu nhiên đối xứng $n \times n$ độc lập sao cho các phần tử của mỗi $e^{X_i}$ đều khả tích. Khi đó
$$ \mathbb{E} \operatorname{tr} \exp\Big( \sum_{i=1}^N X_i \Big) \le n \prod_{i=1}^N \lVert \mathbb{E} e^{X_i} \rVert . $$ {#eq:mci-ahlswede-winter}
:::

::: proof
Đặt $S_k = X_1 + \cdots + X_k$ và $S_0 = 0$. Theo @thm:mci-golden-thompson, $\operatorname{tr} e^{S_k} \le \operatorname{tr}(e^{S_{k-1}} e^{X_k})$, và vế phải ít nhất là $0$. Các ma trận $S_{k-1}$ và $X_k$ độc lập. Vậy theo định lý Tonelli (@thm:fub-tonelli), ta có thể lấy kỳ vọng theo $X_k$ trước, với một giá trị cố định của $S_{k-1}$. Vết là tuyến tính theo $e^{X_k}$, và @eq:mci-trace-norm cho
$$ \mathbb{E} \operatorname{tr} e^{S_k} \le \mathbb{E} \operatorname{tr}\big( e^{S_{k-1}} \, \mathbb{E} e^{X_k} \big) \le \lVert \mathbb{E} e^{X_k} \rVert \, \mathbb{E} \operatorname{tr} e^{S_{k-1}} . $$
Dùng bất đẳng thức này với $k = N, \ldots, 1$. Cuối cùng, $\operatorname{tr} e^{S_0} = \operatorname{tr} I = n$.
:::

Xét các dấu ngẫu nhiên và $X_i = \lambda \varepsilon_i A_i$. Kỳ vọng $\mathbb{E} e^{X_i} = \cosh(\lambda A_i)$ có chuẩn không vượt quá $e^{\lambda^2 \lVert A_i \rVert^2/2}$, vì $\cosh x \le e^{x^2/2}$ với mọi số $x$. Nếu các $A_i$ không đồng thời bằng $0$ thì @prop:mci-laplace với $\lambda = t / \sum_i \lVert A_i \rVert^2$ cho
$$ \mathbb{P}\Big( \Big\lVert \sum_i \varepsilon_i A_i \Big\rVert \ge t \Big) \le 2n \exp\Big( - \frac{t^2}{2 \sum_i \lVert A_i \rVert^2} \Big) \qquad (t > 0) . $$ {#eq:mci-aw-signs}

Đây là bất đẳng thức Hoeffding với các số $\lVert A_i \rVert$ và thêm nhân tử $n$. Nhưng tham số $\sum_i \lVert A_i \rVert^2$ thường quá lớn.

::: example ex:mci-aw-loss (Mất một nhân tử $n$)
Đặt $N = n$ và $A_i = e_i e_i^{\mathsf T}$. Khi đó $\sum_i \lVert A_i \rVert^2 = n$, và @eq:mci-aw-signs chỉ cho thông tin với những $t$ có cỡ ít nhất là $\sqrt{n \log n}$. Giá trị đúng là $\lVert \sum_i \varepsilon_i A_i \rVert = 1$. Ma trận $\sum_i A_i^2 = I$ có chuẩn $1$.
:::

Trong bước $k$ của chứng minh, chuẩn của $\mathbb{E} e^{X_k}$ ứng với hướng xấu nhất đối với $X_k$. Trong ví dụ trên, mỗi số hạng có một hướng riêng, và chứng minh cộng các trường hợp xấu nhất lại như thể chúng xảy ra cùng một lúc. Số $\prod_i \lVert \mathbb{E} e^{X_i} \rVert$ là $\exp\big( \sum_i \lambda_{\max}(\log \mathbb{E} e^{X_i}) \big)$. Ta muốn có giá trị riêng lớn nhất của tổng, thay cho tổng của các giá trị riêng lớn nhất:
$$ \mathbb{E} \operatorname{tr} \exp\Big( \sum_i X_i \Big) \le \operatorname{tr} \exp\Big( \sum_i \log \mathbb{E} e^{X_i} \Big) . $$ {#eq:mci-wish}
Với $N = 1$, đây là một đẳng thức. Với $N = 2$, bất đẳng thức Golden-Thompson cho cận $\operatorname{tr}\big( \mathbb{E} e^{X_1} \, \mathbb{E} e^{X_2} \big)$. Cũng theo bất đẳng thức đó, số này lớn hơn hoặc bằng vế phải của @eq:mci-wish, chứ không phải nhỏ hơn hoặc bằng. Vậy @eq:mci-wish cần một ý tưởng mới.

::: check chk:mci-ahlswede-winter
1. Hãy tính cả hai vế của @eq:mci-ahlswede-winter với $N = 1$ và $X_1 = 0$.
2. Cho $X_1, \ldots, X_N$ là các ma trận đường chéo độc lập. Bạn được cận nào cho $\mathbb{E} \operatorname{tr} \exp(\sum_i X_i)$ mà không cần bất đẳng thức ma trận nào?
3. Vì sao các phần tử của $e^{X_i}$ phải khả tích để vế phải của @eq:mci-ahlswede-winter có nghĩa?
:::

---
title: "Một đường nối hai vectơ Gauss"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/02-gcp-interpolation.md
source_hash: "9988af83"
translator: agent
reviewed_by: ""
---

Ta muốn so sánh $\mathbb{E} f(X)$ và $\mathbb{E} f(Y)$ với hai vectơ Gauss quy tâm trong $\mathbb{R}^n$. Ta nối hai vectơ này bằng một đường gồm các vectơ Gauss và tính đạo hàm của kỳ vọng dọc theo đường đó. Các hàm số và các đạo hàm của chúng không được tăng quá nhanh. Ta nói rằng $f : \mathbb{R}^n \to \mathbb{R}$ *tăng vừa phải* nếu $\lvert f(x) \rvert \le a e^{b \lvert x \rvert}$ với mọi $x$, trong đó $a$ và $b$ là các hằng số. Khi đó $f(X)$ khả tích với mọi vectơ Gauss $X$, vì $e^{b \lvert X \rvert} \le \prod_i (e^{b X_i} + e^{-b X_i})$ có kỳ vọng hữu hạn.

Công cụ đầu tiên là **tích phân từng phần Gauss**. Công cụ này thay một nhân tử $X_i$ bằng các đạo hàm.

::: lemma lem:gcp-parts (Tích phân từng phần Gauss) {lean="none: Mathlib có tích phân từng phần trên đường thẳng, nhưng không có công thức này cho vectơ Gauss"}
Cho $X$ là một vectơ Gauss quy tâm trong $\mathbb{R}^n$ có ma trận hiệp phương sai $\Sigma$. Cho $f : \mathbb{R}^n \to \mathbb{R}$ khả vi liên tục, và giả sử $f$ cùng các đạo hàm riêng cấp $1$ của $f$ tăng vừa phải. Khi đó với mỗi $i$
$$ \mathbb{E} [ X_i f(X) ] = \sum_{j=1}^n \Sigma_{ij} \, \mathbb{E} \, \partial_j f(X) . $$ {#eq:gcp-parts}
:::

Với một biến chuẩn tắc, khẳng định là $\mathbb{E} g f(g) = \mathbb{E} f'(g)$. Hàm mật độ $\varphi(x) = e^{-x^2/2}/\sqrt{2\pi}$ có $\varphi'(x) = -x \varphi(x)$, nên đây chính là tích phân từng phần. @exr:gcp-parts đi từ trường hợp này đến mọi $\Sigma$. Ma trận $\Sigma$ có thể suy biến, và khi đó $X$ không có hàm mật độ trên $\mathbb{R}^n$. Vì vậy, chứng minh không dùng hàm mật độ của $X$.

Bây giờ cho $X$ và $Y$ là hai vectơ Gauss quy tâm độc lập trong $\mathbb{R}^n$, có các ma trận hiệp phương sai $\Sigma^X$ và $\Sigma^Y$. Với $0 \le u \le 1$, ta đặt
$$ Z_u = \sqrt u \, X + \sqrt{1 - u} \; Y . $$ {#eq:gcp-path}
Đây là một vectơ Gauss quy tâm có ma trận hiệp phương sai $u \Sigma^X + (1 - u) \Sigma^Y$. Đường này đi từ $Z_0 = Y$ đến $Z_1 = X$, như trong @fig:gcp-path. Việc nghiên cứu $\mathbb{E} f(Z_u)$ như một hàm của $u$ được gọi là **phép nội suy Gauss**.

::: figure fig:gcp-path {fig=p8-gcp-path width=1.0 panels=4}
Cùng $300$ mẫu của $Z_u = \sqrt u \, X + \sqrt{1-u} \; Y$ với $u = 0$, $\frac13$, $\frac23$ và $1$. Các tọa độ của $Y$ và của $X$ có phương sai $1$, và có hệ số tương quan lần lượt là $-0.6$ và $0.9$. Các elip có phương trình $\langle z, \Sigma_u^{-1} z \rangle = 4$, trong đó $\Sigma_u$ là ma trận hiệp phương sai của $Z_u$.
:::

::: lemma lem:gcp-interpolation (Phép nội suy Gauss) {lean="none: không có trong Mathlib"}
Cho $f : \mathbb{R}^n \to \mathbb{R}$ khả vi liên tục hai lần, và giả sử $f$ cùng các đạo hàm riêng cấp $1$ và cấp $2$ của $f$ tăng vừa phải. Khi đó $\phi(u) = \mathbb{E} f(Z_u)$ liên tục trên $[0, 1]$ và khả vi trên $(0, 1)$, với
$$ \phi'(u) = \frac12 \sum_{i,j=1}^n \big( \Sigma^X_{ij} - \Sigma^Y_{ij} \big) \, \mathbb{E} \, \partial_i \partial_j f(Z_u) . $$ {#eq:gcp-interpolation}
:::

::: proof
Với mọi $u$, ta có $\lvert f(Z_u) \rvert \le a e^{b(\lvert X \rvert + \lvert Y \rvert)}$, và cận này khả tích. Vậy $\phi$ liên tục theo định lý hội tụ bị trội (@thm:mct-dominated).

Cho $0 < \delta < \frac12$ và $\delta < u < 1 - \delta$. Quy tắc dây chuyền cho
$$ \frac{d}{du} f(Z_u) = \sum_{i=1}^n \partial_i f(Z_u) \Big( \frac{X_i}{2 \sqrt u} - \frac{Y_i}{2 \sqrt{1 - u}} \Big) . $$ {#eq:gcp-chain}
Giá trị tuyệt đối của vế phải không vượt quá $C_\delta \, e^{b'(\lvert X \rvert + \lvert Y \rvert)}$ với các hằng số không phụ thuộc vào $u$. Vậy ta được phép lấy đạo hàm bên trong kỳ vọng (@thm:mct-parameter-derivative), và $\phi'(u)$ là kỳ vọng của vế phải trong @eq:gcp-chain.

Cặp $(X, Y)$ là một vectơ Gauss quy tâm trong $\mathbb{R}^{2n}$, và $\mathbb{E} X_i Y_j = 0$. Áp dụng @lem:gcp-parts cho cặp này và cho hàm $(x, y) \mapsto \partial_i f(\sqrt u \, x + \sqrt{1 - u} \; y)$. Đạo hàm của hàm này theo $x_j$ là $\sqrt u \, \partial_j \partial_i f$, còn đạo hàm theo $y_j$ là $\sqrt{1 - u} \; \partial_j \partial_i f$. Vậy
$$ \mathbb{E} X_i \, \partial_i f(Z_u) = \sqrt u \sum_j \Sigma^X_{ij} \, \mathbb{E} \, \partial_i \partial_j f(Z_u) , \qquad \mathbb{E} Y_i \, \partial_i f(Z_u) = \sqrt{1 - u} \sum_j \Sigma^Y_{ij} \, \mathbb{E} \, \partial_i \partial_j f(Z_u) . $$
Thay hai đẳng thức này vào kỳ vọng của @eq:gcp-chain. Các căn bậc hai được khử, và ta được @eq:gcp-interpolation.
:::

Công thức này đưa một phép so sánh về một câu hỏi về dấu. Nếu với mỗi cặp $(i, j)$, các số $\Sigma^X_{ij} - \Sigma^Y_{ij}$ và $\partial_i \partial_j f$ cùng dấu thì $\phi$ tăng, và $\mathbb{E} f(Y) \le \mathbb{E} f(X)$ (@thm:mean-value). Ba mục tiếp theo chọn $f$.

::: check chk:gcp-interpolation
1. Hãy tính $\mathbb{E} g^4$ với $g \sim N(0, 1)$ bằng @eq:gcp-parts.
2. Cho $f$ là một hàm lồi thỏa mãn các giả thiết của @lem:gcp-interpolation, và cho $\Sigma^X - \Sigma^Y$ nửa xác định dương. Trong hai số $\mathbb{E} f(X)$ và $\mathbb{E} f(Y)$, số nào lớn hơn?
:::

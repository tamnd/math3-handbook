---
title: Đạo hàm riêng liên tục
source: content/N2-multivariable-calculus/04-total-derivative/05-tot-c1.md
source_hash: "ff18e4ef"
translator: agent
reviewed_by: ""
---

Định nghĩa đạo hàm toàn phần đòi hỏi một giới hạn trên mọi hướng cùng một lúc, và thường khó kiểm tra bằng tay. Các đạo hàm riêng dễ tính, nhưng theo @sec:tot-not-enough sự tồn tại của chúng là chưa đủ. Mục này cho thấy tính liên tục của chúng là đủ.

::: definition def:class-c1-rn (Lớp $C^1$)
Một ánh xạ $\mathbf{f} \colon U \to \mathbb{R}^m$ thuộc lớp $C^1$ trên $U$, hay là một **ánh xạ khả vi liên tục**, nếu mọi đạo hàm riêng $\partial_j f_i$ tồn tại tại mọi điểm của $U$ và liên tục trên $U$. Ta viết $C^1(U)$ cho tập các ánh xạ này.
:::

::: lean def:class-c1-rn
:::

::: theorem thm:c1-implies-differentiable (Đạo hàm riêng liên tục cho đạo hàm)
Cho $\mathbf{f} \colon U \to \mathbb{R}^m$ thuộc lớp $C^1$ trên $U$. Khi đó $\mathbf{f}$ khả vi tại mọi điểm $\mathbf{a}$ của $U$, và $D\mathbf{f}(\mathbf{a})\mathbf{h} = J_{\mathbf{f}}(\mathbf{a})\mathbf{h}$.
:::

::: lean thm:c1-implies-differentiable
:::

Ý tưởng của chứng minh là đi từ $\mathbf{a}$ tới $\mathbf{a} + \mathbf{h}$ dọc theo các trục, mỗi lần một tọa độ, như trong @fig:tot-c1-proof-path. Trên mỗi đoạn của đường đi chỉ có một tọa độ thay đổi, nên định lý giá trị trung bình của N1 áp dụng được. Sau đó tính liên tục của các đạo hàm riêng kiểm soát các sai số.

::: figure fig:tot-c1-proof-path {fig=n2-c1-proof-path width=0.6}
Đường đi của chứng minh với $n = 2$. Nó đi từ $\mathbf{a}$ tới $\mathbf{p}_1 = \mathbf{a} + h_1\mathbf{e}_1$ song song với trục $x$, rồi tới $\mathbf{p}_2 = \mathbf{a} + \mathbf{h}$ song song với trục $y$. Đường đi nằm trong hình cầu $B(\mathbf{a}, r)$. Định lý giá trị trung bình cho một điểm $\mathbf{q}_1$ trên đoạn thứ nhất và một điểm $\mathbf{q}_2$ trên đoạn thứ hai.
:::

::: proof
Theo @prop:tot-coordinates chỉ cần xét $m = 1$, nên cho $f \colon U \to \mathbb{R}$. Chọn $r > 0$ với $B(\mathbf{a}, r) \subseteq U$, và cho $\lVert \mathbf{h} \rVert < r$. Đặt $\mathbf{p}_0 = \mathbf{a}$ và $\mathbf{p}_k = \mathbf{a} + h_1\mathbf{e}_1 + \dots + h_k\mathbf{e}_k$ với $k = 1, \dots, n$, để $\mathbf{p}_n = \mathbf{a} + \mathbf{h}$. Mỗi điểm của đoạn thẳng từ $\mathbf{p}_{k-1}$ tới $\mathbf{p}_k$ sai khác $\mathbf{a}$ một vectơ có các tọa độ có giá trị tuyệt đối không vượt quá các tọa độ tương ứng của $\mathbf{h}$. Vậy khoảng cách từ nó tới $\mathbf{a}$ nhiều nhất là $\lVert \mathbf{h} \rVert$, và đoạn thẳng nằm trong $B(\mathbf{a}, r)$.

Cố định $k$ và đặt $\varphi(t) = f(\mathbf{p}_{k-1} + t\mathbf{e}_k)$ với $t$ nằm giữa 0 và $h_k$. Tỉ sai phân của $\varphi$ tại $t$ là tỉ sai phân của $f$ dọc theo $\mathbf{e}_k$ tại điểm $\mathbf{p}_{k-1} + t\mathbf{e}_k$. Vậy $\varphi'(t) = \partial_k f(\mathbf{p}_{k-1} + t\mathbf{e}_k)$, và $\varphi$ khả vi, do đó liên tục, trên khoảng này. Theo định lý giá trị trung bình (@thm:mean-value), có một điểm $\mathbf{q}_k$ trên đoạn thẳng từ $\mathbf{p}_{k-1}$ tới $\mathbf{p}_k$ sao cho
$$ f(\mathbf{p}_k) - f(\mathbf{p}_{k-1}) = \varphi(h_k) - \varphi(0) = h_k \, \partial_k f(\mathbf{q}_k) . $$
Với $h_k = 0$ điều này đúng với $\mathbf{q}_k = \mathbf{p}_{k-1}$. Ta cộng các đẳng thức này với $k = 1, \dots, n$. Tổng ở vế trái rút gọn liên tiếp, và ta được
$$ f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) - \sum_{k=1}^n \partial_k f(\mathbf{a}) \, h_k = \sum_{k=1}^n \big( \partial_k f(\mathbf{q}_k) - \partial_k f(\mathbf{a}) \big) h_k . $$
Theo bất đẳng thức Cauchy-Schwarz @eq:rn-cauchy-schwarz, giá trị tuyệt đối của vế phải nhiều nhất là $\lVert \mathbf{h} \rVert \, \rho(\mathbf{h})$, trong đó
$$ \rho(\mathbf{h}) = \Big( \sum_{k=1}^n \big( \partial_k f(\mathbf{q}_k) - \partial_k f(\mathbf{a}) \big)^2 \Big)^{1/2} . $$
Mỗi $\mathbf{q}_k$ thỏa mãn $\lVert \mathbf{q}_k - \mathbf{a} \rVert \le \lVert \mathbf{h} \rVert$. Cho $\varepsilon > 0$. Mỗi $\partial_k f$ liên tục tại $\mathbf{a}$, nên có một $\delta$ với $0 < \delta \le r$ sao cho $|\partial_k f(\mathbf{x}) - \partial_k f(\mathbf{a})| < \varepsilon/\sqrt{n}$ với mọi $k$ và mọi $\mathbf{x}$ với $\lVert \mathbf{x} - \mathbf{a} \rVert < \delta$. Khi đó với $0 < \lVert \mathbf{h} \rVert < \delta$ ta được $\rho(\mathbf{h}) < \varepsilon$. Điều này chứng minh @eq:tot-derivative cho ánh xạ tuyến tính $\mathbf{h} \mapsto \sum_k \partial_k f(\mathbf{a}) h_k$, có ma trận là $J_f(\mathbf{a})$.
:::

Chứng minh dùng ít hơn những gì định lý giả thiết. Nó cần các đạo hàm riêng trong một hình cầu quanh $\mathbf{a}$, và chỉ cần tính liên tục của chúng tại điểm $\mathbf{a}$. @exr:tot-weaker-c1 làm yếu giả thiết hơn nữa.

::: example ex:tot-c1-examples (Các ánh xạ lớp $C^1$)
Các đa thức theo $x_1, \dots, x_n$ thuộc lớp $C^1$ trên $\mathbb{R}^n$: các đạo hàm riêng của chúng lại là đa thức, và liên tục theo @prop:top-continuity-rules. Tổng, tích và thương của các hàm $C^1$ thuộc lớp $C^1$ ở những nơi chúng xác định. Các hàm $e^{g}$, $\sin g$ và $\cos g$ với một hàm $g$ lớp $C^1$ cũng vậy, theo các quy tắc của N1 cho một biến. Chẳng hạn, ánh xạ tọa độ cực $\mathbf{P}$ của @ex:tot-polar-jacobian thuộc lớp $C^1$ trên $\mathbb{R}^2$, và do đó nó khả vi tại mọi điểm. Điều tương tự đúng với $g(x, y, z) = x e^{yz}$ của @ex:tot-partial-examples.

Hàm $f$ của @ex:tot-bad-function thuộc lớp $C^1$ trên tập mở $\mathbb{R}^2 \setminus \{\mathbf{0}\}$. Đạo hàm riêng của nó
$$ f_x(x, y) = \frac{y(y^2 - x^2)}{(x^2 + y^2)^2} \qquad \big((x, y) \ne (0, 0)\big) $$
không liên tục tại gốc tọa độ. Nó bằng $1/y$ trên đường thẳng $x = 0$, trong khi $f_x(0, 0) = 0$.
:::

Các phép kéo theo giữa các khái niệm của ta tạo thành một chuỗi:
$$ \begin{aligned} C^1 \text{ trên một lân cận của } \mathbf{a} &\;\Longrightarrow\; \text{khả vi tại } \mathbf{a} \\ &\;\Longrightarrow\; \text{có mọi đạo hàm theo hướng tại } \mathbf{a} \\ &\;\Longrightarrow\; \text{có mọi đạo hàm riêng tại } \mathbf{a} . \end{aligned} $$
Các ví dụ của @sec:tot-not-enough cho thấy hai mũi tên cuối không đảo ngược được.

::: pitfall pit:tot-c1-not-necessary (Một ánh xạ khả vi không nhất thiết thuộc lớp $C^1$)
Mũi tên thứ nhất cũng không đảo ngược được. Cho $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2 \sin(1/\lVert \mathbf{x} \rVert)$ với $\mathbf{x} \ne \mathbf{0}$ trong $\mathbb{R}^2$, và $f(\mathbf{0}) = 0$. Khi đó $|f(\mathbf{h})| \le \lVert \mathbf{h} \rVert^2$, nên $f$ khả vi tại $\mathbf{0}$ với $Df(\mathbf{0}) = 0$. Nhưng $f_x$ không có giới hạn tại gốc tọa độ, như @exr:tot-differentiable-not-c1 cho thấy. Đây là ví dụ $x^2 \sin(1/x)$ của N1 trong hai biến.
:::

::: check chk:tot-c1
Giải thích vì sao $f(x, y) = \sin(x^2 y) + e^{x - y}$ khả vi tại mọi điểm của $\mathbb{R}^2$, và tìm $Df(0, 0)$.
:::

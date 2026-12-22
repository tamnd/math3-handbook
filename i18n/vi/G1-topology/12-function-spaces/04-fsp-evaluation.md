---
title: Phép lấy giá trị và luật mũ
source: content/G1-topology/12-function-spaces/04-fsp-evaluation.md
source_hash: "838fad39"
translator: agent
reviewed_by: ""
---

Một không gian ánh xạ có ích khi ta tính toán được với các điểm của nó: áp một ánh xạ vào một điểm, và chuyển qua lại giữa các ánh xạ hai biến và các họ ánh xạ một biến.

::: definition def:fsp-evaluation (Ánh xạ lấy giá trị)
Cho $X$ và $Y$ là các không gian tôpô. **Ánh xạ lấy giá trị** là $\operatorname{ev} \colon C(X, Y) \times X \to Y$, $\operatorname{ev}(f, x) = f(x)$.
:::

::: lean def:fsp-evaluation
:::

Với mỗi $f$ cố định, ánh xạ $x \mapsto f(x)$ liên tục. Với mỗi $x$ cố định, ánh xạ $f \mapsto f(x)$ liên tục, vì $V(\{ x \}, U)$ là mở. Muốn liên tục theo cả hai biến cùng lúc, ta cần một điều kiện trên $X$.

::: theorem thm:fsp-evaluation (Phép lấy giá trị liên tục)
Nếu $X$ là một không gian Hausdorff compact địa phương thì $\operatorname{ev} \colon C(X, Y) \times X \to Y$ liên tục với mọi không gian $Y$.
:::

::: proof
Cho $(f, x) \in C(X, Y) \times X$, và cho $W$ là một tập mở của $Y$ với $f(x) \in W$. Tập $f^{-1}(W)$ mở và chứa $x$. Theo @lem:cplt-lch-closures, có một tập mở $V \ni x$ với $\overline{V}$ compact và $\overline{V} \subseteq f^{-1}(W)$. Khi đó $V(\overline{V}, W) \times V$ là một lân cận mở của $(f, x)$. Với $(g, y)$ thuộc lân cận này, $g(y) \in g(\overline{V}) \subseteq W$. Vậy $\operatorname{ev}$ ánh xạ lân cận này vào $W$.
:::

::: lean thm:fsp-evaluation
:::

Điều kiện này cần thiết: với $X = \mathbb{Q}$ và $Y = \mathbb{R}$, phép lấy giá trị không liên tục (@exr:fsp-eval-rationals). Cho $f \colon X \times Y \to Z$ là một ánh xạ hai biến. Với mỗi $x$, gọi $\hat{f}(x) \colon Y \to Z$ là ánh xạ $y \mapsto f(x, y)$. Vậy $\hat{f}$ gửi một điểm của $X$ thành một ánh xạ, và $\hat{f}(x)(y) = f(x, y)$.

::: theorem thm:fsp-exponential-law (Luật mũ)
Cho $X$, $Y$ và $Z$ là các không gian tôpô và $f \colon X \times Y \to Z$ là một ánh xạ.

1. Nếu $f$ liên tục thì mỗi $\hat{f}(x)$ liên tục và $\hat{f} \colon X \to C(Y, Z)$ liên tục.
2. Nếu $Y$ là một không gian Hausdorff compact địa phương và $\hat{f} \colon X \to C(Y, Z)$ liên tục thì $f$ liên tục.
:::

::: proof
1. Ánh xạ $\hat{f}(x)$ là hợp của $f$ với ánh xạ liên tục $y \mapsto (x, y)$. Cho $x \in X$ với $\hat{f}(x) \in V(K, U)$, tức là $f(\{ x \} \times K) \subseteq U$. Tập $f^{-1}(U)$ mở và chứa $\{ x \} \times K$. Theo bổ đề ống (@thm:tcpt-tube), có một tập mở $N \ni x$ với $N \times K \subseteq f^{-1}(U)$. Khi đó $\hat{f}(N) \subseteq V(K, U)$. Vậy nghịch ảnh của mỗi tập tiền cơ sở là mở.
2. Ánh xạ $f$ là hợp của $\hat{f} \times \mathrm{id}_Y \colon X \times Y \to C(Y, Z) \times Y$ với $\operatorname{ev}$, và $\operatorname{ev}$ liên tục theo @thm:fsp-evaluation.
:::

::: lean thm:fsp-exponential-law
:::

Vậy khi $Y$ là không gian Hausdorff compact địa phương, ánh xạ $f \mapsto \hat{f}$ là một song ánh từ $C(X \times Y, Z)$ lên $C(X, C(Y, Z))$. Nếu viết $Z^Y$ cho tập các ánh xạ, đẳng thức này thành $Z^{X \times Y} = (Z^Y)^X$, giống như với lũy thừa của các số. Đó là lý do của tên gọi (@fig:fsp-curry). Trong khoa học máy tính, $\hat{f}$ được gọi là dạng *curry* của $f$, theo tên Haskell Curry.

::: figure fig:fsp-curry {fig=g1-fsp-curry width=0.75}
Luật mũ. Một ánh xạ liên tục $f$ hai biến cho ánh xạ liên tục $\hat{f}$ vào không gian ánh xạ, và ta lấy lại $f$ từ $\hat{f}$ qua phép lấy giá trị: $f = \operatorname{ev} \circ (\hat{f} \times \mathrm{id}_Y)$. Chiều về cần $Y$ là một không gian Hausdorff compact địa phương.
:::

## Đồng luân là đường đi

Viết $I = [0, 1]$.

::: definition def:fsp-homotopy (Đồng luân)
Cho $f, g \colon X \to Y$ liên tục. Một **đồng luân** từ $f$ đến $g$ là một ánh xạ liên tục $H \colon X \times I \to Y$ với $H(x, 0) = f(x)$ và $H(x, 1) = g(x)$ với mọi $x$. Hai ánh xạ $f$ và $g$ là **đồng luân với nhau** khi có một đồng luân từ $f$ đến $g$.
:::

::: lean def:fsp-homotopy
:::

Khi $t$ chạy từ $0$ đến $1$, các ánh xạ $H_t = H(\cdot, t)$ biến dạng $f$ thành $g$ (@fig:fsp-homotopy). Ví dụ, hai ánh xạ bất kỳ $f, g \colon X \to \mathbb{R}^n$ đồng luân với nhau nhờ $H(x, t) = (1 - t) f(x) + t g(x)$.

::: figure fig:fsp-homotopy {fig=g1-fsp-homotopy width=0.9}
Một đồng luân giữa hai vòng trong mặt phẳng, vẽ thành các khung hình: các ánh xạ $H_t \colon S^1 \to \mathbb{R}^2$ với $t = 0, 1/4, 1/2, 3/4, 1$. Vòng $f = H_0$ là một đường tròn và $g = H_1$ là một elip nhỏ hơn. Đường đi $t \mapsto H_t$ chạy trong không gian $C(S^1, \mathbb{R}^2)$.
:::

::: proposition prop:fsp-homotopy-paths (Đồng luân là đường đi)
Cho $X$ là một không gian Hausdorff compact địa phương và $Y$ là một không gian tôpô. Hai ánh xạ $f, g \in C(X, Y)$ đồng luân với nhau khi và chỉ khi có một đường đi trong $C(X, Y)$ nối $f$ với $g$. Vậy các lớp ánh xạ đồng luân với nhau là các thành phần liên thông đường của $C(X, Y)$.
:::

::: proof
Đổi chỗ hai thừa số: một ánh xạ $H \colon X \times I \to Y$ là một ánh xạ $(t, x) \mapsto H(x, t)$ trên $I \times X$. Theo phần 1 của @thm:fsp-exponential-law, một đồng luân $H$ cho đường đi liên tục $t \mapsto H_t$ trong $C(X, Y)$ từ $f$ đến $g$. Ngược lại, cho $\gamma \colon I \to C(X, Y)$ là một đường đi từ $f$ đến $g$. Theo phần 2, với $X$ là thừa số compact địa phương, ánh xạ $(t, x) \mapsto \gamma(t)(x)$ liên tục, và nó là một đồng luân từ $f$ đến $g$. Câu cuối suy ra từ @def:tcon-path-component.
:::

::: lean prop:fsp-homotopy-paths
:::

Nửa đầu của chứng minh không cần điều kiện nào trên $X$. Khi $X$ là không gian Hausdorff compact địa phương, mệnh đề này chỉ ra lần nữa rằng quan hệ đồng luân là một quan hệ tương đương, vì $\simeq$ là một quan hệ tương đương. Một chứng minh trực tiếp dán các đồng luân lại với nhau, và nó đúng với mọi $X$. G5 nghiên cứu các lớp đồng luân của các vòng, và nhóm mà chúng lập thành.

::: check chk:fsp-evaluation
1. Với $f(x, y) = x y$ trên $\mathbb{R} \times \mathbb{R}$, $\hat{f}(2)$ là gì?
2. Hãy cho một đồng luân từ ánh xạ đồng nhất của $\mathbb{R}^2$ đến ánh xạ hằng $0$.
3. Cho $\gamma(t)(x) = t x$ trên $X = \mathbb{R}$. Ánh xạ $\gamma$ có phải là một đường đi trong $C(\mathbb{R}, \mathbb{R})$ không? Nó có phải là một đường đi theo mêtric đều không?
:::

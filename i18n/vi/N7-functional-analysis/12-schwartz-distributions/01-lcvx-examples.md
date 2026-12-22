---
title: "Đạo hàm của các hàm có điểm gãy"
source: content/N7-functional-analysis/12-schwartz-distributions/01-lcvx-examples.md
source_hash: "7cad13ed"
translator: agent
reviewed_by: ""
---

Cho $f(x) = \frac12 |x|$ trên $\mathbb{R}$. Với $x \ne 0$, $f'(x) = \frac12 \operatorname{sign} x$ và $f''(x) = 0$. Vậy đạo hàm cấp hai theo từng điểm quên mất điểm gãy.

Cho $\varphi$ là một hàm $C^2$ bằng $0$ ngoài một khoảng bị chặn. Với một hàm $C^2$ $g$, hai lần tích phân từng phần cho $\int g'' \varphi \, dx = \int g \, \varphi'' \, dx$. Vế phải có nghĩa với $g = f$. Trên $(0, \infty)$,
$$ \int_0^\infty \frac{x}{2} \, \varphi''(x) \, dx = \Big[ \frac{x}{2} \, \varphi'(x) \Big]_0^\infty - \int_0^\infty \frac12 \, \varphi'(x) \, dx = \frac12 \, \varphi(0) , $$
và tích phân trên $(-\infty, 0)$ cũng cho $\frac12 \varphi(0)$. Vậy
$$ \int_{\mathbb{R}} f(x) \, \varphi''(x) \, dx = \varphi(0) . $$ {#eq:lcvx-corner}
Vậy $f''$ tác động lên $\varphi$ như phép lấy giá trị tại $0$, giống các bướu của @fig:lcvx-opening. Mục 12.5 chứng tỏ rằng không có hàm khả tích địa phương $g$ nào có $\int g \varphi \, dx = \varphi(0)$ với mọi $\varphi$ như vậy. Do đó $f''$ là một đối tượng mới, một ánh xạ tuyến tính trên các hàm trơn có giá compact.

Một ánh xạ $u$ như vậy cần phải liên tục. Đạo hàm của nó sẽ là $\varphi \mapsto - u(\varphi')$, nên sự hội tụ của các hàm thử phải kiểm soát mọi đạo hàm của chúng. Không một chuẩn đơn lẻ nào làm được điều đó, như hai không gian sau đây cho thấy.

## Hai không gian không có chuẩn tốt

Không gian thứ nhất là $C(\mathbb{R})$ với sự hội tụ của G1, tức là hội tụ đều trên các tập compact (@def:fsp-compact-convergence). Với $k = 1, 2, \ldots$ đặt
$$ p_k(g) = \sup_{|x| \le k} |g(x)| . $$
Khi đó $g_j \to g$ đều trên các tập compact khi và chỉ khi $p_k(g_j - g) \to 0$ với mỗi $k$. Không $p_k$ nào là chuẩn, vì một hàm liên tục có thể triệt tiêu trên $[-k, k]$ mà không triệt tiêu ở nơi khác.

Không gian thứ hai là $C^\infty[0, 1]$, gồm các hàm trơn trên $[0, 1]$, với sự hội tụ của mọi đạo hàm: $g_j \to g$ khi $g_j^{(i)} \to g^{(i)}$ đều trên $[0, 1]$ với mỗi $i$. Với $k = 0, 1, 2, \ldots$ đặt
$$ q_k(g) = \max_{0 \le i \le k} \sup_{0 \le x \le 1} |g^{(i)}(x)| . $$
Mỗi $q_k$ là một chuẩn, nhưng $q_0$ không cho sự hội tụ này. Các hàm $g_j(x) = \sin(j x)/j$ có $q_0(g_j) \le 1/j \to 0$, trong khi $g_j'(x) = \cos(j x)$, nên $q_1(g_j) = 1$ với mọi $j$.

Trong cả hai không gian, một dãy hàm $p_k$ hoặc $q_k$, mỗi hàm gần giống một chuẩn, cho sự hội tụ. Mục 12.2 xây dựng một tôpô từ một họ như vậy, và Mục 12.3 tìm một mêtric cho nó. @exr:lcvx-smooth-no-norm chứng tỏ rằng không có chuẩn nào cho tôpô của $C^\infty[0, 1]$.

## Kế hoạch

Mục 12.2 định nghĩa các không gian lồi địa phương và định lý Hahn-Banach của chúng. Mục 12.3 nói về các không gian Fréchet, nơi các định lý của Chương 5 vẫn đúng. Các Mục 12.4 đến 12.6 xây dựng các hàm thử và các phân bố, rồi lấy đạo hàm của chúng. Mục 12.7 tìm các nghiệm cơ bản, và Mục 12.8 trở lại với N5.

::: check chk:lcvx-examples
1. Cho $g(x) = |x - 1|$. Biểu diễn $\int g \, \varphi'' \, dx$ qua $\varphi$, với $\varphi$ như trong @eq:lcvx-corner.
2. Hàm $g \mapsto \sup_{|x| \le 1} |g'(x)|$ có phải là một chuẩn trên $C^1(\mathbb{R})$ không?
3. Tìm $q_0(g)$, $q_1(g)$ và $q_2(g)$ với $g(x) = x^2$ trên $[0, 1]$.
:::

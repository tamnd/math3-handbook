---
title: Tính liên tục tại một điểm
source: content/N3-real-analysis/05-continuous-maps/01-mcont-continuity.md
source_hash: "170c74a5"
translator: agent
reviewed_by: ""
---

Trong suốt chương này, $X$ và $Y$ là các không gian mêtric với các mêtric $d_X$ và $d_Y$. Ta viết $d$ cho cả hai khi không có gì nhầm lẫn. Một ánh xạ $f \colon X \to Y$ gán một điểm của $Y$ cho mỗi điểm của $X$.

::: definition def:mcont-continuous (Ánh xạ liên tục)
Một ánh xạ $f \colon X \to Y$ là liên tục tại điểm $x \in X$ khi với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho
$$ d_Y(f(x'), f(x)) < \varepsilon \quad \text{với mọi } x' \in X \text{ mà } d_X(x', x) < \delta . $$
Ánh xạ $f$ là một **ánh xạ liên tục** khi nó liên tục tại mỗi điểm của $X$.
:::

::: lean def:mcont-continuous
:::

Theo ngôn ngữ hình cầu, $f$ liên tục tại $x$ khi mỗi hình cầu $B(f(x), \varepsilon)$ chứa ảnh $f(B(x, \delta))$ của một hình cầu nào đó quanh $x$. Với một hàm trên một tập số thực với khoảng cách $|x - y|$, đây là định nghĩa của N1 (@def:continuous-at). Số $\delta$ có thể phụ thuộc vào $\varepsilon$ và vào điểm $x$.

Tính liên tục tại $x$ chỉ xét các điểm gần $x$. Vậy khi $x$ là một điểm cô lập của $X$ (@def:mtop-isolated-point), mỗi ánh xạ trên $X$ đều liên tục tại $x$: một hình cầu $B(x, \delta)$ chỉ chứa $x$ dùng được với mỗi $\varepsilon$. Đặc biệt, mỗi ánh xạ từ một không gian với mêtric rời rạc là liên tục. Mỗi ánh xạ hằng là liên tục, và ánh xạ đồng nhất của $X$ cũng vậy.

## Dạng dãy

Trong N1, một hàm liên tục tại $x$ khi và chỉ khi nó biến mỗi dãy hội tụ tới $x$ thành một dãy hội tụ tới $f(x)$ (@cor:cont-sequential). Chứng minh chỉ dùng khoảng cách, nên nó chuyển sang được.

::: proposition prop:mcont-sequential (Tính liên tục qua dãy)
Một ánh xạ $f \colon X \to Y$ liên tục tại $x \in X$ khi và chỉ khi $f(x_n) \to f(x)$ với mỗi dãy $(x_n)$ của $X$ với $x_n \to x$.
:::

::: proof
Cho $f$ liên tục tại $x$, cho $x_n \to x$, và cho $\varepsilon > 0$. Chọn $\delta$ như trong @def:mcont-continuous, rồi chọn $N$ với $d(x_n, x) < \delta$ với $n \ge N$. Với $n \ge N$ ta được $d(f(x_n), f(x)) < \varepsilon$. Vậy $f(x_n) \to f(x)$.

Ngược lại, cho $f$ không liên tục tại $x$. Khi đó một $\varepsilon > 0$ nào đó không có $\delta$. Vậy với mỗi $n$, số $\delta = 1/n$ không dùng được, và có một điểm $x_n$ với $d(x_n, x) < 1/n$ và $d(f(x_n), f(x)) \ge \varepsilon$. Dãy $(x_n)$ hội tụ tới $x$, còn $(f(x_n))$ không hội tụ tới $f(x)$.
:::

::: lean prop:mcont-sequential
:::

Dạng dãy làm cho các quy tắc kết hợp các ánh xạ liên tục trở nên ngắn gọn.

::: proposition prop:mcont-composition (Hợp và các phép kết hợp)
1. Cho $f \colon X \to Y$ liên tục tại $x$ và cho $g \colon Y \to Z$ liên tục tại $f(x)$, trong đó $Z$ là một không gian mêtric. Khi đó $g \circ f$ liên tục tại $x$. Vậy hợp của hai ánh xạ liên tục là liên tục.
2. Cho $f, g \colon X \to \mathbb{R}$ liên tục tại $x$. Khi đó $f + g$, $fg$, $\max(f, g)$ và $\min(f, g)$ liên tục tại $x$, và $f/g$ cũng vậy khi $g$ không có không điểm.
:::

::: proof
1. Cho $x_n \to x$. Khi đó $f(x_n) \to f(x)$ theo @prop:mcont-sequential, và do đó $g(f(x_n)) \to g(f(x))$, lại theo @prop:mcont-sequential.
2. Cho $x_n \to x$. Khi đó $f(x_n) \to f(x)$ và $g(x_n) \to g(x)$, và các quy tắc giới hạn cho dãy thực cho các giới hạn của $f(x_n) + g(x_n)$, $f(x_n) g(x_n)$ và $f(x_n)/g(x_n)$. Với giá trị lớn nhất, dùng $\max(a, b) = \tfrac12 (a + b + |a - b|)$ và tính liên tục của giá trị tuyệt đối.
:::

::: lean prop:mcont-composition
:::

## Các ví dụ

Các ví dụ đầu tiên đến từ chính mêtric. Mỗi ví dụ thỏa mãn một bất đẳng thức dạng $d(f(x), f(y)) \le L\, d(x, y)$. Một ánh xạ như vậy là liên tục, với $\delta = \varepsilon / L$ tại mỗi điểm. @sec:mcont-uniform gọi các ánh xạ này là các ánh xạ Lipschitz.

::: example ex:mcont-distance (Khoảng cách)
Cho $A$ là một tập khác rỗng của $X$. Ánh xạ $x \mapsto d(x, A)$ từ $X$ vào $\mathbb{R}$ là liên tục, vì $|d(x, A) - d(y, A)| \le d(x, y)$ theo @prop:ms-distance-to-set-lipschitz. Với $A = \{ p \}$, ánh xạ $x \mapsto d(x, p)$ là liên tục. Vậy hình cầu mở $B(p, r)$ và hình cầu đóng là các tập mà trên đó một hàm liên tục nhỏ hơn $r$, và không quá $r$.
:::

::: example ex:mcont-coordinates (Các tọa độ và các ánh xạ vào $\mathbb{R}^m$)
Ánh xạ tọa độ $x \mapsto x_j$ từ $\mathbb{R}^m$ vào $\mathbb{R}$ là liên tục, vì $|x_j - y_j| \le d_2(x, y)$. Cùng với @prop:mcont-composition, mỗi đa thức theo $x_1, \dots, x_m$ là một hàm liên tục trên $\mathbb{R}^m$, và mỗi thương của các đa thức cũng vậy ở ngoài các không điểm của mẫu số. Một ánh xạ $f = (f_1, \dots, f_m)$ từ $X$ vào $\mathbb{R}^m$ liên tục khi và chỉ khi mỗi $f_j$ liên tục. Một chiều là hợp với các ánh xạ tọa độ, và chiều kia suy ra từ $d_2(f(x), f(y)) \le \sum_j |f_j(x) - f_j(y)|$.
:::

Hai ví dụ tiếp theo là các ánh xạ trên không gian $C[a, b]$ các hàm liên tục trên $[a, b]$. Các điểm của nó là các hàm, và mỗi ánh xạ dưới đây gán một số cho một hàm. Chương 1 đã cho không gian này hai mêtric: khoảng cách đều $d_\infty$ và khoảng cách tích phân $d_1$ (@thm:ms-uniform-distance, @prop:ms-l1-distance và @eq:ms-l1-uniform).

::: example ex:mcont-evaluation (Phép lấy giá trị tại một điểm)
Cố định $t \in [a, b]$, và đặt $e_t(f) = f(t)$ với $f \in C[a, b]$. Với khoảng cách đều, $|e_t(f) - e_t(g)| = |f(t) - g(t)| \le d_\infty(f, g)$, nên $e_t$ liên tục.

Với khoảng cách tích phân $d_1$, ánh xạ $e_t$ không liên tục tại điểm nào. Cho $g_n$ là hàm lều với $g_n(t) = 1$, giảm tuyến tính về $0$ tại $t \pm 1/n$ và bằng $0$ ở ngoài. Khi đó $d_1(g_n, 0) \le 1/n$, nên $g_n \to 0$ theo $d_1$, trong khi $e_t(g_n) = 1$ với mỗi $n$. Vậy $e_t$ không liên tục tại $0$, và việc cộng một $f$ cố định vào mỗi $g_n$ cho thấy điều tương tự tại $f$.
:::

Vậy cùng một ánh xạ có thể liên tục với một mêtric và không liên tục với một mêtric khác. Một $d_1(f, g)$ nhỏ vẫn cho phép $f - g$ có một gai cao và hẹp, và phép lấy giá trị tại $t$ thấy được cái gai đó.

::: example ex:mcont-integral (Tích phân)
Đặt $I(f) = \int_a^b f(t)\, dt$ với $f \in C[a, b]$. Khi đó
$$ |I(f) - I(g)| \le \int_a^b |f(t) - g(t)|\, dt = d_1(f, g) \le (b - a)\, d_\infty(f, g) . $$
Vậy $I$ liên tục với cả hai mêtric. Tính liên tục của tích phân với $d_\infty$ là một dạng của định lý của N1 về tích phân của một giới hạn đều (@thm:uniform-limit-integral).
:::

::: check chk:mcont-continuity
1. Chứng minh rằng ánh xạ $(x, y) \mapsto x^2 y - \sin(xy)$ từ $\mathbb{R}^2$ vào $\mathbb{R}$ là liên tục.
2. Cho $f(x) = 1$ với $x \ge 0$ và $f(x) = 0$ với $x < 0$. Tìm một dãy $x_n \to 0$ với $f(x_n) \not\to f(0)$. Thu hẹp của $f$ lên $\mathbb{Z}$ có liên tục không?
3. Chứng minh rằng ánh xạ $f \mapsto \max_{[a, b]} f$ từ $C[a, b]$ với $d_\infty$ vào $\mathbb{R}$ là liên tục.
:::

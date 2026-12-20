---
title: Các họ đồng liên tục
source: content/N3-real-analysis/10-arzela-ascoli/01-asc-equicontinuous.md
source_hash: "64a1f45a"
translator: agent
reviewed_by: ""
---

Một tập đóng và bị chặn của $C[0, 1]$ không nhất thiết là compact (@cor:nsp-compact-ball). Các hàm $x^n$ cho thấy chỗ hỏng. Tất cả đều nằm trong hình cầu đơn vị đóng, và chúng hội tụ tại mỗi điểm, tới $0$ trên $[0, 1)$ và tới $1$ tại $1$. Giới hạn này không liên tục, nên không có dãy con nào hội tụ đều. @fig:asc-power-functions cho thấy nguyên nhân. Gần $x = 1$, các đồ thị dốc dần khi $n$ tăng, và với một $\delta$ cố định, các hàm về sau thay đổi gần $1$ trên dải $[1 - \delta, 1]$.

::: figure fig:asc-power-functions {fig=n3-asc-power-functions width=0.55}
Các hàm $x^n$ trên $[0, 1]$ với $n = 2, 5, 12, 30$ và $80$. Tất cả đều nhận giá trị $1$ tại $x = 1$. Trên dải tô bóng $[1 - \delta, 1]$ với $\delta = 0.1$, các hàm về sau tăng từ gần $0$ lên $1$. Một $\delta$ nhỏ hơn cũng thất bại theo cách đó với $n$ lớn hơn.
:::

Mỗi hàm $x^n$ liên tục tại $1$, nhưng số $\delta$ ứng với một $\varepsilon$ cho trước co lại khi $n$ tăng. Điều kiện ngăn chuyện này đòi một số $\delta$ dùng được cho mọi hàm của họ.

## Các định nghĩa

Cho $X$ và $Y$ là các không gian mêtric, và cho $\mathcal{F}$ là một tập các ánh xạ $X \to Y$. Ta gọi $\mathcal{F}$ là một họ ánh xạ.

::: definition def:asc-equicontinuous-at (Đồng liên tục tại một điểm)
Họ $\mathcal{F}$ là **đồng liên tục** tại điểm $x_0 \in X$ khi với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho
$$ d_Y(f(x), f(x_0)) < \varepsilon \qquad \text{với mọi } f \in \mathcal{F} \text{ và mọi } x \in X \text{ mà } d_X(x, x_0) < \delta . $$ {#eq:asc-equicontinuous-at}
:::

::: lean def:asc-equicontinuous-at
:::

::: definition def:asc-equicontinuous (Họ đồng liên tục)
Họ $\mathcal{F}$ là một **họ đồng liên tục** khi nó đồng liên tục tại mỗi điểm của $X$.
:::

::: lean def:asc-equicontinuous
:::

Số $\delta$ trong @eq:asc-equicontinuous-at có thể phụ thuộc vào $\varepsilon$ và vào $x_0$, nhưng không phụ thuộc vào $f$. Mỗi ánh xạ của một họ đồng liên tục đều liên tục. Một dãy $(f_n)$ là đồng liên tục khi họ $\{ f_n : n \ge 1 \}$ đồng liên tục. Khi $\delta$ cũng không phụ thuộc vào $x_0$, ta được dạng đều.

::: definition def:asc-uniformly-equicontinuous (Họ đồng liên tục đều)
Họ $\mathcal{F}$ là một **họ đồng liên tục đều** khi với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho
$$ d_Y(f(x), f(x')) < \varepsilon \qquad \text{với mọi } f \in \mathcal{F} \text{ và mọi } x, x' \in X \text{ mà } d_X(x, x') < \delta . $$ {#eq:asc-uniformly-equicontinuous}
:::

::: lean def:asc-uniformly-equicontinuous
:::

Theo ngôn ngữ của @def:mcont-modulus, họ là đồng liên tục đều khi và chỉ khi $\sup_{f \in \mathcal{F}} \omega_f(\delta) \to 0$ khi $\delta \to 0$. Vậy các ánh xạ có chung một môđun liên tục. @fig:asc-equicontinuous-delta cho thấy ba hàm có độ dốc nhiều nhất là $1$. Một hộp rộng $2\delta$ và cao $2\varepsilon$, với $\delta = \varepsilon$, vừa với mỗi đồ thị tại mỗi điểm.

::: figure fig:asc-equicontinuous-delta {fig=n3-asc-equicontinuous-delta width=0.7}
Ba hàm $0.6 \sin(1.5 x + c) + 0.9 c$ với $c = 0, 1, 2$, có độ dốc nhiều nhất là $1$. Tại các điểm $x_0$ và $x_1$, mỗi đồ thị có một hộp rộng $2\delta$ và cao $2\varepsilon$ bao quanh, với $\varepsilon = 0.3$ và $\delta = \varepsilon$. Mỗi đồ thị ra khỏi hộp của nó qua hai cạnh thẳng đứng. Cùng một $\delta$ dùng được cho mỗi hàm và mỗi điểm.
:::

::: example ex:asc-equicontinuous (Các họ đồng liên tục và không đồng liên tục)
1. Một họ hữu hạn các ánh xạ liên tục là đồng liên tục. Tại $x_0$, lấy số nhỏ nhất trong các số $\delta$ của các ánh xạ trong họ.
2. Các hàm $f_n(x) = x^n$ trên $[0, 1]$ đồng liên tục tại mỗi điểm $x_0 < 1$, nhưng không đồng liên tục tại $1$. Đặt $q = (1 + x_0)/2$. Trên $[0, q]$, định lý giá trị trung bình cho $|x^n - x_0^n| \le n q^{n-1} |x - x_0|$. Các số $n q^{n-1}$ dần tới $0$, nên chúng có một cận $C$. Với $\delta = \min(\varepsilon/C, q - x_0)$, điều kiện @eq:asc-equicontinuous-at đúng với mọi $n$. Tại $x_0 = 1$, cho $\delta > 0$ và lấy $n > 1/\delta$ và $x = 1 - \tfrac1n$. Khi đó $|x - 1| < \delta$ và $1 - x^n \ge 1 - e^{-1} > \tfrac12$, vì $(1 - \tfrac1n)^n \le e^{-1}$. Vậy với $\varepsilon = \tfrac12$ không có $\delta$ nào.
3. Các hàm $f_n(x) = \sin(nx)$ trên $[0, \pi]$ không đồng liên tục tại điểm nào cả (@exr:asc-equicontinuous-or-not). Các hàm $\sin(x + n)$ trên $\mathbb{R}$ có độ dốc nhiều nhất là $1$, nên chúng đồng liên tục đều theo mệnh đề tiếp theo.
:::

## Các họ Lipschitz

Các ví dụ gợi ý một phép thử bằng độ dốc. Một họ ánh xạ có chung một hằng số Lipschitz là đồng liên tục đều.

::: proposition prop:asc-lipschitz-family (Các họ có chung một hằng số Lipschitz)
Cho $L \ge 0$, và giả sử mỗi ánh xạ $f \in \mathcal{F}$ thỏa $d_Y(f(x), f(x')) \le L \, d_X(x, x')$ với mọi $x, x' \in X$. Khi đó $\mathcal{F}$ đồng liên tục đều. Nói riêng, một họ các hàm khả vi trên một khoảng với $|f'| \le L$ cho mỗi $f$ là đồng liên tục đều.
:::

::: proof
Cho $\varepsilon > 0$ và $\delta = \varepsilon/(L + 1)$. Nếu $d_X(x, x') < \delta$, thì $d_Y(f(x), f(x')) \le L\delta < \varepsilon$ với mỗi $f \in \mathcal{F}$. Với các hàm khả vi trên một khoảng, định lý giá trị trung bình cho $|f(x) - f(x')| \le L |x - x'|$.
:::

::: lean prop:asc-lipschitz-family
:::

Hai họ kiểu này xuất hiện thường xuyên. Với mỗi $g \in C[a, b]$ có $\lVert g \rVert_\infty \le 1$, hàm $F_g(x) = \int_a^x g$ thỏa $|F_g(x) - F_g(x')| \le |x - x'|$. Vậy họ các hàm $F_g$ là đồng liên tục đều. Và một nghiệm của $y' = f(t, y)$ với $|f| \le M$ có độ dốc nhiều nhất là $M$, nên các nghiệm của một phương trình như thế tạo thành một họ đồng liên tục đều. @sec:asc-peano dùng điều này.

## Các không gian compact

Trên một không gian compact, mỗi ánh xạ liên tục là liên tục đều (@thm:mcont-heine-cantor). Cùng chứng minh đó dùng được cho các họ.

::: theorem thm:asc-uniform-equicontinuity (Tính đồng liên tục trên một không gian compact là đều)
Cho $K$ là một không gian mêtric compact, và cho $\mathcal{F}$ là một họ đồng liên tục các ánh xạ $K \to Y$. Khi đó $\mathcal{F}$ đồng liên tục đều.
:::

::: proof
Giả sử ngược lại. Khi đó có một $\varepsilon > 0$ sao cho không có $\delta$ nào thỏa @eq:asc-uniformly-equicontinuous. Với $\delta = \tfrac1n$, ta được các điểm $x_n, x_n' \in K$ và các ánh xạ $f_n \in \mathcal{F}$ với
$$ d(x_n, x_n') < \tfrac1n \qquad \text{và} \qquad d(f_n(x_n), f_n(x_n')) \ge \varepsilon . $$
Không gian $K$ compact theo dãy (@thm:cpt-sequential-equivalence), nên một dãy con $x_{n_k}$ hội tụ tới một điểm $x \in K$. Khi đó $x_{n_k}' \to x$ cũng vậy. Tính đồng liên tục tại $x$ cho một $\delta > 0$ với $d(f(z), f(x)) < \varepsilon/2$ cho mọi $f \in \mathcal{F}$ và mọi $z$ mà $d(z, x) < \delta$. Với $k$ lớn, cả $x_{n_k}$ và $x_{n_k}'$ đều nằm trong khoảng cách $\delta$ tới $x$, và bất đẳng thức tam giác cho $d(f_{n_k}(x_{n_k}), f_{n_k}(x_{n_k}')) < \varepsilon$. Đây là một mâu thuẫn.
:::

::: lean thm:asc-uniform-equicontinuity
:::

Họ $x^n$ cho thấy định lý cần tính đồng liên tục tại mỗi điểm của $K$, kể cả các điểm mà điều đó khó nhất. Trên $[0, q]$ với $q < 1$, các hàm này đồng liên tục, và do đó đồng liên tục đều.

::: check chk:asc-equicontinuous
1. Họ tất cả các hàm hằng trên $\mathbb{R}$ có đồng liên tục không? Nó có bị chặn không?
2. Họ $\{ x \mapsto cx : |c| \le 3 \}$ các hàm trên $\mathbb{R}$ có đồng liên tục đều không? Họ $\{ x \mapsto cx : c \in \mathbb{R} \}$ có đồng liên tục tại $0$ không?
3. Chứng minh rằng các hàm $f_n(x) = x/n$ trên $\mathbb{R}$ tạo thành một họ đồng liên tục đều, mặc dù không có một số nào chặn mọi giá trị của chúng.
:::

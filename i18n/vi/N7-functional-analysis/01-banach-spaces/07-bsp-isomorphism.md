---
title: Các đẳng cấu
source: content/N7-functional-analysis/01-banach-spaces/07-bsp-isomorphism.md
source_hash: "09a90b91"
translator: agent
reviewed_by: ""
---

Khi nào hai không gian định chuẩn là như nhau? Có hai câu trả lời tự nhiên. Hai không gian có thể có cùng các tập mở và cùng các dãy hội tụ sau một phép đổi tên tuyến tính, hoặc chúng có thể có cả cùng các khoảng cách.

::: definition def:bsp-isomorphism (Đẳng cấu không gian định chuẩn)
Một **đẳng cấu không gian định chuẩn** là một song ánh tuyến tính $T \colon X \to Y$ cùng với các hằng số $0 < a \le b$ sao cho
$$ a \lVert x \rVert \le \lVert T x \rVert \le b \lVert x \rVert \quad \text{với mọi } x \in X . $$
Nếu có một $T$ như vậy thì $X$ và $Y$ đẳng cấu. Nếu $T$ bảo toàn chuẩn, $\lVert T x \rVert = \lVert x \rVert$, thì nó là một đẳng cấu đẳng cự và hai không gian là đẳng cự.
:::

::: lean def:bsp-isomorphism
:::

Theo @thm:nsp-bounded-continuous, bất đẳng thức bên phải nói rằng $T$ liên tục, và bất đẳng thức bên trái nói rằng $T^{-1}$ liên tục với $\lVert T^{-1} \rVert \le 1/a$. Vậy một đẳng cấu là một song ánh tuyến tính liên tục theo cả hai chiều. Trên một không gian hữu hạn chiều, hai chuẩn bất kỳ đều tương đương (@prop:nsp-norms-equivalent), nên mỗi song ánh tuyến tính giữa hai không gian định chuẩn có số chiều $n$ là một đẳng cấu (@cor:nsp-finite-dim). Một đẳng cấu bảo toàn tính đầy đủ, tính khả li và tính chất có một cơ sở Schauder. Một đẳng cấu đẳng cự còn bảo toàn cả hình dạng của hình cầu đơn vị, chẳng hạn tính lồi ngặt.

## Các không gian $c$ và $c_0$

::: proposition prop:bsp-c-c0 (Dãy hội tụ và dãy dần về 0)
Không gian $c$ các dãy hội tụ đẳng cấu với $c_0$, qua một đẳng cấu $T$ với $\lVert T \rVert \le 2$ và $\lVert T^{-1} \rVert \le 2$. Hai không gian này không đẳng cự.
:::

::: proof
Với $x \in c$ có giới hạn $L$, đặt $T x = (L, x_1 - L, x_2 - L, \ldots)$. Ánh xạ này tuyến tính, và $T x \in c_0$. Mỗi số hạng có giá trị tuyệt đối không quá $2 \lVert x \rVert_\infty$, vì $|L| \le \lVert x \rVert_\infty$. Với $y \in c_0$, dãy $S y$ với các số hạng $(S y)_n = y_{n+1} + y_1$ hội tụ về $y_1$, và $T S y = y$, $S T x = x$. Ngoài ra $\lVert S y \rVert_\infty \le 2 \lVert y \rVert_\infty$. Vậy $T$ là một đẳng cấu với $T^{-1} = S$.

Một điểm $u$ của một tập lồi $K$ là một điểm cực biên của $K$ nếu nó không là trung điểm của hai điểm khác nhau của $K$; Mục 7.7 nghiên cứu các điểm này. Một đẳng cấu đẳng cự biến hình cầu đơn vị lên hình cầu đơn vị và bảo toàn trung điểm, nên nó biến điểm cực biên thành điểm cực biên. Điểm $\mathbf{1} = (1, 1, \ldots)$ là một điểm cực biên của hình cầu đơn vị của $c$. Thật vậy, nếu $\mathbf{1} = \frac12 (y + z)$ với $|y_n|, |z_n| \le 1$ thì $y_n = z_n = 1$ với mỗi $n$. Hình cầu đơn vị của $c_0$ không có điểm cực biên nào. Với $x$ thuộc hình cầu đó, $x_n \to 0$, nên có một $N$ với $|x_N| < \frac12$. Khi đó $x \pm \frac12 e_N$ là hai điểm khác nhau của hình cầu có trung điểm $x$.
:::

::: lean prop:bsp-c-c0
:::

Phân tích đứng sau $T$ là $x = (x - L \mathbf{1}) + L \mathbf{1}$, phân tích này viết $c$ thành $c_0$ cộng với đường thẳng đi qua $\mathbf{1}$, như trong @sec:bsp-quotient. Khi đó $T$ đặt tọa độ theo $\mathbf{1}$ lên trước dãy dần về 0. Trong cơ sở $\mathbf{1}, e_1, e_2, \ldots$ của $c$ (@exr:bsp-basis-c), $T$ liệt kê các hệ số của $x$.

::: example ex:bsp-c-c0-attained (Các cận được đạt tới)
Cho $x_n = 1 - \frac2n$, vậy $x = (-1, 0, \frac13, \frac12, \frac35, \ldots)$. Dãy hội tụ tới $L = 1$, và $\lVert x \rVert_\infty = 1$, đạt tại $n = 1$. Ảnh của nó có các số hạng $(T x)_{n+1} = x_n - 1 = -\frac2n$:
$$ T x = (1, -2, -1, -\tfrac23, -\tfrac12, -\tfrac25, \ldots) . $$
Vậy $\lVert T x \rVert_\infty = 2 = 2 \lVert x \rVert_\infty$, và $\lVert T \rVert = 2$, đạt tại $x$. @fig:bsp-c-c0 cho thấy $x$ và $T x$. Với ánh xạ ngược, $y = (1, 1, 0, 0, \ldots) \in c_0$ có $T^{-1} y = (y_{n+1} + y_1)_n = (2, 1, 1, \ldots)$. Vậy $\lVert T^{-1} y \rVert_\infty = 2 = 2 \lVert y \rVert_\infty$, và $\lVert T^{-1} \rVert = 2$ cũng được đạt tới.
:::

::: figure fig:bsp-c-c0 {fig=n7-bsp-c-c0 width=0.95}
Trái: mười hai số hạng đầu của dãy hội tụ $x_n = 1 - 2/n$, tăng dần về đường nét đứt tại giới hạn $L = 1$ của nó. Phải: mười ba số hạng đầu của $T x$, một dãy dần về 0. Số hạng đầu của nó chứa $L$, và số hạng thứ hai $x_1 - L = -2$ cho $\lVert T x \rVert_\infty = 2 \lVert x \rVert_\infty$.
:::

## Câu hỏi của Banach

Trong cuốn sách của mình, Banach đã hỏi những không gian Banach khả li có số chiều vô hạn nào đẳng cấu với nhau [@banach1932]. Số
$$ d(X, Y) = \inf \{ \lVert T \rVert \, \lVert T^{-1} \rVert : T \colon X \to Y \text{ là một đẳng cấu} \} $$
đo xem hai không gian đẳng cấu còn cách bao xa so với việc đẳng cự. Ngày nay nó được gọi là khoảng cách Banach-Mazur. Theo @prop:bsp-c-c0, $d(c, c_0) \le 4$. @exr:bsp-c-c0-norms thay đổi số hạng đầu của $T$ để hạ cận này xuống $d(c, c_0) \le 3$, và chỉ ra rằng $\lVert S \rVert \, \lVert S^{-1} \rVert > 1$ với mỗi đẳng cấu $S$ từ $c$ lên $c_0$. Ở đây ta chỉ gọi tên khoảng cách này.

::: check chk:bsp-isomorphism
1. Tính $T x$ cho dãy $x$ với $x_n = 1 + \frac1n$, với $T$ như trong chứng minh của @prop:bsp-c-c0.
2. Chứng minh rằng $(1, 0, 0, \ldots)$ không là điểm cực biên của hình cầu đơn vị của $c$.
3. Vì sao một không gian Banach không bao giờ đẳng cấu với một không gian định chuẩn không đầy đủ?
:::

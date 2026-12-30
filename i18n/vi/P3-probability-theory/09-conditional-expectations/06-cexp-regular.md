---
title: Phân phối có điều kiện chính quy
source: content/P3-probability-theory/09-conditional-expectations/06-cexp-regular.md
source_hash: "509bc150"
translator: agent
reviewed_by: ""
---

Nhiều mô hình được xây dựng theo hai bước: trước hết lấy mẫu $Y$, rồi lấy mẫu $X$ theo một phân phối phụ thuộc vào giá trị của $Y$. Cho $Y$ có hàm mật độ $y e^{-y}$ trên $(0, \infty)$, và khi $Y = y$, cho $X$ có phân phối mũ với cường độ $y$. Hàm Go `KernelPair` lấy mẫu $400\,000$ cặp như vậy với hạt giống $4$. Nó thấy $X > 1$ ở tỉ lệ $0.24984$ các cặp, và $X > 3$ ở tỉ lệ $0.06264$. Mục này chứng tỏ rằng $\mathbb{P}(X > x) = (1 + x)^{-2}$, cho các giá trị $0.25$ và $0.0625$. Phân phối của $X$ khi $Y = y$ là một họ các phân phối, mỗi phân phối ứng với một $y$, và đối tượng đúng để mô tả nó là một hạch.

::: definition def:cexp-kernel (Hạch xác suất)
Cho $(E, \mathcal{E})$ và $(D, \mathcal{D})$ là các không gian đo được. Một **hạch xác suất** từ $E$ đến $D$ là một ánh xạ $\kappa \colon E \times \mathcal{D} \to [0, 1]$ sao cho

1. với mỗi $y \in E$, $B \mapsto \kappa(y, B)$ là một độ đo xác suất trên $(D, \mathcal{D})$;
2. với mỗi $B \in \mathcal{D}$, $y \mapsto \kappa(y, B)$ là $\mathcal{E}$-đo được.

Ta viết $\kappa(y, dx)$ cho phân phối $\kappa(y, \cdot)$.
:::

::: lean def:cexp-kernel
:::

Ma trận chuyển $P$ của một xích Markov trên $S$ là một hạch từ $S$ đến $S$, với $\kappa(i, B) = \sum_{j \in B} P(i, j)$. Trong ví dụ trên, $\kappa(y, dx) = y e^{-yx} \, dx$ trên $(0, \infty)$, và $y \mapsto \kappa(y, (x, \infty)) = e^{-yx}$ liên tục. @fig:cexp-kernel vẽ hạch này như một họ các hàm mật độ.

::: figure fig:cexp-kernel {fig=p3-cexp-kernel width=1.0 panels=2}
Một mô hình hai bước: $Y$ có hàm mật độ $y e^{-y}$, và khi $Y = y$, biến $X$ có phân phối mũ với cường độ $y$. (a) Các hàm mật độ $y e^{-yx}$ của hạch với $y = \frac12, 1, 2, 4$. (b) Biểu đồ tần suất của $20\,000$ giá trị của $X$ và hàm mật độ $2(1 + x)^{-3}$ mà công thức của phép phân rã cho.
:::

::: definition def:cexp-regular (Phân phối có điều kiện chính quy)
Cho $X$ là một phần tử ngẫu nhiên của $(D, \mathcal{D})$ và $Y$ là một phần tử ngẫu nhiên của $(E, \mathcal{E})$. Một **phân phối có điều kiện chính quy** của $X$ khi biết $Y$ là một hạch xác suất $\kappa$ từ $E$ đến $D$ với
$$ \kappa(Y, B) = \mathbb{P}(X \in B \mid Y) \qquad \text{hầu chắc chắn, với mỗi } B \in \mathcal{D} . $$
Nó còn được gọi là phân bố có điều kiện chính quy.
:::

::: lean def:cexp-regular
:::

Vậy một phân phối có điều kiện chính quy là một cách chọn các phiên bản của mọi xác suất có điều kiện $\mathbb{P}(X \in B \mid Y)$ sao cho ta được một độ đo xác suất với mỗi giá trị của $Y$, chính là cách chọn đồng thời tốt mà @ex:cexp-bad-versions đã đòi hỏi. Theo @eq:cexp-defining và bổ đề Doob-Dynkin, $\kappa$ là một phân phối có điều kiện chính quy khi và chỉ khi
$$ \mathbb{P}(X \in B, Y \in A) = \int_A \kappa(y, B) \, \mathbb{P}_Y(dy) \qquad \text{với mọi } A \in \mathcal{E}, \ B \in \mathcal{D} , $$ {#eq:cexp-regular}
trong đó $\mathbb{P}_Y$ là phân phối của $Y$. Nếu $Y$ rời rạc, lấy $\kappa(y, B) = \mathbb{P}(X \in B \mid Y = y)$ khi $\mathbb{P}(Y = y) > 0$, và một phân phối cố định cho các $y$ còn lại. Nếu $(X, Y)$ có hàm mật độ đồng thời, hàm mật độ có điều kiện của P1 (@def:conditional-density) cho $\kappa(y, dx) = f_{X \mid Y}(x \mid y) \, dx$, cũng với một phân phối cố định ở nơi nó không xác định. Trong mô hình hai bước, @eq:cexp-regular chính là cách mô hình được định nghĩa.

## Sự tồn tại cho biến ngẫu nhiên thực

::: theorem thm:cexp-regular-exists (Sự tồn tại của phân phối có điều kiện chính quy)
Cho $X$ là một biến ngẫu nhiên thực và $Y$ là một phần tử ngẫu nhiên của $(E, \mathcal{E})$. Khi đó $X$ có một phân phối có điều kiện chính quy khi biết $Y$. Hai phân phối như vậy, $\kappa$ và $\kappa'$, trùng nhau với $\mathbb{P}_Y$-hầu mọi $y$: $\kappa(y, \cdot) = \kappa'(y, \cdot)$ ở ngoài một tập $\mathbb{P}_Y$-không đáng kể.
:::

::: proof
Với mỗi số hữu tỉ $q$, chọn một phiên bản của $\mathbb{P}(X \le q \mid Y)$ với giá trị trong $[0, 1]$, và theo bổ đề Doob-Dynkin, chọn một hàm đo được $g_q \colon E \to [0, 1]$ với $g_q(Y)$ bằng phiên bản đó. Theo @thm:cexp-properties và @prop:cexp-convergence, các điều sau đúng hầu chắc chắn, với các số hữu tỉ $q < r$:

1. $g_q(Y) \le g_r(Y)$;
2. $g_{q + 1/n}(Y) \to g_q(Y)$ khi $n \to \infty$;
3. $g_{-n}(Y) \to 0$ và $g_n(Y) \to 1$ khi $n \to \infty$.

Với phần 2, các hàm chỉ thị của $\{X \le q + 1/n\}$ giảm về hàm chỉ thị của $\{X \le q\}$, và định lý hội tụ bị trội có điều kiện áp dụng được (@prop:cexp-convergence). Phần 3 tương tự. Đây là một họ đếm được các điều kiện. Gọi $N \in \mathcal{E}$ là tập các $y$ tại đó một trong các bất đẳng thức $g_q(y) \le g_r(y)$ hoặc một trong các giới hạn không đúng. Tập này đo được, vì mỗi điều kiện là một điều kiện đo được trên một họ đếm được các hàm đo được, và $\mathbb{P}_Y(N) = 0$.

Với $y \notin N$, đặt $F(y, x) = \inf_{q > x} g_q(y)$. Theo ba điều kiện trên, $F(y, \cdot)$ không giảm, liên tục phải, và dần tới $0$ và $1$ tại $-\infty$ và $\infty$. Vậy theo N6, @thm:omeas-stieltjes, nó là hàm phân phối của một phân phối duy nhất $\kappa(y, \cdot)$. Với $y \in N$, cho $\kappa(y, \cdot)$ là khối lượng điểm tại $0$.

Với $B = (-\infty, x]$, hàm $y \mapsto \kappa(y, B)$ là giới hạn của $g_{q_n}(y)$ với các số hữu tỉ $q_n \downarrow x$, ở ngoài $N$, nên nó đo được. Định lý hội tụ bị trội có điều kiện cho $\kappa(Y, B) = \lim_n \mathbb{P}(X \le q_n \mid Y) = \mathbb{P}(X \le x \mid Y)$. Vậy lớp các tập Borel $B$ sao cho $y \mapsto \kappa(y, B)$ đo được và $\kappa(Y, B) = \mathbb{P}(X \in B \mid Y)$ chứa các nửa đường thẳng. Lớp này đóng với các hiệu thực sự và các hợp tăng, nhờ tính tuyến tính và định lý hội tụ đơn điệu có điều kiện. Các nửa đường thẳng tạo thành một π-hệ, nên theo định lý π-λ (N6, @thm:salg-pi-lambda), lớp này chứa mọi tập Borel.

Về tính duy nhất, $\kappa(Y, (-\infty, q]) = \kappa'(Y, (-\infty, q])$ hầu chắc chắn với mỗi số hữu tỉ $q$. Vậy các hàm phân phối của $\kappa(y, \cdot)$ và $\kappa'(y, \cdot)$ trùng nhau tại mọi số hữu tỉ, ở ngoài một tập $\mathbb{P}_Y$-không đáng kể. Chúng liên tục phải, nên chúng trùng nhau ở mọi nơi, và các phân phối bằng nhau.
:::

::: lean thm:cexp-regular-exists
:::

Cùng chứng minh này, với vài thay đổi nhỏ, đúng cho $X$ nhận giá trị trong $\mathbb{R}^d$. Nó cũng đúng trong mọi không gian có một song ánh lên một tập con Borel của $\mathbb{R}$ sao cho song ánh đó đo được và có nghịch đảo đo được, chẳng hạn một không gian mêtric khả li đầy đủ. Lấy điều kiện theo $\mathcal{G}$ thay cho $Y$ là trường hợp $(E, \mathcal{E}) = (\Omega, \mathcal{G})$ với $Y(\omega) = \omega$.

## Phép phân rã

Một phân phối có điều kiện chính quy cho phép ta tính mọi kỳ vọng của $(X, Y)$ theo hai bước, trước hết theo $x$ rồi theo $y$.

::: theorem thm:cexp-disintegration (Phép phân rã)
Cho $\kappa$ là một phân phối có điều kiện chính quy của $X$ khi biết $Y$, và cho $f \colon E \times D \to \mathbb{R}$ đo được đối với $\mathcal{E} \otimes \mathcal{D}$. Nếu $f \ge 0$ hoặc $f(Y, X)$ khả tích, thì
$$ \mathbb{E}[f(Y, X)] = \int_E \int_D f(y, x) \, \kappa(y, dx) \, \mathbb{P}_Y(dy) . $$ {#eq:cexp-disintegration}
Nếu $f(Y, X)$ khả tích, thì $\mathbb{E}[f(Y, X) \mid Y] = h(Y)$, với $h(y) = \int_D f(y, x) \, \kappa(y, dx)$ ở nơi $\int_D \lvert f(y, x) \rvert \, \kappa(y, dx) < \infty$ và $h(y) = 0$ trên phần còn lại của $E$, một tập $\mathbb{P}_Y$-không đáng kể.
:::

::: proof
Gọi $\mathcal{C}$ là lớp các tập $C \in \mathcal{E} \otimes \mathcal{D}$ sao cho $y \mapsto \kappa(y, C_y)$ đo được, trong đó $C_y = \{x : (y, x) \in C\}$, và sao cho @eq:cexp-disintegration đúng với $f = \mathbf{1}_C$. Với một hình chữ nhật $C = A \times B$, ta có $\kappa(y, C_y) = \mathbf{1}_A(y) \kappa(y, B)$, và @eq:cexp-disintegration chính là @eq:cexp-regular. Lớp $\mathcal{C}$ đóng với các hiệu thực sự và các hợp tăng, nhờ tính tuyến tính và định lý hội tụ đơn điệu. Các hình chữ nhật tạo thành một π-hệ sinh ra $\mathcal{E} \otimes \mathcal{D}$, nên $\mathcal{C} = \mathcal{E} \otimes \mathcal{D}$ theo định lý π-λ. Nhờ tính tuyến tính, @eq:cexp-disintegration đúng với $f \ge 0$ đơn giản, rồi nhờ định lý hội tụ đơn điệu, nó đúng với $f \ge 0$ đo được, và với $f(Y, X)$ khả tích bằng cách tách $f = f^+ - f^-$. Ở đây $h$ đo được vì nó là giới hạn của các hàm đo được. Với dạng có điều kiện, áp dụng @eq:cexp-disintegration cho $f(y, x) \mathbf{1}_A(y)$. Điều này cho $\mathbb{E}[f(Y, X) \mathbf{1}_{\{Y \in A\}}] = \mathbb{E}[h(Y) \mathbf{1}_{\{Y \in A\}}]$, chính là @eq:cexp-defining cho $\sigma(Y)$.
:::

::: lean thm:cexp-disintegration
:::

Trong ngôn ngữ độ đo, @eq:cexp-disintegration với $f = \mathbf{1}_C$ nói rằng phân phối đồng thời của $(Y, X)$ là $\mathbb{P}_Y \otimes \kappa$, tức là độ đo $C \mapsto \int \kappa(y, C_y) \, \mathbb{P}_Y(dy)$. Việc tách một phân phối trên một tích thành một phân phối của tọa độ thứ nhất và một hạch như vậy là một **phép phân rã độ đo**. Với $X$ và $Y$ độc lập, hạch hằng $\kappa(y, \cdot) = \mathbb{P}_X$ thỏa mãn, và định lý trở thành định lý Tonelli cho phân phối tích.

Trong mô hình hai bước, lấy $f(y, x) = \mathbf{1}\{x > t\}$. Khi đó $h(y) = e^{-yt}$, và
$$ \mathbb{P}(X > t) = \int_0^\infty e^{-yt} \, y e^{-y} \, dy = \frac{1}{(1 + t)^2} . $$
Vậy $X$ có hàm mật độ $2(1 + t)^{-3}$, được vẽ trong @fig:cexp-kernel. Với $f(y, x) = x$, ta được $\mathbb{E}[X \mid Y] = 1/Y$ và $\mathbb{E}[X] = \mathbb{E}[1/Y] = \int_0^\infty e^{-y} \, dy = 1$.

## Lại nói về nghịch lý Borel-Kolmogorov

Một phân phối có điều kiện chính quy chỉ được xác định sai khác một tập $\mathbb{P}_Y$-không đáng kể. Vậy nếu $\mathbb{P}(Y = y_0) = 0$, giá trị của nó tại $y_0$ không được xác định, và một phân phối “khi $Y = y_0$” tự nó không có ý nghĩa. Tính liên tục chọn ra một giá trị.

::: proposition prop:cexp-borel-kolmogorov (Phân phối khi biết một biến cố không đáng kể)
Cho $\kappa$ là một phân phối có điều kiện chính quy của $X$ khi biết một biến thực $Y$, và giả sử $\mathbb{P}(\lvert Y - y_0 \rvert < \varepsilon) > 0$ với mọi $\varepsilon > 0$.

1. Nếu $\kappa'$ bằng $\kappa$ trừ việc $\kappa'(y_0, \cdot)$ là một phân phối khác, và $\mathbb{P}(Y = y_0) = 0$, thì $\kappa'$ cũng là một phân phối có điều kiện chính quy của $X$ khi biết $Y$.
2. Nếu $y \mapsto \kappa(y, B)$ liên tục tại $y_0$, thì $\mathbb{P}(X \in B \mid \lvert Y - y_0 \rvert < \varepsilon) \to \kappa(y_0, B)$ khi $\varepsilon \to 0$.
:::

::: proof
1. Hai hạch chỉ khác nhau trên $\{y_0\}$, một tập $\mathbb{P}_Y$-không đáng kể, nên các tích phân trong @eq:cexp-regular bằng nhau.

2. Theo @eq:cexp-regular với $A = (y_0 - \varepsilon, y_0 + \varepsilon)$, xác suất có điều kiện là trung bình của $\kappa(y, B)$ trên $A$ theo phân phối $\mathbb{P}_Y$. Với $\varepsilon$ nhỏ, hàm dưới dấu tích phân nằm trong một khoảng cách cho trước bất kỳ quanh $\kappa(y_0, B)$ trên $A$, nên trung bình cũng vậy.
:::

::: lean prop:cexp-borel-kolmogorov
:::

Trên mặt cầu của @rem:ce-borel-kolmogorov, hạch của kinh độ khi biết vĩ độ là phân phối đều với mọi vĩ độ, và hạch của vĩ độ khi biết kinh độ có hàm mật độ $\frac12 \cos \varphi$ với mọi kinh độ. Cả hai hạch đều liên tục, và phần 2 chọn ra phân phối đều trên xích đạo và phân phối $\frac12 \cos \varphi \, d\varphi$ trên kinh tuyến $\Lambda = 0$. Đây là các giới hạn mà P1 đã tìm được. Hai câu trả lời thuộc về hai biến khác nhau, $\Phi$ và $\Lambda$, như @pit:ce-condition-on-variable đã cảnh báo.

::: check chk:cexp-regular
1. Cho $Y$ có phân phối đều trên $(0, 1)$, và khi $Y = y$, cho $X$ có phân phối đều trên $(0, y)$. Viết hạch, và tính $\mathbb{E}[X]$ bằng @eq:cexp-disintegration.
2. Chứng minh rằng nếu $X$ và $Y$ độc lập, thì hạch hằng $\kappa(y, \cdot) = \mathbb{P}_X$ là một phân phối có điều kiện chính quy.
3. Trong mô hình hai bước, tìm $\mathbb{P}(X > 1 \mid Y)$.
:::

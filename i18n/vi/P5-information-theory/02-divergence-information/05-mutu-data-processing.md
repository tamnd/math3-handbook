---
title: "Xử lý dữ liệu"
source: content/P5-information-theory/02-divergence-information/05-mutu-data-processing.md
source_hash: "12842da2"
translator: agent
reviewed_by: ""
---

Một máy ảnh chụp một con phố, một chương trình nén bức ảnh, và một chương trình khác đếm số ô tô. Không chương trình nào có thể thêm vào những hiểu biết về con phố mà bức ảnh không có. Bây giờ ta phát biểu và chứng minh khẳng định này.

::: definition def:mutu-markov-triple (Bộ ba Markov) {lean="none: Mathlib có tính độc lập có điều kiện, nhưng dạng này cho ba biến hữu hạn là mới"}
Các biến ngẫu nhiên $X, Y, Z$ chỉ nhận hữu hạn giá trị lập thành một **bộ ba Markov của các biến ngẫu nhiên**, viết là $X \to Y \to Z$, nếu
$$ \mathbb{P}(Z = z \mid X = x, Y = y) = \mathbb{P}(Z = z \mid Y = y) $$ {#eq:mutu-markov}
với mọi $x, y, z$ thỏa mãn $\mathbb{P}(X = x, Y = y) > 0$.
:::

Vậy $Z$ được tạo ra từ $Y$, có thể với yếu tố ngẫu nhiên mới, và không nhìn vào $X$. Nhân @eq:mutu-markov với $\mathbb{P}(X = x \mid Y = y)$. Khi đó định nghĩa nói rằng $X$ và $Z$ độc lập khi biết mỗi giá trị của $Y$ có xác suất dương. Theo @def:mutu-conditional,
$$ X \to Y \to Z \quad \text{khi và chỉ khi} \quad I(X; Z \mid Y) = 0 . $$ {#eq:mutu-markov-information}
Điều kiện này không đổi khi ta đổi chỗ $X$ và $Z$. Vậy $X \to Y \to Z$ khi và chỉ khi $Z \to Y \to X$. Với mỗi hàm $g$, bộ ba $X \to Y \to g(Y)$ là bộ ba Markov.

::: theorem thm:mutu-data-processing (Bất đẳng thức xử lý dữ liệu) {lean="none: Mathlib có bất đẳng thức cho độ phân kỳ, không có bất đẳng thức cho thông tin"}
Cho $X \to Y \to Z$ là một bộ ba Markov gồm các biến chỉ nhận hữu hạn giá trị. **Bất đẳng thức xử lý dữ liệu** là
$$ I(X; Z) \le I(X; Y) . $$ {#eq:mutu-data-processing}
Dấu bằng xảy ra khi và chỉ khi $X \to Z \to Y$ cũng là một bộ ba Markov.
:::

::: proof
Theo @eq:mutu-two-expansions,
$$ I(X; Y) + I(X; Z \mid Y) = I(X; Y, Z) = I(X; Z) + I(X; Y \mid Z) . $$
Ở đây $I(X; Z \mid Y) = 0$ theo @eq:mutu-markov-information. Vậy $I(X; Y) - I(X; Z) = I(X; Y \mid Z) \ge 0$. Hiệu này bằng $0$ khi và chỉ khi $I(X; Y \mid Z) = 0$, tức là $X \to Z \to Y$.
:::

Vì $Z \to Y \to X$ cũng là một bộ ba Markov, nên ta cũng có $I(X; Z) \le I(Z; Y)$. Thông tin giữa hai đầu không vượt quá thông tin trong mỗi mắt xích.

::: example ex:mutu-ten-copies (Mười bản sao có nhiễu)
Cho $X_0$ là một bit cân đối, và cho $X_k$ là một bản sao của $X_{k-1}$, bị sai với xác suất $p$, độc lập với mọi điều xảy ra trước đó. Xác suất $p_k$ để $X_k \ne X_0$ thỏa mãn $p_k = p_{k-1} * p$ với $p_0 = 0$. Từ định nghĩa của $*$ ta được
$$ 1 - 2(a * b) = (1 - 2a)(1 - 2b) . $$ {#eq:mutu-star}
Vậy $1 - 2p_k = (1 - 2p)^k$, và $I(X_0; X_k) = 1 - h(p_k)$ theo @eq:mutu-noisy-bit.

Với $p = 0.1$ và $k = 10$, ta được $p_{10} = \frac12 (1 - 0.8^{10}) = 0.4463$ và $I(X_0; X_{10}) = 0.0083$. Đây là các cột của @fig:mutu-processing. Các cột thấp dần ở mỗi bước, đúng như @thm:mutu-data-processing khẳng định. Với $k$ lớn, thương của hai cột liên tiếp gần với $0.8^2 = 0.64$. @sec:mutu-contraction giải thích số này.
:::

## Các thống kê không làm mất gì

Một hàm $T = g(X)$ của dữ liệu được gọi là một thống kê. Giả sử phân phối của $X$ phụ thuộc vào một biến $U$ chưa biết. Theo @thm:mutu-data-processing, $I(U; T) \le I(U; X)$, và dấu bằng xảy ra khi và chỉ khi $U \to T \to X$. Vậy $T$ không làm mất gì khi và chỉ khi phân phối của dữ liệu khi biết $T$ không phụ thuộc vào $U$. Khi đó, với mỗi phân phối của $U$, mọi điều mà dữ liệu cho biết về $U$ đều nằm trong $T$.

::: example ex:mutu-number-of-heads (Số mặt ngửa)
Một đồng xu ra mặt ngửa với xác suất $U$, trong đó $U$ bằng $0.5$ hoặc $0.9$, mỗi giá trị có xác suất $\frac12$. Ta tung đồng xu $n$ lần. Một từ có $k$ mặt ngửa có xác suất $u^k (1 - u)^{n - k}$ khi $U = u$, nên mọi từ có $k$ mặt ngửa đều có cùng xác suất. Khi biết số mặt ngửa $T$, từ đó có phân phối đều trên $\binom nk$ từ, với cả hai đồng xu. Vậy $I(U; X^n) = I(U; T)$.

Với $n = 3$, tính toán cho $I(U; T) = 0.3691$. Nếu chỉ hỏi cả ba lần tung có đều ra mặt ngửa hay không, thì ta chỉ giữ lại $0.2913$ bit. Nếu chỉ hỏi có ít nhất hai mặt ngửa hay không, thì ta giữ lại $0.2406$ bit. Với $n = 20$, số mặt ngửa cho biết $0.9346$ bit trong số một bit ẩn trong $U$.
:::

## Xử lý dữ liệu cho độ phân kỳ

Một kênh cũng đưa hai phân phối lại gần nhau hơn.

::: theorem thm:mutu-divergence-processing (Xử lý dữ liệu cho độ phân kỳ) {lean="none: Mathlib có kết quả này cho các ánh xạ và cho các hạch"}
Cho $p$ và $q$ là các phân phối trên $\mathcal{X}$, và cho $W$ là một kênh từ $\mathcal{X}$ đến $\mathcal{Y}$. Khi đó
$$ D(pW \,\Vert\, qW) \le D(p \,\Vert\, q) . $$ {#eq:mutu-divergence-processing}
Nói riêng, $d(p(A) \,\Vert\, q(A)) \le D(p \,\Vert\, q)$ với mỗi tập $A \subseteq \mathcal{X}$.
:::

::: proof
Nếu $D(p \,\Vert\, q) = \infty$ thì không có gì phải chứng minh. Giả sử độ phân kỳ này hữu hạn. Cố định $y$, và dùng @lem:mutu-log-sum cho các số $p(x) W_x(y)$ và $q(x) W_x(y)$, mỗi $x$ ứng với một cặp:
$$ (pW)(y) \log \frac{(pW)(y)}{(qW)(y)} \le \sum_{x \in \mathcal{X}} p(x) W_x(y) \log \frac{p(x) W_x(y)}{q(x) W_x(y)} . $$ {#eq:mutu-processing-step}
Một số hạng với $W_x(y) = 0$ bằng $0$. Trong mỗi số hạng khác, thừa số $W_x(y)$ triệt tiêu trong thương. Vậy vế phải là $\sum_x p(x) W_x(y) \log \frac{p(x)}{q(x)}$, trong đó các số hạng với $p(x) = 0$ bằng $0$. Bây giờ lấy tổng theo $y$. Vì $\sum_y W_x(y) = 1$, nên tổng của các vế phải là $D(p \,\Vert\, q)$.

Với khẳng định cuối cùng, cho $W$ gửi $x$ thành $1$ nếu $x \in A$ và thành $0$ trong trường hợp ngược lại. Khi đó $pW$ và $qW$ là các phân phối của hai đồng xu có các xác suất $p(A)$ và $q(A)$.
:::

::: example ex:mutu-die-groups (Một con xúc xắc lệch)
Cho $p$ là con xúc xắc với các xác suất $0.1, 0.1, 0.1, 0.1, 0.1, 0.5$, và cho $q$ là con xúc xắc cân đối. Khi đó $D(p \,\Vert\, q) = 0.4240$. Giả sử ta chỉ thấy số chấm có chẵn hay không. Khi đó các xác suất là $0.7$ và $0.5$, và $d(0.7 \,\Vert\, 0.5) = 0.1187$. Nếu ta chỉ thấy số đó có phải là sáu hay không, thì $d(0.5 \,\Vert\, \frac16) = 0.4240$, và không có gì bị mất.

Kết quả này suy ra từ trường hợp dấu bằng trong bất đẳng thức tổng lôgarit. Khi $q$ dương, có thể gộp hai điểm $x$ mà không mất gì khi và chỉ khi chúng có cùng thương $p(x)/q(x)$. Các mặt từ $1$ đến $5$ đều có thương $0.6$.
:::

Khẳng định cuối cùng của định lý là con đường đi từ một độ phân kỳ đến các biến cố. Nếu một biến cố có xác suất lớn dưới $p$ và xác suất nhỏ dưới $q$, thì độ phân kỳ lớn. @sec:mutu-pinsker và @sec:mutu-testing được xây dựng trên nhận xét này.

::: check chk:mutu-data-processing
1. Cho $X \to Y \to Z$ và $I(X; Y) = 0.2$, $I(Y; Z) = 0.1$. Bạn có thể nói gì về $I(X; Z)$?
2. Cho $X_0 \to X_1 \to \cdots$ là một xích với cùng một ma trận chuyển ở mọi bước, và với các phân phối $p_k$ và $q_k$ sau $k$ bước ứng với hai phân phối ban đầu khác nhau. Chỉ ra rằng $D(p_k \,\Vert\, q_k)$ không bao giờ tăng theo $k$.
3. Nêu một bộ ba Markov $X \to Y \to Z$ với $Z = g(Y)$, trong đó $g$ không phải là đơn ánh, và với $I(X; Z) = I(X; Y) > 0$.
:::

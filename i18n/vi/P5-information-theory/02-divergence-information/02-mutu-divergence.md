---
title: "Độ phân kỳ của hai phân phối"
source: content/P5-information-theory/02-divergence-information/02-mutu-divergence.md
source_hash: "1649aa8b"
translator: agent
reviewed_by: ""
---

Cái giá của một niềm tin sai trong @eq:mutu-cost là một tổng theo hai mặt của một đồng xu. Tổng này cũng có nghĩa với mỗi tập hữu hạn.

Như trong Chương 1, ta đặt $0 \log 0 = 0$. Ta cũng đặt $0 \log \frac0t = 0$ với mỗi $t \ge 0$, và $s \log \frac s0 = \infty$ với $s > 0$. Quy ước cuối cùng nói rằng một niềm tin có thể sai đến vô hạn: đó là khi niềm tin gán xác suất $0$ cho một điều vẫn xảy ra.

::: definition def:mutu-divergence (Độ phân kỳ của hai phân phối) {lean="none: Mathlib có độ phân kỳ cho các độ đo hữu hạn, tính bằng nat"}
Cho $p$ và $q$ là các phân phối trên tập hữu hạn $\mathcal{X}$. **Độ phân kỳ của hai phân phối** $p$ và $q$ là
$$ D(p \,\Vert\, q) = \sum_{x \in \mathcal{X}} p(x) \log \frac{p(x)}{q(x)} . $$ {#eq:mutu-divergence}
Độ phân kỳ bằng $\infty$ nếu có một $x$ với $q(x) = 0 < p(x)$, và là một số hữu hạn nếu không có $x$ nào như vậy. Với hai đồng xu có các xác suất $a$ và $b$ ta viết
$$ d(a \,\Vert\, b) = a \log \frac ab + (1 - a) \log \frac{1 - a}{1 - b} . $$ {#eq:mutu-two-coins}
:::

Phân phối thứ nhất là phân phối đúng, và phân phối thứ hai là niềm tin. Thứ tự này quan trọng.

Độ phân kỳ có nhiều tên gọi. Trong P2 tên của nó là độ phân kỳ Kullback-Leibler, trong P3 là entropy tương đối, và P8 làm việc với một phiếm hàm được gọi là entropy. Các tập đó dùng lôgarit tự nhiên. Vì vậy các số ở đó bằng các số ở đây nhân với $\ln 2 = 0.693$.

::: example ex:mutu-two-coins (Hai sai lầm của người chơi)
Hai cái giá của @sec:mutu-opening là $d(0.5 \,\Vert\, 0.9) = 0.737$ và $d(0.9 \,\Vert\, 0.5) = 0.531$. Với niềm tin rằng đồng xu cân đối, @eq:mutu-two-coins cho $d(a \,\Vert\, \frac12) = 1 - h(a)$, trong đó $h(a)$ là entropy của một đồng xu. Vậy $d(a \,\Vert\, \frac12)$ không vượt quá $1$. Theo chiều kia thì không có cận nào: $d(\frac12 \,\Vert\, b)$ tiến tới $\infty$ khi $b \to 0$ hoặc $b \to 1$. @fig:mutu-divergence cho thấy cả hai chiều.
:::

::: figure fig:mutu-divergence {fig=p5-mutu-divergence width=1.0 panels=2}
Bên trái: cái giá $d(0.5 \,\Vert\, b)$ của niềm tin $b$ khi đồng xu cân đối. Giá này bằng $0$ với $b = 0.5$ và tăng ra vô hạn ở cả hai đầu. Bên phải: cái giá $d(a \,\Vert\, 0.5)$ của niềm tin rằng đồng xu cân đối khi xác suất là $a$. Giá này không bao giờ lớn hơn $1$. Các chấm là hai sai lầm của người chơi, $0.737$ và $0.531$.
:::

Entropy đo cái giá của một phân phối với một người chơi biết phân phối đó, còn độ phân kỳ là phần mà một niềm tin sai cộng thêm vào. Nếu $D(p \,\Vert\, q) < \infty$, ta có thể tách lôgarit của thương, và
$$ \sum_{x : p(x) > 0} p(x) \log \frac1{q(x)} = H(p) + D(p \,\Vert\, q) . $$ {#eq:mutu-cross}
Trong ví dụ với tám chữ cái, đẳng thức này là $4.25 = 3 + 1.25$.

## Độ phân kỳ không bao giờ âm

::: theorem thm:mutu-nonnegative (Độ phân kỳ không bao giờ âm) {lean="none: Mathlib có trường hợp xảy ra dấu bằng"}
Với mọi phân phối $p$ và $q$ trên $\mathcal{X}$, ta có $D(p \,\Vert\, q) \ge 0$, và dấu bằng xảy ra khi và chỉ khi $p = q$.
:::

::: proof
Nếu $D(p \,\Vert\, q) = \infty$, thì $p(x) > 0 = q(x)$ với một $x$ nào đó. Vậy $p \ne q$, và bất đẳng thức là ngặt. Giả sử $D(p \,\Vert\, q) < \infty$. Khi đó cả hai tổng trong
$$ D(p \,\Vert\, q) = \sum_{x : p(x) > 0} p(x) \log \frac1{q(x)} - \sum_{x : p(x) > 0} p(x) \log \frac1{p(x)} $$
đều hữu hạn. Theo @lem:entr-gibbs, tổng thứ nhất ít nhất là bằng tổng thứ hai, và hai tổng bằng nhau khi và chỉ khi $q = p$.
:::

Vậy chỉ niềm tin đúng mới không mất gì. Với phân phối đều $u$ trên $m$ chữ cái, $D(p \,\Vert\, u) = \log m - H(p)$. Định lý nói lại rằng $H(p) \le \log m$, và cho biết phần còn thiếu là gì: đó là độ phân kỳ so với phân phối đều.

## Bất đẳng thức tổng lôgarit

Nhiều bất đẳng thức của chương này so sánh một tổng các số hạng $a_i \log(a_i/b_i)$ với một số hạng duy nhất lập từ tổng của mỗi dãy. Lấy $a = (3, 1)$ và $b = (1, 1)$. Tổng là $3 \log 3 + 0 = 4.755$. Các tổng của hai dãy cho $4 \log \frac42 = 4$. Cộng trước rồi mới lấy thương thì mất đi một phần.

::: lemma lem:mutu-log-sum (Bất đẳng thức tổng lôgarit) {lean="none: một liên kết mới, trường hợp hai số hạng là bài tập Lean của chương này"}
Cho $a_1, \ldots, a_n$ và $b_1, \ldots, b_n$ là các số không âm có tổng lần lượt là $a$ và $b$. **Bất đẳng thức tổng lôgarit** là
$$ \sum_{i=1}^n a_i \log \frac{a_i}{b_i} \ge a \log \frac ab . $$ {#eq:mutu-log-sum}
Dấu bằng xảy ra khi và chỉ khi $a_i b = b_i a$ với mọi $i$. Phát biểu này bao gồm cả trường hợp hai vế đều bằng $\infty$.
:::

::: proof
Cho $a = 0$. Khi đó mọi $a_i$ bằng $0$, cả hai vế bằng $0$, và $a_i b = 0 = b_i a$.

Cho $a > 0$ và $b = 0$. Khi đó mọi $b_i$ bằng $0$ và có một $a_i$ dương. Cả hai vế bằng $\infty$, và $a_i b = 0 = b_i a$ với mọi $i$.

Cho $a > 0$ và $b > 0$. Khi đó $p_i = a_i/a$ và $q_i = b_i/b$ là hai phân phối. Nếu $b_i = 0 < a_i$ với một $i$ nào đó, thì vế trái là $\infty$, còn vế phải hữu hạn. Ở đây $a_i b > 0 = b_i a$, đúng như khẳng định. Nếu không có $i$ nào như vậy, thì mọi số hạng đều hữu hạn. Với $a_i > 0$ ta có $\log \frac{a_i}{b_i} = \log \frac{p_i}{q_i} + \log \frac ab$, nên
$$ \sum_{i=1}^n a_i \log \frac{a_i}{b_i} = a \, D(p \,\Vert\, q) + a \log \frac ab . $$
Theo @thm:mutu-nonnegative, tổng này ít nhất là $a \log \frac ab$, và dấu bằng xảy ra khi và chỉ khi $p = q$. Điều kiện này có nghĩa là $a_i b = b_i a$ với mọi $i$.
:::

Trong ví dụ trên, $D(p \,\Vert\, q)$ là độ phân kỳ của $(\frac34, \frac14)$ so với $(\frac12, \frac12)$, bằng $0.189$. Phần chênh lệch là $4 \cdot 0.189 = 0.755$.

## Quy tắc dây chuyền

Cho $p$ và $q$ là các phân phối trên các cặp $(x, y)$. Ta so sánh chúng theo hai bước: trước hết là các phân phối của $x$, sau đó là các phân phối của $y$ khi cho trước $x$. Viết $p(x, y) = p_1(x) V_x(y)$ và $q(x, y) = q_1(x) W_x(y)$. Ở đây $p_1$ và $q_1$ là các phân phối biên trên $\mathcal{X}$, còn $V_x$ và $W_x$ là các phân phối có điều kiện. Nếu $p_1(x) = 0$ hoặc $q_1(x) = 0$, thì có thể lấy một phân phối bất kỳ làm $V_x$ hoặc $W_x$.

::: proposition prop:mutu-divergence-chain (Quy tắc dây chuyền cho độ phân kỳ) {lean="none: Mathlib có một dạng cho các hạch"}
Với các phân phối $p$ và $q$ trên $\mathcal{X} \times \mathcal{Y}$ như trên,
$$ D(p \,\Vert\, q) = D(p_1 \,\Vert\, q_1) + \sum_{x : p_1(x) > 0} p_1(x) \, D(V_x \,\Vert\, W_x) . $$ {#eq:mutu-divergence-chain}
Cả hai vế có thể bằng $\infty$. Nói riêng, $D(p^n \,\Vert\, q^n) = n D(p \,\Vert\, q)$ với các phân phối $p$ và $q$ trên $\mathcal{X}$ và với $n \ge 1$.
:::

::: proof
Nếu $q_1(x) = 0 < p_1(x)$ với một $x$ nào đó, thì $D(p_1 \,\Vert\, q_1) = \infty$. Có một $y$ với $p(x, y) > 0 = q(x, y)$, nên vế trái cũng bằng $\infty$. Giả sử không có $x$ nào như vậy. Khi đó một cặp với $p(x, y) > 0$ có $q(x, y) = 0$ khi và chỉ khi $W_x(y) = 0 < V_x(y)$. Vậy một lần nữa hai vế cùng lúc bằng $\infty$.

Trong trường hợp còn lại, mọi số hạng đều hữu hạn. Với $p(x, y) > 0$ ta có
$$ \log \frac{p(x, y)}{q(x, y)} = \log \frac{p_1(x)}{q_1(x)} + \log \frac{V_x(y)}{W_x(y)} . $$
Nhân với $p_1(x) V_x(y)$ và lấy tổng theo mọi cặp. Vì $\sum_y V_x(y) = 1$, nên phần thứ nhất cho $D(p_1 \,\Vert\, q_1)$. Phần thứ hai cho tổng trong @eq:mutu-divergence-chain.

Với $p^n$ và $q^n$, mẫu cuối cùng độc lập với $n - 1$ mẫu đầu tiên. Vậy $V_x = p$ và $W_x = q$ với mỗi từ $x$ có độ dài $n - 1$, và $D(p^n \,\Vert\, q^n) = D(p^{n-1} \,\Vert\, q^{n-1}) + D(p \,\Vert\, q)$. Quy nạp theo $n$ cho khẳng định.
:::

Vậy $100$ lần tung của người chơi thứ nhất có giá $100 \cdot 0.737 = 73.7$ lần gấp đôi, như trong @sec:mutu-opening.

## Độ phân kỳ không phải là một mêtric

::: pitfall pit:mutu-metric (Độ phân kỳ không phải là một khoảng cách)
Độ phân kỳ dương với hai phân phối khác nhau, và bằng $0$ với hai phân phối bằng nhau. Một khoảng cách đòi hỏi nhiều hơn. Độ phân kỳ không đối xứng: xem $0.737$ và $0.531$ trong @ex:mutu-two-coins. Bất đẳng thức tam giác cũng không đúng. Với các xác suất $0.5$, $0.7$ và $0.9$ ta có
$$ d(0.5 \,\Vert\, 0.7) + d(0.7 \,\Vert\, 0.9) = 0.1258 + 0.2217 = 0.3475 < 0.7370 = d(0.5 \,\Vert\, 0.9) . $$
Hai sai lầm nhỏ gộp lại có thể có giá lớn hơn hai lần giá của mỗi sai lầm. Nên so sánh độ phân kỳ với bình phương của một khoảng cách: một bước dài gấp đôi có giá lớn gấp khoảng bốn lần. @sec:mutu-pinsker và @sec:mutu-max-entropy phát biểu chính xác sự so sánh này.
:::

::: check chk:mutu-divergence
1. Tính $D(p \,\Vert\, q)$ và $D(q \,\Vert\, p)$ với $p = (\frac12, \frac12, 0)$ và $q = (\frac14, \frac14, \frac12)$.
2. Cho $p$ là một phân phối trên $\mathcal{X}$, cho $A$ là một tập với $p(A) > 0$, và đặt $p_A(x) = p(x)/p(A)$ với $x \in A$ và $p_A(x) = 0$ tại các chữ cái khác. Tính $D(p_A \,\Vert\, p)$.
3. Với các số không âm nào thì bất đẳng thức tổng lôgarit có $b_1 = \cdots = b_n = 1$ trở thành đẳng thức?
:::

---
title: "Siêu đồ thị k-phần đầy đủ"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/03-esst-partite.md
source_hash: "6a781a35"
translator: agent
reviewed_by: ""
---

Cận Kővári-Sós-Turán (@thm:tur-kst) nói rằng một đồ thị có mật độ dương chứa $K_{t,t}$ khi $n$ đủ lớn. Erdős đã chứng minh điều tương tự cho các siêu đồ thị năm 1964 [@erdos1964a]. Đây là bước biến nhiều bản sao thành một đồ thị thổi phồng.

::: definition def:esst-complete-partite (Siêu đồ thị k-phần đầy đủ)
Cho $k \ge 2$. Một siêu đồ thị $k$-đều là [$k$-phần]{.idx} nếu chia được các đỉnh của nó thành $k$ lớp, có thể có lớp rỗng, sao cho mỗi cạnh có đúng một đỉnh trong mỗi lớp. Một **siêu đồ thị k-phần đầy đủ** có $k$ lớp khác rỗng rời nhau $V_1, \dots, V_k$, và các cạnh của nó là tất cả các tập có đúng một đỉnh trong mỗi lớp. Nếu mọi lớp đều có $t \ge 1$ đỉnh, ta viết $K^{(k)}(t)$.
:::

Siêu đồ thị $K^{(k)}(t)$ có $kt$ đỉnh và $t^k$ cạnh. Với $k = 2$ nó là $K_{t,t}$. Siêu đồ thị $K^{(3)}(2)$ có các lớp $\{1, 1'\}$, $\{2, 2'\}$, $\{3, 3'\}$ và 8 cạnh. Đó là 8 tam giác của khối bát diện.

::: pitfall pit:esst-partite (Chia được thành phần và tô màu được)
Trong một siêu đồ thị $k$-phần, mỗi cạnh có một đỉnh trong mỗi lớp. Chỉ đòi hỏi không có cạnh nào nằm bên trong một lớp là chưa đủ. Lấy tất cả các bộ ba trên 4 đỉnh. Các lớp $\{1, 2\}$ và $\{3, 4\}$ không có cạnh nào bên trong. Nhưng siêu đồ thị này không phải là 3-phần: với 3 lớp, có hai trong 4 đỉnh nằm cùng một lớp, và một bộ ba nào đó chứa cả hai đỉnh này.
:::

::: theorem thm:esst-erdos-partite (Erdős)
Cho $k \ge 2$ và $t \ge 1$. Có một $n_0$, phụ thuộc vào $k$ và $t$, sao cho mọi siêu đồ thị $k$-đều trên $n \ge n_0$ đỉnh có nhiều hơn $n^{k - 1/t^{k-1}}$ cạnh đều chứa $K^{(k)}(t)$.
:::

Chứng minh dùng quy nạp theo $k$. Nó tìm một tập $T$ gồm $t$ đỉnh mà các siêu đồ thị liên kết của chúng có một phần chung lớn, rồi áp dụng trường hợp $k - 1$ cho phần chung này. @fig:esst-partite cho thấy bước đi từ $k = 3$ đến $k = 2$. *Siêu đồ thị liên kết* (link) của một đỉnh $x$ là siêu đồ thị $(k-1)$-đều gồm tất cả các tập $S$ sao cho $S \cup \{x\}$ là một cạnh và $x \notin S$.

::: figure fig:esst-partite {fig=d7-esst-partite width=1}
Bước đi từ $k = 3$ đến $k = 2$ với $t = 2$. (a) Đồ thị liên kết của $x$ và (b) đồ thị liên kết của $y$ là hai đồ thị trên cùng sáu đỉnh. (c) Phần chung của chúng có một chu trình 4 đỉnh, tức là $K_{2,2}$ với các lớp $\{1, 2\}$ và $\{4, 5\}$. Cùng với lớp $\{x, y\}$, nó cho 8 cạnh của $K^{(3)}(2)$.
:::

::: proof
Với $t = 1$, một cạnh là đủ, và siêu đồ thị có nhiều hơn $n^{k-1} \ge 1$ cạnh. Vậy cho $t \ge 2$. Ta quy nạp theo $k$.

*Trường hợp $k = 2$.* Theo @thm:tur-kst với $s = t$, một đồ thị không chứa $K_{t,t}$ có nhiều nhất $\frac{1}{2} (t-1)^{1/t} n^{2 - 1/t} + \frac{1}{2} (t-1) n$ cạnh. Ta có $(t-1)^{1/t} \le t^{1/t} < 2$, vì $t < 2^t$. Vậy số hạng thứ nhất là $c \, n^{2 - 1/t}$ với một hằng số $c < 1$. Số hạng thứ hai là $o(n^{2 - 1/t})$. Vậy với $n$ lớn, tổng này nhỏ hơn $n^{2 - 1/t}$.

*Bước quy nạp.* Cho $k \ge 3$, và giả sử định lý đúng với $k - 1$, với số $n_0(k - 1, t)$. Cho $\mathcal{G}$ có $n$ đỉnh và $e > n^{k - 1/t^{k-1}}$ cạnh. Với một tập $S$ gồm $k - 1$ đỉnh, gọi $d(S)$ là số cạnh chứa $S$. Khi đó $\sum_S d(S) = ke$, nên trung bình của $d(S)$ trên tất cả $\binom{n}{k-1}$ tập là
$$ a = \frac{ke}{\binom{n}{k-1}} \ge \frac{k! \, e}{n^{k-1}} > k! \; n^{1 - 1/t^{k-1}} . $$
Đếm các cặp $(T, S)$ sao cho $T$ là một tập gồm $t$ đỉnh và $S \cup \{x\}$ là một cạnh với mỗi $x \in T$. Mỗi $S$ nằm trong $\binom{d(S)}{t}$ cặp. Đặt $\varphi(z) = z (z - 1) \cdots (z - t + 1)/t!$ với $z \ge t - 1$, và $\varphi(z) = 0$ với $z < t - 1$. Hàm này lồi trên $\mathbb{R}$, và $\varphi(d) = \binom{d}{t}$ với mỗi số nguyên $d \ge 0$. Theo bất đẳng thức Jensen (@thm:jensen), số cặp ít nhất là $\binom{n}{k-1} \varphi(a)$. Có $\binom{n}{t} \le n^t/t!$ tập $T$. Nếu $a \ge t$ thì $\varphi(a) \ge (a - t + 1)^t/t!$. Vậy có một $T$ nằm trong ít nhất
$$ \frac{\binom{n}{k-1} \, \varphi(a)}{\binom{n}{t}} \ge \binom{n}{k-1} \left( \frac{a - t + 1}{n} \right)^t $$ {#eq:esst-link}
cặp. Cố định một $T$ như vậy, và gọi $\mathcal{G}_T$ là siêu đồ thị $(k-1)$-đều gồm các tập $S$ trong các cặp của nó.

*Khi $n$ lớn.* Vì $t \ge 2$, số $n^{1 - 1/t^{k-1}}$ tiến tới vô cực. Vậy có một $n_1$, phụ thuộc vào $k$ và $t$, sao cho với $n \ge n_1$ ta có
$$ a - t + 1 \ge (k! - 1) \, n^{1 - 1/t^{k-1}} \qquad \text{và} \qquad \binom{n}{k-1} \ge \frac{n^{k-1}}{2 \, (k-1)!} . $$
Vậy $a - t + 1 \ge k! - 1 \ge 5$. Do đó $a \ge t$, và vế phải của @eq:esst-link ít nhất là
$$ \frac{(k! - 1)^t}{2 \, (k - 1)!} \; n^{k - 1 - 1/t^{k-2}} > n^{(k-1) - 1/t^{k-2}} , $$
vì $(k! - 1)^t \ge (k! - 1)^2 > 2 \, (k-1)!$ với $k \ge 3$. Cho $n \ge n_0(k, t) = \max(n_1, n_0(k-1, t))$. Khi đó $\mathcal{G}_T$ chứa $K^{(k-1)}(t)$ theo giả thiết quy nạp. Các đỉnh của nó không nằm trong $T$, vì một cạnh $S$ của $\mathcal{G}_T$ không chứa đỉnh nào của $T$, và mỗi đỉnh của $K^{(k-1)}(t)$ nằm trong một cạnh. Vậy $T$ và $k - 1$ lớp của $K^{(k-1)}(t)$ là $k$ lớp rời nhau có kích thước $t$. Mỗi tập có một đỉnh trong mỗi lớp là $S \cup \{x\}$ với một cạnh $S$ của $\mathcal{G}_T$ và một $x \in T$, nên nó là một cạnh của $\mathcal{G}$.
:::

::: corollary cor:esst-partite-zero (Siêu đồ thị k-phần có mật độ Turán 0)
Cho $\mathcal{H}$ là một siêu đồ thị $k$-đều, $k$-phần, có ít nhất một cạnh. Khi đó $\pi(\mathcal{H}) = 0$. Với mỗi $\varepsilon > 0$ và $t \ge 1$, mọi siêu đồ thị $k$-đều trên $n$ đỉnh có ít nhất $\varepsilon n^k$ cạnh đều chứa $K^{(k)}(t)$ khi $n$ đủ lớn theo $k$, $t$ và $\varepsilon$.
:::

::: proof
Vì $n^{-1/t^{k-1}} \to 0$, ta có $\varepsilon n^k > n^{k - 1/t^{k-1}}$ với $n$ lớn. Điều này cho khẳng định thứ hai. Bây giờ $\mathcal{H}$ được chứa trong $K^{(k)}(t)$ với $t = v(\mathcal{H})$, vì mỗi lớp của $\mathcal{H}$ có nhiều nhất $t$ đỉnh. Vậy với mỗi $\varepsilon > 0$ và mọi $n$ đủ lớn, ta được $\operatorname{ex}(n, \mathcal{H}) < \varepsilon n^k$. Vì $\binom{n}{k} \ge n^k/(2 \, k!)$ với $n$ lớn, thương nhỏ hơn $2 \, k! \, \varepsilon$. Vậy $\pi(\mathcal{H}) = 0$.
:::

::: example ex:esst-partite-numbers (Khi nào định lý cho biết điều gì đó?)
Cho $k = 3$ và $t = 2$. Cận là $n^{3 - 1/4} = n^{2.75}$. Một siêu đồ thị trên $n$ đỉnh có ít hơn $n^3/6$ cạnh, nên giả thiết chỉ có thể đúng nếu $n^{-1/4} < 1/6$, tức là $n > 6^4 = 1296$. Với $t = 3$, số mũ là $3 - 1/9$, và ta cần $n > 6^9 = 10\,077\,696$. Định lý là một khẳng định về $n$ lớn. Số mũ gần với $k$, và chưa biết nó có phải là số mũ tốt nhất hay không: @exr:esst-random-partite cho một cận dưới với số mũ nhỏ hơn.
:::

::: check chk:esst-partite
1. Siêu đồ thị $K^{(3)}(4)$ có bao nhiêu cạnh, và mật độ của nó là bao nhiêu khi xem như một siêu đồ thị trên 12 đỉnh?
2. Trong chứng minh, vì sao không cạnh nào của $\mathcal{G}_T$ chứa một đỉnh của $T$?
3. Định lý tìm ra siêu đồ thị nào khi $t = 1$?
:::

---
title: Độ bền
source: content/D3-graph-theory/04-hamiltonicity/04-ham-toughness.md
source_hash: "2b06aad1"
translator: agent
reviewed_by: ""
---

D1 đã đưa ra một phép thử mà mọi đồ thị Hamilton phải qua (@prop:conn-hamilton-components): bỏ đi $k \ge 1$ đỉnh để lại nhiều nhất $k$ thành phần. Chvátal biến phép thử này thành một con số [@chvatal1973]. Với một đồ thị $H$, gọi $c(H)$ là số thành phần của nó.

::: definition def:ham-toughness (Độ bền)
Cho $G$ là một đồ thị không đầy đủ. **Độ bền của đồ thị** $G$ là
$$ t(G) = \min \frac{\lvert S \rvert}{c(G - S)} , $$
trong đó cực tiểu chạy trên các tập đỉnh $S$ với $c(G - S) \ge 2$. Với một đồ thị đầy đủ, $t(K_n) = \infty$. Một đồ thị là *$t$-bền* nếu $t(G) \ge t$.
:::

::: lean def:ham-toughness
:::

Vậy $G$ là $t$-bền khi việc bỏ đi một tập $S$ bất kỳ để lại nhiều nhất $\lvert S \rvert / t$ thành phần, hoặc một thành phần. Một đồ thị không liên thông có $t(G) = 0$, với $S$ rỗng. Một tập $S$ với $\lvert S \rvert = \kappa(G)$ tách $G$ cho $t(G) \le \kappa(G)/2$.

::: theorem thm:ham-tough-necessary (Đồ thị Hamilton là 1-bền)
Mọi đồ thị Hamilton đều 1-bền. Mọi đồ thị có đường đi Hamilton đều thỏa $c(G - S) \le \lvert S \rvert + 1$ với mọi tập đỉnh $S$.
:::

::: proof
Cho $S$ là một tập đỉnh với $c(G - S) \ge 2$. Khi đó $S$ khác rỗng, vì một đồ thị Hamilton là liên thông, và @prop:conn-hamilton-components cho $c(G - S) \le \lvert S \rvert$. Vậy $\lvert S \rvert / c(G - S) \ge 1$. Với một đồ thị có đường đi Hamilton, bỏ các đỉnh của $S$ khỏi một đường đi Hamilton. Đường đi vỡ thành nhiều nhất $\lvert S \rvert + 1$ mảnh, và mỗi thành phần của $G - S$ chứa một trong số chúng.
:::

::: lean thm:ham-tough-necessary
:::

@fig:ham-toughness cho thấy một đồ thị không qua phép thử. Hai đỉnh có màu $s$ và $t$ của nó để lại ba thành phần, nên $t(G) \le 2/3$, và $G$ không có chu trình Hamilton. Nó có một đường đi Hamilton, phù hợp với phần thứ hai của định lý.

::: figure fig:ham-toughness {fig=d3-ham-toughness width=0.6}
Một đồ thị với $t(G) \le 2/3$. Tập $S = \{s, t\}$ để lại ba thành phần: tam giác $abc$, cạnh $de$ và đỉnh $f$. Vậy $G$ không là đồ thị Hamilton, nhưng nó có một đường đi Hamilton.
:::

## Đồ thị Petersen

Chiều ngược lại của @thm:ham-tough-necessary sai, và đồ thị Petersen cho thấy điều đó. Lấy một tập độc lập $S$ gồm 4 đỉnh, kích thước lớn nhất có thể. Mỗi đỉnh của $S$ có ba láng giềng, và $12$ cạnh tại $S$ là phân biệt. $6$ đỉnh còn lại giữ $15 - 12 = 3$ cạnh. Mỗi đỉnh trong 6 đỉnh đó giữ ít nhất một trong các cạnh này, vì một đỉnh có cả ba láng giềng trong $S$ sẽ mở rộng $S$ thành một tập độc lập 5 đỉnh. Vậy 3 cạnh tạo thành một cặp ghép hoàn hảo, và $c(G - S) = 3$. Điều này cho $t \le 4/3$.

Hàm `Toughness` của `examples/D3/hamilton` thử mọi $2^{10}$ tập và không tìm được tỉ số nào nhỏ hơn, nên đồ thị Petersen có độ bền đúng bằng $4/3$. Nó hơn 1-bền, và @sec:ham-obstructions chứng minh rằng nó không có chu trình Hamilton. Hàm chạy trong thời gian tỉ lệ với $2^n (n + m)$, nên nó chỉ dùng được cho các đồ thị nhỏ.

## Giả thuyết Chvátal

Chvátal hỏi liệu độ bền lớn hơn một chút có đủ không.

::: remark rem:ham-chvatal-tough (Giả thuyết Chvátal)
Chvátal đã giả thuyết rằng có một số $t_0$ sao cho mọi đồ thị $t_0$-bền có ít nhất ba đỉnh đều là đồ thị Hamilton.
:::

Câu hỏi này còn mở. Trong nhiều năm $t_0 = 2$ là phỏng đoán tự nhiên. Giá trị này không đúng.

::: theorem thm:ham-bauer (Bauer, Broersma và Veldman) {lean="none: needs toughness and an explicit family of graphs; the proof is long"}
Với mọi $\varepsilon > 0$ có một đồ thị không có chu trình Hamilton mà độ bền của nó ít nhất là $9/4 - \varepsilon$.
:::

Ta không chứng minh điều này. Các đồ thị của [@bauer2000] được xây từ nhiều bản sao của một đồ thị nhỏ. Chúng được dán lại sao cho một chu trình Hamilton của toàn bộ đồ thị sẽ phải đi qua một bản sao theo một cách không thể. Vậy nếu $t_0$ tồn tại, nó ít nhất là $9/4$.

Độ bền cũng cho các điều kiện đủ cho các cấu trúc yếu hơn. Chẳng hạn, mọi đồ thị 1-bền $G$ có số đỉnh chẵn đều có một cặp ghép hoàn hảo. Ta kiểm tra điều kiện của định lý Tutte (@thm:gmat-tutte). Đồ thị liên thông, nên $\operatorname{odd}(G) = 0$. Với một tập $S$ khác rỗng, hoặc $G - S$ có nhiều nhất một thành phần, hoặc $\operatorname{odd}(G - S) \le c(G - S) \le \lvert S \rvert$.

::: check chk:ham-toughness
1. Hãy tính $t(C_n)$ với $n \ge 4$, và $t(P_n)$ với $n \ge 3$.
2. Chứng minh rằng $t(G) \le \delta(G)/2$ với một đồ thị không đầy đủ.
3. Hãy tìm một đường đi Hamilton trong đồ thị của @fig:ham-toughness.
:::

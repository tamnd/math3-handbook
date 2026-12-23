---
title: "Cận cho ma trận"
source: content/D7-extremal-combinatorics/03-bipartite-turan/02-zara-matrix.md
source_hash: "66fc6c7b"
translator: agent
reviewed_by: ""
---

Phép đếm các cặp trong một cột dùng được với mọi $s$ và $t$. Ta đếm các tập gồm $s$ số 1 trong một cột. @fig:zara-double-count cho thấy trường hợp $s = 2$.

::: figure fig:zara-double-count {fig=d7-zara-double-count width=1}
Phép đếm hai cách với $s = 2$. (a) Một ma trận có 4 hàng và 5 cột. Các cột có 3, 2, 2, 2, 2 số 1. (b) Các cặp số 1 trong mỗi cột, vẽ thành các cung nối các hàng. (c) Các cặp hàng, và số cột chứa mỗi cặp. Các tổng là $3 + 1 + 1 + 1 + 1 = 7$ ở (b) và $2 + 1 + 1 + 1 + 1 + 1 = 7$ ở (c). Cặp 12 xuất hiện hai lần, nên có một hình chữ nhật trên các hàng 1 và 2.
:::

::: theorem thm:zara-kst-matrix (Kővári, Sós và Turán)
Với mọi số nguyên $m, n, s, t \ge 1$, ta có
$$ z(m, n; s, t) \le (t - 1)^{1/s} \, m \, n^{1 - 1/s} + (s - 1) \, n . $$ {#eq:zara-kst}
:::

Đây là dạng ma trận của **định lý Kővári-Sós-Turán** [@kovari1954]. Chứng minh có hai bước. Trước hết ta đếm các cặp gồm một cột và $s$ số 1 của cột đó. Sau đó ta dùng việc tổng các lũy thừa bậc $s$ nhỏ nhất khi mọi số hạng bằng nhau.

::: proof
Lấy một ma trận không có khối toàn số 1 nào cỡ $s$ nhân $t$, và gọi $c_j$ là số các số 1 ở cột $j$. Đếm các cặp $(S, j)$ sao cho $S$ là một tập gồm $s$ hàng và cột $j$ có số 1 ở mọi hàng của $S$. Cột $j$ nằm trong $\binom{c_j}{s}$ cặp. Một tập $S$ nằm trong không quá $t - 1$ cặp, vì $t$ cột sẽ cho một khối. Vậy
$$ \sum_{j=1}^{n} \binom{c_j}{s} \le (t - 1) \binom{m}{s} \le \frac{(t - 1) \, m^s}{s!} . $$ {#eq:zara-count}
Đặt $y_j = \max(c_j - s + 1, 0)$. Nếu $c_j \ge s$ thì mỗi thừa số trong $s$ thừa số của $c_j (c_j - 1) \cdots (c_j - s + 1)$ ít nhất bằng $y_j$. Nếu $c_j < s$ thì $y_j = 0$. Vậy $\binom{c_j}{s} \ge y_j^s/s!$ trong cả hai trường hợp, và @eq:zara-count cho $\sum_j y_j^s \le (t - 1) \, m^s$.

Gọi $\bar y$ là trung bình của $n$ số $y_j$. Hàm $y \mapsto y^s$ là hàm lồi với $y \ge 0$, nên $\bar y^s \le \frac{1}{n} \sum_j y_j^s$. Do đó
$$ \bar y \le \left( \frac{(t - 1) \, m^s}{n} \right)^{1/s} = (t - 1)^{1/s} \, m \, n^{-1/s} . $$
Cuối cùng, $c_j \le y_j + s - 1$ với mỗi $j$. Vậy số các số 1 là $\sum_j c_j \le n \bar y + (s - 1) n$, và số này không quá vế phải của @eq:zara-kst.
:::

::: example ex:zara-kst-numbers (Cận này tốt đến đâu?)
Với $s = t = 2$ và $m = n$, cận là $n^{3/2} + n$. Với $n = 7$, cận là $7 \sqrt 7 + 7 \approx 25.52$, nên nó cho phép 25 số 1. Giá trị đúng là 21. Phần mất mát đến từ bước $\binom{m}{s} \le m^s/s!$ và từ các số $y_j$. Mục tiếp theo tránh cả hai điều này với $s = 2$.

Hai chiều của ma trận có vai trò khác nhau. Với $m = 3$ và $n = 12$, cận cho $3 \sqrt{12} + 12 \approx 22.39$, tức là 22. Vì $z(3, 12; 2, 2) = z(12, 3; 2, 2)$, ta cũng có thể dùng cận với 12 hàng và 3 cột. Khi đó ta được $12 \sqrt 3 + 3 \approx 23.78$, tức là 23. Theo @prop:zara-wide, giá trị chính xác là $12 + 3 = 15$.

Với $s = 1$, cận là $(t - 1) m$, và với $t \le n + 1$ cận này là chính xác: đặt $t - 1$ số 1 vào mỗi hàng.
:::

## Cận này nói gì về đồ thị

Cho $G$ là một đồ thị với các đỉnh $v_1, \dots, v_n$. [[adjacency-matrix|Ma trận kề]] của nó có số 1 ở hàng $i$ và cột $j$ nếu $v_i v_j$ là một cạnh. Ma trận này đối xứng, có các số 0 trên đường chéo, và có $2 e(G)$ số 1.

::: proposition prop:zara-graphs (Đồ thị và ma trận)
Cho $n, s, t \ge 1$. Khi đó $2 \operatorname{ex}(n, K_{s,t}) \le z(n, n; s, t)$ và $z(n, n; t, t) \le \operatorname{ex}(2n, K_{t,t})$.
:::

::: proof
Cho $G$ là một đồ thị không chứa $K_{s,t}$, có $n$ đỉnh và có số cạnh lớn nhất. Giả sử ma trận kề của nó có một khối toàn số 1 trên các hàng của một tập $S$ và các cột của một tập $T$, với $\lvert S \rvert = s$ và $\lvert T \rvert = t$. Đường chéo toàn số 0, nên không có chỉ số nào nằm trong cả $S$ và $T$. Khi đó các đỉnh của $S$ và $T$ tạo thành một $K_{s,t}$ trong $G$, trái với cách chọn $G$. Vậy ma trận có không quá $z(n, n; s, t)$ số 1. Với khẳng định thứ hai, một ma trận có $z(n, n; t, t)$ số 1 và không có khối nào cỡ $t$ nhân $t$ là một đồ thị hai phía có $2n$ đỉnh và không chứa $K_{t,t}$.
:::

Với $m = n$, bất đẳng thức thứ nhất và @thm:zara-kst-matrix cho đúng cận của @thm:tur-kst cho $\operatorname{ex}(n, K_{s,t})$. Trong định lý đó, ta giả sử $s \le t$. Với ma trận ta không cần điều này, nhưng với ma trận vuông ta có thể chọn phía nào được gọi là $s$. Với $s < t$ cố định và $n$ lớn, số mũ $2 - 1/s$ tốt hơn $2 - 1/t$.

::: example ex:zara-seven-graph (Bảy đỉnh)
Với $n = 7$ và $s = t = 2$, mệnh đề cho $\operatorname{ex}(7, C_4) \le 21/2$, tức là không quá 10. Giá trị đúng là 9 (@exr:esst-c4-quotient). Ma trận kề của một đồ thị là một ma trận đặc biệt: nó đối xứng và không có số 1 nào trên đường chéo. @exr:zara-equality-graph chỉ ra rằng một đồ thị đạt được cận tốt nhất cho ma trận chỉ khi $n = 3$.
:::

Mỗi đồ thị hai phía $H$ có hai phía với kích thước $s \le t$ là một đồ thị con của $K_{s,t}$. Vậy $\operatorname{ex}(n, H) \le \operatorname{ex}(n, K_{s,t}) \le c \, n^{2 - 1/s}$ với một hằng số $c$ phụ thuộc vào $s$ và $t$. Theo @thm:drch-turan-bipartite, số mũ $2 - 1/r$ đúng ngay khi mọi đỉnh của một phía có không quá $r$ đỉnh kề. Chẳng hạn, đồ thị của khối lập phương có hai phía kích thước 4, nhưng mọi bậc đều bằng 3, nên số mũ của nó không quá $5/3$ chứ không phải $7/4$.

::: check chk:zara-matrix
1. @thm:zara-kst-matrix cho gì với $z(16, 16; 2, 2)$?
2. Ta dùng việc không có khối nào cỡ $s$ nhân $t$ ở bước nào của chứng minh?
3. So sánh các cận cho $z(100, 100; 2, 3)$ và $z(100, 100; 3, 2)$. Cận nào nhỏ hơn? Số $z(100, 100; 3, 2)$ không quá bao nhiêu?
:::

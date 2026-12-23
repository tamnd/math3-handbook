---
title: "Bài tập"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/exercises.md
source_hash: "7761fff1"
translator: agent
reviewed_by: ""
---

::: exercise exr:esst-three-densities {level=1}
Tìm mật độ Turán của đồ thị Petersen, của đồ thị của khối lập phương, và của $K_7$. Với mỗi đồ thị trong ba đồ thị này, hãy nói định lý Erdős-Stone bảo đảm có một bản sao trong những đồ thị nào có mật độ lớn hơn số đó.
:::

::: exercise exr:esst-five {level=1}
Giá trị $\operatorname{ex}(5, K_4^{(3)}) = 7$ nói rằng phải thiếu ít nhất 3 bộ ba.

1. Chỉ ra lại điều này bằng cách chỉ xét các bộ ba còn thiếu: mỗi tập trong năm tập gồm 4 đỉnh phải chứa một bộ ba như vậy. Có bao nhiêu tập trong số này chứa một bộ ba cho trước?
2. Tìm tất cả các tập gồm 3 bộ ba còn thiếu thỏa mãn điều đó. Có bao nhiêu tập nếu không phân biệt các cách đặt lại tên đỉnh?
:::

::: exercise exr:esst-turan-ten {level=1}
Cách dựng Turán có bao nhiêu cạnh với $n = 10$ và các lớp có kích thước 4, 3, 3? Tính mật độ, và giải thích vì sao một mật độ lớn hơn $\frac{5}{9}$ không mâu thuẫn với giả thuyết của Turán.
:::

::: exercise exr:esst-partite-density {level=1}
Tính mật độ của $K^{(3)}(a)$, xem như một siêu đồ thị trên $3a$ đỉnh, với $a = 1, 2, 3, 10$, và tính giới hạn khi $a \to \infty$. So sánh giới hạn này với mật độ Turán $\pi(K^{(3)}(a))$ với $a$ cố định, và giải thích sự khác nhau.
:::

::: exercise exr:esst-c4-quotient {level=2}
Các giá trị của $\operatorname{ex}(n, C_4)$ với $n = 4, \dots, 8$ là $4, 6, 7, 9, 11$.

1. Tính các thương của @prop:esst-density-exists, và kiểm tra rằng chúng không tăng.
2. Với mỗi bước từ $n$ đến $n + 1$ trong đó $4 \le n \le 7$, so sánh giá trị đúng với cận từ @eq:esst-average sau khi làm tròn xuống. Ở những bước nào giá trị đúng đạt được cận này?
3. Bạn được cận nào cho $\operatorname{ex}(9, C_4)$, và cận nào cho $\pi(C_4)$? Giá trị của $\pi(C_4)$ là bao nhiêu?
:::

::: exercise exr:esst-bipartite {level=2}
Cho $H$ là một đồ thị hai phía và cho $\delta > 0$.

1. Từ @thm:tur-kst, suy ra rằng có một $n_0$ sao cho mọi đồ thị trên $n \ge n_0$ đỉnh có ít nhất $\delta n^2$ cạnh đều chứa $H$.
2. Cho $H = C_6$ và $\delta = \frac{1}{10}$. Chỉ ra rằng có thể lấy $n_0 = 300$.
:::

::: exercise exr:esst-delta-triangle {level=2}
Cho $H = K_3$ và $\varepsilon = \frac{1}{10}$ trong @thm:esst-supersaturation.

1. Tìm $m \ge 3$ nhỏ nhất với $\operatorname{ex}(m, K_3) \le (\frac{1}{2} + \frac{\varepsilon}{2}) \binom{m}{2}$.
2. Dùng chứng minh của định lý, chỉ ra rằng một đồ thị trên $n \ge m$ đỉnh có ít nhất $\frac{3}{5} \binom{n}{2}$ cạnh thì có ít nhất $\binom{n}{3}/3300$ tam giác.
3. @prop:tur-triangle-count cho cận nào với cùng các đồ thị đó?
:::

::: exercise exr:esst-finite-family {level=2}
Cho $\mathcal{F}$ là một họ hữu hạn khác rỗng gồm các đồ thị, mỗi đồ thị có ít nhất một cạnh.

1. Chứng minh rằng $\pi(\mathcal{F}) = \min_{H \in \mathcal{F}} \pi(H)$.
2. Điều này có đúng với một họ vô hạn các đồ thị không?
3. Bất đẳng thức nào đúng với các họ siêu đồ thị $k$-đều có $k \ge 3$, và bước nào trong chứng minh của bạn dùng đến đồ thị?
:::

::: exercise exr:esst-unequal-parts {level=2}
Cho $r \ge 1$ và $\varepsilon > 0$. Chứng minh rằng có $c > 0$ và $n_0$ với tính chất sau. Mọi đồ thị trên $n \ge n_0$ đỉnh có ít nhất $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ cạnh đều chứa một đồ thị đa phần đầy đủ có $r + 1$ phần như sau. Trong đó $r$ phần có kích thước ít nhất $c \log n$, và phần cuối có kích thước ít nhất $n^{1/2}$. Sau đó thay số mũ $\frac{1}{2}$ bằng một $\beta < 1$ cố định bất kỳ, khi đó $c$ có thể phụ thuộc vào $\beta$.
:::

::: exercise exr:esst-inside-edges {level=2}
Cho $G$ là đồ thị nối của một đồ thị $G_A$ trên $A$ và một đồ thị $G_B$ trên $B$, với $\lvert A \rvert \ge 2$ và $\lvert B \rvert \ge 2$. @sec:esst-opening chỉ ra rằng một khối bát diện trong $G$ dùng ít nhất 4 cạnh bên trong $A$ và $B$.

1. Chứng minh rằng $G$ chứa một khối bát diện khi và chỉ khi đồ thị $G_A$ hoặc $G_B$ chứa $C_4$, hoặc cả hai đồ thị $G_A$ và $G_B$ đều chứa một đường đi 3 đỉnh.
2. Ta có thể thêm những tập 4 cạnh nào vào đồ thị Turán $T_2(n)$, với $n \ge 8$, để một khối bát diện xuất hiện?
:::

::: exercise exr:esst-decaen-five {level=2}
Cho $\mathcal{G}$ là một siêu đồ thị 3-đều trên $n \ge 5$ đỉnh, không chứa $K_5^{(3)}$, có $e > 0$ cạnh và $q$ bản sao của $K_4^{(3)}$.

1. Đếm các cặp $(Q, Q')$ sao cho $Q$ là một bản sao của $K_4^{(3)}$, $Q'$ là một tập 4 đỉnh không phải là bản sao, và $\lvert Q \cap Q' \rvert = 3$. Chỉ ra rằng có ít nhất $2(n - 4) q$ cặp, và suy ra $q \le \frac{n - 2}{8} e$.
2. Trong chứng minh của @thm:esst-decaen, đổi cận dưới thành $\lvert P \rvert \ge (n - 3) e - 4q$.
3. Kết luận rằng $\operatorname{ex}(n, K_5^{(3)}) \le \left( 1 - \frac{n - 4}{6(n - 2)} \right) \binom{n}{3}$ và $\pi(K_5^{(3)}) \le \frac{5}{6}$.
:::

::: exercise exr:esst-linear {level=2}
Cho $\mathcal{G}$ là một siêu đồ thị 3-đều trên $n$ đỉnh trong đó mỗi cặp đỉnh nằm trong không quá một cạnh.

1. Chỉ ra rằng $\mathcal{G}$ có nhiều nhất $\frac{n(n-1)}{6}$ cạnh, và mặt phẳng Fano đạt cận này.
2. Vậy mặt phẳng Fano có ít cạnh: 7 trong số 35 bộ ba. Chứng minh rằng mật độ Turán của nó vẫn khác 0. Không dùng giá trị $\frac{3}{4}$ đã phát biểu.
:::

::: exercise exr:esst-search-six {level=2 compute=true}
Viết một chương trình tìm số bộ ba còn thiếu nhỏ nhất của một siêu đồ thị trên 6 đỉnh không chứa $K_4^{(3)}$, mà không dùng cận từ phép lấy trung bình. Sau đó liệt kê tất cả các tập bộ ba còn thiếu có kích thước này. Có bao nhiêu tập, và có bao nhiêu tập nếu không phân biệt các cách đặt lại tên đỉnh? So sánh chúng với cách dựng Turán.
:::

::: exercise exr:esst-lean-density {level=2 lean=true}
Mathlib có mật độ Turán dưới tên `SimpleGraph.turanDensity`, và một dạng của định lý Erdős-Stone với bậc nhỏ nhất thay cho số cạnh: `SimpleGraph.eventually_completeEquipartiteGraph_isContained_of_minDegree`.

1. Cho $H$ là một đồ thị hữu hạn có một cách tô màu đúng bằng 3 màu, và cho $\varepsilon > 0$. Chứng minh trong Lean rằng với mọi $n$ đủ lớn, mỗi đồ thị trên $n$ đỉnh có bậc nhỏ nhất ít nhất $(\frac{1}{2} + \varepsilon) n$ đều chứa $H$.
2. Cho $H$ là một đồ thị không có cách tô màu đúng nào bằng 2 màu. Chứng minh trong Lean rằng $\pi(H) \ge \frac{1}{2}$.
3. Trên giấy, chuyển từ cạnh sang bậc. Xét một đồ thị trên $n$ đỉnh có ít nhất $(\frac{1}{2} + \varepsilon) \binom{n}{2}$ cạnh. Chỉ ra rằng với $n$ lớn, nó có một đồ thị con cảm sinh trên $n' \ge \frac{\sqrt{\varepsilon}}{2} n$ đỉnh với bậc nhỏ nhất ít nhất $(\frac{1}{2} + \frac{\varepsilon}{4}) n'$. Kết luận rằng $\pi(H) = \frac{1}{2}$ với mỗi đồ thị $H$ có sắc số 3.
:::

::: exercise exr:esst-random-partite {level=3}
Cho $k \ge 2$ và $t \ge 2$. Chứng minh rằng có một $c > 0$, phụ thuộc vào $k$ và $t$, sao cho với mọi $n \ge k$ có một siêu đồ thị $k$-đều trên $n$ đỉnh có ít nhất
$$ c \, n^{k - \beta} \quad \text{cạnh, với } \beta = \frac{k(t-1)}{t^k - 1}, $$
và không chứa $K^{(k)}(t)$. So sánh số mũ này với @thm:esst-erdos-partite khi $k = 3$ và $t = 2$.
:::

::: exercise exr:esst-minus-edge {level=3}
Gọi $K_4^{(3)-}$ là siêu đồ thị có 4 đỉnh và 3 cạnh. Lấy các đỉnh $0, 1, 2, 3, 4, \infty$, và mười bộ ba $\{\infty, i, i+1\}$ và $\{i, i+1, i+3\}$ với $i = 0, \dots, 4$, trong đó các số được đọc theo modulo 5.

1. Chỉ ra rằng mỗi tập 4 đỉnh chứa đúng 2 bộ ba trong mười bộ ba đó.
2. Thay mỗi đỉnh bằng một lớp gồm $6^{j-1}$ đỉnh, lấy tất cả các bộ ba tương ứng với mười bộ ba đó, và lặp lại cách dựng bên trong mỗi lớp. Chỉ ra rằng kết quả trên $6^j$ đỉnh không chứa $K_4^{(3)-}$.
3. Suy ra rằng $\pi(K_4^{(3)-}) \ge \frac{2}{7}$.
:::

::: exercise exr:esst-graph-jumps {level=3}
1. Chứng minh rằng mọi $\alpha \in [0, 1)$ là một điểm nhảy với $k = 2$, và tìm một hằng số $c$ cho mỗi $\alpha$.
2. Không dùng sắc số, suy ra rằng mật độ Turán của mỗi họ đồ thị khác rỗng, trong đó mỗi đồ thị có ít nhất một cạnh, là một trong các số $1 - \frac{1}{r}$ với $r \ge 1$.
:::

::: exercise exr:esst-larger-tripartite {level=3}
Cho $t \ge 2$. Cho $G$ là đồ thị nối của một đồ thị không chứa $K_{t,t}$ trên $A$ và một cặp ghép trên $B$.

1. Chứng minh rằng $G$ không chứa $K_3(t)$.
2. Suy ra rằng có một $c > 0$, phụ thuộc vào $t$, sao cho $\operatorname{ex}(n, K_3(t)) \ge \frac{n^2}{4} + c \, n^{2 - 2/(t+1)}$ với mọi $n$ đủ lớn.
:::

::: exercise exr:esst-second-construction {level=4 source=kostochka1982}
Kostochka tìm ra một lớp lớn các siêu đồ thị có cùng số cạnh với cách dựng Turán [@kostochka1982]. Bài tập này cho một số siêu đồ thị trong đó, với một định hướng của các cặp đỉnh có nguồn gốc từ Fon-Der-Flaass [@razborov2011].

Cho $S$ là một danh sách hữu hạn gồm $m \ge 1$ số thực, cho phép lặp lại, sao cho $x + y \ne 0$ với mọi $x, y$ trong $S$, kể cả khi $x = y$. Lấy ba lớp $V_0, V_1, V_2$, mỗi lớp có $m$ đỉnh. Trong mỗi lớp, gán các số của $S$ cho các đỉnh. Nối mỗi cặp đỉnh từ hai lớp khác nhau bằng một mũi tên. Cho $u \in V_i$ có số $x$, và cho $w \in V_{i+1}$ có số $y$. Mũi tên đi từ $u$ đến $w$ nếu $x + y < 0$, và từ $w$ đến $u$ nếu $x + y > 0$. Một bộ ba là một cạnh nếu ít nhất hai cặp của nó có mũi tên và không đỉnh nào của bộ ba gửi mũi tên đến cả hai đỉnh kia.

1. Chỉ ra rằng đây là cách dựng Turán nếu mọi số trong $S$ đều âm.
2. Chỉ ra rằng một $K_4^{(3)}$ có hai đỉnh trong mỗi lớp của hai lớp, và các mũi tên của nó tạo thành một chu trình có hướng 4 đỉnh. Suy ra rằng siêu đồ thị không chứa $K_4^{(3)}$.
3. Chỉ ra rằng mỗi đỉnh gửi đi đúng $m$ mũi tên, và suy ra rằng số cạnh là $\frac{1}{2}(5m^3 - 3m^2)$ với mỗi cách chọn $S$.
4. Cho $m \ge 3$, và cho $S$ có số $1$ một lần và số $-2$ đúng $m - 1$ lần. Chỉ ra rằng siêu đồ thị này không đẳng cấu với cách dựng Turán.
:::

## Cùng trao đổi

1. Giải thích cho một người bạn vì sao một đồ thị có nhiều hơn $\frac{n^2}{4}$ một ít cạnh không chỉ có một tam giác mà còn có một khối bát diện. Hãy dùng các cụm từ “nhiều bản sao” và “tập bộ ba dày”.
2. Với đồ thị, các mật độ Turán là $0, \frac{1}{2}, \frac{2}{3}, \dots$. Bạn sẽ thử điều gì trước tiên để tìm một siêu đồ thị có mật độ Turán lớn hơn $\frac{2}{9}$ một chút? Điều gì làm cho câu hỏi này khó?
3. Một phép tìm kiếm trên 7 đỉnh chứng minh một khẳng định về mọi siêu đồ thị có 1000 đỉnh. Bước nào làm cho điều này có thể thực hiện được, và nó đánh mất điều gì?
4. Dự án nhỏ: lấy một siêu đồ thị 3-đều có 3 cạnh do bạn chọn. Tìm $\operatorname{ex}(n, \mathcal{H})$ với $n \le 7$ bằng chương trình, chạy dãy cận của @alg:esst-average, và so sánh nó với một cách dựng mà bạn tự tìm ra bằng tay.

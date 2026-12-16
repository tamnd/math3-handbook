---
title: "Lời giải"
source: content/D12-algorithms/06-graph-algorithms/solutions.md
source_hash: "e79ffa80"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gra-digraphs
1. Bậc vào bằng 1 với mỗi đỉnh. Bậc ra là 1, 1, 2, 0 với $1, 2, 3, 4$. Không cung nào rời 4, nên 4 chỉ tới được chính nó.
2. Các danh sách của $G^R$ là $1: 3$, $2: 1$, $3: 2$ và $4: 3$.
3. Một lần tìm kiếm trên $G^R$ từ 4 tìm ra $4, 3, 2, 1$. Vậy cả bốn đỉnh đều tới được 4.
:::

::: answer chk:gra-dfs
1. Các khoảng là $1: [1, 8]$, $2: [2, 5]$, $4: [3, 4]$ và $3: [6, 7]$.
2. Các cung $12$, $24$ và $13$ là cung cây, $41$ là cung ngược và $34$ là cung chéo.
3. Không. Khi $\mathrm{visit}(u)$ đọc cung đó, $v$ không màu trắng, vì nếu không thì cung là cung cây. Nếu $d(u) < d(v)$, thì $v$ được phát hiện bên trong khoảng của $u$, nên $v$ là một hậu duệ của $u$ theo @lem:gra-parenthesis. Một cung chéo luôn có $d(v) < d(u)$.
:::

::: answer chk:gra-topological
1. $a, b, c, d$ và $a, c, b, d$. Chỉ có hai thứ tự này, vì $a$ đứng đầu, $d$ đứng cuối, và $b$ với $c$ có thể đổi chỗ.
2. Không đỉnh nào có bậc vào 0, nên hàng đợi bắt đầu rỗng và không gì được xuất ra. Thuật toán báo một chu trình, ở đây là $a, b, c, a$.
3. Ba: $a, b, c, f$ và $a, d, c, f$ và $a, d, e, f$.
:::

::: answer chk:gra-strong
1. Các thành phần là $\{1, 2, 3\}$ và $\{4, 5\}$. Đồ thị thành phần có một cung, từ $\{1, 2, 3\}$ tới $\{4, 5\}$.
2. Một. Bây giờ 5 tới được 1, và 1 tới được 5, nên cả năm đỉnh tới được lẫn nhau.
3. Các cung là $(\lnot x_1, x_2)$, $(\lnot x_2, x_1)$, $(x_1, x_2)$ và $(\lnot x_2, \lnot x_1)$. Đường đi $\lnot x_2, x_1, x_2$ cho thấy $x_2$ sai buộc $x_2$ đúng. Vậy $x_2$ phải đúng, và khi đó cả hai giá trị của $x_1$ đều được.
:::

::: answer chk:gra-bellman-ford
1. Lượt 1 đặt $D(a) = 2$ và $D(b) = 3$, rồi hạ $D(a)$ xuống $1$ qua $b$. Lượt 2 không thay đổi gì, nên thuật toán trả về ở lượt 2 với $D(a) = 1$, $D(b) = 3$.
2. Ở đây $n = 2$. Lượt 1 cho $D(b) = 1$ và $D(a) = -1$, và lượt 2 cho $D(b) = 0$ và $D(a) = -2$. Lượt $n = 2$ đã thay đổi một ước lượng, nên thuật toán báo một chu trình âm sau lượt 2.
3. Theo @prop:gra-relaxation, một $D(v)$ hữu hạn là trọng số của một hành trình từ $s$ tới $v$. Vậy ước lượng của một đỉnh mà $s$ không tới được giữ nguyên bằng $\infty$, và dòng 3 không bao giờ nới lỏng các cung của nó.
:::

::: answer chk:gra-all-pairs
1. Đường đi $2, 4, 1$ có trọng số $2 + 0 = 2$.
2. $h(a) = 0$, $h(b) = -1$ và $h(c) = \min(0, -3, 4) = -3$. Khi đó $w_h(a, b) = -1 + 0 + 1 = 0$, $w_h(b, c) = -2 - 1 + 3 = 0$ và $w_h(a, c) = 4 + 0 + 3 = 7$.
3. Với một đống nhị phân, $n$ lần chạy mất $O(n m \log n)$ bước. Con số này nhỏ hơn $n^3$ khi $m$ nhỏ hơn $n^2 / \log n$ nhiều. Với một đống Fibonacci, cận $O(nm + n^2 \log n)$ nhỏ hơn mỗi khi $m$ nhỏ hơn $n^2$ nhiều.
:::

::: answer chk:gra-difference-constraints
1. Đồ thị có các cung $(v_1, v_2)$ có trọng số 1, $(v_2, v_3)$ có trọng số 1, $(v_3, v_1)$ có trọng số $-3$, và ba cung từ $v_0$. Chu trình $v_1, v_2, v_3, v_1$ có trọng số $-1$, nên hệ không có nghiệm.
2. Cộng 10 vào mỗi ẩn: $x = (7, 10, 8, 7)$.
:::

## Bài tập

::: solution exr:gra-classify-hand
Các khoảng là $1: [1, 12]$, $3: [2, 9]$, $2: [3, 8]$, $6: [4, 7]$, $5: [5, 6]$ và $4: [10, 11]$. Các cung cây là $13, 32, 26, 65, 14$. Cung $21$ là cung ngược, $16$ là cung xuôi, và $42$ và $45$ là các cung chéo. Các chu trình $1, 3, 2, 1$ và $1, 4, 2, 1$ cho thành phần $\{1, 2, 3, 4\}$. Các đỉnh 6 và 5 không tới được đỉnh nào của nó, nên $\{6\}$ và $\{5\}$ cũng là các thành phần.
:::

::: solution exr:gra-topo-hand
Lần tìm kiếm từ $a$ kết thúc $g, e, c, a$, và lần tìm kiếm từ $b$ kết thúc $f, d, b$. Thứ tự giảm dần của thời điểm kết thúc là $b, d, f, a, c, e, g$. @alg:gra-kahn bắt đầu với hàng đợi $a, b$ và xuất ra $a, b, c, d, e, f, g$.
:::

::: solution exr:gra-bellman-ford-hand
Lượt 1 cho $D(a) = 4$, $D(b) = 2$, $D(c) = 6$, rồi $D(a) = -1$ qua $b$. Lượt 2 hạ $D(c)$ xuống 1 qua $a$. Lượt 3 không thay đổi gì. Vậy $\delta(s, a) = -1$, $\delta(s, b) = 2$ và $\delta(s, c) = 1$, và cây có các cung $sb$, $ba$ và $ac$. Các chu trình là $a, c, b, a$ có trọng số $w(c, b) - 1$ và $b, c, b$ có trọng số $5 + w(c, b)$. Vậy một chu trình âm tồn tại khi và chỉ khi $w(c, b) < 1$.
:::

::: solution exr:gra-count-orders
1. Bốn. Đỉnh $a$ đứng đầu và $d$ đứng sau $b$ và $c$. Sau đó $e$ và $f$ theo sau theo thứ tự bất kỳ, và $b$ với $c$ có thể đổi chỗ.
2. Một thứ tự được xác định bởi $k$ vị trí mà đường đi thứ nhất chiếm trong $k + \ell$ vị trí. Vậy có $\binom{k + \ell}{k}$ thứ tự.
3. Các nguồn là $a$ và $b$. Nếu $a$ đứng đầu, phần còn lại được xác định bởi thứ tự của $b, c, d, e, f, g$, và đếm các thứ tự này cho 5. Nếu $b$ đứng đầu, phép đếm cho 9. Vậy có 14 thứ tự. Một chương trình thử cả $7!$ thứ tự xác nhận điều này.
:::

::: solution exr:gra-acyclic-induction
Cho $G$ không chu trình. Bắt đầu tại một đỉnh bất kỳ và đi theo các cung. Nếu không đỉnh nào là đích, hành trình không bao giờ dừng, nên một đỉnh nào đó lặp lại. Hành trình đóng giữa hai lần ghé đỉnh đó chứa một chu trình, điều này sai. Vậy $G$ có một đích $t$. Đồ thị $G - t$ không chu trình, nên theo quy nạp theo $n$ nó có một thứ tự tô pô. Đặt $t$ ở cuối. Khi đó mọi cung đi vào $t$ đều đi về phía trước, và không cung nào rời $t$.

Ngược lại, trong một thứ tự tô pô mỗi cung đi tới một vị trí sau. Dọc theo một chu trình, các vị trí sẽ tăng suốt cả vòng, điều này không thể xảy ra.
:::

::: solution exr:gra-one-source
Đồ thị thành phần không chu trình, nên nó có một nguồn, tức một đỉnh có bậc vào 0. Chỉ các đỉnh của một thành phần nguồn $C$ tới được $C$, vì không cung nào đi vào nó. Với hai nguồn, không đỉnh nào tới được cả hai, nên không đỉnh nào tới được mọi đỉnh. Với một nguồn $C$, lấy một thành phần $D$ bất kỳ và đi ngược theo các cung của đồ thị thành phần từ $D$. Hành trình kết thúc tại một nguồn, tức là $C$. Vậy $C$ tới được $D$, và mỗi đỉnh của $C$ tới được mọi đỉnh.

Đỉnh $u$ có thời điểm kết thúc lớn nhất nằm trong thành phần $C$ có $f(C)$ lớn nhất. Theo @prop:gra-component-graph, không cung nào đi vào $C$, nên $C$ là một nguồn. Phép kiểm tra chạy một lần tìm kiếm, lấy $u$, và chạy lần tìm kiếm thứ hai từ $u$. Một đỉnh tới được mọi đỉnh tồn tại khi và chỉ khi lần tìm kiếm thứ hai tìm ra $n$ đỉnh. Cả hai lần tìm kiếm mất $O(n + m)$ bước.
:::

::: solution exr:gra-fw-negative
Bảng bắt đầu với $D(1, 2) = D(2, 3) = 1$ và $D(3, 1) = -3$. Các hàng dưới đây là $1, 2, 3$.

- Sau $k = 1$: $(0, 1, \infty)$, $(\infty, 0, 1)$, $(-3, -2, 0)$.
- Sau $k = 2$: $(0, 1, 2)$, $(\infty, 0, 1)$, $(-3, -2, -1)$.
- Sau $k = 3$: $(-1, 0, 1)$, $(-2, -1, 0)$, $(-4, -3, -2)$.

Đường chéo âm, và thuật toán báo chu trình âm. Các ô là trọng số của các hành trình, và một hành trình có thể đi vòng quanh chu trình. Ví dụ, $D(3, 1) = -4$ đến từ hành trình $3, 1, 2, 3, 1$, trong khi đường đi duy nhất từ 3 tới 1 có trọng số $-3$.

Cho một hành trình đóng có trọng số âm, và dùng quy nạp theo độ dài của nó. Nếu không đỉnh nào lặp lại trừ ở hai đầu, nó là một chu trình. Ngược lại, một đỉnh lặp lại tách nó thành hai hành trình đóng ngắn hơn. Trọng số của chúng có tổng là một số âm, nên một trong hai hành trình đó âm.
:::

::: solution exr:gra-longest-path
Lấy một đỉnh cho mỗi công việc, một điểm đầu $s$ và một điểm cuối $t$. Thêm các cung $(s, A)$ và $(s, B)$ có trọng số 0, các cung $AC$, $BC$, $BD$, $CE$, $DE$ có trọng số bằng thời gian của công việc thứ nhất, và $(E, t)$ có trọng số 2. Một công việc có thể bắt đầu tại trọng số dài nhất của một đường đi từ $s$ tới nó, và dự án cần $L(t)$ ngày. Một thứ tự tô pô là $s, A, B, C, D, E, t$, và @alg:gra-dag-paths cho $L(C) = 3$, $L(D) = 2$, $L(E) = 7$ và $L(t) = 9$. Đường đi dài nhất là $s, A, C, E, t$, nên dự án mất 9 ngày, và sự chậm trễ của $A$, $C$ hoặc $E$ làm chậm dự án.
:::

::: solution exr:gra-shortest-cycle
Một chu trình đi qua $v$ là một đường đi từ $v$ tới một $u$ nào đó tiếp theo bởi một cung $(u, v)$. Chạy thuật toán Dijkstra từ $v$ và lấy $\delta(v, u) + w(u, v)$ nhỏ nhất trên các cung đi vào $v$. Việc này mất $O((n + m) \log n)$ bước. Với chu trình nhỏ nhất của đồ thị, làm việc này với mọi $v$ trong $O(n (n + m) \log n)$ bước. Khi mọi trọng số bằng 1, tìm kiếm theo chiều rộng thay cho thuật toán Dijkstra, và cận là $O(n (n + m))$.
:::

::: solution exr:gra-white-path
1. Dùng quy nạp theo các bước. Một lời gọi $\mathrm{visit}(v)$ chỉ bắt đầu từ bên trong $\mathrm{visit}(u)$ với đỉnh hiện tại $u$, và khi đó $\mathrm{parent}(v) = u$. Vậy đỉnh xám mới kéo dài đường đi thêm một cung cây. Khi một lời gọi kết thúc, đỉnh của nó chuyển sang màu đen, và đỉnh hiện tại quay về cha của nó. Một gốc mới chỉ bắt đầu khi không đỉnh nào màu xám.
2. Cho danh sách của $w$ là $u, v$. Tại thời điểm $d(u)$, đỉnh $w$ màu xám và $v$ màu trắng, nên đường đi $u, w, v$ không có đỉnh đen nào. Nhưng $\mathrm{visit}(u)$ chỉ đọc cung $uw$ và kết thúc. Đỉnh $v$ sau đó được tìm ra từ $w$, nên nó không phải là hậu duệ của $u$.
:::

::: solution exr:gra-kosaraju-variants
1. Lấy một cung duy nhất $(a, b)$. Lượt thứ nhất kết thúc $b$ rồi tới $a$. Một lượt thứ hai trên $G$ từ $a$ tìm ra $\{a, b\}$, nhưng đây là hai thành phần.
2. Lấy các cung $ab$, $ba$, $ac$ với danh sách $a: b, c$. Các khoảng là $a: [1, 6]$, $b: [2, 3]$, $c: [4, 5]$. Theo thứ tự tăng dần của thời điểm kết thúc, lượt thứ hai bắt đầu tại $b$ và tìm ra $\{a, b, c\}$. Nhưng $c$ tự nó là một thành phần.
3. Các đồ thị $G$ và $G^R$ có cùng các thành phần. Áp dụng @alg:gra-kosaraju cho $H = G^R$. Lượt thứ nhất của nó chạy trên $H$ và lượt thứ hai trên $H^R = G$, và @thm:gra-kosaraju-sharir đúng với $H$.
:::

::: solution exr:gra-tarjan-correct
Liên kết thấp của $u$ là số nhỏ nhất trong $\mathrm{index}(u)$, các $\mathrm{low}(v)$ với các con cây $v$, và các $\mathrm{index}(v)$ với các cung khác $(u, v)$ tới các đỉnh trên ngăn xếp. Quy nạp theo thứ tự kết thúc của các lời gọi biến điều này thành bất biến. Mọi đỉnh ở dưới $u$ trên ngăn xếp còn ở đó cho tới khi $\mathrm{visit}(u)$ kết thúc, vì một lần lấy ra chỉ bỏ đi các đỉnh ở trên đỉnh thực hiện việc lấy ra. Vậy $\mathrm{low}(u)$ là số của một đỉnh $x$ trên ngăn xếp mà $u$ tới được. Ta chứng minh rằng các lần lấy ra cho đúng các thành phần, bằng quy nạp theo các lần lấy ra. Cho $r$ là gốc của thành phần $C$ chứa $u$.

Giả sử $u \ne r$. Khi đó $r$ là một tổ tiên thực sự của $u$, và một đường đi từ $u$ tới $r$ rời cây con của $u$ dọc theo một cung $(y, z)$ nào đó. Đỉnh $z$ nằm trong $C$, và nó đã có số khi cung được đọc. Nó không phải là hậu duệ của $u$, nên theo @lem:gra-parenthesis, $d(z) < d(u)$. Nó vẫn còn trên ngăn xếp, vì $C$ chỉ được lấy ra khi $\mathrm{visit}(r)$ kết thúc. Vậy $\mathrm{low}(y) \le \mathrm{index}(z)$, và đường đi trên cây từ $u$ tới $y$ đưa điều này lên thành $\mathrm{low}(u) < \mathrm{index}(u)$. Vậy $u$ còn ở lại trên ngăn xếp, và $u$ tới được đỉnh xám $r$ có số nhỏ hơn.

Giả sử $u = r$, và giả sử rằng $\mathrm{low}(r) = \mathrm{index}(x) < \mathrm{index}(r)$. Đỉnh $x$ ở trên ngăn xếp, nên gốc $r'$ của thành phần chứa nó màu xám. Theo @exr:gra-white-path, các đỉnh xám tạo thành một đường đi tới đỉnh hiện tại, nên $r'$ là một tổ tiên của $r$. Khi đó $r$ tới được $x$, $x$ tới được $r'$, và $r'$ tới được $r$. Vậy $x \in C$ có số nhỏ hơn gốc, điều này sai. Do đó $\mathrm{low}(r) = \mathrm{index}(r)$. Một đỉnh xám có số nhỏ hơn là một tổ tiên của $r$, và nếu $r$ tới được một đỉnh như vậy, đỉnh đó sẽ nằm trong $C$. Vậy $r$ không tới được đỉnh nào như vậy.

Khi $\mathrm{visit}(r)$ kết thúc, các đỉnh ở trên $r$ trên ngăn xếp được phát hiện sau $r$ và là hậu duệ của $r$. Các thành phần của những đỉnh nằm ngoài $C$ có gốc ở dưới $r$, và chúng đã được lấy ra rồi. Toàn bộ $C$ nằm dưới $r$ theo @thm:gra-white-path, và không đỉnh nào của nó đã được lấy ra. Vậy lần lấy ra cho đúng $C$.
:::

::: solution exr:gra-two-sat
1. Mệnh đề tuyển $(a \lor b)$ cho hai cung $(\lnot a, b)$ và $(\lnot b, a)$. Vậy cùng với mỗi cung $(x, y)$, đồ thị có cung $(\lnot y, \lnot x)$. Đảo ngược một đường đi từ $a$ tới $b$ và phủ định mỗi literal: đây là một đường đi từ $\lnot b$ tới $\lnot a$.
2. Trong một nghiệm, mỗi cung $(\lnot a, b)$ dẫn từ một literal đúng tới một literal đúng, nên mọi literal mà một literal đúng tới được đều đúng. Nếu $x_i$ và $\lnot x_i$ tới được lẫn nhau, literal đúng trong hai literal đó làm literal kia đúng, điều này không thể xảy ra.
3. Cho các số $c$ của các thành phần theo thứ tự tô pô, nên $c(x) \le c(y)$ với mỗi cung $(x, y)$. Một literal $a$ là đúng khi $c(a) > c(\lnot a)$, và điều này đặt giá trị cho mỗi biến, vì $x_i$ và $\lnot x_i$ nằm trong các thành phần khác nhau. Giả sử mệnh đề tuyển $(a \lor b)$ sai, nên $c(a) < c(\lnot a)$ và $c(b) < c(\lnot b)$. Các cung $(\lnot a, b)$ và $(\lnot b, a)$ cho $c(\lnot a) \le c(b)$ và $c(\lnot b) \le c(a)$. Vậy $c(a) < c(\lnot a) \le c(b) < c(\lnot b) \le c(a)$, điều này sai.
:::

::: solution exr:gra-johnson-potential
Điều kiện $h(v) - h(u) \le w(u, v)$ với mỗi cung là một hệ ràng buộc hiệu với các ẩn $h$. Đồ thị ràng buộc của nó là $G$ cùng với đỉnh thêm $v_0$, và không chu trình nào đi qua $v_0$. Vậy @prop:gra-difference-constraints cho một hàm thế khi và chỉ khi $G$ không có chu trình âm, và $h(v) = \delta(v_0, v)$ là một hàm thế. Theo @prop:gra-johnson, mỗi đường đi $p$ từ $s$ tới $v$ có $w_h(p) = w(p) + h(s) - h(v)$. Độ dịch là như nhau với mọi đường đi từ $s$ tới $v$. Vậy một đường đi của cây là ngắn nhất theo $w_h$ thì cũng ngắn nhất theo $w$.
:::

::: solution exr:gra-tarjan-paper
Cho các tam giác $1, 2, 3$ và $1, 4, 5$ có chung đỉnh 1, và bắt đầu tại 2 với các danh sách theo thứ tự tăng dần. Các số là $2: 1$, $1: 2$, $3: 3$, $4: 4$, $5: 5$. Cạnh $(3, 2)$ cho $\mathrm{LOWPT}(3) = 1$, và cạnh $(5, 1)$ cho $\mathrm{LOWPT}(5) = \mathrm{LOWPT}(4) = 2$. Quay lại 1, con 4 có $\mathrm{LOWPT}(4) \ge 2$, là số của 1. Vậy 1 tách đồ thị, và khối $\{1, 4, 5\}$ được bỏ ra. Khối $\{1, 2, 3\}$ theo sau tại gốc.

Trong cả hai phương pháp, số thấp là số nhỏ nhất mà cây con tới được bằng các cạnh cây và thêm một cạnh. Một đồ thị vô hướng không có cạnh chéo, nên LOWPT không cần phép kiểm tra ngăn xếp. Một thành phần liên thông mạnh kết thúc tại gốc $u$ của nó khi $\mathrm{low}(u) = \mathrm{index}(u)$. Một khối kết thúc tại cung $(u, v)$ khi con $v$ có số thấp ít nhất là $\mathrm{index}(u)$.
:::

::: solution exr:gra-sharir-paper
Một vòng lặp là một chu trình của đồ thị luồng. Các khối của nó tới được lẫn nhau, nên chúng nằm trong một thành phần liên thông mạnh. Lấy các khối 1 (lối vào), 2 (phép kiểm tra ngoài), 3 (phép kiểm tra trong), 4 (thân trong), 5 (cuối thân ngoài) và 6 (lối ra), với các bước nhảy $12, 23, 34, 43, 35, 52, 26$. Các thành phần là $\{1\}$, $\{2, 3, 4, 5\}$ và $\{6\}$, nên cả hai vòng lặp nằm trong một thành phần. Bỏ bước nhảy $52$ quay về phép kiểm tra ngoài và tìm lại các thành phần. Khi đó $\{3, 4\}$ là một thành phần, và nó là vòng lặp trong. Giống như @alg:gra-kosaraju, thuật toán của Sharir chạy hai lần tìm kiếm theo chiều sâu, lần thứ hai trên đồ thị ngược.
:::

::: solution exr:gra-bellman-routing
Bắt đầu với $f_i^{(0)} = t_{iN}$ và đặt $f_i^{(k+1)} = \min_{j \ne i} (t_{ij} + f_j^{(k)})$, với $f_N^{(k)} = 0$. Theo quy nạp theo $k$, $f_i^{(k)}$ là thời gian nhỏ nhất của một hành trình từ $i$ tới $N$ với nhiều nhất $k + 1$ cung. Một hành trình như vậy có một cung, trường hợp mà $j = N$ bao gồm, hoặc có một cung đầu tiên tới $j$ tiếp theo bởi một hành trình với nhiều nhất $k + 1$ cung. Đây là bước của một lượt của @alg:gra-bellman-ford trên đồ thị ngược.

Cho $f$ là các thời gian nhỏ nhất và $g$ là một nghiệm bất kỳ. Từ $g_i \le t_{ij} + g_j$ dọc theo một hành trình bất kỳ tới $N$, $g_i$ nhiều nhất bằng thời gian của mỗi hành trình, nên $g \le f$. Với mỗi $i \ne N$, chọn một $j(i)$ với $g_i = t_{i\,j(i)} + g_{j(i)}$, và đi theo $i, j(i), j(j(i)), \dots$. Nếu dãy này tới $N$, thì $g_i$ là thời gian của một hành trình, và $g_i \ge f_i$. Ngược lại, nó khép thành một chu trình, và tổng các phương trình quanh chu trình cho thời gian của nó bằng 0, trái với giả thiết. Vậy $g = f$.
:::

::: solution exr:gra-floyd-warshall-paper
Vòng lặp ngoài của Floyd chạy theo đỉnh $i$ mà các hành trình có thể đi qua, và hai vòng lặp trong chạy theo điểm đầu $j$ và điểm cuối $k$. $m[j, k]$ của ông là $D(i, j)$ của ta, $i$ của ông là $k$ của ta, và phép kiểm tra $m[j, i] < \infty$ của ông chỉ bỏ qua các hàng vô ích. Định lý của Warshall là cùng sơ đồ đó với $\lor$ và $\land$ thay cho $\min$ và $+$.

Với $k$ ở trong cùng, $D(i, j)$ là cuối cùng sau một lượt theo $k$. Với các cung $12, 24, 43$, ô $D(1, 3)$ được tính trước $D(1, 4)$. Tại thời điểm đó $D(1, 2) + D(2, 3) = \infty$ và $D(1, 4) + D(4, 3) = \infty$. Vậy $D(1, 3)$ giữ nguyên bằng $\infty$, nhưng $\delta(1, 3) = 3$ theo đường đi $1, 2, 4, 3$.
:::

::: solution exr:gra-aspvall-paper
Tám cung của đồ thị kéo theo cho hai thành phần, $\{x_1, x_3, \lnot x_2\}$ và $\{\lnot x_1, \lnot x_3, x_2\}$. Không biến nào nằm trong cùng một thành phần với phủ định của nó, nên công thức có nghiệm. Không cung nào nối hai thành phần, nên cả hai thứ tự đều là tô pô. Chúng cho hai nghiệm $x = (\text{đúng}, \text{sai}, \text{đúng})$ và $x = (\text{sai}, \text{đúng}, \text{sai})$, và việc kiểm tra cả 8 phép gán cho thấy không có nghiệm nào khác. Với các công thức có lượng từ và hai literal trong mỗi mệnh đề tuyển, bài báo thêm các điều kiện trên các thành phần và trên các đường đi giữa các literal phổ quát, và phép kiểm tra vẫn tuyến tính.
:::

::: solution exr:gra-giant-compute
Một lần chạy thuật toán Tarjan bằng Python với 10 đồ thị ngẫu nhiên cho mỗi $c$ cho các giá trị trung bình sau:

| $c$ | thành phần lớn nhất | $\theta^2 n$ | số thành phần |
| --- | --- | --- | --- |
| 0.5 | 1.3 | | 9999.7 |
| 0.8 | 3.7 | | 9996.0 |
| 1 | 21.5 | | 9973.1 |
| 1.2 | 957.7 | 984 | 9038.7 |
| 1.5 | 3442.0 | 3397 | 6557.6 |
| 2 | 6314.7 | 6349 | 3685.9 |
| 3 | 8863.1 | 8845 | 1137.9 |

Với $c < 1$, thành phần lớn nhất rất nhỏ, và gần như mọi đỉnh tự nó là một thành phần. Trên $c = 1$, một thành phần khổng lồ xuất hiện, và kích thước của nó gần $\theta^2 n$. Một đỉnh nằm trong nó khi nó tới được nhiều đỉnh và nhiều đỉnh tới được nó, và mỗi sự kiện trong hai sự kiện đó có xác suất khoảng $\theta$.
:::

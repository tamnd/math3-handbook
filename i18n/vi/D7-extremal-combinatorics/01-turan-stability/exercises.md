---
title: "Bài tập"
source: content/D7-extremal-combinatorics/01-turan-stability/exercises.md
source_hash: "7a541162"
translator: agent
reviewed_by: ""
---

::: exercise exr:tstb-turan-plus-edge {level=1}
Thêm một cạnh vào $T_2(8)$. Đồ thị mới có bao nhiêu tam giác? So sánh con số này với @thm:tstb-rademacher và với @eq:tstb-moon-moser. Sau đó thêm một cạnh vào $T_3(9)$ và đếm các đồ thị con đầy đủ trên 4 đỉnh.
:::

::: exercise exr:tstb-five-vertices {level=1}
Tìm tất cả các đồ thị có 5 đỉnh, 5 cạnh và không có tam giác, sai khác một đẳng cấu. Với mỗi đồ thị đó, phải xóa bao nhiêu cạnh để nó trở thành đồ thị hai phía?
:::

::: exercise exr:tstb-prism {level=1}
Lăng trụ có hai tam giác $1, 2, 3$ và $1', 2', 3'$ cùng các cạnh $11'$, $22'$, $33'$. Tìm khoảng cách từ lăng trụ đến $T_2(6) = K_{3,3}$ theo nghĩa của @def:tstb-edit-distance.
:::

::: exercise exr:tstb-23-edges {level=1}
Một đồ thị có 10 đỉnh, 23 cạnh và không có tam giác. Theo @thm:tstb-furedi, xóa bao nhiêu cạnh thì đủ để nó trở thành đồ thị hai phía? @thm:tstb-efps cho con số nào? @prop:tstb-nonbipartite nói gì?
:::

::: exercise exr:tstb-dense-conjecture {level=1}
Dùng @thm:tstb-efps để chứng minh giả thuyết của @rem:tstb-conjecture cho các đồ thị có $m \ge \frac{n^2}{5}$ cạnh. Với $m$ nào trong khoảng này, chứng minh đó cho đúng con số $\frac{n^2}{25}$?
:::

::: exercise exr:tstb-rademacher-sharp {level=2}
Cho $n \ge 3$ và $0 \le q \le \lceil n/2 \rceil - 1$.

1. Tìm một đồ thị có $n$ đỉnh, $\lfloor n^2/4 \rfloor + q$ cạnh và đúng $q \lfloor n/2 \rfloor$ tam giác. Kết luận rằng cận của @thm:tstb-rademacher đạt được với mỗi $n \ge 3$.
2. Cho $n \ge 5$ lẻ. Thêm một cạnh vào phần nhỏ hơn của $T_2(n)$. Đồ thị này có bao nhiêu tam giác?
3. Với $q$ lớn hơn, có thể có ít tam giác hơn. Tìm một đồ thị có 6 đỉnh, $9 + 3$ cạnh và ít hơn $3 \cdot 3$ tam giác.
:::

::: exercise exr:tstb-moon-moser-edges {level=2}
Cho $G$ là một đồ thị có $n$ đỉnh và $m \ge 1$ cạnh.

1. Chứng minh rằng @eq:tstb-moon-moser với $s = 2$ là cận của @prop:tur-triangle-count.
2. Xem lại chứng minh của @thm:tstb-moon-moser với $s = 2$. Chứng minh rằng đẳng thức xảy ra khi và chỉ khi mọi bậc bằng nhau và mỗi đỉnh nằm ngoài một cạnh đều kề với ít nhất một đầu mút của cạnh đó.
3. Chứng minh rằng các đồ thị này là các đồ thị đa phần đầy đủ có ít nhất 2 phần và có các phần cùng kích thước.
:::

::: exercise exr:tstb-majorizing-graphs {level=2}
Đồ thị trội $H$ của @thm:tstb-degree-majorization phụ thuộc vào các lựa chọn, và các đồ thị khác cũng có thể trội hơn $G$ về bậc.

1. Cho $G$ là chu trình 5 đỉnh và $r = 2$. Tìm tất cả các đồ thị $H$ mà cách dựng có thể cho. Có bao nhiêu đồ thị như vậy trên tập đỉnh cố định $\{1, 2, 3, 4, 5\}$?
2. Cho $G$ gồm hai cạnh rời nhau $ab$ và $cd$, và cho $r = 2$. Chứng minh rằng một bản sao của $K_{1,3}$ và một bản sao của $K_{2,2}$ trội hơn $G$ về bậc. Cách dựng có thể cho đồ thị nào trong hai đồ thị đó?
3. Cho $G$ là hợp rời của một tam giác và một đường đi 3 đỉnh, và cho $r = 3$. Chứng minh rằng có hai cách chọn $x_1$ dẫn đến các đồ thị $H$ có số cạnh khác nhau.
:::

::: exercise exr:tstb-best-nonbipartite {level=2}
1. Với mỗi $n \ge 5$, tìm một đồ thị có $n$ đỉnh, $\lfloor \frac{(n-1)^2}{4} \rfloor + 1$ cạnh, không có tam giác và không phải là đồ thị hai phía.
2. Thay các đỉnh của một chu trình 5 đỉnh, theo thứ tự này, bằng các tập độc lập có 1, 2, 2, 2 và 1 đỉnh, và nối đầy đủ các tập liên tiếp. Chứng minh rằng đồ thị trên 8 đỉnh này có số cạnh như trong phần 1 và không đẳng cấu với đồ thị của bạn với $n = 8$.
:::

::: exercise exr:tstb-pentagon-clique {level=2}
Cho $r \ge 2$, và cho $G$ là đồ thị nối của chu trình 5 đỉnh và $K_{r-2}$.

1. Chứng minh rằng $G$ không chứa $K_{r+1}$ và không phải là đồ thị $r$-phần. Tìm $\delta(G)/n$ và so sánh nó với $\frac{3r - 4}{3r - 1}$.
2. Cho $r \ge 3$, $a \ge 1$ và $b \ge 1$. Lấy đồ thị thổi phồng của chu trình 5 đỉnh với các phần kích thước $a$ và $r - 2$ tập độc lập kích thước $b$, và nối đầy đủ từng cặp trong số đó. Chứng minh rằng $\delta(G)/n \le \frac{3r - 4}{3r - 1}$, với đẳng thức chỉ khi $b = 3a$.
3. Dùng phần 2, giải thích vì sao @ex:tstb-join dùng các tập độc lập chứ không dùng các đỉnh đơn lẻ.
:::

::: exercise exr:tstb-large-cut {level=2}
Mỗi đồ thị có một đồ thị con hai phía chứa ít nhất một nửa số cạnh của nó (@prop:large-cut). Cho $G$ là một đồ thị liên thông có $n \ge 1$ đỉnh và $m$ cạnh. Trong bài tập này, bạn cộng thêm khoảng $\frac{n}{4}$ vào cận đó.

1. Cho $V$ là hợp rời của các tập khác rỗng $W_1, \dots, W_k$ sao cho mỗi đồ thị cảm sinh $G[W_i]$ là một hình sao hoặc một đỉnh đơn lẻ. Gọi $f$ là số cạnh nằm bên trong các tập $W_i$. Chứng minh rằng $G$ có một đồ thị con hai phía với ít nhất $\frac{m}{2} + \frac{f}{2}$ cạnh. (Với mỗi $i$, chọn ngẫu nhiên phía nào của hình sao nằm bên trái.)
2. Chứng minh rằng $V$ có một phân hoạch như vậy với không quá một đỉnh đơn lẻ. (Lấy một cây khung có gốc và một lá xa gốc nhất có thể.)
3. Kết luận rằng $G$ có một đồ thị con hai phía với ít nhất $\frac{m}{2} + \frac{n-1}{4}$ cạnh, và chứng minh rằng đẳng thức xảy ra với $K_n$ khi $n$ lẻ.
:::

::: exercise exr:tstb-compute-distance {level=2 compute=true}
Dùng `TriangleFree` và `Distance` của `examples/D7/stability`. Với mỗi $n \le 9$, xét các đồ thị có $n$ đỉnh và không có tam giác. Tìm số cạnh lớn nhất mà một đồ thị như vậy phải xóa để trở thành đồ thị hai phía, và các số cạnh mà tại đó giá trị lớn nhất này xuất hiện. So sánh với $\lfloor n^2/25 \rfloor$. Với $n$ nào thì cận trong giả thuyết của Erdős không đạt được?
:::

::: exercise exr:tstb-lean-five {level=2 lean=true}
Trong Mathlib, `G.CliqueFree 3` nói rằng một đồ thị `G` không có tam giác, `G.edgeFinset` là tập cạnh của nó, và `SimpleGraph.turanNumber n r` là số $t_r(n)$.

1. Chứng minh rằng `turanNumber 5 2 = 6`.
2. Chứng minh rằng một đồ thị trên 5 đỉnh không có tam giác có nhiều nhất 6 cạnh. Dùng `SimpleGraph.CliqueFree.card_edgeFinset_le`, tức là định lý Turán.
:::

::: exercise exr:tstb-majorization-equality {level=3}
Cho $r \ge 1$, và cho $G$ là một đồ thị có $n \ge 1$ đỉnh và không chứa $K_{r+1}$. Ta gọi $G$ là *chặt* nếu mỗi đồ thị $r$-phần $H$ trên cùng tập đỉnh và trội hơn $G$ về bậc đều có cùng các bậc với $G$.

1. Chứng minh rằng một đồ thị chặt là đồ thị đa phần đầy đủ. Chứng minh rằng nó có đúng $r$ phần khác rỗng, hoặc nó là $K_n$ với $n < r$.
2. Cho $G$ là một đồ thị đa phần đầy đủ có đúng $r$ phần khác rỗng. Chứng minh rằng $G$ là chặt. (Nếu $W(v)$ là tập độc lập của $H$ chứa $v$ thì $\sum_v \frac{1}{\lvert W(v) \rvert}$ bằng bao nhiêu?)
3. Tìm một đồ thị chặt $G$ và một đồ thị $H \ne G$ là đồ thị $2$-phần và trội hơn $G$ về bậc.
:::

::: exercise exr:tstb-stability-k4 {level=3}
Bài tập này nói về @thm:tstb-stability cho các đồ thị không chứa $K_4$.

1. Chứng minh rằng có thể lấy $\delta = \frac{\varepsilon^2}{6}$ với $0 < \varepsilon \le 1$. Với $\varepsilon = 0.1$ và $n = 600$, nó cho phép thiếu bao nhiêu cạnh so với $t_3(n)$?
2. Cho $0 \le a < k$ và $n = 3k$, và cho $H$ là đồ thị 3-phần đầy đủ với các phần có $k + a$, $k$ và $k - a$ đỉnh. Chứng minh rằng $H$ có $t_3(n) - a^2$ cạnh, và khoảng cách từ nó đến $T_3(n)$ bằng đúng $2ak - a^2$.
3. Cho $0 < \varepsilon < \frac{1}{9}$, và cho $\delta$ là một số bất kỳ sao cho định lý đúng với số đó khi $r = 3$ và với $\varepsilon$ này. Chứng minh rằng $\delta \le 9 \varepsilon^2$. Vậy bình phương trong phần 1 là cần thiết.
:::

::: exercise exr:tstb-turan-plus-one {level=3}
Cho $r \ge 2$, cho $n \ge 2r$ chia hết cho $r$, và cho $G$ có $n$ đỉnh và $t_r(n) + 1$ cạnh.

1. Chứng minh rằng $T_r(n)$ thêm một cạnh có đúng $\left( \frac{n}{r} \right)^{r-1}$ đồ thị con đầy đủ trên $r + 1$ đỉnh.
2. Cho $x$ là số thực với $t_r(n) + 1 = \left( 1 - \frac{1}{x} \right) \frac{n^2}{2}$. Chứng minh rằng $\frac{1}{x} = \frac{1}{r} - \frac{2}{n^2}$, và $x > r$.
3. Dùng @cor:tstb-many-cliques để chứng minh rằng $G$ có ít nhất $\frac{2}{r + 1} \left( \frac{n}{r} \right)^{r-1}$ đồ thị con đầy đủ trên $r + 1$ đỉnh. Vậy đồ thị của phần 1 là tốt nhất, sai khác nhân tử $\frac{r+1}{2}$. Điều này nói gì với $r = 2$?
:::

::: exercise exr:tstb-pentagon-map {level=3}
Một *đồng cấu* từ $G$ đến chu trình 5 đỉnh trên $\{1, 2, 3, 4, 5\}$ là một ánh xạ $f$ từ $V$ đến $\{1, 2, 3, 4, 5\}$ với điều kiện sau. Với mỗi cạnh $uv$ của $G$, hai giá trị $f(u)$ và $f(v)$ liên tiếp trên chu trình. Cho $G$ là một đồ thị có $n \ge 1$ đỉnh, không có tam giác và có $\delta(G) > \frac{3n}{8}$. Bạn sẽ chứng minh rằng $G$ có một đồng cấu đến chu trình 5 đỉnh. Các chỉ số được lấy theo modulo 5.

1. Chứng minh rằng $G$ là đồ thị hai phía hoặc có một chu trình 5 đỉnh $v_1 v_2 v_3 v_4 v_5$.
2. Gọi $A_i$ là tập các đỉnh kề với $v_{i-1}$ và $v_{i+1}$, và gọi $B$ là tập các đỉnh không nằm trong $A_i$ nào. Chứng minh rằng $\lvert B \rvert < \frac{n}{8}$ và $\lvert A_i \rvert < \frac{n}{4}$. Chứng minh rằng mỗi cạnh giữa các đỉnh của $A_1 \cup \dots \cup A_5$ nối một $A_i$ nào đó với $A_{i+1}$.
3. Cho $b$ kề với $a_1 \in A_1$ và $a_2 \in A_2$. Chứng minh rằng mỗi đỉnh của $G$ kề với không quá 3 trong 8 mục của danh sách $b, a_1, a_2, v_1, \dots, v_5$. Suy ra một mâu thuẫn.
4. Chứng minh rằng với mỗi $b \in B$ có đúng một $i$ sao cho $b$ có láng giềng trong $A_{i-1}$ và trong $A_{i+1}$, và không có láng giềng trong tập $A_j$ nào khác. Hoàn thành chứng minh. Với một cạnh $bb'$ có cả hai đầu mút trong $B$, một danh sách 8 mục lại giúp ta.
5. Chứng minh rằng đồ thị có 8 đỉnh của @ex:tstb-run có bậc nhỏ nhất $\frac{3n}{8}$ và không có đồng cấu nào đến chu trình 5 đỉnh.
:::

::: exercise exr:tstb-book {level=4 source=bollobasnikiforov2005}
Cho $G$ có $n$ đỉnh và $m > \frac{n^2}{4}$ cạnh. Theo @thm:tur-mantel, nó có một tam giác. Bạn sẽ chứng minh rằng có một cạnh nằm trong nhiều hơn $\frac{n}{6}$ tam giác; xem [@bollobasnikiforov2005] về điều này và các kết quả mạnh hơn. Với một cạnh $e$, gọi $t_e$ là số tam giác chứa $e$, và gọi $b$ là $t_e$ lớn nhất. Gọi $T$ là số tam giác, và gọi $t(v)$ là số tam giác chứa $v$.

1. Chứng minh rằng $\sum_e t_e = 3T$, và $\sum_{e = uv} t_e (d(u) + d(v)) = 2 S$ với $S = \sum_v t(v) d(v)$.
2. Cho $x, y, z$ tạo thành một tam giác. Chứng minh rằng $d(x) + d(y) + d(z) \le n + t_{xy} + t_{yz} + t_{xz}$. Suy ra $S \le nT + \sum_e t_e^2$.
3. Giải thích vì sao $\sum_{e = uv} (b - t_e)(n + t_e - d(u) - d(v)) \ge 0$.
4. Khai triển tổng này và chứng minh rằng $b \left( nm - \sum_v d(v)^2 \right) + (6b - n) T \ge 0$.
5. Chứng minh rằng $\sum_v d(v)^2 > nm$, và hoàn thành chứng minh.
:::

## Cùng trao đổi

- Kể cho một người bạn nghe tính ổn định nghĩa là gì, với $K_{5,5}$ làm ví dụ. Những đồ thị nào trên 10 đỉnh không có tam giác thì gần với nó, và đồ thị nào có 20 cạnh thì không gần?
- Chứng minh của Rademacher xóa một đỉnh, bất đẳng thức Moon và Moser đếm các cặp, còn định lý Füredi dựng các phần. Mỗi phương pháp này là tốt nhất cho những câu hỏi nào?
- Khoảng cách chỉnh sửa có phải là một cách tốt để nói rằng hai đồ thị giống nhau không? Tìm hai đồ thị mà bạn thấy giống nhau nhưng có khoảng cách lớn.
- *Dạy lại.* Hãy dạy chứng minh của @thm:tstb-furedi cho một người khác, trên bảng, với đồ thị thổi phồng của chu trình 5 đỉnh. Vẽ các phần, và chứng minh rằng bất đẳng thức @eq:tstb-greedy là một đẳng thức tại mỗi đỉnh. Định lý cho phép xóa 5 cạnh, và cách dựng xóa 4 cạnh. Chứng minh mất đi một cạnh ở đâu?
- Dự án: Tìm các đồ thị có 11 hoặc 12 đỉnh, không có tam giác và phải xóa nhiều cạnh. Bắt đầu từ đồ thị thổi phồng của chu trình 5 đỉnh với các phần kích thước không bằng nhau. Hoặc thay đổi một đồ thị bằng các bước nhỏ và giữ lại những thay đổi tốt. So sánh các con số tốt nhất của bạn với $\frac{n^2}{25}$ và với cận của @thm:tstb-efps.

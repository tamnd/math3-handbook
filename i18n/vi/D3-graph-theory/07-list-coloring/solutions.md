---
title: "Lời giải"
source: content/D3-graph-theory/07-list-coloring/solutions.md
source_hash: "f5d80fb3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lcol-lists
1. Với $K_n$, @prop:lcol-choice-bounds cho $n = \chi(K_n) \le \operatorname{ch}(K_n) \le \Delta + 1 = n$. Với một chu trình lẻ, $3 = \chi \le \operatorname{ch} \le \Delta + 1 = 3$.
2. Nếu đồ thị không có cạnh, mọi danh sách cỡ 1 đều cho một cách tô màu. Nếu nó có một cạnh $uv$, các danh sách $L(u) = L(v) = \{1\}$ không cho cách tô nào.
3. Nếu $G - v$ là $k$-chọn được, tô nó từ các danh sách, rồi tô $v$: ít hơn $k$ láng giềng chặn nhiều nhất $k - 1$ màu của $L(v)$. Nếu $G$ là $k$-chọn được, cho $v$ một danh sách bất kỳ cỡ $k$; một cách tô màu của $G$ thu hẹp lại thành một cách tô màu của $G - v$.
:::

::: answer chk:lcol-two-choosable
1. Không đỉnh nào có bậc 1, nên lõi là toàn bộ đồ thị. Nó chứa một tam giác, mà tam giác không có cách tô nào từ các danh sách $\{1, 2\}$, nên đồ thị không 2-chọn được.
2. Các danh sách $\{1, 2\}$ trên cả năm đỉnh không cho cách tô nào, vì $C_5$ không 2-tô màu được. Các danh sách $\{1, 2\}, \{2, 3\}, \{3, 4\}, \{4, 5\}, \{5, 1\}$ theo thứ tự quanh chu trình đều khác nhau, và các màu $1, 2, 3, 4, 5$ tạo thành một cách tô từ chúng.
3. Đỉnh $v_{2n}$ được tô cuối cùng, và nó có hai láng giềng đã tô là $v_{2n-1}$ và $v_1$. Nếu cả hai màu trong danh sách của nó bị chặn, nó sẽ không có màu. Với $c(v_1) \notin L(v_{2n})$, chỉ $v_{2n-1}$ chặn một màu.
:::

::: answer chk:lcol-degree
1. Cho đường đi là $a b c$ với $L(a) = \{1\}$, $L(c) = \{2\}$ và $L(b) = \{1, 2\}$. Khi đó $a$ và $c$ chặn cả hai màu của $b$. Các khối của $P_3$ là hai bản sao của $K_2$, đều là đồ thị đầy đủ, nên $P_3$ là một cây Gallai, và định lý cho phép có danh sách xấu.
2. $K_4 - e$ và đồ thị Petersen là 2-liên thông, không đầy đủ và không phải chu trình, nên chúng chọn được theo bậc. $K_4$ và $C_5$ thì không: các danh sách bằng nhau $\{1, 2, 3\}$ và $\{1, 2\}$ thất bại.
3. $G$ là 2-liên thông, nên $G - u$ liên thông. Nếu không, một thành phần của $G - u$ không chứa $v$ sẽ không có đỉnh nào có màu dư, và @lem:lcol-slack sẽ không áp dụng được.
:::

::: answer chk:lcol-thomassen
1. Màu của $v_1$ đã biết trước, nên ta có thể tránh nó. Màu của $v_{k-1}$ chỉ được biết sau bước quy nạp, và danh sách của nó có thể quá ngắn để bỏ đi $\gamma$ và $\delta$. Nó chặn nhiều nhất một trong hai màu này, và như vậy là đủ.
2. Nếu không thì khẳng định sai. Lấy chu trình 4 đỉnh $v_1 v_2 v_3 v_4$ với dây cung $v_2 v_4$, cho $v_1$ và $v_3$ các màu 1 và 2, và cho $v_2$ và $v_4$ danh sách $\{1, 2, 3\}$. Cả hai đều phải nhận màu 3, nhưng chúng kề nhau.
3. Chu trình ngoài không có dây cung, nên ta bỏ $v_4$. Các láng giềng của nó theo thứ tự là $v_1, z, v_3$. Ta giữ $\gamma, \delta = 2, 3$ cho $v_4$, nên $z$ nhận danh sách $\{1, 4, 5\}$. Bây giờ $G - v_4$ có chu trình ngoài $v_1 v_2 v_3 z$ và dây cung $v_2 z$. Tam giác $v_1 v_2 z$ cho $z$ màu 4. Sau đó tam giác $v_2 v_3 z$ cho $v_3$ màu 1 hoặc 3, chẳng hạn 1. Cuối cùng, $v_3$ không chặn 2 cũng không chặn 3, nên $v_4$ nhận màu 2. Cách tô màu là $v_1, v_2, v_3, v_4, z = 1, 2, 1, 2, 4$.
:::

::: answer chk:lcol-voigt
1. Lấy $w = 1$, $x_1 = a$, $x_2 = 3$, $x_3 = b$, $y_1 = 5$, $y_2 = 6$ và $y_3 = 2$. Đỉnh $x_1$ kề với $u$, đỉnh lúc này mang màu $b$, nên nó có thể nhận $a$. Tương tự, $x_3$ có thể nhận $b$.
2. Nếu không có cạnh đó, $u$ và $v$ có thể nhận cùng một màu. Không có khối ghép nào được dựng cho một cặp như vậy, và khi đó mọi khối ghép đều có cách tô màu.
3. Định hướng chu trình 4 đỉnh theo vòng. Mỗi đỉnh có bậc ra 1. Các đồ thị con Euler là tập rỗng và toàn bộ chu trình, cả hai đều chẵn, và không có cái nào lẻ. Vậy danh sách cỡ 2 là đủ.
:::

::: answer chk:lcol-galvin
1. Đỉnh 4 không có cung ra, nên nó thuộc mọi nhân. Khi đó 3 không thuộc nhân nào, vì $3 \to 4$. Đỉnh 2 có cung duy nhất đi tới 3, nên 2 thuộc nhân, còn 1 thì không. Nhân duy nhất là $\{2, 4\}$.
2. Tại đầu mút của nó trong $X$, một cạnh trỏ tới các cạnh có màu lớn hơn. Không màu nào lớn hơn $\Delta$.
3. Một nhân của $D$ có thể chứa một đỉnh mà danh sách không chứa $\alpha$, và đỉnh này không thể nhận $\alpha$. Ngoài ra, chỉ những đỉnh mất $\alpha$ mới cần mất một láng giềng ra. Đó là các đỉnh của $S \setminus K$, nên nhân phải hút đúng các đỉnh này.
:::

## Bài tập

::: solution exr:lcol-small
Các giá trị là $\operatorname{ch}(P_4) = \operatorname{ch}(K_{1,4}) = \operatorname{ch}(C_4) = 2$, $\operatorname{ch}(C_5) = 3$, $\operatorname{ch}(K_4) = 4$ và $\operatorname{ch}(W_4) = 3$, theo @exr:lcol-trees, @prop:lcol-even-cycle và @chk:lcol-lists. Với $W_4$, $\chi = 3$ cho cận dưới. Để có cận trên, cho tâm một màu $\alpha$ bất kỳ trong danh sách của nó và bỏ $\alpha$ khỏi các danh sách trên vành. Mỗi danh sách trên vành còn ít nhất 2 màu, và vành là một chu trình 4 đỉnh, vốn 2-chọn được. `Choosable` xác nhận mọi giá trị.
:::

::: solution exr:lcol-c4-lists
Nếu $v_1 = 1$ thì $v_4 = 4$, $v_3 = 3$ và $v_2 = 2$. Nếu $v_1 = 2$ thì $v_2 = 3$, $v_3 = 4$ và $v_4 = 1$. Vậy có hai cách tô màu.
:::

::: solution exr:lcol-kernel-small
Nhân duy nhất là $\{3, 5\}$: nó độc lập, và $1 \to 3$, $2 \to 3$ và $4 \to 5$. Nếu không có cung $13$ thì không có nhân. Một đỉnh nằm ngoài nhân có đỉnh kế tiếp thuộc nhân, và một đỉnh thuộc nhân có đỉnh kế tiếp nằm ngoài nhân, vì nhân độc lập. Vậy các đỉnh xen kẽ nhau quanh chu trình, điều không thể xảy ra với độ dài 5.
:::

::: solution exr:lcol-k33
Cận dưới là @thm:lcol-bipartite-not-choosable với $k = 2$, hoặc @ex:lcol-k33. Để có cận trên, gọi hai phía là $A = \{a_1, a_2, a_3\}$ và $B$, với các danh sách cỡ 3. Nếu hai danh sách trên $A$ có chung một màu $\gamma$, cho cả hai đỉnh màu $\gamma$ và cho đỉnh thứ ba một màu bất kỳ. Khi đó $A$ dùng nhiều nhất 2 màu, và mỗi đỉnh của $B$ có một màu còn trống. Ngược lại, các danh sách trên $A$ rời nhau, và có $27$ cách tô $A$. Một đỉnh $b \in B$ chỉ bị chặn nếu ba màu trên $A$ tạo thành đúng tập $L(b)$. Các danh sách trên $A$ rời nhau, nên nhiều nhất một trong 27 cách tô làm điều này. Vậy nhiều nhất 3 cách tô $A$ là xấu, và một trong các cách còn lại mở rộng được sang $B$.
:::

::: solution exr:lcol-k24
@sec:lcol-two-choosable cho các danh sách cỡ 2 trên $K_{2,4}$ mà không có cách tô màu, nên $\operatorname{ch}(K_{2,4}) \ge 3$. Mọi đồ thị con của $K_{2,4}$ có một đỉnh ở phía lớn đều có một đỉnh bậc nhiều nhất 2, và một đồ thị con nằm trong phía nhỏ không có cạnh. Vậy số tô màu nhiều nhất là 3, và $\operatorname{ch}(K_{2,4}) \le 3$. `BadLists` không tìm thấy danh sách xấu nào cho $K_{2,3}$, đúng như @prop:lcol-k23 khẳng định.
:::

::: solution exr:lcol-trees
Mọi đồ thị con của một cây là một rừng, và một rừng có cạnh thì có một đỉnh bậc 1. Vậy số tô màu của một cây là 2, và $\operatorname{ch} \le 2$. Một cây có cạnh thì có $\chi = 2$, nên $\operatorname{ch} = 2$. Theo @chk:lcol-lists, một rừng là 1-chọn được khi và chỉ khi nó không có cạnh.
:::

::: solution exr:lcol-planar-bipartite
1. Đồ thị hai phía có các cạnh của $G$ ở một phía và các vị trí $(v, 1), (v, 2)$ ở phía kia, và một cạnh $e$ được nối với bốn vị trí của hai đầu mút của nó. Một tập $S$ các cạnh có láng giềng là $2|V(S)|$ vị trí của các đầu mút của chúng, và $2|V(S)| \ge |S|$ theo giả thiết. Vậy theo @thm:hall có một cặp ghép phủ mọi cạnh. Định hướng mỗi cạnh đi ra khỏi đầu mút có vị trí mà cạnh đó nhận. Mỗi đỉnh có hai vị trí, nên bậc ra của nó nhiều nhất là 2.
2. Cho $F$ là một đồ thị con Euler khác rỗng. Đi theo các cung của $F$ từ một đỉnh cho đến khi một đỉnh lặp lại. Ta được một chu trình có hướng trong $F$. Bỏ các cung của nó đi vẫn giữ cân bằng tại mọi đỉnh, nên $F$ là hợp của các chu trình có hướng không có cung chung. Mỗi chu trình như vậy là một chu trình của đồ thị hai phía, nên có độ dài chẵn, và $|F|$ chẵn.
:::

::: solution exr:lcol-acyclic-kernel
1. Đi theo các cung từ một đỉnh bất kỳ. Không đỉnh nào lặp lại, vì không có chu trình có hướng, nên cuộc đi dừng tại một đỉnh có bậc ra 0.
2. Gọi $Z$ là tập các đỉnh có bậc ra 0, và $N$ là tập các đỉnh có một cung đi vào $Z$. Gọi $D'$ là $D$ sau khi bỏ $Z$ và $N$. Theo quy nạp, $D'$ có một nhân $K'$. Khi đó $Z \cup K'$ là một nhân của $D$. Nó độc lập, vì các đỉnh của $Z$ không có cung ra và các đỉnh của $K'$ không thuộc $N$. Một đỉnh của $N$ có một cung đi vào $Z$, và các đỉnh còn lại có một cung đi vào $K'$.
3. Một đồ thị con cảm sinh của $D$ không có chu trình có hướng, nên nó có một nhân theo phần 2. Lấy một thứ tự mà tại mỗi đỉnh có ít hơn $\operatorname{col}(G)$ láng giềng đứng trước, và định hướng mỗi cạnh từ đầu mút đứng sau tới đầu mút đứng trước. Định hướng này không có chu trình có hướng, và các bậc ra của nó nhỏ hơn $\operatorname{col}(G)$. Vậy @thm:lcol-kernel-coloring cho $\operatorname{ch}(G) \le \operatorname{col}(G)$.
:::

::: solution exr:lcol-even-cycle-kernel
Cho các cung là $v_i \to v_{i+1}$, với chỉ số lấy theo modulo $2n$. Một đồ thị con cảm sinh trên một tập con thực sự của các đỉnh là hợp của các đường đi có hướng, nên nó có một nhân theo @exr:lcol-acyclic-kernel. Toàn bộ chu trình có nhân $\{v_2, v_4, \dots, v_{2n}\}$: không cung nào nối hai đỉnh trong số này, và mỗi $v_{2i-1}$ có cung tới $v_{2i}$. Mọi bậc ra đều bằng 1, nên danh sách cỡ 2 là đủ. Với một chu trình lẻ, một định hướng có mọi bậc ra nhiều nhất 1 thì có đúng một cung ra từ mỗi đỉnh, vì số cung bằng số đỉnh. Vậy đó là định hướng vòng, và nó không có nhân theo lập luận của @exr:lcol-kernel-small.
:::

::: solution exr:lcol-precolor
Ta có thể giả sử $G$ có ít nhất ba đỉnh. Thêm cạnh cho đến khi $G$ là một tam giác phân phẳng $T$. Một cách vẽ có thể lấy mặt bất kỳ làm mặt ngoài (Chương 12 chỉ ra điều này), nên ta có thể lấy một mặt tại $v$ làm mặt ngoài. Đặt tên các đỉnh của nó là $v_1 = v$, $v_2$ và $v_3$. Cho $v_1$ màu đã chọn $\alpha$ và cho $v_2$ một màu của $L(v_2) \setminus \{\alpha\}$, rồi áp dụng @thm:lcol-thomassen. Với một cạnh $uv$ có các màu $\alpha \ne \beta$, lấy làm mặt ngoài một trong hai mặt của $T$ tại cạnh $uv$, và đặt $v_1 = u$ và $v_2 = v$.
:::

::: solution exr:lcol-many-sides
Có $k^k$ tập chứa một màu từ mỗi $A_i$, và chúng là các danh sách của phía lớn. Một cách tô phía nhỏ chọn $c(a_i) \in A_i$, và tập $\{c(a_1), \dots, c(a_k)\}$ là danh sách của một đỉnh $b$ nào đó ở phía lớn. Mọi màu của $L(b)$ đều được dùng trên các láng giềng của $b$, nên $b$ không có màu.
:::

::: solution exr:lcol-thomassen-paper
Bài báo chứng minh khẳng định của @thm:lcol-thomassen với cùng hai trường hợp, và đi tới một đồ thị phẳng đã vẽ tổng quát bằng cách thêm cạnh, như trong @thm:lcol-five-choosable.
:::

::: solution exr:lcol-voigt-paper
Đồ thị của Voigt có 238 đỉnh, còn $H$ có 86 đỉnh. Cả hai đều ép một cặp màu xấu lên một vài đỉnh và gắn vào một khối ghép thất bại với cặp màu đó.
:::

::: solution exr:lcol-galvin-paper
Bài báo đi theo @lem:lcol-stable-kernel và @thm:lcol-kernel-coloring. Hai cạnh song song nhận mỗi chiều một cung, và các bậc ra vẫn nhiều nhất là $\Delta - 1$.
:::

::: solution exr:lcol-alon-tarsi-paper
Nếu hệ số của $x_1^{d_1} \cdots x_n^{d_n}$ trong một đa thức bậc $d_1 + \dots + d_n$ khác không, thì đa thức không đồng nhất bằng không trên $S_1 \times \dots \times S_n$ khi $|S_i| > d_i$. Với $\prod (x_u - x_v)$ lấy trên các cung, hệ số này, sai khác một dấu, bằng số đồ thị con Euler chẵn trừ đi số đồ thị con Euler lẻ.
:::

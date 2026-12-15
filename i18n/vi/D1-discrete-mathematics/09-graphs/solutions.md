---
title: Lời giải
source: content/D1-discrete-mathematics/09-graphs/solutions.md
source_hash: "a80f5f95"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:graph-models
1. Đó là số con đường đi ra từ thị trấn, tức là bậc của nó.
2. Lập luận chẵn lẻ không cấm điều đó. Chỉ có hai vùng đất, với 3 và 5 cây cầu, có số cầu lẻ, nên một cuộc dạo như thế phải bắt đầu ở một trong hai vùng đó và kết thúc ở vùng kia. Theo chiều ngược lại mà Hierholzer đã chứng minh, cuộc dạo tồn tại khi từ mỗi vùng đất có thể đi qua các cây cầu tới mọi vùng đất khác.
3. Một cạnh chỉ ghi lại rằng có một học sinh nào đó thi cả hai môn, và điều đó cấm hai môn thi cùng một khung giờ. Một học sinh hay nhiều học sinh cũng cho cùng một quy tắc, nên một cạnh là đủ.
:::

::: answer chk:graph-simple
1. $N(1) = \{2, 3\}$, $N(2) = \{1, 3\}$, $N(3) = \{1, 2, 4\}$, $N(4) = \{3, 5\}$, $N(5) = \{4\}$, với các cỡ $2, 2, 3, 2, 1$.
2. Các đỉnh $b$ và $c$ có bậc 3, còn $a$ và $d$ có bậc 2. Dãy bậc là $(3, 3, 2, 2)$, với $\delta(G) = 2$ và $\Delta(G) = 3$.
3. Không. Nó có tính đối xứng, vì $uv$ và $vu$ là cùng một cạnh. Nó không có tính phản xạ, vì không đỉnh nào là đỉnh kề của chính nó, và nói chung nó không có tính bắc cầu: trong $P_3$, hai đầu mút đều là đỉnh kề của đỉnh ở giữa nhưng không kề nhau.
:::

::: answer chk:graph-handshake
1. Tổng các bậc là $16$, nên có $8$ cạnh.
2. Không. Năm đỉnh bậc lẻ sẽ là một số lẻ các đỉnh bậc lẻ, trái với @thm:odd-degree-even.
3. $(3, 3, 3, 3)$: bỏ 3 để được $(2, 2, 2)$, rồi bỏ 2 để được $(1, 1)$, rồi $(0)$. Danh sách này là khả đồ thị, và đồ thị đó là $K_4$. $(3, 3, 1, 1)$: bỏ 3 để được $(2, 0, 0)$, rồi bỏ 2: hai số hạng tiếp theo là 0 và trở thành $-1$. Danh sách này không khả đồ thị.
:::

::: answer chk:graph-special
1. $K_{10}$ có $\binom{10}{2} = 45$ cạnh, $C_{10}$ có 10, $P_{10}$ có 9 và $K_{4,6}$ có $24$.
2. $K_3$ không phải là đồ thị hai phía: hai trong ba đỉnh của nó sẽ nằm cùng một phía, và chúng kề nhau. $K_{1,5}$ là đồ thị hai phía theo định nghĩa. $Q_1$ là $K_2$, là một đồ thị hai phía.
3. Các đỉnh kề của $\{1, 2\}$ là các tập con 2 phần tử của $\{3, 4, 5\}$: $\{3, 4\}$, $\{3, 5\}$, $\{4, 5\}$. Một đỉnh kề chung của $\{1, 2\}$ và $\{1, 3\}$ không chứa $1, 2, 3$, nên nó chỉ có thể là $\{4, 5\}$.
:::

::: answer chk:graph-subgraphs
1. $G[\{3, 4, 5\}]$ có các cạnh $34$, $35$, $45$: nó là một tam giác. $G - 3$ có các đỉnh $1, 2, 4, 5$ và các cạnh $12$, $14$, $45$.
2. $C_6$ có 6 cạnh và có $\binom{6}{2} = 15$ cặp đỉnh, nên đồ thị bù của nó có $9$ cạnh. Mỗi đỉnh có bậc $5 - 2 = 3$, nên dãy bậc là $(3, 3, 3, 3, 3, 3)$.
3. Có: một phân hoạch hai phía của $G$ thu hẹp trên $S$ là một phân hoạch hai phía của $G[S]$, vì $G[S]$ không có cạnh mới nào. Lập luận đó cũng đúng với mọi đồ thị con.
:::

::: answer chk:graph-isomorphism
1. Không. $K_{1,3}$ có một đỉnh bậc 3, còn $P_4$ không có.
2. Có $\binom{6}{2} = 15$ đồ thị như thế. Hai cạnh hoặc có chung một đầu mút, tạo thành một đường đi $P_3$ và một đỉnh cô lập, hoặc không, tạo thành hai cạnh rời nhau. Vậy có 2 lớp, với 12 và 3 đồ thị có nhãn.
3. Cho $P_4$ có các cạnh $12$, $23$, $34$. Đồ thị bù của nó có các cạnh $13$, $14$, $24$, tạo thành đường đi $3, 1, 4, 2$. Ánh xạ $1 \mapsto 3$, $2 \mapsto 1$, $3 \mapsto 4$, $4 \mapsto 2$ biến $12, 23, 34$ thành $31, 14, 42$, nên nó là một đẳng cấu từ $P_4$ đến $\overline{P_4}$.
:::

::: answer chk:graph-adjacency
1. Các danh sách là $1\colon 2, 4$; $2\colon 1, 3$; $3\colon 2, 4$; $4\colon 1, 3$. Bảng có các hàng $0101$, $1010$, $0101$, $1010$.
2. Các danh sách gộp lại chứa $2 \cdot 3000 = 6000$ phần tử, cộng thêm 1000 đầu danh sách. Bảng có $10^6$ ô.
3. Cộng mọi phần tử rồi chia cho 2, vì mỗi cạnh cho hai số 1.
:::

## Bài tập

::: solution exr:graph-degrees
1. $\deg a = 2$, $\deg b = 3$, $\deg c = 3$, $\deg d = 3$, $\deg e = 2$, $\deg f = 1$. Dãy bậc là $(3, 3, 3, 2, 2, 1)$, với $\delta(G) = 1$ và $\Delta(G) = 3$.
2. Tổng các bậc là $14 = 2 \cdot 7$, và có 7 cạnh.
3. Các đỉnh bậc lẻ là $b$, $c$, $d$, $f$: có bốn đỉnh, một số chẵn.
:::

::: solution exr:graph-complement-count
1. Tổng các bậc là $22$, nên $G$ có $11$ cạnh, và $\overline{G}$ có $\binom{8}{2} - 11 = 28 - 11 = 17$ cạnh.
2. Theo @eq:graph-complement-counts, mỗi bậc $d$ trở thành $7 - d$. Dãy bậc của $\overline{G}$ là $(6, 5, 5, 4, 4, 4, 3, 3)$.
3. Không. Hai đồ thị đẳng cấu có cùng số cạnh, mà $11 \ne 17$.
:::

::: solution exr:graph-special-counts
$K_n$: $n$ đỉnh, $\binom{n}{2}$ cạnh, mỗi đỉnh bậc $n - 1$. $P_n$: $n$ đỉnh, $n - 1$ cạnh, hai đầu mút bậc 1 và các đỉnh còn lại bậc 2 (với $n \ge 2$). $C_n$: $n$ đỉnh, $n$ cạnh, mỗi đỉnh bậc 2. $K_{p,q}$: $p + q$ đỉnh, $pq$ cạnh, bậc $q$ ở phía có $p$ đỉnh và bậc $p$ ở phía kia. $Q_d$: $2^d$ đỉnh, mỗi đỉnh bậc $d$, nên có $d \, 2^{d-1}$ cạnh theo @thm:handshake. Đồ thị Petersen: 10 đỉnh, 15 cạnh, mỗi đỉnh bậc 3. Các đồ thị chính quy là $K_n$, $C_n$, $Q_d$, đồ thị Petersen, $K_{p,q}$ khi $p = q$, và $P_n$ chỉ khi $n \le 2$.
:::

::: solution exr:graph-iso-small
1. Không: $C_4$ là đồ thị 2-chính quy, còn $K_{1,3}$ có một đỉnh bậc 3.
2. Có. Cho $C_4$ là $1, 2, 3, 4$. Các cạnh của nó là bốn cặp gồm một phần tử của $\{1, 3\}$ và một phần tử của $\{2, 4\}$, nên $C_4$ là $K_{2,2}$ với hai phía $\{1, 3\}$ và $\{2, 4\}$.
3. Không. Cả hai đều là đồ thị 2-chính quy có 6 đỉnh và 6 cạnh, nhưng $C_6$ không có tam giác nào, còn đồ thị kia có hai.
4. Có. Cả hai đều có 4 đỉnh và 5 cạnh, nên cả hai đều là $K_4$ bỏ đi một cạnh. Giả sử đồ thị thứ nhất thiếu cạnh $uv$ và đồ thị thứ hai thiếu cạnh $xy$. Mọi song ánh biến $u$ và $v$ thành $x$ và $y$ đều biến cặp bị thiếu thành cặp bị thiếu, nên nó biến năm cạnh thành năm cạnh và là một đẳng cấu.
:::

::: solution exr:graph-adjacency-matrix
1. Các danh sách là $1\colon 2, 3, 4$; $2\colon 1$; $3\colon 1$; $4\colon 1$. Bảng có các hàng $0111$, $1000$, $1000$, $1000$.
2. Các hàng cho các cạnh $12$, $15$, $23$, $34$, $45$. Đây là chu trình $1, 2, 3, 4, 5$, tức là đồ thị $C_5$.
:::

::: solution exr:graph-no-3331
1. Một đồ thị có 4 đỉnh có các bậc không quá 3. Ba đỉnh bậc 3 kề với mọi đỉnh khác, nên mỗi đỉnh còn lại có bậc ít nhất 3. Nhưng đỉnh thứ tư có bậc 1, mâu thuẫn.
2. Hai đỉnh bậc 5 kề với cả 5 đỉnh khác, nên mọi đỉnh còn lại có bậc ít nhất 2. Nhưng có một đỉnh bậc 1.
3. Có. Lấy một cạnh kép $ab$ và các cạnh $ac$, $bc$, $cd$. Khi đó $a$, $b$ và $c$ có bậc 3 và $d$ có bậc 1.
:::

::: solution exr:graph-labelled-count
1. Một đồ thị có $m$ cạnh trên $\{1, \dots, n\}$ là một tập con cỡ $m$ của $\binom{n}{2}$ cặp đỉnh. Vậy có $\binom{\binom{n}{2}}{m}$ đồ thị như thế.
2. Lấy tổng theo $m$: $\sum_{m} \binom{N}{m} = 2^N$ với $N = \binom{n}{2}$, theo định lý nhị thức với $x = y = 1$.
3. $\binom{10}{5} = 252$. Một chu trình trên $\{1, \dots, 5\}$ là một thứ tự vòng của 5 đỉnh, không có điểm bắt đầu và không có chiều. Có $5!/(5 \cdot 2) = 12$ chu trình như thế.
:::

::: solution exr:graph-same-degree
1. Mỗi bậc nằm trong $\{0, 1, \dots, n - 1\}$, một tập gồm $n$ giá trị. Một đỉnh bậc $n - 1$ kề với mọi đỉnh khác, nên khi đó không đỉnh nào có bậc 0. Vậy $n$ bậc nhận nhiều nhất $n - 1$ giá trị, và theo nguyên lý chuồng bồ câu, có hai bậc bằng nhau.
2. Cho $G_2 = K_2$. Với $G_n$ không có đỉnh cô lập và có đúng một cặp bậc bằng nhau, gọi $G_{n+1}$ là $\overline{G_n}$ thêm một đỉnh mới kề với mọi đỉnh khác. Một đỉnh cũ $v$ có bậc mới $(n - 1 - \deg v) + 1 = n - \deg v$, nằm trong $\{1, \dots, n - 1\}$. Các giá trị này có đúng một cặp bằng nhau, như các bậc của $G_n$. Đỉnh mới có bậc $n$, không đỉnh nào khác có bậc đó, và $G_{n+1}$ không có đỉnh cô lập. Cách này cho $P_3$ khi $n = 3$ và tam giác $\{1,2,3\}$ có thêm một đuôi khi $n = 4$.
:::

::: solution exr:graph-bipartite-edges
1. Giả sử hai phía có $p$ và $q = n - p$ đỉnh. Mỗi cạnh nối hai phía, nên $m \le pq$. Vì $(p - q)^2 \ge 0$, ta có $4pq \le (p + q)^2 = n^2$, nên $m \le n^2 / 4$.
2. Đẳng thức cần $m = pq$ và $p = q$. Vậy $n$ chẵn và đồ thị là $K_{n/2, n/2}$.
:::

::: solution exr:graph-regular-exists
Nếu có một đồ thị $r$-chính quy trên $n$ đỉnh, thì $nr = 2m$ theo @thm:handshake, nên $nr$ là số chẵn. Ngược lại, đặt các đỉnh $0, \dots, n - 1$ quanh một đường tròn. Nếu $r = 2s$ chẵn, nối mỗi đỉnh $i$ với $i \pm 1, \dots, i \pm s$, các số lấy theo mod $n$. Đó là $2s$ đỉnh khác nhau, vì $2s \le n - 1$, nên mỗi đỉnh có bậc $r$. Nếu $r = 2s + 1$ lẻ, thì $n$ chẵn. Nối mỗi đỉnh $i$ như trên và nối thêm với $i + n/2$. Vì $2s + 1 \le n - 1$, ta có $s < n/2$, nên đỉnh đối diện là đỉnh mới và mỗi đỉnh có bậc $2s + 1$.
:::

::: solution exr:graph-petersen
1. Có $\binom{5}{2} = 10$ đỉnh. Một tập con 2 phần tử $\{a, b\}$ rời với các tập con 2 phần tử của ba phần tử còn lại, và có $\binom{3}{2} = 3$ tập như thế. Vậy đồ thị là 3-chính quy và có $10 \cdot 3 / 2 = 15$ cạnh.
2. Một tam giác sẽ là ba tập con 2 phần tử đôi một rời nhau của $\{1, \dots, 5\}$, và chúng cần 6 phần tử.
3. Hai đỉnh khác nhau và không kề nhau có chung một phần tử, chẳng hạn $\{a, b\}$ và $\{a, c\}$. Một đỉnh kề chung phải rời với $\{a, b, c\}$, nên nó là tập con 2 phần tử gồm hai phần tử còn lại, và nó là duy nhất. Giả sử $u, v, w, x$ là một chu trình $C_4$. Các đỉnh $u$ và $w$ không kề nhau, vì nếu kề thì $u, v, w$ là một tam giác. Nhưng $v$ và $x$ là hai đỉnh kề chung khác nhau của $u$ và $w$, mâu thuẫn.
:::

::: solution exr:graph-triangle-six
1. Lấy một đỉnh $v$. Mỗi đỉnh trong 5 đỉnh còn lại là đỉnh kề của $v$ trong $G$ hoặc trong $\overline{G}$, nên trong một trong hai đồ thị, chẳng hạn $G$, đỉnh $v$ có ít nhất 3 đỉnh kề $a, b, c$. Nếu một trong các cặp $ab$, $ac$, $bc$ là một cạnh của $G$, cặp đó cùng với $v$ tạo thành một tam giác của $G$. Nếu không cặp nào là cạnh, thì $a, b, c$ là một tam giác của $\overline{G}$. Trường hợp $\overline{G}$ cũng vậy, với vai trò hai đồ thị đổi cho nhau.
2. $C_5$. Nó không có tam giác nào, và đồ thị bù của nó lại là một $C_5$ theo @ex:graph-c5-self-complementary.
:::

::: solution exr:graph-self-complementary
1. $G$ và $\overline{G}$ có cùng số cạnh $m$, và $2m = \binom{n}{2}$. Vậy $m = n(n-1)/4$, và 4 chia hết $n(n - 1)$. Một trong hai số $n$ và $n - 1$ là số lẻ, nên 4 chia hết số còn lại, và $n \equiv 0$ hoặc $1 \pmod 4$.
2. $P_4$, theo @chk:graph-isomorphism, và $C_5$, theo @ex:graph-c5-self-complementary.
3. Lấy bốn tập $A$, $B$, $C$, $D$, mỗi tập gồm hai đỉnh. Nối hai đỉnh của $B$ với nhau và hai đỉnh của $C$ với nhau. Nối mỗi đỉnh của $A$ với mỗi đỉnh của $B$, mỗi đỉnh của $B$ với mỗi đỉnh của $C$, và mỗi đỉnh của $C$ với mỗi đỉnh của $D$. Ta được $1 + 1 + 4 + 4 + 4 = 14 = 28/2$ cạnh. Trong đồ thị bù, $A$ và $D$ là các tập có cạnh bên trong, và các tập được nối với nhau theo thứ tự $C$, $A$, $D$, $B$. Vậy ánh xạ biến $A, B, C, D$ lần lượt thành $C, A, D, B$, theo từng cặp đỉnh, là một đẳng cấu từ $G$ đến $\overline{G}$.
:::

::: solution exr:graph-hypercube
1. Hai từ kề nhau khác nhau ở một vị trí, nên số chữ số 1 của chúng chênh nhau 1 và có tính chẵn lẻ khác nhau. Vậy mỗi cạnh nối một từ chẵn với một từ lẻ.
2. Giả sử $x$ và $y$ khác nhau ở $k \ge 1$ vị trí. Một đỉnh kề chung khác $x$ ở một vị trí và khác $y$ ở một vị trí, nên $k \le 2$. Nếu $k = 1$, thì $x$ và $y$ nằm ở hai phía khác nhau của phân hoạch hai phía, và một đỉnh kề chung sẽ nằm ở cả hai phía, nên không có đỉnh kề chung nào. Nếu $k = 2$, các đỉnh kề chung là hai từ trùng với $x$ ở một trong hai vị trí đó và trùng với $y$ ở vị trí kia.
3. Trong một chu trình $u, v, w, x$, các đỉnh $u$ và $w$ khác nhau ở hai vị trí, và $v$ và $x$ là hai đỉnh kề chung của chúng. Vậy mỗi cặp từ khác nhau ở hai vị trí cho đúng một $C_4$, và mỗi $C_4$ sinh ra từ hai đường chéo của nó. Có $2^d \binom{d}{2} / 2$ cặp như thế, nên $Q_d$ có $2^{d-2} \binom{d}{2}$ chu trình $C_4$. Với $Q_3$, số này là 6 mặt của hình lập phương.
:::

::: solution exr:graph-unlabelled-four
1. Với 0 cạnh: đồ thị rỗng. Với 1 cạnh: một cạnh và hai đỉnh cô lập. Với 2 cạnh: hai cạnh rời nhau, hoặc một đường đi $P_3$ và một đỉnh cô lập. Với 3 cạnh: tam giác và một đỉnh cô lập, đồ thị hình sao $K_{1,3}$, hoặc đường đi $P_4$. Với 4 cạnh: chu trình $C_4$, hoặc một tam giác có thêm một đuôi. Với 5 cạnh: $K_4$ bỏ đi một cạnh. Với 6 cạnh: $K_4$. Đó là $1 + 1 + 2 + 3 + 2 + 1 + 1 = 11$ đồ thị.
2. Đồ thị bù của một đồ thị có $m$ cạnh có $6 - m$ cạnh. Các cặp là đồ thị rỗng và $K_4$, một cạnh và $K_4$ bỏ đi một cạnh, hai cạnh rời nhau và $C_4$. Ngoài ra $P_3$ với một đỉnh cô lập ghép với tam giác có thêm một đuôi, và tam giác với một đỉnh cô lập ghép với $K_{1,3}$. Đường đi $P_4$ là đồ thị bù của chính nó, và nó là đồ thị tự bù duy nhất.
3. Theo thứ tự của phần 1, các số đếm là 1; 6; 3 và 12; 4, 4 và 12; 3 và 12; 6; 1. Tổng của chúng là $1 + 6 + 15 + 20 + 15 + 6 + 1 = 64 = 2^6$.
:::

::: solution exr:graph-havel-hakimi-compute
1. Chương trình liệt kê các danh sách không tăng độ dài $n$ có các phần tử trong $\{0, \dots, n - 1\}$ và gọi `IsGraphic` trên mỗi danh sách. Số danh sách khả đồ thị với $n = 1, \dots, 9$ là $1, 2, 4, 11, 31, 102, 342, 1213, 4361$.
2. Số ứng viên là $\binom{2n - 1}{n}$, tức là $1, 3, 10, 35, 126, 462, 1716, 6435, 24310$. Số ứng viên có tổng chẵn là $1, 2, 6, 19, 66, 236, 868, 3235, 12190$. Với $n = 9$, tỉ lệ là $4361 / 12190 \approx 0.36$, và tỉ lệ này giảm khi $n$ tăng.
3. Với $n = 4$, 11 đồ thị của @exr:graph-unlabelled-four có 11 dãy bậc khác nhau $(0,0,0,0)$, $(1,1,0,0)$, $(1,1,1,1)$, $(2,1,1,0)$, $(2,2,2,0)$, $(3,1,1,1)$, $(2,2,1,1)$, $(2,2,2,2)$, $(3,2,2,1)$, $(3,3,2,2)$ và $(3,3,3,3)$.
:::

::: solution exr:graph-erdos-gallai
1. Gọi $S$ là tập $k$ đỉnh đầu tiên. Vế trái đếm số đầu mút cạnh thuộc $S$. Một cạnh nằm trong $S$ cho 2 đầu mút, và có nhiều nhất $\binom{k}{2}$ cạnh như thế, cho nhiều nhất $k(k - 1)$. Một đỉnh $i > k$ có nhiều nhất $\min(d_i, k)$ cạnh đi vào $S$.
2. Với $(3, 3, 3, 3)$, bốn bất đẳng thức là $3 \le 3$, $6 \le 6$, $9 \le 9$ và $12 \le 12$. Với $(4, 4, 4, 1, 1)$, tại $k = 2$ vế trái là $8$ và vế phải là $2 + 2 + 1 + 1 = 6$, nên điều kiện sai tại $k = 2$.
3. Viết $L(k)$ và $R(k)$ cho hai vế. Ta quy nạp theo $\sum d_i$. Các số hạng 0 ở cuối không làm thay đổi bất đẳng thức nào ứng với $k$ nhỏ hơn, nên ta bỏ chúng đi và thêm các đỉnh cô lập ở cuối. Nếu không còn số hạng nào, đồ thị rỗng thỏa mãn. Vậy giả sử $d_n \ge 1$. Bất đẳng thức ứng với $k = 1$ cho $d_1 \le n - 1$, nên $n \ge 2$.

Gọi $t$ là chỉ số lớn nhất với $t \le n - 1$ và $d_t = d_1$. Gọi $d'$ là $d$ sau khi giảm $d_t$ và $d_n$ đi 1. Khi đó $d'_1 \ge \dots \ge d'_n$ vẫn đúng, và $d'$ có tổng chẵn. Ta chứng minh $d'$ thỏa mãn điều kiện. Chú ý rằng $\min(d - 1, k) = \min(d, k) - 1$ nếu $d \le k$, và $\min(d - 1, k) = \min(d, k)$ nếu $d > k$.

Nếu $k \ge t$, thì $L'(k) \le L(k) - 1$ và $R'(k) \ge R(k) - 1$, vì chỉ số hạng $n$ có thể làm tổng thay đổi. Nếu $k = n$, thì $L'(n) = L(n) - 2$ và $R'(n) = R(n)$.

Nếu $k < t$, thì $L'(k) = L(k) = k d_1$. Nếu $d_1 \le k - 1$, thì $L'(k) \le k(k - 1)$, và tổng trong $R'(k)$ không âm. Nếu $d_1 = k$, mọi số hạng đều nhiều nhất là $k$, và $R'(k) = k(k - 1) + \sum_{i > k} d_i - 2$. Ta cần $\sum_{i > k} d_i \ge k + 2$. Nếu $t \ge k + 2$, thì $d_{k+1} = d_{k+2} = k$ và $d_n \ge 1$ cho $2k + 1$. Nếu $t = k + 1$, thì $d_{k+1} = k$, và các số hạng sau $t$ cho ít nhất 2: hoặc có hai số hạng như thế, hoặc chỉ có một, là $d_n$, và nó chẵn vì tổng $(k + 1)k + d_n$ chẵn.

Nếu $k < t$ và $d_1 > k$, số hạng $t$ vẫn cho $\min(d_t - 1, k) = k$, và $R'(k) \ge R(k) - 1$. Muốn bất đẳng thức sai thì phải có $L(k) = R(k)$, tức là $k(d_1 - t + 1) = \sum_{i > t} \min(d_i, k)$. Bất đẳng thức ứng với $k + 1 \le t$ cho $(k + 1)(d_1 - t + 1) \le \sum_{i > t} \min(d_i, k + 1)$. Gọi $m$ là số các chỉ số $i > t$ với $d_i \ge k + 1$. Trừ vế theo vế ta được $d_1 - t + 1 \le m$. $m$ số hạng đó cho $k m$ vào tổng, nên $m = d_1 - t + 1$, và các số hạng $i > t$ còn lại cho 0. Nhưng muốn bất đẳng thức sai thì cũng phải có $d_n \le k$, và khi đó $d_n$ cho $d_n \ge 1$ vào tổng, mâu thuẫn.

Theo giả thiết quy nạp, có một đồ thị $G'$ trên $v_1, \dots, v_n$ với các bậc $d'$. Nếu $v_t v_n$ không phải là một cạnh, ta thêm nó vào. Nếu nó là một cạnh, thì $\deg v_t = d_t - 1 \le n - 2$, nên có một đỉnh $v_r \ne v_t$ không kề với $v_t$, và $r \ne n$. Khi đó $\deg v_r = d_r \ge d_n > \deg v_n$, và $v_t$ kề với $v_n$ nhưng không kề với $v_r$. Vậy $v_r$ có ít nhất hai đỉnh kề không kề với $v_n$, và một trong hai đỉnh đó, gọi là $w$, khác $v_n$. Bỏ cạnh $v_r w$ và thêm các cạnh $v_r v_t$ và $w v_n$. Bậc của $v_r$ và $w$ không đổi, còn bậc của $v_t$ và $v_n$ tăng 1.
:::

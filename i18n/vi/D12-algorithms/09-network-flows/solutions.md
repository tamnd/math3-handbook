---
title: "Lời giải"
source: content/D12-algorithms/09-network-flows/solutions.md
source_hash: "6fc48392"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:flw-networks
1. Tại $c$ luồng vào là $4 + 3 = 7$ và luồng ra là 7. Tại $e$ luồng vào là 7 và luồng ra là $0 + 7$. Tại $f$ luồng vào là $6 + 0$ và luồng ra là 6.
2. Điều kiện bảo toàn sai tại $a$, đỉnh này giờ nhận $5 + 1 = 6$ và gửi đi 7. Các khả năng thông qua vẫn được tuân theo.
3. $m = n(n - 1)$.
:::

::: answer chk:flw-cuts
1. Cả ba có khả năng thông qua 17: $9 + 8$, rồi $4 + 6 + 7$, rồi $8 + 9$.
2. Các cung thuận là $sa$, $ba$, $dc$, $df$, với các luồng $6, 1, 3, 6$. Cung nghịch là $ad$, với luồng 3. Luồng ròng là $16 - 3 = 13$.
3. Không. Theo @prop:flw-weak-duality, một luồng cực đại và một lát cắt cực tiểu có $|f| = c(S, T)$, và khi đó mỗi cung nghịch đều trống.
:::

::: answer chk:flw-residual
1. Các cung còn phần còn trống là $sa, sb, ba, ad, bd, ce, ef, et, ft$, và mỗi cung có luồng cho một cung ngược. Từ $s$ phép tìm kiếm tới được $a$, $b$ và $d$. Từ $d$ chỉ có các cung ngược tới $a$ và $b$ đi ra, nên không có đường đi tới $t$.
2. Sau hai đường đi, giá trị là 2, với một đơn vị trên mỗi cung $sa$, $at$, $sb$, $bt$. Đường đi $s, a, b, t$ vẫn có khả năng thông qua thặng dư 1, và nó đưa giá trị lên 3, giá trị lớn nhất.
3. Nó là tổng của $c(u, v) - f(u, v) \ge 0$ và $f(v, u) \ge 0$.
:::

::: answer chk:flw-mfmc
1. Theo điều kiện 2, không đường đi nào của $N_f$ dẫn từ $s$ tới $t$, nên phép tìm kiếm không tới được $t$.
2. Theo @thm:flw-integrality, có một luồng cực đại là luồng nguyên, nên giá trị lớn nhất là một số nguyên. Mọi luồng cực đại đều có giá trị này.
3. Các lát cắt $\{s\}$ và $\{s, a, b\}$, cả hai có khả năng thông qua 3. Các lát cắt $\{s, a\}$ và $\{s, b\}$ có khả năng thông qua 4.
:::

::: answer chk:flw-edmonds-karp
1. Phép tìm kiếm cho khoảng cách 1 tới $a$ và $b$, 2 tới $c$ và $d$, 3 tới $e$ và $f$, và 4 tới $t$. Vậy đường đi đầu tiên có 4 cung. Các đường đi có 4 cung là $s, a, c, e, t$ và $s, a, d, f, t$ và $s, b, d, f, t$.
2. Một pha, với các tầng $0, 1, 1, 2$ cho $s, a, b, t$. Cung $ab$ nối hai đỉnh ở tầng 1, nên nó không nằm trong đồ thị phân tầng. Pha này gửi $C = 5$ dọc theo $s, a, t$ và 5 dọc theo $s, b, t$: hai đường đi.
3. Cho $d$ là các khoảng cách lúc bắt đầu một loạt như vậy, với $d(t) = k$, và cho $A$ là tập các cung thặng dư $(u, v)$ lúc bắt đầu với $d(v) = d(u) + 1$. Trong loạt đó, mỗi cung thặng dư là một cung có từ lúc bắt đầu, với $d(v) \le d(u) + 1$, hoặc là cung ngược của một cung của $A$ trên một đường đi trước đó, với $d(v) = d(u) - 1$. Một đường đi từ $s$ tới $t$ có $k$ cung làm $d$ tăng 1 trên mỗi cung, nên mọi cung của nó nằm trong $A$. Mỗi lần tăng luồng làm đầy một cung của $A$. Cung này không quay lại trong loạt đó, vì điều đó cần một đường đi qua cung ngược của nó. Vậy loạt đó có nhiều nhất $|A| \le 2m$ lần tăng luồng.
:::

::: answer chk:flw-matching
1. $u_1 v_2$, $u_3 v_3$, $u_4 v_1$, $u_5 v_4$. Phủ đỉnh gặp $u_1 v_1$ và $u_1 v_2$ tại $u_1$, ba cạnh tại $u_3$, hai cạnh tại $u_5$, và $u_2 v_1$ và $u_4 v_1$ tại $v_1$.
2. Với khả năng thông qua 1, một lát cắt cực tiểu có thể chứa một cung $(u, w)$ với $u \in S$ và $w \in T$. Khi đó không đỉnh nào của $C$ phủ cạnh $uw$. Với khả năng thông qua lớn, một lát cắt như vậy không là cực tiểu.
3. Có: $u_1 v_2$, $u_2 v_1$, $u_3 v_3$, $u_4 v_5$, $u_5 v_4$.
:::

::: answer chk:flw-applications
1. Hai đường đi, $s, a, t$ và $s, b, t$. Các cung $sa$ và $sb$ cắt mọi đường đi.
2. Mọi cung tại $s^*$ đều rời $s^*$, và tổng các khả năng thông qua của chúng là $D$. Một luồng có giá trị $D$ gửi $D$ ra khỏi $s^*$, nên nó làm đầy từng cung đó.
3. Lợi nhuận là 21 và các công cụ tốn 17, nên lợi nhuận ròng là 4, nhỏ hơn 5.
:::

## Bài tập

::: solution exr:flw-check-flow
Hàm thứ nhất là một luồng có giá trị $5 + 8 = 13$. Mỗi giá trị không vượt quá khả năng thông qua của nó, và các đỉnh $a, b, c, d, e, f$ có các luồng vào $7, 8, 7, 9, 7, 7$, bằng các luồng ra của chúng. Hàm thứ hai tuân theo các khả năng thông qua. Điều kiện bảo toàn sai tại $a$, với luồng vào 7 và luồng ra $4 + 2 = 6$, và tại $b$, với luồng vào 7 và luồng ra $1 + 7 = 8$. Tại $d$ nó đúng, với $2 + 7 = 3 + 6$.
:::

::: solution exr:flw-cut-capacities
Các lát cắt được cho bởi $S$. Luồng bằng 2 trên $sa$, $ab$ và $bt$.

| $S$ | khả năng thông qua | luồng thuận | luồng nghịch | ròng |
|---|---|---|---|---|
| $\{s\}$ | $2 + 1 = 3$ | 2 | 0 | 2 |
| $\{s, a\}$ | $1 + 2 + 1 = 4$ | 2 | 0 | 2 |
| $\{s, b\}$ | $2 + 2 = 4$ | 4 | 2 | 2 |
| $\{s, a, b\}$ | $1 + 2 = 3$ | 2 | 0 | 2 |

Luồng ròng bằng 2 với mọi lát cắt. Các lát cắt cực tiểu là $\{s\}$ và $\{s, a, b\}$.
:::

::: solution exr:flw-ford-fulkerson-hand
Các đường đi là $s, a, c, e, t$ với $\delta = 4$, rồi $s, a, d, f, t$ với $\delta = 5$, rồi $s, b, d, f, t$ với $\delta = 1$, và $s, b, d, c, e, t$ với $\delta = 3$. Giá trị là 13. Luồng cuối cùng là 9 trên $sa$, 4 trên $sb$, 0 trên $ba$, 4 trên $ac$, 5 trên $ad$ và 4 trên $bd$. Nó là 3 trên $dc$, 7 trên $ce$, 6 trên $df$, 0 trên $ef$, 7 trên $et$ và 6 trên $ft$. Nó khác luồng của @fig:flw-opening. Phép tìm kiếm cuối cùng tới được $s, a, b, d$, và lát cắt là lát cắt được tô bóng của hình, có khả năng thông qua 13.
:::

::: solution exr:flw-min-cut-from-flow
1. Theo @prop:flw-weak-duality, $f$ làm đầy mỗi cung thuận của $(S, T)$ và để trống mỗi cung nghịch. Vậy $c_f(u, v) = 0$ với $u \in S$ và $v \in T$, và phép tìm kiếm từ $s$ không bao giờ rời $S$. Lát cắt $(S_f, V \setminus S_f)$ là một lát cắt cực tiểu theo chứng minh của @thm:flw-max-flow-min-cut. Nếu $g$ là một luồng cực đại khác, thì $S_g \subseteq S_f$ và $S_f \subseteq S_g$, theo lập luận này cho cả hai lát cắt.
2. Vì $N_f$ không có đường đi từ $s$ tới $t$, $s \notin T_f$. Với $u \notin T_f$ và $v \in T_f$, $c_f(u, v) = 0$, vì nếu không thì $u$ sẽ tới được $t$. Như trong chứng minh của định lý, $f$ làm đầy các cung thuận và làm trống các cung nghịch, nên khả năng thông qua là $|f|$. Theo phần 1, các cung của $N_f$ từ $S$ tới $T$ có khả năng thông qua thặng dư 0, nên không đỉnh nào của $S$ tới được $t$, và $T_f \subseteq T$.
3. Nếu $S_f \cup T_f = V$, thì mỗi lát cắt cực tiểu có $S \supseteq S_f$ và $T \supseteq T_f$, nên $S = S_f$. Nếu một đỉnh $v$ không nằm trong tập nào, thì $(S_f, V \setminus S_f)$ và $(V \setminus T_f, T_f)$ là hai lát cắt cực tiểu đặt $v$ ở hai phía khác nhau.
:::

::: solution exr:flw-vertex-capacities
Thay mỗi đỉnh $v \ne s, t$ bằng hai đỉnh $v^-$ và $v^+$ và cung $(v^-, v^+)$ có khả năng thông qua $c(v)$. Một cung $(u, v)$ trở thành $(u^+, v^-)$, với $s^+ = s$ và $t^- = t$. Mọi luồng đi qua $v$ đều đi qua cung mới, nên các luồng tuân theo khả năng thông qua của đỉnh khi và chỉ khi chúng là luồng của mạng mới.

Với định lý Menger, cho mỗi đỉnh khả năng thông qua 1 và mỗi cung khả năng thông qua $n$. Các đường đi không có đỉnh trong chung cho một luồng, mỗi đường một đơn vị. Một luồng nguyên tách thành các đường đi như trong chứng minh của @thm:flw-menger-arcs, và các đường đi này không có đỉnh trong chung, vì mỗi cung $(v^-, v^+)$ mang nhiều nhất 1. Một lát cắt cực tiểu có khả năng thông qua nhiều nhất $n - 2$, vì lát cắt gồm mọi cung $(v^-, v^+)$ có khả năng thông qua như vậy, nên nó không chứa cung nào có khả năng thông qua $n$. Các cung thuận của nó là các cung $(v^-, v^+)$, và các đỉnh $v$ gặp mỗi đường đi. Không có cung $(s, t)$, nên cách này dùng được. Mỗi tập đỉnh gặp mọi đường đi thì gặp mỗi đường đi rời nhau tại một đỉnh khác nhau, điều này cho bất đẳng thức còn lại.
:::

::: solution exr:flw-multi-source
Thêm một đỉnh $s^*$ với một cung $(s^*, s_i)$ cho mỗi $i$ và một đỉnh $t^*$ với một cung $(t_j, t^*)$ cho mỗi $j$. Cho các cung này một khả năng thông qua lớn hơn tổng mọi khả năng thông qua. Như với một đỉnh phát, không cho cung nào đi vào một đỉnh phát và không cho cung nào rời một đỉnh thu. Một luồng của bài toán cũ trở thành một luồng từ $s^*$ tới $t^*$ với luồng ra của $s_i$ trên $(s^*, s_i)$ và luồng vào của $t_j$ trên $(t_j, t^*)$. Ngược lại, xóa các đỉnh mới. Các giá trị bằng nhau. Một cận $a_i$ cho lượng cung của $s_i$ trở thành khả năng thông qua của $(s^*, s_i)$, và một cận cho lượng mà $t_j$ có thể nhận trở thành khả năng thông qua của $(t_j, t^*)$.
:::

::: solution exr:flw-decomposition
Lặp lại bước sau chừng nào còn một cung có luồng dương. Nếu các cung có luồng dương chứa một chu trình, cho $\epsilon$ là luồng nhỏ nhất của nó, và trừ $\epsilon$ dọc theo chu trình. Ngược lại, các cung dương tạo thành một đồ thị không có chu trình. Có một đỉnh có luồng ra dương và không có luồng vào dương. Nó không là một đỉnh có điều kiện bảo toàn, và không là $t$, nên nó là $s$, và $|f| > 0$. Đi từ $s$ dọc theo các cung dương. Mỗi đỉnh $v \ne t$ mà hành trình đi vào có luồng vào dương, nên có luồng ra dương, và hành trình không bao giờ lặp lại một đỉnh. Vậy nó kết thúc tại $t$, và việc trừ luồng nhỏ nhất $\epsilon$ của nó dọc theo đường đi làm giá trị giảm $\epsilon$.

Mỗi bước để lại một luồng, và làm thêm ít nhất một cung thành 0. Vậy có nhiều nhất $m$ bước, và $f$ là tổng của các luồng đường đi và luồng chu trình đã bỏ đi. Các giá trị của các luồng đường đi có tổng là $|f|$, vì các chu trình không làm đổi giá trị. Nếu $f$ là luồng nguyên, mỗi $\epsilon$ là một số nguyên và mọi phần đều nguyên.
:::

::: solution exr:flw-konig-matrix
Lấy đồ thị hai phía với các hàng ở một phía và các cột ở phía kia, và một cạnh cho mỗi số 1. Một tập các số một không có hai số nào nằm trên một đường là một cặp ghép, và một tập các đường phủ mọi số một là một phủ đỉnh. Vậy @prop:flw-konig cho khẳng định. Với ma trận đã cho, hàng 2 và hàng 4 có số 1 duy nhất ở cột 1, nên có nhiều nhất 3 số một độc lập. Các số một tại (1, 2), (2, 1), (3, 3) là độc lập, và hàng 1, hàng 3 và cột 1 phủ mọi số một. Cả hai số đều bằng 3.
:::

::: solution exr:flw-distances-to-t
Giả sử có $v$ với $\bar d_{f'}(v) < \bar d_f(v)$, và chọn một đỉnh như vậy với $\bar d_{f'}(v)$ nhỏ nhất. Khi đó $v \ne t$. Cho $w$ là đỉnh sau $v$ trên một đường đi ngắn nhất từ $v$ tới $t$ trong $N_{f'}$, nên $\bar d_{f'}(w) = \bar d_{f'}(v) - 1 \ge \bar d_f(w)$. Nếu $(v, w)$ là một cung của $N_f$, thì $\bar d_f(v) \le 1 + \bar d_f(w) \le 1 + \bar d_{f'}(w) = \bar d_{f'}(v)$, mâu thuẫn. Ngược lại, $(w, v)$ nằm trên đường tăng $P$. Bây giờ ta dùng việc $P$ là một đường đi ngắn nhất từ $s$ tới $t$: khi đó mỗi phần của nó từ một đỉnh tới $t$ là một đường đi ngắn nhất tới $t$, nên $\bar d_f(w) = \bar d_f(v) + 1$. Khi đó $\bar d_f(v) = \bar d_f(w) - 1 \le \bar d_{f'}(v) - 2$, lại mâu thuẫn.
:::

::: solution exr:flw-menger-undirected
Cho $D$ là đồ thị có hướng có cả hai cung cho mỗi cạnh, mọi cung có khả năng thông qua 1, và cho $f$ là một luồng cực đại nguyên. Nếu $f(u, v) = f(v, u) = 1$, đặt cả hai bằng 0. Việc này giữ điều kiện bảo toàn và giá trị. Bây giờ mỗi cạnh mang luồng theo nhiều nhất một chiều. Các đường đi của chứng minh của @thm:flw-menger-arcs không có cung chung, và không có hai đường nào dùng hai cung của cùng một cạnh, nên chúng không có cạnh chung. Điều này cho $|f|$ đường đi không có cạnh chung.

Một lát cắt cực tiểu $(S, T)$ của $D$ có các cung thuận là một cung cho mỗi cạnh giữa $S$ và $T$. Việc bỏ $|f|$ cạnh này làm $s$ mất liên thông với $t$, vì mỗi đường đi từ $s$ tới $t$ có một cạnh từ $S$ tới $T$. Như trước, một tập cạnh làm $s$ mất liên thông với $t$ thì gặp mỗi đường đi rời nhau tại một cạnh khác nhau.
:::

::: solution exr:flw-lower-bounds
Viết $f = \ell + g$. Điều kiện $\ell \le f \le c$ trở thành $0 \le g \le c - \ell$. Điều kiện nhu cầu trở thành $g(V, v) - g(v, V) = d(v) - \bigl( \ell(V, v) - \ell(v, V) \bigr) = d'(v)$. Vậy $f$ tồn tại khi và chỉ khi tồn tại một lưu thông $g$ với các khả năng thông qua $c - \ell$ và các nhu cầu $d'$, điều mà @prop:flw-circulation quyết định. Với một luồng từ $s$ tới $t$ có cận dưới, thêm cung $(t, s)$ với cận dưới 0 và một khả năng thông qua lớn hơn tổng mọi khả năng thông qua, và đặt mọi nhu cầu bằng 0. Một lưu thông của đồ thị mới là một luồng từ $s$ tới $t$ của đồ thị cũ, với giá trị $f(t, s)$, và ngược lại.
:::

::: solution exr:flw-elimination
Cho $G^*$ là số trận còn lại giữa các đội khác $k$. Nếu một đỉnh cặp $\{i, j\}$ nằm trong $S$, thì $i, j \in S$, vì nếu không sẽ có một cung có khả năng thông qua $\infty$ đi qua lát cắt. Vậy các cặp trong $S$ là các cặp bên trong $R$. Việc đưa mọi cặp bên trong $R$ vào $S$ không làm tăng khả năng thông qua, nên ta có thể giả sử điều đó. Khi đó
$$c(S, T) = G^* - g(R) + \sum_{i \in R} (W - w_i),$$
trong đó $g(R)$ là số trận còn lại bên trong $R$. Nếu $c(S, T) < G^*$, thì $\sum_{i \in R} w_i + g(R) > |R| W$. Các trận này trao trận thắng cho các đội của $R$, nên cuối cùng các đội của $R$ có hơn $|R| W$ trận thắng, và một đội nào đó của $R$ có hơn $W$ trận thắng.

Với ví dụ, $W = 15 + 3 = 18$, và hiện không đội nào có hơn 18 trận thắng. Tập $R = \{A, B, C\}$ có $18 + 17 + 17 = 52$ trận thắng và 4 trận còn lại giữa các đội của nó. Vì $56 > 3 \cdot 18$, đội $D$ bị loại. Trong mạng, các cung tới $t$ có các khả năng thông qua $0, 1, 1$, nên nhiều nhất 2 trong 4 trận có thể được xếp.
:::

::: solution exr:flw-hall-deficiency
Với $X \subseteq U$, lát cắt với $S = \{s\} \cup X \cup N(X)$ không có cung thuận $(u, w)$ nào và có khả năng thông qua $|U| - |X| + |N(X)|$. Chứng minh của @prop:flw-hall cho thấy mỗi lát cắt cực tiểu có khả năng thông qua ít nhất $|U| - |X| + |N(X)|$ với $X = U \cap S$. Vậy khả năng thông qua nhỏ nhất là $\min_X \bigl( |U| - |X| + |N(X)| \bigr)$, và theo @thm:flw-max-flow-min-cut và @thm:flw-bipartite-matching, đây là kích thước lớn nhất của một cặp ghép. Trong @fig:flw-matching, $X = \{u_2, u_4\}$ cho $|X| - |N(X)| = 1$, và công thức cho $5 - 1 = 4$, giá trị mà cặp ghép của hình đạt được.
:::

::: solution exr:flw-ford-paper
Các luồng dọc theo các đường đi, với tổng trên mỗi cung không vượt quá khả năng thông qua của nó, cộng lại thành một luồng theo nghĩa của @def:flw-flow, và giá trị của nó là tổng các luồng đường đi. Ngược lại, theo @exr:flw-decomposition, một luồng cực đại là tổng của các luồng đường đi và các luồng chu trình, với tổng các luồng đường đi bằng giá trị của nó. Việc bỏ các chu trình vẫn giữ các khả năng thông qua. Vậy hai giá trị lớn nhất bằng nhau. Ford và Fulkerson ghi nhận bài toán là của T. E. Harris, và Schrijver [@schrijver2002] liên hệ nó với nghiên cứu đường sắt của Harris và Ross ở @sec:flw-networks.
:::

::: solution exr:flw-elias-paper
Cho $F$ là một tập cung, tối tiểu theo quan hệ bao hàm, sao cho $G - F$ không có đường đi từ $s$ tới $t$. Cho $S$ là tập các đỉnh mà $s$ tới được trong $G - F$, và $T = V \setminus S$. Khi đó $t \in T$. Lấy một cung $(u, v) \in F$. Theo tính tối tiểu, $G - F + (u, v)$ có một đường đi từ $s$ tới $t$, và đường đi này dùng $(u, v)$. Phần của nó trước $(u, v)$ nằm trong $G - F$, nên $u \in S$. Nếu $v$ nằm trong $S$, phần còn lại của đường đi sẽ cho một đường đi từ $s$ tới $t$ trong $G - F$, nên $v \in T$. Ngược lại, một cung từ $S$ tới $T$ không nằm trong $F$ sẽ đưa đỉnh cuối của nó vào $S$. Vậy $F$ là tập các cung thuận của $(S, T)$. Một tập có khả năng thông qua nhỏ nhất có thể được chọn là tối tiểu khi các khả năng thông qua dương, nên hai giá trị nhỏ nhất bằng nhau.
:::

::: solution exr:flw-edmonds-karp-paper
Với mỗi lát cắt, $c_f(S, T) = c(S, T) - f(S, T) + f(T, S) = c(S, T) - |f| \ge |f^*| - |f|$, theo @lem:flw-cut-flow. Cho $\delta^*$ là khả năng thông qua thặng dư lớn nhất của một đường tăng. Các cung của $N_f$ với $c_f > \delta^*$ không chứa đường đi nào từ $s$ tới $t$. Cho $S$ là tập mà $s$ tới được dọc theo chúng. Khi đó mỗi cung của $N_f$ từ $S$ tới $T$ có $c_f \le \delta^*$, và có nhiều nhất $2m$ cung như vậy. Vậy $|f^*| - |f| \le c_f(S, T) \le 2m \delta^*$.

Mỗi lần tăng luồng làm hiệu $|f^*| - |f|$ giảm theo một hệ số ít nhất là $1 - 1/(2m)$. Sau $k$ lần tăng luồng, hiệu này nhiều nhất là $|f^*| e^{-k/(2m)}$, giá trị này nhỏ hơn 1 khi $k > 2m \ln |f^*|$. Hiệu này là một số nguyên, nên khi đó nó bằng 0. Điều này cho $O(m \log |f^*|)$ lần tăng luồng. Để tìm một đường đi có khả năng thông qua thặng dư lớn nhất, dùng một biến thể của thuật toán Dijkstra giữ nút cổ chai tốt nhất thay cho độ dài ngắn nhất. Một phép tìm kiếm nhị phân trên $\Delta$ cùng với một phép tìm kiếm dọc theo các cung có $c_f \ge \Delta$ cũng dùng được.
:::

::: solution exr:flw-history
Harris và Ross nghiên cứu mạng đường sắt từ Liên Xô tới các nước Đông Âu, trong một báo cáo năm 1955 cho Không quân Hoa Kỳ. Họ muốn tìm lượng lớn nhất mà mạng có thể chở và một lát cắt có khả năng thông qua nhỏ nhất, tập tuyến rẻ nhất cần làm gián đoạn. Bài toán vận tải hỏi cách rẻ nhất để chuyển hàng từ các nơi cung cấp tới các nơi có nhu cầu, khi biết chi phí của mỗi tuyến. Nó là một bài toán luồng có chi phí trên một mạng có một phía phát và một phía thu, và câu hỏi liệu có tồn tại một cách chuyển hàng hay không là một bài toán luồng cực đại. Schrijver truy nguồn gốc của nó tới các công trình ở Liên Xô khoảng năm 1930 và tới các công trình của L. V. Kantorovich và F. L. Hitchcock khoảng năm 1940. Ford và Fulkerson chứng minh định lý luồng cực đại lát cắt cực tiểu trong một báo cáo năm 1954, công bố năm 1956 [@ford1956], và Elias, Feinstein và Shannon chứng minh nó một cách độc lập năm 1956 [@elias1956].
:::

::: solution exr:flw-dinitz-paper
Cho $d$ là các khoảng cách lúc bắt đầu một pha và $f'$ là luồng lúc kết thúc pha. Mỗi cung $(u, v)$ của $N_{f'}$ hoặc là một cung của $N_f$, nên $d(v) \le d(u) + 1$, hoặc là cung ngược của một cung của đồ thị phân tầng, nên $d(v) = d(u) - 1$. Dọc theo mỗi đường đi của $N_{f'}$, giá trị của $d$ tăng nhiều nhất 1 trên mỗi cung. Vậy mỗi đường đi từ $s$ tới $t$ trong $N_{f'}$ có ít nhất $d(t)$ cung. Nếu nó có đúng $d(t)$ cung, mỗi cung của nó làm $d$ tăng 1, nên mỗi cung là một cung của đồ thị phân tầng. Mỗi cung có khả năng thông qua thặng dư dương, nên đường đi không có cung đầy nào, và pha đó đã không kết thúc. Vậy $d_{f'}(t) > d(t)$. Vì $1 \le d_f(t) \le n - 1$ chừng nào $t$ còn tới được, có nhiều nhất $n - 1$ pha.
:::

::: solution exr:flw-random-compute
Chúng tôi chạy thí nghiệm trên một máy chủ Linux với Go 1.26. Mỗi đỉnh có năm cung tới các đỉnh ngẫu nhiên, bỏ các khuyên. Bảng cho $m$, giá trị lớn nhất, số lần tăng luồng của `EdmondsKarp`, số pha và số đường đi của `Dinitz`, và thời gian.

| $n$ | $m$ | giá trị | số lần tăng luồng EK | thời gian EK | số pha Dinitz | số đường đi Dinitz | thời gian Dinitz |
|---|---|---|---|---|---|---|---|
| 250 | 1246 | 219 | 13 | 0.3 ms | 4 | 13 | 0.2 ms |
| 500 | 2495 | 246 | 20 | 0.8 ms | 4 | 20 | 0.5 ms |
| 1000 | 4993 | 296 | 18 | 1.9 ms | 4 | 18 | 0.9 ms |
| 2000 | 9995 | 236 | 18 | 15.1 ms | 4 | 18 | 3.5 ms |

Các số đếm này rất nhỏ so với cận $nm$, khoảng $2 \cdot 10^7$ với $n = 2000$, và số pha thấp hơn nhiều so với $n - 1$. Các mạng ngẫu nhiên loại này là dễ. Lát cắt cực tiểu của chúng nằm cạnh $s$ hoặc $t$, nơi năm cung chỉ mang khoảng 250 đơn vị, và một vài đường đi ngắn làm đầy nó. Các trường hợp khó cho các thuật toán này cần các mạng được dựng riêng cho mục đích đó.
:::

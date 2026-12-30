---
title: "Bổ đề Sperner"
source: content/C21-game-theory/03-nash-fixed-points/02-nfix-sperner.md
source_hash: "6acd7f28"
translator: agent
reviewed_by: ""
---

Bổ đề Sperner là một sự kiện về các nhãn trên một lưới trong một đơn hình. Ta chứng minh nó bằng một phép đếm các cặp và một phép quy nạp theo số chiều, và ta làm phần hình học bằng tọa độ, để một chương trình có thể đi theo từng bước.

## Lưới và các nhãn của nó

Cố định các số nguyên $n \ge 0$ và $k \ge 1$. Ta đánh số các tọa độ của $\mathbb{R}^{n + 1}$ từ $0$ đến $n$, và ta viết $\Delta_{n + 1}$ cho đơn hình của @eq:cvxs-simplex trong $\mathbb{R}^{n + 1}$. Lưới có độ mịn $k$ là
$$ V_k = \{ v \in \mathbb{Z}^{n + 1} : v_0 , \dots , v_n \ge 0 , \ v_0 + \dots + v_n = k \} . $$
Mỗi $v \in V_k$ cho điểm $v / k$ của $\Delta_{n + 1}$. Giá của $v$ là $\operatorname{supp} v = \{ i : v_i > 0 \}$.

::: definition def:nfix-sperner-labeling (Phép gán nhãn Sperner) {lean="none: không dự định nối với Lean"}
Một **phép gán nhãn Sperner** của $V_k$ là một ánh xạ $\lambda \colon V_k \to \{ 0, \dots, n \}$ với $\lambda(v) \in \operatorname{supp} v$ với mọi $v \in V_k$.
:::

Vậy đỉnh $k e_i$ có nhãn $i$, và nhãn $i$ không xuất hiện trên mặt $v_i = 0$. Một tập gồm $n + 1$ điểm của $V_k$ là đủ nhãn nếu các nhãn của nó là $0, 1, \dots, n$.

Để cắt đơn hình thành các đơn hình nhỏ, ta đổi tọa độ. Với $v \in V_k$, đặt
$$ y_j = v_0 + v_1 + \dots + v_{j - 1} \qquad (j = 1, \dots, n) . $$
Với $y_0 = 0$ và $y_{n + 1} = k$, ta lấy lại được $v_j = y_{j + 1} - y_j$ với $j = 0, \dots, n$. Vậy ánh xạ $v \mapsto y$ là một song ánh từ $V_k$ lên các điểm nguyên của miền
$$ Y_k = \{ y \in \mathbb{R}^n : 0 \le y_1 \le y_2 \le \dots \le y_n \le k \} , $$
và mặt $v_j = 0$ của lưới đi đến mặt $y_j = y_{j + 1}$ của $Y_k$. @fig:nfix-partial-sums vẽ trường hợp $n = 2$. Với $n = 0$, lưới là một điểm duy nhất $(k)$, và $Y_k$ là không gian $\mathbb{R}^0$ có một điểm.

::: figure fig:nfix-partial-sums {fig=c21-nfix-partial-sums width=0.85}
Lưới $V_3$ với $n = 2$, bên trái, và ảnh của nó qua các tổng riêng $y_1 = v_0$, $y_2 = v_0 + v_1$, bên phải. Tam giác $\Delta_3$ trở thành tam giác $0 \le y_1 \le y_2 \le 3$. Các cạnh $v_0 = 0$, $v_1 = 0$ và $v_2 = 0$ đi đến các cạnh $y_1 = 0$, $y_1 = y_2$ và $y_2 = 3$.
:::

## Các ô Kuhn

::: definition def:nfix-kuhn-cell (Ô Kuhn) {lean="none: không dự định nối với Lean"}
Cho $n \ge 1$, cho $z \in \mathbb{Z}^n$, và cho $\pi$ là một [[permutation|hoán vị]] của $\{ 1, \dots, n \}$. Đặt $y^0 = z$ và $y^j = y^{j - 1} + e_{\pi(j)}$ với $j = 1, \dots, n$. Tập $\{ y^0, \dots, y^n \}$ là chuỗi của $(z, \pi)$. Nếu mọi điểm của nó nằm trong $Y_k$, thì $n + 1$ điểm tương ứng của $V_k$ lập thành một **ô Kuhn** của $V_k$. Một mặt tối đa của một chuỗi hay của một ô là một tập con gồm $n$ điểm của nó. Với $n = 0$, ô duy nhất là điểm $(k)$.
:::

Bước từ $y^{j - 1}$ đến $y^j$ cộng $1$ vào $y_{\pi(j)}$. Trong các tọa độ $v$, bước này cộng $1$ vào $v_{\pi(j) - 1}$ và trừ $1$ khỏi $v_{\pi(j)}$. Vậy hai điểm $y^a$ và $y^b$ với $a < b$ khác nhau bởi tổng các $e_j$ trên tập $J = \{ \pi(a + 1), \dots, \pi(b) \}$ gồm các chỉ số phân biệt. Khi đó $v_i$ thay đổi một lượng $[i + 1 \in J] - [i \in J]$, trong đó $[P]$ bằng $1$ nếu $P$ đúng và bằng $0$ nếu không. Điều này cho sự kiện mà ta dùng nhiều nhất: với hai điểm $u$, $u'$ của cùng một chuỗi,
$$ | v_i(u) - v_i(u') | \le 1 \qquad (i = 0, \dots, n) . $$ {#eq:nfix-near}

Chuỗi của $(z, \pi)$ là tập các đỉnh của đơn hình $\{ z + t : 1 \ge t_{\pi(1)} \ge t_{\pi(2)} \ge \dots \ge t_{\pi(n)} \ge 0 \}$. Các đơn hình này lấp đầy không gian mà không chồng lên nhau, và các đơn hình nằm trong $Y_k$ lấp đầy $Y_k$; @exr:nfix-cube xét khối lập phương đơn vị. Ta không dùng các sự kiện này. Mọi chứng minh của ta chỉ làm việc với các điểm. @fig:nfix-kuhn-cells vẽ $36$ ô Kuhn của $V_6$ với $n = 2$.

::: figure fig:nfix-kuhn-cells {fig=c21-nfix-kuhn-cells width=0.85}
Các ô Kuhn của $V_6$ với $n = 2$, trong các tọa độ $y$, bên trái, và trong đơn hình, bên phải. Mỗi ô là một tam giác $z, z + e_1, z + e_1 + e_2$ hoặc $z, z + e_2, z + e_1 + e_2$. Trong đơn hình, mỗi bước chuyển một đơn vị từ một tọa độ của $v$ sang tọa độ có chỉ số nhỏ hơn kế đó, nên các tam giác là các tam giác nhỏ của lưới thông thường.
:::

::: lemma lem:nfix-kuhn-cells (Các ô Kuhn) {lean="none: không dự định nối với Lean"}
Cho $n \ge 1$ và $k \ge 1$.

1. Một chuỗi xác định $z$ và $\pi$.
2. Cho $F$ là một mặt tối đa của chuỗi $C$ của $(z, \pi)$. Có đúng một chuỗi khác $C'$ chứa $F$. Nếu $C$ là một ô Kuhn của $V_k$ và $C'$ không phải, thì có một $i$ với $v_i = 0$ tại mọi điểm của $F$.
3. Cho $F$ là một mặt tối đa của một ô Kuhn của $V_k$ với $v_n = 0$ tại mọi điểm của $F$. Bỏ tọa độ cuối của các điểm này. Khi đó $F$ trở thành một ô Kuhn của lưới $V_k$ có số chiều $n - 1$, mọi ô Kuhn của lưới đó đều có được theo cách này, và mỗi $F$ như vậy nằm trong đúng một ô Kuhn của $V_k$.
:::

::: proof
1. Tổng các tọa độ của $y^j$ là $z_1 + \dots + z_n + j$. Vậy các tổng này sắp thứ tự các điểm của một chuỗi, $y^0 = z$ là điểm có tổng nhỏ nhất, và $\pi(j)$ là tọa độ mà tại đó $y^j$ khác $y^{j - 1}$.

2. Các tổng tọa độ của các điểm của một chuỗi là $n + 1$ số nguyên liên tiếp $s, s + 1, \dots, s + n$, và $y^n - y^0 = (1, \dots, 1)$. Cho $F = C \setminus \{ y^j \}$, và cho $C' = F \cup \{ w \}$ là một chuỗi.

Nếu $0 < j < n$, các tổng của các điểm của $F$ là $s, \dots, s + n$ trừ $s + j$. Vậy $w$ có tổng $s + j$, và $w - y^{j - 1}$ và $y^{j + 1} - w$ là các vectơ đơn vị có tổng $e_{\pi(j)} + e_{\pi(j + 1)}$. Do đó $w = y^{j - 1} + e_{\pi(j)}$, điều này cho $C$, hoặc $w = y^{j - 1} + e_{\pi(j + 1)}$, điều này cho chuỗi của $z$ và hoán vị có $\pi(j)$ và $\pi(j + 1)$ đổi chỗ cho nhau.

Nếu $j = 0$, các điểm của $F$ có các tổng $s + 1, \dots, s + n$, nên $w$ có tổng $s$ hoặc $s + n + 1$. Trong trường hợp thứ nhất, $w$ là điểm thấp nhất của $C'$ và $w = y^n - (1, \dots, 1) = y^0$, điều này cho $C$. Trong trường hợp thứ hai, $w = y^1 + (1, \dots, 1) = y^n + e_{\pi(1)}$, điều này cho chuỗi của $y^1$ và $(\pi(2), \dots, \pi(n), \pi(1))$. Nếu $j = n$, theo cùng cách đó $w = y^n$ hoặc $w = y^{n - 1} - (1, \dots, 1) = z - e_{\pi(n)}$, với chuỗi của $z - e_{\pi(n)}$ và $(\pi(n), \pi(1), \dots, \pi(n - 1))$.

Bây giờ cho $C$ nằm trong $Y_k$ còn $C'$ thì không. Khi đó $w \notin Y_k$, nên một tọa độ $v_i(w) = y_{i + 1} - y_i$ nào đó âm, tức là không lớn hơn $-1$. Theo @eq:nfix-near cho chuỗi $C'$, mỗi $u \in F$ có $v_i(u) \le v_i(w) + 1 \le 0$, và $v_i(u) \ge 0$ vì $u \in Y_k$. Vậy $v_i = 0$ trên $F$.

3. Các điểm có $v_n = 0$ là các điểm có $y_n = k$. Cho $C$ là chuỗi của $(z, \pi)$ trong $Y_k$, và cho $\pi(j_0) = n$. Dọc theo chuỗi, $y_n$ bằng $z_n$ cho đến $y^{j_0 - 1}$ và bằng $z_n + 1$ từ $y^{j_0}$ trở đi. Vì $y_n \le k$ trên $C$, nhiều nhất $n + 1 - j_0$ điểm $y^{j_0}, \dots, y^n$ có $y_n = k$. Mặt bên $F$ có $n$ điểm như vậy, nên $j_0 = 1$, $z_n = k - 1$ và $F = \{ y^1, \dots, y^n \}$. Khi bỏ tọa độ cuối, $F$ là chuỗi của $(z_1, \dots, z_{n - 1})$ và $(\pi(2), \dots, \pi(n))$. $n - 1$ tổng riêng đầu tiên của $(v_0, \dots, v_{n - 1})$ là $y_1, \dots, y_{n - 1}$, nên $F$ là một ô Kuhn của lưới nhỏ hơn. Vậy $C$ được xác định bởi $F$: nó là chuỗi của $z = (z', k - 1)$ và $\pi = (n, \pi')$, trong đó $z'$ và $\pi'$ thuộc về $F$.

Với $n = 1$, mặt là điểm $y_1 = k$, ô là $\{ k - 1, k \}$, và các khẳng định là rõ ràng. Cho $n \ge 2$. Ngược lại, cho $(z', \pi')$ cho một ô Kuhn của lưới nhỏ hơn. Điểm trên cùng $z' + (1, \dots, 1)$ của nó nằm trong $Y_k$ có số chiều $n - 1$, nên $z'_{n - 1} \le k - 1$. Khi đó điểm $(z', k - 1)$ nằm trong $Y_k$, và các điểm khác $(y', k)$ của chuỗi của $(z', k - 1)$ và $(n, \pi')$ cũng vậy. Chuỗi này là một ô Kuhn của $V_k$ có mặt tối đa $F$. Theo phần 2, chuỗi khác duy nhất đi qua $F$ thêm điểm $y^n + e_n$, mà tọa độ $y_n = k + 1$ của nó quá lớn. Vậy $F$ nằm trong đúng một ô Kuhn của $V_k$.
:::

## Các cửa và bổ đề

Cố định một phép gán nhãn Sperner $\lambda$ của $V_k$, với $n \ge 1$. Một **ô đủ nhãn** là một ô Kuhn mà $n + 1$ điểm của nó có các nhãn $0, 1, \dots, n$. Một cửa của một ô là một mặt tối đa mà $n$ nhãn của nó là $0, 1, \dots, n - 1$.

::: lemma lem:nfix-doors (Các cửa) {lean="none: không dự định nối với Lean"}
1. Một ô đủ nhãn có đúng một cửa. Mọi ô Kuhn khác không có cửa nào hoặc có hai cửa.
2. Nếu một cửa chỉ nằm trong một ô Kuhn của $V_k$, thì $v_n = 0$ tại các điểm của nó. Hạn chế của $\lambda$ lên mặt $v_n = 0$ là một phép gán nhãn Sperner, và cửa đó là một ô đủ nhãn của lưới có số chiều $n - 1$ đối với phép gán nhãn này. Ngược lại, mỗi ô đủ nhãn của lưới đó là một cửa nằm trong đúng một ô Kuhn của $V_k$.
:::

::: proof
1. Cho ô $C$ có một cửa $F = C \setminus \{ w \}$. Nếu $\lambda(w) = n$, thì $C$ đủ nhãn. Mọi mặt tối đa khác chứa $w$, nên có nhãn $n$ và không phải là một cửa. Nếu $\lambda(w) \ne n$, thì $\lambda(w)$ là nhãn của đúng một điểm $u \in F$, các nhãn khác của $F$ xuất hiện một lần, và các cửa của $C$ là $F$ và $C \setminus \{ u \}$. Một ô đủ nhãn có một cửa, là mặt tối đa không chứa điểm có nhãn $n$.

2. Theo @lem:nfix-kuhn-cells, phần 2, có một $i$ với $v_i = 0$ trên cửa. Các nhãn của cửa nằm trong các giá, nên nhãn $i$ không xuất hiện trên cửa. Cửa có mọi nhãn $0, \dots, n - 1$, nên $i = n$. Trên mặt $v_n = 0$ ta có $\lambda(v) \in \operatorname{supp} v \subseteq \{ 0, \dots, n - 1 \}$, nên $\lambda$ là một phép gán nhãn Sperner của lưới nhỏ hơn, và cửa là đủ nhãn đối với nó. Chiều ngược lại là @lem:nfix-kuhn-cells, phần 3.
:::

::: theorem thm:nfix-sperner (Bổ đề Sperner) {lean="none: không dự định nối với Lean"}
Với mọi $n \ge 0$ và $k \ge 1$, mọi phép gán nhãn Sperner của $V_k$ có một số lẻ ô đủ nhãn.
:::

Kế hoạch của chứng minh:

- dùng quy nạp theo $n$; với $n = 0$ có một ô, với nhãn $0$;
- đếm các cặp (ô, cửa): số cặp có cùng tính chẵn lẻ với số ô đủ nhãn;
- một cửa nằm trong hai ô được đếm hai lần;
- một cửa nằm trong một ô là một ô đủ nhãn của mặt $v_n = 0$, và theo giả thiết quy nạp có một số lẻ các ô như vậy.

::: proof
Với $n = 0$, ô duy nhất là điểm $(k)$, với nhãn $0$. Cho $n \ge 1$, và cho $P$ là số các cặp $(C, F)$ gồm một ô Kuhn $C$ và một cửa $F$ của $C$. Theo @lem:nfix-doors, phần 1, một ô đủ nhãn cho một cặp và mọi ô khác cho $0$ hoặc $2$ cặp. Vậy $P$ có cùng tính chẵn lẻ với số ô đủ nhãn.

Đếm cùng các cặp đó theo cửa. Theo @lem:nfix-kuhn-cells, phần 2, mỗi cửa nằm trong một hoặc hai ô Kuhn. Một cửa nằm trong hai ô cho hai cặp. Theo @lem:nfix-doors, phần 2, các cửa nằm trong một ô đúng là các ô đủ nhãn của mặt $v_n = 0$ có số chiều $n - 1$, đối với một phép gán nhãn Sperner của lưới đó. Theo giả thiết quy nạp, có một số lẻ các ô như vậy. Vậy $P$ lẻ, và số ô đủ nhãn cũng lẻ.
:::

Chứng minh cũng cho biết các ô đủ nhãn nằm ở đâu. Nối hai ô khi chúng có chung một cửa, và nối một ô với bên ngoài khi nó có một cửa trên mặt $v_n = 0$. Mỗi ô có nhiều nhất hai cửa, nên các ô có cửa lập thành các đường đi và các chu trình. Một đường đi kết thúc tại một ô đủ nhãn hoặc tại bên ngoài. @fig:nfix-sperner-doors vẽ một đường đi như vậy cho một phép gán nhãn của $V_6$ với $n = 2$. @sec:nfix-complexity biến phép đi này thành một thuật toán.

::: figure fig:nfix-sperner-doors {fig=c21-nfix-sperner-doors width=0.7}
Một phép gán nhãn Sperner của $V_6$ với $n = 2$, với các nhãn $0$, $1$ và $2$ tại các điểm. Các cửa là các cạnh có nhãn $0$ và $1$, vẽ bằng nét đậm. Cạnh dưới $v_2 = 0$ có ba cửa. Các ô đủ nhãn được tô bóng. Phép đi có màu nhấn bắt đầu tại một cửa trên cạnh dưới, đi từ ô này sang ô khác qua các cửa, và dừng tại một ô đủ nhãn. Các đường đi khác nối một cửa trên cạnh dưới với một ô đủ nhãn, hoặc nối hai ô đủ nhãn.
:::

::: check chk:nfix-sperner
1. Với $n = 1$, lưới $V_k$ là một đường đi từ $(k, 0)$ đến $(0, k)$. Các ô Kuhn và các cửa của nó là gì?
2. Một ô Kuhn với $n = 2$ có các nhãn $0$, $0$ và $1$. Ô đó có bao nhiêu cửa?
:::

---
title: Dirac và Ore
source: content/D3-graph-theory/04-hamiltonicity/01-ham-ore.md
source_hash: "20d97bee"
translator: agent
reviewed_by: ""
---

D1 đã định nghĩa một chu trình Hamilton là một chu trình đi qua mọi đỉnh (@def:hamiltonian-cycle). Ta đặt tên cho các đồ thị có một chu trình như thế, và cho các đường đi làm cùng việc đó mà không quay về.

::: definition def:ham-hamiltonian-path (Đường đi Hamilton và đồ thị Hamilton)
Một **đường đi Hamilton** của một đồ thị $G$ là một đường đi chứa mọi đỉnh của $G$. Một **đồ thị Hamilton** là một đồ thị có một chu trình Hamilton. Một **đồ thị có đường đi Hamilton** là một đồ thị có một đường đi Hamilton.
:::

::: lean def:ham-hamiltonian-path
:::

Một đồ thị Hamilton thì có đường đi Hamilton: bỏ đi một cạnh của chu trình. Chiều ngược lại sai. Đường đi $P_n$ có đường đi Hamilton, và với $n \ge 3$ nó không có chu trình nào. Hai câu hỏi gần nhau, và một mẹo biến câu hỏi thứ hai thành câu hỏi thứ nhất. *Phép nối* $G \vee K_1$ là đồ thị $G$ thêm một đỉnh mới $y$ kề với mọi đỉnh của $G$.

::: proposition prop:ham-traceable (Đường đi từ chu trình)
Một đồ thị $G$ có ít nhất hai đỉnh có đường đi Hamilton khi và chỉ khi $G \vee K_1$ là đồ thị Hamilton.
:::

::: proof
Cho $v_1, \dots, v_n$ là một đường đi Hamilton của $G$. Khi đó $y, v_1, \dots, v_n, y$ là một chu trình Hamilton của $G \vee K_1$. Ngược lại, bỏ $y$ khỏi một chu trình Hamilton của $G \vee K_1$. Phần còn lại là một đường đi qua mọi đỉnh của $G$.
:::

::: lean prop:ham-traceable
:::

## Lập luận bắt chéo

Chứng minh định lý Dirac trong D1 có một bước làm phần việc thực sự. Một đường đi qua một số đỉnh khép lại thành một chu trình qua cùng các đỉnh đó khi hai đầu của nó có nhiều láng giềng. Ta tách riêng bước này.

::: lemma lem:ham-crossing (Bổ đề bắt chéo) {lean="none: the crossing argument on a Hamiltonian path is long; the D1 proof of Dirac's theorem has about 200 lines"}
Cho $G$ có $n \ge 3$ đỉnh, và cho $v_1, \dots, v_n$ là một đường đi Hamilton của $G$. Nếu $v_1$ và $v_n$ không kề nhau và $\deg(v_1) + \deg(v_n) \ge n$, thì $G$ là đồ thị Hamilton.
:::

::: proof
Gọi $A$ là tập các chỉ số $i$ với $v_1 v_{i+1} \in E(G)$, và gọi $B$ là tập các chỉ số $i$ với $v_i v_n \in E(G)$. Mỗi láng giềng của $v_1$ là một $v_{i+1}$ nào đó với $1 \le i \le n - 2$, vì $v_1 v_n$ không phải là một cạnh. Tương tự, mỗi láng giềng của $v_n$ là một $v_i$ nào đó với $2 \le i \le n - 1$. Vậy $A$ và $B$ là các tập con của $\{1, \dots, n - 1\}$, với
$$ \lvert A \rvert + \lvert B \rvert = \deg(v_1) + \deg(v_n) \ge n > n - 1 . $$
Vậy có một chỉ số $i$ nằm trong cả hai tập. Khi đó $v_1 v_{i+1}$ và $v_i v_n$ là các cạnh, và
$$ v_1, v_2, \dots, v_i, v_n, v_{n-1}, \dots, v_{i+1}, v_1 $$
là một chu trình Hamilton.
:::

@fig:ham-crossing cho thấy phép đếm. Các cạnh tại $v_1$ đi phía trên đường thẳng và các cạnh tại $v_n$ đi phía dưới. Hai trong số chúng bắt chéo qua cùng một khe $v_i v_{i+1}$, và chu trình bỏ khe đó.

::: figure fig:ham-crossing {fig=d3-ham-crossing width=0.8}
Bổ đề bắt chéo với $n = 9$. Đỉnh $v_1$ có các láng giềng $v_2, v_3, v_5, v_7, v_8$, nên $A = \{1, 2, 4, 6, 7\}$. Đỉnh $v_9$ có các láng giềng $v_3, v_4, v_6, v_8$, nên $B = \{3, 4, 6, 8\}$. Chỉ số $4$ nằm trong cả hai tập, và chu trình dùng $v_1 v_5$ và $v_4 v_9$ thay cho cạnh nét đứt $v_4 v_5$.
:::

## Định lý Ore

Dirac đòi hỏi bậc lớn tại mọi đỉnh. Ore nhận thấy rằng chứng minh chỉ cần bậc lớn tại hai đầu của đường đi, và hai đầu này không kề nhau [@ore1960].

::: theorem thm:ham-ore (Định lý Ore) {lean="none: rests on the crossing lemma"}
Cho $G$ có $n \ge 3$ đỉnh, và giả sử rằng $\deg(u) + \deg(v) \ge n$ với mọi hai đỉnh $u$ và $v$ không kề nhau. Khi đó $G$ là đồ thị Hamilton.
:::

::: proof
Giả sử $G$ không là đồ thị Hamilton. Thêm từng cạnh một vào $G$ chừng nào đồ thị vẫn không là đồ thị Hamilton, và gọi $H$ là đồ thị cuối cùng. Thêm cạnh không làm giảm bậc nào, nên $H$ cũng thỏa mãn điều kiện. Đồ thị đầy đủ $K_n$ là đồ thị Hamilton, nên $H \ne K_n$. Cho $u$ và $v$ là hai đỉnh không kề nhau trong $H$. Theo cách chọn $H$, đồ thị $H + uv$ có một chu trình Hamilton, và chu trình này dùng cạnh $uv$. Bỏ cạnh $uv$ khỏi nó. Kết quả là một đường đi Hamilton của $H$ từ $u$ tới $v$. Vì $\deg_H(u) + \deg_H(v) \ge n$, @lem:ham-crossing cho thấy $H$ là đồ thị Hamilton, mâu thuẫn.
:::

Định lý Dirac là hệ quả: nếu mọi bậc ít nhất là $n/2$, thì mọi cặp có tổng bậc ít nhất là $n$. Điều kiện Ore yếu hơn. Lấy $K_{n-1}$ với $n \ge 5$, và thêm một đỉnh $x$ kề với hai đỉnh của nó. Một đỉnh $w$ không kề với $x$ có bậc $n - 2$, nên $\deg(x) + \deg(w) = n$. Định lý Ore áp dụng được, còn định lý Dirac thì không, vì $\deg(x) = 2 < n/2$.

Cận $n$ không thể giảm xuống $n - 1$. Lấy hai đồ thị đầy đủ $K_{k+1}$ có chung một đỉnh $w$. Đồ thị có $n = 2k + 1$ đỉnh. Hai đỉnh không kề nhau nằm trong hai khối khác nhau và mỗi đỉnh có bậc $k$, nên tổng bậc là $2k = n - 1$. Đồ thị có một đỉnh cắt $w$, và $G - w$ có hai thành phần, nên $G$ không có chu trình Hamilton theo @prop:conn-hamilton-components. @exr:ham-ore-edges dùng định lý Ore để tìm số cạnh lớn nhất của một đồ thị không có chu trình Hamilton.

Cùng phương pháp đó cho đường đi Hamilton. Nếu $\deg(u) + \deg(v) \ge n - 1$ với mọi hai đỉnh không kề nhau, thì $G \vee K_1$ có $n + 1$ đỉnh, và các tổng bậc trong nó ít nhất là $n + 1$. Định lý Ore và @prop:ham-traceable cho thấy $G$ có đường đi Hamilton.

::: check chk:ham-ore
1. Định lý Ore có áp dụng được cho $K_{3,3}$ không? Cho $K_{3,4}$?
2. Trong chứng minh của @lem:ham-crossing, vì sao chỉ số $i = n - 1$ không thể nằm trong $A$?
3. Thêm hai đỉnh $x$ và $y$ vào $K_5$, mỗi đỉnh kề với cùng hai đỉnh $a$ và $b$ của $K_5$. Định lý Ore có áp dụng được không? Đồ thị có là đồ thị Hamilton không?
:::

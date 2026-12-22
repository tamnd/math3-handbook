---
title: "Đồ thị Moore"
source: content/D3-graph-theory/11-strongly-regular/05-srg-moore.md
source_hash: "f4b088f2"
translator: agent
reviewed_by: ""
---

[Đường kính]{.idx} của một đồ thị liên thông là khoảng cách lớn nhất giữa hai đỉnh của nó (@def:graph-distance). Một mạng có ít liên kết tại mỗi nút và các đường đi ngắn giữa mọi cặp nút là một đồ thị có bậc lớn nhất nhỏ và đường kính nhỏ. Một đồ thị như vậy có thể có bao nhiêu đỉnh?

::: theorem thm:srg-moore-bound (Cận Moore) {lean="none: the bound is short, but the case of equality with girth 5 is long"}
Cho $G$ là một đồ thị có bậc lớn nhất $k \ge 2$ và đường kính 2. Khi đó $n \le k^2 + 1$. Dấu bằng xảy ra khi và chỉ khi $G$ là $k$-chính quy và có chu vi vòng 5.
:::

::: proof
Cố định một đỉnh $v$. Mọi đỉnh khác là một đỉnh kề của $v$ hoặc một đỉnh kề của một đỉnh kề. Có nhiều nhất $k$ đỉnh kề, và mỗi đỉnh có nhiều nhất $k - 1$ đỉnh kề khác $v$. Vậy $n \le 1 + k + k(k - 1) = k^2 + 1$.

Dấu bằng xảy ra tại $v$ đúng khi $v$ và các đỉnh kề của nó có bậc $k$, không có hai đỉnh kề nào của $v$ kề nhau, và $k(k - 1)$ đỉnh ở khoảng cách 2 đôi một phân biệt. Hai điều kiện cuối nói rằng không có tam giác nào và không có chu trình độ dài 4 nào đi qua $v$. Nếu $n = k^2 + 1$, điều này đúng tại mọi $v$, nên $G$ là $k$-chính quy và không có chu trình độ dài 3 hay 4. Một chu trình ngắn nhất $C$ có độ dài nhiều nhất 5. Nếu không, lấy hai đỉnh ở khoảng cách 3 trên $C$. Giữa chúng có một đường đi độ dài nhiều nhất 2, và $C$ cùng đường đi này chứa một chu trình ngắn hơn. Vậy chu vi vòng bằng 5. Ngược lại, nếu $G$ là $k$-chính quy với chu vi vòng 5, thì dấu bằng xảy ra tại mỗi đỉnh.
:::

@fig:srg-moore-tree cho thấy phép đếm với đồ thị Petersen, với $k = 3$ và $n = 10 = 3^2 + 1$.

::: figure fig:srg-moore-tree {fig=d3-srg-moore-tree width=0.6}
Đồ thị Petersen nhìn từ đỉnh $v$. 3 đỉnh kề của nó và 6 đỉnh kề khác của các đỉnh này lấp đầy cả $1 + 3 + 6 = 10$ đỉnh, nên cận Moore xảy ra dấu bằng. Các cạnh còn lại, vẽ nét đứt, nối 6 đỉnh ở khoảng cách 2 thành một chu trình độ dài 6.
:::

::: definition def:srg-moore-graph (Đồ thị Moore)
Một đồ thị có đường kính 2 và chu vi vòng 5 là một **đồ thị Moore**.
:::

::: lean def:srg-moore-graph
:::

::: theorem thm:srg-moore-srg (Đồ thị Moore là chính quy mạnh) {lean="none: Mathlib has no Moore graphs; the proof is long"}
Một đồ thị Moore là $k$-chính quy với một $k \ge 2$ nào đó. Nó có $k^2 + 1$ đỉnh và là chính quy mạnh với các tham số $(k^2 + 1, k, 0, 1)$.
:::

::: proof
Cho $G$ là một đồ thị Moore. Hai đỉnh không kề nhau có một đỉnh kề chung, vì đường kính bằng 2, và có nhiều nhất một, vì không có chu trình độ dài 4. Hai đỉnh kề nhau không có đỉnh kề chung nào, vì không có tam giác.

Cho $u$ và $v$ không kề nhau, với đỉnh kề chung $w$. Mỗi $x \in N(u)$ khác $w$ không kề với $v$, nên $x$ và $v$ có một đỉnh kề chung $\phi(x)$ trong $N(v)$. Khi đó $\phi(x) \ne w$, vì nếu không $u, x, w$ sẽ tạo thành một tam giác. Nếu $\phi(x) = \phi(x')$ với $x \ne x'$, thì $u, x, \phi(x), x'$ tạo thành một chu trình độ dài 4. Vậy $\phi$ là một đơn ánh từ $N(u) \setminus \{w\}$ vào $N(v) \setminus \{w\}$, và $\deg u \le \deg v$. Theo tính đối xứng, các bậc bằng nhau.

Vậy bậc không đổi dọc theo mỗi cạnh của phần bù $\bar G$. Giả sử $\bar G$ không liên thông, với một thành phần $X$ và phần còn lại $Y$. Trong $G$ mọi đỉnh của $X$ kề với mọi đỉnh của $Y$. Hai đỉnh ở mỗi phía sẽ cho một chu trình độ dài 4, nên một phía chỉ có một đỉnh $w$. Phía kia không có cạnh nào, vì một cạnh sẽ tạo thành một tam giác với $w$. Khi đó $G$ là một hình sao và không có chu trình nào, điều này sai. Vậy $\bar G$ liên thông, và $G$ là $k$-chính quy. Chu vi vòng bằng 5, nên $k \ge 2$, và @thm:srg-moore-bound cho $n = k^2 + 1$.
:::

Chu trình $C_5$ là đồ thị Moore với $k = 2$, và đồ thị Petersen là một đồ thị Moore với $k = 3$. Các trị riêng quyết định những bậc nào khác là có thể.

::: theorem thm:srg-hoffman-singleton (Định lý Hoffman-Singleton) {lean="none: rests on the eigenvalues and multiplicities of strongly regular graphs"}
Một đồ thị Moore có bậc $k \in \{2, 3, 7, 57\}$.
:::

::: proof
Theo @thm:srg-moore-srg đồ thị có các tham số $(k^2 + 1, k, 0, 1)$. Vậy $a - c = -1$ và $\Delta = 1 + 4(k - 1) = 4k - 3$. Theo @eq:srg-multiplicities, $(f - g)\sqrt\Delta = k^2 - 2k$.

Nếu $f = g$, thì $k^2 = 2k$ và $k = 2$. Nếu $f \ne g$, thì theo @thm:srg-integrality $\Delta = d^2$ với một số nguyên $d$, và $k = (d^2 + 3)/4$. Khi đó
$$ k^2 - 2k = \frac{(d^2 + 3)(d^2 - 5)}{16} , \qquad \text{nên} \qquad 16(f - g)d = d^4 - 2d^2 - 15 . $$
Vế trái và $d^4 - 2d^2$ là bội của $d$, nên $d$ chia hết 15. Do đó $d \in \{1, 3, 5, 15\}$ và $k \in \{1, 3, 7, 57\}$. Giá trị $k = 1$ bị loại, vì $k \ge 2$.
:::

Với $k = 3$ chứng minh của @thm:srg-moore-bound làm được nhiều hơn. Nó dựng ra đồ thị.

::: corollary cor:srg-petersen-unique (Đồ thị Petersen là duy nhất) {lean="none: needs an isomorphism to the Petersen graph; the proof is long"}
Mọi đồ thị Moore bậc 3 đều đẳng cấu với đồ thị Petersen.
:::

::: proof
Cố định một đỉnh $v$ với các đỉnh kề $x_1, x_2, x_3$. Mỗi $x_i$ có thêm hai đỉnh kề, và sáu đỉnh này đôi một phân biệt và lấp đầy phần còn lại của đồ thị. Mỗi đỉnh trong sáu đỉnh có bậc 3, và chỉ có một cạnh đi lên đỉnh cha $x_i$ của nó. Nó không có cạnh nào tới một $x_j$ khác, vì cạnh đó sẽ tạo ra một chu trình độ dài 4 qua $v$. Vậy sáu đỉnh này sinh ra một đồ thị 2-chính quy. Đồ thị này không có tam giác, nên nó là một chu trình độ dài 6. Hai đỉnh con của cùng một $x_i$ không kề nhau trên chu trình đó, vì như vậy sẽ tạo ra một tam giác. Chúng không ở khoảng cách 2 trên chu trình, vì như vậy sẽ tạo ra một chu trình độ dài 4. Vậy chúng đối diện nhau trên chu trình độ dài 6. Điều này xác định đồ thị, chỉ sai khác tên các đỉnh, và đồ thị Petersen là một đồ thị Moore bậc 3.
:::

Với $k = 7$ có đúng một đồ thị Moore [@hoffmansingleton1960]. Đó là **đồ thị Hoffman-Singleton**, có 50 đỉnh. Lấy năm ngũ giác $P_0, \dots, P_4$ và năm ngôi sao năm cánh $Q_0, \dots, Q_4$, mỗi hình trên các đỉnh $0, \dots, 4$. Trong $P_h$ đỉnh $j$ kề với $j \pm 1$, và trong $Q_i$ kề với $j \pm 2$. Nối đỉnh $j$ của $P_h$ với đỉnh $hi + j$ của $Q_i$, modulo 5 (@fig:srg-hoffman-singleton). Mỗi đỉnh có 2 đỉnh kề trong ngũ giác hay ngôi sao năm cánh của chính nó và 5 đỉnh kề ở hàng kia, nên bậc bằng 7. Các phép thử trong `examples/D3/srg` kiểm tra rằng đồ thị này có các tham số $(50, 7, 0, 1)$, chu vi vòng 5 và phổ trong bảng ở @sec:srg-eigenvalues.

::: figure fig:srg-hoffman-singleton {fig=d3-srg-hoffman-singleton width=0.95}
Đồ thị Hoffman-Singleton. Hàng trên có các ngũ giác $P_0, \dots, P_4$, và hàng dưới có các ngôi sao năm cánh $Q_0, \dots, Q_4$. Đỉnh $j$ của $P_h$ kề với đỉnh $hi + j$ của $Q_i$. Chỉ có 5 cạnh từ đỉnh 0 của $P_1$ tới đỉnh $i$ của $Q_i$ được vẽ, trong tổng số 125 cạnh.
:::

::: check chk:srg-moore
1. Tìm các bội $f$ và $g$ với một đồ thị Moore bậc 57, và số đỉnh của nó.
2. Vì sao chứng minh của @thm:srg-hoffman-singleton không cho phép $k = 4$?
3. Trong đồ thị Hoffman-Singleton, tìm đỉnh kề chung của đỉnh 0 của $P_0$ và đỉnh 0 của $P_1$.
:::

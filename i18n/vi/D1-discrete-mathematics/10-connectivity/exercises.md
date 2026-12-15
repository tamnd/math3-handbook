---
title: Bài tập
source: content/D1-discrete-mathematics/10-connectivity/exercises.md
source_hash: "5ff6f728"
translator: agent
reviewed_by: ""
---

::: exercise exr:conn-find-paths {level=1}
Hãy dùng đồ thị trong @fig:walk-trail-path.

1. Hãy liệt kê mọi đường đi từ 1 tới 4.
2. Hãy liệt kê mọi chu trình, mỗi chu trình một lần.
3. Hãy tìm $d(1, 4)$ và đường kính của đồ thị.
:::

::: exercise exr:conn-components-count {level=1}
Đồ thị $G$ có các đỉnh $2, 3, \dots, 15$, và hai đỉnh $u$ và $v$ kề nhau khi chúng có một ước chung lớn hơn 1. Hãy tìm các thành phần liên thông của $G$. Bạn sẽ thêm những cạnh nào để $G$ trở thành liên thông với số cạnh mới ít nhất có thể?
:::

::: exercise exr:conn-distances {level=1}
Hãy chạy tìm kiếm theo chiều rộng trên đồ thị siêu lập phương $Q_3$, xuất phát tại từ $000$. Có bao nhiêu đỉnh ở mỗi khoảng cách? Có bao nhiêu từ của $Q_d$ ở khoảng cách $k$ tới $00 \cdots 0$?
:::

::: exercise exr:conn-euler-given {level=1}
Đồ thị nào dưới đây có chu trình Euler, đồ thị nào có đường đi Euler không khép kín, và đồ thị nào không có cả hai? Các đồ thị đó là $K_6$, $K_{2,5}$, đồ thị Petersen, đồ thị bát diện (6 đỉnh, mỗi đỉnh kề với mọi đỉnh khác trừ một đỉnh) và đồ thị bánh xe $W_5$. Đồ thị bánh xe là chu trình $C_5$ cùng với một đỉnh nữa kề với cả năm đỉnh của chu trình.
:::

::: exercise exr:conn-min-degree-path {level=2}
Cho $G$ là một đồ thị với $\delta(G) \ge k \ge 1$.

1. Chứng minh rằng $G$ có một đường đi độ dài $k$. (Gợi ý: xét đỉnh cuối của một đường đi dài nhất.)
2. Chứng minh rằng với $k \ge 2$, đồ thị $G$ có một chu trình độ dài ít nhất $k + 1$.
3. Chứng minh rằng cả hai cận đều là tốt nhất có thể.
:::

::: exercise exr:conn-dominoes {level=2}
Một bộ domino có một quân cho mỗi cặp $\{a, b\}$ gồm các số từ $0$ đến $6$, cho phép $a = b$, nên có 28 quân. Trong một vòng domino, hai quân đứng cạnh nhau chạm nhau ở hai số bằng nhau.

1. Hãy mô hình hóa bộ domino bằng một đa đồ thị có khuyên trên các đỉnh $0, \dots, 6$, và chứng minh rằng cả 28 quân xếp được thành một vòng.
2. Với bộ domino gồm các số từ $0$ đến $5$, có 21 quân, hãy chứng minh rằng không có vòng nào và cũng không có hàng nào dùng hết mọi quân.
3. Số hàng ít nhất mà gộp lại dùng hết 21 quân là bao nhiêu?
:::

::: exercise exr:conn-two-regular {level=2}
Chứng minh rằng mọi đồ thị 2-chính quy là hợp của các chu trình đôi một không có đỉnh chung. (Gợi ý: chứng minh rằng mỗi thành phần liên thông là một chu trình.)
:::

::: exercise exr:conn-bridge-even {level=2}
Cho $G$ là một đồ thị trong đó mọi đỉnh đều có bậc chẵn. Chứng minh rằng $G$ không có cầu. (Gợi ý: nếu $uv$ là một cầu, hãy xét thành phần liên thông chứa $u$ trong $G - uv$ và đếm các đỉnh bậc lẻ của nó.)
:::

::: exercise exr:conn-gray-code {level=2}
Một [mã Gray]{.idx} cấp $d$ là một danh sách gồm tất cả $2^d$ từ nhị phân độ dài $d$, trong đó hai từ đứng cạnh nhau bất kỳ, và cả từ cuối với từ đầu, khác nhau ở đúng một vị trí.

1. Chứng minh rằng với $d \ge 2$, một mã Gray cấp $d$ là một chu trình Hamilton của $Q_d$.
2. Từ một mã Gray $w_1, \dots, w_{2^d}$ cấp $d$, hãy dựng một mã Gray cấp $d + 1$: viết $0 w_1, \dots, 0 w_{2^d}$ rồi viết $1 w_{2^d}, \dots, 1 w_1$. Hãy chứng minh rằng cách dựng này đúng, và viết mã cấp 3.
:::

::: exercise exr:conn-bfs-maze {level=2 compute=true}
Dưới đây là một mê cung. Mỗi ô `#` là một bức tường, các ô còn lại là ô trống; bạn đi giữa hai ô trống có chung một cạnh.

```text
###########
#S..#.....#
#.#.#.###.#
#.#...#...#
#.#####.###
#...#...#.#
###.#.###.#
#...#.....#
#.#######.#
#........E#
###########
```

1. Hãy dựng đồ thị bằng `Maze` từ `examples/D1/bfs`, và dùng `Path` để tìm độ dài của một lối đi ngắn nhất từ `S` tới `E`.
2. Có bao nhiêu ô trống, và bạn có thể tới được bao nhiêu ô trong số đó từ `S`? Ô trống nào xa `S` nhất?
3. Hãy dùng `Search` từ `examples/D1/dfs` và đi theo các đỉnh cha từ `E` ngược về `S`. Đường đi này dài bao nhiêu? Vì sao nó dài hơn?
:::

::: exercise exr:conn-dirac-sharp {level=3}
Chứng minh rằng cận của @thm:dirac là chặt với mọi $n \ge 3$: hãy đưa ra một đồ thị có $n$ đỉnh và $\delta = \lceil n/2 \rceil - 1$ mà không phải là đồ thị Hamilton. (Gợi ý: với $n$ lẻ, dùng hai đồ thị đầy đủ có một đỉnh chung; với $n$ chẵn, dùng @prop:conn-hamilton-components.)
:::

::: exercise exr:conn-petersen-hamilton {level=3}
Hãy vẽ đồ thị Petersen như trong Chương 9, với chu trình ngoài $u_0, \dots, u_4$, các đỉnh trong $v_0, \dots, v_4$, trong đó $v_i$ kề với $v_{i+2}$ (chỉ số lấy theo mod 5), và các nan hoa $u_i v_i$. Giả sử $C$ là một chu trình Hamilton.

1. Chứng minh rằng $C$ dùng một số chẵn nan hoa, tức là 2 hoặc 4 nan hoa.
2. Giả sử $C$ dùng hai nan hoa. Chứng minh rằng $C$ chứa một đường đi qua cả năm đỉnh ngoài, với hai đầu mút kề nhau trên chu trình ngoài, và điều tương tự cũng đúng với các đỉnh trong. Từ đó suy ra một mâu thuẫn.
3. Giả sử $C$ dùng mọi nan hoa trừ $u_0 v_0$. Chứng minh rằng $C$ phải chứa các cạnh $u_4 u_0$, $u_0 u_1$, $v_1 v_4$ và các nan hoa tại $u_1$ và $u_4$, rồi suy ra một mâu thuẫn.
:::

::: exercise exr:conn-max-cut {level=3}
Chứng minh rằng mọi đồ thị có $m$ cạnh đều có một đồ thị con hai phía với ít nhất $m/2$ cạnh. (Gợi ý: chia các đỉnh thành hai phía. Chừng nào còn một đỉnh có nhiều đỉnh kề ở phía của nó hơn ở phía kia, hãy chuyển đỉnh đó sang phía kia. Chứng minh rằng quá trình này dừng, và xét từng đỉnh lúc kết thúc.)
:::

::: exercise exr:conn-hierholzer-compute {level=3 compute=true}
Hãy dùng `Circuit` và `Trail` từ `examples/D1/euler`.

1. Hãy tìm một chu trình Euler của $K_7$, tức là một danh sách gồm 22 đỉnh. Hãy kiểm tra bằng một chương trình rằng mỗi cặp trong 21 cặp đỉnh xuất hiện đúng một lần dưới dạng hai phần tử đứng cạnh nhau trong danh sách.
2. Hãy tìm một vòng gồm cả 28 quân domino của @exr:conn-dominoes.
3. Hãy kiểm tra bằng `Trail` rằng đa đồ thị của Königsberg không có đường đi Euler, và một cây cầu mới giữa hai trong ba vùng đất $B$, $C$ và $D$ làm cho nó có đường đi Euler.
:::

::: exercise exr:conn-ore-closure {level=4}
Cho $G$ là một đồ thị có $n \ge 3$ đỉnh.

1. Chứng minh định lý Ore [@ore1960]: nếu $\deg u + \deg v \ge n$ với mọi hai đỉnh $u$ và $v$ không kề nhau, thì $G$ là đồ thị Hamilton. (Gợi ý: lấy một phản ví dụ có nhiều cạnh nhất có thể, sao cho $G + uv$ là đồ thị Hamilton với mọi cạnh mới $uv$, và lặp lại bước của @fig:dirac-rotation.)
2. Bondy và Chvátal [@bondy1976] làm mạnh kết quả này. Hãy chứng minh: nếu $u$ và $v$ không kề nhau, $\deg u + \deg v \ge n$ và $G + uv$ là đồ thị Hamilton, thì $G$ là đồ thị Hamilton.
3. Bao đóng của $G$ nhận được từ $G$ bằng cách thêm các cạnh $uv$ với $\deg u + \deg v \ge n$, trong đó bậc được tính trong đồ thị hiện tại, chừng nào còn một cạnh như thế. Chứng minh rằng $G$ là đồ thị Hamilton nếu bao đóng của nó là đồ thị đầy đủ.
4. Hãy đưa ra một đồ thị mà định lý ở phần 3 áp dụng được nhưng định lý Ore thì không.
:::

---
title: Bài tập
source: content/D3-graph-theory/02-general-matchings/exercises.md
source_hash: "a0dec2ea"
translator: agent
reviewed_by: ""
---

::: exercise exr:gmat-tutte-small {level=1 compute=true}
Tìm $\nu$, độ thiếu hụt và một rào chắn của mỗi đồ thị, và kiểm tra các câu trả lời bằng `Max`, `GallaiEdmonds` và `Odd` của `examples/D3/blossom`.

1. Hình sao $K_{1,4}$.
2. Đường đi $P_7$ có 7 đỉnh.
3. Hai tam giác nối với nhau bằng một cạnh.
4. Đồ thị của @fig:gmat-opening.
5. Đồ thị hai phía đầy đủ $K_{2,5}$.
:::

::: exercise exr:gmat-find-barrier {level=1}
Cây $T$ là đường đi $a\,b\,c\,d\,e$ với một lá thêm $f$ tại $b$ và một lá thêm $g$ tại $d$. Tìm $\nu(T)$ và một rào chắn của $T$. Sau đó chứng minh rằng $\emptyset$, $\{a_1\}$ và $\{a_1, a_2\}$ đều là rào chắn của đồ thị trong @fig:gmat-gallai-edmonds.
:::

::: exercise exr:gmat-ge-path-star {level=1}
Tìm các tập $D$, $A$ và $C$ của đường đi $P_n$ với $n$ chẵn và với $n$ lẻ, và của hình sao $K_{1,k}$ với $k \ge 2$.
:::

::: exercise exr:gmat-tree-unique {level=2}
Chứng minh rằng một cây có nhiều nhất một cặp ghép hoàn hảo.
:::

::: exercise exr:gmat-petersen-minus {level=2}
Cho $P$ là đồ thị Petersen. Chứng minh rằng $P - v$ có một cặp ghép 4 cạnh với mỗi đỉnh $v$, và rằng $P - u - v$ có cặp ghép hoàn hảo với hai đỉnh $u$ và $v$ bất kỳ.
:::

::: exercise exr:gmat-edge-through {level=2}
Cho $G$ là đồ thị 3-chính quy không có cầu, và cho $xy$ là một cạnh của $G$. Chứng minh rằng có một cặp ghép hoàn hảo của $G$ chứa $xy$. Áp dụng @thm:gmat-tutte cho $G - x - y$, và làm theo chứng minh của @cor:gmat-petersen-again.
:::

::: exercise exr:gmat-blossom-run {level=2}
Chạy @alg:gmat-blossom bằng tay trên đồ thị có các đỉnh $1, \dots, 9$ và các cạnh $12$, $23$, $34$, $37$, $45$, $56$, $67$, $48$ và $89$. Bắt đầu từ cặp ghép $\{45, 67, 89\}$. Giữ hàng đợi theo kiểu vào trước, ra trước, và cho mỗi đỉnh quét các đỉnh kề của nó theo thứ tự tăng dần. Ghi lại mỗi đỉnh lẻ mới, mỗi phép co và mỗi phép tăng. Cuối cùng, cho rào chắn $A$ và kiểm tra @eq:gmat-tutte-berge với nó.
:::

::: exercise exr:gmat-cube-gallai {level=2}
Tìm $\alpha$, $\beta$, $\nu$ và $\beta'$ cho khối lập phương $Q_3$ và cho đồ thị Petersen, và kiểm tra @thm:gmat-gallai-identities.
:::

::: exercise exr:gmat-factor-critical-condition {level=2}
Chứng minh rằng một đồ thị $G$ là tới hạn nhân tử khi và chỉ khi $\operatorname{odd}(G - S) \le \lvert S \rvert - 1$ với mọi tập đỉnh khác rỗng $S$.
:::

::: exercise exr:gmat-tutte-berge-from-tutte {level=3}
Hoàn thành chứng minh của @thm:gmat-tutte-berge. Đặt $d = \operatorname{def}(G)$, và cho $G'$ là $G$ với $d$ đỉnh mới, mỗi đỉnh kề với mọi đỉnh khác. Chứng minh rằng $G'$ thỏa điều kiện của @thm:gmat-tutte.
:::

::: exercise exr:gmat-factor-critical-ears {level=3}
Cho $H$ tới hạn nhân tử, và cho $P$ là một tai hoặc một tai đóng của $H$ có số cạnh lẻ. Chứng minh rằng $H \cup P$ là tới hạn nhân tử. Điều này hoàn thành chứng minh của @thm:gmat-factor-critical-ears.
:::

::: exercise exr:gmat-stability {level=3}
Chứng minh @lem:gmat-stability. Với $D(G - a) \subseteq D(G)$, lấy $v \in D(G - a)$, một cặp ghép cực đại $M'$ của $G - a$ bỏ sót $v$, một đỉnh $b \in D(G)$ kề với $a$, và một cặp ghép cực đại $N$ của $G$ bỏ sót $b$. Khảo sát thành phần liên thông của $M' \mathbin{\triangle} N$ chứa $b$.
:::

::: exercise exr:gmat-dulmage-mendelsohn {level=3}
Cho $G$ là đồ thị hai phía với hai phía $X$ và $Y$, và với các tập $D$, $A$ và $C$.

1. Chứng minh rằng $D$ là một tập độc lập.
2. Chứng minh rằng $A \cup (C \cap X)$ là một phủ đỉnh có $\nu(G)$ đỉnh. Suy ra định lý Kőnig (@thm:konig).
:::

::: exercise exr:gmat-nested-blossoms {level=3}
Chứng minh rằng các đỉnh mà @alg:gmat-blossom co thành một đỉnh cảm sinh một đồ thị con tới hạn nhân tử của $G$, kể cả khi bông hoa chứa các bông hoa khác [@edmonds1965]. So sánh với phần 1 của @thm:gmat-gallai-edmonds.
:::

::: exercise exr:gmat-tutte-matrix {level=4}
Cho $G$ có các đỉnh $1, \dots, n$. Ma trận Tutte $T$ của nó có $T_{ij} = x_{ij}$ và $T_{ji} = -x_{ij}$ với mỗi cạnh $ij$ có $i < j$, với một biến mới $x_{ij}$ cho mỗi cạnh, và $T_{ij} = 0$ trong các trường hợp còn lại. Chứng minh rằng $\det T$ không phải là đa thức không khi và chỉ khi $G$ có cặp ghép hoàn hảo [@tutte1947]. Ghép mỗi hoán vị có một chu trình lẻ với hoán vị chạy ngược một chu trình lẻ.
:::

::: exercise exr:gmat-anderson {level=4}
Chứng minh @thm:gmat-tutte từ định lý Hall, như Anderson đã làm [@anderson1971]. Cho $G$ thỏa điều kiện Tutte, và cho $S$ là một tập lớn nhất với $\operatorname{odd}(G - S) = \lvert S \rvert$. Chứng minh rằng $G - S$ không có thành phần chẵn nào, rằng mỗi thành phần lẻ là tới hạn nhân tử, và rằng điều kiện Hall đúng giữa $S$ và các thành phần lẻ.
:::

::: exercise exr:gmat-blocks {level=4}
Chứng minh rằng một đồ thị là tới hạn nhân tử khi và chỉ khi nó liên thông và mỗi khối của nó là tới hạn nhân tử [@lovasz1986].
:::

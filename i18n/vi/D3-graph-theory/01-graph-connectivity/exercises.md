---
title: Bài tập
source: content/D3-graph-theory/01-graph-connectivity/exercises.md
source_hash: "a359453e"
translator: agent
reviewed_by: ""
---

::: exercise exr:kcon-small-values {level=1 compute=true}
Tìm $\kappa$, $\kappa'$ và $\delta$ của mỗi đồ thị, và kiểm tra đáp án của bạn bằng `Kappa` và `EdgeKappa` của `examples/D3/flow`.

1. $K_{2,4}$.
2. Khối lập phương $Q_3$.
3. Bánh xe $W_5$.
4. Mạng ở @fig:kcon-opening.
5. Đồ thị ở @fig:kcon-fan.
:::

::: exercise exr:kcon-blocks-example {level=1}
Đồ thị $G$ có các đỉnh $1, \dots, 10$ và các cạnh $12$, $13$, $23$, $34$, $45$, $46$, $56$, $67$, $78$, $79$, $89$ và $5\,10$. Tìm các đỉnh cắt, các cầu và các khối của nó, và vẽ cây khối - đỉnh cắt của nó. Những khối nào là khối lá?
:::

::: exercise exr:kcon-cube-ears {level=1}
Viết ra một phân tích tai của khối lập phương $Q_3$. Nó có bao nhiêu đường đi? Bạn có thể chọn một phân tích trong đó mọi tai sau $P_0$ có độ dài 1 hoặc 3 không?
:::

::: exercise exr:kcon-cube {level=2}
Chứng minh rằng $\kappa(Q_d) = d$ với mọi $d \ge 1$. Dùng sự kiện $Q_d$ là hai bản sao của $Q_{d-1}$ được nối bởi một cặp ghép hoàn hảo.
:::

::: exercise exr:kcon-leaf-block {level=2}
Cho $G$ liên thông với $\delta(G) \ge 2$, và giả sử $G$ có một đỉnh cắt. Chứng minh rằng mọi khối lá của $G$ là 2-liên thông, nên $G$ có ít nhất hai khối 2-liên thông. Cho một ví dụ trong đó một khối khác là một cầu.
:::

::: exercise exr:kcon-line-graph {level=2}
[Đồ thị đường]{.idx} $L(H)$ của một đồ thị $H$ có các cạnh của $H$ làm đỉnh, hai đỉnh kề nhau khi các cạnh tương ứng có chung một đầu. Suy ra @thm:kcon-menger-edge từ phần thứ hai của @thm:kcon-menger. Thêm vào $G$ một đỉnh mới $x'$ kề với $x$ và một đỉnh mới $y'$ kề với $y$, rồi áp dụng định lý Menger trong $L(G')$ cho các đỉnh $x'x$ và $yy'$.
:::

::: exercise exr:kcon-diameter-two {level=2}
Chứng minh rằng một đồ thị $G$ trong đó mọi hai đỉnh có khoảng cách nhiều nhất 2 thì có $\kappa'(G) = \delta(G)$. Lấy một lát cắt cạnh nhỏ nhất $[X, \overline{X}]$ có ít hơn $\delta(G)$ cạnh, chứng minh rằng $\lvert X \rvert > \delta(G)$, và tìm hai đỉnh có khoảng cách ít nhất 3.
:::

::: exercise exr:kcon-dirac-sharp {level=2}
Cho $k \ge 2$. Chứng minh rằng $K_{k, k+1}$ là $k$-liên thông, nhưng không chu trình nào đi qua cả $k + 1$ đỉnh của phía lớn hơn. Vậy không thể thay $k$ bằng $k + 1$ trong @prop:kcon-dirac-cycle.
:::

::: exercise exr:kcon-block-tree {level=3}
Hoàn thành chứng minh của @thm:kcon-block-tree: chứng minh rằng đồ thị khối - đỉnh cắt không có chu trình. Giả sử nó có chu trình $B_1\,c_1\,B_2\,c_2 \dots B_r\,c_r\,B_1$, và chứng minh rằng $B_1 \cup \dots \cup B_r$ liên thông và không có đỉnh cắt.
:::

::: exercise exr:kcon-closed-ears {level=3}
Chứng minh @thm:kcon-closed-ears. Với một chiều, chứng minh rằng thêm một tai hay một tai đóng vào một đồ thị không có cầu cho một đồ thị không có cầu. Với chiều kia, làm theo chứng minh (1) suy ra (3) trong @thm:kcon-whitney-two-connected.
:::

::: exercise exr:kcon-robbins {level=3}
Một [phép định hướng]{.idx} của một đồ thị $G$ gán cho mỗi cạnh $uv$ một trong hai hướng $uv$ và $vu$. Nó là [liên thông mạnh]{.idx} khi đồ thị có hướng thu được có một đường đi có hướng từ mỗi đỉnh đến mọi đỉnh khác. Chứng minh định lý Robbins [@robbins1939]: một đồ thị liên thông có một phép định hướng liên thông mạnh khi và chỉ khi nó không có cầu. Dùng @thm:kcon-closed-ears.
:::

::: exercise exr:kcon-halin-two {level=3}
Một đồ thị 2-liên thông $G$ là [2-liên thông tối tiểu]{.idx} khi $G - e$ không 2-liên thông với mọi cạnh $e$. Chứng minh rằng một đồ thị 2-liên thông tối tiểu có một đỉnh bậc 2. Hãy xét tai cuối cùng của một phân tích tai.
:::

::: exercise exr:kcon-edge-mader {level=3}
Cho $k \ge 1$. Chứng minh rằng mọi đồ thị có $n \ge 2$ đỉnh và nhiều hơn $(k - 1)(n - 1)$ cạnh đều có một đồ thị con $k$-liên thông cạnh. Lấy một đồ thị con $H$ với $m_H > (k - 1)(n_H - 1)$ và có ít đỉnh nhất có thể. Suy ra rằng bậc trung bình ít nhất $2k - 2$ buộc phải có một đồ thị con $k$-liên thông cạnh khi $k \ge 2$, và so sánh với @thm:kcon-mader.
:::

::: exercise exr:kcon-whitney-sharp {level=3}
Chứng minh rằng @thm:kcon-whitney-inequality là tốt nhất có thể: với mọi số nguyên $1 \le a \le b \le c$ có một đồ thị với $\kappa = a$, $\kappa' = b$ và $\delta = c$. Bắt đầu từ hai bản sao rời nhau của $K_{c+1}$ và thêm $b$ cạnh giữa chúng.
:::

::: exercise exr:kcon-fewer-pairs {level=3}
Cho $v_1, \dots, v_n$ là các đỉnh của một đồ thị $G$ không đầy đủ, với $\kappa(G) = k$. Chứng minh rằng $\kappa(G)$ là số cục bộ nhỏ nhất $\kappa(v_i, v_j)$ trên các cặp với $i \le k + 1$, $j > i$ và $v_iv_j$ không phải là một cạnh. Biến điều này thành một thay đổi của `Kappa` không cần biết trước $k$ và chạy `Local` ít lần hơn.
:::

::: exercise exr:kcon-konig-menger {level=3}
Suy ra định lý König (@thm:konig) từ phần thứ nhất của @thm:kcon-menger, và định lý Hall (@thm:hall) từ định lý König.
:::

::: exercise exr:kcon-goring-directed {level=4}
Chứng minh của Göring [@goring2000] dùng được cho đồ thị vô hướng. Hãy giải thích bước nào sai khi $G$ là một đồ thị có hướng, $e$ là một cung và các đường đi $A$-$B$ là có hướng. Sau đó chứng minh dạng có hướng của phần thứ nhất của @thm:kcon-menger từ @thm:kcon-menger-directed, bằng cách tách mỗi đỉnh thành một cung.
:::

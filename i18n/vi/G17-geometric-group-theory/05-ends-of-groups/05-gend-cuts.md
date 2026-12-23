---
title: "Lát cắt"
source: content/G17-geometric-group-theory/05-ends-of-groups/05-gend-cuts.md
source_hash: "32d02eea"
translator: agent
reviewed_by: ""
---

Một nhóm có nhiều hơn một đầu có một đồ thị Cayley với một chỗ mỏng. Ta tìm những chỗ mỏng nhất. Với một tập $A \subseteq V$, đặt $A^* = V \setminus A$, và gọi $\partial A$ là tập các cạnh có một đầu mút trong $A$ và đầu mút kia trong $A^*$. Vậy $\partial A^* = \partial A$. Với $V = G$, đây là ký hiệu của @thm:gend-two.

::: definition def:gend-cut (Lát cắt)
Một *lát cắt* của một đồ thị $X$ là một tập $A \subseteq V$ sao cho $A$ và $A^*$ vô hạn và $\partial A$ hữu hạn.
:::

Các tập $A$ và $A^*$ là các *phía* của lát cắt. Trong hầu hết các hình, ta vẽ một lát cắt bằng một đường cắt ngang các cạnh của $\partial A$.

::: proposition prop:gend-cuts-ends (Lát cắt và đầu)
Một đồ thị hữu hạn địa phương $X$ có một lát cắt khi và chỉ khi nó có ít nhất hai đầu.
:::

::: proof
Nếu $X \setminus K$ có hai thành phần liên thông vô hạn với một tập hữu hạn $K$, thì mỗi thành phần đó là một lát cắt, vì các cạnh biên của nó kết thúc trong $K$. Ngược lại, cho $A$ là một lát cắt, và cho $K$ là tập hữu hạn gồm các đầu mút của các cạnh của $\partial A$. Mỗi thành phần của $X \setminus K$ nằm trong $A$ hoặc trong $A^*$. Chỉ có hữu hạn thành phần, nên ở mỗi phía có một thành phần vô hạn.
:::

::: definition def:gend-narrow (Lát cắt hẹp)
Cho $X$ là một đồ thị có một lát cắt, và gọi $k$ là số cạnh nhỏ nhất trong $\partial A$ khi $A$ chạy qua mọi lát cắt của $X$. Một **lát cắt hẹp** là một lát cắt $A$ với $|\partial A| = k$.
:::

Nếu $A$ hẹp thì $A^*$ cũng hẹp, và $gA$ cũng hẹp với mỗi tự đẳng cấu $g$ của $X$. Số $k$ phụ thuộc vào đồ thị chứ không chỉ vào nhóm. @fig:gend-narrow cho thấy một lát cắt hẹp và một lát cắt rộng hơn.

::: figure fig:gend-narrow {fig=g17-gend-narrow width=0.9}
Đồ thị Cayley của $\mathbb{Z}$ với các phần tử sinh $1$ và $2$. Các đỉnh tô đặc tạo thành $A$, và các cạnh đậm tạo thành $\partial A$. Lát cắt hẹp có ba cạnh. Lát cắt rộng tách cùng hai đầu đó, nhưng nó có năm cạnh.
:::

::: example ex:gend-narrow (Các lát cắt hẹp của một vài nhóm)
**Các số nguyên.** Với phần tử sinh $1$, các lát cắt hẹp là các tập $\{ x \geq n \}$ và phần bù của chúng, với $k = 1$. Với các phần tử sinh $1$ và $2$, tập $A = \{ x \geq n \}$ có các cạnh biên từ $n - 1$ đến $n$, từ $n - 2$ đến $n$ và từ $n - 1$ đến $n + 1$. Ta chứng tỏ rằng $k = 3$. Có ba đường đi vô hạn về cả hai hướng, không có cạnh chung: mọi số nguyên với các bước $1$, các số chẵn và các số lẻ với các bước $2$. Cho $A$ là một lát cắt. Đồ thị có hai đầu, một đầu trong $A$ và một đầu trong $A^*$, nên mỗi đường trong ba đường đi này có một cạnh trong $\partial A$. Nếu $|\partial A| = 3$, thì đường đi với các bước $1$ có đúng một cạnh trong $\partial A$. Vậy $A$ là $\{ x \geq n \}$ hoặc phần bù của nó với một $n$ nào đó, và không có lát cắt hẹp nào khác.

**Đồ thị thang.** Với $\mathbb{Z} \times \mathbb{Z}/2$ và các phần tử sinh $(1, 0)$ và $(0, 1)$, đồ thị Cayley là một đồ thị thang. Mỗi bậc thang là một cạnh đơn, vì $(0, 1)$ có cấp $2$. Hai thanh dọc là hai đường đi không có cạnh chung, nên $k = 2$, và $\{ (x, i) : x \geq n \}$ là một lát cắt hẹp. Theo @exr:gend-ladder, mọi lát cắt hẹp khác là phần bù của các tập như vậy.

**Một tích tự do.** Với $\mathbb{Z}/2 * \mathbb{Z}/3$ và các phần tử sinh $c$ và $u$, đồ thị gồm các tam giác được nối với nhau bởi các cạnh $c$ đơn lẻ (@exr:wmet-triangle-tree). Việc bỏ một cạnh $c$ để lại hai thành phần vô hạn, và việc bỏ một cạnh khác để lại một thành phần. Vậy $k = 1$, và các lát cắt hẹp là hai phía của mỗi cạnh $c$.

**Nhóm tự do.** Đồ thị của $F_2$ là một cây, và mỗi cạnh tách nó thành hai phía vô hạn. Vậy $k = 1$, và mỗi cạnh cho hai lát cắt hẹp.
:::

Một lát cắt hẹp không có các mảnh thừa.

::: proposition prop:gend-connected-sides (Các phía liên thông)
Cho $A$ là một lát cắt hẹp của một đồ thị $X$. Khi đó hai đỉnh bất kỳ của $A$ được nối bởi một đường đi nằm trong $A$, và điều tương tự đúng với $A^*$.
:::

::: proof
Bỏ các cạnh của $\partial A$. Khi đó $A$ tách thành các thành phần $D_1, D_2, \dots$, và $\partial A$ là hợp rời của các tập $\partial D_i$. Mỗi $\partial D_i$ chứa ít nhất một cạnh, vì $X$ liên thông. Vậy chỉ có hữu hạn thành phần, và một trong số đó, chẳng hạn $D_1$, vô hạn. Phần bù của $D_1$ chứa $A^*$ nên nó vô hạn, và $D_1$ là một lát cắt. Nếu có một thành phần thứ hai, thì $|\partial D_1| < |\partial A|$, và $A$ sẽ không hẹp. Vì $A^*$ cũng hẹp, nó cũng liên thông.
:::

Vậy một lát cắt hẹp được xác định bởi biên của nó, sai khác việc chọn phía: khi bỏ các cạnh của $\partial A$, đồ thị có đúng hai thành phần là $A$ và $A^*$. Chứng minh tiếp theo không dùng giả thiết là các lát cắt hẹp, nhưng nó cần cả hai phía liên thông.

::: lemma lem:gend-finitely-many (Hữu hạn lát cắt qua một cạnh)
Cho $X$ là một đồ thị, $e$ là một cạnh của $X$ và $k \geq 1$. Chỉ có hữu hạn tập $A \subseteq V$ với $e \in \partial A$ và $|\partial A| = k$ mà $A$ và $A^*$ đều liên thông. Vậy mỗi cạnh của $X$ nằm trong $\partial A$ chỉ với hữu hạn lát cắt hẹp $A$.
:::

::: proof
Ta quy nạp theo $k$, cho mọi đồ thị cùng một lúc. Với $k = 1$ ta có $\partial A = \{ e \}$, và điều này xác định $A$, sai khác việc chọn phía. Cho $k \geq 2$, và cho $A$ là một tập như trong bổ đề. Ngoài $e$ còn có một cạnh khác giữa hai tập liên thông $A$ và $A^*$. Vậy đồ thị $X'$ thu được từ $X$ khi bỏ cạnh $e$ là liên thông. Nếu điều này không đúng với $X$ và $e$, thì không có tập $A$ nào như vậy.

Chọn một đường đi $\pi$ trong $X'$ giữa hai đầu mút của $e$. Một đầu mút nằm trong $A$ và đầu mút kia nằm trong $A^*$, nên $\pi$ chứa một cạnh $e'$ của $\partial A$, và $e' \neq e$. Trong đồ thị $X'$, tập $A$ có biên $\partial A \setminus \{ e \}$ với $k - 1$ cạnh, và biên này chứa $e'$. Cả hai phía vẫn liên thông, vì $e$ không nằm bên trong một phía nào. Theo giả thiết quy nạp, chỉ có hữu hạn tập $A$ như vậy với mỗi cạnh $e'$ của $X'$. Đường đi $\pi$ đã được chọn trước $A$, và nó chỉ có hữu hạn cạnh. Vậy chỉ có hữu hạn tập $A$.
:::

Chứng minh này cũng là một chương trình: đi theo đường đi và thử từng cạnh của nó. Ta dùng nó trong Mục 5.8. Nếu bỏ điều kiện về các phía thì bổ đề sai. Trong đồ thị thang, lấy $A_n = \{ (x, i) : x \geq 0 \} \cup \{ (n, 0) \}$ với $n \leq -2$. Mỗi tập này có $5$ cạnh biên, và hai trong số các cạnh đó là các cạnh giữa $x = -1$ và $x = 0$.

::: check chk:gend-cuts
1. Tập $\{ x \geq 0 \} \cup \{ -2 \}$ có phải là một lát cắt của $\mathbb{Z}$ với các phần tử sinh $1$ và $2$ không? Nó có bao nhiêu cạnh biên?
2. Số $k$ bằng bao nhiêu với $\mathbb{Z} \times \mathbb{Z}/5$ và các phần tử sinh $(1, 0)$ và $(0, 1)$?
3. Những lát cắt hẹp nào của $F_2$ chứa cạnh từ $1$ đến $a$ trong biên?
:::

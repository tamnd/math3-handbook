---
title: Định lý Menger
source: content/D3-graph-theory/01-graph-connectivity/05-kcon-menger.md
source_hash: "7e418cdd"
translator: agent
reviewed_by: ""
---

Nhiều tuyến đường rời nhau giữa hai thị trấn buộc mọi tập thị trấn tách chúng phải lớn. Định lý Menger cho chiều ngược lại. Đó là định lý trung tâm của chương này, và các định lý Kőnig và Hall của D1 là những trường hợp riêng của nó.

## Các đường đi rời nhau

::: definition def:kcon-disjoint-paths (Các đường đi rời nhau)
Các đường đi từ một đỉnh $x$ đến một đỉnh $y$ là **các đường đi rời trong** khi không có hai đường nào chung một đỉnh khác $x$ và $y$. Với các tập $A, B \subseteq V(G)$, một [đường đi $A$-$B$]{.idx} là một đường đi mà đỉnh đầu tiên là đỉnh duy nhất của nó trong $A$ và đỉnh cuối cùng là đỉnh duy nhất của nó trong $B$. Một tập $X$ các đỉnh [tách $A$ khỏi $B$]{.idx} khi mọi đường đi $A$-$B$ đều có một đỉnh trong $X$.
:::

::: lean def:kcon-disjoint-paths
:::

Một đỉnh của $A \cap B$ là một đường đi $A$-$B$ có độ dài 0. Một hành trình từ $A$ đến $B$ chứa một đường đi $A$-$B$: rút nó thành một đường đi, rồi giữ phần từ đỉnh cuối cùng của nó trong $A$ đến đỉnh kế tiếp trong $B$.

Nếu $G$ có $k$ đường đi $A$-$B$ rời nhau, một tập tách $A$ khỏi $B$ có một đỉnh khác nhau trên mỗi đường, nên nó có ít nhất $k$ đỉnh. @fig:kcon-menger cho thấy một trường hợp mà cả hai số đều bằng 3.

::: figure fig:kcon-menger {fig=d3-kcon-menger width=0.85}
Ba đường đi rời trong từ $s$ đến $t$, và tập $\{x_1, x_2, x_3\}$ gồm các đỉnh rỗng tách $s$ khỏi $t$.
:::

## Định lý

::: theorem thm:kcon-menger (Định lý Menger) {lean="none: Menger's theorem is not in Mathlib; the proof is long"}
1. Với mọi đồ thị $G$ và mọi tập $A, B \subseteq V(G)$, kích thước nhỏ nhất của một tập tách $A$ khỏi $B$ bằng số lớn nhất các đường đi $A$-$B$ rời nhau.
2. Với hai đỉnh $x$ và $y$ không kề nhau, kích thước nhỏ nhất của một tập đỉnh tách $x$ khỏi $y$ bằng số lớn nhất các đường đi rời trong từ $x$ đến $y$.
:::

Chứng minh sau đây cho phần thứ nhất là của Göring [@goring2000]. Nó dùng quy nạp theo số cạnh và phép co cạnh của Mục 4. Với một cạnh $e = xy$, đặt $A' = A$ nếu $A$ tránh $x$ và $y$, và trong trường hợp còn lại gọi $A'$ là $A \setminus \{x, y\}$ thêm $v_e$. Định nghĩa $B'$ theo cùng cách.

::: proof
Gọi $k$ là kích thước nhỏ nhất của một tập tách $A$ khỏi $B$. Ta chứng minh $G$ có $k$ đường đi $A$-$B$ rời nhau, bằng quy nạp theo số cạnh. Nếu $G$ không có cạnh, các đường đi $A$-$B$ là các đỉnh đơn lẻ của $A \cap B$. Khi đó $A \cap B$ là tập tách, nên $k = \lvert A \cap B \rvert$, và các đỉnh này là $k$ đường đi rời nhau.

Cho $e = xy$ là một cạnh, và giả sử $G$ không có $k$ đường đi $A$-$B$ rời nhau. Khi đó $G/e$ cũng không có $k$ đường đi $A'$-$B'$ rời nhau. Thật vậy, nhiều nhất một trong số chúng đi qua $v_e$, và chúng trở thành các hành trình rời nhau của $G$ chứa các đường đi $A$-$B$. Theo giả thiết quy nạp, một tập $Y$ gồm ít hơn $k$ đỉnh tách $A'$ khỏi $B'$ trong $G/e$. Nếu $v_e \notin Y$, thì $Y$ tách $A$ khỏi $B$ trong $G$, vì ảnh của một đường đi $A$-$B$ trong $G/e$ chứa một đường đi $A'$-$B'$. Điều này mâu thuẫn với cách chọn $k$. Vậy $v_e \in Y$, và tập $X = (Y \setminus \{v_e\}) \cup \{x, y\}$ tách $A$ khỏi $B$ trong $G$, với $\lvert X \rvert = \lvert Y \rvert + 1 \le k$. Do đó $\lvert X \rvert = k$.

Bây giờ xét $G - e$. Cho $S$ tách $A$ khỏi $X$ trong $G - e$. Một đường đi $A$-$B$ $P$ của $G$ gặp $X$; phần của nó cho đến đỉnh đầu tiên thuộc $X$ không dùng $e$, vì cả hai đầu của $e$ đều nằm trong $X$. Phần này là một đường đi $A$-$X$ của $G - e$, nên nó gặp $S$. Vậy $S$ tách $A$ khỏi $B$ trong $G$, và $\lvert S \rvert \ge k$. Theo giả thiết quy nạp $G - e$ có $k$ đường đi $A$-$X$ rời nhau, và theo cùng cách có $k$ đường đi $X$-$B$ rời nhau. Mỗi đỉnh của $X$ là điểm cuối của một đường đi loại thứ nhất và điểm đầu của một đường đi loại thứ hai.

Một đường đi $A$-$X$ $P$ và một đường đi $X$-$B$ $Q$ không chung đỉnh $u$ nào nằm ngoài $X$. Nếu không, $P$ cho đến $u$, rồi $Q$ từ $u$, sẽ là một hành trình từ $A$ đến $B$ tránh $X$. Vậy đường đi $P$ kết thúc tại $x \in X$ và đường đi $Q$ bắt đầu tại $x$ chỉ gặp nhau tại $x$, và gộp lại chúng tạo thành một đường đi từ $A$ đến $B$. Có $k$ đường đi được tạo theo cách này, chúng rời nhau, và mỗi đường chứa một đường đi $A$-$B$. Điều này mâu thuẫn với giả thiết của ta.

Với phần thứ hai, áp dụng phần thứ nhất cho $G - \{x, y\}$ với $A = N(x)$ và $B = N(y)$. Phần trong của một đường đi từ $x$ đến $y$ là một hành trình từ $A$ đến $B$, và một đường đi $A$-$B$ trở thành một đường đi từ $x$ đến $y$ khi thêm $x$ và $y$ vào. Vậy các tập tách và các đường đi rời nhau trong hai đồ thị tương ứng với nhau.
:::

## Các dạng toàn cục

[[edge-connectivity|Độ liên thông cạnh]] có một dạng riêng của định lý. Hai đường đi là [rời cạnh]{.idx} khi chúng không chung cạnh nào.

::: theorem thm:kcon-menger-edge (Định lý Menger cho cạnh) {lean="none: rests on Menger's theorem, which is not in Mathlib"}
Với hai đỉnh khác nhau $x$ và $y$ của một đồ thị, số cạnh ít nhất mà bỏ đi thì không còn đường đi nào từ $x$ đến $y$ bằng số lớn nhất các đường đi rời cạnh từ $x$ đến $y$.
:::

Mục 6 chứng minh định lý này, và @exr:kcon-line-graph suy ra nó từ @thm:kcon-menger. Với hai dạng cục bộ, Whitney biến tính $k$-liên thông thành một phát biểu về đường đi [@whitney1932].

::: lemma lem:kcon-delete-edge (Xóa một cạnh)
Nếu $G$ là $k$-liên thông với $k \ge 1$ và $e$ là một cạnh, thì $G - e$ là $(k - 1)$-liên thông.
:::

::: proof
Giả sử $S$ có nhiều nhất $k - 2$ đỉnh và $G - e - S$ không liên thông. Vì $G - S$ liên thông, $e = xy$ là một cầu của $G - S$, và $G - S - e$ có hai thành phần liên thông $X \ni x$ và $Y \ni y$. Chúng có tổng cộng $n - \lvert S \rvert \ge 3$ đỉnh, nên một trong hai, chẳng hạn $X$, có một đỉnh khác $x$. Khi đó $G - (S \cup \{x\})$ không liên thông, trong khi $S \cup \{x\}$ có ít hơn $k$ đỉnh. Điều này không thể xảy ra.
:::

::: lean lem:kcon-delete-edge
:::

::: theorem thm:kcon-whitney-k-connected (Định lý Whitney) {lean="none: rests on Menger's theorem, which is not in Mathlib"}
Cho $G$ có ít nhất hai đỉnh.

1. $G$ là $k$-liên thông khi và chỉ khi mọi hai đỉnh được nối bởi $k$ đường đi rời trong.
2. $G$ là $k$-liên thông cạnh khi và chỉ khi mọi hai đỉnh được nối bởi $k$ đường đi rời cạnh.
:::

::: proof
1. Giả sử mọi hai đỉnh được nối bởi $k$ đường đi rời trong. Khi đó $G$ có ít nhất $k + 1$ đỉnh, vì nhiều nhất một đường đi không có đỉnh trong. Một tập $S$ gồm ít hơn $k$ đỉnh bỏ sót một trong $k$ đường đi giữa hai đỉnh nằm ngoài $S$, nên $G - S$ liên thông. Ngược lại, cho $G$ là $k$-liên thông và $x \ne y$. Nếu $x$ và $y$ không kề nhau, mọi tập tách chúng có ít nhất $k$ đỉnh, và @thm:kcon-menger cho $k$ đường đi. Nếu $xy$ là một cạnh, $G - xy$ là $(k - 1)$-liên thông theo @lem:kcon-delete-edge, nên theo trường hợp thứ nhất nó có $k - 1$ đường đi rời trong từ $x$ đến $y$. Cạnh $xy$ là đường đi thứ $k$.
2. Một tập gồm ít hơn $k$ cạnh bỏ sót một trong $k$ đường đi rời cạnh. Ngược lại, nếu $G$ là $k$-liên thông cạnh, không tập nào gồm ít hơn $k$ cạnh làm $x$ mất mọi đường đi đến $y$, và @thm:kcon-menger-edge cho $k$ đường đi rời cạnh.
:::

::: example
[[petersen-graph|Đồ thị Petersen]] là 3-liên thông. Đánh số nó như ở @fig:kcon-ears, với chu trình ngoài $0, \dots, 4$, các nan hoa $i\,(i+5)$ và các cạnh trong $5\,7$, $7\,9$, $9\,6$, $6\,8$, $8\,5$. Sai khác các ánh xạ $i \mapsto i + 1$ và $i \mapsto -i$ theo modulo 5, áp dụng cho $i$ và cho $5 + i$, mọi cặp đỉnh không kề nhau là một trong các cặp $\{0, 2\}$, $\{5, 6\}$, $\{0, 6\}$ và $\{0, 7\}$. Ba đường đi rời trong nối mỗi cặp: $0\,1\,2$, $0\,4\,3\,2$, $0\,5\,7\,2$; $5\,8\,6$, $5\,0\,1\,6$, $5\,7\,9\,6$; $0\,1\,6$, $0\,5\,8\,6$, $0\,4\,9\,6$; $0\,5\,7$, $0\,1\,2\,7$, $0\,4\,9\,7$. Vậy $\kappa = 3$ theo @thm:kcon-whitney-k-connected.
:::

## Quạt và chu trình

::: lemma lem:kcon-expansion (Bổ đề mở rộng)
Nếu $G$ là $k$-liên thông và $G'$ là $G$ thêm một đỉnh mới $y$ kề với ít nhất $k$ đỉnh của $G$, thì $G'$ là $k$-liên thông.
:::

::: proof
Cho $S$ có ít hơn $k$ đỉnh. Nếu $y \in S$, thì $G' - S = G - (S \setminus \{y\})$ liên thông. Nếu $y \notin S$, thì $G - S$ liên thông và $y$ có một láng giềng nằm ngoài $S$. Hơn nữa $G'$ có nhiều hơn $k + 1$ đỉnh.
:::

::: lean lem:kcon-expansion
:::

::: lemma lem:kcon-fan (Bổ đề quạt) {lean="none: rests on Menger's theorem, which is not in Mathlib"}
Cho $G$ là $k$-liên thông, $x$ là một đỉnh và $U$ là một tập gồm ít nhất $k$ đỉnh không chứa $x$. Khi đó $G$ có $k$ đường đi từ $x$ đến $U$ chỉ chung $x$ và chỉ gặp $U$ tại đỉnh cuối của chúng.
:::

::: proof
Thêm một đỉnh $y$ kề với mọi đỉnh của $U$. Đồ thị mới là $k$-liên thông theo @lem:kcon-expansion, và $x$ và $y$ không kề nhau, nên @thm:kcon-menger cho $k$ đường đi rời trong từ $x$ đến $y$. Bỏ $y$ khỏi mỗi đường, và cắt mỗi đường tại đỉnh đầu tiên của nó trong $U$.
:::

Một tập đường đi như vậy là một [quạt]{.idx} từ $x$ đến $U$. @fig:kcon-fan cho thấy một quạt trong một đồ thị 4-liên thông.

::: figure fig:kcon-fan {fig=d3-kcon-fan width=0.5}
Một quạt từ $x = 0$ đến $U = \{4, 5, 6, 7\}$ trong đồ thị 4-liên thông có mười đỉnh, trong đó mỗi đỉnh kề với hai đỉnh gần nhất ở mỗi phía. Bốn đường đi $0\,2\,4$, $0\,1\,3\,5$, $0\,8\,6$ và $0\,9\,7$ chỉ chung $0$.
:::

::: corollary cor:kcon-two-paths (Đường đi giữa hai tập) {lean="none: rests on Menger's theorem, which is not in Mathlib"}
Nếu $G$ là $k$-liên thông và $A, B \subseteq V(G)$ mỗi tập có ít nhất $k$ đỉnh, thì $G$ có $k$ đường đi $A$-$B$ rời nhau.
:::

::: proof
Cho $X$ có ít hơn $k$ đỉnh. Khi đó $G - X$ liên thông, và nó có một đỉnh của $A$ và một đỉnh của $B$, nên nó có một đường đi $A$-$B$. Do đó không tập $X$ nào như vậy tách $A$ khỏi $B$, và @thm:kcon-menger cho $k$ đường đi.
:::

Dirac mở rộng @thm:kcon-whitney-two-connected từ hai đỉnh lên $k$ đỉnh [@dirac1960].

::: proposition prop:kcon-dirac-cycle (Định lý Dirac về chu trình) {lean="none: rests on Menger's theorem and the fan lemma"}
Cho $k \ge 2$. Trong một đồ thị $k$-liên thông, mọi $k$ đỉnh cùng nằm trên một chu trình.
:::

::: proof
Ta quy nạp theo $k$; trường hợp $k = 2$ là @thm:kcon-whitney-two-connected. Cho $k \ge 3$, cho $S$ là một tập gồm $k$ đỉnh và $x \in S$. Đồ thị là $(k - 1)$-liên thông, nên có một chu trình $C$ chứa $S \setminus \{x\}$. Nếu $x \in C$ thì xong.

Giả sử $x \notin C$ và $C$ có ít nhất $k$ đỉnh. Theo @lem:kcon-fan có $k$ đường đi từ $x$ đến $V(C)$ chỉ chung $x$ và chỉ gặp $C$ tại các đầu mút $u_1, \dots, u_k$ của chúng, được đánh số theo thứ tự dọc theo $C$. Các đầu mút này cắt $C$ thành $k$ cung, và chỉ có $k - 1$ đỉnh của $S$ nằm trên $C$, nên có một cung không chứa đỉnh nào của $S$ ở bên trong. Thay cung này bằng hai đường đi của quạt từ hai đầu của nó đến $x$. Chu trình mới chứa $S$.

Nếu $C$ có ít hơn $k$ đỉnh, thì $V(C) = S \setminus \{x\}$. Lấy một quạt gồm $k - 1$ đường đi từ $x$ đến $V(C)$, theo @lem:kcon-fan với $k - 1$. Hai trong số các đầu mút là láng giềng trên $C$; thay cạnh giữa chúng bằng hai đường đi của quạt.
:::

::: check chk:kcon-menger
1. Tìm ba đường đi rời trong giữa hai góc đối diện của khối lập phương $Q_3$.
2. Vì sao $x$ và $y$ phải không kề nhau trong phần thứ hai của @thm:kcon-menger?
3. Trong @fig:kcon-fan, tìm một quạt từ $0$ đến $\{3, 4, 5, 6\}$.
:::

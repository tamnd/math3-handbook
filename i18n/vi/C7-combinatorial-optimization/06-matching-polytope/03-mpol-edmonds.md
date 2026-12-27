---
title: "Đa diện cặp ghép hoàn hảo"
source: content/C7-combinatorial-optimization/06-matching-polytope/03-mpol-edmonds.md
source_hash: "a1b45ef0"
translator: agent
reviewed_by: ""
---

Đặt $\frac13$ lên mỗi cạnh trong chín cạnh của hình lăng trụ, đồ thị của @sec:mpol-opening. Mỗi đỉnh có tổng 1. Lát cắt giữa hai tam giác $abc$ và $def$ có giá trị $3 \cdot \frac13 = 1$, nên bất đẳng thức của nó là chặt. Bạn có viết được điểm này thành một tổ hợp lồi của các cặp ghép hoàn hảo mà không phải giải phương trình không?

Hãy co tam giác $def$ thành một đỉnh $z$. Ta còn lại một $K_4$ trên $a, b, c, z$ với $\frac13$ trên mỗi cạnh. Đây là tổ hợp lồi của ba cặp ghép hoàn hảo của nó, $\{az, bc\}$, $\{bz, ac\}$ và $\{cz, ab\}$, với các trọng số bằng nhau. Bây giờ hãy co tam giác kia thành một đỉnh $y$. Các cặp ghép ở phía này là $\{dy, ef\}$, $\{ey, df\}$ và $\{fy, de\}$. Cả hai cạnh $az$ và $dy$ đều là cạnh $ad$ của hình lăng trụ. Vậy hai cặp ghép đầu tiên ở hai phía khớp với nhau thành $\{ad, bc, ef\}$. Các cặp ghép còn lại cũng khớp như thế, và điểm đã cho là tổ hợp lồi của ba cặp ghép hoàn hảo của hình lăng trụ. @fig:mpol-tight-cut cho thấy điều này.

::: figure fig:mpol-tight-cut {fig=c7-mpol-tight-cut width=0.95}
Phía trên: hình lăng trụ với giá trị 1/3 trên mỗi cạnh và lát cắt chặt giữa hai tam giác, vẽ bằng một đường nét đứt. Phía dưới: các đồ thị có được khi một phía co lại thành một đỉnh hình vuông. Trong mỗi đồ thị, một cặp ghép hoàn hảo được vẽ đậm. Hai cặp ghép có chung cạnh $ad$ của lát cắt, và gộp lại thì chúng là một cặp ghép hoàn hảo của hình lăng trụ.
:::

Mẹo này là trung tâm của một chứng minh của định lý chính.

::: theorem thm:mpol-edmonds (Edmonds: đa diện cặp ghép hoàn hảo) {lean="none: Mathlib không có đa diện lồi của các cặp ghép trong đồ thị tổng quát"}
Cho $G = (V, E)$ là một đồ thị không có khuyên. Khi đó $\operatorname{PM}(G)$ là tập mọi $x \in \mathbb{R}^E$ thỏa
$$ x \ge 0, \qquad x(\delta(v)) = 1 \ (v \in V), \qquad x(\delta(U)) \ge 1 \ (U \subseteq V \text{ lẻ}) . $$
Nói riêng, $G$ có một cặp ghép hoàn hảo khi và chỉ khi hệ này có nghiệm.
:::

Gọi $Q(G)$ là tập các nghiệm. Đó là một tập đa diện, và nó bị chặn: mỗi cạnh có một đầu mút, nên $0 \le x_e \le 1$. Theo @eq:wmat-odd-cut, vectơ liên thuộc của mỗi cặp ghép hoàn hảo nằm trong $Q(G)$, nên $\operatorname{PM}(G) \subseteq Q(G)$. Cả hai chứng minh đều chứng minh bao hàm còn lại. Muốn vậy, chỉ cần chứng minh rằng mỗi góc của $Q(G)$ nằm trong $\operatorname{PM}(G)$, vì một tập đa diện bị chặn là bao lồi của các góc của nó (@prop:cvxs-minkowski-weyl-bounded).

## Chứng minh thứ nhất: từ thuật toán

::: proof
Giả sử $x$ là một góc của $Q(G)$. Theo @thm:pldy-faces, tập $\{x\}$ là một mặt của $Q(G)$. Vậy có một hàng $c$ sao cho $x$ là điểm duy nhất của $Q(G)$ có giá trị $cx$ nhỏ nhất. Lấy $c$ làm chi phí của các cạnh, và chạy thuật toán của @thm:wmat-edmonds-weighted.

Bài toán tìm giá trị nhỏ nhất của $cx$ trên $Q(G)$ là bài toán quy hoạch cặp ghép của @def:wmat-dual. (Bài toán đó không có bất đẳng thức cho các tập một đỉnh, nhưng các bất đẳng thức này suy ra từ các phương trình.) Nó có giá trị tối ưu hữu hạn, nên các giá trị đối ngẫu bị chặn theo @prop:pldy-duality. Do đó thuật toán không cho câu trả lời thứ hai của nó. Nó trả về một cặp ghép hoàn hảo $M$ và một nghiệm đối ngẫu có giá trị $c(M)$. Không có điểm nào của $Q(G)$ có giá trị nhỏ hơn giá trị của một nghiệm đối ngẫu. Vậy $\chi^M$ là một điểm của $Q(G)$ có giá trị nhỏ nhất, và $x = \chi^M$.
:::

Chứng minh này ngắn vì Chương 5 đã làm phần việc chính. Chứng minh tiếp theo không dùng thuật toán nào.

## Chứng minh thứ hai: co cả hai phía của một lát cắt chặt

::: proof
Ta dùng quy nạp theo $\lvert V \rvert + \lvert E \rvert$. Nếu $\lvert V \rvert$ lẻ thì cả hai tập đều rỗng, vì $x(\delta(V)) = 0$. Nếu $V$ rỗng thì chỉ có một điểm. Vậy giả sử $\lvert V \rvert = n \ge 2$ là số chẵn, và $x$ là một góc của $Q(G)$.

*Trường hợp 1: có một cạnh với $x_e = 0$.* Xóa $e$. Các giá trị còn lại là một điểm của $Q(G - e)$. Theo giả thiết quy nạp, nó là một tổ hợp lồi của các cặp ghép hoàn hảo của $G - e$, và đây cũng là các cặp ghép hoàn hảo của $G$.

*Trường hợp 2: mọi $x_e$ đều dương, và $x(\delta(U)) = 1$ với một tập lẻ $U$ nào đó có $3 \le \lvert U \rvert \le n - 3$.* Co $V \setminus U$ thành một đỉnh $z$ và xóa các khuyên. Đồ thị mới $G_1$ có các cạnh của $E[U]$ và của $\delta(U)$, có thể có các cạnh song song tại $z$. Các giá trị $x_e$ trên các cạnh của nó tạo thành một điểm $x^1$ của $Q(G_1)$. Thật vậy, tổng tại $z$ là $x(\delta(U)) = 1$. Và trong một tập lẻ của $G_1$ và phần bù của nó, có một tập không chứa $z$. Tập này là một tập con lẻ của $U$, và lát cắt của nó trong $G_1$ chính là lát cắt của nó trong $G$. Tương tự, co $U$ lại, và ta được một đồ thị $G_2$ với một điểm $x^2$ của $Q(G_2)$.

Cả hai đồ thị có ít đỉnh hơn $G$ và không có nhiều cạnh hơn. Theo giả thiết quy nạp,
$$ x^1 = \sum_M \lambda_M \chi^M, \qquad x^2 = \sum_N \mu_N \chi^N , $$
trong đó $M$ và $N$ chạy qua các cặp ghép hoàn hảo của $G_1$ và của $G_2$. Mỗi $M$ và mỗi $N$ chứa đúng một cạnh của $\delta(U)$, vì đây là hình sao của đỉnh mới. Với $f \in \delta(U)$, các trọng số $\lambda_M$ của mọi $M$ chứa $f$ có tổng $x_f$, và các trọng số $\mu_N$ của mọi $N$ chứa $f$ cũng vậy. Nếu $M$ và $N$ có chung cạnh $f$ thì $M \cup N$ là một cặp ghép hoàn hảo của $G$. Cho nó trọng số
$$ \frac{\lambda_M \mu_N}{x_f} . $$ {#eq:mpol-glue}
Với một $M$ cố định chứa cạnh $f$, tổng của các trọng số này trên mọi $N$ chứa cạnh $f$ là $\lambda_M x_f / x_f = \lambda_M$. Vậy tổng của mọi trọng số là 1, và mỗi cạnh $e$ của $G_1$ nhận giá trị $\sum_{M \ni e} \lambda_M = x_e$. Do đối xứng, điều tương tự đúng với mỗi cạnh của $G_2$. Vậy $x$ là một tổ hợp lồi của các cặp ghép hoàn hảo.

*Trường hợp 3: không rơi vào hai trường hợp trên.* Khi đó mọi ràng buộc chặt tại $x$ đều là phương trình của các đỉnh, hoặc nói cùng một điều với một phương trình như thế. Theo @prop:cvxs-extreme-active, trong số đó có $\lvert E \rvert$ ràng buộc độc lập, nên $\lvert E \rvert \le n$. Mỗi đỉnh có ít nhất một cạnh, vì tổng của nó là 1. Ta khẳng định rằng có một đỉnh chỉ có một cạnh. Nếu không, mỗi đỉnh có ít nhất hai cạnh, và $2 \lvert E \rvert \ge 2n$. Vậy $\lvert E \rvert = n$, cả $n$ phương trình đều độc lập, và mỗi đỉnh có đúng hai cạnh. Khi đó $G$ gồm các chu trình đôi một không có đỉnh chung. Nếu một chu trình có tập đỉnh lẻ $U$ thì $x(\delta(U)) = 0$, và $x$ không nằm trong $Q(G)$. Nếu một chu trình có độ dài chẵn, hãy lần lượt cộng và trừ các phương trình của các đỉnh của nó. Mỗi cạnh xuất hiện một lần với mỗi dấu, nên kết quả là $0 = 0$, và các phương trình phụ thuộc nhau. Cả hai điều đều không thể xảy ra.

Vậy có một đỉnh $v$ chỉ có một cạnh $e = uv$, và $x_e = 1$. Tổng tại $u$ là 1 và không có giá trị nào bằng 0, nên $u$ không có cạnh nào khác. Xóa $u$ và $v$. Các giá trị còn lại tạo thành một điểm của $Q(G - u - v)$, vì mọi tổng khác và mọi lát cắt khác vẫn như cũ. Theo giả thiết quy nạp, nó là một tổ hợp lồi của các cặp ghép hoàn hảo của $G - u - v$. Thêm $e$ vào mỗi cặp ghép này.
:::

Trong Trường hợp 3, ta đã dùng việc $x$ là một góc. Trong Trường hợp 2, các điểm $x^1$ và $x^2$ có thể không phải là góc. Điều này không gây hại gì, vì giả thiết quy nạp nói về mọi điểm của $Q(G_1)$ và $Q(G_2)$.

## Định lý cho ta điều gì

Định lý biến một câu hỏi về sự tồn tại của một cặp ghép thành việc tìm một điểm. Chẳng hạn, giả sử mỗi đỉnh có $r$ cạnh, $n$ chẵn, và mỗi lát cắt lẻ có ít nhất $r$ cạnh. Điểm có $\frac1r$ trên mỗi cạnh thỏa hệ này. Vậy đồ thị có một cặp ghép hoàn hảo, và hơn nữa, mỗi cạnh nằm trong một cặp ghép hoàn hảo (@exr:mpol-regular). Trong @exr:mpol-cubic, điều này chứng minh một định lý của Petersen.

::: pitfall pit:mpol-even-sets (Không có bất đẳng thức cho các tập chẵn)
Bất đẳng thức $x(\delta(U)) \ge 1$ sai với các tập có số đỉnh chẵn. Trong $K_4$, cặp ghép hoàn hảo $\{12, 34\}$ không có cạnh nào trong lát cắt của $\{1, 2\}$. Vậy một chương trình thêm các lát cắt bị vi phạm phải xét tính chẵn lẻ của một phía. Một lát cắt nhỏ nhất trong *mọi* lát cắt thường là chẵn, và khi đó nó vô dụng.
:::

::: check chk:mpol-edmonds
1. Trong Trường hợp 2, vì sao tập $U$ phải có ít nhất ba đỉnh và nhiều nhất $n - 3$ đỉnh?
2. Chu trình có bốn đỉnh có $x_e = \frac12$ trên mỗi cạnh. Đây có phải là một góc của $Q(G)$ không? Trường hợp nào của chứng minh không áp dụng được cho nó, và vì sao?
3. Tìm một đồ thị có $n = 6$ và một điểm thỏa mọi phương trình và $x \ge 0$, mặc dù đồ thị không có cặp ghép hoàn hảo.
4. Chứng minh thứ hai dùng ở đâu việc $x$ thỏa các bất đẳng thức lát cắt lẻ không chặt?
:::

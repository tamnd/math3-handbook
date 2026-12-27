---
title: "Một cây nằm sau ma trận"
source: content/C7-combinatorial-optimization/07-total-unimodularity/05-tuni-network.md
source_hash: "e1932cd9"
translator: agent
reviewed_by: ""
---

@fig:tuni-network cho thấy một cây có năm cung, và thêm một cung $b$ từ 3 đến 6. Để đi từ 3 đến 6 trong cây, ta đi xuôi $a_2$, đi xuôi $a_3$ và đi ngược $a_5$. Hãy viết $1$ cho chiều xuôi, $-1$ cho chiều ngược và $0$ cho các cung mà ta không dùng. Ta được cột ở bên phải. Nếu làm như vậy với các cung khác, ta được một ma trận.

::: figure fig:tuni-network {fig=c7-tuni-network width=0.95}
Một cây có hướng với các cung $a_1, \dots, a_5$ và một cung $b$ nằm ngoài cây. Đường đi trong cây từ đuôi của $b$ đến đầu của nó gồm các cung vẽ đậm. Cột của $b$ có $1$ ở các cung mà đường đi dùng theo chiều xuôi và $-1$ ở các cung mà nó dùng theo chiều ngược.
:::

::: definition def:tuni-network-matrix (Ma trận mạng) {lean="none: Mathlib không có ma trận mạng"}
Cho $T$ là tập cung của một đồ thị có hướng trên một tập hữu hạn $V$, và giả sử đồ thị này là một cây nếu ta bỏ qua các chiều. Cho $A$ là một tập hữu hạn các cung trên $V$. **Ma trận mạng** của $T$ và $A$ có một hàng cho mỗi cung trong $T$ và một cột cho mỗi cung trong $A$. Với $b = (v, w)$ trong $A$ và $a \in T$, xét đường đi trong $T$ từ $v$ đến $w$. Phần tử là $1$ nếu đường đi qua $a$ từ đuôi đến đầu, $-1$ nếu nó qua $a$ từ đầu đến đuôi, và $0$ nếu nó không dùng $a$.
:::

Các cung song song trong $A$ cho các cột bằng nhau, và một khuyên cho cột 0, vì đường đi của nó không có cung nào.

## Các ma trận mạng unimodular hoàn toàn

::: theorem thm:tuni-network (Ma trận mạng) {lean="none: Mathlib không có ma trận mạng"}
Mỗi ma trận mạng là một ma trận unimodular hoàn toàn.
:::

::: proof
Gọi $M$ là ma trận mạng của $T$ và $A$ trên tập đỉnh $V$ có $n$ đỉnh. Vậy $M$ có $n - 1$ hàng.

*Các ma trận con có mọi hàng.* Với một tập $B$ các cung trên $V$, gọi $N_B$ là ma trận có một hàng cho mỗi đỉnh và một cột cho mỗi cung của $B$. Cột này có $-1$ ở đuôi và $1$ ở đầu, và nó bằng không với một khuyên. Lấy một cung $b = (v, w)$. Đi dọc theo đường đi của $T$ từ $v$ đến $w$, và cộng các cột của $N_T$ ứng với các cung của đường đi, với dấu trừ cho các cung mà ta đi ngược. Mỗi bước từ $p$ đến $q$ cộng thêm $1$ ở hàng $q$ và $-1$ ở hàng $p$. Tất cả triệt tiêu nhau, chỉ còn $1$ ở hàng $w$ và $-1$ ở hàng $v$. Đó là cột của $b$ trong $N_A$. Viết bằng ma trận, điều này là
$$ N_T M = N_A . $$ {#eq:tuni-basis}
Giả sử $B \subseteq A$ có $n - 1$ cung, gọi $M_B$ là ma trận con của $M$ với các cột này và mọi hàng, và chọn một đỉnh $r$. Xóa hàng của $r$ ở cả hai vế của @eq:tuni-basis. Ta được $N_T' M_B = N_B'$ với ba ma trận vuông. Theo @prop:gmx-incidence-minors, áp dụng cho các ma trận chuyển vị, ta có $\det N_T' = \pm 1$, và $\det N_B'$ là $\pm 1$ hoặc $0$. Nếu $B$ có một khuyên, thì định thức này là 0 vì có một cột bằng không. Theo @thm:det-product, định thức của $M_B$ là $0$, $1$ hoặc $-1$.

*Mọi ma trận con khác.* Gọi $C$ là ma trận con vuông với các hàng $I \subseteq T$ và các cột $B \subseteq A$. Co mỗi cung của $T \setminus I$, tức là gộp hai đầu của nó thành một đỉnh. Việc này biến $T$ thành một cây có tập cung $I$. Một cung $b \in B$ trở thành một cung giữa các đỉnh mới. Đường đi cũ của nó trong $T$, khi bỏ các cung đã co, là một hành trình trong cây mới giữa hai đầu của cung mới, và hành trình này dùng mỗi cung nhiều nhất một lần. Trong một cây, một hành trình như thế là đường đi duy nhất. Vậy $C$ là ma trận mạng của cây mới và các cung của $B$, và nó có mọi hàng của ma trận này. Theo phần thứ nhất, định thức của nó là $0$, $1$ hoặc $-1$.
:::

Phương trình @eq:tuni-basis có một ý nghĩa đối với phương pháp đơn hình. Ma trận $N_T'$ của một cây khung là một ma trận cơ sở của một bài toán quy hoạch về luồng, và các cột của $M$ là các cột của bảng đơn hình. Vậy với các bài toán luồng, mọi bảng đơn hình chỉ có các phần tử $0$, $1$, $-1$. Một phép đổi cơ sở cần các phép cộng, nhưng không cần phép chia nào.

## Các trường hợp quen thuộc

Nhiều ma trận là ma trận mạng khi ta chọn cây cho khéo.

::: example ex:tuni-star-path (Một hình sao và một đường đi)
*Đồ thị có hướng.* Cho $D = (V, A)$ là một đồ thị có hướng. Thêm một đỉnh mới $r$, và lấy $T$ gồm các cung $(r, v)$ với $v \in V$. Đường đi từ $v$ đến $w$ đi ngược qua $(r, v)$ và đi xuôi qua $(r, w)$. Vậy ma trận mạng là ma trận liên thuộc của $D$, với $-1$ ở đuôi và $1$ ở đầu.

*Ma trận khoảng.* Cho $T$ là đường đi $0, 1, \dots, m$ với các cung $(i - 1, i)$ là các hàng. Cung $(p, q)$ với $p < q$ có các số 1 ở các hàng $p + 1, \dots, q$ và các số không ở những hàng khác. Vậy mỗi ma trận 0/1 mà các số 1 của mỗi cột đứng ở những hàng liên tiếp là một ma trận mạng. Một cột bằng không ứng với một khuyên.

*Hai xích tập hợp.* Cho $S_1 \subseteq \dots \subseteq S_p$ và $U_1 \subseteq \dots \subseteq U_q$ là các tập con của một tập hữu hạn $E$. Lấy một hàng cho mỗi tập này và một cột cho mỗi $e \in E$, với một số 1 nếu $e$ thuộc tập đó. Xếp các hàng theo thứ tự $S_1, \dots, S_p, U_q, \dots, U_1$. Một phần tử $e$ thuộc mọi $S_i$ kể từ một chỉ số nào đó, và thuộc mọi $U_j$ kể từ một chỉ số nào đó. Vậy các số 1 của nó đứng ở những hàng liên tiếp, và ta lại có một ma trận khoảng. Ta sẽ gặp nó khi Chương 8 ghép hai matroid với nhau.
:::

Trường hợp thứ nhất cho các bài toán quy hoạch về luồng của Chương 4: khi các lượng dư, các khả năng thông qua và các cận dưới đều nguyên, có một luồng tối ưu nguyên, với mọi chi phí thực. Với đồ thị vô hướng, câu trả lời phụ thuộc vào các chu trình lẻ.

::: proposition prop:tuni-bipartite (Đồ thị hai phía) {lean="none: Mathlib không có định lý nào về ma trận liên thuộc của một đồ thị hai phía"}
Cho $G$ là một đồ thị không có khuyên. Ma trận có một hàng cho mỗi đỉnh, một cột cho mỗi cạnh và các số 1 ở hai đầu của cạnh là unimodular hoàn toàn khi và chỉ khi $G$ là đồ thị hai phía.
:::

::: proof
Giả sử $G$ là đồ thị hai phía với hai phía $X$ và $Y$. Nhân các hàng của $X$ với $-1$. Bây giờ mỗi cột có một $-1$ và một $1$, nên ta có ma trận liên thuộc của một đồ thị có hướng với các cung đi từ $X$ sang $Y$. Vậy khẳng định là hệ quả của @thm:tuni-network và @lem:tuni-operations.

Nếu $G$ không phải là đồ thị hai phía, thì nó có một chu trình lẻ với các đỉnh $v_1, \dots, v_k$ và các cạnh $e_i = v_i v_{i+1}$ và $e_k = v_k v_1$. Xét ma trận con của các hàng và các cột này. Trong công thức của @thm:det-formula, một tích chỉ khác 0 nếu mỗi cạnh chọn một trong hai đầu của nó và mọi lựa chọn đều khác nhau. Nếu $e_1$ chọn $v_1$, thì $e_k$ phải chọn $v_k$, cứ thế tiếp tục, và mỗi $e_i$ chọn $v_i$. Nếu $e_1$ chọn $v_2$, thì mỗi cạnh chọn đầu thứ hai của nó. Hoán vị thứ nhất là hoán vị đồng nhất. Hoán vị thứ hai là một chu trình độ dài $k$ với dấu $(-1)^{k-1}$. Vậy định thức là $1 + (-1)^{k-1} = 2$, vì $k$ lẻ.
:::

Với một chu trình chẵn, cũng công thức ấy cho 0. Với $k = 3$ và thứ tự các cạnh như ở đây, ta được 2; thứ tự trong @ex:tuni-triangle-matrix là một thứ tự khác, và dấu thay đổi.

## Ba định lý min-max từ một nguồn

Một *xích* trong một tập sắp thứ tự bộ phận hữu hạn $(X, \le)$ là một tập con trong đó hai phần tử bất kỳ so sánh được với nhau. Một *phản xích* là một tập con trong đó không có hai phần tử khác nhau nào so sánh được với nhau. Trong tập $\{1, \dots, 6\}$, sắp thứ tự theo tính chia hết, $\{1, 2, 4\}$ là một xích và $\{4, 5, 6\}$ là một phản xích. Ba xích phủ hết tập này: $\{1, 2, 4\}$, $\{3, 6\}$, $\{5\}$. Ít xích hơn thì không đủ, vì mỗi xích có nhiều nhất một phần tử của phản xích.

::: corollary cor:tuni-minmax (Luồng cực đại và lát cắt cực tiểu, Kőnig, Dilworth) {lean="none: các chứng minh cần đối ngẫu của quy hoạch tuyến tính cho các hệ này"}
1. Cho $D = (V, E)$ là một đồ thị có hướng với các khả năng thông qua $u \ge 0$ và $s \ne t$. Giá trị lớn nhất của một luồng $s$-$t$ bằng khả năng thông qua nhỏ nhất của một lát cắt $s$-$t$. Nếu $u$ nguyên, thì có một luồng lớn nhất nguyên.
2. Trong một đồ thị hai phía, số cạnh lớn nhất của một cặp ghép bằng số đỉnh nhỏ nhất của một phủ đỉnh.
3. Trong một tập sắp thứ tự bộ phận hữu hạn, số phần tử lớn nhất của một phản xích bằng số xích nhỏ nhất có hợp là cả tập.
:::

::: proof
Trong mỗi trường hợp, một bất đẳng thức chỉ là một phép đếm. Một luồng phải đi qua mỗi lát cắt, một phủ cần một đỉnh mới cho mỗi cạnh của một cặp ghép, và một xích có nhiều nhất một phần tử của một phản xích. Ta chứng minh rằng dấu bằng xảy ra.

*Phần 1.* Thêm một cung $a_0 = (t, s)$ không có khả năng thông qua. Với ma trận liên thuộc $N$ của đồ thị có hướng mới, một luồng có giá trị $x_{a_0}$ là một nghiệm của
$$ \max x_{a_0} \quad \text{với điều kiện} \quad Nx = 0, \quad x \ge 0, \quad x_a \le u_a \ (a \in E) . $$
Luồng bằng không chấp nhận được, và tổng của mọi khả năng thông qua là một cận. Theo @cor:tuni-both-integer, có một luồng tối ưu nguyên nếu $u$ nguyên. Các chi phí là số nguyên, nên với mỗi $u$ thực, bài toán đối ngẫu có một nghiệm tối ưu nguyên. Bài toán này có một ẩn tự do $\pi_v$ cho mỗi đỉnh và một ẩn $y_a \ge 0$ cho mỗi $a \in E$, với
$$ y_a \ge \pi_v - \pi_w \ \text{ khi } a = (v, w) \in E, \qquad \pi_s - \pi_t \ge 1, $$
và nó cực tiểu hóa $\sum_a u_a y_a$. Đặt $U = \{v : \pi_v \ge \pi_s\}$. Khi đó $s \in U$ và $t \notin U$. Nếu $a = (v, w)$ đi ra khỏi $U$, thì $\pi_w < \pi_s \le \pi_v$. Đây là các số nguyên, nên $y_a \ge 1$. Do đó khả năng thông qua của lát cắt $U$ nhiều nhất bằng $\sum_a u_a y_a$, và đây là giá trị lớn nhất của một luồng.

*Phần 2.* Gọi $B$ là ma trận của @prop:tuni-bipartite. Bài toán $\max \sum_e x_e$ với $Bx \le 1$ và $x \ge 0$ có một nghiệm tối ưu nguyên $x$. Các phần tử của nó là 0 hoặc 1, vì mỗi cạnh có một đầu, nên $x$ là vectơ liên thuộc của một cặp ghép. Bài toán đối ngẫu là $\min \sum_v z_v$ với $z_v + z_w \ge 1$ cho mỗi cạnh $vw$ và $z \ge 0$. Lấy một nghiệm tối ưu nguyên. Một phần tử lớn hơn 1 có thể được thay bằng 1, và nghiệm mới sẽ tốt hơn. Vậy mọi phần tử là 0 hoặc 1, và $\{v : z_v = 1\}$ là một phủ đỉnh có cùng số phần tử với cặp ghép.

*Phần 3.* Gọi $X$ là tập đã cho. Ta dựng một đồ thị có hướng với $s$, $t$ và hai đỉnh $v'$, $v''$ cho mỗi $v \in X$. Các cung của nó là $(s, v')$, $(v', v'')$ và $(v'', t)$ với mỗi $v$, các cung $(v'', w')$ với mọi $v < w$, và cung $(t, s)$. Tìm một lưu thông $x \ge 0$ với $x \ge 1$ trên mỗi cung $(v', v'')$ và với $x_{(t, s)}$ nhỏ nhất. Một đơn vị cho mỗi $v$ trên đường $s, v', v'', t$ là một lưu thông chấp nhận được, và 0 là một cận dưới. Vậy có một nghiệm tối ưu nguyên $x$, với một giá trị $k$. Khi bỏ cung $(t, s)$, đồ thị có hướng không có chu trình, vì thứ tự không có chu trình nào. Vậy theo @thm:fcut-decomposition, luồng $x$ là tổng của $k$ đường đi từ $s$ đến $t$. Các đỉnh $v'$ trên một đường đi ứng với một xích. Mỗi $v$ nằm trên ít nhất một đường đi, vì $x \ge 1$ trên $(v', v'')$. Vậy $k$ xích phủ $X$.

Bài toán đối ngẫu có các ẩn tự do $\pi$ ở các đỉnh và một ẩn $z_v \ge 0$ cho mỗi $v \in X$. Nó cực đại hóa $\sum_v z_v$ với điều kiện
$$ \pi_{v'} - \pi_{v''} \ge z_v, \qquad \pi_p \ge \pi_q \ \text{ với các cung khác } (p, q) \ne (t, s), \qquad \pi_s - \pi_t \le 1 . $$
Lấy một nghiệm tối ưu nguyên. Trên mỗi đường từ $s$ đến $t$, các số $\pi$ không bao giờ tăng, và chúng giảm tổng cộng nhiều nhất 1. Vậy tổng của $z_v$ trên các phần tử của một đường đi nhiều nhất là 1. Do đó $z_v \in \{0, 1\}$. Với $v < w$, có một đường đi qua $v'$, $v''$, $w'$, $w''$, nên $z_v$ và $z_w$ không cùng bằng 1. Vậy $\{v : z_v = 1\}$ là một phản xích có $\sum_v z_v = k$ phần tử.
:::

Phần thứ nhất lại là @thm:fcut-lp-duality, với một phép làm tròn khác: các thế nguyên thay cho độ cao ngẫu nhiên. Phần thứ hai là @thm:konig. Phần thứ ba là định lý Dilworth [@dilworth1950]. Trong cả ba trường hợp, cả hai bài toán đều có nghiệm nguyên, và ta có thể đọc các nghiệm này như những tập.

## Còn ma trận nào khác không?

Có những ma trận unimodular hoàn toàn không phải là ma trận mạng, cũng không phải là chuyển vị của ma trận mạng. Hai trong số đó là
$$ \begin{pmatrix} 1 & -1 & 0 & 0 & -1 \\ -1 & 1 & -1 & 0 & 0 \\ 0 & -1 & 1 & -1 & 0 \\ 0 & 0 & -1 & 1 & -1 \\ -1 & 0 & 0 & -1 & 1 \end{pmatrix}, \qquad \begin{pmatrix} 1 & 1 & 1 & 1 & 1 \\ 1 & 1 & 1 & 0 & 0 \\ 1 & 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 & 1 \\ 1 & 1 & 0 & 0 & 1 \end{pmatrix} . $$ {#eq:tuni-sporadic}
Một định lý của Seymour nói rằng không cần gì khác nữa [@seymour1980; @schrijver1986, Chương 19]. Mỗi ma trận unimodular hoàn toàn có thể được dựng từ các ma trận mạng, các chuyển vị của chúng và hai ma trận này. Các bước dựng là các phép biến đổi của @lem:tuni-operations, các phép đổi cơ sở, và ba cách ghép hai ma trận với nhau. Ta phát biểu điều này mà không chứng minh. Định lý này cho ta một thuật toán đa thức xác định xem một ma trận có unimodular hoàn toàn hay không [@schrijver1986, Chương 20]. Một thuật toán nhanh hơn là của Truemper [@truemper1990].

::: check chk:tuni-network
1. Cột của cung $(6, 5)$ trong cây của @fig:tuni-network là gì?
2. Cung nào có cột $(-1, 1, 0, 0, 0)$?
3. Định thức của ma trận của một chu trình có năm cạnh, như trong chứng minh của @prop:tuni-bipartite, là bao nhiêu?
4. Ba phần của @cor:tuni-minmax nói gì nếu đồ thị không có cung hoặc cạnh nào, hoặc nếu tập sắp thứ tự là rỗng?
:::

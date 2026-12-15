---
title: Lời giải
source: content/D3-graph-theory/01-graph-connectivity/solutions.md
source_hash: "d29e1dae"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kcon-separators
1. Đỉnh chung làm đồ thị mất liên thông, nên $\kappa = 1$. Mỗi cạnh nằm trên một tam giác, nên không cạnh nào là cầu, và $\kappa' = 2 = \delta$.
2. Chia $Q_3$ thành hai chu trình độ dài 4 là $C$ và $C'$ được nối bởi một cặp ghép hoàn hảo. Nếu cả hai đỉnh bị bỏ đều nằm trong $C$, chu trình $C'$ còn nguyên vẹn, và mỗi đỉnh còn lại của $C$ được ghép vào nó. Nếu mỗi chu trình mất một đỉnh, $C$ và $C'$ trở thành các đường đi, và nhiều nhất hai trong bốn cạnh ghép bị mất. Vậy $\kappa(Q_3) \ge 3 = \delta$.
3. Có nhiều hơn $k$ đỉnh là một phần của định nghĩa. Theo @thm:kcon-whitney-inequality, $\delta \ge k$, nên bổ đề bắt tay cho ít nhất $(k + 1)k/2$ cạnh.
:::

::: answer chk:kcon-blocks
1. Các khối của $P_5$ là bốn cạnh của nó, và ba đỉnh trong của nó là các đỉnh cắt. Hai tam giác là các khối của đồ thị thứ hai, và đỉnh chung của chúng là đỉnh cắt của nó.
2. Một đường đi: con diều trên $a, b, c, d$, rồi $d$, chu trình độ dài 4 trên $d, e, f, g$, rồi $f$, cầu $fh$, rồi $h$, và tam giác trên $h, i, j$.
3. Đỉnh $e$ với con $k$ của nó, vì $\mathrm{low}(k) = 5 = \mathrm{pre}(e)$. Gốc $a$ chỉ có một con.
:::

::: answer chk:kcon-ears
1. Nó có $6 - 4 + 1 = 3$ đường đi, nên có hai tai: chẳng hạn chu trình $1\,2\,3\,1$, tai $1\,4\,2$ và tai $3\,4$.
2. Đỉnh chung là một đỉnh cắt. Một tam giác là $P_0$, và tam giác kia là một tai đóng.
3. Các đỉnh $5$, $6$, $8$ và $9$. Đỉnh $7$ có bậc 3.
:::

::: answer chk:kcon-three-connected
1. Có. Với hai phía $a_1, a_2, a_3$ và $b_1, b_2, b_3$, phép co $a_1b_1$ cho một tâm kề với chu trình độ dài 4 $a_2\,b_2\,a_3\,b_3$, tức bánh xe $W_4$.
2. Cả mười hai cạnh. Cho $x, y$ nằm trong chu trình độ dài 4 $C$ của một cách chia $Q_3$ thành hai chu trình độ dài 4 là $C$ và $C'$ được nối bởi một cặp ghép, và cho $z$ là một đỉnh thứ ba. Nếu $z \in C$, đỉnh cuối cùng của $C$ được ghép vào $C'$ còn nguyên vẹn. Nếu $z \in C'$, thì $C - \{x, y\}$ là một cạnh và $C' - z$ là một đường đi, và một trong hai cạnh ghép từ $C - \{x, y\}$ tránh $z$. Vậy không tập $\{x, y, z\}$ nào tách $Q_3$, và áp dụng được @lem:kcon-bad-contraction.
3. Một láng giềng trên vành của $v$ có các láng giềng $h$, $v$ và một đỉnh vành nữa, và $h$ với $v$ trở thành một đỉnh.
:::

::: answer chk:kcon-menger
1. $000\,100\,110\,111$, $000\,010\,011\,111$ và $000\,001\,101\,111$.
2. Không tập đỉnh nào khác tách được hai đỉnh kề nhau, vì cạnh $xy$ là một đường đi mà không tập nào như vậy gặp.
3. Chẳng hạn $0\,1\,3$, $0\,2\,4$, $0\,9\,7\,5$ và $0\,8\,6$.
:::

::: answer chk:kcon-directed
1. Chu trình $1 \to 2 \to 3 \to 4 \to 1$. Cả hai tổng trong @eq:kcon-directed-handshake đều bằng $4 = \lvert A(D) \rvert$.
2. Đường đi thứ nhất là $s\,a\,b\,t$. Phép tìm kiếm tiếp theo đi từ $s$ đến $c$ và $b$, ngược theo $ba$ về $a$, và tiếp đến $d$, nhưng không đến $t$. Vậy $X = \{s, a, b, c, d\}$, và chỉ có cung $bt$ rời khỏi nó.
3. Một lát cắt cạnh nhỏ nhất có đỉnh $0$ ở một phía. Một tập tách nhỏ nhất có thể chứa $0$.
:::

::: answer chk:kcon-mader
1. Ở đây $\gamma = 4$, và một đồ thị con giàu cần nhiều hơn $4(n_H - 2)$ cạnh. Số này vượt quá $\binom{n_H}{2}$ với $n_H = 4, 5, 6$, và với $n_H = 7$ nó buộc phải là $K_7$. Vậy $H = K_7$, vốn 6-liên thông.
2. Nó cho $n_H \ge 2k + 1$, và nó làm cho $H - v$, $H_1$ và $H_2$ trở thành các ứng viên cho tính nhỏ nhất của $H$. Không có nó, $K_1$ sẽ giàu với $k \ge 2$, vì $0 > \gamma(1 - k)$.
:::

## Bài tập

::: solution exr:kcon-small-values
Theo thứ tự của danh sách: $\kappa = \kappa' = \delta = 2$; $\kappa = \kappa' = \delta = 3$; $\kappa = \kappa' = \delta = 3$; $\kappa = \kappa' = 1$, từ đỉnh cắt $d$ và cầu $fh$, với $\delta = 2$; và $\kappa = \kappa' = \delta = 4$.
:::

::: solution exr:kcon-blocks-example
Các đỉnh cắt là $3, 4, 5, 6, 7$, và các cầu là $34$, $67$ và $5\,10$. Các khối là $\{1, 2, 3\}$, $\{3, 4\}$, $\{4, 5, 6\}$, $\{5, 10\}$, $\{6, 7\}$ và $\{7, 8, 9\}$. Trong cây, $\{4, 5, 6\}$ được nối với $4$, $5$ và $6$, và các đỉnh này dẫn đến $\{3, 4\}$, $3$, $\{1, 2, 3\}$, đến $\{5, 10\}$, và đến $\{6, 7\}$, $7$, $\{7, 8, 9\}$. Các khối lá là $\{1, 2, 3\}$, $\{5, 10\}$ và $\{7, 8, 9\}$.
:::

::: solution exr:kcon-cube-ears
Nó có $12 - 8 + 1 = 5$ đường đi, chẳng hạn $P_0 = 000\,001\,011\,010\,000$, $P_1 = 000\,100\,101\,001$, $P_2 = 010\,110\,111\,011$, $P_3 = 100\,110$ và $P_4 = 101\,111$.
:::

::: solution exr:kcon-cube
@thm:kcon-whitney-inequality cho $\kappa(Q_d) \le d$. Để có $\kappa(Q_d) \ge d$, quy nạp theo $d$, với $Q_1 = K_2$. Gọi $Q'$ và $Q''$ là hai bản sao của $Q_{d-1}$, và cho $S$ có nhiều nhất $d - 1$ đỉnh. Nếu $S$ gặp cả hai bản sao, mỗi bản sao mất nhiều nhất $d - 2$ đỉnh và vẫn liên thông theo giả thiết quy nạp. Nhiều nhất $d - 1 < 2^{d-1}$ cạnh ghép gặp $S$, nên có một cạnh ghép nối hai phần. Nếu $S$ nằm trong $Q'$, thì $Q''$ còn nguyên vẹn, và mỗi đỉnh của $Q' - S$ được ghép vào nó.
:::

::: solution exr:kcon-leaf-block
Theo @prop:kcon-blocks-meet, một đỉnh $u$ không phải là đỉnh cắt nằm trong một khối, cùng với mọi cạnh của nó. Nếu một khối lá là một cạnh $cu$ với đỉnh cắt $c$, thì $u$ sẽ có bậc 1. Vậy một khối lá có ít nhất ba đỉnh, và nó là 2-liên thông. Các đỉnh cắt không phải là lá của cây, nên cây có ít nhất hai khối lá. Hai tam giác được nối bởi một cạnh cho thấy phần cuối.
:::

::: solution exr:kcon-line-graph
Một đường đi của $L(G')$ từ $x'x$ đến $yy'$ là một dãy $x'x, e_1, \dots, e_{r-1}, yy'$ trong đó hai cạnh liên tiếp có chung một đầu. Ở đây $e_1$ có đầu $x$ và $e_{r-1}$ có đầu $y$, nên $e_1, \dots, e_{r-1}$ chứa một đường đi của $G$ từ $x$ đến $y$. Ngược lại, một đường đi của $G$ từ $x$ đến $y$ cho một đường đi của $L(G')$ theo cùng cách. Vậy các đường đi rời trong của $L(G')$ cho các đường đi rời cạnh của $G$, và ngược lại. Một tập cạnh của $G$ gặp mọi đường đi từ $x$ đến $y$ đúng khi nó gặp mọi đường đi từ $x'x$ đến $yy'$ trong $L(G')$. Vì $x'x$ và $yy'$ không kề nhau, phần thứ hai của @thm:kcon-menger trong $L(G')$ chính là @thm:kcon-menger-edge trong $G$.
:::

::: solution exr:kcon-diameter-two
Đặt $\delta = \delta(G)$, giả sử một lát cắt cạnh nhỏ nhất $[X, \overline{X}]$ có $k < \delta$ cạnh, và đặt $a = \lvert X \rvert$. Một đỉnh của $X$ có nhiều nhất $a - 1$ láng giềng trong $X$, nên có ít nhất $\delta - a + 1$ láng giềng trong $\overline{X}$. Nếu $a \le \delta$, lát cắt có ít nhất $a(\delta - a + 1) \ge \delta$ cạnh, vì $a(\delta - a + 1) - \delta = (a - 1)(\delta - a) \ge 0$. Vậy $\lvert X \rvert > \delta > k$, và theo cùng cách $\lvert \overline{X} \rvert > k$. $k$ cạnh của lát cắt chạm nhiều nhất $k$ đỉnh ở mỗi phía. Vậy có $x \in X$ và $y \in \overline{X}$ không có láng giềng nào ở phía bên kia lát cắt, và chúng không có láng giềng chung, mâu thuẫn.
:::

::: solution exr:kcon-dirac-sharp
Theo ví dụ của @sec:kcon-separators, $\kappa(K_{k,k+1}) = k$. Một chu trình đi luân phiên giữa hai phía, nên nó có nhiều nhất $k$ đỉnh ở mỗi phía.
:::

::: solution exr:kcon-block-tree
Đồ thị khối - đỉnh cắt là hai phía, nên $r \ge 2$, và các khối $B_i$ khác nhau, với $c_i \in B_i \cap B_{i+1}$ và $B_{r+1} = B_1$. Đặt $H = B_1 \cup \dots \cup B_r$ và $w \in H$. Các phần $B_i - w$ liên thông, và hai phần liên tiếp gặp nhau tại $c_i$ trừ khi $w = c_i$. Một vòng các phần liên thông có nhiều nhất một mắt xích bị đứt thì liên thông, nên $H - w$ liên thông. Vậy $H$ liên thông và không có đỉnh cắt. Nó lớn hơn $B_1$, vì $B_2$ có ít nhất hai đỉnh và chỉ chung $c_1$ với $B_1$. Điều này mâu thuẫn với tính tối đại của $B_1$.
:::

::: solution exr:kcon-closed-ears
Theo @prop:conn-bridge-cycle, một đồ thị liên thông không có cầu đúng khi mọi cạnh nằm trên một chu trình. Cho $H$ liên thông không có cầu. Các cạnh của một tai $P$ từ $a$ đến $b$ nằm trên chu trình mà $P$ tạo thành cùng với một đường đi từ $b$ đến $a$ trong $H$, và một tai đóng là một chu trình. Vậy thêm các tai và các tai đóng giữ đồ thị liên thông và không có cầu.

Ngược lại, cho $G$ là 2-liên thông cạnh. Lấy một đồ thị con lớn nhất $H$ có một phân tích tai đóng, vốn tồn tại vì mỗi cạnh nằm trên một chu trình. Một cạnh của $G$ giữa hai đỉnh của $H$ thì nằm trong $H$. Nếu $V(H) \ne V(G)$, lấy một cạnh $uv$ với $u \in H$ và $v \notin H$. Nó không phải là một cầu, nên $G - uv$ có một đường đi từ $v$ đến $u$. Đi theo nó đến đỉnh đầu tiên $w$ của nó trong $H$. Thêm $uv$ vào phía trước, ta được một tai nếu $w \ne u$, và một tai đóng nếu $w = u$. Điều này mâu thuẫn với cách chọn $H$.
:::

::: solution exr:kcon-robbins
Cho $uv$ là một cầu, được định hướng từ $u$ đến $v$, và cho $C$ là thành phần liên thông của $G - uv$ chứa $v$. Cung duy nhất giữa $C$ và phần còn lại đi vào $C$, nên không đường đi có hướng nào rời khỏi $C$.

Ngược lại, lấy một phân tích tai đóng theo @thm:kcon-closed-ears. Định hướng $P_0$ vòng quanh chu trình, và mỗi tai hay tai đóng sau đó thành một đường đi có hướng từ đầu này đến đầu kia. Nếu $H$ liên thông mạnh và $P$ là một tai từ $a$ đến $b$, mỗi đỉnh trong của $P$ đến được từ $a$ và đến được $b$ dọc theo $P$. Vậy $H \cup P$ liên thông mạnh.
:::

::: solution exr:kcon-halin-two
Lấy một phân tích tai $P_0, \dots, P_k$. Nếu $k = 0$, thì $G$ là một chu trình. Nếu $k \ge 1$ và $P_k$ là một cạnh $e$, thì $P_0, \dots, P_{k-1}$ là một phân tích tai của $G - e$, nên đồ thị này 2-liên thông. Vậy $P_k$ có một đỉnh trong, và đỉnh đó có bậc 2.
:::

::: solution exr:kcon-edge-mader
Đồ thị $H$ được chọn có $n_H \ge 2$, vì $K_1$ không thỏa điều kiện. Giả sử một lát cắt cạnh $[X, \overline{X}]$ của $H$ có nhiều nhất $k - 1$ cạnh. Các đồ thị con cảm sinh bởi $X$ và bởi $\overline{X}$ có ít đỉnh hơn $H$, nên chúng không thỏa điều kiện. Khi đó
$$ m_H \le (k - 1)(\lvert X \rvert - 1) + (k - 1)(\lvert \overline{X} \rvert - 1) + (k - 1) = (k - 1)(n_H - 1) , $$
mâu thuẫn. Bậc trung bình ít nhất $2k - 2$ cho $m \ge (k - 1)n > (k - 1)(n - 1)$. Con số này khoảng một nửa của $4k$ trong @thm:kcon-mader.
:::

::: solution exr:kcon-whitney-sharp
Cho $H_1$ và $H_2$ là các bản sao của $K_{c+1}$. Chọn các đỉnh $x_1, \dots, x_b$ của $H_1$ và $u_1, \dots, u_a$ của $H_2$. Thêm các cạnh $x_iu_i$ với $i \le a$ và $x_iu_a$ với $a < i \le b$. Vì $b \le c$, một đỉnh nào đó của $H_1$ giữ nguyên bậc $c$, nên $\delta = c$. Tập $\{u_1, \dots, u_a\}$ là tập tách, và $b$ cạnh mới tạo thành một lát cắt cạnh, nên $\kappa \le a$ và $\kappa' \le b$. Một tập gồm ít hơn $a$ đỉnh, hay gồm ít hơn $b \le c$ cạnh, giữ cả hai bản sao liên thông và bỏ sót một trong các cạnh $x_iu_i$ với $i \le a$, hoặc một cạnh mới. Vậy $\kappa = a$ và $\kappa' = b$.
:::

::: solution exr:kcon-fewer-pairs
Số cục bộ của mọi cặp không kề nhau ít nhất là $k$. Cho $S$ là một tập tách có $k$ đỉnh, và $i$ là chỉ số nhỏ nhất với $v_i \notin S$, nên $i \le k + 1$. Một đỉnh $w$ trong một thành phần liên thông khác của $G - S$ có chỉ số lớn hơn $i$, không kề với $v_i$, và có $\kappa(v_i, w) \le k$.

Trong `Kappa`, biến `best` không bao giờ xuống dưới $k$. Đổi vòng lặp ngoài thành `for s := 0; s < n && s <= best; s++`, trong đó `s` đại diện cho $v_{s+1}$. Vòng lặp đến $s = i - 1$, và khi đó `best` trở thành $k$, nên nó dừng sau $s = k$. Nó chạy `Local` nhiều nhất $(k + 1)n$ lần.
:::

::: solution exr:kcon-konig-menger
Trong một đồ thị hai phía với hai phía $A$ và $B$, các đường đi $A$-$B$ là các cạnh. Các đường đi $A$-$B$ rời nhau tạo thành một cặp ghép, và một tập tách $A$ khỏi $B$ là một phủ đỉnh. Vậy phần thứ nhất của @thm:kcon-menger chính là định lý König.

Với định lý Hall, cho $C$ là một phủ đỉnh và $S = A \setminus C$. Khi đó $N(S) \subseteq C \cap B$, nên $\lvert C \rvert \ge \lvert A \rvert - \lvert S \rvert + \lvert N(S) \rvert \ge \lvert A \rvert$ dưới điều kiện Hall. Định lý König cho một cặp ghép có $\lvert A \rvert$ cạnh.
:::

::: solution exr:kcon-goring-directed
Bước nâng từ $D/e$ lên $D$ thất bại. Một đường đi có hướng có thể đi vào $v_e$ bằng một cung đi vào $y$ và rời đi bằng một cung đi ra từ $x$. Khi đó trong $D$ nó cần một cung từ $y$ đến $x$, và có thể không có cung nào như vậy.

Dựng $D'$: tách mỗi đỉnh $v$ thành $v^{-}$ và $v^{+}$ với cung $v^{-}v^{+}$, và biến mỗi cung $uv$ thành $u^{+}v^{-}$. Thêm $s$ với các cung $sa^{-}$ cho $a \in A$, và $t$ với các cung $b^{+}t$ cho $b \in B$. Chỉ có cung $v^{-}v^{+}$ rời $v^{-}$ hoặc đi vào $v^{+}$. Vậy các đường đi rời cung từ $s$ đến $t$ đi qua các tập đỉnh rời nhau, và cho các đường đi $A$-$B$ có hướng rời nhau trong $D$.

Theo @thm:kcon-menger-directed, một tập $F$ có số cung bằng số lớn nhất các đường đi này gặp mọi đường đi từ $s$ đến $t$. Thay $v^{-}v^{+}$ bằng $v$, $u^{+}v^{-}$ bằng $u$, $sa^{-}$ bằng $a$ và $b^{+}t$ bằng $b$. Một đường đi $A$-$B$ có hướng của $D$ cho một đường đi của $D'$ từ $s$ đến $t$. Nó dùng một cung của $F$, nên nó đi qua đỉnh thay cho cung này. Vậy tập mới tách $A$ khỏi $B$.
:::

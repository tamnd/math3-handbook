---
title: "Bậc lớn hơn với r phần"
source: content/D7-extremal-combinatorics/01-turan-stability/03-tstb-majorization.md
source_hash: "88df7aab"
translator: agent
reviewed_by: ""
---

Phép đối xứng hóa Zykov chứng minh định lý Turán bằng cách thay đổi một đồ thị từng bước một (@sec:tur-more-proofs). Có một cách thứ hai để đi từ một đồ thị không chứa $K_{r+1}$ đến một đồ thị $r$-phần. Erdős tìm ra cách này, và nó chỉ cần một lượt đi qua các đỉnh. Tập đỉnh vẫn như cũ, và không bậc nào nhỏ đi. @thm:tstb-furedi và @thm:tstb-stability có được từ cách này.

Cho $G$ và $H$ là các đồ thị trên cùng tập đỉnh $V$. Ta nói $H$ trội hơn $G$ về bậc, và gọi đây là **tính trội về bậc** (degree majorization), nếu $d_H(v) \ge d_G(v)$ với mỗi $v \in V$. Điều kiện này so sánh bậc của mỗi đỉnh trong hai đồ thị. Nó không nói gì về việc một cạnh của $G$ có là cạnh của $H$ hay không.

## Cách dựng

Cho $G$ là một đồ thị không chứa $K_{r+1}$. Ta chọn một đỉnh $x_1$ có bậc lớn nhất. Các đỉnh không kề với $x_1$, cùng với $x_1$, tạo thành phần thứ nhất $V_1$. Sau đó ta tiếp tục theo cùng cách đó bên trong lân cận $N(x_1)$, nơi chỉ tính các cạnh nằm bên trong $N(x_1)$. @fig:tstb-majorization cho thấy ba bước.

::: figure fig:tstb-majorization {fig=d7-tstb-majorization width=1}
Cách dựng trên một đồ thị có 9 đỉnh, 22 cạnh và không chứa $K_4$. Chấm lớn trong mỗi bước là đỉnh $x_i$ có bậc lớn nhất trong đồ thị còn lại. Tập được tô nền là phần mới $V_i$: đỉnh $x_i$ và mọi đỉnh không kề với nó trong đồ thị này. (a) Đỉnh $x_1$ có bậc 6, nên $V_1$ có 3 đỉnh. (b) Trong $N(x_1)$, đỉnh $x_2$ có bậc 3. (c) Phần còn lại không có cạnh nào và là phần cuối cùng. Trong $V_1$ và trong $V_2$, mỗi phần có một cạnh, được vẽ sẫm.
:::

Viết bằng công thức, cho $U_0 = V$. Nếu $U_{i-1}$ khác rỗng, cho $x_i$ là một đỉnh có bậc lớn nhất trong đồ thị con cảm sinh $G[U_{i-1}]$, và cho
$$ U_i = U_{i-1} \cap N(x_i) , \qquad V_i = U_{i-1} \setminus U_i . $$ {#eq:tstb-parts}
Ta dừng khi $U_i$ rỗng. Đỉnh $x_i$ nằm trong $V_i$, nên quá trình này kết thúc. Mỗi $x_j$ với $j > i$ nằm trong $U_i \subseteq N(x_i)$, nên $x_1, x_2, \dots$ đôi một kề nhau. Vì $G$ không chứa $K_{r+1}$, có nhiều nhất $r$ phần.

Mỗi đỉnh $v \in V_i$ có nhiều nhất $\lvert U_i \rvert$ láng giềng trong $U_{i-1}$, vì $x_i$ có đúng $\lvert U_i \rvert$ láng giềng ở đó và có bậc lớn nhất ở đó:
$$ \lvert N(v) \cap U_{i-1} \rvert \le \lvert U_i \rvert \qquad (v \in V_i) . $$ {#eq:tstb-greedy}
Bất đẳng thức này là tất cả những gì ta cần trong các chứng minh tiếp theo.

::: theorem thm:tstb-degree-majorization (Tính trội về bậc, Erdős)
Cho $r \ge 1$, và cho $G$ là một đồ thị trên một tập đỉnh hữu hạn $V$ và không chứa $K_{r+1}$. Cho $H$ là đồ thị đa phần đầy đủ với các phần $V_1, V_2, \dots$ của @eq:tstb-parts. Khi đó $H$ là đồ thị $r$-phần, và $d_H(v) \ge d_G(v)$ với mỗi $v \in V$. Nếu $d_H(v) = d_G(v)$ với mọi $v \in V$ thì $H = G$.
:::

::: proof
Có nhiều nhất $r$ phần, nên $H$ là đồ thị $r$-phần. Cho $v \in V_i$ và $n = \lvert V \rvert$. Các láng giềng của $v$ trong $G$ nằm trong $U_{i-1}$ hoặc nằm ngoài $U_{i-1}$. Theo @eq:tstb-greedy
$$ d_G(v) \le \lvert U_i \rvert + (n - \lvert U_{i-1} \rvert) = n - \lvert V_i \rvert = d_H(v) . $$ {#eq:tstb-majorize}
Giả sử có đẳng thức với mọi $v$. Khi đó mỗi $v \in V_i$ kề trong $G$ với mọi đỉnh nằm ngoài $U_{i-1}$, tức là với mọi đỉnh của $V_1, \dots, V_{i-1}$. Điều này đúng với mỗi $i$, nên hai đỉnh bất kỳ thuộc hai phần khác nhau đều kề nhau trong $G$. Vậy $H$ là một đồ thị con của $G$. Các bậc là như nhau, và do đó $H = G$.
:::

## Trở lại định lý Turán

Số cạnh bằng một nửa tổng các bậc. Vậy định lý này cho một chứng minh mới của @thm:tur-turan và @thm:tur-turan-unique cùng một lúc. Cho $G$ có $n$ đỉnh và không chứa $K_{r+1}$, và cho $H$ là đồ thị của định lý. Theo bổ đề bắt tay (@thm:handshake)
$$ e(G) = \frac{1}{2} \sum_v d_G(v) \le \frac{1}{2} \sum_v d_H(v) = e(H) \le t_r(n) . $$ {#eq:tstb-turan-again}
Bước cuối là phần 3 của @prop:tur-edge-count: đồ thị Turán có nhiều cạnh nhất trong các đồ thị $r$-phần đầy đủ trên $n$ đỉnh, kể cả khi cho phép các phần rỗng. Nếu $e(G) = t_r(n)$ thì cả hai bất đẳng thức đều là đẳng thức. Đẳng thức thứ nhất cho $d_G(v) = d_H(v)$ với mọi $v$, nên $G = H$. Đẳng thức thứ hai cho $H \cong T_r(n)$, vì mọi đồ thị $r$-phần đầy đủ khác đều có ít cạnh hơn.

::: example ex:tstb-majorize-pentagon (Chu trình 5 đỉnh)
Cho $G$ là chu trình 5 đỉnh $1, 2, 3, 4, 5$ và $r = 2$. Mọi bậc đều là 2. Với $x_1 = 1$ ta được $U_1 = \{2, 5\}$ và $V_1 = \{1, 3, 4\}$. Đồ thị trên $\{2, 5\}$ không có cạnh nào, nên $V_2 = \{2, 5\}$. Đồ thị $H$ là $K_{3,2}$ với các bậc $2, 3, 2, 2, 3$ tại các đỉnh $1, \dots, 5$. Nó có 6 cạnh, nhiều hơn $G$ một cạnh. Cạnh $34$ của $G$ không phải là cạnh của $H$, và $H$ có các cạnh mới $24$ và $35$.
:::

::: pitfall pit:tstb-not-subgraph (Bậc lớn hơn, nhưng không phải thêm cạnh ở cùng những chỗ đó)
Định lý không nói rằng $G$ là một đồ thị con của $H$. Trong @ex:tstb-majorize-pentagon, điều này là không thể, vì $H$ là đồ thị hai phía còn $G$ thì không. Các cạnh của $G$ nằm bên trong các phần không có trong $H$. Mục tiếp theo đếm chúng.
:::

::: check chk:tstb-majorization
1. Thực hiện cách dựng với $r = 2$ trên đường đi có các đỉnh $a, b, c, d$ theo thứ tự này và $x_1 = b$. Đồ thị $H$ là gì?
2. Với $r = 1$, @thm:tstb-degree-majorization nói gì?
3. Cho $G$ không chứa $K_{r+1}$ và có bậc lớn nhất $\Delta$. Phần $V_1$ có bao nhiêu đỉnh? Kết luận rằng một đồ thị có $n$ đỉnh và không có tam giác có nhiều nhất $\Delta(n - \Delta)$ cạnh.
:::

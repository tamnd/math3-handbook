---
title: "Ma trận unimodular hoàn toàn"
source: content/C7-combinatorial-optimization/07-total-unimodularity/03-tuni-unimodular.md
source_hash: "89838ab8"
translator: agent
reviewed_by: ""
---

Trong @ex:tuni-by-hand, góc nguyên vì định thức là $-1$. Quy tắc Cramer giải thích điều này: với một hệ $Bz = d$ có dữ liệu nguyên, mỗi phần tử của nghiệm là một số nguyên chia cho $\det B$ (@cor:cramer). Nếu $\det B = \pm 1$, thì mọi phần tử đều nguyên. Những hàng nào có dấu bằng tại góc tốt nhất thì tùy vào chi phí. Vì vậy ta đòi hỏi nhiều hơn: *mọi* ma trận con vuông đều phải có tính chất tốt như vậy.

## Định nghĩa

::: definition def:tuni-tu (Ma trận unimodular hoàn toàn)
Một **ma trận unimodular hoàn toàn** (totally unimodular matrix) là một ma trận mà định thức của mỗi ma trận con vuông là $0$, $1$ hoặc $-1$.
:::

Một ma trận con vuông được cho bởi một số hàng và cũng chừng ấy cột. Các hàng và cột này không cần nằm cạnh nhau. @fig:tuni-minors cho thấy bốn ma trận con như thế. Các ma trận con có một hàng chính là các phần tử. Vậy mọi phần tử của một ma trận unimodular hoàn toàn là $0$, $1$ hoặc $-1$.

::: figure fig:tuni-minors {fig=c7-tuni-minors width=0.95}
Bốn ma trận con của cùng một ma trận, với các định thức $1$, $0$, $-1$ và $-2$. Ma trận con cuối cùng gồm các hàng và các cột 1, 2, 3, và nó cho thấy ma trận này không unimodular hoàn toàn.
:::

::: example ex:tuni-triangle-matrix (Tam giác)
Cho một tam giác có các đỉnh 1, 2, 3 và các cạnh 12, 13, 23. Ma trận có một hàng cho mỗi đỉnh và một cột cho mỗi cạnh là
$$ B = \begin{pmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix}, \qquad \det B = 1 \cdot (0 - 1) - 1 \cdot (1 - 0) + 0 = -2 . $$
Mọi ma trận con nhỏ hơn có định thức $0, 1, -1$. Ma trận $B$ là ma trận con (d) của hình. Hệ phương trình $Bz = (1, 1, 1)$ có nghiệm $(\frac12, \frac12, \frac12)$.
:::

Phép kiểm tra theo định nghĩa là một vòng lặp qua mọi ma trận con vuông:

```go file=examples/C7/integer/matrix.go region=determinants
for k := 1; k <= min(m, n); k++ {
    for r := uint(1); r < 1<<m; r++ {
        for c := uint(1); c < 1<<n; c++ {
            if bits.OnesCount(r) != k || bits.OnesCount(c) != k {
                continue
            }
            if d := Det(Submatrix(a, members(r), members(c))); d < -1 || d > 1 {
                return false, members(r), members(c)
            }
        }
    }
}
return true, nil, nil
```

Một ma trận $m \times n$ với $m \le n$ có thể có hơn $2^m$ ma trận con vuông, nên cách này chỉ dùng được cho các ma trận nhỏ. Cũng vì lý do đó, ta muốn có những quy tắc tạo ra các ma trận unimodular hoàn toàn mới từ các ma trận đã biết.

::: lemma lem:tuni-operations (Các phép biến đổi giữ nguyên tính chất) {lean="none: Mathlib có phần lớn các kết quả này, dưới các tên Matrix.IsTotallyUnimodular.transpose, .submatrix, .reindex và Matrix.fromRows_one_isTotallyUnimodular_iff"}
Cho $A$ là một ma trận unimodular hoàn toàn. Khi đó mỗi ma trận sau đây cũng unimodular hoàn toàn:

1. ma trận chuyển vị của $A$, và $A$ sau một hoán vị các hàng hoặc các cột của nó;
2. $A$ sau khi một hàng hoặc một cột bị xóa, hoặc được lặp lại, hoặc được nhân với $-1$;
3. $A$ có thêm một hàng hoặc một cột mới bằng 0, hoặc một hàng hoặc một cột mới có một phần tử duy nhất bằng $1$ hoặc $-1$ và ngoài ra toàn số không.
:::

::: proof
Gọi $C$ là một ma trận con vuông của ma trận mới. Ta so sánh nó với một ma trận con của $A$.

*Phần 1.* Chuyển vị của một ma trận vuông có cùng định thức, và một hoán vị các hàng hoặc các cột chỉ có thể đổi dấu định thức.

*Phần 2.* Nếu ta xóa một hàng, thì $C$ là một ma trận con của $A$. Nếu $C$ chứa hai bản sao của một hàng, thì $\det C = 0$. Nếu nó chứa một bản sao, thì nó là một ma trận con của $A$, sai khác thứ tự các hàng. Thừa số $-1$ chỉ có thể đổi dấu của $\det C$. Theo phần 1, với các cột cũng vậy.

*Phần 3.* Nếu $C$ không gặp hàng mới, thì nó là một ma trận con của $A$. Nếu nó gặp hàng mới chỉ ở các số không, thì $\det C = 0$. Trong trường hợp còn lại, $C$ chứa phần tử $\pm 1$ của hàng này. Ta khai triển theo hàng này (@prop:cofactor-expansion): $\det C$ là $\pm \det C'$, trong đó $C'$ là một ma trận con của $A$, hoặc là $\pm 1$ nếu $C$ chỉ có một hàng. Với các cột, hãy dùng phần 1.
:::

Vậy nếu $A$ unimodular hoàn toàn, thì $(A, I)$, ma trận $\binom{A}{-I}$ và ma trận $\binom{A}{-A}$ cũng thế. Với ma trận cuối, ta lặp lại mọi hàng và nhân các bản sao với $-1$. Các bài toán quy hoạch tuyến tính cần đúng những ma trận ghép như vậy: dấu của các ẩn, các cận và các phương trình là những hàng thêm vào.

## Mọi góc đều nguyên

::: lemma lem:tuni-integral (Các hệ unimodular hoàn toàn) {lean="none: Mathlib không có các mặt của một hệ bất đẳng thức"}
Cho $M$ là một ma trận unimodular hoàn toàn cỡ $m \times n$ và $d \in \mathbb{Z}^m$. Khi đó tập đa diện $\{x \in \mathbb{R}^n : Mx \le d\}$ là nguyên.
:::

::: proof
Gọi $F$ là một mặt cực tiểu. Theo @thm:pldy-faces, có một tập $I$ các hàng với $F = \{x : M_I x = d_I\}$. Ta phải tìm một điểm nguyên trong $F$. Gọi $r$ là hạng của $M_I$. Nếu $r = 0$, thì $M_I$ chỉ có các hàng bằng không, hoặc $I$ rỗng. Vì $F$ khác rỗng, mọi phần tử của $d_I$ là 0, và $x = 0$ thuộc $F$.

Giả sử $r \ge 1$. Chọn $r$ hàng độc lập tuyến tính $R \subseteq I$. Các phương trình khác của $M_I x = d_I$ là hệ quả của các phương trình của $R$, vì $F$ khác rỗng. Ma trận $M_R$ có hạng $r$, nên nó có $r$ cột độc lập tuyến tính $J$. Gọi $B$ là ma trận con vuông với các hàng $R$ và các cột $J$. Khi đó $\det B \neq 0$, nên $\det B = \pm 1$. Theo @cor:cramer, hệ $Bz = d_R$ có một nghiệm $z$ với các phần tử nguyên, vì các tử số là định thức của các ma trận nguyên. Đặt $x_j = z_j$ với $j \in J$ và $x_j = 0$ trong trường hợp còn lại. Khi đó $M_R x = d_R$, nên $x$ là một điểm nguyên của $F$.
:::

Điều ngược lại sai nếu chỉ có một vế phải: một tập đa diện có thể nguyên nhờ may mắn. Nhưng nếu hệ cho một tập đa diện nguyên với *mọi* vế phải nguyên, thì ma trận phải unimodular hoàn toàn. Đó là định lý Hoffman và Kruskal [@hoffmankruskal1956].

::: theorem thm:tuni-hoffman-kruskal (Hoffman và Kruskal) {lean="none: Mathlib có định nghĩa unimodular hoàn toàn, nhưng không có tập đa diện của một hệ bất đẳng thức"}
Cho $A$ là một ma trận nguyên cỡ $m \times n$. Khi đó $A$ unimodular hoàn toàn khi và chỉ khi tập đa diện $\{x \in \mathbb{R}^n : Ax \le b, \ x \ge 0\}$ là nguyên với mỗi $b \in \mathbb{Z}^m$.
:::

::: proof
Giả sử $A$ unimodular hoàn toàn. Tập đa diện này có hệ $Mx \le d$ với $M = \binom{A}{-I}$ và $d = \binom{b}{0}$. Ma trận $M$ unimodular hoàn toàn theo @lem:tuni-operations. Vậy tập đa diện là nguyên theo @lem:tuni-integral.

Bây giờ giả sử $A$ không unimodular hoàn toàn. Ta tìm một vế phải sao cho tập đa diện có một góc không nguyên. Có một ma trận con vuông $B$ với các hàng $R$, các cột $J$ và $\lvert \det B \rvert \ge 2$. Gọi $k$ là số hàng của nó. Nếu $B^{-1}$ chỉ có các phần tử nguyên, thì $\det B \cdot \det B^{-1} = 1$ là tích của hai số nguyên, và $\det B$ phải là $\pm 1$. Vậy có một cột $B^{-1}e_i$ không nguyên. Chọn một số nguyên $t \ge 0$ đủ lớn để
$$ z = B^{-1}e_i + (t, t, \dots, t) $$
không có phần tử âm nào. Vectơ $z$ không nguyên, nhưng $Bz = e_i + B(t, \dots, t)$ thì nguyên.

Xác định $\bar x$ bằng $\bar x_j = z_j$ với $j \in J$ và $\bar x_j = 0$ với các cột khác. Xác định $b$ bằng $b_l = a_l \bar x$ với các hàng $l \in R$ và $b_l = \lceil a_l \bar x \rceil$ với các hàng khác. Với $l \in R$, số $a_l \bar x$ là một phần tử của $Bz$. Vậy $b$ là một vectơ nguyên, và $\bar x$ là một điểm của $P = \{x : Ax \le b, \ x \ge 0\}$.

Điểm $\bar x$ là một góc. Nó thỏa với dấu bằng $k$ hàng $a_l x \le b_l$ với $l \in R$ và $n - k$ hàng $x_j \ge 0$ với $j \notin J$. Chừng ấy là $n$ hàng độc lập tuyến tính: nếu $a_l x = 0$ với $l \in R$ và $x_j = 0$ với $j \notin J$, thì $B x_J = 0$ và do đó $x = 0$. Theo @prop:cvxs-extreme-active, điểm $\bar x$ là một góc. Theo @thm:pldy-faces, tập $\{\bar x\}$ là một mặt cực tiểu. Nó không chứa điểm nguyên nào, nên $P$ không nguyên.
:::

::: example ex:tuni-bad-side (Chứng minh trên áp dụng cho tam giác)
Cho $A = B$ là ma trận của @ex:tuni-triangle-matrix. Cột thứ nhất của $B^{-1}$ là $(\frac12, \frac12, -\frac12)$, và bạn có thể kiểm tra bằng một phép nhân. Với $t = 1$, ta được $z = (\frac32, \frac32, \frac12)$ và $b = Bz = (3, 2, 2)$. Vậy bài toán quy hoạch với các điều kiện $x_1 + x_2 \le 3$, $x_1 + x_3 \le 2$, $x_2 + x_3 \le 2$ và $x \ge 0$ có góc $(\frac32, \frac32, \frac12)$. Một nửa tổng của ba hàng cho $x_1 + x_2 + x_3 \le \frac72$. Đó là giá trị của góc này, còn các điểm nguyên chỉ đạt tới 3.
:::

## Câu trả lời nguyên ở cả hai bài toán

Các chi phí không xuất hiện trong định lý. Hệ quả sau đây là dạng mà ta dùng thường xuyên nhất.

::: corollary cor:tuni-both-integer (Nghiệm nguyên ở cả hai phía) {lean="none: cần định lý đối ngẫu và các mặt của một tập đa diện"}
Cho $A$ là một ma trận unimodular hoàn toàn, và cho bài toán
$$ \max cx \quad \text{với điều kiện} \quad Ax \le b, \quad x \ge 0 $$ {#eq:tuni-primal}
có giá trị tối ưu hữu hạn. Nếu $b$ có các phần tử nguyên, thì bài toán có một nghiệm tối ưu với các phần tử nguyên. Nếu $c$ có các phần tử nguyên, thì bài toán đối ngẫu của nó, $\min yb$ với điều kiện $yA \ge c$, $y \ge 0$, có một nghiệm tối ưu với các phần tử nguyên. Điều này vẫn đúng nếu một số hàng là phương trình hoặc có dấu $\ge$, nếu một số ẩn là tự do, và nếu có các cận $l_j \le x_j \le u_j$. Các cận thuộc về vế phải, nên chúng phải là số nguyên đối với khẳng định thứ nhất.
:::

::: proof
Viết lại bài toán thứ nhất thành $\max cx$ với điều kiện $Mx \le d$. Một hàng có dấu $\ge$ được nhân với $-1$, và một phương trình cho hai hàng $a_i$ và $-a_i$. Điều kiện về dấu của một ẩn hoặc một cận cho một hàng $\pm e_j$. Theo @lem:tuni-operations, ma trận $M$ unimodular hoàn toàn, và $d$ là một vectơ nguyên nếu $b$ và các cận nguyên. Tập các điểm tối ưu chứa một mặt cực tiểu (@cor:pldy-optimal-face), và mặt này chứa một điểm nguyên theo @lem:tuni-integral. Đó là khẳng định cho bài toán gốc.

Theo @prop:pldy-duality, bài toán đối ngẫu cũng có giá trị tối ưu hữu hạn. Các hàng của nó là các cột của $A$, vế phải của nó là $c$, và nó có các điều kiện cùng loại. Nếu có các cận, thì nó có thêm ẩn, mỗi cận một ẩn, và cột của các ẩn này là $\pm e_j$. Vậy ma trận của nó là chuyển vị của một ma trận unimodular hoàn toàn, và phần thứ nhất của chứng minh áp dụng được cho nó.
:::

Vậy với các ma trận này, điểm nguyên tốt nhất cũng tốt như điểm tốt nhất, và đặc trưng tốt của @prop:gopt-lp-certificate đúng với các chứng chỉ nguyên ở cả hai phía. Các định lý min-max của Mục 7.5 ra đời như thế.

::: pitfall pit:tuni-right-side (Vế phải phải nguyên)
Một ma trận unimodular hoàn toàn không giúp được gì nếu $b$ không phải là một vectơ nguyên. Bài toán $\max x$ với $x \le \frac12$ có ma trận $(1)$. Và một hàng thêm vào, chẳng hạn một giới hạn cho tổng tiền công, thường làm mất tính chất này.
:::

Làm sao thấy được rằng một ma trận unimodular hoàn toàn mà không cần mọi định thức của nó? Hai mục tiếp theo cho hai câu trả lời: một cách tô màu các hàng, và một cây nằm sau ma trận.

::: check chk:tuni-unimodular
1. Ma trận $\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$ có unimodular hoàn toàn không? Còn $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ thì sao?
2. Tìm $b \in \mathbb{Z}^2$ sao cho $\{x \ge 0 : x_1 + x_2 \le b_1, \ -x_1 + x_2 \le b_2\}$ có một góc không nguyên.
3. Cho $A$ là một ma trận unimodular hoàn toàn. Vì sao tập đa diện $\{x : Ax = b, \ 0 \le x \le u\}$ là nguyên với mọi vectơ nguyên $b$ và $u$?
4. Chứng minh của @lem:tuni-integral dùng giả thiết $d$ là một vectơ nguyên ở chỗ nào?
:::

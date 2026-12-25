---
title: "Khởi động phương pháp"
source: content/C4-optimization/05-linear-programming/05-lpsx-start.md
source_hash: "214ea000"
translator: agent
reviewed_by: ""
---

Phương pháp đơn hình cần một cơ sở chấp nhận được để khởi động. Với bài toán khẩu phần, ta đã tìm được một cơ sở bằng cách nhìn hình vẽ. Với một bài toán dạng $Ax \le b$ với $b \ge 0$, các biến bù cho một cơ sở, vì $x = 0$ chấp nhận được. Trong trường hợp tổng quát, ta không biết điểm chấp nhận được nào, và bài toán có thể không có điểm nào. Mục này tìm một cơ sở đầu tiên bằng cách giải một bài toán quy hoạch tuyến tính thứ hai, mà với nó điểm khởi đầu là hiển nhiên.

## Pha một

Nhân mỗi hàng của $Ax = b$ có $b_i < 0$ với $-1$. Việc này không đổi bài toán cũng như tập chấp nhận được của nó, và giờ $b \ge 0$. Thêm một biến giả $a_i \ge 0$ vào mỗi hàng, và cực tiểu hóa tổng của chúng:
$$ \text{cực tiểu hóa } \ \sum_{i=1}^m a_i \quad \text{với ràng buộc} \quad Ax + a = b , \quad x \ge 0 , \quad a \ge 0 . $$ {#eq:lpsx-phase-one}
Các cột của $a$ tạo thành ma trận đơn vị, nên các biến giả là một cơ sở, với nghiệm cơ sở chấp nhận được $x = 0$, $a = b$. Bài toán @eq:lpsx-phase-one là bài toán pha một.

::: proposition prop:lpsx-phase-one (Pha một) {lean="none: khẳng định nói về các lần chạy của phương pháp đơn hình, phương pháp chưa có phiên bản Lean trong Mathlib"}
Cho $b \ge 0$, và giải @eq:lpsx-phase-one bằng @alg:lpsx-tableau với quy tắc Bland, từ cơ sở của các biến giả. Phương pháp dừng với một cơ sở tối ưu, có giá trị $w^* \ge 0$, và với các nhân tử $y$.

1. Nếu $w^* = 0$, phần $x$ của điểm cuối cùng nằm trong $P = \{ x : Ax = b , \ x \ge 0 \}$.
2. Nếu $w^* > 0$, thì $P$ rỗng, và $u = -y$ thỏa mãn $A^{\mathsf T} u \ge 0$ và $\langle b, u \rangle = -w^* < 0$.
:::

::: proof
Chi phí của @eq:lpsx-phase-one không nhỏ hơn $0$, nên bước 3 của @alg:lpsx-tableau không bao giờ dừng phương pháp, và theo @thm:lpsx-bland nó dừng ở bước 1 với một cơ sở tối ưu. Nếu $x \in P$, thì $(x, 0)$ chấp nhận được đối với @eq:lpsx-phase-one với chi phí $0$, nên $w^* = 0$. Ngược lại, nếu $w^* = 0$, thì $a$ cuối cùng bằng $0$, và $Ax = b$, $x \ge 0$. Điều này chứng minh phần 1, và nó cho thấy $P$ rỗng khi $w^* > 0$.

Với phần 2, vectơ chi phí của @eq:lpsx-phase-one bằng $0$ trên các cột của $x$ và bằng $1$ trên các cột của $a$, và ma trận là $[A \mid I]$. Các chi phí rút gọn cuối cùng đều $\ge 0$. Trên cột $x_j$, điều này nói rằng $0 - (A^{\mathsf T} y)_j \ge 0$, nên $A^{\mathsf T} u \ge 0$. Chi phí cuối cùng là $w^* = \langle y, b \rangle$, như trong chứng minh của @prop:lpsx-cost-identity, nên $\langle b, u \rangle = -w^* < 0$.
:::

Phần 2 là hệ thứ hai của bổ đề Farkas (@thm:cvxs-farkas). Vậy pha một cho một chứng minh bằng tính toán của một nửa bổ đề, và khi dữ liệu là số hữu tỉ, nó cho một chứng chỉ hữu tỉ. Nếu một số hàng đã được nhân với $-1$ lúc đầu, các thành phần của $u$ ở những hàng đó cũng đổi dấu.

Ở cuối phần 1, một số biến giả vẫn có thể là biến cơ sở, với giá trị $0$. Lấy một $a_i$ như vậy ở hàng $r$ của bảng đơn hình. Nếu hàng đó có một phần tử khác không ở một cột $j$ nào đó của $A$, thực hiện phép xoay trên phần tử đó. Không cần phép thử tỉ số, vì $a_i = 0$ và phép xoay không dời gì cả; phần tử đó có thể âm. Nếu hàng bằng $0$ trên mọi cột của $A$, thì $w^{\mathsf T} A = 0$ với vectơ khác không $w = A_B^{-\mathsf T} e_r$, nên các hàng của $A$ phụ thuộc tuyến tính. Khi đó hàng $r$ của bảng đơn hình chỉ nói rằng $a_i = 0$, và ta xóa nó. Đây là cách pha một tìm ra hàng thừa của bài toán vận tải.

## Phương pháp hai pha

::: algorithm alg:lpsx-two-phase (Phương pháp hai pha) {lean="none: Mathlib không có phương pháp đơn hình, và một phiên bản Lean có chứng minh tính đúng đắn sẽ dài"}
Đầu vào: $A$, $b$ và $c$ của @eq:lpsx-standard, và một quy tắc xoay.
1. nhân mỗi hàng có $b_i < 0$ với $-1$
2. pha một: giải @eq:lpsx-phase-one bằng @alg:lpsx-tableau từ cơ sở của các biến giả
3. nếu $w^* > 0$: dừng, bài toán không chấp nhận được, với chứng chỉ $u$ của @prop:lpsx-phase-one
4. với mỗi biến giả vẫn còn là biến cơ sở:
    1. nếu hàng của nó có một phần tử khác không ở một cột của $A$: thực hiện phép xoay trên phần tử đó
    2. ngược lại: xóa hàng đó
5. xóa các cột của các biến giả, và tính hàng dưới cùng từ $c$ cho cơ sở hiện tại
6. pha hai: giải bài toán bằng @alg:lpsx-tableau từ cơ sở này
:::

**Phương pháp hai pha** là thuật toán này. Đoạn mã dựng bài toán pha một và đọc chứng chỉ khi pha một kết thúc với một giá trị dương:

```go file=examples/C4/simplex/simplex.go region=phase-one
aux := make([][]*big.Rat, m) // [A | I] with every b_i ≥ 0
rhs := make([]*big.Rat, m)
sign := make([]int, m)
for i := range A {
    sign[i] = 1
    if b[i].Sign() < 0 {
        sign[i] = -1
    }
    aux[i] = make([]*big.Rat, n+m)
    for j := 0; j < n; j++ {
        aux[i][j] = new(big.Rat).Mul(A[i][j], big.NewRat(int64(sign[i]), 1))
    }
    for k := 0; k < m; k++ {
        aux[i][n+k] = new(big.Rat)
    }
    aux[i][n+i].SetInt64(1)
    rhs[i] = new(big.Rat).Abs(b[i])
}
cost := make([]*big.Rat, n+m) // the sum of the artificial variables
basis := make([]int, m)
for j := range cost {
    cost[j] = new(big.Rat)
    if j >= n {
        cost[j].SetInt64(1)
        basis[j-n] = j
    }
}
t, _ := NewTableau(aux, rhs, cost, basis) // the artificial basis is feasible
t.Solve(rule, limit)
if t.Value().Sign() > 0 { // no x ≥ 0 has Ax = b
    y, _ := Prices(aux, cost, t.Basis)
    for i := range y {
        y[i].Mul(y[i], big.NewRat(int64(-sign[i]), 1))
    }
    return Infeasible, t, t.Pivots, y
}
```

Trên bài toán khẩu phần @eq:lpsx-diet-standard, pha một bắt đầu tại $x = 0$, nơi các biến giả bằng $4$, $3$ và $6$, với tổng $13$. Quy tắc Dantzig đưa $x_2$ vào, và phép thử tỉ số dừng nó tại $x_2 = 2$, nơi hàng thứ ba được thỏa mãn. Thêm hai phép xoay đưa tổng về $\frac15$ rồi về $0$, tại góc $(\frac32, \frac32)$. Pha hai bắt đầu tại đó với bảng đơn hình thứ hai của @fig:lpsx-tableau, và một phép xoay cho $(1, 2)$. @fig:lpsx-phase-one cho thấy đường đi. Phép kiểm `TestDietTwoPhase` kiểm tra số phép xoay, $3$ và $1$.

::: figure fig:lpsx-phase-one {fig=c4-lpsx-phase-one width=0.75}
Phương pháp hai pha trên bài toán khẩu phần. Pha một đi từ gốc tọa độ tới $(0, 2)$, tới $(\frac65, \frac85)$ và tới $(\frac32, \frac32)$, và tổng các biến giả giảm từ $13$ xuống $3$, xuống $\frac15$ và xuống $0$. Ba điểm đầu nằm ngoài miền. Sau đó pha hai thực hiện một phép xoay tới góc tối ưu $(1, 2)$.
:::

Giờ thêm ngân sách của Chương 1 vào bài toán khẩu phần, dưới dạng hàng thứ tư $3x_1 + 2x_2 + s_4 = 6$. Pha một kết thúc sau ba phép xoay với $w^* = 1$, và các nhân tử của nó cho
$$ u = (-1, -1, 0, 1) , \qquad A^{\mathsf T} u = (0, 0, 1, 1, 0, 1) \ge 0 , \qquad \langle b, u \rangle = -4 - 3 + 6 = -1 . $$
Đây là các nhân tử của chứng chỉ trong @sec:cvxs-farkas, sai khác dấu của các hàng. Chúng lại nói rằng hai nhu cầu đầu buộc $3x_1 + 2x_2 \ge 7$, trong khi ngân sách chỉ cho phép nhiều nhất $6$. Phép kiểm `TestBudgetInfeasible` kiểm tra chứng chỉ này.

::: corollary cor:lpsx-three-outcomes (Mọi bài toán quy hoạch tuyến tính đều được giải quyết) {lean="none: khẳng định nói về các lần chạy của phương pháp đơn hình, phương pháp chưa có phiên bản Lean trong Mathlib"}
Phương pháp hai pha với quy tắc Bland dừng sau hữu hạn phép xoay trên mọi bài toán @eq:lpsx-standard. Nó kết thúc theo đúng một trong ba cách: với một chứng chỉ rằng $P$ rỗng, với một tia trong $P$ dọc theo đó chi phí dần tới $-\infty$, hoặc với một nghiệm cơ sở chấp nhận được tối ưu.
:::

::: proof
Pha một dừng theo @prop:lpsx-phase-one. Nếu $w^* > 0$, bài toán không chấp nhận được. Nếu không, bước 4 cho một cơ sở chấp nhận được của bài toán đã xóa các hàng thừa, bài toán này có cùng tập chấp nhận được. Sau đó pha hai dừng theo @thm:lpsx-bland, ở bước 3 với tia của @prop:lpsx-unbounded hoặc ở bước 1 với một cơ sở tối ưu.
:::

Hệ quả này chứng minh lại cả hai phần của @thm:lpsx-fundamental, bằng một thuật toán: nếu $P$ không rỗng, pha một tìm được một nghiệm cơ sở chấp nhận được, và nếu $p^*$ hữu hạn, cực tiểu đạt được tại một nghiệm như vậy.

Một cách khởi động cũ hơn là phương pháp big-M. Nó giải một bài toán, với chi phí $\langle c, x \rangle + M \sum_i a_i$ cho một số $M$ lớn. Nếu $M$ đủ lớn, các biến giả bằng $0$ tại điểm tối ưu mỗi khi $P$ không rỗng và $p^*$ hữu hạn. Nhưng không ai biết trước $M$ phải lớn đến đâu, và trong số dấu phẩy động một $M$ lớn lấn át các chi phí thật và làm hỏng các chi phí rút gọn. Phương pháp hai pha không cần số nào như vậy, nên các chương trình dùng nó hoặc một biến thể của nó.

::: check chk:lpsx-start
Pha một của một bài toán kết thúc với $w^* = 0$, nhưng biến giả $a_2$ vẫn là biến cơ sở, ở một hàng có phần tử $0$ ở mọi cột của $A$. Điều này nói gì về các hàng của $A$? Phương pháp nên làm gì với hàng đó?
:::

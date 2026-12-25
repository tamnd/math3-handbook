---
title: "Phương pháp đơn hình"
source: content/C4-optimization/05-linear-programming/03-lpsx-simplex.md
source_hash: "4375f9d5"
translator: agent
reviewed_by: ""
---

Bắt đầu tại góc $(6, 0)$ của miền khẩu phần, nơi chi phí bằng $18$. Có hai cạnh đi ra từ góc đó: một cạnh dọc theo trục $x_2 = 0$ và một cạnh dọc theo đường thẳng $x_1 + 3x_2 = 6$. Dọc theo trục, chi phí tăng. Dọc theo đường thẳng, chi phí giảm, và nó tiếp tục giảm cho đến khi cạnh kết thúc tại góc $(\frac32, \frac32)$. Mục này biến một đường đi như vậy thành đại số, cho các bài toán ở số chiều bất kỳ.

## Chi phí rút gọn

Cố định một cơ sở chấp nhận được $B$ với nghiệm cơ sở chấp nhận được $x$. Mọi nghiệm $x'$ của $Ax' = b$ được xác định bởi các thành phần phi cơ sở của nó, vì $A_B x'_B = b - \sum_{j \in N} x'_j A_j$. Khi đó chi phí của $x'$ cũng là một hàm của các thành phần phi cơ sở, và các hệ số của nó là các chi phí rút gọn.

::: definition def:lpsx-reduced-cost (Chi phí rút gọn)
Cho $B$ là một cơ sở, và cho $y \in \mathbb{R}^m$ là nghiệm của $A_B^{\mathsf T} y = c_B$. **Chi phí rút gọn** của cột $j$ là
$$ \bar c_j = c_j - \langle y, A_j \rangle = c_j - \langle c_B, A_B^{-1} A_j \rangle . $$ {#eq:lpsx-reduced-cost}
Các số $y_i$ là các nhân tử đơn hình của $B$.
:::

::: lean def:lpsx-reduced-cost
:::

Chi phí rút gọn của các cột cơ sở bằng $0$, vì $\langle y, A_{B(i)} \rangle = (A_B^{\mathsf T} y)_i = c_{B(i)}$.

::: proposition prop:lpsx-cost-identity (Chi phí theo các biến phi cơ sở)
Cho $x$ là nghiệm cơ sở của $B$. Với mọi $x'$ thỏa $Ax' = b$,
$$ \langle c, x' \rangle = \langle c, x \rangle + \sum_{j \in N} \bar c_j x'_j . $$ {#eq:lpsx-cost-identity}
:::

::: proof
Vì $\bar c = c - A^{\mathsf T} y$ và $\bar c_B = 0$, ta có $\langle c, x' \rangle - \langle y, Ax' \rangle = \langle \bar c, x' \rangle = \sum_{j \in N} \bar c_j x'_j$. Ngoài ra $\langle y, Ax' \rangle = \langle y, b \rangle = \langle y, A_B x_B \rangle = \langle A_B^{\mathsf T} y, x_B \rangle = \langle c_B, x_B \rangle = \langle c, x \rangle$.
:::

::: lean prop:lpsx-cost-identity
:::

::: proposition prop:lpsx-optimality-test (Phép thử tối ưu)
Nếu $x$ là nghiệm cơ sở chấp nhận được của $B$ và $\bar c_j \ge 0$ với mọi $j$, thì $x$ là tối ưu.
:::

::: proof
Với $x' \in P$ mọi $x'_j \ge 0$, nên mỗi số hạng của tổng trong @eq:lpsx-cost-identity đều $\ge 0$, và $\langle c, x' \rangle \ge \langle c, x \rangle$.
:::

::: lean prop:lpsx-optimality-test
:::

Nếu có $\bar c_s < 0$, thì @eq:lpsx-cost-identity cho thấy chi phí giảm khi $x_s$ tăng từ $0$ và các biến phi cơ sở khác giữ nguyên ở $0$. Cho $d = A_B^{-1} A_s$. Các điểm với $x'_s = \theta$ và $x'_j = 0$ với các $j \in N$ khác là
$$ x'_B = x_B - \theta d , \qquad x'_s = \theta , \qquad \langle c, x' \rangle = \langle c, x \rangle + \theta \, \bar c_s . $$ {#eq:lpsx-edge}
Chúng còn nằm trong $P$ chừng nào $x_B - \theta d \ge 0$. Về mặt hình học, các điểm với $\theta \ge 0$ tạo thành một tia xuất phát từ $x$, dọc theo đó mọi ràng buộc $x_j = 0$, $j \in N$, $j \ne s$, vẫn tích cực. Đây là $n - m - 1$ ràng buộc độc lập, nên tia đi theo một cạnh của $P$ khi $x$ là một đỉnh có đúng $n - m$ thành phần bằng không.

::: proposition prop:lpsx-ratio-test (Phép thử tỉ số) {lean="none: chứng minh rằng danh sách mới là một cơ sở chấp nhận được cần đại số ma trận dài mà Mathlib không có"}
Cho $B$ là một cơ sở chấp nhận được, cho $\bar c_s < 0$, và cho $d = A_B^{-1} A_s$ có một thành phần dương. Cho
$$ \theta^* = \min \Big\{ \frac{x_{B(i)}}{d_i} : d_i > 0 \Big\} , $$ {#eq:lpsx-ratio}
và cho $r$ là một chỉ số tại đó cực tiểu đạt được. Khi đó danh sách $B'$ có $s$ ở vị trí của $B(r)$ là một cơ sở chấp nhận được. Nghiệm cơ sở của nó là điểm @eq:lpsx-edge với $\theta = \theta^*$, và chi phí của nó là $\langle c, x \rangle + \theta^* \bar c_s$, nhỏ hơn $\langle c, x \rangle$ nếu $\theta^* > 0$.
:::

::: proof
Các cột của $A_B$ là một cơ sở của $\mathbb{R}^m$, và $A_s = A_B d = \sum_i d_i A_{B(i)}$ với $d_r \ne 0$. Vậy $A_{B(r)}$ là một tổ hợp của $A_s$ và các cột khác của $B$, và các cột của $B'$ cũng sinh ra $\mathbb{R}^m$. Do đó $A_{B'}$ khả nghịch. Cho $x'$ là điểm @eq:lpsx-edge với $\theta = \theta^*$. Với $d_i \le 0$, $x'_{B(i)} = x_{B(i)} - \theta^* d_i \ge 0$. Với $d_i > 0$, $\theta^* \le x_{B(i)} / d_i$ cho $x'_{B(i)} \ge 0$, với dấu bằng khi $i = r$. Vậy $x' \ge 0$, $Ax' = b$, và $x'$ bằng $0$ ngoài $B'$. Theo @eq:lpsx-basic nó là nghiệm cơ sở của $B'$.
:::

Quy tắc @eq:lpsx-ratio là **phép thử tỉ số**. Nó chọn biến cơ sở $x_{B(r)}$ chạm $0$ đầu tiên khi $x_s$ tăng, và biến này ra khỏi cơ sở. Biến $x_s$ vào cơ sở. Nếu không có thành phần nào của $d$ dương, thì không có gì chặn đường đi.

::: proposition prop:lpsx-unbounded (Tính không bị chặn)
Cho $B$ là một cơ sở chấp nhận được, cho $\bar c_s < 0$, và cho $d = A_B^{-1} A_s \le 0$. Khi đó các điểm @eq:lpsx-edge nằm trong $P$ với mọi $\theta \ge 0$, và $p^* = -\infty$.
:::

::: proof
Với $d \le 0$ và $\theta \ge 0$, $x_B - \theta d \ge x_B \ge 0$, và chi phí $\langle c, x \rangle + \theta \bar c_s$ dần tới $-\infty$.
:::

::: lean prop:lpsx-unbounded
:::

Tia trong chứng minh là một chứng chỉ của tính không bị chặn: nó là một hướng $z$ với $Az = 0$, $z \ge 0$ và $\langle c, z \rangle < 0$.

## Bảng đơn hình

**Phương pháp đơn hình** lặp lại một bước: kiểm tra các chi phí rút gọn, chọn một cột vào $s$ với $\bar c_s < 0$, tìm hàng ra $r$ bằng phép thử tỉ số, và đổi chỗ. Mọi số mà bước này cần đều nằm trong một bảng.

::: definition def:lpsx-tableau (Bảng đơn hình)
**Bảng đơn hình** của một cơ sở chấp nhận được $B$ là mảng cỡ $(m + 1) \times (n + 1)$
$$ \begin{array}{c|c} A_B^{-1} A & A_B^{-1} b \\ \hline \bar c^{\mathsf T} & -\langle c_B, x_B \rangle \end{array} $$
Hàng $i$ của phần trên thuộc về biến cơ sở $x_{B(i)}$, và thành phần cuối của nó là giá trị của $x_{B(i)}$. Hàng dưới cùng chứa các chi phí rút gọn và, ở vị trí cuối, số đối của chi phí của $x$.
:::

::: lean def:lpsx-tableau
:::

Cột $j$ của phần trên là $A_B^{-1} A_j$, nên cột $s$ là vectơ $d$ của phép thử tỉ số, và các cột cơ sở tạo thành một ma trận đơn vị. Một phép xoay tại phần tử $(r, s)$ là một bước của phép khử Gauss-Jordan. Nó chia hàng $r$ cho $d_r$ và trừ các bội của hàng đó khỏi các hàng khác, kể cả hàng dưới cùng, để làm cho các phần tử khác của cột $s$ bằng không.

::: proposition prop:lpsx-pivot (Một phép xoay cho bảng tiếp theo) {lean="none: chứng minh rằng phép xoay cho bảng mới cần đại số dài về các phép biến đổi hàng"}
Cho $B'$ là cơ sở của @prop:lpsx-ratio-test. Phép xoay tại phần tử $(r, s)$ biến bảng của $B$ thành bảng của $B'$.
:::

::: proof
Các phép biến đổi hàng nhân phần trên từ bên trái với một ma trận khả nghịch $E$, nên phần trên mới là $M [A \mid b]$ với $M = E A_B^{-1}$ khả nghịch. Trong đó các cột của $B'$ là các vectơ đơn vị, theo thứ tự của $B'$, nên $M A_{B'} = I$ và $M = A_{B'}^{-1}$. Hàng dưới cùng ban đầu là $[c^{\mathsf T} - y^{\mathsf T} A \mid -\langle y, b \rangle]$, và phép xoay trừ đi một bội của một tổ hợp các hàng của $[A \mid b]$. Vậy nó vẫn có dạng $[c^{\mathsf T} - y'^{\mathsf T} A \mid -\langle y', b \rangle]$ với một $y'$ nào đó. Các thành phần của nó trong các cột của $B'$ bằng $0$, nên $A_{B'}^{\mathsf T} y' = c_{B'}$. Điều này làm cho $y'$ là vectơ các nhân tử đơn hình của $B'$, và $\langle y', b \rangle = \langle c_{B'}, x'_{B'} \rangle$ như trong chứng minh của @prop:lpsx-cost-identity.
:::

Quy tắc chọn $s$ được gọi là quy tắc xoay. Quy tắc Dantzig lấy cột có chi phí rút gọn âm nhất. Đó là quy tắc giảm dốc nhất tính trên một đơn vị của $x_s$. Quy tắc Bland của @sec:lpsx-degeneracy lấy cột đầu tiên có chi phí rút gọn âm.

::: algorithm alg:lpsx-tableau (Phương pháp đơn hình dạng bảng) {lean="none: Mathlib không có phương pháp đơn hình, và một phiên bản Lean có chứng minh tính đúng đắn sẽ dài"}
Đầu vào: bảng của một cơ sở chấp nhận được $B$, và một quy tắc xoay.
1. nếu $\bar c_j \ge 0$ với mọi $j$: dừng, $x$ là tối ưu
2. chọn $s$ với $\bar c_s < 0$ theo quy tắc xoay
3. nếu cột $s$ không có phần tử dương nào ở phần trên: dừng, $p^* = -\infty$
4. chọn $r$ bằng phép thử tỉ số @eq:lpsx-ratio; khi nhiều hàng cùng đạt tỉ số nhỏ nhất, lấy hàng có biến cơ sở mang chỉ số nhỏ nhất
5. xoay tại $(r, s)$, đặt $B(r) \leftarrow s$, và quay lại bước 1
:::

Gói `simplex` lưu bảng bằng số học hữu tỉ chính xác, với kiểu `big.Rat` của Go, để các phép kiểm có thể kiểm tra từng phần tử. Phép xoay của bước 5:

```go file=examples/C4/simplex/simplex.go region=pivot
p := new(big.Rat).Inv(t.T[r][s])
for j := range t.T[r] {
    t.T[r][j].Mul(t.T[r][j], p) // row r divided by the pivot
}
clear := func(row []*big.Rat) { // row − row[s] · (row r)
    f := new(big.Rat).Set(row[s])
    if f.Sign() == 0 {
        return
    }
    for j := range row {
        row[j].Sub(row[j], new(big.Rat).Mul(f, t.T[r][j]))
    }
}
for i := range t.T {
    if i != r {
        clear(t.T[i])
    }
}
clear(t.R)
t.Basis[r] = s
t.Pivots++
```

Cách chọn cột vào theo hai quy tắc, và phép thử tỉ số:

```go file=examples/C4/simplex/simplex.go region=entering
s := -1
for j := 0; j < len(t.R)-1; j++ {
    if t.R[j].Sign() >= 0 {
        continue
    }
    if rule == Bland {
        return j // the first negative reduced cost
    }
    if s < 0 || t.R[j].Cmp(t.R[s]) < 0 {
        s = j // the most negative reduced cost
    }
}
return s
```

```go file=examples/C4/simplex/simplex.go region=ratio-test
n := len(t.R) - 1
r := -1
var best *big.Rat
for i := range t.T {
    if t.T[i][s].Sign() <= 0 {
        continue
    }
    ratio := new(big.Rat).Quo(t.T[i][n], t.T[i][s]) // how far x_s can rise before x_Basis[i] reaches 0
    if r < 0 || ratio.Cmp(best) < 0 || (ratio.Cmp(best) == 0 && t.Basis[i] < t.Basis[r]) {
        r, best = i, ratio
    }
}
return r
```

## Bài toán khẩu phần bằng bảng đơn hình

Bắt đầu từ cơ sở $x_1, s_1, s_2$ của góc $(6, 0)$. Bảng của nó, với các cột $x_1, x_2, s_1, s_2, s_3$, là
$$ \begin{array}{c|ccccc|c} & x_1 & x_2 & s_1 & s_2 & s_3 & \\ \hline x_1 & 1 & 3 & 0 & 0 & -1 & 6 \\ s_1 & 0 & 5 & 1 & 0 & -2 & 8 \\ s_2 & 0 & 2 & 0 & 1 & -1 & 3 \\ \hline & 0 & -7 & 0 & 0 & 3 & -18 \end{array} $$
Chi phí rút gọn của $x_2$ là $-7$: mỗi đơn vị của thức ăn thứ hai làm chi phí giảm $7$, trong khi $x_1$, $s_1$ và $s_2$ điều chỉnh để giữ các phương trình và $s_3$ giữ nguyên ở $0$. Vậy $x_2$ vào cơ sở. Các tỉ số trong cột của nó là $6/3 = 2$, $8/5$ và $3/2$. Tỉ số nhỏ nhất là $\frac32$, ở hàng của $s_2$, nên $s_2$ ra khỏi cơ sở, và nhu cầu thứ hai trở thành vừa đủ. Phép xoay cho góc $(\frac32, \frac32)$ với chi phí $18 - 7 \cdot \frac32 = \frac{15}2$. Trong bảng mới chỉ có $s_3$ có chi phí rút gọn âm, $-\frac12$. Các tỉ số của nó là $3$ và $1$, nên $s_1$ ra khỏi cơ sở, và đường đi kết thúc tại $(1, 2)$ với chi phí $7$. Hàng dưới cùng cuối cùng là $(0, 0, 1, 1, 0 \mid -7)$, không có thành phần âm nào. @fig:lpsx-tableau cho thấy ba bảng.

::: figure fig:lpsx-tableau {fig=c4-lpsx-tableau width=0.95}
Ba bảng đơn hình của bài toán khẩu phần, từ góc $(6, 0)$ có chi phí $18$ qua $(\frac32, \frac32)$ có chi phí $\frac{15}2$ đến $(1, 2)$ có chi phí $7$. Mỗi bảng có một hàng cho mỗi biến cơ sở và hàng các chi phí rút gọn ở dưới cùng. Các phần tử trục được đóng khung: $2$ trong cột của $x_2$ và $\frac12$ trong cột của $s_3$. Hàng dưới cùng cuối cùng không có thành phần âm nào, nên cơ sở cuối cùng là tối ưu.
:::

Đường đi dùng hai phép xoay, trong khi phép liệt kê của @sec:lpsx-geometry giải mười hệ phương trình. @fig:lpsx-vertices cho thấy một đường đi trong không gian, trên khối lập phương $[0, 1]^3$ bị cắt bởi $x + y + z \le \frac52$ của @fig:cvxs-polytope, để tìm cực đại của $x + 2y + 3z$.

::: figure fig:lpsx-vertices {fig=c4-lpsx-vertices width=0.95}
Phương pháp đơn hình trên khối lập phương bị cắt, từ gốc tọa độ đến cực đại của $x + 2y + 3z$ tại $(\frac12, 1, 1)$, với giá trị $\frac{11}2$. Mỗi bước chạy dọc theo một cạnh. (a) Quy tắc Dantzig tăng $z$ trước, biến có hệ số lớn nhất, và dùng $3$ phép xoay. (b) Quy tắc Bland tăng $x$ trước và dùng $4$ phép xoay.
:::

## Sự dừng

Mỗi phép xoay với $\theta^* > 0$ làm giảm chi phí. Nếu $\theta^* = 0$, cơ sở thay đổi nhưng điểm giữ nguyên. Điều này chỉ có thể xảy ra khi một biến cơ sở nào đó bằng $0$.

::: theorem thm:lpsx-simplex-finite (Phương pháp đơn hình dừng) {lean="none: khẳng định nói về các lần chạy của phương pháp đơn hình, phương pháp chưa có phiên bản Lean trong Mathlib"}
Giả sử mọi nghiệm cơ sở chấp nhận được của @eq:lpsx-standard có $x_B > 0$. Khi đó @alg:lpsx-tableau, với quy tắc xoay bất kỳ, dừng sau hữu hạn phép xoay, hoặc với một nghiệm cơ sở chấp nhận được tối ưu hoặc với một cột chứng minh $p^* = -\infty$.
:::

::: proof
Ở mỗi phép xoay $x_{B(r)} > 0$ và $d_r > 0$, nên $\theta^* > 0$, và theo @prop:lpsx-ratio-test chi phí giảm thực sự. Một cơ sở xác định điểm của nó và chi phí của nó, nên không cơ sở nào xuất hiện hai lần. Có nhiều nhất $\binom{n}{m}$ cơ sở, nên phương pháp dừng sau nhiều nhất $\binom{n}{m}$ phép xoay. Nó dừng ở bước 1, nơi @prop:lpsx-optimality-test áp dụng, hoặc ở bước 3, nơi @prop:lpsx-unbounded áp dụng.
:::

Cận $\binom{n}{m}$ cao hơn nhiều so với những gì xảy ra trong thực tế. Trên bài toán khẩu phần phương pháp thực hiện $2$ phép xoay và đi qua $3$ trong $10$ cơ sở, và @sec:lpsx-applications đếm số phép xoay trên các bài toán lớn hơn.

::: check chk:lpsx-simplex
Trong bảng khẩu phần đầu tiên, giả sử giá của thức ăn thứ hai là $5$ thay vì $2$. Hãy tính chi phí rút gọn của $x_2$ tại góc $(6, 0)$. Biến nào vào cơ sở bây giờ?
:::

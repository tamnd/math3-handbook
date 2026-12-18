---
title: Dạng chuẩn Hermite
source: content/A6-modules/04-pid-modules-at-work/03-pidm-hermite.md
source_hash: "08f7f57a"
translator: agent
reviewed_by: ""
---

## Chỉ dùng phép biến đổi hàng

Dạng chuẩn Smith dùng các phép biến đổi trên hàng và trên cột. Các phép biến đổi hàng giữ nguyên nhóm con sinh bởi các hàng: nếu $H = UA$ với $U$ khả nghịch trên $\mathbb{Z}$, thì mỗi hàng của $H$ là một tổ hợp nguyên của các hàng của $A$, và mỗi hàng của $A = U^{-1}H$ là một tổ hợp nguyên của các hàng của $H$. Nói chung, chỉ với các phép biến đổi hàng thì ta không đạt tới được một ma trận đường chéo, nhưng ta đạt tới được một dạng bậc thang, và với thêm một quy tắc nữa thì dạng bậc thang đó là duy nhất. A2 đã gặp dạng bậc thang trên $F[x]$ trong @sec:rcf-smith, và Chương 8 của A4 đã dùng một dạng bậc thang chưa rút gọn để tìm cấp trong @alg:modh-quotient-order.

::: definition def:pidm-hermite-form (Dạng chuẩn Hermite)
Một ma trận nguyên $H$ cỡ $m \times n$ có **dạng chuẩn Hermite** khi, với một $r \geq 0$ nào đó:

1. các hàng $1, \dots, r$ khác không và các hàng $r + 1, \dots, m$ bằng không;
2. phần tử khác không đầu tiên của hàng $i$, tức phần tử trụ của hàng đó, nằm ở cột $j_i$, với $j_1 < j_2 < \dots < j_r$;
3. mỗi phần tử trụ đều dương;
4. các phần tử phía trên mỗi phần tử trụ đã được rút gọn: $0 \leq h_{k j_i} < h_{i j_i}$ với $k < i$.
:::

Điều kiện 1 và 2 tạo thành một dạng bậc thang, nên các phần tử phía dưới mỗi phần tử trụ bằng $0$. Số nguyên $r$ là hạng của $H$, và các hàng khác không độc lập tuyến tính. Trên một trường, cùng các điều kiện đó với các phần tử trụ bằng $1$ cho dạng bậc thang rút gọn của A1. Trên $\mathbb{Z}$, nói chung các phép biến đổi hàng không biến được một phần tử trụ thành $1$, và điều kiện 4 thay “các phần tử phía trên một phần tử trụ bằng $0$” bằng “chúng là các số dư modulo phần tử trụ”.

::: theorem thm:pidm-hermite (Dạng chuẩn Hermite)
Cho $A$ là một ma trận nguyên cỡ $m \times n$.

1. Tồn tại một ma trận nguyên khả nghịch $U$ sao cho $H = UA$ có dạng chuẩn Hermite.
2. $H$ được xác định bởi nhóm con $\Lambda \subseteq \mathbb{Z}^n$ sinh bởi các hàng của $A$. Vậy hai ma trận $A$ và $B$ cỡ $m \times n$ có cùng dạng chuẩn Hermite khi và chỉ khi $B = VA$ với một ma trận nguyên khả nghịch $V$.
:::

::: proof
1. Ta đi qua các cột từ trái sang phải và giữ một biến đếm $r$ cho số phần tử trụ đã tìm được, bắt đầu với $r = 0$. Ở cột $j$, xét các phần tử ở các hàng $r + 1, \dots, m$. Nếu chúng đều bằng $0$, chuyển sang cột tiếp theo. Nếu không, chạy thuật toán Euclid trên chúng bằng các phép biến đổi hàng: chuyển một hàng có $|h_{ij}|$ khác không nhỏ nhất lên hàng $r + 1$, và trừ khỏi mỗi hàng phía dưới bội của hàng $r + 1$ cho bởi phép chia có dư. Mỗi vòng hoặc kết thúc với các số không phía dưới hàng $r + 1$, hoặc làm giảm giá trị tuyệt đối khác không nhỏ nhất, nên quá trình dừng. Đổi dấu hàng $r + 1$ nếu phần tử của nó âm. Sau đó, với mỗi $k \leq r$, trừ $\lfloor h_{kj} / h_{r+1, j} \rfloor$ lần hàng $r + 1$ khỏi hàng $k$, việc này đưa $h_{kj}$ vào $[0, h_{r+1, j})$, rồi cộng $1$ vào $r$. Các phép biến đổi này chỉ thay đổi các hàng phía trên ở cột $j$ và các cột sau nó, nên phần việc đã làm cho các phần tử trụ trước đó được giữ nguyên. Mỗi phép biến đổi là phép nhân bên trái với một ma trận khả nghịch, và $U$ là tích của chúng.

2. Cho $H$ có dạng chuẩn Hermite với các hàng $h_1, \dots, h_m$ và các phần tử trụ $p_i = h_{i j_i}$, và cho $\Lambda$ là nhóm con sinh bởi các hàng của nó, cũng là nhóm con sinh bởi các hàng của $A$. Mỗi $v \in \Lambda$ có dạng $v = \sum_{i \leq r} c_i h_i$ với các số nguyên $c_i$. Nếu $c_s$ là hệ số khác không đầu tiên, thì dạng bậc thang cho thấy phần tử khác không đầu tiên của $v$ là $c_s p_s$ ở cột $j_s$. Vậy các cột trụ $j_1, \dots, j_r$ là các cột mà tại đó một vectơ nào đó của $\Lambda$ có phần tử khác không đầu tiên, và $p_s$ là giá trị dương nhỏ nhất của phần tử đầu tiên của các vectơ của $\Lambda$ bắt đầu ở cột $j_s$. Cả hai chỉ phụ thuộc vào $\Lambda$.

Bây giờ cho $H'$ là một ma trận thứ hai có dạng chuẩn Hermite với các hàng $h'_i$ sinh ra $\Lambda$. Nó có cùng các cột trụ và cùng các phần tử trụ. Giả sử $h_i \neq h'_i$ với một $i \leq r$ nào đó. Hiệu $d = h_i - h'_i$ nằm trong $\Lambda$, và nó bằng $0$ ở các cột cho tới $j_i$, vì cả hai hàng đều bắt đầu bằng $p_i$ ở đó. Viết $d = \sum c_k h_k$. Theo đoạn trên, hệ số khác không đầu tiên là một $c_s$ nào đó với $s > i$, và phần tử của $d$ ở cột $j_s$ là $c_s p_s \neq 0$. Nhưng cả $h_{i j_s}$ lẫn $h'_{i j_s}$ đều nằm trong $[0, p_s)$ theo điều kiện 4, nên hiệu của chúng có giá trị tuyệt đối nhỏ hơn $p_s$. Đây là một mâu thuẫn, nên $H = H'$.

Nếu $B = VA$, thì các hàng của $A$ và của $B$ sinh ra cùng một $\Lambda$, nên chúng có cùng dạng chuẩn Hermite. Ngược lại, nếu $UA = H = U'B$, thì $B = U'^{-1}UA$.
:::

Định lý cho một dạng chuẩn cho các nhóm con của $\mathbb{Z}^n$, vì mọi nhóm con đều sinh bởi hữu hạn vectơ (@thm:fab-subgroup-free). Hai danh sách hữu hạn các vectơ sinh ra cùng một nhóm con khi và chỉ khi các hàng khác không trong các dạng chuẩn Hermite của chúng trùng nhau. Dạng chuẩn Smith không làm được điều này: nó mô tả thương $\mathbb{Z}^n / \Lambda$ sai khác đẳng cấu, và nhiều nhóm con khác nhau có các thương đẳng cấu với nhau.

::: example ex:pidm-hermite-circulant (Ma trận tuần hoàn)
Lấy các hàng của ma trận tuần hoàn trong @ex:pidm-circulant. Cột $1$ có phần tử nhỏ nhất là $2$, ở hàng $2$. Đổi chỗ $R_1$ và $R_2$, rồi thực hiện $R_2 - 2R_1$ và $R_3 - 3R_1$:
$$ \begin{pmatrix} 4 & 6 & 2 \\ 2 & 4 & 6 \\ 6 & 2 & 4 \end{pmatrix} \to \begin{pmatrix} 2 & 4 & 6 \\ 0 & -2 & -10 \\ 0 & -10 & -14 \end{pmatrix} \to \begin{pmatrix} 2 & 4 & 6 \\ 0 & -2 & -10 \\ 0 & 0 & 36 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & -14 \\ 0 & 2 & 10 \\ 0 & 0 & 36 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & 22 \\ 0 & 2 & 10 \\ 0 & 0 & 36 \end{pmatrix} . $$
Bước thứ hai là $R_3 - 5R_2$. Bước thứ ba đổi dấu $R_2$ và rút gọn số $4$ phía trên phần tử trụ mới $2$ bằng $R_1 - 2R_2$. Bước cuối rút gọn các phần tử phía trên $36$: $-14 = (-1) \cdot 36 + 22$, nên ta dùng $R_1 + R_3$, còn $10$ đã nằm trong $[0, 36)$. Tích các phần tử trụ là $2 \cdot 2 \cdot 36 = 144 = \det A$.
:::

## Thuật toán

::: algorithm alg:pidm-hermite (Dạng chuẩn Hermite)
Đầu vào: một ma trận nguyên $A$ cỡ $m \times n$. Đầu ra: $H$ có dạng chuẩn Hermite và một ma trận khả nghịch $U$ với $H = UA$, cùng hạng $r$.

1. $H \gets A$, $U \gets I_m$, $r \gets 0$
2. với $j = 1, 2, \dots, n$ chừng nào $r < m$
3. | lặp lại: trong các hàng $i > r$ có $h_{ij} \neq 0$, chuyển một hàng có $|h_{ij}|$ nhỏ nhất lên hàng $r + 1$, và trừ $\operatorname{quo}(h_{ij}, h_{r+1, j})$ lần hàng $r + 1$ khỏi mỗi hàng $i > r + 1$, cho tới khi $h_{ij} = 0$ với mọi $i > r + 1$
4. | nếu $h_{r+1, j} = 0$, chuyển sang $j$ tiếp theo
5. | nếu $h_{r+1, j} < 0$, đổi dấu hàng $r + 1$
6. | với $k = 1, \dots, r$: trừ $\lfloor h_{kj} / h_{r+1, j} \rfloor$ lần hàng $r + 1$ khỏi hàng $k$
7. | $r \gets r + 1$
8. trả về $H$, $U$, $r$

Mỗi phép biến đổi trên $H$ cũng được thực hiện trên $U$. Mọi số mà thuật toán ghi ra đều là một phần tử của tích của các ma trận nguyên khả nghịch với $A$, nhưng với các ma trận lớn thì các phần tử này có thể tăng rất nhanh.
:::

Các bước 5 đến 7 trong `examples/A6/pidwork`, gói này giữ $U$ bên cạnh $H$:

```go file=examples/A6/pidwork/pidwork.go region=hermite
if h[r][j].Sign() < 0 { // make the pivot positive
    for k := range h[r] {
        h[r][k].Neg(h[r][k])
    }
    for k := range u[r] {
        u[r][k].Neg(u[r][k])
    }
}
for i := 0; i < r; i++ {
    q := new(big.Int).Div(h[i][j], h[r][j]) // floor, as h[r][j] > 0
    subRow(h, i, r, q)
    subRow(u, i, r, q)
}
r++
```

Hàm `Div` của `math/big` làm tròn về phía $-\infty$ khi số chia dương, đó chính là phần nguyên dưới của bước 6. Các phép thử chạy hàm trên $300$ ma trận ngẫu nhiên, kiểm tra $H = UA$, $\det U = \pm 1$ và các điều kiện của @def:pidm-hermite-form, và kiểm tra phần 2 của định lý: với một $V$ khả nghịch ngẫu nhiên, các ma trận $A$ và $VA$ cho cùng một $H$.

## Các lưới con của mặt phẳng

Một nhóm con $\Lambda \subseteq \mathbb{Z}^2$ có chỉ số hữu hạn $n$ thì có hạng $2$. Dạng chuẩn Hermite của nó có hai hàng khác không, và theo dạng bậc thang, nó là
$$ \begin{pmatrix} a & b \\ 0 & d \end{pmatrix}, \qquad a, d > 0, \quad 0 \leq b < d , $$
với $ad = n$, vì chỉ số là giá trị tuyệt đối của định thức (@prop:fab-index-det). Theo @thm:pidm-hermite, mỗi $\Lambda$ có đúng một cơ sở như vậy. Đây là danh sách của @prop:snf-sublattice-count, nên A4 đã viết ra dạng chuẩn Hermite trong mặt phẳng, và số đếm $\sigma(n) = \sum_{d \mid n} d$ của nó là số các ma trận này. @fig:pidm-hermite vẽ một nhóm con cùng hai cơ sở của nó, và @fig:pidm-sublattices vẽ bảy lưới có chỉ số $4$ của @ex:snf-index-four.

::: figure fig:pidm-hermite {fig=a6-pidm-hermite width=0.9}
Nhóm con $\Lambda \subseteq \mathbb{Z}^2$ có chỉ số $8$ sinh bởi $(3, 1)$ và $(1, 3)$. Bên trái: ô ứng với cơ sở này. Bên phải: ô ứng với cơ sở Hermite $(1, 3)$, $(0, 8)$ của nó, cơ sở duy nhất có dạng $(a, b)$, $(0, d)$ với $0 \leq b < d$. Cả hai ô đều có diện tích $8$, và $\Lambda$ là tập các $(x, y)$ với $y \equiv 3x \pmod 8$.
:::

::: figure fig:pidm-sublattices {fig=a6-pidm-sublattices width=0.95}
Bảy nhóm con có chỉ số $4$ trong $\mathbb{Z}^2$, mỗi nhóm con kèm cơ sở Hermite $(a, b)$, $(0, d)$ và thương của nó. Sáu thương là $\mathbb{Z}/4$; nhóm con $2\mathbb{Z}^2$ ở giữa có thương $\mathbb{Z}/2 \oplus \mathbb{Z}/2$.
:::

Trong $\mathbb{Z}^3$, cách đếm tương tự dùng được với các ma trận tam giác trên. @exr:pidm-hermite-count đếm các nhóm con có chỉ số $p$.

## Hệ phương trình tuyến tính trên các số nguyên

Dạng chuẩn Smith giải được các phương trình tuyến tính với nghiệm nguyên. Cho $R$ là một miền iđêan chính, $A$ là một ma trận cỡ $m \times n$ trên $R$ và $b \in R^m$. Ta tìm mọi $x \in R^n$ với $Ax = b$.

::: theorem thm:pidm-integer-systems (Hệ phương trình tuyến tính trên một miền iđêan chính)
Cho $D = PAQ$ là dạng chuẩn Smith của $A$, với các phần tử đường chéo khác không $d_1, \dots, d_r$, và cho $c = Pb$.

1. Hệ $Ax = b$ có nghiệm trong $R^n$ khi và chỉ khi $d_i \mid c_i$ với $i \leq r$ và $c_i = 0$ với $r < i \leq m$.
2. Khi đó các nghiệm là
$$ x = Q y, \qquad y = (c_1/d_1, \dots, c_r/d_r, t_{r+1}, \dots, t_n), \qquad t_{r+1}, \dots, t_n \in R \text{ tùy ý} , $$ {#eq:pidm-solutions}
nên chúng tạo thành $x_0 + Rq_{r+1} + \dots + Rq_n$, trong đó $x_0 = Q(c_1/d_1, \dots, c_r/d_r, 0, \dots, 0)$ và $q_{r+1}, \dots, q_n$ là $n - r$ cột cuối của $Q$.
3. Các cột này tạo thành một cơ sở của môđun $\{x \in R^n : Ax = 0\}$.
:::

::: proof
Vì $Q$ khả nghịch trên $R$, ánh xạ $y \mapsto Qy$ là một song ánh từ $R^n$ lên chính nó. Vì $P$ khả nghịch, $Ax = b$ đúng khi và chỉ khi $PAx = Pb$. Vậy $x = Qy$ là nghiệm của $Ax = b$ khi và chỉ khi $Dy = c$. Hàng $i$ của $Dy = c$ nói rằng $d_i y_i = c_i$ với $i \leq r$ và $0 = c_i$ với $i > r$. Các phương trình này có nghiệm khi và chỉ khi các điều kiện của phần 1 được thỏa mãn, vì $R$ là một miền nguyên, và khi đó $y_i = c_i / d_i$ với $i \leq r$, còn $y_{r+1}, \dots, y_n$ tự do. Đây là phần 2. Với phần 3, lấy $b = 0$, nên $c = 0$: các nghiệm là các $Qy$ với $y = (0, \dots, 0, t_{r+1}, \dots, t_n)$, tức là các tổ hợp $\sum t_k q_k$. Các $q_k$ độc lập tuyến tính, vì chúng là các cột của ma trận khả nghịch $Q$.
:::

Với một ma trận vuông $A$ có $\det A \neq 0$, định lý cho ta phép kiểm tra của @exr:fab-smith-1861 trong A3.

::: example ex:pidm-system (Một hệ hai phương trình ba ẩn)
Giải hệ $2x_1 + 4x_2 + 6x_3 = b_1$, $4x_1 + 6x_2 + 8x_3 = b_2$ trong tập các số nguyên. Các phép biến đổi $C_2 - 2C_1$, $C_3 - 3C_1$, $R_2 - 2R_1$, $C_3 - 2C_2$ và $-R_2$ cho
$$ PAQ = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \end{pmatrix}, \qquad P = \begin{pmatrix} 1 & 0 \\ 2 & -1 \end{pmatrix}, \qquad Q = \begin{pmatrix} 1 & -2 & 1 \\ 0 & 1 & -2 \\ 0 & 0 & 1 \end{pmatrix} . $$
Ở đây $c = Pb = (b_1, 2b_1 - b_2)$. Theo phần 1, hệ có nghiệm khi và chỉ khi $b_1$ và $2b_1 - b_2$ đều chẵn, tức là khi $b_1$ và $b_2$ đều chẵn. Với $b = (4, 2)$, ta có $c = (4, 6)$ và $y = (2, 3, t)$, nên
$$ x = Q y = (-4, 3, 0) + t\,(1, -2, 1), \qquad t \in \mathbb{Z} . $$
Trên $\mathbb{Q}$, hệ có nghiệm với mọi $b$, vì $A$ có hạng $2$. Trên $\mathbb{Z}$, vế phải $b = (1, 0)$ không cho nghiệm nào, vì $2x_1 + 4x_2 + 6x_3$ là số chẵn.
:::

::: algorithm alg:pidm-solve (Nghiệm nguyên của một hệ phương trình tuyến tính)
Đầu vào: một ma trận nguyên $A$ cỡ $m \times n$ và $b \in \mathbb{Z}^m$. Đầu ra: “vô nghiệm”, hoặc $x_0$ và một cơ sở $q_{r+1}, \dots, q_n$ của tập nghiệm của $Ax = 0$, như trong @eq:pidm-solutions.

1. tính $D = PAQ$ bằng @alg:snf-smith, cùng hạng $r$ của nó
2. $c \gets Pb$
3. với $i = 1, \dots, m$: nếu $i > r$ và $c_i \neq 0$, hoặc $i \leq r$ và $d_i \nmid c_i$, trả về “vô nghiệm”
4. $y \gets (c_1/d_1, \dots, c_r/d_r, 0, \dots, 0)$
5. trả về $x_0 = Qy$ và các cột $r + 1, \dots, n$ của $Q$
:::

Bước 3 trong `examples/A6/pidwork`, với dạng chuẩn Smith của `examples/A4/smith`:

```go file=examples/A6/pidwork/pidwork.go region=solve
for i := range c {
    if i >= s.Rank {
        if c[i].Sign() != 0 {
            return Solution{}, ErrNoSolution // the row 0 = c_i
        }
        continue
    }
    q, r := new(big.Int).QuoRem(c[i], s.D[i][i], new(big.Int))
    if r.Sign() != 0 {
        return Solution{}, ErrNoSolution // d_i does not divide c_i
    }
    y[i] = q
}
```

Các phép thử kiểm tra @ex:pidm-system với các ma trận $P$ và $Q$ tìm được bằng tay. Trên một vài hệ khác, chúng kiểm tra rằng $x_0$ là nghiệm của hệ và rằng $A$ triệt tiêu mọi vectơ của cơ sở hạt nhân, và trên $200$ hệ ngẫu nhiên cỡ $2 \times 2$ có định thức khác không, chúng so sánh kết quả với việc tìm nghiệm bằng cách duyệt trong một hộp.

::: check chk:pidm-hermite
1. Tìm dạng chuẩn Hermite của $\begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix}$.
2. Các hàng $(1, 2), (3, 4)$ và các hàng $(1, 0), (0, 2)$ có sinh ra cùng một nhóm con của $\mathbb{Z}^2$ không?
3. Tìm mọi nghiệm nguyên của $4x + 6y = 10$.
:::

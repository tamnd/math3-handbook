---
title: Phần bù và phép chiếu
source: content/A2-advanced-linear-algebra/04-invariant-subspaces/02-inv-projections.md
source_hash: "38e92097"
translator: agent
reviewed_by: ""
---

Một tổng trực tiếp $V = U \oplus W$ cắt mỗi vectơ thành một phần trong $U$ và một phần trong $W$. Mục này bắt đầu từ một không gian con $U$ và tìm một $W$ bổ sung cho nó. Sau đó mục này nghiên cứu các ánh xạ giữ lại phần trong $U$ và bỏ đi phần trong $W$.

::: definition def:inv-complement (Phần bù)
Cho $U$ là một không gian con của $V$. Một không gian con $W$ của $V$ là một **phần bù** của $U$ khi $V = U \oplus W$.
:::

::: lean def:inv-complement
:::

::: theorem thm:inv-complement-exists (Phần bù tồn tại)
Cho $V$ hữu hạn chiều. Mỗi không gian con $U$ của $V$ có một phần bù, và mỗi phần bù của $U$ có số chiều $\dim V - \dim U$.
:::

::: proof
Lấy một cơ sở $u_1, \dots, u_m$ của $U$. Nó độc lập tuyến tính trong $V$, nên nó mở rộng được thành một cơ sở $u_1, \dots, u_m, w_1, \dots, w_{n-m}$ của $V$ (A1, @thm:basis-exists). Đặt $W = \operatorname{span}(w_1, \dots, w_{n-m})$. Các cơ sở của $U$ và $W$ nối lại là một cơ sở của $V$, nên $V = U \oplus W$ theo phép thử 5 của @thm:inv-direct-sum-many. Với mọi phần bù $W$, phép thử 4 cho $\dim U + \dim W = \dim V$.
:::

::: lean thm:inv-complement-exists
:::

Định lý cũng đúng khi $V$ vô hạn chiều. Chứng minh vẫn như vậy, với cơ sở của $U$ được mở rộng thành một cơ sở của $V$ theo phương pháp của Chương 1.

Một không gian con có nhiều phần bù. Trong $\mathbb{R}^2$, mỗi đường thẳng qua $0$ khác $U$ là một phần bù của đường thẳng $U$, và @fig:inv-many-complements cho thấy ba phần bù như vậy. Phần của một vectơ trong $U$ thay đổi khi phần bù thay đổi. Vậy “phần của $v$ trong $U$” không có nghĩa cho đến khi ta nói rõ dùng phần bù nào.

::: figure fig:inv-many-complements {fig=a2-inv-many-complements width=0.6}
Ba phần bù $W_1$, $W_2$ và $W_3$ của đường thẳng $U$ trong $\mathbb{R}^2$. Vectơ $v = (2, 2)$ có ba phần khác nhau trong $U$: $(2, 0)$, $(1, 0)$ và $(4, 0)$, mỗi phần ứng với một phần bù.
:::

Cho $V = U \oplus W$. Mỗi vectơ tách theo đúng một cách thành $v = u + w$, với $u$ thuộc $U$ và $w$ thuộc $W$. Ánh xạ $v \mapsto u$ là phép chiếu lên $U$ dọc theo $W$. Nó tuyến tính: nếu $v = u + w$ và $v' = u' + w'$ thì $cv + v' = (cu + u') + (cw + w')$, và theo tính duy nhất đây là cách tách của $cv + v'$. Phép chiếu gửi mỗi $u$ của $U$ tới chính nó, nên áp dụng nó hai lần cho cùng kết quả như áp dụng một lần. Tính chất này chính là định nghĩa.

::: definition def:inv-projection (Phép chiếu)
Một ánh xạ tuyến tính $P \colon V \to V$ là một **phép chiếu** khi $P^2 = P$.
:::

::: lean def:inv-projection
:::

::: theorem thm:inv-projection-correspondence (Phép chiếu và phần bù)
1. Cho $V = U \oplus W$, và cho $P$ là phép chiếu lên $U$ dọc theo $W$. Khi đó $P$ là một phép chiếu, với ảnh $U$ và hạt nhân $W$.
2. Cho $P$ là một phép chiếu trên $V$. Khi đó $V = \operatorname{im} P \oplus \ker P$, và $P$ là phép chiếu lên $\operatorname{im} P$ dọc theo $\ker P$.
3. Ánh xạ $I - P$ cũng là một phép chiếu, với ảnh $\ker P$ và hạt nhân $\operatorname{im} P$.

Vậy các phép chiếu trên $V$ tương ứng với các cặp $(U, W)$ với $V = U \oplus W$.
:::

::: proof
1. Ta đã thấy $P$ là tuyến tính. Với $u$ thuộc $U$, cách tách là $u = u + 0$, nên $Pu = u$. Mỗi $Pv$ nằm trong $U$, nên $P^2 v = Pv$, và ảnh của $P$ là $U$. Vectơ $Pv$ bằng $0$ đúng khi phần của $v$ trong $U$ bằng $0$, tức là khi $v$ thuộc $W$.

2. Viết $v = Pv + (v - Pv)$. Số hạng thứ nhất thuộc $\operatorname{im} P$. Số hạng thứ hai thuộc $\ker P$, vì $P(v - Pv) = Pv - P^2 v = 0$. Vậy $V = \operatorname{im} P + \ker P$. Nếu $v$ thuộc cả hai thì $v = Px$ với một $x$ nào đó và $Pv = 0$. Vậy $v = Px = P^2 x = Pv = 0$, và tổng là trực tiếp. Cách tách của $v$ là $Pv + (v - Pv)$, nên phần của $v$ trong $\operatorname{im} P$ là $Pv$.

3. $(I - P)^2 = I - 2P + P^2 = I - P$. Tiếp theo, $(I - P)v = v$ với $v$ thuộc $\ker P$, và $(I - P)v = v - Pv$ thuộc $\ker P$ theo phần 2, nên ảnh của $I - P$ là $\ker P$. Cuối cùng, $(I - P)v = 0$ đúng khi $Pv = v$, và điều này đúng khi $v$ thuộc $\operatorname{im} P$.

Phần 1 và 2 xây dựng một phép chiếu từ một cặp và một cặp từ một phép chiếu. Mỗi cách xây dựng đảo ngược cách kia, nên tương ứng là một đối một.
:::

::: lean thm:inv-projection-correspondence
:::

@fig:inv-projection-pair cho thấy hai phép chiếu: $v = Pv + (I - P)v$ là cách tách của $v$ theo $U \oplus W$.

::: figure fig:inv-projection-pair {fig=a2-inv-projection-pair width=0.6}
Phép chiếu $P$ lên $U$ dọc theo $W$ và phép chiếu $I - P$ lên $W$ dọc theo $U$. Hai phần $Pv$ và $(I - P)v$ cộng lại bằng $v$.
:::

Trong $F^n$ có một công thức. Cho các cột của ma trận cỡ $n \times m$ là $B$ tạo thành một cơ sở của $U$, và các cột của ma trận cỡ $n \times (n - m)$ là $C$ tạo thành một cơ sở của $W$. Khi đó $M = [\,B \; C\,]$ khả nghịch, theo phép thử 5. Mỗi $v$ là $Mx$ với đúng một $x$, cụ thể là $x = M^{-1}v$, và phần của $v$ trong $U$ là $B$ nhân với $m$ thành phần đầu của $x$. Vậy
$$ P = M \begin{bmatrix} I_m & 0 \\ 0 & 0 \end{bmatrix} M^{-1} . $$ {#eq:inv-oblique}
Đây cũng là một phép chéo hóa: các cột của $B$ là các vectơ riêng của $P$ với trị riêng $1$, và các cột của $C$ là các vectơ riêng với trị riêng $0$.

::: example ex:inv-oblique-plane (Một phép chiếu trên mặt phẳng)
Cho $U$ là đường thẳng qua $(1, 0)$ và $W$ là đường thẳng qua $(2, 1)$ trong $\mathbb{R}^2$. Khi đó
$$ M = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}, \quad M^{-1} = \begin{bmatrix} 1 & -2 \\ 0 & 1 \end{bmatrix}, \quad P = \begin{bmatrix} 1 & -2 \\ 0 & 0 \end{bmatrix} . $$
Kiểm tra: $P(1, 0) = (1, 0)$, $P(2, 1) = (0, 0)$, và $P^2 = P$. Phép chiếu trực giao lên $U$ là $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, là phép chiếu dọc theo $U^\perp$ (@fig:inv-oblique-projection).
:::

Phương pháp là @alg:inv-oblique-projection. Nó cần một lần nghịch đảo một ma trận cỡ $n \times n$, khoảng $n^3$ phép toán, rồi $mn^2$ phép toán cho phép nhân.

::: algorithm alg:inv-oblique-projection (Phép chiếu lên U dọc theo W)
1. đặt cơ sở của $U$ rồi đến cơ sở của $W$ làm các cột của $M$
2. tính $M^{-1}$
3. nếu $M$ suy biến, dừng: $U$ và $W$ không phải là phần bù của nhau
4. với $i, j = 1, \dots, n$
5. | đặt $p_{ij}$ bằng tổng của $m_{il} (M^{-1})_{lj}$ theo $l = 1, \dots, m$
6. trả về $P$
:::

```go file=examples/A2/proj/oblique.go region=oblique
p := make(Matrix, n)
for i := 0; i < n; i++ {
    p[i] = make([]float64, n)
    for j := 0; j < n; j++ {
        s := 0.0
        for l := 0; l < k; l++ { // only the coordinates along U survive
            s += m[i][l] * inv[l][j]
        }
        p[i][j] = s
    }
}
return p, nil
```

Khi $W = U^\perp$ trong $\mathbb{R}^n$, phép chiếu là phép chiếu trực giao của A1 (@def:orthogonal-projection). Ma trận $P$ của nó thỏa mãn $P^2 = P$ và $P^{\mathsf T} = P$ (A1, @prop:orth-projection-matrix). Phương trình thứ hai phân biệt các phép chiếu trực giao với các phép chiếu khác.

::: proposition prop:inv-orthogonal-case (Phép chiếu trực giao) {lean="none: thư viện này chưa có dạng ma trận của một phép chiếu trực giao trên R mũ n, và chứng minh cần phân tích trực giao của R mũ n"}
Một ma trận chiếu $P$ trên $\mathbb{R}^n$, với $P^2 = P$, là phép chiếu trực giao lên ảnh của nó đúng khi $P^{\mathsf T} = P$.
:::

::: proof
Đặt $U = \operatorname{im} P$ và $W = \ker P$. Giả sử $P^{\mathsf T} = P$. Với $x = Pa$ thuộc $U$ và $y$ thuộc $W$, $x \cdot y = Pa \cdot y = a \cdot P^{\mathsf T} y = a \cdot Py = 0$. Vậy $W \subseteq U^\perp$. Cả hai có số chiều $n - \dim U$, nên $W = U^\perp$. Bây giờ giả sử $W = U^\perp$. Với mọi $x$ và $y$, vectơ $y - Py$ thuộc $W$, nên nó trực giao với $Px$. Do đó $Px \cdot y = Px \cdot Py$. Vế phải không đổi khi ta đổi chỗ $x$ và $y$, nên $Px \cdot y = x \cdot Py$ với mọi $x, y$, và $P^{\mathsf T} = P$.
:::

::: pitfall pit:inv-longer (Một phép chiếu có thể làm vectơ dài ra)
Một phép chiếu trực giao không bao giờ làm một vectơ dài ra: $\|v\|^2 = \|Pv\|^2 + \|v - Pv\|^2$. Một phép chiếu xiên thì có thể. Với $P$ từ @ex:inv-oblique-plane, $v = (0, 1)$ có độ dài $1$, nhưng $Pv = (-2, 0)$ có độ dài $2$. Khi $W$ tiến gần tới $U$, các phần tử của $P$ tăng không bị chặn.
:::

::: figure fig:inv-oblique-projection {fig=a2-inv-oblique-projection width=0.95}
(a) Phép chiếu lên $U$ dọc theo $W$ dịch chuyển $v$ song song với $W$. (b) Phép chiếu trực giao dịch chuyển $v$ vuông góc với $U$. Hai ảnh của cùng một $v$ khác nhau.
:::

Một tổng trực tiếp của nhiều không gian con cho nhiều phép chiếu theo cùng cách đó.

::: proposition prop:inv-projection-family (Một họ phép chiếu) {lean="none: Mathlib có tổng trực tiếp trong, nhưng không có họ phép chiếu của một tổng trực tiếp với ba tính chất này"}
Cho $V = V_1 \oplus \dots \oplus V_k$, và cho $P_j$ gửi mỗi vectơ tới phần của nó trong $V_j$. Khi đó mỗi $P_j$ là một phép chiếu với ảnh $V_j$, $P_i P_j = 0$ với $i \neq j$, và $P_1 + \dots + P_k = I$.
:::

::: proof
$P_j$ là phép chiếu lên $V_j$ dọc theo tổng $W_j$ của các không gian con còn lại, và $V = V_j \oplus W_j$ theo phép thử 2. Vậy $P_j$ là một phép chiếu với ảnh $V_j$ theo @thm:inv-projection-correspondence. Với $i \neq j$, $P_j v$ thuộc $V_j \subseteq W_i$, nên $P_i P_j v = 0$. Cuối cùng $v = P_1 v + \dots + P_k v$ là cách tách của $v$.
:::

Chiều ngược lại cũng đúng: các phép chiếu với $P_i P_j = 0$ khi $i \neq j$ và có tổng bằng $I$ cho một tổng trực tiếp của các ảnh của chúng (@exr:inv-projection-family).

::: check chk:inv-projections
$P = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$ có phải là một phép chiếu không? Nếu có, nó chiếu lên đường thẳng nào, và dọc theo đường thẳng nào? Nó có phải là một phép chiếu trực giao không?
:::

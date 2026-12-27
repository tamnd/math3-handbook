---
title: Dạng Smith trên các số nguyên
source: content/A3-groups/08-abelian-groups/03-fab-smith.md
source_hash: "1eaac167"
translator: agent
reviewed_by: ""
---

Thuật toán Euclid (@thm:division-algorithm, @thm:bezout) tìm $\gcd(12, 42)$ bằng phép chia có dư lặp lại. Ta chạy nó trên hàng $\begin{pmatrix} 12 & 42 \end{pmatrix}$, như các phép biến đổi cột. Trừ 3 lần cột thứ nhất khỏi cột thứ hai, rồi trừ 2 lần cột thứ hai khỏi cột thứ nhất, rồi đổi chỗ:
$$ \begin{pmatrix} 12 & 42 \end{pmatrix} \to \begin{pmatrix} 12 & 6 \end{pmatrix} \to \begin{pmatrix} 0 & 6 \end{pmatrix} \to \begin{pmatrix} 6 & 0 \end{pmatrix} . $$
Mỗi bước là một phép nhân bên phải với một [[elementary-matrix|ma trận sơ cấp]] (@def:elementary-matrix) có các phần tử nguyên. Nếu ta làm cùng các bước đó trên ma trận đơn vị, ta được tích của chúng
$$ Q = \begin{pmatrix} -3 & 7 \\ 1 & -2 \end{pmatrix}, \qquad \begin{pmatrix} 12 & 42 \end{pmatrix} Q = \begin{pmatrix} 6 & 0 \end{pmatrix}, \qquad \det Q = -1 . $$
Cột thứ nhất của $Q$ cho đẳng thức Bézout $12 \cdot (-3) + 42 \cdot 1 = 6$. Mục này chạy cùng thuật toán đó trên cả một ma trận, trên hàng và cột cùng lúc.

## Phép biến đổi trên các số nguyên

Một *phép biến đổi hàng nguyên* trên một ma trận số nguyên là một trong các phép sau:

1. đổi chỗ hai hàng;
2. nhân một hàng với $-1$;
3. cộng một bội nguyên của một hàng vào một hàng khác.

Các phép biến đổi cột nguyên được định nghĩa tương tự. Trên một trường, ta còn có thể chia một hàng cho một số khác không; trên $\mathbb{Z}$, các số duy nhất ta được phép chia là $1$ và $-1$. Mỗi phép biến đổi trên các hàng của một ma trận $m \times n$ $A$ là tích $EA$ với một ma trận sơ cấp $m \times m$ $E$ (@prop:row-operation-product), và mỗi phép biến đổi trên các cột là một tích $AE$. Ma trận $E$ có các phần tử nguyên và định thức $\pm 1$, và nghịch đảo của nó hoàn tác phép biến đổi và cùng loại. Vậy một dãy các phép biến đổi hàng nguyên nhân $A$ bên trái với một ma trận unimodular $P$, và một dãy các phép biến đổi cột nhân nó bên phải với một ma trận unimodular $Q$.

::: definition def:fab-smith-form (Dạng Smith)
Một ma trận số nguyên $m \times n$ $D$ ở **dạng Smith** khi $d_{ij} = 0$ với $i \neq j$, các phần tử đường chéo $d_1 = d_{11}, \dots, d_r = d_{rr}$, với $r = \min(m, n)$, đều lớn hơn hoặc bằng $0$, và
$$ d_1 \mid d_2 \mid \dots \mid d_r . $$
:::

::: lean def:fab-smith-form
:::

Vì mọi số nguyên đều chia hết $0$ và $0$ chỉ chia hết $0$, các phần tử bằng không của đường chéo nằm ở cuối. Chẳng hạn, $\operatorname{diag}(1, 2, 6, 0)$ ở dạng Smith, còn $\operatorname{diag}(2, 3)$ thì không, vì $2$ không chia hết $3$.

::: theorem thm:fab-smith (Dạng Smith)
Với mọi ma trận số nguyên $m \times n$ $A$, có các ma trận unimodular $P$, cỡ $m \times m$, và $Q$, cỡ $n \times n$, sao cho $D = PAQ$ ở dạng Smith.
:::

::: proof
Ta quy nạp theo $m + n$. Nếu $A = 0$ thì không cần làm gì. Ngược lại, ta lặp các bước sau.

1. Chuyển một phần tử khác không có giá trị tuyệt đối nhỏ nhất về vị trí $(1, 1)$ bằng cách đổi chỗ hai hàng và hai cột. Gọi nó là phần tử trụ $a = a_{11}$.
2. Với mỗi $i > 1$, chia $a_{i1} = q a + s$ với $|s| < |a|$ (@thm:division-algorithm), và trừ $q$ lần hàng 1 khỏi hàng $i$. Điều này để lại $s$ ở vị trí $(i, 1)$. Làm tương tự với các cột cho các phần tử $a_{1j}$. Nếu một số dư $s$ khác $0$, quay lại bước 1. Giá trị tuyệt đối nhỏ nhất của một phần tử khác không bây giờ là $|s| < |a|$.
3. Bây giờ $a$ là phần tử khác không duy nhất của hàng thứ nhất và của cột thứ nhất. Nếu $a$ không chia hết một phần tử $a_{ij}$ nào đó với $i, j > 1$, cộng hàng $i$ vào hàng 1 và quay lại bước 2. Phần tử $a_{1j}$ bây giờ không phải là bội của $a$, nên bước 2 để lại một số dư nhỏ hơn $|a|$ và quay về bước 1.

Mỗi lần quay về bước 1 làm giảm giá trị tuyệt đối nhỏ nhất của các phần tử khác không, là một số nguyên dương. Vậy sau hữu hạn bước ta đạt được một ma trận
$$ \begin{pmatrix} a & 0 \\ 0 & A' \end{pmatrix} $$
trong đó $a$ chia hết mọi phần tử của ma trận nhỏ hơn $A'$. Theo giả thiết quy nạp, có các ma trận unimodular $P'$ và $Q'$ với $P' A' Q'$ ở dạng Smith. Một tổ hợp nguyên của các bội của $a$ là một bội của $a$, nên mọi phần tử của $P' A' Q'$ vẫn là bội của $a$. Nhân hàng 1 với $-1$ nếu $a < 0$. Kết quả ở dạng Smith, và mọi bước đều là một phép biến đổi hàng hoặc cột nguyên.
:::

Chứng minh là một thuật toán. Ở dạng dưới đây, nó cũng ghi lại $P$ và $Q$. Nó làm mỗi phép biến đổi hàng trên một bản sao của ma trận đơn vị cỡ $m$, và mỗi phép biến đổi cột trên một bản sao của ma trận đơn vị cỡ $n$.

::: algorithm alg:fab-smith (Dạng Smith trên các số nguyên)
Đầu vào: một ma trận số nguyên $m \times n$ $A$. Đầu ra: các ma trận unimodular $P$ và $Q$ và dạng Smith $D = PAQ$.

1. Đặt $D = A$, $P = I_m$ và $Q = I_n$.
2. Với $k = 1, \dots, \min(m, n)$:
   | lặp: chọn một phần tử khác không có giá trị tuyệt đối nhỏ nhất trong các hàng và cột từ $k$ trở đi, và đổi chỗ nó về vị trí $(k, k)$; nếu không có, dừng. Khử phần còn lại của cột $k$ và của hàng $k$ bằng phép chia có dư. Nếu một số dư khác $0$, lặp lại. Nếu một phần tử nào đó phía sau không phải là bội của $d_{kk}$, cộng hàng của nó vào hàng $k$ và lặp lại. Ngược lại, thoát khỏi vòng lặp.
   | Nếu $d_{kk} < 0$, nhân hàng $k$ với $-1$.
3. Trả về $P$, $D$ và $Q$. Mỗi phép biến đổi trên các hàng của $D$ cũng được làm trên $P$, và mỗi phép biến đổi trên các cột của $D$ cũng được làm trên $Q$.
:::

Gói `smith` lưu các phần tử dưới dạng giá trị của `math/big`, nên các số không thể tràn. Vòng lặp cho một vị trí đường chéo như sau; các hàm phụ `addRow` và `addCol` cộng một bội của một hàng hoặc cột vào một hàng hoặc cột khác, trong $D$ và trong $P$ hoặc $Q$.

```go file=examples/A3/smith/smith.go region=pivot
for {
    i, j := smallest(d, k)
    if i < 0 {
        return p, d, q // the rest of d is 0
    }
    d[k], d[i], p[k], p[i] = d[i], d[k], p[i], p[k]
    for _, m := range []Matrix{d, q} {
        for _, row := range m {
            row[k], row[j] = row[j], row[k]
        }
    }
    if !reduce(d, p, q, k) {
        continue // a remainder is smaller than the pivot
    }
    bad := -1
    for i := k + 1; i < len(d) && bad < 0; i++ {
        for j := k + 1; j < len(d[i]); j++ {
            if r.Rem(d[i][j], d[k][k]).Sign() != 0 {
                bad = i
                break
            }
        }
    }
    if bad < 0 {
        break // the pivot divides every entry below and right of it
    }
    addRow(d, p, k, bad, one)
}
```

## Một ví dụ chi tiết

Cho
$$ A = \begin{pmatrix} 2 & 4 & 4 \\ -6 & 6 & 12 \\ 10 & -4 & -16 \end{pmatrix} . $$
@fig:fab-smith-steps cho thấy các bước. Phần tử trụ $2$ chia hết mọi phần tử của hàng và cột thứ nhất. Ở bước (1), ta cộng 3 lần hàng 1 vào hàng 2, trừ 5 lần hàng 1 khỏi hàng 3, và trừ 2 lần cột 1 khỏi các cột 2 và 3. Phần còn lại của ma trận là
$$ A' = \begin{pmatrix} 18 & 24 \\ -24 & -36 \end{pmatrix} , $$
và mọi phần tử đều chẵn. Phần tử có giá trị tuyệt đối nhỏ nhất trong $A'$ là $18$, và $-24 = (-2) \cdot 18 + 12$, nên phép chia đầu tiên để lại một số dư. Nhanh hơn là cộng hàng 2 vào hàng 3, bước (2), cho phần tử $-6$. Ở bước (3), ta cộng 3 lần hàng 3 vào hàng 2, khử vị trí $(2, 2)$, và đổi chỗ hàng 2 và hàng 3. Ở bước (4), ta trừ 2 lần cột 2 khỏi cột 3 và đổi dấu hàng 2 và hàng 3. Kết quả là
$$ D = \operatorname{diag}(2, 6, 12) , $$
với $2 \mid 6 \mid 12$.

::: figure fig:fab-smith-steps {fig=a3-fab-smith-steps width=1.0}
Dạng Smith của một ma trận $3 \times 3$. Mỗi mũi tên là một nhóm các phép biến đổi hàng và cột nguyên. Các ô tô bóng là các phần tử khác không nằm ngoài đường chéo. Dạng đường chéo $\operatorname{diag}(2, 6, 12)$ đạt được sau bốn bước.
:::

## Dạng Smith là duy nhất

Các ma trận $P$ và $Q$ phụ thuộc vào các lựa chọn của thuật toán, nhưng $D$ thì không. Chứng minh dùng ước chung lớn nhất của các định thức con. Một *định thức con cấp $k \times k$* của $A$ là định thức của ma trận nhận được từ $A$ bằng cách giữ lại $k$ hàng và $k$ cột của nó. Viết $\Delta_k(A)$ cho ước chung lớn nhất của mọi định thức con cấp $k \times k$ của $A$, với $\Delta_k(A) = 0$ khi chúng đều bằng $0$.

::: proposition prop:fab-smith-minors (Dạng Smith từ các định thức con)
Cho $P$ và $Q$ là unimodular. Khi đó $\Delta_k(PAQ) = \Delta_k(A)$ với mỗi $k$. Nếu $D = \operatorname{diag}(d_1, \dots, d_r)$ là một dạng Smith của $A$, thì
$$ d_1 d_2 \cdots d_k = \Delta_k(A) \qquad (1 \leq k \leq r) . $$
Vậy dạng Smith của $A$ là duy nhất.
:::

::: proof
Mỗi hàng của $PA$ là một tổ hợp nguyên của các hàng của $A$. Lấy một định thức con cấp $k \times k$ của $PA$, và viết mỗi hàng của nó thành một tổ hợp như vậy. Định thức tuyến tính theo mỗi hàng (@def:determinant), nên định thức con là một tổ hợp nguyên của các định thức của những ma trận $k \times k$ có các hàng là hàng của $A$, cắt bớt còn $k$ cột đã chọn. Mỗi định thức này là một định thức con cấp $k \times k$ của $A$, hoặc bằng $0$ khi có một hàng lặp lại, hoặc là một định thức con của $A$ sai khác dấu khi các hàng theo thứ tự khác. Vậy $\Delta_k(A)$ chia hết mọi định thức con cấp $k \times k$ của $PA$, và $\Delta_k(A) \mid \Delta_k(PA)$. Vì $A = P^{-1}(PA)$ và $P^{-1}$ unimodular, nên cũng có $\Delta_k(PA) \mid \Delta_k(A)$. Cả hai đều lớn hơn hoặc bằng $0$, nên chúng bằng nhau. Cùng lập luận đó với các cột cho $\Delta_k(AQ) = \Delta_k(A)$.

Với $D$ ở dạng Smith, một định thức con cấp $k \times k$ bằng $0$ trừ khi các hàng và cột của nó là cùng $k$ chỉ số $i_1 < \dots < i_k$, và khi đó nó bằng $d_{i_1} \cdots d_{i_k}$. Vì $d_j \mid d_{i_j}$ với mỗi $j$, mọi tích như vậy là một bội của $d_1 \cdots d_k$, mà bản thân nó là một định thức con. Vậy $\Delta_k(D) = d_1 \cdots d_k$. Nếu $D$ và $D'$ là hai dạng Smith của $A$, thì $d_1 \cdots d_k = d'_1 \cdots d'_k$ với mọi $k$. Đi lên theo $k$, hoặc cả hai tích đều bằng $0$ từ một $k$ nào đó trở đi, hoặc $d_k = d'_k$ bằng phép chia. Trong cả hai trường hợp, $D = D'$.
:::

Với ví dụ ở trên, các phần tử của $A$ có $\gcd$ bằng $2$, nên $d_1 = 2$. Các định thức con cấp $2 \times 2$ có $\gcd$ bằng $12$, và $\det A = -144$. Vậy $d_2 = 12/2 = 6$ và $d_3 = 144/12 = 12$, như đã tìm được. Với $\begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix}$, các định thức con cho $d_1 = 2$ và $d_1 d_2 = |16 - 24| = 8$, nên dạng Smith là $\operatorname{diag}(2, 4)$ mà không cần tính $P$ và $Q$. Các định thức con là một cách kiểm tra tốt, nhưng chúng chậm với các ma trận lớn, vì có rất nhiều định thức con.

::: check chk:fab-smith
1. Tìm dạng Smith của $\begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix}$ bằng các phép biến đổi hàng và cột, và so sánh với các định thức con.
2. Tìm dạng Smith của ma trận $1 \times 3$ $\begin{pmatrix} 6 & 10 & 15 \end{pmatrix}$.
3. Giải thích vì sao dạng Smith của một ma trận unimodular là ma trận đơn vị.
:::

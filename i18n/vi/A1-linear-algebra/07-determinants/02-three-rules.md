---
title: Ba quy tắc
source: content/A1-linear-algebra/07-determinants/02-three-rules.md
source_hash: "7782a1f1"
translator: agent
reviewed_by: ""
---

Bây giờ ta viết $n$ cạnh của một hình hộp thành các hàng $\mathbf{r}_1, \dots, \mathbf{r}_n$ của một ma trận $A$ cỡ $n \times n$, và tìm một số $D(A)$ có các tính chất của @sec:volume. Tính chất thứ hai ở mục đó, tính chất kéo giãn, là một nửa của một quy tắc mạnh hơn. Giữ cố định mọi hàng trừ hàng $i$. Khi đó $D$ là một hàm tuyến tính của hàng $i$: nó tương thích với tổng và bội của hàng đó, giống như tích $A\mathbf{x}$ tương thích với tổng và bội của $\mathbf{x}$ (@prop:mulvec-linear).

Với tổng, lấy hai hình bình hành có chung cạnh $\mathbf{u}$, và có cạnh thứ hai là $\mathbf{v}$ và $\mathbf{w}$. Chiều cao của $\mathbf{v} + \mathbf{w}$ so với đường thẳng chứa $\mathbf{u}$ bằng tổng chiều cao của $\mathbf{v}$ và của $\mathbf{w}$. Vậy diện tích hình bình hành dựng trên $\mathbf{u}$, $\mathbf{v} + \mathbf{w}$ bằng tổng hai diện tích kia, như @fig:linearity-in-a-row cho thấy. Với diện tích có dấu, điều này đúng mà không cần điều kiện gì: $D(\mathbf{u}, \mathbf{v} + \mathbf{w}) = D(\mathbf{u}, \mathbf{v}) + D(\mathbf{u}, \mathbf{w})$. Theo tọa độ, đó là đẳng thức $a(d + d') - b(c + c') = (ad - bc) + (ad' - bc')$.

::: figure fig:linearity-in-a-row {fig=a1-linearity-in-a-row width=0.95}
Diện tích tuyến tính theo một cạnh. (a) Hình bình hành dựng trên $\mathbf{u} = (3, 0)$, $\mathbf{v} = (0.5, 1)$ và hình bình hành dựng trên $\mathbf{u}$, $\mathbf{w} = (1, 1.5)$ có diện tích 3 và 4.5. (b) Hình bình hành dựng trên $\mathbf{u}$ và $\mathbf{v} + \mathbf{w} = (1.5, 2.5)$ có chiều cao $1 + 1.5$ so với đường thẳng chứa $\mathbf{u}$, và có diện tích $3 + 4.5 = 7.5$.
:::

::: definition def:determinant (Định thức)
Một hàm định thức cho các ma trận cỡ $n \times n$ là một quy tắc $D$ gán cho mỗi ma trận $A$ cỡ $n \times n$ một số $D(A)$, với ba tính chất sau:

1. $D$ tuyến tính theo từng hàng: nếu các hàng khác giữ cố định thì $D(\dots, \mathbf{r} + \mathbf{s}, \dots) = D(\dots, \mathbf{r}, \dots) + D(\dots, \mathbf{s}, \dots)$ và $D(\dots, c\mathbf{r}, \dots) = c\, D(\dots, \mathbf{r}, \dots)$ ở mỗi vị trí;
2. nếu $A$ có hai hàng bằng nhau thì $D(A) = 0$;
3. $D(I) = 1$.

Theo @thm:det-unique, với mỗi $n$ có đúng một hàm định thức. Giá trị của nó tại $A$ là **định thức** của $A$, ký hiệu $\det A$ hoặc $|A|$.
:::

::: lean def:determinant
:::

Trong cách viết với hai gạch đứng, các hàng được đặt giữa hai đường thẳng đứng: $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = \det \begin{bmatrix} a & b \\ c & d \end{bmatrix}$. Với $n = 1$, hàm định thức duy nhất là $D([a]) = a$, vì theo quy tắc 1 và 3 ta có $D([a]) = a\,D([1]) = a$.

Ba quy tắc này đủ để tính toán. Đây là trường hợp $2 \times 2$. Viết các hàng thành $(a, b) = a\mathbf{e}_1 + b\mathbf{e}_2$ và $(c, d) = c\mathbf{e}_1 + d\mathbf{e}_2$, rồi dùng quy tắc 1 cho hàng 1, sau đó cho hàng 2:
$$ D\!\begin{bmatrix} a & b \\ c & d \end{bmatrix} = ac\, D(\mathbf{e}_1, \mathbf{e}_1) + ad\, D(\mathbf{e}_1, \mathbf{e}_2) + bc\, D(\mathbf{e}_2, \mathbf{e}_1) + bd\, D(\mathbf{e}_2, \mathbf{e}_2) . $$
Quy tắc 2 triệt tiêu số hạng đầu và số hạng cuối, còn quy tắc 3 cho $D(\mathbf{e}_1, \mathbf{e}_2) = 1$. Mệnh đề tiếp theo cho $D(\mathbf{e}_2, \mathbf{e}_1) = -1$. Vậy
$$ \det \begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc , $$ {#eq:det-two}
chính là diện tích có dấu của @sec:volume, và cũng là số mà @eq:inverse-two dùng để quyết định ma trận có nghịch đảo hay không.

## Ba hệ quả

Ba quy tắc cho biết tác động của từng phép biến đổi hàng của Chương 2.

::: proposition prop:axiom-consequences (Các phép biến đổi hàng và hàm định thức)
Cho $D$ là một hàm định thức, và $A$ là một ma trận cỡ $n \times n$.

1. Nếu $A$ có một hàng bằng không thì $D(A) = 0$.
2. Nếu $B$ nhận được từ $A$ bằng cách đổi chỗ hai hàng thì $D(B) = -D(A)$.
3. Nếu $B$ nhận được từ $A$ bằng cách cộng $c$ lần hàng $j$ vào hàng $i$, với $i \neq j$, thì $D(B) = D(A)$.
:::

::: proof
*Phần 1.* Một hàng bằng không thì bằng $0$ nhân với chính nó, nên theo quy tắc 1, $D(A) = 0 \cdot D(A) = 0$.

*Phần 3.* Theo quy tắc 1 cho hàng $i$, $D(\dots, \mathbf{r}_i + c\mathbf{r}_j, \dots, \mathbf{r}_j, \dots) = D(\dots, \mathbf{r}_i, \dots, \mathbf{r}_j, \dots) + c\, D(\dots, \mathbf{r}_j, \dots, \mathbf{r}_j, \dots)$. Ma trận cuối cùng có hàng $j$ ở hai vị trí, nên theo quy tắc 2, giá trị của nó bằng 0.

*Phần 2.* Ta chỉ viết hàng $i$ và hàng $j$, vì các hàng khác giữ cố định. Ma trận có $\mathbf{r}_i + \mathbf{r}_j$ ở cả hai vị trí có hai hàng bằng nhau. Theo quy tắc 2, rồi theo quy tắc 1 ở cả hai vị trí,
$$ 0 = D(\mathbf{r}_i + \mathbf{r}_j, \mathbf{r}_i + \mathbf{r}_j) = D(\mathbf{r}_i, \mathbf{r}_i) + D(\mathbf{r}_i, \mathbf{r}_j) + D(\mathbf{r}_j, \mathbf{r}_i) + D(\mathbf{r}_j, \mathbf{r}_j) . $$
Số hạng đầu và số hạng cuối bằng 0 theo quy tắc 2. Vậy $D(\mathbf{r}_j, \mathbf{r}_i) = -D(\mathbf{r}_i, \mathbf{r}_j)$.
:::

::: lean prop:axiom-consequences
:::

Phép biến đổi hàng thứ ba của Chương 2, $R_i \to cR_i$ với $c \neq 0$, nhân $D$ với $c$; đó chính là quy tắc 1. Vậy mỗi phép biến đổi hàng nhân giá trị của $D$ với một số không phụ thuộc vào $D$: với $-1$, với $c$, hoặc với $1$. Phần 3 chính là phép trượt của @fig:shear-preserves-area, giờ đây với mọi cỡ.

## Đúng một định thức

::: theorem thm:det-unique (Đúng một định thức)
Với mỗi $n \ge 1$, có đúng một hàm định thức cho các ma trận cỡ $n \times n$.
:::

::: proof
Trước hết, có nhiều nhất một hàm. Cho $D$ và $D'$ là hai hàm định thức, và $A$ là một ma trận cỡ $n \times n$. Phép khử Gauss-Jordan (@alg:gauss-jordan) đưa $A$ bằng các phép biến đổi hàng về dạng bậc thang rút gọn $R$ của nó. Theo @prop:axiom-consequences và quy tắc 1, mỗi phép biến đổi nhân $D$ và $D'$ với cùng một số khác không. Vậy $D(R) = m\,D(A)$ và $D'(R) = m\,D'(A)$ với cùng một số $m \neq 0$. Nếu $R = I$ thì $D(R) = D'(R) = 1$ theo quy tắc 3. Nếu $R \neq I$ thì $R$ có ít hơn $n$ phần tử trụ, nên hàng cuối của nó bằng không, và $D(R) = D'(R) = 0$ theo phần 1 của @prop:axiom-consequences. Trong cả hai trường hợp, $D(R) = D'(R)$, do đó $D(A) = D'(A)$.

Thứ hai, hàm như vậy tồn tại. @thm:det-formula trong @sec:permutations viết ra một hàm và kiểm tra ba quy tắc cho nó.
:::

::: lean thm:det-unique
:::

Chứng minh tính duy nhất cũng là một phương pháp tính. Nó tính $\det A$ từ các phép biến đổi hàng rút gọn $A$, và @sec:by-elimination làm cho phương pháp này nhanh. Sự tồn tại thì cần nhiều công sức hơn, vì phương pháp trên không cho thấy hai cách rút gọn $A$ khác nhau cho cùng một số. Một công thức không phụ thuộc vào lựa chọn nào sẽ giải quyết vấn đề này.

::: remark rem:exchange-rule (Một dạng khác của quy tắc 2)
Nhiều sách lấy phần 2 của @prop:axiom-consequences làm quy tắc thay cho quy tắc 2: đổi chỗ hai hàng thì đổi dấu. Với số thực và số phức, hai dạng này nói cùng một điều. Nếu $A$ có hai hàng bằng nhau thì đổi chỗ chúng không làm $A$ thay đổi nhưng làm đổi dấu $D(A)$, nên $D(A) = -D(A)$, và $D(A) = 0$. Bước cuối cùng chia cho 2. Trong trường có hai phần tử 0 và 1 của @sec:general-solution, nơi $1 + 1 = 0$, dạng đổi chỗ không nói gì về các hàng bằng nhau, và quy tắc 2 mới là quy tắc đúng. @exr:lights-out tính toán trong trường đó.
:::

::: pitfall pit:det-sum
Định thức tuyến tính theo từng hàng, chứ không tuyến tính theo cả ma trận. Nói chung $\det(A + B) \neq \det A + \det B$. Với $A = B = I_2$, vế trái là $\det(2I_2) = 4$ còn vế phải là 2.
:::

::: pitfall pit:det-scalar
Nhân cả ma trận với $c$ là nhân mỗi hàng trong $n$ hàng của nó với $c$. Vậy $\det(cA) = c^n \det A$, chứ không phải $c \det A$. Tăng gấp đôi mọi cạnh của một hình lập phương trong không gian thì thể tích của nó được nhân với $2^3 = 8$.
:::

::: check chk:three-rules
1. Chỉ dùng ba quy tắc để tìm $\det \begin{bmatrix} 0 & 3 \\ 2 & 0 \end{bmatrix}$.
2. Một ma trận $A$ cỡ $3 \times 3$ có $\det A = 5$. Tìm $\det(2A)$, $\det(-A)$, và định thức của ma trận nhận được từ $A$ bằng cách đổi chỗ hàng 1 và hàng 3.
3. Hàng 3 của $A$ bằng hàng 1 cộng hàng 2. Chứng minh rằng $\det A = 0$.
:::

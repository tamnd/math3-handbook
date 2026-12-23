---
title: Ma trận trên F[x] và dạng Smith
source: content/A2-advanced-linear-algebra/07-rational-form/03-rcf-smith.md
source_hash: "bf3610a5"
translator: agent
reviewed_by: ""
---

Các bất biến của $A$ đến từ ma trận $xI - A$, có các phần tử là đa thức. Mục này rút gọn những ma trận như vậy bằng các phép biến đổi hàng và cột, như A1 đã rút gọn các ma trận số. Khác biệt là ta chỉ chia được cho các hằng số khác không, tức các đa thức bậc $0$. Vậy đích đến không phải là ma trận đơn vị mà là một ma trận chéo gồm các đa thức.

## Các phép biến đổi sơ cấp trên F[x]

Cho $M$ là một ma trận cỡ $m \times k$ với các phần tử trong $F[x]$. Các phép biến đổi sơ cấp trên các hàng của nó là:

1. đổi chỗ hai hàng;
2. nhân một hàng với một hằng số khác không $c$ trong $F$;
3. cộng $q$ lần một hàng vào một hàng khác, với một đa thức $q$ trong $F[x]$.

Các phép biến đổi cột cũng vậy với các cột. Mỗi phép biến đổi có một phép ngược cùng loại: phép thứ ba được hoàn tác bằng $-q$. Mỗi phép biến đổi là phép nhân với một ma trận sơ cấp trên $F[x]$, bên trái cho hàng và bên phải cho cột. Hai ma trận [tương đương trên F[x]]{.idx}, viết $M \approx N$, khi một dãy hữu hạn các phép biến đổi sơ cấp đưa $M$ tới $N$. Khi đó $N = PMQ$ với $P$ và $Q$ là tích của các ma trận sơ cấp, và $\det P$ và $\det Q$ là các hằng số khác không.

Không được nhân một hàng với $x$. Phép ngược của nó sẽ nhân với $1/x$, mà đó không phải là một đa thức.

::: definition def:rcf-smith-form (Dạng Smith)
Một ma trận cỡ $m \times k$ trên $F[x]$ ở **dạng Smith** nếu nó là ma trận chéo,
$$ \operatorname{diag}(d_1, d_2, \dots, d_r, 0, \dots, 0), $$
với mỗi $d_i$ chuẩn hóa và $d_1 \mid d_2 \mid \dots \mid d_r$. Các số không ở cuối có thể không có.
:::

::: lean def:rcf-smith-form
:::

Để chứng minh dạng Smith tồn tại và duy nhất, ta cần một bất biến của các phép biến đổi. Với $1 \leq j \leq \min(m, k)$, cho $D_j(M)$ là ước chung lớn nhất chuẩn hóa của mọi định thức con cấp $j \times j$ của $M$, hoặc $0$ nếu mọi định thức con đó bằng $0$.

::: lemma lem:rcf-minors (Ước chung lớn nhất của các định thức con) {lean="none: Mathlib không có ước chung lớn nhất của các định thức con của một ma trận trên một vành đa thức, tức các ước định thức"}
Nếu $M \approx N$ thì $D_j(M) = D_j(N)$ với mọi $j$.
:::

::: proof
Chỉ cần kiểm tra một phép biến đổi hàng; với cột cũng vậy. Một phép đổi chỗ hay một nhân tử hằng thay đổi mỗi định thức con cấp $j \times j$ nhiều nhất bởi một nhân tử hằng. Cho $N$ có được từ $M$ bằng cách cộng $q$ lần hàng $s$ vào hàng $t$. Một định thức con cấp $j \times j$ của $N$ không dùng hàng $t$, hoặc dùng cả hai hàng $s$ và $t$, bằng định thức con tương ứng của $M$. Một định thức con dùng hàng $t$ nhưng không dùng hàng $s$ bằng định thức con của $M$ cộng $q$ lần một định thức con của $M$, theo quy tắc cho một tổng trong một hàng (A1, @thm:det-unique). Trong mọi trường hợp định thức con của $N$ là một tổ hợp các định thức con của $M$ trên $F[x]$, nên $D_j(M)$ chia hết $D_j(N)$. Phép ngược cho chiều ngược lại, và cả hai đều chuẩn hóa.
:::

::: theorem thm:rcf-smith-form (Dạng Smith) {lean="none: Mathlib có dạng chuẩn Smith của một môđun con trên một miền iđêan chính, nhưng không có dạng Smith của một ma trận trên F[x] với các phần tử tính từ các định thức con"}
Mọi ma trận $M$ trên $F[x]$ tương đương với đúng một ma trận ở dạng Smith. Các phần tử trên đường chéo của nó là
$$ d_1 = D_1(M), \qquad d_j = \frac{D_j(M)}{D_{j-1}(M)} \quad (j = 2, \dots, r), $$
trong đó $r$ là $j$ lớn nhất với $D_j(M) \neq 0$.
:::

::: proof
Sự tồn tại. Nếu $M = 0$ thì không có gì phải làm. Nếu không, chuyển một phần tử có bậc nhỏ nhất tới vị trí $(1, 1)$, và gọi nó là phần tử trụ $a$. Chia mỗi phần tử khác $b$ của cột $1$ cho $a$, dưới dạng $b = qa + r$ với $\deg r < \deg a$ (@prop:minp-division). Trừ $q$ lần hàng $1$ khỏi hàng của $b$, điều này để lại $r$ ở chỗ của nó. Làm tương tự cho hàng $1$ bằng các phép biến đổi cột. Nếu có một số dư khác $0$, nó có bậc nhỏ hơn $a$, và ta bắt đầu lại với nó làm phần tử trụ. Nếu mọi số dư bằng $0$, hàng và cột thứ nhất bằng $0$ trừ $a$. Nếu $a$ chia hết mọi phần tử khác, ta dừng. Nếu không, cộng hàng của một phần tử mà $a$ không chia hết vào hàng $1$, và bắt đầu lại: phép chia để lại một số dư có bậc nhỏ hơn. Bậc của phần tử trụ giảm sau mỗi lần bắt đầu lại, nên quá trình dừng. Chuẩn hóa $a$, và lặp lại trên ma trận đã bỏ hàng $1$ và cột $1$. Các phần tử của nó là bội của $a$, nên mỗi phần tử trụ về sau là một bội của $a$.

Tính duy nhất. Với một ma trận $\operatorname{diag}(d_1, \dots, d_r, 0, \dots)$ ở dạng Smith, một định thức con cấp $j \times j$ khác không là tích của $j$ trong số các $d_i$. Vì $d_1 \mid d_2 \mid \dots$, mỗi tích như vậy là một bội của $d_1 d_2 \cdots d_j$, cũng là một tích như vậy. Vậy $D_j = d_1 \cdots d_j$ với $j \leq r$, và $D_j = 0$ với $j > r$. Theo @lem:rcf-minors các ước chung lớn nhất này là như nhau đối với $M$, và chúng cho các $d_j$ như trong phát biểu.
:::

Chứng minh sự tồn tại là một thuật toán. Nó chỉ dùng phép chia có dư, nên nó chạy được trên mọi trường mà ta tính toán chính xác được. Hàm `Smith` của `examples/A2/smith` chạy nó trên $\mathbb{Q}$.

::: algorithm alg:rcf-smith (Dạng Smith)
1. với $k = 1, 2, \dots$ khi các hàng và cột từ $k$ trở đi còn một phần tử khác không
2. | chuyển một phần tử khác không có bậc nhỏ nhất tới $(k, k)$
3. | chia phần còn lại của cột $k$ và hàng $k$ cho nó, và trừ đi các bội
4. | nếu một số dư khác $0$, quay lại bước 2
5. | nếu $(k, k)$ không chia hết một phần tử $(i, j)$ với $i, j > k$, cộng hàng $i$ vào hàng $k$ và quay lại bước 2
6. | chuẩn hóa phần tử $(k, k)$
7. trả về đường chéo
:::

::: example ex:rcf-smith-two (Một dạng Smith cỡ 2 x 2)
Cho $M = \begin{bmatrix} x^2 & x + 1 \\ x - 1 & x^2 \end{bmatrix}$ trên $\mathbb{Q}[x]$. Phần tử trụ là $x + 1$, có bậc $1$. Đổi chỗ các cột. Vì $x^2 = (x - 1)(x + 1) + 1$, trừ $x - 1$ lần hàng $1$ khỏi hàng $2$, và $x - 1$ lần cột $1$ khỏi cột $2$:
$$ \begin{bmatrix} x + 1 & x^2 \\ x^2 & x - 1 \end{bmatrix} \approx \begin{bmatrix} x + 1 & 1 \\ 1 & x^2 - x^3 \end{bmatrix}. $$
Các số dư là $1$, có bậc $0$, nên $1$ là phần tử trụ mới. Đổi chỗ các hàng, trừ $x + 1$ lần hàng $1$ khỏi hàng $2$, và khử các phần tử còn lại của hàng $1$:
$$ \begin{bmatrix} 1 & x^2 - x^3 \\ x + 1 & 1 \end{bmatrix} \approx \begin{bmatrix} 1 & 0 \\ 0 & x^4 - x^2 + 1 \end{bmatrix}. $$
Để kiểm tra, $D_1 = 1$ và $D_2 = \det M = x^4 - x^2 + 1$. @fig:rcf-smith-steps theo dõi các bậc.
:::

::: figure fig:rcf-smith-steps {fig=a2-rcf-smith-steps width=1.0}
Bậc của các phần tử của $M$ trong @ex:rcf-smith-two qua thuật toán. Một dấu gạch là một phần tử bằng không. Phần tử trụ, được đóng khung, có bậc $1$, rồi $0$. Phần tử ở $(2, 2)$ nhận bậc $4 = \deg \det M$.
:::

Với các ma trận lớn hơn, công thức $d_j = D_j / D_{j-1}$ là một phép kiểm tra tốt, và với các ma trận nhỏ nó thường là cách nhanh nhất. @fig:rcf-smith-diagonal cho thấy hình dạng của một dạng Smith cùng các ước chung lớn nhất của nó.

::: example ex:rcf-smith-jordan (Dạng Smith của xI - J)
Cho $J = J_2(2) \oplus J_1(2)$ và
$$ xI - J = \begin{bmatrix} x - 2 & -1 & 0 \\ 0 & x - 2 & 0 \\ 0 & 0 & x - 2 \end{bmatrix}. $$
Phần tử $-1$ cho $D_1 = 1$. Mỗi định thức con cấp $2 \times 2$ là một bội của $x - 2$, và định thức con của các hàng $1, 3$ và các cột $2, 3$ là $-(x - 2)$. Vậy $D_2 = x - 2$. Cuối cùng, $D_3 = (x - 2)^3$. Dạng Smith là $\operatorname{diag}(1, x - 2, (x - 2)^2)$.
:::

::: figure fig:rcf-smith-diagonal {fig=a2-rcf-smith-diagonal width=0.8}
Một ma trận cỡ $3 \times 4$ ở dạng Smith, với $d_1 = 1$, $d_2 = x$ và $d_3 = x^2 (x + 1)$. Mỗi mũi tên là một quan hệ chia hết. Bên phải là các ước chung lớn nhất của các định thức con, $D_j = d_1 \cdots d_j$.
:::

::: pitfall pit:rcf-row-only (Phép biến đổi hàng cần phép biến đổi cột)
Chỉ với các phép biến đổi hàng, $M$ đạt tới một dạng tam giác (dạng Hermite), nhưng nói chung không đạt tới dạng chéo. Lấy $M = \begin{bmatrix} x & 1 \\ 0 & x \end{bmatrix}$. Mỗi hàng mà các phép biến đổi hàng tạo ra là $f \cdot (x, 1) + g \cdot (0, x)$. Một hàng như vậy có dạng $(a, 0)$ chỉ khi $f = -gx$, và khi đó $a = -gx^2$. Một hàng $(0, b)$ cần $f = 0$, nên $b$ là một bội của $x$. Vậy một dạng chéo $\operatorname{diag}(a, b)$ sẽ có $\det$ là một bội của $x^3$, không phải $x^2$. Khi có thêm các phép biến đổi cột, dạng Smith là $\operatorname{diag}(1, x^2)$.
:::

::: check chk:rcf-smith
Tìm dạng Smith của $\begin{bmatrix} x & 0 \\ 0 & x + 1 \end{bmatrix}$ và của $\begin{bmatrix} x - 1 & 0 \\ 0 & x - 1 \end{bmatrix}$ trên $\mathbb{Q}[x]$, từ các ước chung lớn nhất của các định thức con.
:::

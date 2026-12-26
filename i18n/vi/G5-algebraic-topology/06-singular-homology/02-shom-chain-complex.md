---
title: "Phức xích"
source: content/G5-algebraic-topology/06-singular-homology/02-shom-chain-complex.md
source_hash: "749b4c0b"
translator: agent
reviewed_by: ""
---

Mặt xuyến của @sec:shom-examples cho một dãy các nhóm abel tự do, mỗi chiều một nhóm, cùng với một ánh xạ biên từ mỗi nhóm xuống nhóm có chiều thấp hơn một bậc. Lấy biên hai lần liên tiếp thì được không. Mục này nghiên cứu các dãy như vậy như những đối tượng đại số, tách khỏi mọi không gian. Đồng điều của chúng là thương của một hạt nhân theo một ảnh, và với các nhóm tự do hữu hạn sinh, ta đọc được nó từ các dạng chuẩn Smith của các ma trận nguyên.

## Các phức và đồng điều của chúng

::: definition def:shom-chain-complex (Phức xích)
Một **phức xích các nhóm abel** $C$ là một họ các nhóm abel $C_n$, mỗi $n \in \mathbb{Z}$ một nhóm, cùng với các đồng cấu $\partial_n \colon C_n \to C_{n-1}$ sao cho
$$ \partial_{n-1} \circ \partial_n = 0 \qquad \text{for each } n . $$ {#eq:shom-dd-zero}
Ánh xạ $\partial_n$ là **đồng cấu biên** bậc $n$. Các phần tử của $Z_n(C) = \ker \partial_n$ là các chu trình $n$ chiều, và các phần tử của $B_n(C) = \operatorname{im} \partial_{n+1}$ là các biên $n$ chiều. **Nhóm đồng điều của một phức xích** ở bậc $n$ là thương
$$ H_n(C) = Z_n(C) / B_n(C) . $$
:::

::: lean def:shom-chain-complex
:::

Điều kiện @eq:shom-dd-zero nói rằng $B_n(C) \subseteq Z_n(C)$, nên thương này được xác định. Hai chu trình trong cùng một lớp được gọi là đồng điều với nhau: chúng sai khác nhau một biên. Ta thường bỏ chỉ số và viết $\partial \partial = 0$. Trong mọi ví dụ của ta, $C_n = 0$ khi $n < 0$, và trong các ví dụ hữu hạn thì điều đó cũng đúng khi $n$ lớn. Ta viết một phức như vậy thành một hàng các ánh xạ từ trái sang phải,
$$ \cdots \to C_2 \xrightarrow{\partial_2} C_1 \xrightarrow{\partial_1} C_0 \to 0 . $$

Một phức là khớp tại $C_n$ khi $\ker \partial_n = \operatorname{im} \partial_{n+1}$, theo nghĩa của @def:quo-exact-sequence. Vậy $H_n(C) = 0$ nói rằng $C$ khớp tại $C_n$, và đồng điều đo mức độ phức còn cách xa tính khớp.

Chẳng hạn, cho $C_1 = C_0 = \mathbb{Z}$ với $\partial_1$ là phép nhân với $2$, và cho mọi nhóm khác bằng $0$. Khi đó $Z_1 = \ker \partial_1 = 0$, $Z_0 = \mathbb{Z}$ và $B_0 = 2 \mathbb{Z}$. Vậy $H_1(C) = 0$ và $H_0(C) = \mathbb{Z}/2$. Một phức tự do có thể có đồng điều có xoắn, và điều này xảy ra với $\mathbb{R}P^2$ trong @sec:shom-simplicial.

## Ánh xạ xích

::: definition def:shom-chain-map (Ánh xạ xích)
Cho $C$ và $D$ là các phức xích. Một **ánh xạ xích** $f \colon C \to D$ là một họ các đồng cấu $f_n \colon C_n \to D_n$ với
$$ \partial_n \circ f_n = f_{n-1} \circ \partial_n \qquad \text{for each } n . $$
:::

::: lean def:shom-chain-map
:::

Hình vuông các ánh xạ từ $C_n$ tới $D_{n-1}$ giao hoán: ta có thể áp dụng $f$ rồi lấy biên của $D$, hoặc lấy biên của $C$ rồi áp dụng $f$. Ánh xạ đồng nhất là một ánh xạ xích, và hợp thành của các ánh xạ xích cũng vậy.

::: proposition prop:shom-chain-map-homology (Ánh xạ xích tác động lên đồng điều)
Một ánh xạ xích $f \colon C \to D$ gửi chu trình thành chu trình và biên thành biên. Vậy nó cảm sinh các đồng cấu
$$ f_* \colon H_n(C) \to H_n(D) , \qquad f_*[z] = [f_n(z)] . $$
Với các ánh xạ xích $f \colon C \to D$ và $g \colon D \to E$, ta có $(g \circ f)_* = g_* \circ f_*$, và ánh xạ đồng nhất của $C$ cảm sinh ánh xạ đồng nhất của $H_n(C)$.
:::

::: proof
Nếu $\partial z = 0$ thì $\partial f(z) = f(\partial z) = 0$. Nếu $z = \partial c$ thì $f(z) = f(\partial c) = \partial f(c)$. Vậy $f_n$ ánh xạ $Z_n(C)$ vào $Z_n(D)$ và $B_n(C)$ vào $B_n(D)$, và nó cảm sinh một đồng cấu giữa các thương. Cả hai công thức cho hợp thành đều đúng trên các đại diện: $(g \circ f)_*[z] = [g(f(z))] = g_* f_* [z]$.
:::

::: lean prop:shom-chain-map-homology
:::

## Đồng luân xích

Hai ánh xạ xích có thể cảm sinh cùng một ánh xạ trên đồng điều mà không bằng nhau. Lý do đại số là một đồng luân xích. Mục 6.5 dựng một đồng luân xích từ mỗi đồng luân giữa các ánh xạ giữa các không gian.

::: definition def:shom-chain-homotopy (Đồng luân xích)
Cho $f, g \colon C \to D$ là các ánh xạ xích. Một **đồng luân xích** từ $f$ tới $g$ là một họ các đồng cấu $s_n \colon C_n \to D_{n+1}$ với
$$ \partial_{n+1} \circ s_n + s_{n-1} \circ \partial_n = g_n - f_n \qquad \text{for each } n . $$ {#eq:shom-chain-homotopy}
Khi có một đồng luân xích như vậy, ta nói $f$ và $g$ đồng luân xích với nhau.
:::

::: lean def:shom-chain-homotopy
:::

Các ánh xạ $s_n$ tăng bậc lên một, nên chúng không phải là một ánh xạ xích. Mỗi số hạng trong hai số hạng của @eq:shom-chain-homotopy là một hợp thành $C_n \to D_n$.

::: proposition prop:shom-chain-homotopy (Các ánh xạ đồng luân xích trùng nhau trên đồng điều)
Nếu $f, g \colon C \to D$ đồng luân xích với nhau thì $f_* = g_* \colon H_n(C) \to H_n(D)$ với mọi $n$.
:::

::: proof
Cho $z$ là một chu trình $n$ chiều. Khi đó $\partial z = 0$, nên @eq:shom-chain-homotopy cho $g(z) - f(z) = \partial s(z) + s(\partial z) = \partial s(z)$. Đây là một biên, nên $[g(z)] = [f(z)]$.
:::

::: lean prop:shom-chain-homotopy
:::

Đồng luân xích là một quan hệ tương đương trên các ánh xạ xích từ $C$ tới $D$. Một ánh xạ xích $f \colon C \to D$ là một tương đương đồng luân xích nếu có một ánh xạ xích $g \colon D \to C$ với hai tính chất. Ánh xạ $g \circ f$ đồng luân xích với ánh xạ đồng nhất của $C$, và $f \circ g$ đồng luân xích với ánh xạ đồng nhất của $D$. Khi đó $g_* f_*$ và $f_* g_*$ là các ánh xạ đồng nhất, theo @prop:shom-chain-map-homology và @prop:shom-chain-homotopy. Vậy $f_*$ là một đẳng cấu ở mỗi bậc.

Chẳng hạn, cho $C$ có $C_1 = C_0 = \mathbb{Z}$ với $\partial_1 = 1$. Ánh xạ không $C \to C$ và ánh xạ đồng nhất của $C$ đồng luân xích với nhau qua $s_0 = 1 \colon C_0 \to C_1$ và $s_1 = 0$. Thật vậy, ở bậc $0$ ta được $\partial_1 s_0 = 1$, và ở bậc $1$ ta được $s_0 \partial_1 = 1$. Vậy $H_n(C) = 0$ với mọi $n$, điều mà ta cũng có thể thấy trực tiếp.

## Đồng điều từ các ma trận

Cho $C$ là một phức với $C_n = \mathbb{Z}^{c_n}$, trong đó $c_n = 0$ khi $n < 0$ và khi $n > N$. Khi đó mỗi $\partial_n$ là phép nhân với một ma trận nguyên $D_n$ có $c_{n-1}$ hàng và $c_n$ cột. Hạng $r_n$ của nó là hạng trên $\mathbb{Q}$. Theo @thm:fab-smith, có các ma trận unimodular $U$ và $V$ sao cho $U D_n V$ có dạng Smith, với các phần tử dương $d_1 \mid d_2 \mid \cdots \mid d_{r_n}$ trên đường chéo, và các số không sau chúng. Các $d_i$ này là các nhân tử bất biến của $D_n$, và $U D_n V$ có cùng hạng $r_n$ với $D_n$. A4 chứng minh cùng dạng đó cho các ma trận trên mọi miền iđêan chính (@thm:snf-smith). Đây là lời hứa của A4: dạng chuẩn Smith tính được đồng điều.

::: theorem thm:shom-snf-homology (Đồng điều qua dạng chuẩn Smith) {lean="none: Mathlib có dạng chuẩn Smith, nhưng không có đồng điều của một phức xích các nhóm tự do tính qua dạng này"}
Cho $C$ là một phức xích với $C_n = \mathbb{Z}^{c_n}$, và cho $\partial_n$ có hạng $r_n$. Cho $d_1, \ldots, d_{r_{n+1}}$ là các nhân tử bất biến dương của $\partial_{n+1}$. Khi đó
$$ H_n(C) \cong \mathbb{Z}^{c_n - r_n - r_{n+1}} \oplus \mathbb{Z}/d_1 \oplus \cdots \oplus \mathbb{Z}/d_{r_{n+1}} . $$ {#eq:shom-snf-homology}
:::

Các nhân tử $\mathbb{Z}/1 = 0$ biến mất, nên phần xoắn của $H_n(C)$ đến từ các nhân tử bất biến của $\partial_{n+1}$ lớn hơn $1$.

::: proof
Cho $U D_{n+1} V$ có dạng Smith, với $U$ và $V$ unimodular. Các cột của $U^{-1}$ tạo thành một cơ sở $e_1, \ldots, e_{c_n}$ của $\mathbb{Z}^{c_n}$. Các cột của $D_{n+1} V$ là $d_1 e_1, \ldots, d_r e_r$ rồi đến các cột không, trong đó $r = r_{n+1}$. Chúng sinh ra $B_n = \operatorname{im} \partial_{n+1}$, vì $V$ khả nghịch. Vậy $B_n$ có cơ sở $d_1 e_1, \ldots, d_r e_r$.

Các vectơ $e_1, \ldots, e_r$ là các chu trình. Thật vậy, $d_i e_i$ là một biên, do đó là một chu trình, nên $d_i \, \partial_n(e_i) = 0$, và $\partial_n(e_i) = 0$ vì $\mathbb{Z}^{c_{n-1}}$ không có xoắn. Cho $A$ là nhóm sinh bởi $e_1, \ldots, e_r$ và $W = Z_n \cap \langle e_{r+1}, \ldots, e_{c_n} \rangle$. Mỗi chu trình $z$ có dạng $a + w$ với $a \in A$ và $w$ thuộc nhóm sinh bởi các vectơ cơ sở còn lại, và $w = z - a$ là một chu trình. Vậy $Z_n = A \oplus W$.

Nhóm $Z_n$ là hạt nhân của $D_n$. Theo @thm:fab-subgroup-free, nó là nhóm tự do. Hạng của nó là số chiều $c_n - r_n$ của hạt nhân của $D_n$ trên $\mathbb{Q}$. Thật vậy, một cơ sở của $Z_n$ vẫn độc lập tuyến tính trên $\mathbb{Q}$. Nó cũng sinh ra hạt nhân đó trên $\mathbb{Q}$: một vectơ hữu tỉ trong hạt nhân, nhân với một mẫu số chung của các thành phần của nó, sẽ nằm trong $Z_n$. Vậy $W$ là nhóm tự do hạng $c_n - r_n - r$. Bây giờ $B_n \subseteq A$, và
$$ H_n = \frac{A \oplus W}{B_n} \cong \frac{A}{B_n} \oplus W \cong \mathbb{Z}/d_1 \oplus \cdots \oplus \mathbb{Z}/d_r \oplus \mathbb{Z}^{c_n - r_n - r} . $$
:::

Với ví dụ $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở trên, $c_1 = c_0 = 1$, $r_1 = 1$ và nhân tử bất biến của $\partial_1$ là $2$. Định lý cho $H_0 \cong \mathbb{Z}^{1 - 0 - 1} \oplus \mathbb{Z}/2$ và $H_1 \cong \mathbb{Z}^{1 - 1 - 0} = 0$, như trước.

Chứng minh cho nhiều hơn các nhóm. Các vectơ $e_i$ với $d_i > 1$ là các chu trình có các lớp sinh ra phần xoắn, và một cơ sở của $W$ cho các chu trình có các lớp tạo thành một cơ sở của phần tự do. Máy tính tìm được chúng từ $U$ và $V$.

## Thuật toán

Phép tính cần hai bước: dạng chuẩn Smith của mỗi ma trận biên, và phép đếm của @thm:shom-snf-homology. Chứng minh của @thm:fab-smith là bước thứ nhất, được viết thành các phép biến đổi hàng và cột.

::: algorithm alg:shom-snf (Dạng chuẩn Smith của một ma trận nguyên)
1. đầu vào: một ma trận nguyên $A$ có $m$ hàng và $n$ cột; đặt $t = 0$
2. nếu khối $A[t..m, t..n]$ bằng không, trả về các phần tử $a_{00}, \ldots, a_{t-1, t-1}$ và hạng $t$
3. đưa một phần tử của khối có giá trị tuyệt đối khác không nhỏ nhất về vị trí $(t, t)$, bằng một phép hoán đổi hai hàng và một phép hoán đổi hai cột
4. với mỗi hàng $i > t$, trừ $q$ lần hàng $t$ khỏi hàng $i$, với $q = \lfloor a_{it} / a_{tt} \rfloor$. Làm tương tự với các cột $j > t$. Nếu còn một phần tử khác không trong hàng $t$ hoặc cột $t$, quay lại bước 3
5. nếu một phần tử $a_{ij}$ với $i, j > t$ không chia hết cho $a_{tt}$, cộng hàng $i$ vào hàng $t$ và quay lại bước 4
6. nếu $a_{tt} < 0$, nhân hàng $t$ với $-1$; đặt $t = t + 1$ và quay lại bước 2
:::

Mỗi lần đi qua bước 3 làm giảm giá trị tuyệt đối nhỏ nhất trong khối, nên các vòng lặp dừng. Các phép biến đổi khả nghịch trên $\mathbb{Z}$, nên chúng giữ nguyên các nhân tử bất biến. Kết quả có $a_{00} \mid a_{11} \mid \cdots$, vì bước 5 làm cho $a_{tt}$ chia hết mọi phần tử về sau.

::: algorithm alg:shom-homology (Đồng điều từ các ma trận biên)
1. đầu vào: các hạng $c_0, \ldots, c_N$ và các ma trận biên $D_1, \ldots, D_N$, với $D_n$ có cỡ $c_{n-1} \times c_n$
2. với mỗi $n$ từ $1$ tới $N$, tìm các nhân tử bất biến của $D_n$ bằng @alg:shom-snf, và cho $r_n$ là số các nhân tử đó; đặt $r_0 = r_{N+1} = 0$
3. với mỗi $n$ từ $0$ tới $N$, cho $b_n = c_n - r_n - r_{n+1}$
4. cho $T_n$ là danh sách các nhân tử bất biến của $D_{n+1}$ lớn hơn $1$
5. trả về $H_n \cong \mathbb{Z}^{b_n} \oplus \bigoplus_{d \in T_n} \mathbb{Z}/d$ với mỗi $n$
:::

Các hàm `SNF` và `Homology` trong `examples/G5/homology/homology.go` làm theo hai thuật toán này. Các phần tử của các ma trận của một phức là $0$ và $\pm 1$, nhưng các phần tử trung gian của @alg:shom-snf có thể lớn lên. Chương trình làm việc với các số nguyên `math/big`, nên chúng không thể tràn số.

::: example ex:shom-triangle (Biên của một tam giác)
Cho $C_1 = \mathbb{Z}^3$ với cơ sở $[0, 1]$, $[0, 2]$, $[1, 2]$, và $C_0 = \mathbb{Z}^3$ với cơ sở $0$, $1$, $2$. Đặt $\partial [i, j] = j - i$. Khi đó
$$ D_1 = \begin{pmatrix} -1 & -1 & 0 \\ 1 & 0 & -1 \\ 0 & 1 & 1 \end{pmatrix} . $$
Cột thứ ba bằng cột thứ hai trừ cột thứ nhất, và hai cột đầu độc lập, nên $r_1 = 2$. @alg:shom-snf rút gọn $D_1$ về $\operatorname{diag}(1, 1, 0)$. Với $r_0 = r_2 = 0$, ta được $H_0 \cong \mathbb{Z}^{3 - 0 - 2} = \mathbb{Z}$ và $H_1 \cong \mathbb{Z}^{3 - 2 - 0} = \mathbb{Z}$. Chu trình $[0, 1] - [0, 2] + [1, 2]$ sinh ra $H_1$: nó chạy một vòng quanh tam giác.
:::

::: check chk:shom-chain-complex
1. Cho $C_2 = \mathbb{Z}$, $C_1 = \mathbb{Z}^2$ và $C_0 = \mathbb{Z}$, với $\partial_2(x) = (3x, 0)$ và $\partial_1(x, y) = 0$. Hãy tìm $H_0$, $H_1$ và $H_2$.
2. Hãy chứng minh rằng một ánh xạ xích $f \colon C \to D$ với $f_n = 0$ với mọi $n$ cảm sinh ánh xạ không, và rằng nó đồng luân xích với $f' = 0$ qua $s = 0$.
3. Một phức có $c_0 = 4$, $c_1 = 6$, $c_2 = 4$, $r_1 = 3$ và $r_2 = 3$, với mọi nhân tử bất biến bằng $1$. Hãy tìm đồng điều của nó.
:::

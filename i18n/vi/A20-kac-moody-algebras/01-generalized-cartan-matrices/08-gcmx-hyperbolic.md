---
title: "Ma trận hyperbolic"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/08-gcmx-hyperbolic.md
source_hash: "4a890eb1"
translator: agent
reviewed_by: ""
---

Hầu hết các ma trận có kiểu bất định, và không danh sách nào chứa hết chúng. Lớp đầu tiên bên ngoài lớp afin là lớp các ma trận bất định mà mọi phần thực sự của chúng là hữu hạn hoặc afin.

::: definition def:gcmx-hyperbolic (Ma trận hyperbolic) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Một ma trận Cartan suy rộng không phân tích được $A$ là một **ma trận hyperbolic** nếu nó có kiểu bất định và mỗi ma trận con chính thực sự không phân tích được của $A$ có kiểu hữu hạn hoặc kiểu afin. Nó là *hyperbolic compact* nếu mỗi ma trận con ấy có kiểu hữu hạn.
:::

Nói theo sơ đồ: sơ đồ liên thông và bất định, và mỗi sơ đồ con thực sự liên thông là hữu hạn hoặc afin. Mỗi sơ đồ con thực sự liên thông nằm trong một thành phần của sơ đồ bỏ đi một đỉnh. Theo phần 3 của @cor:gcmx-contains và @prop:gcmx-affine-submatrix, chỉ cần xét các thành phần này, mỗi lần bỏ một đỉnh. Hàm `Hyperbolic` trong các chương trình của chúng ta làm đúng như vậy.

## Cỡ hai

Một ma trận $\begin{pmatrix} 2 & -a \\ -b & 2 \end{pmatrix}$ với $a, b \ge 1$ là bất định khi và chỉ khi $ab \ge 5$ (@sec:gcmx-trichotomy). Các ma trận con thực sự của nó là $(2)$, có kiểu hữu hạn. Vậy mọi ma trận như thế là hyperbolic compact, và có vô hạn ma trận như thế. Chẳng hạn, $P_4$ của @eq:gcmx-four là hyperbolic.

## Sơ đồ $E_{10}$

Với $n \ge 4$, cho $E_n$ là cây gồm đường đi $1, 3, 4, \dots, n$ và đỉnh $2$ được nối với $4$, mọi cạnh đều đơn, như trong @fig:gcmx-e10. Với $n = 6, 7, 8$ đây là sơ đồ của danh sách hữu hạn, và $E_9 = T_{2,3,6}$ là $E_8^{(1)}$.

::: figure fig:gcmx-e10 {fig=a20-gcmx-e10 width=0.9}
Các sơ đồ $E_8$, $E_9$ và $E_{10}$ với các định thức của chúng. Mỗi bước thêm một đỉnh ở cuối nhánh dài.
:::

::: proposition prop:gcmx-e10 ($E_{10}$ là hyperbolic) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
1. Với $n \ge 6$, $\det E_n = 9 - n$.
2. $E_{10}$ là hyperbolic, và nó không phải là hyperbolic compact.
3. Với $n \ge 11$, $E_n$ có kiểu bất định và không phải là hyperbolic.
:::

::: proof
Với phần 1, khai triển $\det E_n$ theo hàng của đỉnh cuối $n$, với $n \ge 6$. Hàng này có $2$ ở $n$ và $-1$ ở $n - 1$. Số hạng thứ nhất là $2 \det E_{n-1}$. Trong số hạng thứ hai, cột của $n$ trong định thức con chỉ có một phần tử $\ne 0$, phần tử $-1$ ở hàng $n - 1$, nên số hạng ấy là $-\det E_{n-2}$. Vậy

$$ \det E_n = 2 \det E_{n-1} - \det E_{n-2} , \qquad \text{nghĩa là} \qquad \det E_n - \det E_{n-1} = \det E_{n-1} - \det E_{n-2} . $$

Các hiệu không đổi. Theo @prop:dynk-det, $\det E_7 = 2$ và $\det E_8 = 1$, nên hiệu là $-1$, và $\det E_n = 9 - n$ với mọi $n \ge 6$.

Với phần 2, $\det E_{10} = -1$. Một ma trận kiểu hữu hạn có $\det > 0$ (@thm:gcmx-trichotomy), và một ma trận kiểu afin có $\det = 0$. Vậy $E_{10}$ có kiểu bất định. Bỏ đi một đỉnh $i$. Các thành phần còn lại là:

| $i$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| còn lại | $D_9$ | $A_9$ | $A_1, A_8$ | $A_2, A_1, A_6$ | $A_4, A_5$ | $D_5, A_4$ | $E_6, A_3$ | $E_7, A_2$ | $E_8, A_1$ | $E_8^{(1)}$ |

Chẳng hạn, khi không có đỉnh $1$, đỉnh $4$ có các nhánh $4, 3$ và $4, 2$ gồm hai đỉnh và nhánh $4, 5, \dots, 10$; đây là $T_{2,2,7} = D_9$. Mỗi thành phần có kiểu hữu hạn hoặc kiểu afin, nên $E_{10}$ là hyperbolic. Nó không compact, vì $E_8^{(1)}$ còn lại khi bỏ đỉnh $10$.

Với phần 3, $E_n$ với $n \ge 11$ chứa $E_{10}$ trên các đỉnh $1, \dots, 10$. Vậy $E_n$ có kiểu bất định theo phần 2 của @cor:gcmx-contains, và ma trận con thực sự $E_{10}$ của nó không có kiểu hữu hạn hay kiểu afin.
:::

Ma trận $E_{10}$ đối xứng, nên $B = E_{10}$ trong @thm:gcmx-form. Nó có một trị riêng âm và chín trị riêng dương, và @exr:gcmx-signature chứng minh rằng với mọi ma trận hyperbolic đối xứng hóa được, $B$ cũng có đúng một trị riêng âm và các trị riêng khác đều dương. Trong @exr:gcmx-e10-lattice bạn chỉ ra rằng các vectơ nguyên với dạng $v^T E_{10} v$ tạo thành một dàn chẵn có định thức $-1$.

## Có bao nhiêu ma trận hyperbolic

Ở cỡ lớn hơn $2$, các sơ đồ hyperbolic rất ít. Carbone và các đồng tác giả liệt kê tất cả chúng [@carbone2010]. Có $238$ sơ đồ hyperbolic với hạng từ $3$ đến $10$, sai khác một phép đánh số lại các đỉnh, và $142$ sơ đồ trong số đó đối xứng hóa được. Không sơ đồ hyperbolic nào có hạng lớn hơn $10$, và các sơ đồ compact có hạng nhiều nhất $5$. Ở hạng $3$ danh sách của họ có $123$ sơ đồ, và $31$ trong số đó là compact. Phép kiểm thử `TestHyperbolicThree` của chúng ta tìm được đúng hai con số này, và @exr:gcmx-count-three yêu cầu bạn làm lại phép đếm.

::: check chk:gcmx-hyperbolic

1. $\begin{pmatrix} 2 & -1 \\ -6 & 2 \end{pmatrix}$ có phải là hyperbolic không? Nó có phải là hyperbolic compact không?
2. Tính $\det E_4$ và $\det E_5$ bằng một phép khai triển theo hàng của đỉnh $5$ hoặc bằng các sơ đồ, và so sánh với $9 - n$, với $A_4$ và với $D_5$.
3. Tam giác với các cạnh đơn và một cạnh kép có các sơ đồ con thực sự liên thông $A_2$ và $B_2$. Tìm kiểu của nó bằng $v = (1, 1, 1)$ hoặc một vectơ dương khác, và quyết định nó có phải là hyperbolic không.
:::

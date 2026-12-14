---
title: Lời giải
source: content/A1-linear-algebra/03-matrices/solutions.md
source_hash: "07a16e03"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:matrices-as-maps
1. $A = \begin{bmatrix} 2 & 3 & 4 \\ 3 & 4 & 5 \end{bmatrix}$, và $A(1, 0, -1) = (2 - 4, 3 - 5) = (-2, -2)$.
2. Ảnh của $\mathbf{e}_1$ và $\mathbf{e}_2$ là các cột: $\begin{bmatrix} 1 & 0 \\ 2 & -1 \end{bmatrix}$.
3. $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$, và $(3, 4)$ đi tới $(3, -4)$.
:::

::: answer chk:product
1. $AB = \begin{bmatrix} 4 & 1 \\ 2 & 2 \end{bmatrix}$ và $BA = \begin{bmatrix} 3 & 3 \\ 1 & 3 \end{bmatrix}$. Hai tích khác nhau.
2. $AB$ được xác định và có cỡ $2 \times 4$. $BA$ không xác định, vì $B$ có 4 cột còn $A$ có 2 hàng.
3. Phần tử $(1, 1)$ của $R_\alpha R_\beta$ là $\cos\alpha\cos\beta - \sin\alpha\sin\beta = \cos(\alpha + \beta)$, và phần tử $(2, 1)$ là $\sin\alpha\cos\beta + \cos\alpha\sin\beta = \sin(\alpha + \beta)$. Cột thứ hai suy ra tương tự. Tích này quay một góc $\beta$ rồi quay tiếp một góc $\alpha$.
:::

::: answer chk:inverses
1. $ad - bc = 8 - 7 = 1$, nên nghịch đảo là $\begin{bmatrix} 2 & -7 \\ -1 & 4 \end{bmatrix}$. Tích với $A$ là $\begin{bmatrix} 8 - 7 & -14 + 14 \\ 2 - 2 & -7 + 8 \end{bmatrix} = I$.
2. Khi $4 - t^2 = 0$, tức là $t = 2$ hoặc $t = -2$.
3. $A^{-1} = A$, vì $AA = I$. Phép đổi chỗ $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ là một ví dụ: đổi chỗ hai lần thì trở lại như ban đầu.
:::

::: answer chk:elementary-matrices
1. $E_{31}(4) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 4 & 0 & 1 \end{bmatrix}$, và nghịch đảo của nó là $E_{31}(-4)$, với $-4$ ở cùng vị trí.
2. $P_{12}A = \begin{bmatrix} 3 & 4 \\ 1 & 2 \end{bmatrix}$ đổi chỗ các hàng. $AP_{12} = \begin{bmatrix} 2 & 1 \\ 4 & 3 \end{bmatrix}$ đổi chỗ các cột.
3. $\begin{bmatrix} 1 & 0 \\ 3 & 2 \end{bmatrix} = E_{21}(3)\,D_2(2) = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$. Những tích khác cũng có thể đúng.
:::

::: answer chk:transpose
1. $\begin{bmatrix} 1 & 3 \\ 0 & -1 \\ 2 & 4 \end{bmatrix}$.
2. $(A + A^{\mathsf T})^{\mathsf T} = A^{\mathsf T} + (A^{\mathsf T})^{\mathsf T} = A^{\mathsf T} + A$.
3. $\mathbf{u}\mathbf{u}^{\mathsf T} = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$, và $\mathbf{u}^{\mathsf T}\mathbf{u} = 1 + 4 = 5$.
:::

::: answer chk:blocks
1. Các khối là $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ và $\begin{bmatrix} 5 \end{bmatrix}$. Lấy nghịch đảo từng khối: nghịch đảo là $\begin{bmatrix} -2 & 1 & 0 \\ \tfrac32 & -\tfrac12 & 0 \\ 0 & 0 & \tfrac15 \end{bmatrix}$.
2. Các hàng của $B$ phải được cắt theo cùng cách đó, $4 = 1 + 3$.
3. $\begin{bmatrix} I & B \\ 0 & I \end{bmatrix}^2 = \begin{bmatrix} I & B + B \\ 0 & I \end{bmatrix} = \begin{bmatrix} I & 2B \\ 0 & I \end{bmatrix}$.
:::

::: answer chk:lu
1. Hệ số nhân là $l_{21} = 2$, nên $L = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}$ và $U = \begin{bmatrix} 2 & 3 \\ 0 & 1 \end{bmatrix}$.
2. $L\mathbf{c} = (1, 3)$ cho $\mathbf{c} = (1, 1)$. Sau đó $U\mathbf{x} = (1, 1)$ cho $x_2 = 1$ và $x_1 = (1 - 3)/2 = -1$.
3. $P = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$. Các cột của $P$ là $\mathbf{e}_2$, $\mathbf{e}_3$, $\mathbf{e}_1$. Phần tử $(i, j)$ của $P^{\mathsf T}P$ là tích vô hướng của cột $i$ và cột $j$, bằng 1 khi $i = j$ và bằng 0 khi $i \neq j$.
:::

::: answer chk:walks
1. $A = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}$ và $A^2 = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 2 & 0 \\ 1 & 0 & 1 \end{bmatrix}$. $(A^2)_{13} = 1$ đếm đường đi duy nhất $1, 2, 3$ độ dài 2.
2. $1, 2, 1, 2$; $1, 3, 1, 2$; $1, 4, 1, 2$; $1, 2, 3, 2$; $1, 4, 3, 2$.
3. $A^{\mathsf T} = A$, nên $(A^k)^{\mathsf T} = (A^{\mathsf T})^k = A^k$ theo @prop:transpose-product. Nói bằng lời: một đường đi từ $i$ tới $j$ đọc theo chiều ngược lại là một đường đi từ $j$ tới $i$.
:::

## Bài tập

::: solution exr:products-small
1. $AB = \begin{bmatrix} 7 & 1 \\ -2 & 0 \end{bmatrix}$, $BA = \begin{bmatrix} 3 & 5 \\ 2 & 4 \end{bmatrix}$ và $A^2 = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I$. Vậy $AB \neq BA$, và $A$ là nghịch đảo của chính nó.
2. $AC$ được xác định, vì $A$ có 2 cột và $C$ có 2 hàng. Nó có cỡ $2 \times 3$: $AC = \begin{bmatrix} -1 & 2 & 2 \\ 1 & -1 & 0 \end{bmatrix}$. $CA$ không xác định, vì $C$ có 3 cột còn $A$ có 2 hàng.
3. $A(2, -1) = 2(1, 0) - (2, -1) = (0, 1)$.
:::

::: solution exr:inverses-small
1. $ad - bc = 6 - 5 = 1$, nên theo @eq:inverse-two nghịch đảo là $\begin{bmatrix} 2 & -1 \\ -5 & 3 \end{bmatrix}$. Kiểm tra: $\begin{bmatrix} 3 & 1 \\ 5 & 2 \end{bmatrix} \begin{bmatrix} 2 & -1 \\ -5 & 3 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$.
2. $ad - bc = 4 - 4 = 0$, nên không có nghịch đảo. Cột thứ hai gấp đôi cột thứ nhất, nên $A(2, -1) = \mathbf{0}$, và không ma trận nào có thể đưa $\mathbf{0}$ trở lại $(2, -1)$.
3. Phép khử Gauss-Jordan trên $[\,A \;\, I\,]$: $R_1 \to R_1 - 2R_2$ và $R_3 \to \tfrac13 R_3$. Nghịch đảo là $\begin{bmatrix} 1 & -2 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & \tfrac13 \end{bmatrix}$.
4. $R_1 \to R_1 - R_2$ và $R_2 \to R_2 - R_3$ cho $I$ ở bên trái. Nghịch đảo là $\begin{bmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix}$. Hàng 1 của $A$ nhân với các cột của ma trận này cho $1$, $-1 + 1 = 0$ và $-1 + 1 = 0$, và tương tự với các hàng còn lại.
:::

::: solution exr:lu-three
1. Cột 1: $l_{21} = 2$ và $l_{31} = 4$ cho các hàng $(0, 1, 1)$ và $(0, 3, 5)$. Cột 2: $l_{32} = 3$ cho $(0, 0, 2)$. Vậy
$$ L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 4 & 3 & 1 \end{bmatrix}, \qquad U = \begin{bmatrix} 2 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 2 \end{bmatrix} . $$
2. $L\mathbf{c} = (4, 10, 24)$: $c_1 = 4$, $c_2 = 10 - 8 = 2$, $c_3 = 24 - 16 - 6 = 2$. $U\mathbf{x} = (4, 2, 2)$: $x_3 = 1$, $x_2 = 2 - 1 = 1$, $x_1 = (4 - 1 - 1)/2 = 1$. Vậy $\mathbf{x} = (1, 1, 1)$, và $A(1, 1, 1) = (4, 10, 24)$ xác nhận điều đó.
3. Giả sử $\begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ l & 1 \end{bmatrix} \begin{bmatrix} a & b \\ 0 & d \end{bmatrix} = \begin{bmatrix} a & b \\ la & lb + d \end{bmatrix}$. Phần tử $(1, 1)$ cho $a = 0$, và khi đó phần tử $(2, 1)$ cho $1 = la = 0$, vô lý. Với $P = P_{12}$, $PA = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ đã là tam giác trên, nên $L = I$ và $U = PA$.
:::

::: solution exr:transpose-practice
1. $AB = \begin{bmatrix} 5 & 2 & -1 \\ 11 & 4 & -3 \\ 17 & 6 & -5 \end{bmatrix}$, nên $(AB)^{\mathsf T} = \begin{bmatrix} 5 & 11 & 17 \\ 2 & 4 & 6 \\ -1 & -3 & -5 \end{bmatrix}$. Với $B^{\mathsf T} = \begin{bmatrix} 1 & 2 \\ 0 & 1 \\ -1 & 0 \end{bmatrix}$ và $A^{\mathsf T} = \begin{bmatrix} 1 & 3 & 5 \\ 2 & 4 & 6 \end{bmatrix}$, tích $B^{\mathsf T}A^{\mathsf T}$ cho cùng ma trận đó.
2. $A^{\mathsf T}A = \begin{bmatrix} 1 + 9 + 25 & 2 + 12 + 30 \\ 2 + 12 + 30 & 4 + 16 + 36 \end{bmatrix} = \begin{bmatrix} 35 & 44 \\ 44 & 56 \end{bmatrix}$. Mỗi phần tử là tích vô hướng của hai cột của $A$, và tích vô hướng không phụ thuộc vào thứ tự.
3. $\begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix} \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 2 & 0 \end{bmatrix}$. Tích này không đối xứng (@pit:symmetric-product).
:::

::: solution exr:powers
1. $A^2 = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$ và $A^3 = \begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$. Dự đoán là $A^n = \begin{bmatrix} 1 & n \\ 0 & 1 \end{bmatrix}$. Điều này đúng với $n = 1$. Nếu nó đúng với $n$ thì $A^{n+1} = A^nA = \begin{bmatrix} 1 & 1 + n \\ 0 & 1 \end{bmatrix}$. Mỗi lũy thừa là một phép trượt, và các phép trượt cộng dồn lại.
2. $D^n = \begin{bmatrix} 2^n & 0 \\ 0 & (-1)^n \end{bmatrix}$. Với ma trận chéo, mỗi phần tử trên đường chéo được nâng lên lũy thừa.
3. $R^2 = \begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix} = -I$, phép quay góc $180^\circ$, đưa mỗi điểm $\mathbf{x}$ tới $-\mathbf{x}$. $R^4 = (-I)^2 = I$: bốn lần quay một phần tư vòng đưa mỗi điểm về chỗ cũ.
4. $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$. Nó đưa $\mathbf{e}_2$ tới $\mathbf{e}_1$ và $\mathbf{e}_1$ tới $\mathbf{0}$, nên sau hai bước mọi vectơ đều về $\mathbf{0}$.
:::

::: solution exr:geometric-maps
1. $\mathbf{e}_1 \mapsto -\mathbf{e}_1$ và $\mathbf{e}_2 \mapsto \mathbf{e}_2$, nên ma trận là $\begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$.
2. $\mathbf{e}_1 \mapsto \tfrac{1}{\sqrt2}(1, 1)$ và $\mathbf{e}_2 \mapsto \tfrac{1}{\sqrt2}(-1, 1)$, nên ma trận là $\tfrac{1}{\sqrt2} \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$. Đây là $R_\theta$ với $\theta = 45^\circ$.
3. Điểm gần $\mathbf{e}_1$ nhất trên đường thẳng là $(\tfrac12, \tfrac12)$, và với $\mathbf{e}_2$ cũng vậy. Vậy $P = \begin{bmatrix} \tfrac12 & \tfrac12 \\ \tfrac12 & \tfrac12 \end{bmatrix}$.
4. Phép đối xứng qua $y = x$ là $P_{12} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, và nó tác động trước, nên nó đứng bên phải: $R_{90}P_{12} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$. Đây là phép đối xứng qua trục $y$ của câu 1. Trên một điểm: $(x, y) \mapsto (y, x) \mapsto (-x, y)$.
5. Mỗi phần tử của $P^2$ bằng $\tfrac14 + \tfrac14 = \tfrac12$, nên $P^2 = P$. Phép chiếu thứ nhất đặt mỗi điểm lên đường thẳng, và một điểm trên đường thẳng là điểm gần chính nó nhất, nên phép chiếu thứ hai không di chuyển nó.
:::

::: solution exr:commuting
1. Viết $A = I + N$ với $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$. Khi đó $AB = BA$ khi và chỉ khi $NB = BN$. Với $B = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, $NB = \begin{bmatrix} c & d \\ 0 & 0 \end{bmatrix}$ và $BN = \begin{bmatrix} 0 & a \\ 0 & c \end{bmatrix}$. Vậy $c = 0$ và $d = a$: đáp số là mọi ma trận $\begin{bmatrix} a & b \\ 0 & a \end{bmatrix}$.
2. $DB = \begin{bmatrix} a & b \\ 2c & 2d \end{bmatrix}$ và $BD = \begin{bmatrix} a & 2b \\ c & 2d \end{bmatrix}$. Vậy $b = 2b$ và $2c = c$, suy ra $b = c = 0$: đáp số là mọi ma trận chéo.
3. Một ma trận $B$ giao hoán với mọi ma trận thì giao hoán với $A$ và với $D$. Theo câu 2 nó là ma trận chéo, nên $b = 0$, và theo câu 1, $d = a$. Vậy $B = aI$. Ngược lại, $(cI)M = cM = M(cI)$ với mọi $M$.
:::

::: solution exr:block-triangular-inverse
1. Theo @prop:block-product,
$$ \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} \begin{bmatrix} A^{-1} & -A^{-1}BD^{-1} \\ 0 & D^{-1} \end{bmatrix} = \begin{bmatrix} AA^{-1} & -AA^{-1}BD^{-1} + BD^{-1} \\ 0 & DD^{-1} \end{bmatrix} = \begin{bmatrix} I & 0 \\ 0 & I \end{bmatrix} . $$
Theo thứ tự ngược lại, khối ở góc là $A^{-1}B - A^{-1}BD^{-1}D = 0$, và các khối trên đường chéo là $I$.
2. Cắt $M$ thành các khối cỡ $2 \times 2$: $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}$ và $D = I$. Khi đó $A^{-1} = \begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}$ và $-A^{-1}B = -\begin{bmatrix} -1 & -1 \\ 2 & 1 \end{bmatrix}$, nên
$$ M^{-1} = \begin{bmatrix} 1 & -1 & 1 & 1 \\ 0 & 1 & -2 & -1 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix} . $$
3. $\begin{bmatrix} A & 0 \\ C & D \end{bmatrix}^{-1} = \begin{bmatrix} A^{-1} & 0 \\ -D^{-1}CA^{-1} & D^{-1} \end{bmatrix}$. Để tìm nó, ta tìm một nghịch đảo có dạng $\begin{bmatrix} A^{-1} & 0 \\ X & D^{-1} \end{bmatrix}$. Tích có khối ở góc là $CA^{-1} + DX$, bằng $0$ khi $X = -D^{-1}CA^{-1}$. Theo thứ tự ngược lại, khối ở góc là $XA + D^{-1}C = 0$. Bạn cũng có thể lấy chuyển vị của câu 1.
:::

::: solution exr:counting-walks
1. Ma trận kề là $A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{bmatrix}$. Bình phương của nó là $A^2 = \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 2 & 0 & 1 \\ 1 & 0 & 2 & 0 \\ 0 & 1 & 0 & 1 \end{bmatrix}$. Lập phương của nó là $A^3 = \begin{bmatrix} 0 & 2 & 0 & 1 \\ 2 & 0 & 3 & 0 \\ 0 & 3 & 0 & 2 \\ 1 & 0 & 2 & 0 \end{bmatrix}$.
2. Các đường đi là $1, 2, 1, 2$ và $1, 2, 3, 2$. Đó là hai đường đi, và $(A^3)_{12} = 2$.
3. $(A^2)_{ii} = \sum_k a_{ik}a_{ki} = \sum_k a_{ik}^2 = \sum_k a_{ik}$, vì $a_{ki} = a_{ik}$ và mỗi phần tử bằng 0 hoặc 1. Tổng cuối cùng đếm số đỉnh kề với $i$. Nói bằng lời: một đường đi độ dài 2 từ $i$ quay về $i$ đi tới một đỉnh kề rồi quay lại.
4. Mỗi cạnh nối một đỉnh lẻ với một đỉnh chẵn. Vì vậy mỗi bước của một đường đi đổi tính chẵn lẻ của đỉnh, và một đường đi độ dài $k$ từ $i$ kết thúc tại một đỉnh $j$ với $j - i - k$ chẵn. Khi $k + i + j$ lẻ thì $j - i - k$ cũng lẻ, nên không có đường đi nào và phần tử bằng 0. Mẫu hình bàn cờ của $A^2$ và $A^3$ cho thấy điều này.
:::

::: solution exr:translation-trick
1. $T(a, b)(x, y, 1) = (x + a \cdot 1, y + b \cdot 1, 1) = (x + a, y + b, 1)$.
2. Tích của hai ma trận có cột thứ ba là $(a + c, b + d, 1)$ và hai cột đầu là $\mathbf{e}_1$, $\mathbf{e}_2$, nên nó là $T(a + c, b + d)$. Dời theo $(a, b)$ rồi dời theo $(c, d)$ là dời theo tổng. Vậy $T(a, b)T(-a, -b) = T(0, 0) = I$, và nghịch đảo của $T(a, b)$ là $T(-a, -b)$.
3. Theo @prop:block-product, $\hat M \begin{bmatrix} \mathbf{x} \\ 1 \end{bmatrix} = \begin{bmatrix} M\mathbf{x} + \mathbf{0} \\ \mathbf{0}^{\mathsf T}\mathbf{x} + 1 \end{bmatrix} = \begin{bmatrix} M\mathbf{x} \\ 1 \end{bmatrix}$.
4. Phép dời thứ nhất tác động trước, nên nó đứng bên phải: ma trận là $T(1, 0)\,\hat R_{90}\,T(-1, 0)$. Khi đó
$$ \hat R_{90}\,T(-1, 0) = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & -1 \\ 0 & 0 & 1 \end{bmatrix}, \qquad T(1, 0)\,\hat R_{90}\,T(-1, 0) = \begin{bmatrix} 0 & -1 & 1 \\ 1 & 0 & -1 \\ 0 & 0 & 1 \end{bmatrix} . $$
Nó đưa $(1, 0, 1)$ tới $(0 + 0 + 1, 1 + 0 - 1, 1) = (1, 0, 1)$, nên nó giữ nguyên $(1, 0)$. Nó đưa gốc tọa độ tới $(1, -1)$, chính là ảnh của gốc tọa độ qua phép quay góc $90^\circ$ quanh $(1, 0)$.
:::

::: solution exr:symmetric-split
1. $S^{\mathsf T} = \tfrac12 (A^{\mathsf T} + A) = S$ và $K^{\mathsf T} = \tfrac12 (A^{\mathsf T} - A) = -K$. Tổng là $S + K = \tfrac12 A + \tfrac12 A = A$.
2. Từ $S + K = S' + K'$ ta được $X = S - S' = K' - K$. Ma trận $X$ này đối xứng, vì là hiệu của hai ma trận đối xứng, và phản đối xứng, vì là hiệu của hai ma trận phản đối xứng. Vậy $X = X^{\mathsf T} = -X$, suy ra $X = 0$. Do đó $S' = S$ và $K' = K$.
3. $\begin{bmatrix} 1 & 2 \\ 4 & 3 \end{bmatrix} = \begin{bmatrix} 1 & 3 \\ 3 & 3 \end{bmatrix} + \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$.
4. Số $\mathbf{x}^{\mathsf T}K\mathbf{x}$ là một ma trận cỡ $1 \times 1$, nên nó bằng chuyển vị của nó $\mathbf{x}^{\mathsf T}K^{\mathsf T}\mathbf{x} = -\mathbf{x}^{\mathsf T}K\mathbf{x}$. Vậy nó bằng 0. Khi đó $\mathbf{x}^{\mathsf T}A\mathbf{x} = \mathbf{x}^{\mathsf T}S\mathbf{x} + \mathbf{x}^{\mathsf T}K\mathbf{x} = \mathbf{x}^{\mathsf T}S\mathbf{x}$.
:::

::: hint exr:one-sided-inverse-proof
1. Nhân bên trái hai vế của $B\mathbf{x} = \mathbf{0}$ với $A$: $\mathbf{x} = AB\mathbf{x} = A\mathbf{0} = \mathbf{0}$.
2. Hệ thuần nhất với ma trận $[\,B \;\, \mathbf{y}\,]$ có $n + 1$ ẩn và $n$ phương trình, nên nó có một nghiệm khác không $(\mathbf{w}, t)$, với $B\mathbf{w} + t\mathbf{y} = \mathbf{0}$. Nếu $t = 0$ thì $B\mathbf{w} = \mathbf{0}$ với $\mathbf{w} \neq \mathbf{0}$, trái với câu 1. Vậy $t \neq 0$, và $\mathbf{z} = -\mathbf{w}/t$ thỏa mãn.
3. $BA\mathbf{y} = BAB\mathbf{z} = B(AB)\mathbf{z} = B\mathbf{z} = \mathbf{y}$. Lấy $\mathbf{y} = \mathbf{e}_j$ để thấy cột $j$ của $BA$ là $\mathbf{e}_j$. Phát biểu Lean nằm trong thư viện `Exercises` của math3-lean.
:::

::: hint exr:nilpotent
1. Nhân ra. Tổng rút gọn dần thành $I - N^k = I$. Tích theo thứ tự ngược lại cũng là tổng đó, hoặc bạn dùng @thm:one-sided-inverse.
2. $N^2 = \begin{bmatrix} 0 & 0 & 3 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ và $N^3 = 0$, nên $(I - N)^{-1} = I + N + N^2 = \begin{bmatrix} 1 & 1 & 5 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{bmatrix}$. Kiểm tra bằng một phép nhân.
3. Chứng minh bằng quy nạp theo $k$ rằng $(N^k)_{ij} = 0$ khi $j - i < k$. Bước quy nạp dùng @eq:product-entry: trong $(N^kN)_{ij} = \sum_l (N^k)_{il}\,n_{lj}$, một số hạng khác không đòi hỏi $l - i \geq k$ và $j - l \geq 1$.
4. Nếu $N$ khả nghịch thì $N^k$ khả nghịch theo @prop:inverse-product. Nhưng $N^k = 0$, và $0\mathbf{x} = \mathbf{0}$ với mọi $\mathbf{x}$.
:::

::: hint exr:second-difference-lu
1. Chứng minh rằng trước bước $k$, hàng $k$ là $(0, \dots, 0, p_k, -1, 0, \dots)$ với phần tử trụ $p_k$ ở cột $k$, và các hàng từ $k + 1$ đến $n$ vẫn là các hàng của $K_n$. Bước $k$ chỉ thay đổi hàng $k + 1$, với hệ số nhân $-1/p_k$, và phần tử trụ mới là $p_{k+1} = 2 - 1/p_k$. Với $p_1 = 2$ và $p_k = \tfrac{k+1}{k}$, điều này cho $p_{k+1} = 2 - \tfrac{k}{k+1} = \tfrac{k+2}{k+1}$.
2. $U$ có các phần tử trụ trên đường chéo và $-1$ ngay phía trên đường chéo. $L$ có các hệ số nhân ngay phía dưới đường chéo. Tích $2 \cdot \tfrac32 \cdot \tfrac43 \cdots \tfrac{n+1}{n}$ rút gọn dần thành $n + 1$. Chương 7 chỉ ra rằng số này là định thức của $K_n$.
3. Hàng 2 của $K_3$ nhân với các cột của $\begin{bmatrix} 3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3 \end{bmatrix}$ cho $-3 + 4 - 1 = 0$, $-2 + 8 - 2 = 4$ và $-1 + 4 - 3 = 0$. Làm tương tự với hàng 1 và hàng 3.
:::

::: hint exr:triangular-products
1. Trong $(LM)_{ij} = \sum_k l_{ik}m_{kj}$, một số hạng khác không đòi hỏi $k \leq i$ và $j \leq k$, nên $j \leq i$. Khi $i = j$ chỉ còn $k = i$, nên các phần tử trên đường chéo nhân với nhau.
2. Viết ma trận tam giác dưới đơn vị thành $L = I - N$, trong đó $N$ là tam giác dưới có đường chéo bằng không. Chuyển vị của câu 3 trong @exr:nilpotent cho $N^n = 0$, nên $L^{-1} = I + N + \dots + N^{n-1}$. Theo câu 1, mỗi số hạng đều là tam giác dưới.
3. Viết $U = DV$, với $D$ là đường chéo của $U$ và $V = D^{-1}U$ là tam giác trên đơn vị. Khi đó $U^{-1} = V^{-1}D^{-1}$, và chuyển vị của câu 2 xử lý $V^{-1}$.
4. Một ma trận vừa tam giác dưới vừa tam giác trên là ma trận chéo, và “đơn vị” nghĩa là đường chéo của nó bằng 1. Trong @thm:lu, $L_1U_1 = L_2U_2$ cho $L_2^{-1}L_1 = U_2U_1^{-1}$. Vế trái là tam giác dưới đơn vị và vế phải là tam giác trên, nên cả hai đều bằng $I$.
:::

::: hint exr:trace-ab
1. $\operatorname{tr}(AB) = \sum_{i=1}^m \sum_{j=1}^n a_{ij}b_{ji}$ và $\operatorname{tr}(BA) = \sum_{j=1}^n \sum_{i=1}^m b_{ji}a_{ij}$. Hai tổng kép có cùng các số hạng.
2. Theo câu 1, $\operatorname{tr}(AB - BA) = 0$, nhưng $\operatorname{tr} I = n$.
3. Thử $A = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, $B = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ và $C = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$. Khi đó $ABC = A$ có vết bằng 1, còn $ACB = 0$ vì $AC = 0$. Một hoán vị vòng quanh, từ $ABC$ sang $BCA$, không bao giờ làm thay đổi vết, theo câu 1 với hai nhân tử $A$ và $BC$.
:::

::: hint exr:strassen
1. Khai triển từng $M_k$ rồi gom các số hạng. Chẳng hạn, $M_1 + M_4 - M_5 + M_7$ có mười hai số hạng, và chúng triệt tiêu nhau từng cặp, chỉ còn lại $a_{11}b_{11} + a_{12}b_{21}$. Mỗi tích trong các $M_k$ đều giữ một $a$ ở bên trái và một $b$ ở bên phải, nên chứng minh cũng đúng cho các khối.
2. Với $k$ tầng, mỗi tích cỡ $n$ trở thành 7 tích cỡ $n/2$, nên còn lại $7^k$ tích cỡ 1. Dùng $7^k = 2^{k\log_2 7} = n^{\log_2 7}$.
3. 18 phép cộng là cộng các khối cỡ $n/2$, nên $T(n) = 7T(n/2) + 18(n/2)^2$. Tính tổng cấp số nhân: $T(2^k) \leq 7^k + 18 \cdot 4^{k-1} \sum_{i=0}^{k-1} (7/4)^i \leq 7 \cdot 7^k$.
4. So sánh với @alg:matrix-product và với phép nhân theo khối của @sec:blocks. Các giá trị điển hình của $s$ là cỡ vài trăm. Sai số của phương pháp nhanh tăng theo $n$ nhanh hơn sai số của @alg:matrix-product; [@golubvanloan2013, Section 1.3] bàn về các phép nhân nhanh.
:::

::: hint exr:band-lu-count
1. Dùng quy nạp theo bước $k$. Hàng $k$ chỉ có các phần tử khác không ở các cột từ $k$ đến $k + w$, và chỉ các hàng từ $k + 1$ đến $k + w$ có phần tử khác không ở cột $k$. Vì vậy bước này chỉ thay đổi khối cỡ $w \times w$ của $U$ nằm ở các hàng và các cột từ $k + 1$ đến $k + w$, và khối này nằm trong băng.
2. Mỗi bước tạo ra $w$ hệ số nhân, và mỗi hệ số nhân thay đổi $w$ phần tử, mỗi phần tử bằng một phép nhân và một phép trừ. Như vậy mỗi bước tốn khoảng $2w^2$ phép tính, và tổng cộng là $2nw^2$. Với $w = 1$: phép phân tích tốn 3 phép tính cho mỗi hàng, giải hệ với $L$ tốn 2, và giải hệ với $U$ tốn 3.
3. Lấy $\begin{bmatrix} 1 & 1 & 0 \\ 2 & 1 & 1 \\ 0 & 1 & 1 \end{bmatrix}$. Chọn trụ một phần đổi chỗ hàng 1 và hàng 2, và hàng 1 mới, $(2, 1, 1)$, có một phần tử khác không nằm cách đường chéo hai vị trí về bên phải. Hàng trụ của bước $k$ đến từ một trong các hàng từ $k$ đến $k + w$ của $A$, nên các phần tử khác không của nó chỉ kéo dài tới cột $k + 2w$. Việc biến đổi một hàng bằng các hàng trụ trước đó vẫn giữ giới hạn này. [@golubvanloan2013, Section 4.3] trình bày lập luận đầy đủ.
:::

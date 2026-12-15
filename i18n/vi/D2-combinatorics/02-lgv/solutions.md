---
title: Lời giải
source: content/D2-combinatorics/02-lgv/solutions.md
source_hash: "c6003d89"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lgv-weighted-paths
1. Có một đường đi từ $a_2$ tới $b_1$, đó là đường $a_2 \to v_1 \to b_1$. Trọng số của nó là $2 \cdot 1 = 2$, nên $m(a_2, b_1) = 2$.
2. Theo @eq:lgv-lattice-count, $m\bigl((0, 0), (2, 2)\bigr) = \binom{4}{2} = 6$, $m\bigl((0, 0), (3, 2)\bigr) = \binom{5}{3} = 10$, $m\bigl((1, 0), (2, 2)\bigr) = \binom{3}{1} = 3$ và $m\bigl((1, 0), (3, 2)\bigr) = \binom{4}{2} = 6$. Vậy $M = \begin{pmatrix} 6 & 10 \\ 3 & 6 \end{pmatrix}$ và $\det M = 36 - 30 = 6$.
:::

::: answer chk:lgv-lemma
1. Trong sáu hoán vị, chỉ hoán vị đồng nhất, phép chuyển vị $(1\;2)$ và phép chuyển vị $(2\;3)$ cho các số hạng khác không, vì $m(a_1, b_3) = m(a_3, b_1) = 0$. Các số hạng là $2 \cdot 3 \cdot 2 = 12$, $-1 \cdot 2 \cdot 2 = -4$ và $-2 \cdot 1 \cdot 1 = -2$, có tổng bằng 6.
2. Phép tráo tại $(3, 3)$ cho đường đi $NEENEE$ từ $A_1$ tới $B_2$ và đường đi $ENNENN$ từ $A_2$ tới $B_1$. Hai đường này vẫn gặp nhau lần đầu tại $(2, 2)$, nên phép tráo của chứng minh thực hiện tại $(2, 2)$. Nó cho $NEEENN$ từ $A_1$ tới $B_1$ và $ENNNEE$ từ $A_2$ tới $B_2$. Đây không phải là cặp cũ, nên phép tráo tại một điểm gặp về sau không được hoàn tác bởi phép tráo của chứng minh.
:::

::: answer chk:lgv-noncrossing
1. Các nguồn là $(0, 1)$ và $(1, 0)$, còn các đích là $(1, 2)$ và $(2, 1)$. Từ $(0, 1)$ các đường đi $NE$ và $EN$ đi tới $(1, 2)$, và từ $(1, 0)$ các đường đi $NE$ và $EN$ đi tới $(2, 1)$. Trong bốn cặp, chỉ cặp $EN$ từ $(0, 1)$ với $NE$ từ $(1, 0)$ gặp nhau, tại $(1, 1)$. Vậy có 3 cặp không gặp nhau, và $\binom{2}{1}^2 - \binom{2}{0}\binom{2}{2} = 4 - 1 = 3$.
2. Có: các nguồn có $x = 0 \le 2$ và cùng $y$, còn các đích có $1 \le 3$ và $2 \ge 1$. Ma trận đường đi là $\begin{pmatrix} 3 & 4 \\ 0 & 2 \end{pmatrix}$, vì không có đường đi nào từ $(2, 0)$ tới $(1, 2)$. Vậy có $3 \cdot 2 - 4 \cdot 0 = 6$ cặp, và quả thật không có hai đường đi nào như vậy có thể gặp nhau.
:::

::: answer chk:lgv-plane-partitions
1. Các hàng là các dãy 0-1 $00$, $10$ hay $11$, và hàng trên phải lớn hơn hoặc bằng hàng dưới ở mỗi cột. Các cặp (trên, dưới) là $(00, 00)$, $(10, 00)$, $(10, 10)$, $(11, 00)$, $(11, 10)$ và $(11, 11)$, tất cả sáu cặp. Định thức là $9 - 3 = 6$.
2. Hàng $(2, 2, 1)$ cho các độ cao $0, 1, 1$, và $L_1 = NENEE$ từ $(1, -1)$ tới $(4, 1)$. Hàng $(2, 1, 0)$ cho các độ cao $-2, -1, 0$, và $L_2 = ENENE$ từ $(2, -2)$ tới $(5, 0)$. Chúng không có điểm chung.
:::

::: answer chk:lgv-hankel
1. $\det \begin{pmatrix} 1 & 2 \\ 2 & 5 \end{pmatrix} = 1$ và $\det \begin{pmatrix} 2 & 5 \\ 5 & 14 \end{pmatrix} = 3$, bằng $n + 1$ với $n = 2$.
2. $\det \begin{pmatrix} 1 & 1 & 2 \\ 1 & 2 & 4 \\ 2 & 4 & 9 \end{pmatrix} = 1 \cdot 2 - 1 \cdot 1 + 2 \cdot 0 = 1$.
:::

::: answer chk:lgv-tableaux
1. Một bảng có hàng thứ nhất $a \le b$ và phần tử $c > a$ nằm dưới $a$. Với $a = 1$ có 3 cách chọn $b$ và 2 cách chọn $c$, và với $a = 2$ có 2 cách chọn $b$ và 1 cách chọn $c$. Vậy có 8 bảng, và $3 \cdot 8 / 3 = 8$.
2. Các đường đi là $L_1 = ENEENN$ từ $(0, 1)$ tới $(3, 4)$, $L_2 = NNEEN$ từ $(-1, 1)$ tới $(1, 4)$ và $L_3 = NNNE$ từ $(-2, 1)$ tới $(-1, 4)$. Tại mỗi độ cao, các điểm của $L_3$ nằm bên trái các điểm của $L_2$, và các điểm của $L_2$ nằm bên trái các điểm của $L_1$.
:::

## Bài tập

::: solution exr:lgv-small-matrices
1. $m(A_1, B_1) = \binom{4}{2} = 6$, $m(A_1, B_2) = \binom{4}{3} = 4$, $m(A_2, B_1) = \binom{4}{1} = 4$ và $m(A_2, B_2) = \binom{4}{2} = 6$. Định thức là $36 - 16 = 20$.
2. Các đường đi $EENN$, $ENEN$, $ENNE$, $NEEN$, $NENE$ và $NNEE$ có các trọng số $1$, $q$, $q^2$, $q^2$, $q^3$ và $q^4$. Vậy $m = 1 + q + 2q^2 + q^3 + q^4$. Tại $q = 1$ giá trị này là $\binom{4}{2} = 6$.
:::

::: solution exr:lgv-bareiss-run
Bước $k = 1$ có phần tử trụ 2 và $p = 1$. Nó cho $a_{22} = 3 \cdot 2 - 2 \cdot 1 = 4$, $a_{23} = 1 \cdot 2 - 2 \cdot 0 = 2$, $a_{32} = 1 \cdot 2 - 0 \cdot 1 = 2$ và $a_{33} = 2 \cdot 2 - 0 \cdot 0 = 4$, rồi $p = 2$. Bước $k = 2$ cho $a_{33} = (4 \cdot 4 - 2 \cdot 2) / 2 = 6$. Không có hàng nào bị đổi chỗ, nên kết quả là 6.
:::

::: solution exr:lgv-pascal-matrix
Ma trận là $\begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & 6 \end{pmatrix}$, với định thức $1 \cdot 3 - 1 \cdot 3 + 1 \cdot 1 = 1$. Một đường đi từ $(-i, 0)$ tới $(0, j)$ có $i$ bước E và $j$ bước N, nên có $\binom{i+j}{i}$ đường như vậy. Một họ không giao nhau là họ các đường móc $N^i E^i$ từ $(-i, 0)$ tới $(0, i)$. Theo thứ tự đảo ngược, cả hai danh sách đều ở thứ tự đông nam, nên theo @thm:lgv-noncrossing-count định thức đếm các họ, và họ các đường móc là họ duy nhất.
:::

::: solution exr:lgv-hexagon-count
1. Một cách lát cho thấy một khối lập phương duy nhất, với ba hình thoi là mặt trên và hai mặt trước của nó. Cách kia cho thấy hộp rỗng: đáy hộp và hai thành phía sau. Các phân hoạch phẳng là $(1)$ và $(0)$.
2. Theo các tổng $0, 1, \dots, 8$, các số đếm là $1, 1, 3, 3, 4, 3, 3, 1, 1$, với tổng cộng 20.
:::

::: solution exr:lgv-tableau-small
Một bảng có các hàng $a\,b$ và $c\,d$ với $a < c$ và $b < d$, nên $c, d \ge 2$. Sáu bảng là $11/22$, $11/23$, $11/33$, $12/23$, $12/33$ và $22/33$. Định thức là $\det \begin{pmatrix} \binom{4}{2} & \binom{3}{2} \\ \binom{5}{2} & \binom{4}{2} \end{pmatrix} = 36 - 30 = 6$.
:::

::: solution exr:lgv-one-row
Một phân hoạch phẳng trong một hộp $1 \times b \times c$ là một dãy giảm không ngặt gồm $b$ số trong $\{0, \dots, c\}$. Đường đi của nó đi từ $(1, -1)$ tới $(1 + b, c - 1)$ với $b$ bước E và $c$ bước N, và mỗi đường đi như vậy đến từ một dãy. Vậy có $\binom{b + c}{b}$ phân hoạch như vậy. Trong một cách lát của $H(1, b, c)$ có một chuỗi hình thoi. Nó là một đường đi với $b$ bước loại này và $c$ bước loại kia, và phần còn lại của cách lát là bị ép buộc. Điều này cho cùng một số.
:::

::: solution exr:lgv-swap-involution
1. Phép tráo dùng cùng các cạnh và các đỉnh, chỉ gộp chúng thành các đường đi khác. Vậy mỗi đỉnh nằm trên số đường đi trước phép tráo bằng số đường đi sau phép tráo.
2. Lấy $P_1$ từ $(0, 1)$ qua $(1, 1)$ tới $(1, 3)$, $P_3$ từ $(1, 0)$ qua $(1, 1)$ và $(2, 1)$ tới $(3, 1)$, và $P_2$ từ $(3, 0)$ tới $(3, 2)$. Ở đây $P_1$ chỉ gặp $P_3$, tại $(1, 1)$, nên $i = 1$, $j = 3$ và phép tráo thực hiện tại $(1, 1)$. Sau phép tráo, $P'_1$ kết thúc tại $(3, 1)$ và gặp $P_2$. Vậy phép tráo tiếp theo dùng $j = 2$, tại $(3, 1)$, và không cho lại họ cũ.
:::

::: solution exr:lgv-log-concave
1. Một đường đi từ $(0, y)$ tới $(k, y')$ có $k$ bước E và $y' - y$ bước N. Vậy ma trận đường đi là $\begin{pmatrix} \binom{m}{k} & \binom{m-1}{k} \\ \binom{m+1}{k} & \binom{m}{k} \end{pmatrix}$. Cả hai danh sách đều ở thứ tự đông nam, nên theo @prop:lgv-two-paths định thức của nó đếm các cặp và ít nhất là 0.
2. Lấy $A_1 = (0, 1)$, $A_2 = (1, 0)$, $B_1 = (k, n - k + 1)$ và $B_2 = (l + 1, n - l)$. Các đích ở thứ tự đông nam vì $k \le l + 1$ và $n - k + 1 \ge n - l$. Ma trận đường đi có các hàng $\binom{n}{k}, \binom{n}{l+1}$ và $\binom{n}{k-1}, \binom{n}{l}$, và định thức của nó đếm các cặp.
:::

::: solution exr:lgv-hankel-shifted
Một đường đi từ $A_i$ tới $B_j$ là một đường Dyck nửa độ dài $i + j + 1$, nên ma trận đường đi là $(C_{i+j+1})$. Mỗi đường đi $P_i$ có một điểm trên đường thẳng $x = 1$, tại một độ cao lẻ $y_i \le \min(2i + 1, 2\sigma(i) + 1)$. $n$ độ cao này là các số lẻ đôi một khác nhau trong $\{1, 3, \dots, 2n - 1\}$, nên mỗi số xuất hiện đúng một lần. Như trong chứng minh của @thm:lgv-catalan-hankel, đi xuống từ $2n - 1$ ta được $\sigma = \mathrm{id}$ và $y_i = 2i + 1$. Khi đó $P_i$ là hình lều $U^{2i+1} D^{2i+1}$, họ không giao nhau duy nhất, và định thức bằng 1. Máy tính cho $2, 3, 4, 5$ với độ dịch 2 và $n = 1, \dots, 4$.
:::

::: hint exr:lgv-other-involution
Phép tráo giữ nguyên đa tập các đỉnh, theo phần 1 của @exr:lgv-swap-involution. Vậy tập các đỉnh nằm trên hai đường đi trở lên không đổi, và $v$ giữ nguyên. Các đường đi qua $v$ giữ nguyên chỉ số của chúng, nên $i$ và $j$ giữ nguyên. Dấu thay đổi theo @lem:sign-exchange.
:::

::: hint exr:lgv-macmahon-two
Với công thức tích, các thừa số với $i = 1$ cho $\binom{b + c}{b}$ như trong chứng minh với $a = 1$, và các thừa số với $i = 2$ rút gọn liên tiếp theo $k$ thành $\prod_{j=1}^{b} \frac{j + c + 1}{j + 1}$. Với định thức, dùng $\binom{N}{b+1} = \binom{N}{b} \frac{c}{b+1}$ và $\binom{N}{b-1} = \binom{N}{b} \frac{b}{c+1}$ với $N = b + c$.
:::

::: hint exr:lgv-motzkin-hankel
Dùng `Hankel(Motzkin(30), n, 1)` và `Det` trong `examples/D2/lgv`. Các giá trị lặp lại với chu kỳ 6: $1, 0, -1, -1, 0, 1$. Với $n = 2$ có hai họ: $H$ từ $(0, 0)$ cùng với $UHD$ từ $(-1, 0)$, có dấu $+1$, và $UD$ từ $(0, 0)$ tới $(2, 0)$ cùng với $UD$ từ $(-1, 0)$ tới $(1, 0)$, có dấu $-1$.
:::

::: hint exr:lgv-shape-two-one
Ma trận là $\begin{pmatrix} \binom{n+1}{2} & 1 \\ \binom{n+2}{3} & n \end{pmatrix}$. Với phép đếm trực tiếp, cột $a < c$ và phần tử $b \ge a$ cho $\sum_{a=1}^{n} (n - a)(n - a + 1)$.
:::

::: hint exr:lgv-binomial-determinants
Lấy các nguồn $(0, -a_i)$ và các đích $(b_j, -b_j)$. Một đường đi giữa chúng có $b_j$ bước E và $a_i - b_j$ bước N. Cả hai danh sách đều ở thứ tự đông nam. Nếu $b_i \le a_i$ với mọi $i$, họ các đường đi đi lên phía bắc trước rồi sang phía đông không gặp nhau.
:::

::: hint exr:lgv-calissons
Mỗi chuỗi của @prop:lgv-plane-partition-tiling đi qua $b$ hình thoi loại thứ nhất và $c$ hình thoi loại thứ hai, và có $a$ chuỗi. Diện tích của $H(a, b, c)$ là $ab + bc + ca$ hình thoi. Với các bước, thêm hay bớt một khối lập phương của chồng khối.
:::

::: hint exr:lgv-karlin-mcgregor
Dùng đồ thị trên các điểm $(t, x)$ với các cạnh $(t, x) \to (t + 1, x \pm 1)$ có trọng số $\frac{1}{2}$. Hai người đi bộ đổi thứ tự cho nhau thì phải ở cùng một chỗ tại cùng một thời điểm, vì chúng có cùng tính chẵn lẻ.
:::

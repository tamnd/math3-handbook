---
title: "Đa tạp Schubert"
source: content/G7-algebraic-varieties/10-grassmannians/06-grsm-schubert.md
source_hash: "65872804"
translator: agent
reviewed_by: ""
---

## Phần tử trụ

Phép rút gọn hàng cho mỗi không gian con đúng một ma trận ở dạng bậc thang rút gọn. Nếu ta sắp xếp các không gian con theo vị trí của các phần tử trụ thì đa tạp Grassmann tách thành các mảnh đơn giản.

Hãy nhìn vào $\mathrm{Gr}(2, 4)$. Hai phần tử trụ đứng trong hai trong bốn cột, nên có sáu trường hợp (@fig:grsm-cells). Trong mỗi trường hợp các phần tử được đánh dấu sao là tự do.

::: figure fig:grsm-cells {fig=g7-grsm-cells width=0.95}
Sáu dạng bậc thang rút gọn của $\mathrm{Gr}(2, 4)$ với các cột $0, 1, 2, 3$, được sắp xếp theo số phần tử tự do. Một đoạn thẳng đi từ một dạng lên đến một dạng có thể trở thành nó khi qua giới hạn. Khi đó các điểm của ô thấp hơn nằm trong bao đóng của ô cao hơn.
:::

Các phần tử trụ có một ý nghĩa không cần đến ma trận. Cho $E_i = \langle e_i, \dots, e_{n - 1} \rangle$ là không gian các vectơ trong $k^n$ có $i$ phần tử đầu bằng $0$. Các không gian con này lập thành một cờ
$$ k^n = E_0 \supset E_1 \supset \dots \supset E_{n - 1} \supset E_n = 0 , \qquad \dim E_i = n - i . $$ {#eq:grsm-flag}
Ta cố định cờ này. Với $W \in \mathrm{Gr}(r, n)$ các số $\dim (W \cap E_i)$ đi từ $r$ xuống $0$. Trong mỗi bước chúng giảm $0$ hoặc $1$ đơn vị. Vậy có đúng $r$ bước nhảy.

::: definition def:grsm-schubert (Ô Schubert)
Cho $0 < r < n$, và cho $I \subset \{ 0, \dots, n - 1 \}$ có $r$ phần tử. **Ô Schubert** $C_I$ là tập mọi $W \in \mathrm{Gr}(r, n)$ mà các số $i$ với $W \cap E_i \ne W \cap E_{i + 1}$ là các phần tử của $I$. Bao đóng $X_I$ của $C_I$ trong $\mathrm{Gr}(r, n)$ là một **đa tạp Schubert**.
:::

::: lean def:grsm-schubert
:::

::: theorem thm:grsm-cells (Các ô của đa tạp Grassmann) {lean="none: Mathlib has no reduced echelon form of subspaces and no Grassmannian as a variety, so the cells and their dimensions have no statement there"}
Cho $0 < r < n$, và cho $I = \{ i_1 < \dots < i_r \}$ là một tập con của $\{ 0, \dots, n - 1 \}$.

1. Ta có $W \in C_I$ khi và chỉ khi các phần tử trụ của ma trận bậc thang rút gọn của $W$ nằm trong các cột $I$. Ô $C_I$ là một tập con đóng của bản đồ $G_I$. Nó đẳng cấu với $\mathbb{A}^{d(I)}$, trong đó $d(I)$ là số các cặp $(i, j)$ với $i \in I$, $j \notin I$ và $i < j$.
2. Đa tạp $\mathrm{Gr}(r, n)$ là hợp rời của $\binom{n}{r}$ ô Schubert của nó.
3. Cho $k$ là một bao đóng đại số của $\mathbb{F}_q$. Số các điểm của $\mathrm{Gr}(r, n)$ với các tọa độ trong $\mathbb{F}_q$ là
$$ \sum_I q^{d(I)} = \prod_{i = 0}^{r - 1} \frac{q^n - q^i}{q^r - q^i} . $$ {#eq:grsm-count}
:::

::: proof
1. Cho $W \in C_I$. Với mỗi $l$ chọn một vectơ $w_l \in W \cap E_{i_l}$ không nằm trong $E_{i_l + 1}$, và nhân nó với một hằng số sao cho phần tử của nó trong cột $i_l$ là $1$. Các phần tử của $w_l$ trong các cột trước đó là $0$. Vậy ma trận có các hàng $w_1, \dots, w_r$ là một ma trận bậc thang với các phần tử trụ trong các cột $I$. Trừ các bội của những hàng dưới khỏi các hàng trên cho đến khi các cột trong $I$ lập thành ma trận đơn vị. Ta được ma trận bậc thang rút gọn $X$ của $W$.

   Ngược lại, cho $X$ là một ma trận bậc thang rút gọn với các phần tử trụ trong $I$, và cho $W$ là không gian hàng của nó. Trong một tổ hợp của các hàng có một hệ số nào đó $\ne 0$, gọi $l$ là hàng đầu tiên có hệ số $\ne 0$. Khi đó phần tử $\ne 0$ đầu tiên của tổ hợp nằm trong cột $i_l$. Vậy các bước nhảy của $W$ là các phần tử của $I$.

   Các cột $I$ của $X$ lập thành ma trận đơn vị. Vậy $W$ nằm trong bản đồ $G_I$, và $X$ là ma trận của @prop:grsm-charts. Trong các tọa độ $x_{lj}$ của bản đồ, ô được cho bởi các phương trình $x_{lj} = 0$ với $j < i_l$. Đây là một không gian con tuyến tính của $\mathbb{A}^{r(n - r)}$. Các tọa độ tự do của nó là các $x_{lj}$ với $j \notin I$ và $j > i_l$, nên có $d(I)$ tọa độ như thế.
2. Mỗi $W$ có đúng một tập các bước nhảy.
3. *Ta đếm gì.* Cho $W$ có các tọa độ Plücker trong $\mathbb{F}_q$, sau khi nhân với một nhân tử chung. Trong một bản đồ $G_I$ chứa $W$, các phần tử của ma trận $X$ là $\pm p_J/p_I$ hoặc $0$ hoặc $1$. Vậy $W$ có một cơ sở trong $\mathbb{F}_q^n$. Ngược lại, một không gian con $r$ chiều của $\mathbb{F}_q^n$ có một ma trận bậc thang rút gọn trên $\mathbb{F}_q$, và ma trận này cho một điểm của $\mathrm{Gr}(r, n)$ với các tọa độ trong $\mathbb{F}_q$. Ma trận bậc thang rút gọn được xác định bởi không gian con. Vậy ta đếm các không gian con $r$ chiều của $\mathbb{F}_q^n$.

   *Hai cách đếm.* Theo phần 1 có $q^{d(I)}$ không gian con như thế với các phần tử trụ trong $I$. Điều này cho tổng. Với tích, ta đếm các danh sách gồm $r$ vectơ độc lập trong $\mathbb{F}_q^n$. Sau $i$ vectơ, vectơ tiếp theo phải nằm ngoài một không gian có $q^i$ phần tử. Vậy có $\prod_{i = 0}^{r - 1} (q^n - q^i)$ danh sách. Mỗi không gian con có $\prod_{i = 0}^{r - 1} (q^r - q^i)$ danh sách như thế làm cơ sở.
:::

::: example ex:grsm-count (Các đường thẳng trong không gian trên một trường hữu hạn)
Ta viết $C_{01}$ cho $C_{\{ 0, 1 \}}$, và cứ thế. Với $\mathrm{Gr}(2, 4)$ các số $d(I)$ là
$$ d(01) = 4 , \quad d(02) = 3 , \quad d(03) = d(12) = 2 , \quad d(13) = 1 , \quad d(23) = 0 . $$
Vậy số các đường thẳng trong $\mathbb{P}^3$ trên $\mathbb{F}_q$ là
$$ q^4 + q^3 + 2q^2 + q + 1 = (q^2 + 1)(q^2 + q + 1) . $$ {#eq:grsm-lines-count}
Công thức tích cho cùng kết quả: ta có $(q^4 - 1)(q^4 - q)/((q^2 - 1)(q^2 - q)) = (q^2 + 1)(q^3 - 1)/(q - 1)$. Với $q = 2, 3, 4, 5$ đó là $35$, $130$, $357$ và $806$ đường thẳng (@fig:grsm-count). Chương trình trong `examples/G7/grassmannian` liệt kê mọi cặp điểm với $q = 2$ và $q = 3$, tính các tọa độ Plücker của chúng và tìm được $35$ và $130$ đường thẳng khác nhau.
:::

::: figure fig:grsm-count {fig=g7-grsm-count width=0.85}
Các đường thẳng của $\mathbb{P}^3$ trên $\mathbb{F}_q$, được sắp xếp theo các ô Schubert. Mỗi thanh cho thấy tỉ lệ của các ô, và tổng số ở bên phải. Tỉ lệ của ô mở tăng theo $q$.
:::

## Sáu vị trí của một đường thẳng

Với các đường thẳng của $\mathbb{P}^3$ cờ @eq:grsm-flag gồm một điểm trong một đường thẳng trong một mặt phẳng:
$$ P = [e_3] , \qquad M = \{ x_0 = x_1 = 0 \} , \qquad H = \{ x_0 = 0 \} , \qquad P \in M \subset H . $$
Ô của một đường thẳng $L$ nói $L$ nằm như thế nào đối với cờ này. Chẳng hạn, $L \in C_{12}$ có nghĩa là $L$ nằm trong $H = \mathbb{P}(E_1)$, cắt $M = \mathbb{P}(E_2)$ tại một điểm, và không chứa $P$. Các đa tạp Schubert được cho bởi các điều kiện yếu hơn.

| Ô | $d(I)$ | Các đường thẳng $L$ trong ô $C_I$ | Các đường thẳng $L$ trong bao đóng $X_I$ |
| --- | --- | --- | --- |
| $C_{01}$ | $4$ | $L \cap M = \emptyset$ | mọi đường thẳng |
| $C_{02}$ | $3$ | $L$ cắt $M$ tại một điểm khác $P$, và $L \not\subset H$ | $L$ cắt $M$ |
| $C_{03}$ | $2$ | $P \in L$, $L \not\subset H$ | $P \in L$ |
| $C_{12}$ | $2$ | $L \subset H$, $P \notin L$ | $L \subset H$ |
| $C_{13}$ | $1$ | $P \in L \subset H$, $L \ne M$ | $P \in L \subset H$ |
| $C_{23}$ | $0$ | $L = M$ | $L = M$ |

Với cột cuối ta cần các bao đóng. Viết $J \ge I$ nếu $j_l \ge i_l$ với mọi $l$, trong đó các phần tử của cả hai tập được xếp theo thứ tự tăng dần. Với các tập con có hai phần tử của $\{ 0, 1, 2, 3 \}$ đây là thứ tự trong @fig:grsm-cells, với các tập lớn hơn ở bên dưới.

::: proposition prop:grsm-closure (Bao đóng của các ô) {lean="none: Mathlib has no Zariski topology on the Grassmannian, so the closures of the Schubert cells have no statement there"}
1. Với mọi tập $I$ hợp của các ô $C_J$ với $J \ge I$ là đóng trong $\mathrm{Gr}(r, n)$. Nó gồm các điểm có $p_J = 0$ với mọi $J$ không thỏa mãn $J \ge I$. Nó chứa $X_I$.
2. Với $\mathrm{Gr}(2, 4)$ hợp này bằng $X_I$.
:::

::: proof
Ta chứng minh phần 1. Phần 2 là @exr:grsm-closure.

Cho $W \in C_I$ với ma trận bậc thang rút gọn $X$, và cho $J$ là một tập có $j_l < i_l$ với một $l$ nào đó. Trong các hàng $l, \dots, r$ của $X$ mọi phần tử ở các cột trước $i_l$ đều bằng $0$. Vậy trong ma trận $r \times r$ với các cột $J$, $r - l + 1$ hàng này bằng $0$ ở $l$ cột đầu. Chúng có nhiều nhất $r - l$ cột khác, nên chúng phụ thuộc, và $p_J(W) = 0$. Do đó $p_J \ne 0$ trên $C_I$ chỉ có thể xảy ra với $J \ge I$. Mặt khác $p_I(W) = 1$.

Gọi $Z_I$ là tập đóng các điểm có $p_J = 0$ với mọi $J \not\ge I$. Một điểm $W$ của một ô $C_{I'}$ với $I' \ge I$ nằm trong $Z_I$: nếu $p_J(W) \ne 0$ thì $J \ge I' \ge I$. Một điểm $W$ của một ô $C_{I'}$ với $I' \not\ge I$ không nằm trong $Z_I$, vì $p_{I'}(W) \ne 0$. Vậy $Z_I$ là hợp trong mệnh đề. Nó chứa $C_I$, và nó đóng, nên nó chứa $X_I$.
:::

Mọi ô đều trơn, vì nó đẳng cấu với một không gian afin. Nhưng một đa tạp Schubert có thể kỳ dị: đa tạp $X_{02}$, tập các đường thẳng cắt $M$, có một điểm kỳ dị tại $M$ (@exr:grsm-cone).

::: check chk:grsm-schubert
1. Đường thẳng đi qua $[0 : 1 : 1 : 0]$ và $[0 : 1 : 0 : 1]$ nằm trong ô nào? Ma trận bậc thang rút gọn của nó là gì?
2. Liệt kê các số $d(I)$ cho $\mathrm{Gr}(2, 5)$, và tìm số các đường thẳng trong $\mathbb{P}^4$ trên $\mathbb{F}_2$ bằng hai cách.
3. Có bao nhiêu đường thẳng trên $\mathbb{F}_q$ cắt đường thẳng cố định $M$ trong $\mathbb{P}^3$, kể cả chính $M$? Dùng các ô.
:::

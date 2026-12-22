---
title: "Phép phân loại các sơ đồ"
source: content/A9-lie-algebras/09-dynkin-classification/05-dynk-classification-diagrams.md
source_hash: "b79cabfd"
translator: agent
reviewed_by: ""
---


Các quy tắc để lại bốn dạng: một xích, một xích có một cạnh kép, một cạnh ba cùng hai đỉnh của nó, và một cây có ba nhánh. Bây giờ ta tìm xem dạng nào trong đó có thể xảy ra.

## Các cây có ba nhánh

Với các số nguyên $p, q, r \geq 1$ cho $T_{p,q,r}$ là cây có ba nhánh gồm các cạnh đơn gặp nhau tại một đỉnh chung. Các nhánh có $p$, $q$ và $r$ đỉnh, và ta đếm đỉnh chung trong mỗi nhánh. Vậy $T_{p,q,r}$ có $p + q + r - 2$ đỉnh. Nếu một trong ba số là $1$, cây là một xích. Nếu không, đỉnh chung là một đỉnh rẽ nhánh. @fig:dynk-tpqr cho thấy $T_{5,3,2}$ và điều kiện mà ta sẽ tìm ra.

::: figure fig:dynk-tpqr {fig=a9-dynk-tpqr width=1}
(a) Cây $T_{5,3,2}$, tức là $E_8$, với các nhánh có $5$, $3$ và $2$ đỉnh. (b) Các cặp $(p, q)$ với $p \geq q \geq 2$ cho các cây $T_{p,q,2}$. Miền được tô màu là $1/p + 1/q + 1/2 > 1$, và các chấm trong đó là các sơ đồ kiểu D và E. Các vòng tròn nhỏ trên đường cong là $(4, 4)$ và $(6, 3)$.
:::

## Định lý

::: theorem thm:dynk-diagrams (Các sơ đồ Dynkin liên thông) {lean="none: the classification of Dynkin diagrams; Mathlib does not have it in v4.36.0"}
Sơ đồ Dynkin của mọi cơ sở nghiệm của một hệ nghiệm bất khả quy là một trong các sơ đồ
$$ A_n \ (n \geq 1), \quad B_n \ (n \geq 2), \quad C_n \ (n \geq 3), \quad D_n \ (n \geq 4), \quad E_6, \quad E_7, \quad E_8, \quad F_4, \quad G_2 $$
của @fig:dynk-opening, và không có hai sơ đồ nào trong đó là như nhau.
:::

Mục 9.6 chứng tỏ rằng mỗi sơ đồ trong đó đều xuất hiện. Vậy các sơ đồ Dynkin liên thông đúng là chín kiểu này.

::: proof
Cho $\Delta$ là một cơ sở nghiệm có $n$ phần tử. Các vectơ đơn vị của $\Delta$ tạo thành một tập chấp nhận được $U$, và đồ thị $\Gamma$ của nó là đồ thị Coxeter. Theo @prop:dynk-connected, $\Gamma$ liên thông. Trong các bước 1 đến 4 ta tìm $\Gamma$, và trong bước 5 ta tìm các mũi tên.

*Bước 1: một cạnh ba.* Nếu $u$ và $v$ được nối bằng ba cạnh, thì theo quy tắc 4 không có cạnh nào khác gặp $u$ hoặc $v$. Vì $\Gamma$ liên thông, $U = \{u, v\}$. Đây là đồ thị của $G_2$. Từ đây trở đi chỉ có cạnh đơn và cạnh kép.

*Bước 2: nhiều nhất một chỗ đặc biệt.* Ta gọi một cạnh kép, và cả một đỉnh có ba đỉnh kề, là một chỗ đặc biệt. Theo quy tắc 4 không đỉnh nào có hơn ba đỉnh kề, và các cạnh tại một đỉnh có ba đỉnh kề là cạnh đơn. Giả sử có hai chỗ đặc biệt. Chọn hai chỗ trong đó và một đường đi trong $\Gamma$ nối chúng, sao cho đường đi này ngắn nhất có thể. Nếu một chỗ đặc biệt là một cạnh kép, đường đi bắt đầu ở một trong hai đầu của nó và không dùng cạnh ấy. Không có chỗ đặc biệt nào khác nằm trên đường đi, nên mọi cạnh của nó là cạnh đơn. Đường đi cũng có thể chỉ có một đỉnh.

Theo quy tắc 5 ta co đường đi lại thành một đỉnh $v$. Một cạnh kép ở một đầu của đường đi trở thành hai cạnh tại $v$. Một đỉnh có ba đỉnh kề, ở một đầu của một đường đi có ít nhất hai đỉnh, cho thêm hai cạnh tại $v$, vì đường đi dùng một trong ba cạnh của nó. Nếu đường đi có một đỉnh, đỉnh này nằm trên hai cạnh kép, hoặc trên một cạnh kép với hai đỉnh kề khác nữa. Trong mọi trường hợp có ít nhất bốn cạnh gặp nhau tại một đỉnh, trái với quy tắc 4. Vậy có nhiều nhất một chỗ đặc biệt.

Nếu không có chỗ nào, mọi đỉnh có nhiều nhất hai đỉnh kề và mọi cạnh là cạnh đơn. Vì $\Gamma$ liên thông và không có chu trình, nó là một xích, đồ thị của $A_n$.

*Bước 3: một cạnh kép.* Không đỉnh nào có ba đỉnh kề, nên $\Gamma$ là một xích có một cạnh kép. Ta viết các đỉnh của nó là $u_1, \dots, u_p, v_q, \dots, v_1$, với cạnh kép giữa $u_p$ và $v_q$ và $p, q \geq 1$. Đặt
$$ u = \sum_{i=1}^{p} iu_i, \qquad v = \sum_{i=1}^{q} iv_i . $$
Vì $2(u_i, u_{i+1}) = -1$, ta có
$$ (u, u) = \sum_{i=1}^{p} i^2 - \sum_{i=1}^{p-1} i(i + 1) = p^2 - \sum_{i=1}^{p-1} i = \frac{p(p + 1)}{2} . $$ {#eq:dynk-arm-length}
Cũng như vậy $(v, v) = q(q + 1)/2$. Chỉ $u_p$ và $v_q$ được nối, với $(u_p, v_q)^2 = \tfrac12$. Vậy $(u, v)^2 = p^2q^2/2$. Các vectơ $u$ và $v$ độc lập tuyến tính, nên bất đẳng thức Cauchy-Schwarz (@thm:orth-cauchy-schwarz) là ngặt:
$$ \frac{p^2q^2}{2} < \frac{p(p + 1)}{2} \cdot \frac{q(q + 1)}{2} . $$
Ta chia cho $pq/4$ và được $2pq < (p + 1)(q + 1)$. Điều này tương đương với $(p - 1)(q - 1) < 2$. Vậy $p = 1$, hoặc $q = 1$, hoặc $p = q = 2$. Trong hai trường hợp đầu cạnh kép nằm ở một đầu của xích, như trong $B_n$ và $C_n$. Trong trường hợp cuối đồ thị là đồ thị của $F_4$.

*Bước 4: một đỉnh có ba đỉnh kề.* Mọi cạnh là cạnh đơn, nên $\Gamma$ là một cây $T_{p,q,r}$ với $p \geq q \geq r \geq 2$. Cho $z$ là đỉnh chung. Cho $u_1, \dots, u_{p-1}$ là các đỉnh khác của nhánh thứ nhất, trong đó $u_1$ là đầu mút và $u_{p-1}$ được nối với $z$. Đặt $u = \sum_{i=1}^{p-1} iu_i$. Theo @eq:dynk-arm-length với $p - 1$ thay cho $p$, ta có $(u, u) = (p - 1)p/2$. Ngoài ra $(u, z) = -(p - 1)/2$. Vậy góc $\theta_p$ giữa $u$ và $z$ có
$$ \cos^2\theta_p = \frac{(u, z)^2}{(u, u)(z, z)} = \frac{(p - 1)^2}{4} \cdot \frac{2}{(p - 1)p} = \frac{p - 1}{2p} = \frac12\left(1 - \frac1p\right) . $$ {#eq:dynk-arm-angle}
Các nhánh khác cho các vectơ $v$ và $w$ với $q$ và $r$ thay cho $p$. Các vectơ $u$, $v$, $w$ trực giao với nhau, vì không có cạnh nào giữa các nhánh khác nhau. Vì $z$ không thuộc không gian sinh của chúng, hình chiếu của nó xuống không gian sinh ấy ngắn hơn $z$. Bình phương độ dài của hình chiếu là tổng của ba số $\cos^2$. Vậy
$$ \frac12\left(1 - \frac1p\right) + \frac12\left(1 - \frac1q\right) + \frac12\left(1 - \frac1r\right) < 1, \qquad \text{tức là} \qquad \frac1p + \frac1q + \frac1r > 1 . $$ {#eq:dynk-pqr}
Từ $p \geq q \geq r$ ta được $3/r > 1$, nên $r = 2$. Khi đó $1/p + 1/q > \tfrac12$. Vậy $2/q > \tfrac12$ và $q \in \{2, 3\}$. Với $q = 2$ mọi $p \geq 2$ đều được phép. Cây $T_{p,2,2}$ có $n = p + 2$ đỉnh và là đồ thị của $D_n$ với $n \geq 4$. Với $q = 3$ ta cần $1/p > \tfrac16$, nên $p \in \{3, 4, 5\}$. Các cây $T_{3,3,2}$, $T_{4,3,2}$ và $T_{5,3,2}$ có $6$, $7$ và $8$ đỉnh. Chúng là các đồ thị của $E_6$, $E_7$ và $E_8$.

*Bước 5: các mũi tên.* Một đồ thị chỉ có cạnh đơn đã là một sơ đồ Dynkin. Các đồ thị khác có một cạnh bội, và có hai cách chọn mũi tên cho nó.

- $G_2$ và cạnh kép với $n = 2$: nếu ta đổi chỗ hai đỉnh, cách chọn này trở thành cách chọn kia. Vậy mỗi trường hợp có một sơ đồ, $G_2$ và $B_2$.
- Xích với $n \geq 3$ và cạnh kép ở một đầu: mũi tên chỉ đến đỉnh cuối cùng hoặc chỉ ra xa nó. Điều này cho $B_n$ và $C_n$. Chúng khác nhau, vì mọi đẳng cấu của các đồ thị này cố định đỉnh cuối cùng.
- Xích với $p = q = 2$: nếu ta đảo ngược thứ tự của xích, cách chọn này trở thành cách chọn kia. Vậy có một sơ đồ $F_4$.

*Không có sự lặp lại.* Ta đã so sánh các sơ đồ có cùng đồ thị trong bước 5. Mọi cặp khác có đồ thị khác nhau. Chúng khác nhau ở số đỉnh, ở các cạnh bội, ở chỗ của cạnh kép hoặc ở độ dài của các nhánh.
:::

Bất đẳng thức @eq:dynk-pqr không chỉ là điều kiện cần. Hãy gán cho $T_{p,q,r}$ ma trận với $2$ trên đường chéo và $-1$ cho mỗi cạnh, và cho $x_p$ là định thức của nó khi $q$ và $r$ cố định. Với $p = 1$ ta có một xích gồm $q + r - 1$ đỉnh, nên $x_1 = q + r$. Bây giờ bỏ đầu mút của nhánh thứ nhất. Theo khai triển @eq:dynk-leaf, $x_p = 2x_{p-1} - x_{p-2}$ với $p \geq 3$. Với $p = 2$ đỉnh chung là đỉnh kề của đầu mút. Khi bỏ cả hai, còn lại hai xích gồm $q - 1$ và $r - 1$ đỉnh, nên $x_2 = 2(q + r) - qr$. Vậy mỗi bước cộng thêm cùng một số $q + r - qr$, và $x_p = qr + p(q + r - qr)$. Đó là
$$ \det T_{p,q,r} = pqr\left(\frac1p + \frac1q + \frac1r - 1\right) . $$ {#eq:dynk-tpqr-det}
Giả sử bất đẳng thức đúng. Hãy dựng cây từ xích gồm nhánh thứ hai và nhánh thứ ba, rồi thêm lần lượt từng đỉnh của nhánh thứ nhất. Mỗi bước cho một xích hoặc một cây $T_{k,q,r}$ với $k \leq p$. Mọi định thức của chúng đều dương, vì $1/k \geq 1/p$. Vậy ma trận xác định dương theo tiêu chuẩn các định thức con chính ở góc trên bên trái (@thm:positive-definite-tests), và một nửa của nó chứa các tích trong của một tập chấp nhận được.

Với $(5, 3, 2)$ đây là $6 + 10 + 15 - 30 = 1$, định thức của $E_8$. Ba bộ ba có tổng bằng $1$ là $(3, 3, 3)$, $(4, 4, 2)$ và $(6, 3, 2)$, và các cây của chúng có định thức $0$. Cũng các bộ ba ấy mô tả các phép lát mặt phẳng bằng những tam giác bằng nhau với các góc $\pi/p$, $\pi/q$, $\pi/r$. Các bộ ba có tổng lớn hơn $1$ thuộc về mặt cầu và các khối đa diện đều theo cùng cách đó.

## Tìm kiếm bằng máy tính

Ta có thể kiểm tra định lý ở hạng nhỏ mà không cần hình học. Ta nói rằng một ma trận vuông các số nguyên có kiểu hữu hạn nếu nó thỏa mãn ba điều kiện. Các phần tử trên đường chéo là $2$. Các phần tử khác là $\leq 0$, và $c_{ij} = 0$ khi và chỉ khi $c_{ji} = 0$. Mọi định thức con chính đều dương. Theo phần 1 của @prop:dynk-det mọi ma trận Cartan có kiểu hữu hạn.

::: algorithm alg:dynk-posdef (Các ma trận kiểu hữu hạn)
Đầu vào: một hạng $n$. Đầu ra: mọi ma trận kiểu hữu hạn có hạng $n$.

1. Bắt đầu với danh sách chỉ chứa ma trận $(2)$.
2. Lặp lại $n - 1$ lần: với mỗi ma trận trong danh sách, gắn thêm một hàng và một cột theo mọi cách có thể. Các cặp phần tử mới là $(0, 0)$ hoặc $(-a, -b)$ với $a, b \in \{1, 2, 3\}$. Giữ lại một ma trận mới nếu các định thức con chính chứa hàng cuối của nó đều dương.
3. Trả về danh sách.
:::

Một định thức con có hai hàng là $4 - c_{ij}c_{ji}$, nên các phần tử $0, -1, -2, -3$ là đủ. Các định thức con không chứa hàng cuối đã được kiểm tra ở một vòng trước.

```go file=examples/A9/dynkin/dynkin.go region=posdef
found := []Matrix{{{2}}}
for range n - 1 {
    var next []Matrix
    for _, c := range found {
        for _, d := range border(c) { // one more row and column
            if positive(d) { // the new principal minors
                next = append(next, d)
            }
        }
    }
    found = next
}
return found
```

Chương trình giữ lại các ma trận có đồ thị liên thông và đếm chúng sai khác một phép đánh số lại.

| Hạng | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- |
| Ma trận liên thông kiểu hữu hạn | $1$ | $5$ | $15$ | $88$ |
| Sai khác một phép đánh số lại | $1$ | $3$ | $3$ | $5$ |
| Các kiểu | $A_1$ | $A_2, B_2, G_2$ | $A_3, B_3, C_3$ | $A_4, B_4, C_4, D_4, F_4$ |

Phép tìm kiếm tìm ra các kiểu của định lý và không gì khác. Điều này đúng ở mọi hạng, như ví dụ tiếp theo cho thấy.

::: example ex:dynk-finite-type (Mọi ma trận kiểu hữu hạn là một ma trận Cartan)
Cho $C$ có kiểu hữu hạn. Cho $S$ là ma trận đối xứng với $2$ trên đường chéo và $-\sqrt{c_{ij}c_{ji}}$ ở các vị trí khác. Trước hết giả sử đồ thị của $C$ không có chu trình. Trong khai triển của một định thức con chính chỉ còn lại các tích theo các cặp $c_{ij}c_{ji}$, nên $S$ và $C$ có cùng các định thức con chính. Vậy $S$ xác định dương, và $\tfrac12S$ chứa các tích trong của một tập chấp nhận được.

Bây giờ giả sử có một chu trình, và lấy một chu trình ngắn nhất. Phần tương ứng của $C$ có thêm hai số hạng trong định thức, $-P_1$ và $-P_2$, trong đó $P_1$ và $P_2$ là các tích của những $|c_{ij}|$ theo hai chiều quanh chu trình. Với $S$ cả hai được thay bằng $-\sqrt{P_1P_2}$. Vì $P_1 + P_2 \geq 2\sqrt{P_1P_2}$, định thức của $S$ ít nhất bằng định thức của $C$, nên nó dương. Các định thức con nhỏ hơn khớp nhau như trước. Vậy phần này của $S$ xác định dương và cho một tập chấp nhận được có một chu trình, trái với quy tắc 3.

Vậy chứng minh của @thm:dynk-diagrams áp dụng được cho $C$. Nếu đồ thị liên thông, $C$ thu được từ ma trận của một trong chín kiểu bằng một phép đánh số lại. Theo Mục 9.6 mỗi ma trận trong đó là một ma trận Cartan, và một ma trận có nhiều thành phần được ghép từ các khối như vậy.
:::

::: check chk:dynk-classification-diagrams
1. Tìm các bộ ba $(p, q, r)$ với $p \geq q \geq r \geq 2$ và $1/p + 1/q + 1/r > 1$ sao cho $T_{p,q,r}$ có đúng $7$ đỉnh.
2. Vì sao xích gồm năm đỉnh với cạnh kép giữa đỉnh thứ hai và đỉnh thứ ba không phải là đồ thị Coxeter của một cơ sở nghiệm?
3. Có bao nhiêu ma trận thu được từ ma trận Cartan của $D_4$ bằng một phép đánh số lại?
:::

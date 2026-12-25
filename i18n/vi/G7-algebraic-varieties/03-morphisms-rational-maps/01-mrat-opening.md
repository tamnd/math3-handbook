---
title: "Các điểm hữu tỉ của một đường tròn"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/01-mrat-opening.md
source_hash: "4482f73c"
translator: agent
reviewed_by: ""
---

## Một điểm cho mọi điểm khác

Cho $\operatorname{char} k \ne 2$, và cho $C$ là đường tròn $x^2 + y^2 = 1$. Điểm $P = (-1, 0)$ nằm trên $C$. Một đường thẳng đi qua $P$ với hệ số góc $t$ là $y = t(x + 1)$. Tại một điểm chung với $C$ ta có
$$ 0 = x^2 + t^2(x + 1)^2 - 1 = (x + 1)\bigl( (1 + t^2)x - (1 - t^2) \bigr) . $$
Nhân tử thứ nhất là $P$. Nếu $t^2 \ne -1$ thì nhân tử thứ hai cho thêm một điểm:
$$ (x, y) = \left( \frac{1 - t^2}{1 + t^2} , \ \frac{2t}{1 + t^2} \right) , \qquad t = \frac{y}{x + 1} . $$ {#eq:mrat-circle}
Hai công thức là nghịch đảo của nhau. Với điểm thứ nhất $x + 1 = \frac{2}{1 + t^2}$, nên $\frac{y}{x + 1} = t$. Ngược lại, mỗi điểm của $C$ trừ $P$ là điểm thứ hai trên đường thẳng của nó đi qua $P$. Cả hai công thức chỉ dùng các phép toán của một trường. Vậy một $t$ hữu tỉ cho một điểm hữu tỉ, và mọi điểm hữu tỉ của $C$ trừ $P$ đến từ một $t$ hữu tỉ.

::: example ex:mrat-triples (Tam giác vuông có các cạnh nguyên)
Với $t = m/n$ điểm đó là $\left( \frac{n^2 - m^2}{n^2 + m^2}, \frac{2mn}{n^2 + m^2} \right)$. Bỏ mẫu đi ta được $(n^2 - m^2)^2 + (2mn)^2 = (n^2 + m^2)^2$. Các giá trị $t = \tfrac12$ và $t = \tfrac23$ cho các bộ ba $(3, 4, 5)$ và $(5, 12, 13)$.
:::

## Một ánh xạ có hai công thức

Giá trị của $t$ tại chính $P$ là gì? Công thức $y/(x + 1)$ cho $0/0$. Phương trình của đường tròn giúp ta. Nó nói rằng $y \cdot y = (1 - x)(x + 1)$, nên với các điểm có $y \ne 0$
$$ \frac{y}{x + 1} = \frac{1 - x}{y} . $$ {#eq:mrat-two-formulas}
Tại $P$ công thức mới là $2/0$. Đây không phải là một phần tử của $k$, nhưng nó là một điểm của đường thẳng xạ ảnh. Hãy viết hệ số góc như một điểm của $\mathbb{P}^1$ với các tọa độ thuần nhất. Khi đó
$$ \varphi(x, y) = [x + 1 : y] = [y : 1 - x] . $$ {#eq:mrat-circle-map}
Tại mỗi điểm của $C$ ít nhất một trong hai biểu thức không là $[0 : 0]$, và nếu cả hai có nghĩa thì chúng bằng nhau. Vậy $\varphi$ xác định trên toàn bộ $C$, và $\varphi(P) = [0 : 1]$. Đó là hệ số góc của đường thẳng đứng, tức là tiếp tuyến tại $P$. Bóng của bóng đèn là điểm ở vô cực của bức tường.

Theo chiều kia cũng có một vấn đề. Nếu $t = i$ là một căn bậc hai của $-1$ thì @eq:mrat-circle có mẫu $0$. Trong các tọa độ thuần nhất ánh xạ là $[s : t] \mapsto [s^2 - t^2 : 2st : s^2 + t^2]$, và $[1 : \pm i]$ được chuyển thành $[2 : \pm 2i : 0] = [1 : \pm i : 0]$. Đó là hai điểm ở vô cực của $C$. Vậy bao đóng xạ ảnh của đường tròn và đường thẳng xạ ảnh tương ứng với nhau từng điểm một, không có ngoại lệ.

Ví dụ này cho thấy một định nghĩa của ánh xạ phải cho phép những gì.

- Một ánh xạ có thể xác định tại mọi điểm dù không có công thức nào của nó xác định tại mọi điểm.
- Một ánh xạ nên được cho bởi các thương của các đa thức gần mỗi điểm, và các thương có thể thay đổi từ điểm này sang điểm khác.
- Với các đa tạp xạ ảnh, những giá trị tưởng như vô hạn trở thành các điểm như mọi điểm khác.

Mục tiếp theo bắt đầu với các hàm, tức là với các ánh xạ đến $k$.

::: check chk:mrat-opening
1. Điểm nào của đường tròn ứng với $t = \tfrac34$, và bộ ba số nguyên nào?
2. Tính $\varphi(1, 0)$ và $\varphi(0, 1)$ bằng cả hai biểu thức trong @eq:mrat-circle-map, khi chúng có nghĩa.
3. Với những $t$ nào đường thẳng $y = t(x + 1)$ gặp đường tròn chỉ tại $P$, trên $\mathbb{C}$?
:::

---
title: "Dùng tam giác làm định nghĩa"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/01-catz-opening.md
source_hash: "fa02f956"
translator: agent
reviewed_by: ""
---

Một tam giác trong một không gian trắc địa $X$ gồm ba điểm và ba đường trắc địa giữa chúng, là các cạnh của nó. Theo bất đẳng thức tam giác cho các đỉnh $p, x, y$ của nó, có các điểm $\bar p, \bar x, \bar y \in E^2$ với
$$ |\bar p - \bar x| = d(p, x) , \qquad |\bar p - \bar y| = d(p, y) , \qquad |\bar x - \bar y| = d(x, y) . $$
Chúng tạo thành tam giác so sánh. Tam giác này là duy nhất, sai khác một phép dời hình của mặt phẳng. Một điểm $z$ trên một cạnh, chẳng hạn ở tỉ lệ $t$ của $[x, y]$, có một điểm so sánh $\bar z$ ở tỉ lệ $t$ của $[\bar x, \bar y]$.

Trong mặt phẳng, ba cạnh xác định khoảng cách từ một đỉnh đến một điểm của cạnh đối diện. Đặt $\bar z = (1 - t)\bar x + t\bar y$. Các vectơ $u = \bar x - \bar p$ và $v = \bar y - \bar p$ thỏa mãn $|(1 - t)u + tv|^2 = (1 - t)|u|^2 + t|v|^2 - t(1 - t)|u - v|^2$, như ta thấy khi khai triển. Vậy
$$ |\bar p - \bar z|^2 = (1 - t)\, d(p, x)^2 + t\, d(p, y)^2 - t(1 - t)\, d(x, y)^2 . $$ {#eq:catz-stewart}

::: example ex:catz-medians (Ba đường trung tuyến)
Lấy $t = \frac12$ trong @eq:catz-stewart.

1. *Mặt phẳng.* Trong một tam giác với các cạnh $3, 4, 5$, gọi $m$ là trung điểm của cạnh $5$. Khi đó $|\bar p - \bar m|^2 = \frac{9 + 16}{2} - \frac{25}{4} = \frac{25}{4}$, nên trung tuyến có độ dài $2.5$.
2. *Cây.* Một kiềng ba chân là một cây có một đỉnh trong $o$ và ba chân. Giả sử mỗi chân có độ dài $1$. Các đầu mút $p, x, y$ đôi một cách nhau một khoảng $2$, và trung điểm của $[x, y]$ là $o$. Vậy trung tuyến là $1$. Trong mặt phẳng, nó là $\sqrt3 = 1.732$.
3. *Mặt cầu.* Trên mặt cầu đơn vị, lấy cực bắc $p$ và hai điểm $x, y$ trên xích đạo có kinh độ $0$ và $\frac\pi2$. Chúng đôi một cách nhau một khoảng $\frac\pi2$. Mỗi điểm của xích đạo cách $p$ một khoảng $\frac\pi2 = 1.571$. Trong mặt phẳng, trung tuyến là $\frac{\sqrt3}{2} \cdot \frac\pi2 = 1.360$.
:::

Vậy các tam giác trong một cây mảnh hơn trong mặt phẳng, và trên một mặt cầu chúng dày hơn. Theo một định lý của G8, các tam giác trong một đa tạp đầy đủ, đơn liên có độ cong không quá $0$ thì không dày hơn trong mặt phẳng. Một cây không có tensor độ cong, nên ta lấy phép so sánh này làm định nghĩa.

::: check chk:catz-opening
1. Một kiềng ba chân có các chân $1, 1, 4$. Tính trung tuyến xuất phát từ đầu mút của chân dài, và trung tuyến tương ứng của tam giác so sánh.
2. Với những tam giác nào trong mặt phẳng, trung tuyến ứng với cạnh $a$ bằng $\frac a2$?
:::

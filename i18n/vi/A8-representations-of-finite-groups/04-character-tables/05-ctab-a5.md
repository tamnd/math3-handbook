---
title: "Bảng đặc trưng của A5"
source: content/A8-representations-of-finite-groups/04-character-tables/05-ctab-a5.md
source_hash: "98e69e54"
translator: agent
reviewed_by: ""
---

## Các lớp

Nhóm $A_5$ có $60$ phần tử: phần tử đơn vị, $15$ tích của hai phép chuyển vị, $20$ $3$-chu trình và $24$ $5$-chu trình. Ba tập đầu tiên là các lớp của $A_5$, vì tâm hóa tử của chúng trong $S_5$ chứa một hoán vị lẻ. Chẳng hạn, $(1\ 2)$ giao hoán với $(1\ 2)(3\ 4)$, và $(4\ 5)$ giao hoán với $(1\ 2\ 3)$. Tâm hóa tử của $g = (1\ 2\ 3\ 4\ 5)$ trong $S_5$ có $120/24 = 5$ phần tử, nên nó là $\langle g \rangle \subseteq A_5$. Theo @prop:alt-class-split, các $5$-chu trình tách thành hai lớp, mỗi lớp $12$ phần tử. Gọi $K$ là lớp của $g$, và $K'$ là lớp của $g^2 = (1\ 3\ 5\ 2\ 4)$. Đây là phương trình lớp @eq:alt-a5-classes của A3.

Vậy $g$ và $g^2$ không liên hợp trong $A_5$ (A3, @ex:alt-classes-a5). Phép liên hợp bởi $(1\ 2)$ biến $A_5$ thành chính nó và biến $K$ thành $K'$. Thật vậy, nếu nó biến $K$ thành $K$, thì mọi phần tử của $S_5 = A_5 \cup (1\ 2)A_5$ đều biến $K$ thành $K$, và $K$ sẽ là toàn bộ lớp của $g$ trong $S_5$. Năm lớp cho năm đặc trưng bất khả quy, với $\sum \chi(1)^2 = 60$.

## Ba hàng từ hình học

Theo A3, @exr:alt-icosahedron-a5, nhóm các phép quay của khối hai mươi mặt đều đẳng cấu với $A_5$. Tác động của nó trên $\mathbb{R}^3$ là một biểu diễn bậc $3$. Một phép quay góc $\theta$ có các trị riêng $1, e^{i\theta}, e^{-i\theta}$, nên vết của nó là $1 + 2\cos\theta$. @fig:ctab-icosahedron xếp $59$ phép quay khác $1$ theo trục của chúng, như trong @fig:alt-icosahedron-classes.

::: figure fig:ctab-icosahedron {fig=a8-ctab-icosahedron width=0.95}
Bên trái: khối hai mươi mặt đều với một trục của mỗi loại, qua hai đỉnh đối nhau, qua tâm của hai mặt đối nhau, và qua trung điểm của hai cạnh đối nhau. Bên phải: các phép quay theo loại, với số lượng và vết của chúng. Các phép quay góc $\pm 2\pi/5$ có vết $\varphi$, và các phép quay góc $\pm 4\pi/5$ có vết $1 - \varphi$.
:::

Các giá trị đến từ Mục 4.4: $1 + 2\cos(2\pi/5) = \varphi$ và $1 + 2\cos(4\pi/5) = 1 - \varphi$. Một phép quay góc $2\pi/3$ có vết $0$, và một phép quay nửa vòng có vết $-1$. Một phép quay cấp $5$ góc $2\pi/5$ ứng với một $5$-chu trình. Nếu chu trình này nằm trong $K'$, ta hợp thành đẳng cấu với phép liên hợp bởi $(1\ 2)$. Khi đó nó nằm trong $K$, và bình phương của nó, một phép quay góc $4\pi/5$, nằm trong $K'$. Các ma trận liên hợp có vết bằng nhau, nên đặc trưng $\chi_3$ của biểu diễn này nhận các giá trị
$$ \chi_3 = 3, -1, 0, \varphi, 1 - \varphi $$
trên các lớp của $1$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $K$ và $K'$. Với $\varphi^2 + (1 - \varphi)^2 = 2\varphi^2 - 2\varphi + 1 = 3$, ta được
$$ \langle \chi_3, \chi_3 \rangle = \frac{1}{60}\left(9 + 15 + 0 + 12 \cdot 3\right) = 1 . $$
Vậy $\chi_3$ bất khả quy.

Gọi $c$ là phép liên hợp bởi $(1\ 2)$. Nó là một tự đẳng cấu của $A_5$, nên $\chi_3' = \chi_3 \circ c$ là đặc trưng của một biểu diễn bất khả quy bậc $3$. Nó đổi chỗ các giá trị trên $K$ và $K'$:
$$ \chi_3' = 3, -1, 0, 1 - \varphi, \varphi . $$
Vì $\varphi \ne 1 - \varphi$, đây là một đặc trưng mới. Hai hàng khác nhau ở dấu của $\sqrt{5}$.

Đặc trưng hoán vị $\pi$ của $A_5$ trên $\{1, \dots, 5\}$ nhận các giá trị $5, 1, 2, 0, 0$. Khi đó $\chi_4 = \pi - 1 = 4, 0, 1, -1, -1$ có chuẩn $\frac{1}{60}(16 + 0 + 20 + 12 + 12) = 1$, nên nó bất khả quy.

## Hàng cuối cùng

Các bậc đến giờ cho $1 + 9 + 9 + 16 = 35$, nên bậc cuối cùng là $5$. Theo Mục 4.2, hàng cuối cùng là $\chi_5(g) = -\frac{1}{5}(1 + 3\chi_3(g) + 3\chi_3'(g) + 4\chi_4(g))$ với $g \ne 1$. Tại $(1\ 2)(3\ 4)$ giá trị này là $-\frac{1}{5}(1 - 3 - 3) = 1$, và tại $(1\ 2\ 3)$ nó là $-\frac{1}{5}(1 + 4) = -1$. Trên $K$ và $K'$ nó là $-\frac{1}{5}(1 + 3 - 4) = 0$, vì $\chi_3 + \chi_3' = 1$ ở đó. Vậy $\chi_5 = 5, 1, -1, 0, 0$.

Bình phương đối xứng cho một cách nhìn thứ hai về $\chi_5$. Theo @prop:chor-sym-alt, $\operatorname{Sym}^2$ của $\chi_3$ có các giá trị $\frac{1}{2}(\chi_3(h)^2 + \chi_3(h^2))$. Vì $g^2 \in K'$ và $(g^2)^2 = g^4 \in K$, điều này cho $6, 2, 0, 1, 1$. Tích trong của nó với $1$ là $\frac{1}{60}(6 + 30 + 12 + 12) = 1$, và $\operatorname{Sym}^2\chi_3 - 1 = \chi_5$. Vậy $\chi_5$ là đặc trưng của biểu diễn trên các dạng toàn phương trên $\mathbb{R}^3$ có vết $0$.

::: theorem thm:ctab-a5 (Bảng đặc trưng của A5) {lean="none: phát biểu là một phép tính với một bảng đặc trưng cụ thể, được để lại cho một lượt sau"}
Bảng đặc trưng của $A_5$ như sau, với $\varphi = (1 + \sqrt{5})/2$.

| | $1$ | $(1\ 2)(3\ 4)$ | $(1\ 2\ 3)$ | $(1\ 2\ 3\ 4\ 5)$ | $(1\ 3\ 5\ 2\ 4)$ |
|---|---|---|---|---|---|
| cỡ | $1$ | $15$ | $20$ | $12$ | $12$ |
| $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_3$ | $3$ | $-1$ | $0$ | $\varphi$ | $1 - \varphi$ |
| $\chi_3'$ | $3$ | $-1$ | $0$ | $1 - \varphi$ | $\varphi$ |
| $\chi_4$ | $4$ | $0$ | $1$ | $-1$ | $-1$ |
| $\chi_5$ | $5$ | $1$ | $-1$ | $0$ | $0$ |
:::

::: proof
Các hàng $1, \chi_3, \chi_3', \chi_4$ là các đặc trưng bất khả quy có chuẩn $1$, và chúng đôi một phân biệt, theo các tính toán ở trên. Hàng $\chi_5 = \operatorname{Sym}^2\chi_3 - 1$ là một đặc trưng, vì $\operatorname{Sym}^2\chi_3$ chứa $1$ đúng một lần. Chuẩn của nó là $\frac{1}{60}(25 + 15 + 20) = 1$, nên nó bất khả quy, và bậc của nó khác bậc của các hàng kia. Đó là năm đặc trưng bất khả quy, và $A_5$ có năm lớp, nên bảng đã đầy đủ theo @thm:chor-basis.
:::

@fig:ctab-a5 cho thấy bảng cùng hai phép đối xứng của nó. Phép liên hợp bởi $(1\ 2)$ đổi chỗ hai cột cuối, và nó cũng đổi chỗ hai hàng bậc $3$.

::: figure fig:ctab-a5 {fig=a8-ctab-a5 width=0.95}
Bảng đặc trưng của $A_5$. Bốn ô $\varphi$ và $1 - \varphi$ được tô màu. Phía trên, phép liên hợp bởi $(1\ 2)$ đổi chỗ hai lớp $5$-chu trình. Bên trái, cùng phép đổi chỗ đó hoán đổi hai hàng bậc $3$.
:::

## Tính đơn từ bảng

Bảng cho thấy một lần nữa rằng $A_5$ là nhóm đơn (@thm:alt-a5-simple). Theo @cor:ctab-simple, chỉ cần mỗi hàng khác $1$ nhận giá trị bằng bậc của nó chỉ tại $1$. Hàng $\chi_3$ nhận các giá trị $-1, 0, \varphi, 1 - \varphi$ ngoài $1$, và không giá trị nào bằng $3$. Điều tương tự đúng với $\chi_3'$. Hàng $\chi_4$ có $0, 1, -1, -1$, và $\chi_5$ có $1, -1, 0, 0$. Vậy mọi đặc trưng khác $1$ đều trung thành. Chứng minh trong A3 dùng các cỡ lớp $1, 15, 20, 12, 12$, mà bảng cũng cho.

Bảng cũng cho thấy mỗi phần tử của $A_5$ liên hợp với nghịch đảo của nó, vì mọi cột đều thực. Với một $5$-chu trình, điều này không hiển nhiên, vì $g$ và $g^2$ không liên hợp.

::: check chk:ctab-a5
1. Kiểm tra rằng $\langle \chi_3, \chi_3' \rangle = 0$.
2. Dùng cột của $(1\ 2\ 3\ 4\ 5)$ để tìm cấp của tâm hóa tử của nó trong $A_5$.
3. Chứng minh rằng thu hẹp của $\chi_3$ về nhóm con $A_4$ là đặc trưng $\psi$ của Mục 4.4.
:::

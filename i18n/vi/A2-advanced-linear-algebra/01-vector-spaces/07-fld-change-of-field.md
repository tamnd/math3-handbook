---
title: Đổi trường
source: content/A2-advanced-linear-algebra/01-vector-spaces/07-fld-change-of-field.md
source_hash: "e4dc4b4e"
translator: agent
reviewed_by: ""
---

Một không gian trên $\mathbb{C}$ cũng là một không gian trên $\mathbb{R}$: ta thôi dùng các vô hướng phức không phải là số thực. Mục này xét điều gì xảy ra với cơ sở và số chiều khi trường thu nhỏ lại. Câu trả lời là một công thức tích, công thức tháp, và nó có ngay một hệ quả cho các trường hữu hạn.

## Thu hẹp vô hướng

::: definition def:fld-restriction-of-scalars (Thu hẹp vô hướng)
Cho $F$ là một trường con của $K$, và cho $V$ là một không gian trên $K$. Cùng tập $V$ đó, với cùng phép cộng và với các bội $cv$ chỉ cho $c$ thuộc $F$, là một không gian trên $F$. Việc chuyển từ $K$-không gian sang $F$-không gian này là **thu hẹp vô hướng**.
:::

::: lean def:fld-restriction-of-scalars
:::

Các quy tắc của không gian với vô hướng thuộc $F$ nằm trong số các quy tắc với vô hướng thuộc $K$, nên không có gì cần chứng minh. Một không gian con trên $K$ là một không gian con trên $F$, và một ánh xạ $K$-tuyến tính là $F$-tuyến tính. Điều ngược lại không đúng: có nhiều $F$-không gian con hơn và nhiều ánh xạ $F$-tuyến tính hơn.

::: example ex:fld-c-over-r (Các số phức như một mặt phẳng thực)
Thu hẹp vô hướng của $\mathbb{C}$ từ $\mathbb{C}$ xuống $\mathbb{R}$. Các số $1$ và $i$ lập thành một cơ sở trên $\mathbb{R}$: mỗi $z$ được viết theo đúng một cách thành $a \cdot 1 + b \cdot i$ với $a$, $b$ thực. Vậy $\mathbb{C}$ trên $\mathbb{R}$ là mặt phẳng $\mathbb{R}^2$, và $z = 3 + 2i$ có các tọa độ $(3, 2)$, như ở @fig:fld-c-over-r (a).

Phép nhân với $w = 1 + i$ là $\mathbb{C}$-tuyến tính, nên nó là $\mathbb{R}$-tuyến tính. Nó gửi $1$ thành $1 + i$ và $i$ thành $i - 1$, nên trong cơ sở $1$, $i$ ma trận của nó là
$$ M = \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix} = \sqrt{2} \begin{bmatrix} \cos 45^\circ & -\sin 45^\circ \\ \sin 45^\circ & \cos 45^\circ \end{bmatrix} , $$
một phép quay $45^\circ$ nhân với $\sqrt{2}$. Tổng quát, phép nhân với $a + bi$ có ma trận $\begin{bmatrix} a & -b \\ b & a \end{bmatrix}$. Phép liên hợp phức $z \mapsto \bar z$ là $\mathbb{R}$-tuyến tính, với ma trận $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$, nhưng nó không $\mathbb{C}$-tuyến tính, vì $\overline{iz} = -i\bar z$. Các ánh xạ $\mathbb{R}$-tuyến tính của mặt phẳng mà là $\mathbb{C}$-tuyến tính chính là các phép nhân, mà ma trận có dạng ở trên.
:::

::: figure fig:fld-c-over-r {fig=a2-fld-c-over-r width=0.95}
Các số phức như một không gian trên $\mathbb{R}$. (a) Cơ sở $1$, $i$, và $z = 3 \cdot 1 + 2 \cdot i$ với các tọa độ $(3, 2)$. (b) Phép nhân với $1 + i$ là $\mathbb{R}$-tuyến tính. Nó biến hình vuông đơn vị, vẽ nét đứt, có các đỉnh $0$, $1$, $1 + i$, $i$, thành hình vuông có các đỉnh $0$, $1 + i$, $2i$, $-1 + i$: một phép quay $45^\circ$ và một phép giãn với hệ số $\sqrt{2}$.
:::

Điều tương tự đúng với $\mathbb{C}^n$. Nếu $e_1, \dots, e_n$ là một cơ sở trên $\mathbb{C}$ thì $e_1, ie_1, \dots, e_n, ie_n$ là một cơ sở trên $\mathbb{R}$, và $\mathbb{C}^n$ trên $\mathbb{R}$ là một bản sao của $\mathbb{R}^{2n}$. Một ma trận phức cỡ $n \times n$ trở thành một ma trận thực cỡ $2n \times 2n$ gồm các khối $2 \times 2$ có dạng ở trên. Chương 8 dùng điều này khi so sánh tích trong thực và tích trong phức.

## Công thức tháp

::: definition def:fld-extension-degree (Bậc của một mở rộng trường)
Cho $F$ là một trường con của $K$. **Bậc của mở rộng** là $[K : F] = \dim_F K$, số chiều của $K$ khi xem là một không gian trên $F$. Mở rộng là hữu hạn khi bậc của nó hữu hạn.
:::

::: lean def:fld-extension-degree
:::

Vậy $[\mathbb{C} : \mathbb{R}] = 2$, $[\mathbb{Q}(\sqrt{2}) : \mathbb{Q}] = 2$, và $[\mathbb{R} : \mathbb{Q}]$ là vô hạn theo @prop:fld-r-over-q. Định lý tiếp theo là lý do của chữ “tháp”.

::: theorem thm:fld-tower (Công thức tháp)
Cho $F$ là một trường con của $K$, và cho $V$ là một không gian trên $K$. Nếu $(a_i)_{i \in I}$ là một cơ sở của $K$ trên $F$ và $(v_j)_{j \in J}$ là một cơ sở của $V$ trên $K$ thì các tích $(a_iv_j)_{(i, j) \in I \times J}$ lập thành một cơ sở của $V$ trên $F$. Trong trường hợp hữu hạn chiều,
$$ \dim_F V = [K : F] \cdot \dim_K V . $$ {#eq:fld-tower}
:::

::: proof
Các tích là một hệ sinh. Mỗi $v$ bằng $\sum_j c_jv_j$ với $c_j$ thuộc $K$, và mỗi $c_j$ bằng $\sum_i d_{ij}a_i$ với $d_{ij}$ thuộc $F$, nên $v = \sum_{i, j} d_{ij}(a_iv_j)$, một tổ hợp với hệ số thuộc $F$ và có giá hữu hạn.

Các tích độc lập tuyến tính. Cho $\sum_{i, j} d_{ij}a_iv_j = 0$ với $d_{ij}$ thuộc $F$, có giá hữu hạn. Nhóm các số hạng theo $j$: $\sum_j \left(\sum_i d_{ij}a_i\right) v_j = 0$. Các tổng bên trong là các phần tử của $K$, và các $v_j$ độc lập tuyến tính trên $K$, nên $\sum_i d_{ij}a_i = 0$ với mỗi $j$. Các $a_i$ độc lập tuyến tính trên $F$, nên mỗi $d_{ij} = 0$. Phép đếm $|I \times J| = |I| \cdot |J|$ cho @eq:fld-tower.
:::

::: lean thm:fld-tower
:::

Lấy $V$ là một trường $L$ chứa $K$. Khi đó công thức tháp có dạng $[L : F] = [L : K] \cdot [K : F]$.

::: example ex:fld-tower-sqrt2-sqrt3 (Một tháp có bậc bốn)
Cho $K = \mathbb{Q}(\sqrt{2})$, và gọi $L$ là tập các số $u + v\sqrt{3}$ với $u$, $v$ thuộc $K$. Như trong @ex:fld-q-sqrt2, $L$ là một trường, miễn là $\sqrt{3}$ không thuộc $K$. Thật vậy, $(a + b\sqrt{2})^2 = 3$ với $a$, $b$ hữu tỉ cho $a^2 + 2b^2 = 3$ và $2ab = 0$. Nếu $b = 0$ thì $a^2 = 3$. Nếu $a = 0$ thì $2b^2 = 3$, và $(2b)^2 = 6$. Cả hai đều không thể xảy ra, vì $\sqrt{3}$ và $\sqrt{6}$ là số vô tỉ. Vậy $[L : K] = 2$, với cơ sở $1$, $\sqrt{3}$, và công thức tháp cho $[L : \mathbb{Q}] = 2 \cdot 2 = 4$, với cơ sở gồm các tích $1$, $\sqrt{2}$, $\sqrt{3}$, $\sqrt{6}$, như ở @fig:fld-tower.
:::

::: figure fig:fld-tower {fig=a2-fld-tower width=0.95}
Một tháp các trường. (a) $\mathbb{Q} \subset \mathbb{Q}(\sqrt{2}) \subset \mathbb{Q}(\sqrt{2}, \sqrt{3})$, với bậc 2 ở mỗi tầng và bậc $2 \cdot 2 = 4$ cho cả tháp. (b) Cơ sở của $\mathbb{Q}(\sqrt{2}, \sqrt{3})$ trên $\mathbb{Q}$: mỗi tích của một vectơ cơ sở $1$ hoặc $\sqrt{2}$ của tầng dưới với một vectơ cơ sở $1$ hoặc $\sqrt{3}$ của tầng trên.
:::

Công thức tháp cũng chỉ ra những gì không thể làm được. Một phép dựng hình bằng thước kẻ và compa tạo ra các số bằng căn bậc hai, nên mỗi số nó tạo ra nằm trong một tháp gồm các tầng có bậc 2, một trường có bậc trên $\mathbb{Q}$ là một lũy thừa của 2. Số $\sqrt[3]{2}$ nằm trong một trường có bậc 3 trên $\mathbb{Q}$, và 3 không chia hết một lũy thừa của 2. Đây là chứng minh cổ điển rằng không có phép dựng hình bằng thước kẻ và compa nào gấp đôi được khối lập phương. Các chi tiết thuộc về lý thuyết trường, trong A5 Lý thuyết Galois.

## Số phần tử của một trường hữu hạn

::: proposition prop:fld-finite-field-size (Số phần tử của một trường hữu hạn)
Một trường hữu hạn $F$ có $p^n$ phần tử, trong đó $p = \operatorname{char} F$ là một số nguyên tố và $n = [F : \mathbb{F}_p]$.
:::

::: proof
Nếu đặc số bằng 0 thì các bội $m \cdot 1$ với $m = 1, 2, 3, \dots$ đều khác nhau, và $F$ sẽ vô hạn. Vậy đặc số là một số nguyên tố $p$ theo @prop:fld-char-prime, và trường nguyên tố của $F$ là một bản sao của $\mathbb{F}_p$ (@def:fld-prime-field). Thu hẹp vô hướng của $F$ xuống bản sao đó của $\mathbb{F}_p$. Khi đó $F$ là một không gian trên $\mathbb{F}_p$. Nó hữu hạn, nên nó có một cơ sở hữu hạn $a_1, \dots, a_n$, và các phần tử của nó là các tổ hợp $c_1a_1 + \dots + c_na_n$ với $c_i$ thuộc $\mathbb{F}_p$, mỗi phần tử nhận được đúng một lần. Có $p^n$ tổ hợp như vậy.
:::

::: lean prop:fld-finite-field-size
:::

Vậy không có trường nào có 6 hay 10 phần tử. Có một trường có 4 phần tử, nhưng nó không phải là $\mathbb{Z}/4\mathbb{Z}$. @exr:fld-four-elements xây dựng nó như tập $\{0, 1, a, a + 1\}$ với $a^2 = a + 1$. Thật ra với mọi số nguyên tố $p$ và mọi $n \ge 1$ đều có một trường có $p^n$ phần tử, và nó là duy nhất nếu không kể đến đẳng cấu. Chứng minh cần đến đa thức; A4 Vành đưa ra chứng minh đó, và [@lidl1997, Chapter 2] cũng vậy. Trên một trường $\mathbb{F}_q$ như vậy, phép đếm của @prop:fld-count-subspaces vẫn đúng như đã phát biểu, vì chứng minh của nó chỉ dùng số phần tử $q$.

::: check chk:fld-change-of-field
1. Tìm một cơ sở của $\mathbb{C}^2$ trên $\mathbb{R}$, và các tọa độ của $(1 + i, 2)$ trong cơ sở đó.
2. Ma trận của $z \mapsto (2 - 3i)z$, xem như một ánh xạ của $\mathbb{R}^2$, là gì?
3. Một trường có 8 phần tử có thể chứa một trường con có 4 phần tử không? Hãy dùng công thức tháp.
:::

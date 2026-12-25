---
title: "Tính đi xuống"
source: content/A7-commutative-algebra/05-integral-extensions/05-intx-going-down.md
source_hash: "de1d7d81"
translator: agent
reviewed_by: ""
---

Tính đi lên xuất phát từ một iđêan nguyên tố $\mathfrak{q}$ và đi tới các iđêan nguyên tố lớn hơn, qua vành thương $B/\mathfrak{q}$. Tính đi xuống đi tới các iđêan nguyên tố nhỏ hơn, và không vành thương nào giúp được. Nó cũng cần thêm giả thiết: @exr:intx-going-down-fails đưa ra một mở rộng nguyên của các miền nguyên mà ở đó nó không đúng, vì vành cơ sở không đóng nguyên. Chứng minh dưới đây làm việc trên một vành cơ sở đóng nguyên. Nó dùng các phần tử liên hợp của một phần tử trên trường các thương, thông qua các đa thức tối tiểu của A5.

## Nguyên trên một iđêan

Bước đầu tiên làm sắc nét @thm:intx-integral-criteria. Một phần tử của $\mathfrak{p}B$ là nguyên, và phương trình của nó có thể chọn sao cho mọi hệ số bậc thấp nằm trong $\mathfrak{p}$.

::: lemma lem:intx-ideal-integral (Phần tử của một iđêan mở rộng)
Cho $A \subseteq B$ là một mở rộng nguyên, $I$ là một iđêan của $A$, và $y \in IB$. Khi đó
$$ y^n + a_1 y^{n-1} + \dots + a_n = 0 $$ {#eq:intx-ideal-equation}
với một $n \ge 1$ và các $a_1, \dots, a_n \in I$ nào đó.
:::

::: proof
Viết $y = c_1 b_1 + \dots + c_m b_m$ với $c_l \in I$ và $b_l \in B$. Theo phần 2 của @prop:intx-tower, $M = A[b_1, \dots, b_m]$ là một $A$-môđun hữu hạn, và $yM \subseteq IM$. Áp dụng @lem:intx-determinant-trick cho phép nhân với $y$, ta được $a_1, \dots, a_n \in I$ sao cho $(y^n + a_1 y^{n-1} + \dots + a_n) M = 0$. Vì $1 \in M$, đây chính là @eq:intx-ideal-equation.
:::

::: lean lem:intx-ideal-integral
:::

::: lemma lem:intx-minpoly-ideal (Đa thức tối tiểu trên một iđêan nguyên tố)
Cho $A$ là một miền đóng nguyên có trường các thương $K$, cho $\mathfrak{p}$ là một iđêan nguyên tố của $A$, và cho $L$ là một trường chứa $K$. Nếu $y \in L$ thỏa @eq:intx-ideal-equation với mọi $a_i \in \mathfrak{p}$, thì đa thức tối tiểu của nó trên $K$ là
$$ m_y = x^r + u_1 x^{r-1} + \dots + u_r \quad \text{với } u_1, \dots, u_r \in \mathfrak{p} . $$
:::

::: proof
Theo @lem:intx-minpoly, $m_y$ nằm trong $A[x]$. Cho $y_1, \dots, y_r$ là các nghiệm của nó trong một trường phân rã trên $L$, tức là các liên hợp của $y$ trên $K$. Vì $m_y$ chia hết đa thức của @eq:intx-ideal-equation, mỗi $y_j$ thỏa @eq:intx-ideal-equation. Theo phần 2 của @prop:intx-tower, $C = A[y_1, \dots, y_r]$ là một $A$-môđun hữu hạn. Mỗi $y_j^n = -(a_1 y_j^{n-1} + \dots + a_n)$ nằm trong $\mathfrak{p}C$, nên $y_j$ nằm trong căn của $\mathfrak{p}C$. Mỗi $u_i$, sai khác dấu, là một đa thức theo các $y_j$ có hệ số nguyên và không có hệ số tự do. Vậy $u_i$ cũng nằm trong căn đó, và $c = u_i^t \in \mathfrak{p}C$ với một $t$ nào đó. Theo @lem:intx-ideal-integral cho $A \subseteq C$, ta có $c^N = -(e_1 c^{N-1} + \dots + e_N)$ với $e_j \in \mathfrak{p}$. Vì $c \in A$, vế phải nằm trong $\mathfrak{p}$. Vậy $c^N \in \mathfrak{p}$, và $u_i \in \mathfrak{p}$ vì $\mathfrak{p}$ là nguyên tố.
:::

::: lean lem:intx-minpoly-ideal
:::

## Định lý

::: theorem thm:intx-going-down (Tính đi xuống)
Cho $A \subseteq B$ là một mở rộng nguyên của các miền nguyên với $A$ đóng nguyên. Cho $\mathfrak{p}' \subseteq \mathfrak{p}$ là các iđêan nguyên tố của $A$ và $\mathfrak{q}$ là một iđêan nguyên tố của $B$ nằm trên $\mathfrak{p}$. Khi đó có một iđêan nguyên tố $\mathfrak{q}' \subseteq \mathfrak{q}$ của $B$ nằm trên $\mathfrak{p}'$.
:::

::: proof
Cho $K$ và $L$ là trường các thương của $A$ và của $B$, nên $K \subseteq L$. Tập
$$ U = \{ as : a \in A \setminus \mathfrak{p}', \ s \in B \setminus \mathfrak{q} \} $$
là một tập nhân của $B$ không chứa $0$.

Trước hết ta chỉ ra rằng $\mathfrak{p}'B \cap U$ là rỗng. Giả sử $y = as \in \mathfrak{p}'B$ với $a \notin \mathfrak{p}'$ và $s \notin \mathfrak{q}$. Theo @lem:intx-ideal-integral và @lem:intx-minpoly-ideal, $m_y = x^r + u_1 x^{r-1} + \dots + u_r$ với mọi $u_i \in \mathfrak{p}'$. Ta có $s = y/a$ với $a \in K$ khác không, nên
$$ m_s(x) = a^{-r} m_y(ax) = x^r + v_1 x^{r-1} + \dots + v_r , \qquad v_i = u_i/a^i . $$
Đa thức monic này bất khả quy trên $K$, vì $m_y$ bất khả quy, nên nó là đa thức tối tiểu của $s$. Phần tử $s \in B$ nguyên trên $A$, nên $v_i \in A$ theo @lem:intx-minpoly. Khi đó $a^i v_i = u_i \in \mathfrak{p}'$ và $a \notin \mathfrak{p}'$ cho $v_i \in \mathfrak{p}'$. Vậy $s^r = -(v_1 s^{r-1} + \dots + v_r)$ nằm trong $\mathfrak{p}'B \subseteq \mathfrak{p}B \subseteq \mathfrak{q}$, và $s \in \mathfrak{q}$, mâu thuẫn.

Vậy $U^{-1}(\mathfrak{p}'B)$ là một iđêan thực sự của $U^{-1}B$, và nó nằm trong một iđêan tối đại $\mathfrak{n}$. Theo @thm:lclz-prime-correspondence, nghịch ảnh $\mathfrak{q}'$ của $\mathfrak{n}$ trong $B$ là một iđêan nguyên tố chứa $\mathfrak{p}'B$ và không giao với $U$. Vì $\mathfrak{q}'$ không giao với $B \setminus \mathfrak{q}$, ta được $\mathfrak{q}' \subseteq \mathfrak{q}$. Vì nó không giao với $A \setminus \mathfrak{p}'$, ta được $\mathfrak{q}' \cap A \subseteq \mathfrak{p}'$. Ngoài ra $\mathfrak{p}' \subseteq \mathfrak{p}'B \cap A \subseteq \mathfrak{q}' \cap A$. Vậy $\mathfrak{q}' \cap A = \mathfrak{p}'$.
:::

::: lean thm:intx-going-down
:::

Cũng như tính đi lên, định lý này nâng cả một xích, lần này từ trên xuống (@fig:intx-going-down). Trong $\mathbb{Z}[x] \subseteq \mathbb{Z}[i][x]$, vành cơ sở $\mathbb{Z}[x]$ là một miền phân tích duy nhất, nên nó đóng nguyên theo @prop:intx-ufd-normal. Xuất phát từ $(x, 2 + i)$ nằm trên $(x, 5)$, và đi xuống dọc theo $(5) \subset (x, 5)$. Cả $(2 + i)$ và $(2 - i)$ đều nằm trên $(5)$, vì $\mathbb{Z}[i][x]/(2 \pm i) \cong \mathbb{F}_5[x]$. Chỉ có $(2 + i)$ nằm trong $(x, 2 + i)$, vì $2 - i$ không phải là bội của $2 + i$ trong $\mathbb{Z}[i]$. Vậy định lý phải chọn giữa các iđêan nguyên tố nằm trên $\mathfrak{p}'$, và chứng minh làm điều đó nhờ tập $U$.

::: figure fig:intx-going-down {fig=a7-intx-going-down width=0.8}
Tính đi xuống trong $\mathbb{Z}[x] \subseteq \mathbb{Z}[i][x]$. Xích $(0) \subset (5) \subset (x, 5)$ được nâng từ iđêan nguyên tố trên cùng $(x, 2 + i)$ đi xuống. Iđêan nguyên tố $(2 - i)$ cũng nằm trên $(5)$, nhưng nó không nằm trong $(x, 2 + i)$, nên nó bị gạch bỏ.
:::

## Khi tính đi xuống không đúng

Nếu vành cơ sở không đóng nguyên, một iđêan nguyên tố của $B$ có thể nằm trên $\mathfrak{p}$ mà không có iđêan nguyên tố nào bên dưới nó nằm trên $\mathfrak{p}'$. Ví dụ quen thuộc dán hai đường thẳng của mặt phẳng lại với nhau. Cho $B = k[x, y]$ và cho $A$ là vành gồm các $f \in B$ với $f(0, y) = f(1, y)$. Khi đó $x$ là nghiệm của $T^2 - T - (x^2 - x)$ với $x^2 - x \in A$, nên $B = A[x]$ nguyên trên $A$. Phổ của nó là mặt phẳng với đường thẳng $x = 0$ được dán vào đường thẳng $x = 1$ (@fig:intx-counterexample). Gốc tọa độ và điểm $(1, 0)$ trở thành một điểm của $\operatorname{Spec} A$. Đường thẳng $x + y = 1$ đi qua $(1, 0)$ nhưng không đi qua gốc tọa độ. Trên điểm đã dán, nó chỉ có một nhánh tại $(1, 0)$. Vậy đi xuống từ $(x - 1, y)$ tới iđêan nguyên tố của đường thẳng này thì được, còn từ $(x, y)$ thì không. @exr:intx-going-down-fails chứng minh điều này.

::: figure fig:intx-counterexample {fig=a7-intx-counterexample width=0.7}
Tính đi xuống không đúng cho $A \subseteq k[x, y]$, trong đó $A$ dán đường thẳng $x = 0$ vào đường thẳng $x = 1$. Gốc tọa độ $\mathfrak{q} = (x, y)$ và điểm $(1, 0)$ nằm trên cùng một iđêan nguyên tố của $A$. Đường thẳng $x + y = 1$ cho một iđêan nguyên tố nhỏ hơn của $A$. Iđêan nguyên tố duy nhất của $k[x, y]$ nằm trên nó là $(x + y - 1)$, mà đường thẳng của nó đi qua $(1, 0)$ và không đi qua gốc tọa độ.
:::

Vành cơ sở $A$ không đóng nguyên: phần tử $x = (x^3 - x^2)/(x^2 - x)$ nằm trong trường các thương của nó và nguyên, nhưng $x \notin A$.

Vành $B$ cũng phải là miền nguyên. Cho $A = k[x]$ và $B = k[x, y]/(xy, y^2 - y) \cong k[x] \times k$. Iđêan nguyên tố $(x, y - 1)$ nằm trên $(x)$ và không chứa iđêan nguyên tố nào khác, nên không có iđêan nguyên tố nào nằm trên $(0)$ ở bên dưới nó.

@fig:intx-map tập hợp các kết quả của mục này và ba mục trước nó. Đại số hữu hạn thì nguyên, và mở rộng nguyên có tính nằm trên, tính đi lên và tính không so sánh được. Tính đi xuống cần nhiều hơn.

::: figure fig:intx-map {fig=a7-intx-map width=0.9}
Các kết quả của chương cho đến đây. Một đại số hữu hạn thì nguyên, và một đại số nguyên hữu hạn sinh thì hữu hạn. Mở rộng nguyên có tính nằm trên, tính đi lên và tính không so sánh được, nên chúng bảo toàn số chiều. Tính đi xuống còn cần một vành cơ sở đóng nguyên và một miền nguyên ở trên.
:::

::: check chk:intx-going-down
1. Tìm các iđêan nguyên tố của $\mathbb{Z}[i][x]$ nằm trên $(5)$ và nằm trong $(x - 2, 2 - i)$.
2. Trong chứng minh, vì sao $U$ không chứa $0$?
3. Mở rộng $\mathbb{Z} \subseteq \mathbb{Z}[\sqrt{-3}]$ có thuộc phạm vi của @thm:intx-going-down không? Hãy kiểm tra trực tiếp tính đi xuống cho nó.
:::

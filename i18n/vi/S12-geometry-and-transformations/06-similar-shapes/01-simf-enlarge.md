---
title: Phép vị tự từ một điểm
source: content/S12-geometry-and-transformations/06-similar-shapes/01-simf-enlarge.md
source_hash: "c6aa341c"
translator: agent
reviewed_by: ""
---

Một máy chiếu đưa một hình nhỏ lên một màn ảnh lớn. Ánh sáng đi ra từ bóng đèn theo các đường thẳng, và mỗi điểm của hình rơi xuống màn ảnh dọc theo đường thẳng của nó. Những điểm xa bóng đèn gấp đôi thì cách nhau xa gấp đôi. Đây là phép biến đổi của mục này.

## Tâm và hệ số phóng

::: definition def:simf-enlargement (Phép vị tự)
Cho $O$ là một điểm và $k$ là một số dương. **Phép vị tự** tâm $O$ với hệ số phóng $k$ đưa mỗi điểm $P$ tới điểm $P'$ trên tia $OP$ với
$$
OP' = k \times OP.
$$
Điểm $O$ là **tâm vị tự**. Nó đi tới chính nó.
:::

Phần đầu của cuốn sách này gọi phép vị tự là phép kéo giãn từ một điểm. @fig:simf-enlarge-def cho thấy phép vị tự với hệ số phóng 2. Tia từ $O$ qua $A$ đi tiếp đến $A'$, và $A'$ cách $O$ xa gấp đôi $A$. Tương tự, $OB' = 2 \times OB$ và $OC' = 2 \times OC$.

::: figure fig:simf-enlarge-def {fig=s12-simf-enlarge-def width=0.85}
Phép vị tự tâm $O$ với hệ số phóng 2. Mỗi đỉnh của tam giác $ABC$ đi dọc theo tia của nó từ $O$ đến khoảng cách gấp đôi khoảng cách của nó tới $O$. Ảnh $A'B'C'$ có cùng hình dạng, và các cạnh của nó dài gấp đôi.
:::

[[scale-factor|Hệ số phóng]] của S9 nhân mọi độ dài của một hình để cho độ dài trên bản sao (@def:scl-factor). Một phép vị tự cho một bản sao loại này, và nó cũng cố định vị trí của bản sao. Khi $k$ lớn hơn 1, ảnh lớn hơn hình. Khi $k$ nhỏ hơn 1, ảnh nhỏ hơn, và nó nằm giữa $O$ và hình. S9 gọi một bản sao như vậy là một bản thu nhỏ. Trong cuốn sách này, ta cũng gọi phép biến đổi này là phép vị tự, để một tên gọi dùng được cho mọi hệ số phóng. Khi $k = 1$, mọi điểm giữ nguyên chỗ.

Một phép vị tự không phải là một [[rigid-motion|phép dời hình]] khi $k$ khác 1, vì nó thay đổi độ dài. Nhưng nó không thay đổi hình dạng. Sự kiện tiếp theo nói nó giữ nguyên những gì. Ta dùng nó từ bây giờ, và ta chứng minh nó trong @sec:simf-parallel-cut.

::: proposition prop:simf-basic (Sự kiện cơ bản của phép vị tự)
Cho một phép vị tự với hệ số phóng $k$ đưa các điểm $A$ và $B$ tới $A'$ và $B'$. Khi đó nó đưa đoạn thẳng $AB$ chồng khít lên đoạn thẳng $A'B'$. Đoạn thẳng này song song với $AB$, hoặc nằm trên cùng một đường thẳng, và
$$
A'B' = k \times AB.
$$
Một phép vị tự giữ nguyên độ lớn của mọi góc.
:::

Trong @fig:simf-enlarge-def bạn có thể kiểm tra điều này bằng thước kẻ và thước đo góc. Mỗi cạnh của $A'B'C'$ song song với cạnh tương ứng của $ABC$ và dài gấp đôi, và các góc như nhau.

## Phép vị tự trên lưới tọa độ

Trên lưới tọa độ, một phép vị tự từ gốc tọa độ có một quy tắc ngắn gọn.

::: proposition prop:simf-origin (Phép vị tự từ gốc tọa độ)
Phép vị tự tâm $(0, 0)$ với hệ số phóng $k$ đưa mỗi điểm $(x, y)$ tới điểm $(kx, ky)$.
:::

Ta chứng minh quy tắc này ở cuối @sec:simf-parallel-cut. Ở đây ta dùng nó. @fig:simf-grid cho thấy hai ví dụ.

::: figure fig:simf-grid {fig=s12-simf-grid width=0.85}
Các phép vị tự từ gốc tọa độ. (a) Hệ số phóng 2 đưa tam giác có các đỉnh $(1, 1)$, $(3, 1)$ và $(1, 2)$ tới tam giác có các đỉnh $(2, 2)$, $(6, 2)$ và $(2, 4)$. (b) Hệ số phóng $\tfrac{1}{2}$ đưa hình chữ nhật có các đỉnh $(2, 2)$ và $(6, 4)$ tới hình chữ nhật có các đỉnh $(1, 1)$ và $(3, 2)$.
:::

::: example ex:simf-grid (Vị tự trên lưới tọa độ)
Hãy vị tự tam giác có các đỉnh $(1, 1)$, $(3, 1)$ và $(1, 2)$ từ gốc tọa độ với hệ số phóng 2. Sau đó hãy vị tự hình chữ nhật có các đỉnh $(2, 2)$, $(6, 2)$, $(6, 4)$ và $(2, 4)$ với hệ số phóng $\tfrac{1}{2}$.

Bước 1. Nhân mỗi tọa độ với 2. Tam giác đi tới $(2, 2)$, $(6, 2)$ và $(2, 4)$.

Bước 2. Kiểm tra các cạnh. Cạnh đáy trước dài 2, bây giờ dài 4. Cạnh đứng trước dài 1, bây giờ dài 2. Cả hai đều gấp đôi.

Bước 3. Nhân mỗi tọa độ của hình chữ nhật với $\tfrac{1}{2}$. Các đỉnh đi tới $(1, 1)$, $(3, 1)$, $(3, 2)$ và $(1, 2)$. Hình chữ nhật trước có kích thước 4 nhân 2, bây giờ là 2 nhân 1.
:::

Với một tâm $O = (a, b)$ không phải là gốc tọa độ, hãy dùng một phép trượt. Phép trượt theo $(-a, -b)$ đưa $O$ tới gốc tọa độ, và nó giữ nguyên độ dài và các tia. Vậy hãy vị tự từ gốc tọa độ, rồi trượt trở lại theo $(a, b)$.

::: proposition prop:simf-any-centre (Phép vị tự từ một tâm bất kỳ)
Phép vị tự tâm $(a, b)$ với hệ số phóng $k$ đưa điểm $(x, y)$ tới
$$
\bigl(a + k(x - a),\; b + k(y - b)\bigr).
$$
:::

::: proof
Phép trượt theo $(-a, -b)$ đưa $(x, y)$ tới $(x - a, y - b)$. Phép vị tự từ gốc tọa độ đưa điểm này tới $\bigl(k(x - a), k(y - b)\bigr)$, theo @prop:simf-origin. Phép trượt theo $(a, b)$ đưa nó tới điểm trong phát biểu. Hai phép trượt giữ nguyên mọi khoảng cách và đưa tia thành tia, nên ba bước gộp lại là phép vị tự từ $(a, b)$.
:::

## Tìm tâm vị tự

Đôi khi bạn thấy một hình và ảnh của nó, và bạn muốn tìm tâm và hệ số phóng. Mỗi điểm và ảnh của nó nằm trên một tia từ tâm. Vậy đường thẳng qua $A$ và $A'$ đi qua $O$, và các đường thẳng qua $B$ và $B'$ và qua $C$ và $C'$ cũng vậy. @fig:simf-find-centre cho thấy ba đường thẳng này.

::: figure fig:simf-find-centre {fig=s12-simf-find-centre width=0.85}
Một tam giác $ABC$ và ảnh $A'B'C'$ của nó. Các đường thẳng qua các đỉnh tương ứng gặp nhau tại một điểm. Điểm đó là tâm $O$ của phép vị tự. Ở đây hệ số phóng là 2.5.
:::

Để tìm tâm, hãy vẽ hai trong các đường thẳng này. Chúng gặp nhau tại $O$. Đường thẳng thứ ba dùng để kiểm tra: nó cũng phải đi qua $O$. Để tìm hệ số phóng, hãy chia một cạnh của ảnh cho cạnh tương ứng của hình. Theo @prop:simf-basic, phép chia này cho $k$ với mọi cạnh. Trong @fig:simf-find-centre, $A'B' \div AB = 2.5$.

## Hai tâm, một hệ số phóng

Điều gì thay đổi khi ta giữ nguyên hệ số phóng và dời tâm đi? @fig:simf-two-centres cho thấy câu trả lời: ảnh dời đi, và không có gì khác thay đổi.

::: figure fig:simf-two-centres {fig=s12-simf-two-centres width=0.85}
Hai phép vị tự với hệ số phóng 2. Phép vị tự từ $O$ đưa tam giác $PQR$ tới $P'Q'R'$. Phép vị tự từ đỉnh $P$ đưa nó tới $PQ_1R_1$. Phép trượt dọc theo mũi tên từ $P$ đến $P'$ đưa $PQ_1R_1$ chồng khít lên $P'Q'R'$.
:::

::: proposition prop:simf-two-centres (Hai tâm khác nhau một phép trượt)
Cho $O$ và $P$ là hai điểm và $k$ là một số dương. Với mỗi điểm $X$, gọi $X'$ là ảnh của nó qua phép vị tự từ $O$, và $X_1$ là ảnh của nó qua phép vị tự từ $P$, cả hai với hệ số phóng $k$. Khi đó phép trượt đưa $P$ tới $P'$ đưa mỗi $X_1$ tới $X'$.
:::

::: proof
Đặt $O = (a, b)$, $P = (c, d)$ và $X = (x, y)$. Theo @prop:simf-any-centre, tọa độ thứ nhất của $X'$ là $a + k(x - a)$, và tọa độ thứ nhất của $X_1$ là $c + k(x - c)$. Lấy tọa độ thứ nhất trừ tọa độ thứ hai, ta được
$$
a - ka - c + kc = (1 - k)(a - c).
$$
Tương tự, các tọa độ thứ hai khác nhau $(1 - k)(b - d)$. Các hiệu này không phụ thuộc vào $X$. Vậy cùng một phép trượt đưa mọi $X_1$ tới $X'$. Với $X = P$ ta được $P_1 = P$, nên phép trượt này đưa $P$ tới $P'$.
:::

Sự kiện này cho phép ta chọn tâm thuận tiện cho mình. Một phép vị tự từ một điểm bất kỳ là một phép vị tự từ một đỉnh của hình, theo sau là một phép trượt. Các chứng minh trong @sec:simf-parallel-cut và @sec:simf-two-angles dùng cách chọn này.

::: check chk:simf-enlarge
1. Phép vị tự từ gốc tọa độ với hệ số phóng 3 đưa $(2, -1)$ tới điểm nào?
2. Trong một phép vị tự tâm $O$ với hệ số phóng 1.5, $OA = 4$ cm. $A'$ cách $O$ bao xa, và nó nằm ở đâu?
3. Một đoạn thẳng dài 6 cm đi tới một đoạn thẳng dài 2 cm qua một phép vị tự. Hệ số phóng là bao nhiêu?
:::

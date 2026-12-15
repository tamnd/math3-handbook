---
title: Ba trục tọa độ
source: content/S23-vectors-and-complex-numbers/05-space/01-three-axes.md
source_hash: "19734756"
translator: agent
reviewed_by: ""
---

Hãy nhìn vào một góc phòng, nơi hai bức tường gặp sàn nhà. Từ góc đó có ba cạnh đi ra: hai cạnh nằm trên sàn và một cạnh hướng lên trên. Từ góc đó, ta đến được mỗi điểm của căn phòng bằng ba dịch chuyển dọc theo ba cạnh này: một số mét dọc theo cạnh thứ nhất, một số mét dọc theo cạnh thứ hai, và một số mét lên trên. Vậy ba số xác định một điểm trong không gian, giống như hai số xác định một điểm trong mặt phẳng.

## Điểm và hình hộp

Chọn một điểm $O$ làm gốc tọa độ, và ba đường thẳng đi qua $O$ đôi một vuông góc với nhau. Đó là trục $x$, trục $y$ và trục $z$. Trên mỗi trục, ta chọn một đơn vị độ dài và một hướng dương. Gọi $\mathbf{e}_1$, $\mathbf{e}_2$ và $\mathbf{e}_3$ là các vectơ có độ dài 1 theo hướng dương của ba trục. Nhiều sách viết chúng là $\mathbf{i}$, $\mathbf{j}$ và $\mathbf{k}$; ta giữ chữ $i$ cho các số phức của Chương 6.

Ba trục có thể sắp xếp theo hai cách, cách này là ảnh của cách kia qua một phép đối xứng gương (@fig:space-axes).

::: definition def:right-handed-system (Hệ tọa độ thuận)
Ba trục tạo thành một **hệ tọa độ thuận** khi điều sau đây đúng. Nhìn từ đầu mút của $\mathbf{e}_3$, phép quay một phần tư vòng biến $\mathbf{e}_1$ thành $\mathbf{e}_2$ là ngược chiều kim đồng hồ.
:::

::: lean def:right-handed-system
:::

Có một quy tắc bàn tay. Hãy khum các ngón tay của bàn tay phải từ $\mathbf{e}_1$ về phía $\mathbf{e}_2$. Trong một hệ tọa độ thuận, khi đó ngón cái chỉ theo $\mathbf{e}_3$. Trong cuốn sách này, ta luôn dùng hệ tọa độ thuận, với trục $z$ hướng lên trên và trục $x$ hướng về phía người đọc, như trong @fig:space-axes (a).

::: figure fig:space-axes {fig=s23-space-axes width=0.75}
(a) Một hệ tọa độ thuận: nhìn từ trên xuống, phép quay từ $\mathbf{e}_1$ đến $\mathbf{e}_2$ là ngược chiều kim đồng hồ. (b) Một hệ tọa độ nghịch: hai tên $x$ và $y$ đổi chỗ cho nhau, và phép quay là cùng chiều kim đồng hồ.
:::

Điểm $P$ có tọa độ $(x, y, z)$ khi ta đến được nó từ $O$ bằng cách đi $x$ đơn vị theo $\mathbf{e}_1$, rồi $y$ đơn vị theo $\mathbf{e}_2$, rồi $z$ đơn vị theo $\mathbf{e}_3$. Vậy vectơ vị trí của nó là
$$ \mathbf{p} = \overrightarrow{OP} = x\mathbf{e}_1 + y\mathbf{e}_2 + z\mathbf{e}_3 = \begin{bmatrix} x \\ y \\ z \end{bmatrix}. $$ {#eq:space-components}
Ba số này là các [[component|thành phần]] của $\mathbf{p}$. Trong bài viết, ta viết $(x, y, z)$, như trong mặt phẳng.

::: example ex:space-point-box
Để đến $P = (3, 4, 2)$, ta đi 3 đơn vị dọc theo trục $x$, rồi 4 đơn vị song song với trục $y$, rồi 2 đơn vị lên trên (@fig:space-box). Ba dịch chuyển là $3\mathbf{e}_1$, $4\mathbf{e}_2$ và $2\mathbf{e}_3$, và tổng của chúng là $\mathbf{p}$. [Hình hộp]{.idx sub="qua một điểm"} có hai đỉnh đối diện $O$ và $P$ và có các cạnh song song với các trục có ba kích thước 3, 4 và 2. Hình vẽ hình hộp này cho thấy $P$ nằm ở đâu, điều mà một dấu chấm đơn lẻ trên trang giấy phẳng không làm được.
:::

::: figure fig:space-box {fig=s23-space-box width=0.95}
Điểm $P = (3, 4, 2)$, đến được sau ba bước. (a) Đi 3 đơn vị dọc theo trục $x$. (b) Rồi đi 4 đơn vị song song với trục $y$. (c) Rồi đi 2 đơn vị lên trên; hình hộp có hai đỉnh đối diện $O$ và $P$ cho thấy cả ba số.
:::

Các điểm có $z = 0$ tạo thành sàn nhà của @fig:space-box, tức là mặt phẳng $xy$. Tương tự, các điểm có $x = 0$ tạo thành mặt phẳng $yz$, và các điểm có $y = 0$ tạo thành mặt phẳng $xz$. Một điểm có một tọa độ âm nằm ở phía bên kia của một trong các mặt phẳng này.

Phép cộng và phép nhân với một số được tính theo từng thành phần, như trong mặt phẳng: $(1, 2, 3) + (4, 0, -1) = (5, 2, 2)$ và $3(1, 2, 3) = (3, 6, 9)$. Các chứng minh của Chương 2 vẫn đúng khi thêm một dòng thứ ba. Vectơ từ $A$ đến $B$ vẫn là $\overrightarrow{AB} = \mathbf{b} - \mathbf{a}$.

## Độ dài trong không gian

::: theorem thm:space-length (Độ dài trong không gian)
Vectơ $\mathbf{v} = (x, y, z)$ có độ dài
$$ \lVert \mathbf{v} \rVert = \sqrt{x^2 + y^2 + z^2}. $$ {#eq:space-length}
Do đó khoảng cách giữa hai điểm $A = (a_1, a_2, a_3)$ và $B = (b_1, b_2, b_3)$ là $\sqrt{(b_1 - a_1)^2 + (b_2 - a_2)^2 + (b_3 - a_3)^2}$.
:::

::: proof
Hướng chứng minh: ta dùng định lý Pythagoras hai lần, một lần trên sàn nhà và một lần trong một bức tường dựng đứng (@fig:space-diagonal).

Cho $P = (x, y, z)$, sao cho $\overrightarrow{OP} = \mathbf{v}$, và gọi $Q = (x, y, 0)$ là điểm trên sàn nằm ngay dưới hoặc ngay trên $P$. Trong mặt phẳng $xy$, công thức độ dài của Chương 2 cho $OQ^2 = x^2 + y^2$. Đoạn thẳng $QP$ song song với trục $z$ và có độ dài $|z|$. Nó vuông góc với sàn nhà, nên nó vuông góc với $OQ$, và tam giác $OQP$ vuông tại $Q$. Theo định lý Pythagoras, $OP^2 = OQ^2 + QP^2 = x^2 + y^2 + z^2$. Để có khoảng cách, ta áp dụng kết quả này cho $\overrightarrow{AB} = \mathbf{b} - \mathbf{a}$.
:::

::: lean thm:space-length
:::

Khung ở trên trình bày định lý đúng như trợ lý chứng minh Lean phát biểu nó, trong thư viện Lean của cuốn sách. Bạn không cần khung này để đọc tiếp.

::: figure fig:space-diagonal {fig=s23-space-diagonal width=0.85}
Hai lần dùng định lý Pythagoras cho $P = (3, 4, 2)$. (a) Trên sàn, $OQ = \sqrt{3^2 + 4^2} = 5$. (b) Tam giác $OQP$ dựng đứng, vuông tại $Q$, nên $OP = \sqrt{5^2 + 2^2} = \sqrt{29}$.
:::

::: example ex:space-string
Đặt gốc tọa độ tại một góc của căn phòng trong @fig:space-opening, với trục $x$ dọc theo chiều sâu 3 m, trục $y$ dọc theo chiều rộng 6 m, và trục $z$ hướng lên trên theo chiều cao 2 m. Sợi dây đi từ $P = (3, 0, 0)$ đến $Q = (0, 6, 2)$. Khi đó $\overrightarrow{PQ} = (-3, 6, 2)$, và theo @thm:space-length, sợi dây dài $\sqrt{9 + 36 + 4} = \sqrt{49} = 7$ m.
:::

::: pitfall pit:space-left-handed (Đừng đổi chỗ hai trục)
Nếu bạn vẽ trục $x$ và trục $y$ đổi chỗ cho nhau, bạn sẽ được một hệ tọa độ nghịch, như trong @fig:space-axes (b). Độ dài và tích vô hướng cho cùng kết quả trong cả hai hệ. Nhưng [[cross-product>|tích có hướng]] của A1 Đại số tuyến tính chỉ tuân theo quy tắc bàn tay phải trong một hệ tọa độ thuận. Hãy kiểm tra hình vẽ của bạn bằng bàn tay phải trước khi tính.
:::

::: check chk:three-axes
1. Mô tả hình hộp có hai đỉnh đối diện $O$ và $(2, 5, 1)$. Đỉnh nào của nó nằm trên trục $y$?
2. Tìm độ dài của $(2, -3, 6)$ và khoảng cách giữa $(1, 0, 2)$ và $(3, 4, 6)$.
3. Hệ có trục $x$ hướng lên trên, trục $y$ hướng về phía người đọc và trục $z$ hướng sang phải có phải là hệ tọa độ thuận không?
:::

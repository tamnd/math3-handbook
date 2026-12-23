---
title: Nhận dạng một hoa văn
source: content/G2-classical-geometry/04-wallpaper-groups/06-wpg-recognize.md
source_hash: "d1314bcd"
translator: agent
reviewed_by: ""
---

Cho một hoa văn trên tường, nhóm của nó là nhóm nào trong mười bảy nhóm? Chứng minh của @thm:wpg-seventeen cho một bộ câu hỏi mà ta có thể trả lời bằng cách nhìn: cấp lớn nhất của một phép quay, có gương hay không, và các trục trượt cùng các tâm quay nằm ở đâu. Ta sắp xếp chúng thành một sơ đồ trong @fig:wpg-flowchart, rồi ta gặp một tên thứ hai cho mỗi nhóm, tên này còn cho biết cách cắt hoa văn thành các mảnh.

::: figure fig:wpg-flowchart {fig=g2-wpg-flowchart width=1}
Một sơ đồ gọi tên nhóm của một hoa văn hình nền. Bắt đầu với cấp lớn nhất $n$ của một phép quay, và trả lời nhiều nhất ba câu hỏi. Mỗi lá cho tên quốc tế và ký hiệu orbifold.
:::

Như trong chứng minh của @thm:wpg-seventeen, mỗi câu hỏi của @fig:wpg-flowchart có cùng câu trả lời với các nhóm tương đương afin, và các lá là mười bảy hàng. Vậy sơ đồ là đúng. Để dùng nó, hãy tìm các tâm quay trước. Một tâm của một phép quay cấp $n$ là một điểm mà tại đó $n$ bản sao của một họa tiết gặp nhau, xoay quanh điểm đó. Một gương là một đường thẳng mà dọc theo nó hoa văn trông giống nhau ở hai bên, nhưng bị lật. Một trục trượt là một đường thẳng mà hoa văn chỉ trông giống nhau sau một phép trượt.

::: example ex:wpg-chessboard-chart (Bàn cờ)
Lấy các viên gạch của @ex:wpg-chessboard. Bàn cờ có các phép quay một phần tư vòng quanh tâm của các hình vuông, và chỉ có các phép quay nửa vòng quanh các góc, vì một phép quay một phần tư vòng quanh một góc đổi các màu cho nhau. Vậy $n = 4$. Các đường thẳng qua tâm của các hình vuông, song song với các cạnh hoặc với các đường chéo, là gương. Các đường thẳng chứa các cạnh thì không, vì phép phản xạ qua chúng đổi các màu cho nhau. Mỗi tâm của một phép quay một phần tư vòng nằm trên một gương, và sơ đồ cho p4m. Hãy so sánh với @fig:wpg-opening: ở đó các tâm của các phép quay một phần tư vòng không nằm trên gương nào, và sơ đồ cho p4g.
:::

Tiếp theo ta cắt một hoa văn thành các mảnh nhỏ nhất của nó.

::: definition def:wpg-fundamental-domain (Miền cơ bản) {lean="none: Mathlib có miền cơ bản theo một độ đo, nhưng không có miền được bao bởi hữu hạn cung"}
Một **miền cơ bản** của một nhóm hình nền $G$ là một tập đóng $D$, được bao bởi hữu hạn cung, sao cho các tập $g(D)$ với $g \in G$ phủ mặt phẳng. Ngoài ra phần trong của $g(D)$ và của $g'(D)$ rời nhau khi $g \ne g'$.
:::

Một ô là một miền cơ bản của một nhóm chỉ gồm các phép tịnh tiến, tức nhóm p1. Với bàn cờ, một miền cơ bản là tam giác có các đỉnh $(1/2, 1/2)$, $(3/2, 1/2)$ và $(1, 1)$, tức tâm của hai hình vuông kề nhau và một góc chung của chúng. Các cạnh của nó nằm trên ba gương. @fig:wpg-domains cho thấy thêm bốn ví dụ.

::: figure fig:wpg-domains {fig=g2-wpg-domains width=1}
Các miền cơ bản của p1, p2, p4m và p6m, được tô bóng. Diện tích của chúng là diện tích của một ô chia cho $1$, $2$, $8$ và $12$.
:::

::: proposition prop:wpg-domain-area (Diện tích của một miền cơ bản) {lean="none: phát biểu dùng miền cơ bản được bao bởi hữu hạn cung, mà thư viện này chưa định nghĩa"}
Cho $D$ là một miền cơ bản của một nhóm hình nền $G$. Khi đó diện tích của $D$ bằng diện tích của $\Lambda$ chia cho $\lvert G_0 \rvert$.
:::

::: proof
Đặt $k = \lvert G_0 \rvert$, và cho $g_1, \ldots, g_k$ là các phần tử của $G$, mỗi phần tử ứng với một ma trận của $G_0$. Mỗi phần tử của $G$ bằng $\tau g_i$ với đúng một $i$ và một $\tau \in T$. Vậy hợp $D'$ của các tập $g_i(D)$ có diện tích bằng $k$ lần diện tích của $D$, và các ảnh của $D'$ qua $T$ phủ mặt phẳng với các phần trong rời nhau. Cắt $D'$ dọc theo các đường của lưới ô của $\Lambda$, và dời mỗi mảnh vào ô $Q$ tại $O$ bằng một vectơ của $\Lambda$. Các mảnh đã dời phủ $Q$, vì các ảnh của $D'$ phủ mặt phẳng, và chúng không chồng lên nhau, vì các ảnh có phần trong rời nhau. Vậy diện tích của $D'$ bằng diện tích của $Q$.
:::

Một miền cơ bản không nhất thiết là một đa giác. @fig:wpg-tiling bắt đầu từ hình thoi là một miền cơ bản của p3, uốn cong một cạnh, và uốn cong theo cùng cách cạnh mà phép quay quanh $O$ biến thành cạnh đó. Nó làm tương tự với hai cạnh còn lại. Kết quả lại là một miền cơ bản, và các bản sao của nó lát kín mặt phẳng. Đây là phương pháp của các hình lát của Escher.

::: figure fig:wpg-tiling {fig=g2-wpg-tiling width=0.95}
Một viên gạch cho p3. (a) Hình thoi $OC_1C_2C_1'$ là một miền cơ bản. Cạnh $OC_1$ được uốn thành đường cong $f$, và phép quay một góc $120^\circ$ quanh $O$ chép $f$ lên cạnh $OC_1'$. Cạnh $C_2C_1'$ được uốn thành $g$, và phép quay quanh $C_2$ chép $g$ lên $C_2C_1$. (b) Các bản sao của viên gạch lấp đầy mặt phẳng. Mỗi màu ứng với một ma trận của nhóm điểm.
:::

Một miền cơ bản với các cạnh được dán lại theo nhóm là một mặt có một số điểm đặc biệt. Conway mô tả mặt này bằng một từ ngắn [@conway2008].

::: definition def:wpg-orbifold-signature (Ký hiệu orbifold) {lean="none: định nghĩa dùng các lớp tâm quay và các lớp đường gương, mà thư viện này chưa định nghĩa"}
**Ký hiệu orbifold** của một nhóm hình nền là một từ gồm các phần sau, theo thứ tự này. Với mỗi lớp các tâm quay không nằm trên gương, ghi cấp của phép quay. Sau đó, với mỗi lớp các đường thẳng gương bao quanh một mảnh, ghi một dấu sao $*$, tiếp theo là cấp của các phép quay tại các điểm mà các gương gặp nhau trên đó. Sau đó ghi một dấu chéo $\times$ cho mỗi lớp các phép đối xứng trượt lật miền mà không cắt qua gương nào, hoặc ghi $\mathrm{o}$ nếu không có phép quay, không có gương và không có phép đối xứng trượt nào. Hai điểm hoặc hai đường thẳng thuộc cùng một lớp nếu có một phần tử của nhóm biến cái này thành cái kia.
:::

Với các nhóm của @fig:wpg-seventeen-a, các ký hiệu là o (p1), 2222 (p2), ${*}{*}$ (pm), $\times\times$ (pg), ${*}\times$ (cm), ${*}2222$ (pmm), $22{*}$ (pmg), $22\times$ (pgg), $2{*}22$ (cmm). Với các phép quay cấp ít nhất $3$, chúng là 442 (p4), ${*}442$ (p4m), $4{*}2$ (p4g), 333 (p3), ${*}333$ (p3m1), $3{*}3$ (p31m), 632 (p6) và ${*}632$ (p6m). Với p4g, các phép quay một phần tư vòng không nằm trên gương, điều này cho chữ số 4. Các phép quay nửa vòng nằm tại các góc của các gương, điều này cho ${*}2$.

::: theorem thm:wpg-cost (Giá của một ký hiệu) {lean="none: phát biểu dùng ký hiệu orbifold, mà thư viện này chưa định nghĩa"}
Gán cho mỗi phần của một ký hiệu một giá: $2$ cho $\mathrm{o}$, $1$ cho $*$ và cho $\times$, $(n - 1)/n$ cho một chữ số $n$ đứng trước dấu sao đầu tiên, và $(n - 1)/(2n)$ cho một chữ số $n$ đứng sau nó. Khi đó ký hiệu của mỗi nhóm hình nền có tổng giá bằng $2$. Ngược lại, mỗi từ dạng này có giá bằng $2$ là ký hiệu của một nhóm hình nền.
:::

Ta không chứng minh định lý này ở đây. Nó suy ra từ đặc trưng Euler của mặt, và chứng minh có trong [@conway2008]. Ta kiểm tra nó trên danh sách: với p4g, $\frac{3}{4} + 1 + \frac{1}{4} = 2$, và với p6, $\frac{5}{6} + \frac{2}{3} + \frac{1}{2} = 2$.

::: pitfall pit:wpg-domain-cell
Một ô của lưới là một miền cơ bản chỉ với p1. Với mọi nhóm khác, ô chứa $\lvert G_0 \rvert$ miền cơ bản. Đừng đếm các bản sao của một họa tiết trong một ô để tìm lưới: hãy đếm các bản sao là ảnh tịnh tiến của một bản sao.
:::

::: check chk:wpg-recognize
1. Một hoa văn có các phép quay cấp $3$ và không có gương, nhưng có các trục trượt. Điều này có thể xảy ra không?
2. Diện tích của một miền cơ bản của p6m với lưới $\Lambda_6$ là bao nhiêu?
3. Kiểm tra @thm:wpg-cost cho $2{*}22$.
:::

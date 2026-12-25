---
title: Sắp xếp vòng quanh
source: content/D1-discrete-mathematics/02-permutations-combinations/05-circular-arrangements.md
source_hash: "7c7afec1"
translator: agent
reviewed_by: ""
---

Năm người bạn ngồi quanh một bàn tròn. Nếu hai cách ngồi chỉ khác nhau bởi một lần xoay cả chiếc bàn, thì trong cả hai cách, mỗi người có cùng người ngồi bên trái và cùng người ngồi bên phải, và ta xem chúng là cùng một cách ngồi. Mục này đếm các cách sắp xếp như thế bằng một quy tắc chia, rồi chỉ ra chỗ quy tắc đó không còn đúng.

## Quy tắc chia

Các mục trước đã chia cho $k!$ khi đếm tập con và chia cho $k_1! \cdots k_m!$ khi đếm từ đảo chữ. Cả hai lần, một tập các đối tượng dễ đếm chia thành các lớp có cùng số phần tử. Quy tắc dưới đây phát biểu điều này một lần cho tất cả.

::: proposition prop:sel-division-rule (Quy tắc chia)
Cho $X$ là một tập hữu hạn, và cho $\sim$ là một [[equivalence-relation|quan hệ tương đương]] trên $X$ mà mọi [[equivalence-class|lớp tương đương]] đều có đúng $d \ge 1$ phần tử. Khi đó số lớp là $\lvert X \rvert / d$.
:::

::: proof
Gọi $Y$ là tập các lớp, và gọi $R \subseteq X \times Y$ là tập các cặp $(x, C)$ với $x \in C$. Mỗi $x$ nằm trong đúng một lớp, nên $\lvert R \rvert = \lvert X \rvert$. Mỗi lớp $C$ có $d$ phần tử, nên $\lvert R \rvert = d \lvert Y \rvert$ theo @thm:double-counting. Do đó $\lvert Y \rvert = \lvert X \rvert / d$.
:::

::: lean prop:sel-division-rule
:::

Với các tập con, $X$ là tập các chỉnh hợp chập $k$, và hai chỉnh hợp tương đương khi chúng có cùng các chữ cái; mỗi lớp có $k!$ phần tử. Với BOOK, $X$ là tập 24 cách sắp xếp có đánh dấu, và mỗi lớp có 2 phần tử. Phần khó trong mỗi lần áp dụng là chứng minh rằng mọi lớp có cùng số phần tử.

## Xếp chỗ quanh bàn tròn

Đánh số các ghế quanh một bàn tròn là $0, 1, \dots, n - 1$ theo chiều kim đồng hồ. Một cách xếp chỗ cho $n$ người là một song ánh từ tập những người đó tới tập các ghế, nên có $n!$ cách xếp chỗ. Xoay bàn đi một vị trí sẽ chuyển người ở ghế $i$ sang ghế $i + 1$, và người ở ghế $n - 1$ sang ghế 0. Hai cách xếp chỗ tương đương khi một số lần xoay nào đó đưa cách này thành cách kia. Đây là một quan hệ tương đương: không xoay lần nào cho thấy quan hệ có tính phản xạ, $n - r$ lần xoay hoàn tác $r$ lần xoay, và các lần xoay nối tiếp nhau cộng lại thành một số lần xoay. @fig:round-table vẽ bốn lần xoay của một cách xếp chỗ cho 4 người.

::: figure fig:round-table {fig=d1-round-table width=0.9}
Bốn lần xoay của một cách xếp A, B, C, D quanh một bàn tròn. Khi xếp thành hàng, chúng là bốn từ khác nhau ABCD, BCDA, CDAB, DABC, nhưng quanh bàn, mỗi người có cùng những người ngồi cạnh trong cả bốn cách. Vậy $4! = 24$ cách xếp chỗ chia thành $24 / 4 = 6$ cách xếp quanh bàn tròn.
:::

::: proposition prop:sel-round-table (Bàn tròn)
Có $(n - 1)!$ cách xếp $n \ge 1$ người ngồi quanh một bàn tròn, khi hai cách xếp chỗ khác nhau bởi một phép xoay được xem là như nhau.
:::

::: proof
Cố định một cách xếp chỗ $s$. Xoay nó đi $0, 1, \dots, n - 1$ vị trí, ta được $n$ cách xếp chỗ đôi một khác nhau, vì chúng đặt một người cố định vào $n$ ghế khác nhau. Xoay $n$ lần cũng như không xoay, nên không có lần xoay nào khác, và lớp của $s$ có đúng $n$ phần tử. Theo @prop:sel-division-rule, có $n! / n = (n - 1)!$ lớp.
:::

::: lean prop:sel-round-table
:::

Một chứng minh thứ hai xếp chỗ cho một người cố định trước. Vì các lần xoay không làm thay đổi gì, ta có thể xoay bàn để người này ngồi ở ghế 0. Khi đó $n - 1$ người còn lại ngồi vào các ghế còn lại theo $(n - 1)!$ cách, và hai cách khác nhau không phải là phép xoay của nhau.

::: example ex:sel-dinner (Một bữa tối)
Sáu vị khách ngồi quanh một bàn tròn theo $5! = 120$ cách. Nếu hai cách xếp đối xứng gương với nhau cũng được xem là như nhau, vì khi đó mỗi người vẫn có cùng hai người ngồi cạnh, thì mỗi lớp có số phần tử gấp đôi. Với $n \ge 3$, một cách xếp và ảnh gương của nó không bao giờ là phép xoay của nhau, nên có $120 / 2 = 60$ cách xếp. Nếu hai vị khách phải ngồi cạnh nhau, hãy gộp họ thành một khối: 5 khối ngồi theo $4! = 24$ cách, và hai người trong khối có thể đổi chỗ cho nhau, được $48$ cách xếp.
:::

## Vòng cổ: khi phép chia thất bại

Một vòng cổ gồm $n$ hạt, mỗi hạt có một trong $k$ màu, là một từ độ dài $n$ trên $k$ màu, được đọc quanh một vòng tròn. Hai từ cho cùng một vòng cổ khi một phép xoay đưa từ này thành từ kia. Chẳng hạn, 0011, 0110, 1100 và 1001 là cùng một vòng cổ, với hai hạt đen nằm cạnh nhau và hai hạt trắng nằm cạnh nhau. Có $k^n$ từ, nên một quy tắc chia sẽ cho $k^n / n$ vòng cổ. @fig:necklace-rotations kiểm tra dự đoán này với $n = 4$ và $k = 2$.

::: figure fig:necklace-rotations {fig=d1-necklace-rotations width=0.95}
16 từ độ dài 4 trên hai màu, được nhóm thành các vòng cổ. Sáu lớp có số phần tử là 1, 4, 4, 2, 4 và 1, nên $16 / 4$ không phải là số vòng cổ; số vòng cổ là 6.
:::

Với $n = 4$ và $k = 2$, dự đoán là $16 / 4 = 4$, nhưng hình vẽ cho thấy 6 vòng cổ. Từ 0000 không đổi sau mỗi lần xoay, nên lớp của nó có 1 phần tử. Từ 0101 trở lại chính nó sau 2 lần xoay, nên lớp của nó có 2 phần tử. Các lớp không có cùng số phần tử, và giả thiết của @prop:sel-division-rule không thỏa mãn. Một phép đếm vòng cổ phải xử lý các từ được giữ nguyên bởi một phép xoay. @exr:sel-burnside chứng minh một công thức làm được điều đó, bổ đề Burnside, bằng cách đếm bằng hai cách các cặp (phép xoay, từ được giữ nguyên).

::: pitfall pit:sel-symmetric-objects (Đối tượng có tính đối xứng)
Quy tắc chia cần mọi lớp có cùng số phần tử. Các cách xếp chỗ cho $n$ người khác nhau có tính chất này, vì ngoài phép xoay 0 vị trí, không phép xoay nào giữ nguyên một cách xếp chỗ. Các vòng cổ có màu lặp lại thì không, vì một phép xoay có thể giữ nguyên một từ. Khi các đối tượng có thể lặp lại, hãy kiểm tra xem có đối tượng nào có tính đối xứng hay không trước khi chia.
:::

::: check chk:sel-circular
1. Có bao nhiêu cách xếp 8 người ngồi quanh một bàn tròn, nếu các phép xoay được xem là như nhau?
2. Vì sao chứng minh của @prop:sel-round-table không dùng được cho các từ độ dài 4 trên hai màu?
3. Liệt kê các vòng cổ có 3 hạt với 2 màu. Có bao nhiêu vòng cổ như thế?
:::

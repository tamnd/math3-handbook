---
title: "Lấy cái lớn nhất"
source: content/D11-olympiad-combinatorics/04-extremal/01-xtr-largest.md
source_hash: "33c3b9a5"
translator: agent
reviewed_by: ""
---

Hai sự thật làm cho phương pháp của chương này hoạt động. Một tập hữu hạn khác rỗng các số thực có một phần tử lớn nhất và một phần tử nhỏ nhất: so sánh các số từng hai một và giữ lại số thắng. Một tập khác rỗng các số tự nhiên có một [[least-element|phần tử nhỏ nhất]], theo [[well-ordering-principle|nguyên lý sắp thứ tự tốt]] của F1 Chương 7, ngay cả khi tập đó vô hạn. Các tập khác không nhất thiết có phần tử cực hạn. Tập các số thực dương không có phần tử nhỏ nhất, và tập các số tự nhiên không có phần tử lớn nhất.

## Phương pháp

::: definition def:xtr-extremal-principle (Nguyên lý cực hạn)
Để chứng minh một đối tượng có một tính chất tồn tại, hoặc một cấu hình không thể tồn tại, hãy theo ba bước.

1. Chọn một đại lượng đo các đối tượng: một kích thước, một độ dài, một khoảng cách, một số đếm.
2. Kiểm tra rằng có một đối tượng làm cho đại lượng lớn nhất, hoặc nhỏ nhất. Điều này đúng khi có hữu hạn đối tượng, hoặc khi đại lượng nhận giá trị trong các số tự nhiên.
3. Lấy một đối tượng cực hạn như vậy, và chứng minh rằng nó có tính chất đó. Chứng minh thường dùng là phản chứng: nếu đối tượng cực hạn không có tính chất đó, một thay đổi nhỏ sẽ cho một đối tượng có giá trị lớn hơn, hoặc nhỏ hơn.
:::

::: lean def:xtr-extremal-principle
:::

Phương pháp này được gọi là **nguyên lý cực hạn**. Bước 2 là bước mà người ta hay quên. Một lập luận lấy “phần tử lớn nhất” của một tập vô hạn các số thực không chứng minh được gì, vì phần tử lớn nhất có thể không tồn tại. Bước 1 là nơi chứa các ý tưởng. Cùng một bài toán có thể chịu khuất phục trước một lựa chọn đại lượng và kháng cự trước một lựa chọn khác, và phần lớn chương này nói về việc chọn đại lượng nào.

Nguyên lý này gần với các đơn biến của Chương 3. Ở đó ta chạy một quá trình và theo dõi một đại lượng giảm cho tới khi nó dừng. Ở đây ta nhảy thẳng tới một đối tượng mà tại đó đại lượng đã nhỏ nhất, và chứng minh rằng một bước từ nó sẽ làm đại lượng giảm thêm. Mục 5 cho thấy cùng một chứng minh được kể theo cả hai cách.

## Các số trên một đường tròn

::: example ex:xtr-circle (Trung bình trên một đường tròn)
Các số thực $x_1, \dots, x_n$ đứng quanh một đường tròn, với $n \ge 3$. Mỗi số là trung bình của hai số láng giềng. Chứng minh rằng mọi số đều bằng nhau.
:::

Có hữu hạn số, nên một trong số chúng là lớn nhất. Gọi nó là $M = x_i$. Các láng giềng $x_{i-1}$ và $x_{i+1}$ của nó nhiều nhất là $M$, và trung bình của chúng là $M$. Nếu một trong hai nhỏ hơn $M$, trung bình sẽ nhỏ hơn $M$. Vậy cả hai láng giềng đều bằng $M$. Cùng lập luận áp dụng cho mỗi láng giềng, vì nó cũng là một số lớn nhất, và từng bước một $M$ lan ra khắp đường tròn. Mọi số đều bằng $M$.

Ở đây đối tượng cực hạn là một số lớn nhất, và thay đổi nhỏ của bước 3 là nhìn vào các láng giềng của nó. Lập luận còn có một đặc điểm nữa hay quay lại: một đối tượng cực hạn truyền tính chất cực hạn của nó cho các láng giềng, và tính liên thông làm nốt phần còn lại.

## Các số trên một bàn cờ vô hạn

::: example ex:xtr-board (Trung bình trên một bàn cờ)
Mỗi ô của một bàn cờ vô hạn chứa một số tự nhiên. Mỗi số là trung bình của bốn số ở các ô kề nó, ở trên, ở dưới, bên trái và bên phải. Chứng minh rằng mọi số đều bằng nhau.
:::

Bây giờ có vô hạn số, và số lớn nhất có thể không tồn tại. Nhưng các số là số tự nhiên, nên theo nguyên lý sắp thứ tự tốt, một trong số chúng là nhỏ nhất. Gọi nó là $m$, ở ô $s$. Bốn láng giềng của $s$ chứa các số ít nhất bằng $m$ với trung bình $m$, nên cả bốn đều bằng $m$. Mọi ô của bàn cờ đều có thể đạt tới từ $s$ bằng các bước sang ô kề. Dọc theo một đường đi như vậy, mỗi ô chứa $m$, theo cùng lập luận, nên mọi ô đều chứa $m$.

Chữ “tự nhiên” gánh toàn bộ chứng minh. Nếu các ô có thể chứa số nguyên bất kỳ, khẳng định là sai. Đánh số các cột bằng các số nguyên, và đặt vào mỗi ô số của cột của nó. Một ô ở cột $c$ có các láng giềng $c$, $c$, $c - 1$ và $c + 1$, với trung bình $c$. Các số không bằng nhau hết, và không có số nhỏ nhất. Ở đây bước 2 của phương pháp thất bại, và kết quả cũng vậy.

## Một bài toán Olympic đầu tiên

Phương pháp này cũng chứng minh rằng một điều gì đó là không thể. Đây là một trường hợp ngắn.

::: example ex:xtr-sums (Tổng của các phần tử khác)
Một tập hữu hạn khác rỗng $A$ các số nguyên dương có tính chất mỗi phần tử của $A$ là tổng của hai phần tử khác của $A$, không nhất thiết khác nhau. Chứng minh rằng không tồn tại tập như vậy.
:::

Gọi $a$ là phần tử nhỏ nhất của $A$. Nếu $a = b + c$ với $b$ và $c$ thuộc $A$, thì $b$ và $c$ dương, nên $b < a$, và $a$ không phải nhỏ nhất. Vậy $a$ không phải một tổng như vậy, và tính chất thất bại.

Chứng minh không cần $A$ hữu hạn. Mọi tập khác rỗng các số nguyên dương đều có phần tử nhỏ nhất. Nếu các phần tử có thể là số nguyên bất kỳ, khẳng định lại thất bại: trong tập $\{-2, -1, 1, 2\}$ ta có $-2 = (-1) + (-1)$, $-1 = (-2) + 1$, $1 = 2 + (-1)$ và $2 = 1 + 1$. Trong mỗi ví dụ trong ba ví dụ, kết quả đứng vững hay sụp đổ cùng với bước 2.

::: check chk:xtr-largest
1. Chứng minh của @ex:xtr-circle dùng đường tròn ở đâu? Các số đứng thành một hàng, và mỗi số khác hai số ở đầu mút là trung bình của hai láng giềng. Chúng có buộc phải bằng nhau không?
2. Các số thực đứng tại các đỉnh của một đồ thị hữu hạn liên thông, và mỗi số là trung bình của các số tại các láng giềng của nó. Chứng minh rằng mọi số đều bằng nhau.
3. Đưa ra một tập các số thực dương trong đó mỗi phần tử là tổng của hai phần tử khác.
:::

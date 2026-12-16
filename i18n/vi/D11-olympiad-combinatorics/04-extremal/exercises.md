---
title: Bài tập
source: content/D11-olympiad-combinatorics/04-extremal/exercises.md
source_hash: "6e34dba5"
translator: agent
reviewed_by: ""
---

::: exercise exr:xtr-choose {level=1}
Với mỗi mệnh đề, nêu tên một đối tượng cực hạn chứng minh nó, và đưa ra chứng minh. (a) Mọi cây có ít nhất hai đỉnh đều có một đỉnh bậc 1. (b) Trong một tập hữu hạn các điểm của mặt phẳng, không cùng nằm trên một đường thẳng, có ba điểm mà tam giác của chúng không chứa điểm nào khác của tập bên trong hay trên các cạnh. (c) Không tập khác rỗng nào các số nguyên dương có tính chất mỗi phần tử của nó là tổng của hai phần tử nhỏ hơn.
:::

::: exercise exr:xtr-integer-board {level=1}
Trong @ex:xtr-board, cho các ô chứa số nguyên thay vì số tự nhiên. (a) Chứng minh rằng kết quả vẫn đúng nếu mọi số đều ít nhất bằng $-10$. (b) Đưa ra một cách gán số nguyên, khác với cách trong bài, trong đó không hàng nào và không cột nào là hằng, và nói bước nào của chứng minh thất bại.
:::

::: exercise exr:xtr-path-length {level=1}
Cho $G$ là một đồ thị với $\delta(G) = d \ge 1$. Chứng minh rằng $G$ có một đường đi với ít nhất $d$ cạnh. Đưa ra một đồ thị với $\delta(G) = d$ trong đó không đường đi nào có quá $d$ cạnh.
:::

::: exercise exr:xtr-imo1988-chain {level=1}
Kiểm tra rằng $(240, 27)$ thỏa mãn $a^2 + b^2 = k(ab + 1)$ với một số nguyên $k$, và tìm $k$. Chạy phép lùi của Mục 4 từ cặp đó, và kiểm tra rằng nó kết thúc tại $(0, \sqrt k)$ hoặc tại $(\sqrt k, 0)$.
:::

::: exercise exr:xtr-rearrange-small {level=1}
Với $a = (1, 2, 3, 4)$, tìm giá trị nhỏ nhất và lớn nhất của $a_1 c_1 + a_2 c_2 + a_3 c_3 + a_4 c_4$ trên mọi thứ tự $c$ của các số $1, 2, 3, 4$. Có bao nhiêu thứ tự cho giá trị nhỏ nhất?
:::

::: exercise exr:xtr-pie-even {level=1}
Chứng minh rằng với một số chẵn người trong trận ném bánh của @ex:xtr-pie, có thể xảy ra việc ai cũng bị ném trúng.
:::

::: exercise exr:xtr-descent-three {level=2}
Chứng minh rằng phương trình $x^2 + y^2 = 3z^2$ không có nghiệm nguyên nào khác $x = y = z = 0$. (Xét các số chính phương theo môđun 3, và lấy một nghiệm có $\lvert z \rvert$ dương nhỏ nhất.)
:::

::: exercise exr:xtr-sqrt-three {level=2}
Chứng minh rằng $\sqrt3$ là số vô tỉ bằng một phép lùi theo kiểu của Mục 4: từ $\sqrt3 = a/b$, dựng một phân số cho $\sqrt3$ với mẫu số dương nhỏ hơn.
:::

::: exercise exr:xtr-pie-five {level=2}
Trong trận ném bánh của @ex:xtr-pie, chứng minh rằng không ai bị trúng quá năm chiếc bánh. (Nếu $A$ và $B$ cùng ném vào $P$, hãy xét góc $APB$.)
:::

::: exercise exr:xtr-polygon {level=2}
Hữu hạn điểm nằm trong mặt phẳng, ít nhất ba điểm, và không có ba điểm nào thẳng hàng. Chứng minh rằng có một đa giác có các đỉnh đúng là các điểm này và các cạnh không cắt nhau. (Bắt đầu tại điểm thấp nhất.)
:::

::: exercise exr:xtr-max-principle {level=2}
Mỗi ô của một bảng $m \times n$ chứa một số thực. Mỗi số không nằm trên biên của bảng là trung bình của bốn láng giềng của nó. Chứng minh rằng số lớn nhất trên bảng nằm trên biên.
:::

::: exercise exr:xtr-rearrange-max {level=2}
Trong @ex:xtr-rearrange, chứng minh rằng tổng $a_1 c_1 + \dots + a_n c_n$ lớn nhất khi $c_1 \le c_2 \le \dots \le c_n$. Suy ra rằng $a_1 b_1 + a_2 b_2 + \dots + a_n b_n \ge a_1 b_n + a_2 b_{n-1} + \dots + a_n b_1$ khi cả hai danh sách đều tăng.
:::

::: exercise exr:xtr-matching-code {level=2 compute=true}
Dùng chương trình examples/D11/uncross. Với các tập ngẫu nhiên gồm $n$ điểm đỏ và $n$ điểm xanh với $n$ từ 3 tới 7, tìm xem quá trình gỡ giao cắt, bắt đầu từ một cặp ghép ngẫu nhiên, dừng tại cặp ghép có độ dài nhỏ nhất thường xuyên đến đâu. Cũng tìm số phép đổi chỗ lớn nhất mà bạn gặp.
:::

::: exercise exr:xtr-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, dùng `Finset.exists_max_image` để chứng minh rằng một tập hữu hạn khác rỗng các số thực có một phần tử lớn hơn hoặc bằng mọi phần tử. Sau đó dùng `WellFounded.min` để phát biểu rằng mọi tập khác rỗng các số tự nhiên có một phần tử nhỏ nhất, và so sánh hai phát biểu với bước 2 của @def:xtr-extremal-principle.
:::

::: exercise exr:xtr-area-four {level=3}
Hữu hạn điểm nằm trong mặt phẳng, không cùng nằm trên một đường thẳng, và mọi tam giác có các đỉnh trong số chúng có diện tích nhiều nhất là 1. Chứng minh rằng mọi điểm nằm trong một tam giác có diện tích nhiều nhất là 4. (Lấy một tam giác có diện tích lớn nhất.)
:::

::: exercise exr:xtr-de-bruijn-erdos {level=3}
Cho $S$ là một tập gồm $n \ge 3$ điểm trong mặt phẳng, không cùng nằm trên một đường thẳng. Chứng minh rằng $S$ có ít nhất $n$ đường thẳng. (Dùng @thm:xtr-sylvester-gallai và quy nạp theo $n$: bỏ đi một điểm của một đường thẳng thường.)
:::

::: exercise exr:xtr-empty-circle {level=3}
Hữu hạn điểm nằm trong mặt phẳng, ít nhất ba điểm và không cùng nằm trên một đường thẳng. Chứng minh rằng có một đường tròn đi qua ba trong số các điểm và không có điểm nào nằm bên trong nó. (Lấy một cặp gần nhau nhất $A$, $B$, rồi một điểm $C$ làm cho góc $ACB$ lớn nhất.)
:::

::: exercise exr:xtr-even-cycle {level=3}
Cho $G$ là một đồ thị với $\delta(G) \ge 3$. Chứng minh rằng $G$ có một chu trình độ dài chẵn. (Lấy một đường đi dài nhất và ba láng giềng của đỉnh đầu tiên của nó.)
:::

::: exercise exr:xtr-imo2007 {level=3}
Cho $a$ và $b$ là các số nguyên dương sao cho $4ab - 1$ chia hết $(4a^2 - 1)^2$. Chứng minh rằng $a = b$. Đây là Bài 5 của IMO 2007 [@imo2007].
:::

::: exercise exr:xtr-hesse {level=4 source=kelly1986}
Một điểm của mặt phẳng xạ ảnh phức là một bộ ba $(x, y, z)$ các số phức, không đồng thời bằng 0, trong đó các bộ ba là bội của nhau cho cùng một điểm. Ba điểm nằm trên một đường thẳng khi định thức $3 \times 3$ của các bộ ba của chúng bằng 0. Cho $\omega = e^{2\pi i/3}$, và lấy chín điểm $(0, 1, -\zeta)$, $(-\zeta, 0, 1)$ và $(1, -\zeta, 0)$ với $\zeta$ trong $\{1, \omega, \omega^2\}$. Chứng minh rằng mọi đường thẳng qua hai trong chín điểm đều chứa một điểm thứ ba, nên định lý Sylvester-Gallai không đúng trên các số phức. Tìm số đường thẳng.
:::

## Cùng trao đổi

- Ba bước của nguyên lý cực hạn là chọn một đại lượng, kiểm tra rằng một đối tượng cực hạn tồn tại, và dùng nó. Lấy ba chứng minh từ chương này, và trao đổi với một người bạn xem bước nào là khó nhất trong mỗi chứng minh, và những đại lượng sai nào bạn sẽ thử trước.
- Mục 5 kể một chứng minh theo hai cách: một cặp ghép nhỏ nhất, và một quá trình làm giảm độ dài. Tìm một chứng minh khác của chương này hoặc của Chương 3 có thể kể theo cả hai cách, và thảo luận xem mỗi cách cho điều gì mà cách kia không cho.
- Dạy chứng minh của Kelly cho định lý Sylvester-Gallai cho một người bạn. Trước khi bạn cho thấy lựa chọn một điểm và một đường thẳng, hãy yêu cầu họ thử một cặp điểm gần nhau nhất, và để họ tự tìm ra vì sao nó thất bại.
- Một dự án nhỏ: viết một chương trình nhận một tập điểm ngẫu nhiên, tìm mọi đường thẳng của nó, và đếm các đường thẳng thường. So sánh các số đếm với $n/2$ cho nhiều tập có $n$ điểm, và tìm các tập có ít đường thẳng thường, chẳng hạn các điểm nằm trên hai đường thẳng.

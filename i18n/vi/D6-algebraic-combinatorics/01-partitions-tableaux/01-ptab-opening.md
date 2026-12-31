---
title: "Ba ứng cử viên"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/01-ptab-opening.md
source_hash: "85db14cd"
translator: agent
reviewed_by: ""
---

Sáu người bỏ phiếu. Ứng cử viên A được ba phiếu, B được hai phiếu và C được một phiếu. Các phiếu nằm trong một hòm và được đếm lần lượt từng phiếu. Có bao nhiêu thứ tự đếm sao cho A không bao giờ có ít phiếu hơn B, và B không bao giờ có ít phiếu hơn C?

Nếu không có điều kiện thì có $\frac{6!}{3!\,2!\,1!} = 60$ thứ tự. Thứ tự A, B, A, C, A, B của @fig:ptab-ballots là tốt. Thứ tự A, B, B, A, A, C là xấu, vì B dẫn trước sau ba phiếu. Với hai ứng cử viên, đây là một dạng của [[ballot-problem|bài toán lá phiếu]] của D1, và một phép phản xạ giải được nó. Với ba ứng cử viên, một phép phản xạ là không đủ.

Vậy ta hãy viết ra các thứ tự tốt. Một bảng có một hàng cho mỗi ứng cử viên ghi lại một thứ tự: nếu phiếu thứ $k$ thuộc về một ứng cử viên, ta viết $k$ vào hàng của ứng cử viên đó. Thứ tự A, B, A, C, A, B cho các hàng $1\,3\,5$, $2\,6$ và $4$, hay $135|26|4$ với các vạch ngăn giữa các hàng. Các hàng tăng, vì các phiếu được đếm theo thứ tự $1, 2, 3, \dots$. Điều kiện về cách đếm trở thành một điều kiện về các cột. Phiếu thứ hai cho B phải đến sau phiếu thứ hai cho A, và điều tương tự đúng với mỗi số phiếu và với B và C. Vậy các cột cũng tăng. Các thứ tự tốt là các bảng Young chuẩn có hình dạng $(3, 2, 1)$, và có 16 bảng Young như vậy:

$$ \begin{aligned} & 123|45|6, \quad 123|46|5, \quad 124|35|6, \quad 124|36|5, \quad 125|34|6, \quad 125|36|4, \\ & 126|34|5, \quad 126|35|4, \quad 134|25|6, \quad 134|26|5, \quad 135|24|6, \quad 135|26|4, \\ & 136|24|5, \quad 136|25|4, \quad 145|26|3, \quad 146|25|3 . \end{aligned} $$

Bảng Young đầu tiên ứng với thứ tự A, A, A, B, B, C, và bảng Young cuối cùng ứng với A, B, C, A, B, A.

A8 có một công thức cho số này. [[hook-length|Độ dài móc]] của một ô đếm chính ô đó, các ô bên phải nó trong hàng của nó và các ô bên dưới nó trong cột của nó. Các độ dài móc của $(3, 2, 1)$ là $5, 3, 1$ ở hàng thứ nhất, $3, 1$ ở hàng thứ hai và $1$ ở hàng thứ ba. [[hook-length-formula|Công thức độ dài móc]] cho

$$ \frac{6!}{5 \cdot 3 \cdot 1 \cdot 3 \cdot 1 \cdot 1} = \frac{720}{45} = 16 . $$

Danh sách và công thức cho cùng một số, nhưng chúng trông không giống nhau. Danh sách có một quy tắc giữa mỗi ô và từng ô kề nó. Công thức có một thừa số cho mỗi ô, như thể sáu ô không biết gì về nhau. Nếu ta đặt các số từ 1 đến 6 vào các ô một cách ngẫu nhiên, xác suất để có một cách điền tốt là $\frac{16}{720}$. Công thức nói rằng xác suất này là tích của sáu số $\frac{1}{h}$, trong đó $h$ là một độ dài móc. Nhưng sáu biến cố đứng sau các thừa số này không độc lập. Chẳng hạn, gọi một ô là tốt nếu nó chứa số nhỏ nhất trong móc của nó. Một cách điền là chuẩn khi và chỉ khi mọi ô đều tốt, và một ô là tốt với xác suất $\frac{1}{h}$. Trong hình dạng $(3, 2, 1)$, lấy các ô $(1, 1)$ và $(1, 2)$. Cả hai ô đều tốt chỉ khi số 1 nằm ở ô $(1, 1)$, vì hai móc phủ toàn bộ biểu đồ. Vậy điều này có xác suất $\frac{1}{6} \cdot \frac{1}{3} = \frac{1}{18}$, chứ không phải $\frac{1}{5} \cdot \frac{1}{3}$.

Vậy tích đến từ đâu? Chứng minh của A8 kiểm tra một tổng lấy trên các góc. Chương này tìm ra sáu thứ độc lập. Ta thay các số $1, \dots, 6$ bằng các số nguyên $\ge 0$ bất kỳ, không giảm dọc theo các hàng và các cột. Tổng của một cách điền như vậy có thể dựng từ một cách chọn tự do một số nguyên cho mỗi ô, và số nguyên của một ô được tính với thừa số $h$. Đó là định lý của @sec:ptab-hillman-grassl. Công thức độ dài móc suy ra từ định lý đó trong @sec:ptab-hook-formula bằng một giới hạn.

::: check chk:ptab-opening
1. Bảng Young nào ứng với thứ tự A, A, B, C, B, A?
2. Những ứng cử viên nào có thể nhận phiếu cuối cùng trong một thứ tự tốt?
3. Ba ứng cử viên mỗi người được hai phiếu. Dùng công thức độ dài móc để đếm các thứ tự tốt.
:::

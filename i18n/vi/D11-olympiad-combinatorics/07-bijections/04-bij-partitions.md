---
title: "Phân hoạch"
source: content/D11-olympiad-combinatorics/07-bijections/04-bij-partitions.md
source_hash: "284b57bd"
translator: agent
reviewed_by: ""
---

Một [[integer-partition|phân hoạch số nguyên]] của $n$ là một danh sách các số nguyên dương $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_r$ có tổng $n$ (@def:integer-partition). Biểu đồ Ferrers của nó có một hàng gồm $\lambda_i$ ô cho mỗi phần, căn trái, với hàng dài nhất ở trên cùng (@fig:gf-ferrers). Nhiều đẳng thức giữa các phân hoạch có chứng minh ngắn bằng hàm sinh, và các chứng minh đó không nói gì về việc phân hoạch nào đi đến phân hoạch nào. Một song ánh trên các biểu đồ cho thông tin còn thiếu đó. D1 đã có hai ánh xạ như vậy: [[conjugate-partition|phân hoạch liên hợp]], đọc biểu đồ theo cột (@thm:conjugate-partition), và ánh xạ của Glaisher từ các phần lẻ sang các phần phân biệt (@thm:odd-equals-distinct). Mục này mở rộng ánh xạ thứ hai, rồi chứng minh định lý số ngũ giác của Euler bằng một phép đối hợp.

## Định lý Glaisher

Cho $k \ge 2$. Mỗi số nguyên dương $q$ viết được theo đúng một cách thành $q = p \cdot k^j$, trong đó $j \ge 0$ và $k$ không chia hết $p$: chia $q$ cho $k$ chừng nào kết quả còn là số nguyên. Mỗi $m \ge 0$ có đúng một dạng cơ số $k$ là $m = d_0 + d_1 k + d_2 k^2 + \dots$, với các chữ số $0 \le d_j < k$. Hai sự kiện này vận hành ánh xạ.

::: theorem thm:bij-glaisher (Định lý Glaisher)
Cho $k \ge 2$ và $n \ge 0$. Số phân hoạch của $n$ không có phần nào chia hết cho $k$ bằng số phân hoạch của $n$ trong đó không phần nào xuất hiện $k$ lần trở lên [@glaisher1883].
:::

::: proof
Cho $\lambda$ là một phân hoạch của $n$ không có phần nào chia hết cho $k$. Giả sử phần $p$ xuất hiện $m$ lần, và viết $m = d_0 + d_1 k + d_2 k^2 + \dots$ theo cơ số $k$. Thay $m$ phần $p$ bằng $d_j$ phần $p k^j$ với mỗi $j$. Tổng không thay đổi, vì $m p = \sum_j d_j \, p k^j$. Làm điều này với mỗi độ lớn phần $p$, và gọi kết quả là $g(\lambda)$.

Một phần $q$ của $g(\lambda)$ có dạng $p k^j$ với $k \nmid p$, và dạng này là duy nhất. Vậy mọi phần $q$ đến từ cùng một độ lớn phần $p$ và cùng một số mũ $j$, và $q$ xuất hiện đúng $d_j < k$ lần. Vậy $g(\lambda)$ là một phân hoạch loại thứ hai.

Với ánh xạ ngược, cho $\mu$ là một phân hoạch của $n$ trong đó mỗi phần xuất hiện ít hơn $k$ lần. Viết mỗi phần $q$ thành $p k^j$ với $k \nmid p$, và thay $d$ bản sao của $q$ bằng $d k^j$ bản sao của $p$. Kết quả không có phần nào chia hết cho $k$. Phần $p$ bây giờ xuất hiện $\sum_j d_j k^j$ lần, trong đó $d_j < k$ là số lần $p k^j$ xuất hiện trong $\mu$. Theo tính duy nhất của dạng cơ số $k$, các chữ số của số này là các $d_j$, nên $g$ của kết quả là $\mu$. Tương tự, ảnh ngược của $g(\lambda)$ là $\lambda$.
:::

::: lean thm:bij-glaisher
:::

Với $k = 2$, định lý ghép các phần lẻ với các phần phân biệt, như trong D1. @fig:bij-glaisher cho thấy ánh xạ trên một phân hoạch của 20.

::: figure fig:bij-glaisher {fig=d11-bij-glaisher}
Ánh xạ của Glaisher với $k = 2$. Trái: phân hoạch $5 + 3 + 3 + 3 + 1 + 1 + 1 + 1 + 1 + 1$ của 20 thành các phần lẻ. Phải: ảnh của nó $6 + 5 + 4 + 3 + 2$ thành các phần phân biệt. Phần 3 xuất hiện $3 = 1 + 2$ lần, và cho các phần 3 và 6. Phần 1 xuất hiện $6 = 2 + 4$ lần, và cho các phần 2 và 4. Các nét đậm bên trong một hàng cho thấy các phần đã được ghép lại.
:::

::: example ex:bij-glaisher-three (Trường hợp $k = 3$)
Lấy phân hoạch $5 + 2 + 2 + 2 + 2 + 1 + 1 + 1$ của 16, không có phần nào chia hết cho 3. Phần 5 xuất hiện một lần. Phần 2 xuất hiện $4 = 1 + 1 \cdot 3$ lần, nên nó cho một phần 2 và một phần 6. Phần 1 xuất hiện $3 = 0 + 1 \cdot 3$ lần, nên nó cho một phần 3. Ảnh là $6 + 5 + 3 + 2$, một phân hoạch của 16 trong đó không phần nào xuất hiện ba lần. Ánh xạ ngược tách 6 thành hai phần 2 và 3 thành ba phần 1, và cho lại phân hoạch ban đầu.
:::

## Định lý số ngũ giác của Euler

Khai triển tích $(1 - x)(1 - x^2)(1 - x^3) \cdots$. Mỗi số hạng của khai triển chọn một tập hữu hạn các số mũ khác nhau, tức là một phân hoạch $\lambda$ thành các phần phân biệt, và nó đóng góp $(-1)^{r} x^{n}$, trong đó $r$ là số phần và $n$ là tổng của chúng. Vậy hệ số của $x^n$ là $e(n) - o(n)$, trong đó $e(n)$ và $o(n)$ đếm các phân hoạch của $n$ thành một số chẵn và một số lẻ các phần phân biệt. Với $n = 7$, các phân hoạch thành các phần phân biệt là $7$, $6 + 1$, $5 + 2$, $4 + 3$ và $4 + 2 + 1$, nên $e(7) = 3$ và $o(7) = 2$. Euler phát hiện rằng hầu hết các hiệu này bằng 0. D1 để chứng minh lại làm bài tập (@exr:gf-pentagonal); ở đây nó được trình bày đầy đủ, như một ví dụ của @lem:bij-involution.

Với một phân hoạch $\lambda$ thành các phần phân biệt có $r \ge 1$ phần, gọi đáy $b$ là phần nhỏ nhất của nó, hàng dưới cùng của biểu đồ. Gọi sườn $s$ là số lớn nhất sao cho $s$ hàng trên cùng có độ dài $\lambda_1, \lambda_1 - 1, \dots, \lambda_1 - s + 1$. Các ô cuối của các hàng này tạo thành một đường chéo. Nước đi của Franklin như sau [@franklin1881]:

- nếu $b \le s$, bỏ hàng dưới cùng và thêm một ô vào mỗi hàng trong $b$ hàng trên cùng;
- nếu $b > s$, bỏ ô cuối của mỗi hàng trong $s$ hàng trên cùng và thêm chúng thành một hàng dưới cùng mới gồm $s$ ô.

@fig:bij-franklin cho thấy nước đi trên phân hoạch $8 + 7 + 6 + 3 + 2$, với $b = 2 \le 3 = s$.

::: figure fig:bij-franklin {fig=d11-bij-franklin}
Nước đi của Franklin. Trái: phân hoạch $8 + 7 + 6 + 3 + 2$, với đáy gồm $b = 2$ ô được tô bóng và sườn gồm $s = 3$ ô được viền. Phải: đáy được chuyển lên hai hàng trên cùng cho $9 + 8 + 6 + 3$, với $b = 3$ và $s = 2$. Sườn của nó là hai ô tô bóng, và nước đi của phân hoạch này đưa chúng trở xuống.
:::

Nước đi thất bại trong hai trường hợp, cả hai đều có sườn chạy qua toàn bộ $r$ hàng. Nếu $s = r$ và $b = s$, hàng dưới cùng là một phần của sườn, và sau khi bỏ nó chỉ còn $s - 1$ hàng để nhận các ô của nó. Nếu $s = r$ và $b = s + 1$, việc bỏ sườn làm hàng dưới cùng ngắn đi còn $s$ ô, bằng kích thước của hàng mới, và các phần không còn phân biệt. Các phân hoạch ngoại lệ này là $(2s - 1) + (2s - 2) + \dots + s$, với tổng $s(3s - 1)/2$, và $2s + (2s - 1) + \dots + (s + 1)$, với tổng $s(3s + 1)/2$. Cả hai đều có $s$ phần. Các số $s(3s \mp 1)/2$ là các số ngũ giác $1, 2, 5, 7, 12, 15, 22, 26, \dots$, và chúng đôi một khác nhau.

::: theorem thm:bij-pentagonal (Định lý số ngũ giác của Euler)
Cho $n \ge 1$. Nếu $n = j(3j - 1)/2$ hoặc $n = j(3j + 1)/2$ với một số nguyên $j \ge 1$, thì $e(n) - o(n) = (-1)^j$. Với mọi $n$ khác, $e(n) = o(n)$.
:::

::: proof
Cho $X$ là tập các phân hoạch của $n$ thành các phần phân biệt, với dấu $(-1)^r$. Cho $\varphi$ là nước đi của Franklin trên các phân hoạch không ngoại lệ, và là ánh xạ đồng nhất trên các phân hoạch ngoại lệ. Ta kiểm tra rằng $\varphi$ là một phép đối hợp đổi dấu bên ngoài các điểm bất động của nó. Khi đó @lem:bij-involution cho $e(n) - o(n)$ bằng số có dấu các phân hoạch ngoại lệ của $n$. Có nhiều nhất một phân hoạch như vậy, và nó tồn tại khi và chỉ khi $n = j(3j \mp 1)/2$, với $j$ phần.

Trước hết cho $b \le s$, và không có $b = s = r$. Khi đó $b \le r - 1$, nên $b$ hàng trên cùng vẫn còn sau khi hàng dưới cùng bị bỏ. Chúng thuộc sườn, và khi mỗi hàng có thêm một ô, chúng vẫn có độ dài liên tiếp. Hàng $b + 1$ ngắn hơn hàng $b$ ít nhất một ô, và bây giờ nó ngắn hơn ít nhất hai ô. Vậy sườn mới đúng bằng $b$. Đáy mới là một phần lớn hơn $b$, và nó không nhỏ đi, nên đáy mới lớn hơn sườn mới. Các phần vẫn phân biệt. Nếu kết quả là ngoại lệ, sườn $b$ của nó sẽ chạy qua toàn bộ $r - 1$ hàng của nó, và đáy của nó sẽ là $b + 1$ hoặc nhỏ hơn. Nhưng khi đó mọi hàng đều dài thêm, và đáy mới ít nhất là $(b + 1) + 1$. Vậy kết quả không phải ngoại lệ, nó thuộc trường hợp thứ hai, và nước đi ở đó bỏ $b$ ô ta đã thêm và trả lại hàng dưới cùng. Số phần giảm đi một.

Bây giờ cho $b > s$, và không có $b = s + 1$ với $s = r$. Mỗi hàng trong $s$ hàng trên cùng mất một ô và vẫn giữ độ dài liên tiếp. Nếu sườn không chạm hàng dưới cùng, hàng dưới cùng giữ nguyên $b > s$ ô của nó. Nếu có chạm, thì $b \ge s + 2$, và hàng dưới cùng còn $b - 1 > s$ ô. Hàng $s + 1$, nếu nó không phải là hàng mới, ngắn hơn hàng $s$ ít nhất hai ô, nên nó vẫn ngắn hơn. Vậy các phần phân biệt, đáy mới là $s$, và sườn mới ít nhất là $s$. Kết quả có $r + 1 > s$ hàng, nên nó không phải ngoại lệ với đáy bằng sườn. Vậy nó thuộc trường hợp thứ nhất, và nước đi ở đó đưa hàng mới gồm $s$ ô trở lại $s$ hàng trên cùng. Số phần tăng thêm một.

Trong cả hai trường hợp, số phần thay đổi một, nên dấu đổi, và nước đi áp dụng hai lần cho lại phân hoạch ban đầu.
:::

Với $n = 7 = 2 \cdot 7/2$ ta có $j = 2$, và phân hoạch ngoại lệ là $4 + 3$. Định lý nói $e(7) - o(7) = (-1)^2 = 1$, như ta đã đếm. Bốn phân hoạch còn lại ghép cặp: $7$ với $6 + 1$, và $5 + 2$ với $4 + 2 + 1$. Cùng với nhận xét về tích, định lý chính là đẳng thức của D1
$$ \prod_{i \ge 1} (1 - x^i) = 1 + \sum_{j \ge 1} (-1)^j \bigl( x^{j(3j-1)/2} + x^{j(3j+1)/2} \bigr) = 1 - x - x^2 + x^5 + x^7 - x^{12} - x^{15} + \dots . $$

::: check chk:bij-partitions
1. Áp dụng ánh xạ của @thm:bij-glaisher với $k = 3$ cho $4 + 4 + 4 + 4 + 1 + 1$, và kiểm tra ảnh.
2. Tìm đáy, sườn và ảnh qua nước đi của Franklin của $6 + 4 + 3$.
3. Phân hoạch nào của 12 thành các phần phân biệt là ngoại lệ, và dấu của nó là gì?
:::

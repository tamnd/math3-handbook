---
title: "Phép lùi vô hạn"
source: content/D11-olympiad-combinatorics/04-extremal/04-xtr-descent.md
source_hash: "04cb4ee5"
translator: agent
reviewed_by: ""
---

Nguyên lý cực hạn có một dạng cho các mệnh đề về mọi số tự nhiên. Giả sử một mệnh đề sai với một $n$ nào đó. Tập các phản ví dụ này là một tập khác rỗng các số tự nhiên, nên nó có một phần tử nhỏ nhất, một phản ví dụ nhỏ nhất. Nếu ta chứng minh được rằng mọi phản ví dụ đều cho một phản ví dụ nhỏ hơn, phản ví dụ nhỏ nhất không thể tồn tại, và mệnh đề đúng với mọi $n$. Đây là chứng minh bằng quy nạp khoác một bộ áo khác. F1 Chương 7 chứng minh rằng hai phương pháp là một, thông qua nguyên lý sắp thứ tự tốt.

Khi phản ví dụ nhỏ hơn được dựng từ phản ví dụ lớn hơn theo một quy tắc cố định, quy tắc đó có thể được áp dụng lặp đi lặp lại. Nó sẽ cho một dãy số tự nhiên giảm không bao giờ dừng, điều này là không thể. Dạng này của lập luận được gọi là phép lùi vô hạn. P. de Fermat đặt cho nó cái tên này vào thế kỷ mười bảy, và dùng nó cho các phương trình nghiệm nguyên.

## Lại căn bậc hai của 2

F1 Chương 3 chứng minh rằng $\sqrt{2}$ là số vô tỉ bằng các số chẵn và lẻ, và F1 Chương 7 đưa ra chứng minh thứ hai với một mẫu số nhỏ nhất. Ta nhắc lại chứng minh thứ hai, vì nó là hình mẫu của mục này.

Giả sử $\sqrt2 = a/b$ với các số nguyên dương $a$ và $b$, và lấy mẫu số $b$ nhỏ nhất có thể. Vì $1 < \sqrt2 < 2$, ta có $b < a < 2b$, nên $0 < a - b < b$. Bây giờ $a^2 = 2b^2$, và
$$ (2b - a)^2 - 2(a - b)^2 = 4b^2 - 4ab + a^2 - 2a^2 + 4ab - 2b^2 = 2b^2 - a^2 = 0 . $$
Vậy $\sqrt2 = (2b - a)/(a - b)$, một phân số có mẫu số dương nhỏ hơn $a - b$. Điều này mâu thuẫn với cách chọn $b$.

Phân số mới có một hình ảnh. Một hình vuông cạnh $b$ có đường chéo $a$. Đánh dấu cạnh dọc theo đường chéo, và một hình vuông nhỏ hơn xuất hiện, với cạnh $a - b$ và đường chéo $2b - a$. Cùng bước đó áp dụng cho hình vuông nhỏ, và cho hình tiếp theo, mãi mãi. Dưới dạng một phép lùi, chứng minh nói: từ một phân số cho $\sqrt2$, quy tắc tạo ra một phân số khác với mẫu số dương nhỏ hơn, nên các mẫu số sẽ giảm mãi mãi.

## Bài toán năm 1988

::: example ex:xtr-imo1988 (IMO 1988, Bài 6)
Cho $a$ và $b$ là các số nguyên dương sao cho $ab + 1$ chia hết $a^2 + b^2$. Chứng minh rằng
$$ \frac{a^2 + b^2}{ab + 1} $$
là bình phương của một số nguyên.
:::

Bài toán đến từ kỳ thi Olympic tổ chức ở Canberra [@imo1988]. Một phép tìm kiếm nhỏ cho thấy điều nên chờ đợi. Với $(a, b) = (2, 8)$ thương là $68/17 = 4$, và với $(8, 30)$ nó là $964/241 = 4$. Với $(3, 27)$ nó là $738/82 = 9$. Lần nào cũng ra số chính phương, và các cặp dường như đi thành chuỗi.

Cố định thương $k$, sao cho
$$ a^2 + b^2 = k(ab + 1) , $$
và cho phép $a$ hoặc $b$ bằng 0. Xem phương trình là một phương trình bậc hai theo $a$, với $b$ cố định: $a^2 - kb \cdot a + (b^2 - k) = 0$. Nếu $a$ là một nghiệm, nghiệm kia là
$$ a' = kb - a = \frac{b^2 - k}{a} , $$
theo tổng và tích các nghiệm. Dạng thứ nhất cho thấy $a'$ là một số nguyên. Vậy $(a', b)$ là một cặp mới với cùng $k$. Việc thay $a$ bằng $a'$ được gọi là một bước nhảy, và phương pháp này thường được gọi là bước nhảy Viète, theo tên các công thức cho tổng và tích các nghiệm. @fig:xtr-descent vẽ các bước nhảy với $k = 4$.

::: figure fig:xtr-descent {fig=d11-xtr-descent}
Các cặp với $a^2 + b^2 = 4(ab + 1)$ nằm trên hai nhánh của một đường cong, là ảnh gương của nhau qua đường thẳng $a = b$. Từ $(30, 8)$ một bước nhảy giữ $b = 8$ và đi tới $(2, 8)$. Hai số được đổi chỗ thành $(8, 2)$, và một bước nhảy thứ hai đi tới $(0, 2)$. Khi đó $k = 4 = 2^2$.
:::

::: proposition prop:xtr-imo1988 (Thương là một số chính phương)
Nếu $a$ và $b$ là các số nguyên dương và $k = (a^2 + b^2)/(ab + 1)$ là một số nguyên, thì $k$ là bình phương của một số nguyên.
:::

::: proof
Cố định $k$, và giả sử $k$ không phải số chính phương. Xét mọi cặp $(a, b)$ số tự nhiên với $a^2 + b^2 = k(ab + 1)$. Nếu $b = 0$ thì $a^2 = k$, và nếu $a = 0$ thì $b^2 = k$. Vậy trong mọi cặp cả hai số đều dương. Các cặp tạo thành một tập khác rỗng, vì cặp của bài toán là một cặp như vậy. Trong số đó chọn một cặp có tổng $a + b$ nhỏ nhất, và do tính đối xứng cho $a \ge b$.

Cho $a' = kb - a = (b^2 - k)/a$, nghiệm kia, một số nguyên. Ta xét dấu của nó.

- Nếu $a' < 0$, thì $a' b + 1 \le -b + 1 \le 0$, nên $k(a'b + 1) \le 0$. Nhưng $(a', b)$ thỏa mãn phương trình, nên $k(a'b + 1) = a'^2 + b^2 > 0$. Điều này là không thể.
- Nếu $a' = 0$, thì $b^2 = k$, và $k$ là số chính phương, trái với giả sử.
- Vậy $a' > 0$, và $(a', b)$ là một cặp số nguyên dương với cùng $k$. Vì $a \ge b$, ta được $a' = (b^2 - k)/a < b^2/a \le a$. Vậy $a' + b < a + b$, trái với cách chọn cặp.

Mỗi trường hợp cho một mâu thuẫn, nên $k$ là số chính phương.
:::

::: lean prop:xtr-imo1988
:::

Chứng minh là một phản ví dụ nhỏ nhất: ta chọn cặp có tổng nhỏ nhất trong các cặp sẽ làm $k$ không chính phương. Cùng bước nhảy đó cũng cho dạng phép lùi. Bắt đầu tại một cặp bất kỳ, nhảy số lớn hơn xuống, và lặp lại. Tổng giảm ở mỗi bước nhảy, nên các bước nhảy dừng, và theo các trường hợp của chứng minh, chúng chỉ dừng khi một số bằng 0 và số kia bằng $\sqrt k$. Với $(30, 8)$ phép lùi kết thúc tại $(0, 2)$, như @fig:xtr-descent cho thấy. Chạy ngược lại, các bước nhảy leo lên từ $(\sqrt k, 0)$ hoặc $(0, \sqrt k)$ và cho mọi cặp có thương $k$.

## Phép lùi sai ở đâu

Một phép lùi phải giảm trong một tập không có dãy giảm vô hạn. Chứng minh ở trên đo cặp bằng $a + b$, một số nguyên dương, và như thế là đủ. Một phép lùi giảm trong các số hữu tỉ dương không chứng minh được gì, vì $1, \frac12, \frac14, \dots$ không bao giờ dừng. Chứng minh cũng phải loại trừ trường hợp $a' < 0$, nơi cặp mới sẽ rời khỏi tập. Một bước lùi phải ở lại bên trong tập các phản ví dụ.

::: check chk:xtr-descent
1. Kiểm tra rằng $(3, 27)$ và $(27, 240)$ thỏa mãn $a^2 + b^2 = 9(ab + 1)$, và chạy phép lùi từ $(27, 240)$.
2. Với $k = 1$, tìm mọi cặp số tự nhiên với $a^2 + b^2 = ab + 1$.
3. Trong chứng minh của @prop:xtr-imo1988, ta đã dùng $a \ge b$ ở đâu?
:::

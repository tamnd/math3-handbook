---
title: "Phương pháp hoàn thành bình phương"
source: content/S15-polynomials-and-quadratic-equations/07-completing-square/index.md
source_hash: "70c2761c"
translator: agent
reviewed_by: ""
---

Khoảng năm 825, ở Baghdad, Muhammad al-Khwarizmi viết một cuốn sách về tính toán, và cuốn sách này đã đặt tên cho môn đại số. Một bài toán của ông viết: “một bình phương và mười gốc bằng ba mươi chín đơn vị” [@oconnor1999a]. Theo các chữ của ta, bình phương là $x^2$, một gốc là $x$, và bài toán là phương trình
$$ x^2 + 10x = 39. $$
Vế trái không dễ phân tích thành nhân tử, và phương trình không có dạng $x^2 = c$. Làm thế nào để tìm $x$?

::: figure fig:cs-opening {fig=s15-cs-opening width=1}
(a) Một hình vuông cạnh $x$ và hai dải $5$ nhân $x$ có diện tích $x^2 + 10x = 39$. (b) Còn thiếu một góc $5$ nhân $5$; hãy thêm nó vào. Bây giờ diện tích là $39 + 25 = 64$. (c) Hình đã hoàn thành là một hình vuông cạnh $x + 5$, nên $x + 5 = 8$ và $x = 3$.
:::

Vẽ hình vuông $x^2$ và cắt $10x$ thành hai dải $5$ nhân $x$. Đặt một dải dọc theo cạnh phải của hình vuông và một dải dọc theo cạnh trên (@fig:cs-opening). Hình này có diện tích 39. Để được một hình vuông lớn, còn thiếu một mảnh: một góc $5$ nhân $5$. Hãy thêm nó vào. Bây giờ hình là một hình vuông cạnh $x + 5$, và diện tích của nó là $39 + 25 = 64$. Vậy
$$ (x + 5)^2 = 64, $$
và một hình vuông có diện tích 64 thì có cạnh 8. Vậy $x + 5 = 8$ và $x = 3$. Thử lại: $3^2 + 10 \cdot 3 = 9 + 30 = 39$.

Bước đi từ $x^2 + 10x$ tới $(x + 5)^2$ là chủ đề của chương này. Ta thêm góc còn thiếu, và một phương trình có $x^2$ và $x$ trở thành một phương trình chỉ có một bình phương. Sau đó các phương pháp của Chương 2 giải được nó. Hình vẽ cũng che giấu một đáp số thứ hai. Trong đại số, $(x + 5)^2 = 64$ cũng đúng khi $x + 5 = -8$, nên $x = -13$ cũng là một nghiệm: $169 - 130 = 39$. Một độ dài không thể là số âm, nên hình vẽ không cho thấy nghiệm này.

::: note {for=teachers}
Chương này là cầu nối giữa phân tích thành nhân tử và công thức tổng quát. Mục 1 giải các phương trình dạng $(x + h)^2 = k$ bằng căn bậc hai của Chương 2. Mục 2 hoàn thành bình phương trong $x^2 + bx$, với hình vẽ của al-Khwarizmi và một chứng minh hai dòng. Mục 3 xét hệ số cao nhất $a \ne 1$ và chứng minh rằng dạng $a(x - h)^2 + k$ là duy nhất. Mục 4 giải mọi phương trình bậc hai bằng một danh sách các bước, mỗi bước cho một phương trình tương đương. Mục 5 đọc giá trị nhỏ nhất của một đa thức bậc hai từ dạng hoàn thành bình phương, để chuẩn bị cho Chương 9 và Chương 10. Các tấm ghép và các hình vuông bằng giấy giúp ích cho hình vẽ. Lỗi thường gặp nhất là thêm góc vào một vế của phương trình mà không thêm vào vế kia.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. giải một phương trình dạng $(x + h)^2 = k$, và dựa vào dấu của $k$ để biết nó có hai nghiệm, một nghiệm hay không có nghiệm nào;
2. hoàn thành bình phương trong $x^2 + bx + c$, bằng hình vẽ và bằng đại số, kể cả khi $b$ lẻ;
3. viết $ax^2 + bx + c$ dưới dạng $a(x - h)^2 + k$, và chứng minh rằng $h$ và $k$ là duy nhất;
4. giải mọi phương trình bậc hai bằng phương pháp hoàn thành bình phương, và giải thích vì sao mỗi bước giữ nguyên các nghiệm;
5. tìm giá trị nhỏ nhất hoặc giá trị lớn nhất của một đa thức bậc hai từ dạng hoàn thành bình phương của nó.

## Kiến thức cần có

Từ Chương 2, bạn cần căn bậc hai và các nghiệm của $x^2 = c$ (@prop:surd-square-equation). Từ Chương 4, bạn cần $(a + b)^2 = a^2 + 2ab + b^2$ và $(a - b)^2 = a^2 - 2ab + b^2$. Từ Chương 6, bạn cần phương trình bậc hai, các nghiệm của nó và tính chất tích bằng không. Từ các năm trước, bạn cần phân số và các quy tắc về phương trình tương đương.

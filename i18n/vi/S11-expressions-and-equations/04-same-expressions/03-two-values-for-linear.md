---
title: Hai giá trị cho biểu thức bậc nhất
source: content/S11-expressions-and-equations/04-same-expressions/03-two-values-for-linear.md
source_hash: "716008fa"
translator: agent
reviewed_by: ""
---

Một bảng không thể chứng minh hai biểu thức tương đương. Nhưng với một loại biểu thức, một bảng ngắn lại làm được. Nhắc lại rằng [[linear-expression|biểu thức bậc nhất]] là biểu thức viết được dưới dạng $ax + b$, với $a$ và $b$ là các số. Ngay cả với biểu thức bậc nhất, một giá trị vẫn chưa đủ. @fig:sam-lines-meet biểu diễn $2x + 3$ và $x + 5$. Chúng bằng nhau tại $x = 2$, nơi cả hai đều bằng $7$, và không bằng nhau ở chỗ nào khác.

::: figure fig:sam-lines-meet {fig=s11-sam-lines-meet width=0.6}
Các điểm của $2x + 3$ và $x + 5$ nằm trên hai đường thẳng. Hai đường thẳng cắt nhau tại một điểm, $(2, 7)$. Ngoài $x = 2$, các giá trị đều khác nhau.
:::

Hai giá trị là đủ. Lý do như sau.

::: proposition prop:sam-two-values (Hai giá trị quyết định với biểu thức bậc nhất)
Cho $a$, $b$, $c$ và $d$ là các số. Giả sử $ax + b$ và $cx + d$ có cùng giá trị tại $x = 0$ và có cùng giá trị tại $x = 1$. Khi đó $a = c$ và $b = d$, nên hai biểu thức tương đương.
:::

::: proof
Tại $x = 0$, biểu thức thứ nhất bằng $a \cdot 0 + b = b$ và biểu thức thứ hai bằng $d$. Hai giá trị bằng nhau, nên $b = d$. Tại $x = 1$, các giá trị là $a + b$ và $c + d$. Hai giá trị bằng nhau, nên $a + b = c + d$. Vì $b = d$, ta bớt cùng một số ở hai vế và được $a = c$. Hai biểu thức có cùng hệ số và cùng hạng tử tự do, nên chúng là cùng một biểu thức. Chúng có cùng giá trị với mọi $x$.
:::

::: lean prop:sam-two-values
:::

@fig:sam-curve minh họa mệnh đề trên. Chỉ có một đường thẳng đi qua hai điểm. Hình vẽ không phải là chứng minh, nhưng nó cho thấy vì sao hai điểm xác định một đường thẳng.

::: figure fig:sam-curve {fig=s11-sam-curve width=0.5}
Đường thẳng $3x + 2$ và đường cong $x^2 + 2x + 2$ cùng đi qua $(0, 2)$ và $(1, 5)$. Sau $x = 1$, đường cong tách khỏi đường thẳng.
:::

::: example ex:sam-two-values (Phép thử hai giá trị)
$5(x - 1) + 2(3 - x)$ và $3x + 1$ có tương đương không?

Bước 1. Kiểm tra rằng cả hai đều là biểu thức bậc nhất. Khai triển biểu thức thứ nhất: $5x - 5 + 6 - 2x$. Nó chỉ có các hạng tử chứa $x$ và các hạng tử là số, nên nó là biểu thức bậc nhất.

Bước 2. Lấy $x = 0$. Biểu thức thứ nhất bằng $5 \cdot (-1) + 2 \cdot 3 = 1$. Biểu thức thứ hai bằng $1$.

Bước 3. Lấy $x = 1$. Biểu thức thứ nhất bằng $5 \cdot 0 + 2 \cdot 2 = 4$. Biểu thức thứ hai bằng $3 + 1 = 4$.

Bước 4. Cả hai giá trị đều bằng nhau, nên theo @prop:sam-two-values hai biểu thức tương đương. Nếu bạn [[simplify|thu gọn]] biểu thức thứ nhất, bạn cũng được $3x + 1$.
:::

Phép thử cần Bước 1. Nếu một biểu thức không phải bậc nhất thì hai giá trị không quyết định được gì.

::: example ex:sam-not-linear (Phép thử không đúng với bình phương)
@fig:sam-curve-table so sánh $3x + 2$ với $x^2 + 2x + 2$. Tại $x = 0$, cả hai đều bằng $2$. Tại $x = 1$, cả hai đều bằng $5$. Tại $x = 2$, biểu thức thứ nhất bằng $8$ còn biểu thức thứ hai bằng $10$. Biểu thức thứ hai có hạng tử $x^2$, nên nó không phải bậc nhất, và mệnh đề không áp dụng được.
:::

::: figure fig:sam-curve-table {fig=s11-sam-curve-table width=0.65}
$3x + 2$ và $x^2 + 2x + 2$ bằng nhau ở các cột có khung, tại $x = 0$ và $x = 1$. Các cột còn lại cho thấy chúng không tương đương.
:::

::: pitfall pit:sam-not-linear (Kiểm tra rằng các biểu thức là bậc nhất)
Trước khi dùng hai giá trị, hãy chắc chắn rằng cả hai biểu thức đều là bậc nhất. Hãy phá ngoặc và tìm xem có $x^2$, $x \cdot x$, hoặc $x$ ở mẫu số không. Nếu có, phép thử hai giá trị không chứng minh được gì. Hãy dùng một chứng minh bằng chữ hoặc tìm một phản ví dụ.
:::

::: remark rem:sam-any-two (Những cặp giá trị khác)
Hai giá trị $0$ và $1$ làm phép tính dễ dàng, nhưng hai số khác nhau bất kỳ đều dùng được. Trong @exr:sam-any-two-values, bạn chứng minh điều này cho $x = 2$ và $x = 5$.
:::

::: check chk:sam-linear
1. Dùng phép thử hai giá trị cho $4(x + 2) - x$ và $3x + 8$.
2. Hai biểu thức $2x + 1$ và $x + 3$ bằng nhau tại $x = 2$. Chúng có tương đương không?
3. Vì sao bạn không thể dùng phép thử hai giá trị cho $x^2$ và $x$?
:::

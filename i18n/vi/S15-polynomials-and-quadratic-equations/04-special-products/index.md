---
title: "Hằng đẳng thức đáng nhớ: $(a + b)^2$ và $(a + b)(a - b)$"
source: content/S15-polynomials-and-quadratic-equations/04-special-products/index.md
source_hash: "881cc889"
translator: agent
reviewed_by: ""
---

Bạn có thể tính nhẩm $51^2$ và $49 \cdot 51$ trong vài giây không? Đây là một cách. Hãy nghĩ về 51 như là $50 + 1$. Một hình vuông cạnh $50 + 1$ gồm một hình vuông cạnh 50, một hình vuông cạnh 1, và hai dải 50 nhân 1 (@fig:sp-opening). Vậy
$$ 51^2 = 2500 + 50 + 50 + 1 = 2601. $$
Với $49 \cdot 51$, hãy nghĩ về $(50 - 1)(50 + 1)$. Trong chương này ta chứng minh rằng tích này bằng $50^2 - 1^2 = 2499$.

::: figure fig:sp-opening {fig=s15-sp-opening width=0.55}
Một hình vuông cạnh $51 = 50 + 1$. Nó được chia thành một hình vuông $50 \cdot 50 = 2500$, hai dải $50 \cdot 1 = 50$, và một hình vuông nhỏ $1 \cdot 1 = 1$. Vậy $51^2 = 2601$.
:::

Những mẹo này không phải là mẹo: chúng là các quy tắc cho tích của hai đa thức có dạng đặc biệt. Các quy tắc này ngắn, đúng với mọi số, và quay lại ở hầu hết mọi trang trong phần còn lại của cuốn sách. Trong Chương 5, ta đọc chúng từ phải sang trái để phân tích các đa thức thành nhân tử. Trong Chương 7, bình phương của một tổng là cơ sở của phương pháp hoàn thành bình phương. Trong Chương 10, sự kiện một bình phương không bao giờ âm giúp tìm các giá trị lớn nhất và nhỏ nhất.

::: note {for=teachers}
Năm hằng đẳng thức của chương là các bình phương $(a \pm b)^2$, hiệu hai bình phương, các lập phương $(a \pm b)^3$ và tổng và hiệu hai lập phương. Mỗi hằng đẳng thức có một chứng minh bằng khai triển và một hình vẽ diện tích hoặc thể tích; các hình vẽ cần các độ dài dương, còn đại số thì không, nên ta đưa ra cả hai. Lỗi thường gặp của cả cuốn sách là $(a + b)^2 = a^2 + b^2$ (@pit:sp-square-sum). Hãy yêu cầu học sinh thử nó tại $a = b = 1$, và vẽ hình vuông. Mục 4 đưa ra bất đẳng thức đầu tiên của cuốn sách, $a^2 + b^2 \ge 2ab$, cùng với trường hợp dấu bằng; Chương 10 dùng nó cho các bài toán cực đại. Những học sinh thuộc lòng các hằng đẳng thức nhưng không dùng được chúng với $a = 3x$ hoặc $b = -\frac{1}{2}$ cần các ví dụ mẫu có phép thay thế.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. khai triển ngay $(a + b)^2$, $(a - b)^2$ và $(a + b)(a - b)$, và chứng minh các quy tắc này bằng đại số và bằng một hình vẽ;
2. dùng các quy tắc với các biểu thức bất kỳ ở vị trí của $a$ và $b$, như $3x$, $-y^2$ hoặc $\sqrt{2}$;
3. khai triển $(a + b)^3$ và $(a - b)^3$, và viết $a^3 + b^3$ và $a^3 - b^3$ thành tích;
4. tính nhẩm các tích và các bình phương của các số bằng các quy tắc;
5. chứng minh một hằng đẳng thức, và chứng minh rằng $a^2 + b^2 \ge 2ab$, dấu bằng xảy ra khi và chỉ khi $a = b$.

## Kiến thức cần có

Bạn cần phép nhân đa thức ở Chương 3: nhân mỗi hạng tử của đa thức này với mỗi hạng tử của đa thức kia, rồi thu gọn các hạng tử đồng dạng. Bạn cũng cần các [[laws-of-exponents|quy tắc tính lũy thừa]] ở Chương 1, các quy tắc về căn thức ở Chương 2, và diện tích của một hình chữ nhật và thể tích của một hình hộp.

---
title: Đường thẳng dưới dạng vectơ
source: content/S23-vectors-and-complex-numbers/04-lines/index.md
source_hash: "4c2cdd2a"
translator: agent
reviewed_by: ""
---

Một trạm radar theo dõi một con tàu. Cứ 10 phút, trạm lại đánh dấu vị trí của tàu trên một lưới ô vuông, mỗi ô ứng với 1 km. @fig:line-opening cho thấy các dấu từ 12:00 đến 12:40. Mỗi dấu nằm cách dấu trước đó 2 km về phía đông và 1 km về phía bắc. Vậy cứ mỗi 10 phút, tàu thực hiện cùng một dịch chuyển, đó là vectơ $\mathbf{d}$ có các thành phần 2 và 1. Một ngọn hải đăng đứng trên một mỏm đá tại $L$. Con tàu có đi qua gần mỏm đá không? Khi nào tàu ở gần mỏm đá nhất, và khi đó tàu cách mỏm đá bao xa?

::: figure fig:line-opening {fig=s23-line-opening width=0.7}
Vị trí của con tàu sau mỗi 10 phút. Mỗi dấu bằng dấu trước đó cộng với cùng một vectơ $\mathbf{d}$, nên các dấu nằm trên một đường thẳng. Ngọn hải đăng $L$ ở gần đường thẳng đó.
:::

Các dấu nằm trên một đường thẳng, và một dấu cùng với vectơ $\mathbf{d}$ xác định đường thẳng ấy. Bắt đầu từ dấu lúc 12:00 rồi cộng thêm $t$ lần $\mathbf{d}$. Với $t = 1, 2, 3$ bạn được các dấu tiếp theo, và với mọi số thực $t$ bạn được cả đường thẳng. Đây là dạng vectơ của một đường thẳng. Nó mô tả một đường thẳng bằng một điểm và một hướng, đồng thời cho biết tàu ở đâu tại mỗi thời điểm.

Trong chương này, ta viết đường thẳng dưới dạng này và dưới một dạng thứ hai, dùng một vectơ vuông góc với đường thẳng. Với hai dạng đó, ta tìm giao điểm của hai đường thẳng, góc giữa chúng, và khoảng cách từ một điểm đến một đường thẳng. Ở @sec:distance, ta trả lời các câu hỏi về con tàu.

## Mục tiêu

Học xong chương này, bạn có thể:

1. viết phương trình vectơ và phương trình tham số của đường thẳng đi qua một điểm theo một hướng cho trước, hoặc đi qua hai điểm;
2. chuyển một đường thẳng từ dạng vectơ sang phương trình $n_1 x + n_2 y = c$ với một vectơ pháp tuyến, và chuyển ngược lại;
3. tìm góc giữa hai đường thẳng, và xác định hai đường thẳng có song song hay vuông góc với nhau không;
4. tìm giao điểm của hai đường thẳng, hoặc chỉ ra rằng chúng không cắt nhau;
5. tìm điểm của một đường thẳng gần một điểm cho trước nhất, và khoảng cách từ một điểm đến một đường thẳng.

## Kiến thức cần có

Từ Chương 1, bạn cần tổng và bội của vectơ, và cách kiểm tra các điểm thẳng hàng. Từ Chương 2, bạn cần thành phần và vectơ vị trí. Từ Chương 3, bạn cần tích vô hướng, cách kiểm tra hai vectơ vuông góc và góc giữa hai vectơ. Bạn cũng cần phương trình $y = mx + k$ của đường thẳng từ các tập đại số.

::: note {for=teachers}
Học sinh biết đường thẳng như đồ thị $y = mx + k$. Chương này đưa ra hai cách mô tả khác: bằng một điểm và một vectơ chỉ phương, và bằng một điểm và một vectơ pháp tuyến. Dạng vectơ cũng bao gồm các đường thẳng đứng, và đó là dạng được mang sang không gian ở Chương 5. Lỗi thường gặp nhất là đọc các số của $3x + 4y = 12$ như một hướng thay vì một pháp tuyến (@pit:line-normal-not-direction). Lỗi thường gặp thứ hai là dùng cùng một chữ cho tham số của hai đường thẳng khác nhau (@pit:line-same-parameter). Con tàu ở đầu chương xuất hiện lại trong mỗi mục; cả lớp có thể theo dõi nó trên giấy kẻ ô. Mục 1 và Mục 2 mỗi mục vừa một tiết học. Mục 4 chứng minh công thức khoảng cách; nên dành trọn một tiết cho mục này, vì Chương 5 lặp lại chứng minh đó trong không gian.
:::

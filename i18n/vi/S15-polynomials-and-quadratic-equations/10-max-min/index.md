---
title: "Cao nhất và thấp nhất: bài toán giá trị lớn nhất và giá trị nhỏ nhất"
source: content/S15-polynomials-and-quadratic-equations/10-max-min/index.md
source_hash: "8f503d23"
translator: agent
reviewed_by: ""
---

Một bác nông dân có 40 m hàng rào. Bác muốn làm một chuồng hình chữ nhật cho đàn dê, dựa vào tường của một nhà kho. Bức tường là một cạnh của chuồng, nên hàng rào làm ba cạnh còn lại (@fig:mm-opening). Hình dạng nào cho đàn dê nhiều chỗ nhất?

::: figure fig:mm-opening {fig=s15-mm-opening width=0.8}
Một chuồng hình chữ nhật dựa vào một bức tường dài. Hàng rào dài 40 m làm hai cạnh có chiều rộng $x$ và một cạnh có chiều dài $40 - 2x$.
:::

Gọi chiều rộng của hai cạnh vuông góc với tường là $x$ mét. Khi đó cạnh song song với tường có chiều dài $40 - 2x$ mét, và diện tích là $x(40 - 2x)$ mét vuông. Ta thử vài giá trị:

| chiều rộng $x$ (m) | 5 | 8 | 10 | 12 | 15 |
|---|---|---|---|---|---|
| chiều dài $40 - 2x$ (m) | 30 | 24 | 20 | 16 | 10 |
| diện tích (m$^2$) | 150 | 192 | 200 | 192 | 150 |

Diện tích tăng lên rồi lại giảm xuống, và bảng đối xứng qua $x = 10$. Chiều rộng tốt nhất có vẻ là 10 m. Nhưng một bảng không thể cho thấy rằng không có chiều rộng nào khác, chẳng hạn 9.9 m hay 10.3 m, cho diện tích lớn hơn. Trong chương này ta chứng minh những câu trả lời như vậy. Diện tích là một hàm số bậc hai của $x$, và giá trị lớn nhất của nó nằm ở đỉnh của parabol.

::: note {for=teachers}
Mục 1 định nghĩa giá trị lớn nhất và giá trị nhỏ nhất của một hàm số và tìm chúng cho mọi hàm số bậc hai từ dạng đỉnh. Các mục 2 đến 4 áp dụng điều này cho hàng rào và diện tích, cho một quả bóng được ném lên và cho giá bán tốt nhất. Mục 5 giới hạn $x$ trên một đoạn, khi đó đỉnh có thể nằm ngoài các giá trị cho phép. Mỗi bài toán có cùng ba bước: chọn biến và các giá trị cho phép của nó, viết đại lượng dưới dạng một hàm số bậc hai, và đọc câu trả lời từ đỉnh. Học sinh thường cho vị trí của giá trị lớn nhất khi câu hỏi hỏi giá trị, hoặc cho giá trị khi câu hỏi hỏi vị trí. Hãy yêu cầu cả hai trong mỗi câu trả lời.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tìm giá trị lớn nhất hoặc giá trị nhỏ nhất của một hàm số bậc hai, và giá trị $x$ tại đó nó đạt được;
2. chứng minh rằng trong mọi hình chữ nhật có cùng chu vi, hình vuông có diện tích lớn nhất, và rằng trung bình cộng của hai số dương không nhỏ hơn căn bậc hai của tích của chúng;
3. tìm điểm cao nhất và thời gian bay của một quả bóng được ném lên;
4. tìm giá bán tốt nhất khi số lượng bán được phụ thuộc vào giá;
5. tìm giá trị lớn nhất và giá trị nhỏ nhất của một hàm số bậc hai trên một đoạn.

## Kiến thức cần có

Từ Chương 7 bạn cần dạng hoàn thành bình phương $a(x - h)^2 + k$ và giá trị nhỏ nhất của một bình phương (@prop:cs-least). Từ Chương 8 bạn cần công thức nghiệm. Từ Chương 9 bạn cần đỉnh $\left(-\frac{b}{2a}, -\frac{D}{4a}\right)$ của một parabol (@thm:par-vertex) và trục đối xứng nằm chính giữa hai nghiệm (@prop:par-factored-axis).

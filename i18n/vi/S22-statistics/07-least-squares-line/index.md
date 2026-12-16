---
title: "Đường thẳng bình phương tối thiểu"
source: content/S22-statistics/07-least-squares-line/index.md
source_hash: "d25c5b83"
translator: agent
reviewed_by: ""
---

Cửa hàng của Chương 6 bán được nhiều đồ uống lạnh hơn vào những ngày nóng hơn, với tương quan $r = 0.97$. Chủ cửa hàng muốn biết nên đặt bao nhiêu đồ uống cho ngày mai, khi dự báo thời tiết nói trời 30 độ. Trong S14, ta đã kẻ một đường xu hướng bằng mắt. Hai người kẻ hai đường khác nhau và nhận được hai câu trả lời khác nhau. Đường nào là tốt nhất, và tốt nhất theo nghĩa nào?

::: figure fig:lsl-opening {fig=s22-lsl-opening width=0.6}
12 ngày giả định của Chương 6 với đường thẳng bình phương tối thiểu. Mỗi đoạn thẳng đứng nối một điểm với đường thẳng. Độ dài của nó, kèm theo dấu, là phần dư của điểm đó.
:::

Chương này trả lời câu hỏi đó. Với mỗi đường thẳng, ta đo khoảng cách theo chiều dọc từ các điểm đến nó, bình phương chúng lên và cộng các bình phương lại. Đường thẳng tốt nhất làm cho tổng này nhỏ nhất có thể. Ta tìm nó bằng cách hoàn thành bình phương, như trong S15, và không cần đến giải tích. Đường thẳng trong @fig:lsl-opening là đường thẳng tốt nhất này. Nó dự đoán khoảng 150 đồ uống cho một ngày 30 độ.

::: note {for=teachers}
Mục 1 định nghĩa các phần dư và tổng bình phương phần dư, và chứng minh rằng đường nằm ngang tốt nhất là trung bình. Mục 2 tìm đường thẳng bình phương tối thiểu: hệ số góc của nó là $r \frac{\sigma_y}{\sigma_x}$, và nó đi qua điểm trung bình. Mục 3 giải thích hiệu ứng hồi quy, mà Galton đã tìm ra trong chiều cao của cha mẹ và con cái. Mục 4 chứng minh rằng đường thẳng để lại phần $1 - r^2$ của phương sai của $y$ không được giải thích, và dùng biểu đồ phần dư để đánh giá dạng. Mục 5 bàn về dự đoán, ngoại suy và đường thẳng thứ hai để dự đoán $x$ từ $y$. Học sinh thường nghĩ rằng đường thẳng tốt nhất làm cho tổng các phần dư nhỏ nhất có thể. Hãy yêu cầu các em tìm vài đường thẳng có tổng bằng 0.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. tìm các phần dư và tổng bình phương phần dư của một đường thẳng, và chứng minh rằng hằng số tốt nhất là trung bình;
2. chứng minh rằng đường thẳng bình phương tối thiểu có hệ số góc $r \frac{\sigma_y}{\sigma_x}$ và đi qua điểm trung bình, và tính được nó;
3. giải thích hiệu ứng hồi quy bằng điểm z và nhận ra ngụy biện hồi quy;
4. dùng $r^2$ và độ lệch chuẩn của các phần dư để nói đường thẳng khớp tốt đến mức nào, và đọc một biểu đồ phần dư;
5. dự đoán bằng đường thẳng, và nhận biết khi nào một dự đoán là một phép ngoại suy;
6. phân biệt đường thẳng để dự đoán $y$ từ $x$ với đường thẳng để dự đoán $x$ từ $y$.

## Bạn cần gì

Từ Chương 6, bạn cần hệ số tương quan $r$ (@def:crr-r), công thức thứ hai của nó (@prop:crr-formula) và miền giá trị của nó (@thm:crr-range). Từ Chương 5, bạn cần các điểm z (@def:zsc-score). Từ S14, bạn cần [[trend-line|đường xu hướng]] và sai số của một đường thẳng (@prop:trd-means). Từ S15, bạn cần phép hoàn thành bình phương (@thm:cs-complete) và giá trị nhỏ nhất của $a(x - h)^2 + k$ (@prop:cs-least). Từ S20, bạn cần các quy tắc về tổng (@prop:sig-constant, @prop:sig-factor, @prop:sig-add).

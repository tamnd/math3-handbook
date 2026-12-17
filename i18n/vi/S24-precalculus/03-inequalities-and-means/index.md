---
title: "Bất đẳng thức: giá trị tuyệt đối và bất đẳng thức giữa các trung bình"
source: content/S24-precalculus/03-inequalities-and-means/index.md
source_hash: "9f7be742"
translator: agent
reviewed_by: ""
---

Một sợi dây dài 20 mét căng thành một hình chữ nhật trên mặt đất. Nếu các cạnh là 1 và 9 thì diện tích là 9 mét vuông. Với các cạnh 2 và 8 nó là 16, với 3 và 7 là 21, với 4 và 6 là 24, và với 5 và 5 là 25. Diện tích lớn dần khi tiến về hình vuông. Nhưng các cạnh không nhất thiết là số tự nhiên. Liệu các cạnh 4.9 và 5.1, hay những cạnh nào đó chưa ai thử, có thể cho diện tích lớn hơn 25 không? Một bảng số không giải quyết được câu hỏi này, vì có vô số hình chữ nhật. Ta cần một chứng minh đúng cho tất cả chúng cùng một lúc.

::: figure fig:ieq-opening {fig=s24-ieq-opening width=0.95}
Các hình chữ nhật có chu vi 20. Bên trái: các hình chữ nhật 2 nhân 8, 5 nhân 5 và 8 nhân 2 vẽ từ cùng một góc. Các góc đối diện của chúng nằm trên đường thẳng $x + y = 10$, và hình vuông (tô bóng) có diện tích 25. Bên phải: diện tích $A = x(10 - x)$ theo cạnh $x$. Các chấm là những hình chữ nhật có cạnh nguyên, và đỉnh của đường cong nằm tại $(5, 25)$.
:::

@fig:ieq-opening trình bày câu hỏi theo hai cách. Chương này chứng minh rằng không hình chữ nhật nào có chu vi 20 vượt được hình vuông, và còn chứng minh nhiều hơn thế. Một bất đẳng thức là một khẳng định về vô số số cùng một lúc, và chương này tập hợp các công cụ để chứng minh những khẳng định như vậy: các quy tắc về thứ tự, giá trị tuyệt đối, bất đẳng thức tam giác và bất đẳng thức giữa các trung bình. Trong các Chương 8 đến 12, những công cụ này cho biết một số gần mục tiêu của nó đến mức nào, và đó chính là ngôn ngữ của giải tích.

::: note {for=teachers}
@sec:ieq-rules chứng minh các quy tắc về thứ tự từ một ý duy nhất, rằng $a < b$ nghĩa là $b - a > 0$, và dùng chúng để ước lượng tổng, hiệu, tích và thương. @sec:ieq-absolute đọc $|x - a| < r$ như một khoảng cách và giải các bất phương trình có một hoặc hai giá trị tuyệt đối. @sec:ieq-triangle chứng minh $|a + b| \le |a| + |b|$ và dùng nó để chặn $|x^2 - 4|$ khi $x$ gần 2, ước lượng đầu tiên thuộc loại mà giới hạn cần đến. @sec:ieq-am-gm chứng minh bất đẳng thức giữa các trung bình cho hai, ba và bốn số, với hai hình vẽ. @sec:ieq-optimize tìm chiếc hộp lớn nhất, chiếc lon rẻ nhất và hàng rào ngắn nhất mà không cần đồ thị. Các lỗi thường gặp là trừ hai bất đẳng thức cho nhau và nhân với một biểu thức chưa biết dấu. Học sinh cũng viết $-2 > x + 1 > 2$ cho một bất phương trình tách thành hai phần, và dùng bất đẳng thức giữa các trung bình khi tích không phải là hằng số. Mỗi lần hãy hỏi học sinh về trường hợp dấu bằng: nó cho thấy một cận có đạt được hay không.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. chứng minh các quy tắc cộng, nhân, bình phương và nghịch đảo bất đẳng thức, và dùng chúng để ước lượng một biểu thức;
2. giải các bất phương trình có một hoặc hai giá trị tuyệt đối, và viết một khoảng dưới dạng $|x - c| \le r$;
3. chứng minh bất đẳng thức tam giác $|a + b| \le |a| + |b|$ và dạng ngược của nó, và dùng chúng để chặn một biểu thức ở gần một điểm;
4. chứng minh bất đẳng thức giữa các trung bình cho hai, ba và bốn số, và cho biết khi nào dấu bằng xảy ra;
5. tìm giá trị lớn nhất hay nhỏ nhất của một đại lượng bằng bất đẳng thức giữa các trung bình, mà không cần đồ thị.

## Kiến thức cần có

Từ S11, bạn cần [[inequality|bất phương trình]], [[linear-inequality|bất phương trình bậc nhất]] và [[double-inequality|bất phương trình kép]]. Từ S10, bạn cần [[absolute-value-as-distance|giá trị tuyệt đối]] như một khoảng cách, và từ S12, [[square-root|căn bậc hai]] và [[triangle-inequality|bất đẳng thức tam giác]] cho các cạnh của một tam giác. Từ S15, bạn cần các bài toán hàng rào của @sec:mm-fences. Từ S17, bạn cần [[absolute-value-function|hàm số giá trị tuyệt đối]], các [[interval-of-numbers|khoảng]], [[sign-chart|bảng xét dấu]], [[equivalent-inequalities|bất phương trình tương đương]] và [[geometric-mean|trung bình nhân]]. Từ @sec:new-from-old, bạn cần tổng $x + \frac{1}{x}$ của @sec:nfo-sums-products.

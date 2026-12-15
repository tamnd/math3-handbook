---
title: "Bảng xét dấu: giải bất phương trình"
source: content/S17-functions-and-graphs/12-sign-charts/index.md
source_hash: "c630e0e9"
translator: agent
reviewed_by: ""
---

Với những số $x$ nào thì
$$ x^3 - 2x^2 - 5x + 6 > 0? $$
Ta có thể thử vài số. Tại $x = 0$ giá trị là 6, tại $x = 2$ là $-4$, và tại $x = 4$ là 18. Nhưng vài lần thử không cho biết điều gì xảy ra giữa các điểm đã thử. Lối ra là phân tích thành nhân tử. Theo định lí về nghiệm và nhân tử của Chương 8,
$$ x^3 - 2x^2 - 5x + 6 = (x + 2)(x - 1)(x - 3). $$
Mỗi nhân tử chỉ đổi dấu tại một điểm. Vì vậy ba điểm $-2$, 1 và 3 chia trục số thành bốn khoảng, và trên mỗi khoảng dấu của tích không thể thay đổi. Đáp số là $-2 < x < 1$ hoặc $x > 3$, như trong @fig:sgn-opening.

::: figure fig:sgn-opening {fig=s17-sgn-opening width=0.8}
Đồ thị của $y = x^3 - 2x^2 - 5x + 6 = (x + 2)(x - 1)(x - 3)$. Những phần đồ thị nằm trên trục $x$ có màu thứ nhất, và những phần nằm dưới trục có màu xám. Các đoạn đậm trên trục $x$ biểu diễn nghiệm $-2 < x < 1$ hoặc $x > 3$ của bất phương trình.
:::

Chương này biến ý tưởng đó thành một phương pháp, bảng xét dấu. Phương pháp dùng được cho các bất phương trình chứa đa thức và chứa phân thức. Nếu cẩn thận, nó cũng dùng được cho các bất phương trình chứa giá trị tuyệt đối và căn bậc hai. Ở cuối chương ta dùng nó để tìm tập xác định tự nhiên và để so sánh hai đồ thị. Ta cũng tìm cái hộp lớn nhất có thể gấp từ một tấm bìa, mà không cần đồ thị và không cần giải tích.

::: note {for=teachers}
Chương này có một kết quả trung tâm, @thm:sgn-constant: một tích các nhân tử bậc nhất giữ nguyên dấu giữa hai nghiệm liền nhau. Mục 1 chứng minh nó từ quy tắc dấu của một tích (@prop:sgn-product) và xây dựng bảng xét dấu. Mục 2 thêm các lũy thừa của nhân tử (@thm:sgn-multiplicity) và các nhân tử bậc hai vô nghiệm (@prop:sgn-no-root). Mục 3 đưa một thương về một tích (@prop:sgn-quotient). Mục 4 nghiên cứu khi nào việc bình phương giữ nguyên tập nghiệm (@prop:sgn-square, @prop:sgn-sqrt). Mục 5 gồm các ứng dụng, với một chứng minh về thể tích lớn nhất của một cái hộp. Các lỗi thường gặp là nhân tử dạng $r - x$ (@pit:sgn-reversed-factor), bỏ sót một nghiệm cô lập (@pit:sgn-lost-point), nhân với một biểu thức chưa biết dấu (@pit:sgn-multiply), và bình phương một vế có thể âm (@pit:sgn-squaring). Không cần Chương 10 và Chương 11: chương này tự chứng minh mọi sự kiện về dấu mà nó dùng.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tìm dấu của một tích hoặc một thương từ dấu của các nhân tử, và chứng minh rằng một tích các nhân tử bậc nhất giữ nguyên dấu giữa các nghiệm của nó;
2. lập bảng xét dấu và đọc nghiệm của một bất phương trình từ bảng;
3. giải các bất phương trình đa thức, có nghiệm lặp lại và có nhân tử bậc hai vô nghiệm;
4. giải các bất phương trình phân thức mà không nhân với một biểu thức chưa biết dấu;
5. giải các bất phương trình chứa giá trị tuyệt đối và căn bậc hai, bằng cách chia trường hợp hoặc bằng cách bình phương khi cả hai vế đều không âm;
6. dùng bảng xét dấu để tìm tập xác định tự nhiên, so sánh các đồ thị, và trả lời các câu hỏi về cái hộp và hàng rào.

## Kiến thức cần có

Bạn cần [[inequality|bất phương trình]] từ S11 và các phép biến đổi giữ nguyên hoặc làm đổi chiều bất đẳng thức (@prop:ine-moves). Bạn cần [[interval-of-numbers|khoảng]] và kí hiệu của chúng (@def:dom-interval), cùng [[natural-domain|tập xác định tự nhiên]] của một công thức (@def:dom-natural), từ Chương 1. Chương 1 cũng đã tìm dấu của $(x - a)(x - b)$ (@prop:dom-two-factors); chương này làm điều tương tự cho số nhân tử bất kì. Bạn cần định lí về nghiệm và nhân tử (@thm:rft-factor) và định lí về nghiệm hữu tỉ (@thm:rrt-rational-root) để phân tích một đa thức thành nhân tử. Từ S15 bạn cần [[discriminant|biệt thức]] và sự kiện rằng một tam thức bậc hai có biệt thức âm thì cùng dấu với hệ số cao nhất của nó (@prop:par-sign). Từ Chương 4 bạn cần [[absolute-value-function|giá trị tuyệt đối]] (@prop:abs-cases, @prop:abs-basic).

Chương 10 cho thấy đồ thị của một đa thức cắt hay tiếp xúc với trục $x$ tại một nghiệm như thế nào (@thm:pgr-cross-touch), và lập những bảng xét dấu đầu tiên cho đa thức (@thm:pgr-sign-between). Chương 11 vẽ đồ thị của các thương hai đa thức. Hai chương này cho hình ảnh minh họa nhiều kết quả của chương này, nhưng các chứng minh ở đây không dùng đến chúng.

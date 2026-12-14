---
title: Ghi chú
source: content/S23-vectors-and-complex-numbers/01-arrows-that-add/notes.md
source_hash: "59187359"
translator: agent
reviewed_by: ""
---

## Lịch sử

Quy tắc hình bình hành còn có trước cả từ “vectơ”. Isaac Newton đã phát biểu nó cho các lực trong cuốn *Principia* năm 1687, như hệ quả thứ nhất của các định luật chuyển động. Một vật bị hai lực cùng lúc tác động sẽ chuyển động dọc theo đường chéo của hình bình hành dựng trên hai lực đó [@crowe1967]. Trong hai thế kỷ sau Newton, người ta cộng các lực, các vận tốc và các dịch chuyển bằng quy tắc này, nhưng chưa ai viết chúng thành những đại lượng riêng.

Giusto Bellavitis đã đi bước đó ở Ý vào những năm 1830. Ông gọi hai đoạn thẳng là “đẳng thế” (equipollent) khi chúng song song, dài bằng nhau và cùng hướng, đó chính là @def:vector-of-segment của chúng ta, và ông tính toán với các quan hệ đẳng thế như với các phương trình [@crowe1967]. Năm 1844, Hermann Grassmann công bố một lý thuyết về tổng của các đoạn thẳng có hướng trong không gian với số chiều bất kỳ, mà khi đó ít người đọc hiểu được [@crowe1967]. William Rowan Hamilton đưa ra từ “vectơ” (vector) vào những năm 1840, trong công trình về quaternion của ông [@crowe1967]. Từ này bắt nguồn từ tiếng Latin *vehere*, nghĩa là mang, chở: một vectơ chở một điểm đến một điểm khác, đúng như trong chương này. Đại số vectơ mà vật lý và kỹ thuật dùng ngày nay được Josiah Willard Gibbs và Oliver Heaviside định hình vào những năm 1880 [@crowe1967].

Định lý nói rằng ba đường trung tuyến của một tam giác cắt nhau tại một điểm có từ rất lâu trước khi có vectơ; @thm:medians-meet cho một chứng minh ngắn bằng vectơ. @exr:ceva-vectors dẫn đến định lý Ceva về ba đường thẳng đi qua ba đỉnh của một tam giác, mà bạn có thể đọc thêm cùng một chứng minh bằng diện tích trong [@coxeter1967, Mục 1.2].

## Đi tiếp từ đây

Trong chương sau, ta đặt một lưới tọa độ lên mặt phẳng, và mỗi vectơ trở thành một cặp số, gọi là các thành phần của nó. Khi đó tổng và bội của vectơ trở thành tổng và bội của các số, và các chứng minh của chương này trở thành các phép tính. Trong @thm:two-directions, hai hướng có thể là một cặp vectơ bất kỳ không cùng phương. Sự tự do này xuất hiện lại trong A1 Đại số tuyến tính, nơi một vectơ có thể được viết trong nhiều hệ tọa độ, mỗi hệ ứng với một cách chọn các hướng.

Các quy tắc trong @thm:addition-rules và @prop:multiple-rules chính là các quy tắc mà A1 Đại số tuyến tính lấy làm định nghĩa của không gian vectơ. Ở đó, các bộ số, các đa thức và các hàm số cũng là vectơ, vì chúng tuân theo cùng những quy tắc đó.

Thư viện Lean của cuốn sách giữ sự phân biệt giữa điểm và vectơ mà @pit:vector-has-no-place nhấn mạnh. Ở đó, mặt phẳng là một tập hợp các điểm, các vectơ tác động lên nó bằng các dịch chuyển, và $\overrightarrow{AB}$ được viết thành hiệu của hai điểm. Các nhà toán học gọi một tập hợp điểm như vậy cùng với các dịch chuyển của nó là một không gian afin.

## Sách khác

Strang và Herman [@strang2016, Mục 2.1] trình bày vectơ trong mặt phẳng với nhiều ví dụ có lời giải lấy từ vật lý. Rusczyk [@rusczyk2009] có một chương gồm các bài toán vectơ ở mức thi học sinh giỏi. Hefferon [@hefferon2020, Chương One, Mục II] nối các mũi tên với các bộ số và dẫn sang đại số tuyến tính. Coxeter và Greitzer [@coxeter1967] chứng minh các tính chất cổ điển của tam giác mà không dùng vectơ, và so sánh các chứng minh của họ với các chứng minh của chúng ta là một bài tập tốt.

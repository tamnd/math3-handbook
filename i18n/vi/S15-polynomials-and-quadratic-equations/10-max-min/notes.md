---
title: "Ghi chú"
source: content/S15-polynomials-and-quadratic-equations/10-max-min/notes.md
source_hash: "a1d872e2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài toán giá trị lớn nhất cổ nhất trong chương này nằm trong bộ Cơ sở của Euclid, viết vào khoảng năm 300 trước Công nguyên. Trong Quyển VI, Mệnh đề 27, Euclid so sánh các hình mà ta có thể dựng trên một phần của một đoạn thẳng. Hình vuông dựng trên nửa đoạn thẳng là hình chữ nhật lớn nhất thuộc loại này [@joyce1996vi27]. Theo cách nói của ta: trong mọi tích $x(s - x)$, tích $\frac{s}{2} \cdot \frac{s}{2}$ là lớn nhất. @exr:mm-euclid chứng minh điều này bằng các phương pháp của chương này. Euclid không có chữ cái để chỉ số và không có đồ thị. Ông so sánh diện tích của các hình.

Pierre de Fermat, một luật sư ở Pháp, chuyển tới Bordeaux vào nửa sau những năm 1620, và ở đó ông đã có những công trình quan trọng về giá trị lớn nhất và giá trị nhỏ nhất. Sau đó văn bản của ông Method for determining Maxima and Minima and Tangents to Curved Lines (Phương pháp xác định cực đại, cực tiểu và tiếp tuyến của các đường cong) được gửi tới các nhà toán học ở Paris. René Descartes đã công kích phương pháp này, và Descartes đề nghị Desargues làm người thẩm định. Fermat được chứng minh là đúng, và Descartes đã thừa nhận điều đó [@oconnor2002f]. Ý tưởng của Fermat dùng được cho nhiều hàm số, không chỉ cho hàm số bậc hai. Đó là một bước đầu tiên hướng tới đạo hàm của giải tích.

## Kiến thức này dẫn tới đâu

Đỉnh của một parabol là nơi đồ thị nằm ngang trong một khoảnh khắc. Giải tích (tập N1) làm cho điều này chính xác bằng đạo hàm: tại một giá trị lớn nhất hoặc nhỏ nhất ở bên trong một đoạn, đạo hàm bằng 0. Với $ax^2 + bx + c$ đạo hàm là $2ax + b$, và nó bằng 0 tại $x = -\frac{b}{2a}$. Đây chính là đỉnh của ta.

Bất đẳng thức của @prop:mm-mean là trường hợp hai số của một bất đẳng thức tổng quát giữa trung bình cộng và căn của một tích, cho một số lượng số dương bất kì. Bất đẳng thức của @exr:mm-cauchy cũng có một dạng tổng quát, cho một số lượng cặp số bất kì. Chương 12 lại dùng biệt thức: một đường thẳng và một parabol cắt nhau tại hai điểm, một điểm, hoặc không có điểm nào.

## Sách tham khảo

Gelfand và Shen [@gelfand1993] tìm giá trị nhỏ nhất của một hàm số bậc hai bằng cách hoàn thành bình phương và dùng nó trong một số bài toán. Rusczyk [@rusczyk2007] xét giá trị lớn nhất và nhỏ nhất của hàm số bậc hai cùng với bất đẳng thức của @prop:mm-mean. Jacobs [@jacobs1979] cho các bài toán về hàng rào, vật được ném lên và giá bán. Sách lớp 9 của Nhật Bản [@kodaira1992b] nghiên cứu hàm số $y = ax^2$ và sự thay đổi các giá trị của nó.

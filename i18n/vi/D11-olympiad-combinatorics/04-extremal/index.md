---
title: "Nguyên lý cực hạn"
source: content/D11-olympiad-combinatorics/04-extremal/index.md
source_hash: "08591f44"
translator: agent
reviewed_by: ""
---

Bảy điểm trong @fig:xtr-opening tạo ra chín đường thẳng. Sáu đường chứa ba điểm, và ba đường chỉ chứa hai điểm. Năm 1893, J. J. Sylvester hỏi liệu điều này có luôn xảy ra không: nếu hữu hạn điểm không cùng nằm trên một đường thẳng, có luôn tồn tại một đường thẳng đi qua đúng hai điểm trong số đó không? Câu trả lời là có. Chứng minh ngắn nhất tìm ra đường thẳng đó mà không cần dò tìm. Trong mọi cặp gồm một điểm và một đường thẳng đi qua hai điểm khác, lấy cặp có khoảng cách nhỏ nhất. Đường thẳng đó chứa đúng hai điểm.

::: figure fig:xtr-opening {fig=d11-xtr-opening}
Các đỉnh của một tam giác, trung điểm các cạnh của nó và trọng tâm $P$. Sáu đường liền mỗi đường chứa ba điểm, và ba đường nét đứt chứa hai điểm. Trong mọi cặp gồm một điểm và một đường thẳng không đi qua nó, $P$ và đường đậm $\ell$ là gần nhau nhất, và $\ell$ chứa đúng hai điểm.
:::

Đây là phương pháp của chương. Để chứng minh một đối tượng tồn tại, hoặc một cấu hình là không thể, hãy chọn một đối tượng làm cho một đại lượng nào đó lớn nhất hoặc nhỏ nhất có thể, và xem lựa chọn đó cho ta điều gì. Việc chọn là khả thi khi đại lượng nhận hữu hạn giá trị, hoặc nhận giá trị trong các số tự nhiên. Khi đó một lập luận nhỏ cho thấy đối tượng cực hạn có tính chất ta muốn, vì nếu không sẽ có một đối tượng tốt hơn.

Mục 1 phát biểu phương pháp và thử nó trên các con số. Mục 2 lấy một đường đi dài nhất trong một đồ thị và tìm ra các chu trình dài. Mục 3 lấy một cặp điểm gần nhau nhất, và chứng minh định lý Sylvester và Gallai. Mục 4 lấy một phản ví dụ nhỏ nhất, và biến nó thành một phép lùi vô hạn, với Bài 6 của kỳ thi Olympic năm 1988. Mục 5 lấy cách sắp xếp làm cho một tổng nhỏ nhất, và nối các điểm đỏ và xanh bằng các đoạn thẳng không cắt nhau. Chứng minh cuối cùng cũng cho một quá trình, và đơn biến của Chương 3 quay trở lại.

## Mục tiêu

Học xong chương này, bạn có thể:

- chọn một đối tượng cực hạn cho một bài toán, và nói vì sao nó tồn tại;
- dùng một đường đi dài nhất, một đỉnh có bậc lớn nhất và một cặp điểm gần nhau nhất trong các chứng minh;
- chứng minh định lý Sylvester-Gallai bằng lập luận của Kelly;
- chứng minh một mệnh đề về số tự nhiên bằng một phản ví dụ nhỏ nhất hoặc bằng một phép lùi vô hạn, bao gồm phép lùi của IMO 1988, Bài 6;
- cải thiện một cách sắp xếp bằng một thay đổi cục bộ, và kết luận rằng cách sắp xếp tốt nhất không có khiếm khuyết, như trong Putnam 1979, Bài A4.

## Kiến thức cần có

Bạn cần [[well-ordering-principle|nguyên lý sắp thứ tự tốt]] và [[least-element|phần tử nhỏ nhất]] của một tập số tự nhiên từ F1 Chương 7, [[proof-by-contradiction|chứng minh bằng phản chứng]] và [[irrational-number|số vô tỉ]], cả hai từ F1 Chương 3. Từ D1 bạn cần [[graph-path|đường đi]], [[graph-cycle|chu trình]] và [[vertex-degree|bậc]] của một đỉnh, từ Chương 9 và 10. Từ Chương 3 của cuốn sách này bạn cần [[monovariant|đơn biến]], cho Mục 5.

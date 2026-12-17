---
title: Đôi lời với giáo viên và cha mẹ
source: content/S21-counting-and-probability/00-front/03-s21-for-teachers.md
source_hash: "c5bc1623"
translator: agent
reviewed_by: ""
---

Cuốn sách này dành cho học sinh lớp 11 và lớp 12, khoảng 16 đến 18 tuổi. Nó tiếp nối S20. Học sinh đã biết tính với phân số và phần trăm, khai triển và phân tích đa thức thành nhân tử, tính một tổng hữu hạn viết bằng ký hiệu sigma, và chứng minh một phát biểu bằng quy nạp. Từ S13, các em đã biết xác suất với một vài kết quả đồng khả năng, sơ đồ cây và bảng cho phép thử hai giai đoạn, và giá trị kỳ vọng của một trò chơi.

## Cuốn sách dạy gì

Cuốn sách có hai nửa. Chương 1 đến Chương 6 dạy phép đếm. Các chương này bắt đầu từ quy tắc nhân và quy tắc cộng, rồi xây dựng hoán vị, chỉnh hợp, tổ hợp, tam giác Pascal, định lý nhị thức và nguyên lý bao hàm và loại trừ. Chương 7 đến Chương 12 dùng các số đếm cho xác suất. Các chương này định nghĩa xác suất có điều kiện và tính độc lập, chứng minh công thức Bayes, và kết thúc với biến ngẫu nhiên, giá trị kỳ vọng, phương sai và phân phối nhị thức.

Cuốn sách xây dựng phép đếm như nghệ thuật tìm một phép ghép tốt. Để đếm một tập hợp, hãy tìm một tập hợp khác có cùng số phần tử nhưng dễ đếm hơn, rồi ghép hai tập hợp với nhau theo kiểu một đối một. Một cách chọn 3 người trong 10 người ứng với một xâu gồm 10 chữ cái, trong đó có ba chữ Y và bảy chữ N. Một đường đi trên lưới ứng với một xâu gồm các bước sang phải và các bước đi lên. Cuốn sách xây dựng xác suất với xác suất có điều kiện là công cụ chính. Công thức nhân xác suất, công thức xác suất toàn phần, tính độc lập và công thức Bayes đều đến từ một định nghĩa duy nhất $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$.

Khi học xong cuốn sách, học sinh đếm được các cách sắp xếp và các cách chọn đồ vật, khai triển được $(a + b)^n$ bằng định lý nhị thức, và tính được xác suất bằng xác suất có điều kiện, công thức Bayes và phân phối nhị thức.

## Chứng minh ở trình độ này

Mỗi phát biểu trong sách đều có chứng minh đầy đủ. Phần lớn chứng minh trong Chương 1 đến Chương 6 đếm một tập hợp theo hai cách, hoặc ghép hai tập hợp theo kiểu một đối một. Chẳng hạn, quy tắc Pascal suy ra khi ta chia các cách chọn $k$ đồ vật từ $n + 1$ đồ vật theo việc chúng có chứa một đồ vật cố định hay không. Sách cũng đưa ra các chứng minh bằng đại số, để học sinh thấy cả hai cách chứng minh cho cùng một kết quả. Phép quy nạp từ S20 chứng minh định lý nhị thức và một số quy luật của tam giác Pascal.

Xác suất trong sách là xác suất hữu hạn. Không gian mẫu là một tập hữu hạn các kết quả, và biến cố là một tập con của nó. Xác suất của một biến cố là tổng các xác suất của các kết quả thuộc nó. Với cách đặt vấn đề này, mỗi quy tắc xác suất có một chứng minh ngắn, và không cần đến giới hạn hay tích phân. Không gian mẫu vô hạn và phân phối liên tục để dành cho P1.

## Bốn khó khăn thường gặp

### Thứ tự có quan trọng không?

Bước khó nhất của một bài toán đếm đến trước mọi công thức: học sinh phải quyết định xem hai danh sách gồm cùng các đồ vật nhưng khác thứ tự là hai đáp án khác nhau hay không. Một ban gồm ba người là một cách chọn, còn một chủ tịch, một thư ký và một thủ quỹ là một cách sắp xếp. Hãy yêu cầu học sinh viết ra hai đối tượng mà các em đếm, có cùng các thành viên nhưng khác thứ tự, và nói xem đó là cùng một đối tượng hay hai đối tượng khác nhau. Chương 3 bắt đầu từ phép thử này.

### Đếm một trường hợp hai lần

Một học sinh đếm các bộ 5 lá bài có ít nhất một lá át theo cách “chọn một lá át, rồi chọn 4 lá khác” sẽ đếm một bộ có hai lá át hai lần. Đáp án trông hợp lý nhưng quá lớn. Chương 6 chỉ ra hai cách chữa: đếm phần bù, hoặc chia các trường hợp sao cho mỗi trường hợp rơi vào đúng một nhóm. Hãy yêu cầu học sinh viết ra một đối tượng mà cách làm của các em tạo ra theo hai cách. Nếu các em tìm được, cách làm đó đếm thừa.

### $P(A \mid B)$ và $P(B \mid A)$

Xác suất để một người bệnh có kết quả xét nghiệm dương tính không phải là xác suất để một người có kết quả dương tính bị bệnh. Nhiều người lớn nhầm hai xác suất này. Chương 10 dùng một bảng gồm 10 000 người, với số tự nhiên trong mỗi ô, trước khi dùng công thức. Hãy yêu cầu học sinh nói mỗi xác suất có điều kiện bằng lời, “trong số những người ..., tỉ lệ những người ...”, trước khi tính.

### Biến cố độc lập và biến cố rời nhau

Học sinh thường nghĩ rằng hai biến cố không có kết quả chung là độc lập. Thật ra hai biến cố rời nhau có xác suất dương thì không bao giờ độc lập: nếu một biến cố xảy ra thì biến cố kia không thể xảy ra, nên biến cố thứ nhất cho biết rất nhiều về biến cố thứ hai. Chương 9 chứng minh điều này và đưa ra ví dụ cho cả hai loại. Hãy yêu cầu học sinh kiểm tra tính độc lập bằng quy tắc tích $P(A \cap B) = P(A) P(B)$, và không bao giờ bằng một hình vẽ.

## Cách dùng sách trên lớp

Mỗi chương có bốn hoặc năm mục, mỗi mục vừa với hai hoặc ba tiết học. Các câu hỏi “Tự kiểm tra” ở cuối mỗi mục là một phần khởi động ngắn cho tiết học sau. Các bài tập một sao và hai sao là bài luyện tập cho mọi học sinh. Các bài ba sao hợp với một nhóm cùng làm. Các câu hỏi “Cùng trao đổi” ở cuối mỗi chương dùng để thảo luận theo cặp hoặc cả lớp, và mỗi chương kết thúc bằng một dự án nhỏ mà học sinh có thể trình bày cho người khác.

Thí nghiệm giúp ích nhiều trong xác suất. Học sinh gieo hai con xúc xắc 100 lần và ghi lại tổng sẽ thấy 7 xuất hiện thường hơn 2, và các em muốn biết vì sao. Câu trả lời là một phép đếm. Một lớp gộp kết quả của mọi người lại sẽ được kết quả gần với các xác suất mà sách tính ra.

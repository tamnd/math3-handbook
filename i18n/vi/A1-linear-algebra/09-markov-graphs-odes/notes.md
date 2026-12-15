---
title: Ghi chú
source: content/A1-linear-algebra/09-markov-graphs-odes/notes.md
source_hash: "cd6adbc2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Andrei Markov đưa ra các xích mang tên ông vào năm 1906 [@markov1906]. Ông muốn chứng tỏ rằng luật số lớn đúng cả cho những đại lượng phụ thuộc vào nhau, chứ không chỉ cho những đại lượng độc lập. Ông chứng minh rằng các giá trị trung bình của một xích có hai trạng thái sẽ ổn định dần, như các tỉ lệ trong @ex:mk-city. Trong một bài báo sau đó, năm 1913, ông đếm các nguyên âm và phụ âm trong 20 000 chữ cái đầu tiên của trường ca Eugene Onegin của Pushkin, và xem văn bản như một xích có hai trạng thái. Lần đếm đó là một trong những nghiên cứu thống kê đầu tiên về một văn bản.

Oskar Perron chứng minh vào năm 1907 rằng một ma trận có các phần tử dương có một trị riêng dương lớn hơn mọi trị riêng khác về độ lớn, với một vectơ riêng có các thành phần dương [@perron1907]. Với một ma trận ngẫu nhiên, trị riêng này là 1, và vectơ riêng là trạng thái dừng của @thm:perron-positive. Georg Frobenius mở rộng định lý trong khoảng từ năm 1908 đến năm 1912 cho các ma trận có phần tử không âm, chẳng hạn ma trận liên kết của một mạng web. Tập A2 chứng minh định lý Perron-Frobenius.

Gustav Kirchhoff nghiên cứu dòng điện trong một mạng dây dẫn vào năm 1847, khi còn là sinh viên [@kirchhoff1847]. Ông viết các định luật về dòng điện và điện áp bằng thứ mà ngày nay ta gọi là ma trận liên thuộc, và ông giải các phương trình bằng cách đếm các cây khung của mạng, kết quả của @exr:lap-matrix-tree. Ma trận Laplace của một đồ thị chính là ma trận của các phương trình của ông. Mãi về sau, năm 1973, Miroslav Fiedler gọi trị riêng nhỏ thứ hai của ma trận Laplace là độ liên thông đại số của đồ thị, và chứng minh rằng nó dương khi và chỉ khi đồ thị liên thông [@fiedler1973]. Vectơ riêng ứng với nó, ngày nay gọi là vectơ Fiedler, đã trở thành một công cụ tiêu chuẩn để cắt đồ thị thành nhiều phần.

Năm 1998, Sergey Brin và Lawrence Page, khi đó là sinh viên ở Stanford, mô tả công cụ tìm kiếm Google của họ [@brin1998]. Thứ hạng của các trang trong đó là trạng thái dừng của một xích Markov có giảm chấn, ma trận $G$ của @eq:mk-google, được tính bằng phương pháp lũy thừa trên một mạng web gồm hàng triệu trang. Ý tưởng rằng tầm quan trọng của một nút phụ thuộc vào tầm quan trọng của các nút kề với nó thì có từ trước, và đã xuất hiện trong việc nghiên cứu trích dẫn và mạng xã hội.

Hệ phương trình vi phân tuyến tính hệ số hằng có từ thế kỷ mười tám, với Leonhard Euler và Joseph-Louis Lagrange và các nghiên cứu của họ về dao động và về quỹ đạo của các hành tinh. Aleksandr Lyapunov viết luận án về tính ổn định của chuyển động vào năm 1892, và tiêu chuẩn của ông cho một hệ gần điểm cân bằng dùng phần thực của các trị riêng như trong @prop:stability. Sách giáo khoa của Morris Hirsch và Stephen Smale, nay có thêm Robert Devaney [@hirsch2013], đã biến ngôn ngữ chân dung pha và mặt phẳng vết-định thức thành chuẩn mực trong giảng dạy. Cleve Moler và Charles Van Loan so sánh các phương pháp tính $e^A$ vào năm 1978, và một lần nữa hai mươi lăm năm sau [@molervanloan2003]. Co giãn và bình phương, phương pháp của @alg:expm, nổi lên như một trong những phương pháp tốt nhất.

## Đi tiếp từ đây

Chương 12 chứng minh định lý phổ cho ma trận đối xứng, định lý cho ma trận Laplace một cơ sở gồm các vectơ riêng vuông góc với nhau và các trị riêng thực. Chương 13 dùng cùng những ý tưởng đó cho phân tích giá trị kỳ dị. Tập A2 chứng minh đầy đủ định lý Perron-Frobenius, và trình bày dạng Jordan, công cụ tính $e^{tA}$ cho mọi ma trận, kể cả khi $A$ không chéo hóa được.

Xích Markov là một phần lớn của lý thuyết xác suất. Chúng là nền tảng của phương pháp Monte Carlo xích Markov, phương pháp lấy mẫu từ một phân phối bằng cách chạy một xích có trạng thái dừng là phân phối đó, và của các mô hình Markov ẩn trong nhận dạng tiếng nói. Ma trận Laplace là điểm khởi đầu của lý thuyết đồ thị phổ và của phân cụm phổ, phương pháp nhóm các điểm dữ liệu theo các vectơ riêng của một đồ thị nối các điểm giống nhau. Phương trình $\mathbf{x}' = A\mathbf{x}$ là phần tuyến tính của mọi hệ phương trình vi phân gần một điểm cân bằng, và tính ổn định của một hệ phi tuyến gần điểm cân bằng thường suy ra được từ các trị riêng của phần tuyến tính đó. Việc nghiên cứu các hệ cứng dẫn tới các phương pháp ẩn của giải tích số, những phương pháp vẫn ổn định với bước lớn.

## Sách khác

[@strang2023, Chapter 6] trình bày phương trình vi phân và hàm mũ của ma trận ở trình độ của chương này, bên cạnh các trị riêng làm nền cho chúng, với nhiều ví dụ. [@hirsch2013, Chapters 2 to 6] phát triển hệ phương trình vi phân tuyến tính cùng với chân dung pha của chúng, và hàm mũ của ma trận, với nhiều hình vẽ. Về xích Markov, mọi sách nhập môn xác suất đều có một chương về chúng. Về PageRank, bài báo [@brin1998] ngắn và dễ đọc.

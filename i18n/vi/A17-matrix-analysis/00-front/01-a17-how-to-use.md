---
title: "Cách dùng cuốn sách này"
source: content/A17-matrix-analysis/00-front/01-a17-how-to-use.md
source_hash: "f5098b71"
translator: agent
reviewed_by: ""
---

Hai lò xo giữ một quả cầu nhỏ trong một mặt phẳng. Nếu chỉ có lò xo thứ nhất, độ cứng của quả cầu theo hai phương chính là 3 và 1. Nếu chỉ có lò xo thứ hai, hai số ấy là 2 và 1. Khi cả hai lò xo cùng tác dụng, hai số ấy bây giờ là bao nhiêu?

Câu trả lời phụ thuộc vào một điều mà chúng ta chưa nói: góc giữa hai lò xo. Nói bằng ngôn ngữ ma trận, $A$ là một ma trận thực đối xứng có các trị riêng 3 và 1, còn $B$ là một ma trận như vậy có các trị riêng 2 và 1. Ta muốn biết các trị riêng của $A + B$. Nếu các trục của hai ma trận trùng nhau, câu trả lời là 5 và 2. Nếu quay một ma trận đi một góc vuông, câu trả lời là 4 và 3. Với mỗi góc ở giữa, hai số ấy có tổng bằng 7, và số lớn hơn nằm giữa 4 và 5.

Vậy ta biết câu trả lời đầy đủ cho các ma trận có hai hàng. Một đẳng thức và một bất đẳng thức kép nói những cặp số nào có thể xảy ra. Câu trả lời cho các ma trận có ba hàng, hay một trăm hàng, là gì? Hermann Weyl đã đặt câu hỏi này năm 1912 và tìm ra một số bất đẳng thức. Năm 1962 Alfred Horn viết ra một danh sách cho mỗi cỡ, và ông phỏng đoán rằng danh sách của mình là đầy đủ. Chứng minh được tìm ra vào cuối thế kỷ hai mươi. Đó là cột mốc của cuốn sách này, và Chương 10 và 11 trình bày nó đầy đủ.

Con đường tới đó đi qua phần lớn lý thuyết ma trận. @fig:a17-chapter-graph cho thấy mười ba chương.

::: figure fig:a17-chapter-graph {fig=a17-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách này, với tên ngắn, nằm trong các khung cho năm phần. Chương 10 và 11, ở hai ô được tô nền, chứa cột mốc. Một mũi tên từ chương này tới chương kia nói rằng chương thứ hai dùng chương thứ nhất. Hình chỉ vẽ một mũi tên khi không có đường đi nào khác theo các mũi tên nối hai chương đó. Một chương không có mũi tên đi vào chỉ cần các cuốn sách trước.
:::

## Vì sao nên đọc

Nhiều khi ta không biết chính xác một ma trận. Các phần tử của nó đến từ một phép đo, từ tổng của nhiều tác động nhỏ, hoặc từ một lựa chọn chưa được thực hiện. Khi đó câu hỏi là vẫn nói được gì về các trị riêng của nó. Cuốn sách này tập hợp các câu trả lời.

Đây là ba ví dụ. Ví dụ thứ nhất là một bảng dữ liệu có sai số ở mỗi phần tử. Chương 6 nói các trị riêng và các vectơ riêng có thể dịch chuyển bao xa, và Chương 5 tìm xấp xỉ tốt nhất của bảng ấy bằng một bảng đơn giản. Ví dụ thứ hai là một điều bất ngờ. Nếu $A$ và $B$ xác định dương và $B - A$ cũng vậy, thì $\sqrt{B} - \sqrt{A}$ cũng xác định dương, nhưng $B^2 - A^2$ có thể không như thế. Chương 8 tìm mọi hàm có tính chất giống như căn bậc hai. Ví dụ thứ ba là một mạng trong đó mỗi cạnh có thể mang dấu $+$ hoặc $-$. Trong tất cả các cách chọn dấu, có một cách làm cho mọi trị riêng đều nhỏ. Chương 12 chứng minh rằng có một cách như vậy, mà chứng minh không chỉ ra cách chọn ấy. Nó tính trung bình của các đa thức.

Khi học xong cuốn sách, bạn có thể:

- quyết định hai ma trận cỡ 2 có như nhau hay không, sai khác một phép đổi cơ sở trực chuẩn, và vẽ một miền giá trị số;
- chặn các trị riêng của một tổng và của một phần của ma trận, và nói khi nào cận đạt được;
- tìm một ma trận có đường chéo cho trước và các trị riêng cho trước, hoặc chỉ ra rằng không có ma trận nào như vậy;
- chứng minh một bất đẳng thức cho mọi chuẩn bất biến unita cùng một lúc;
- nói các trị riêng và các vectơ riêng có thể dịch chuyển bao xa khi ma trận thay đổi một chút;
- làm việc với phần bù Schur và với thứ tự trên các ma trận Hermite, và kiểm tra một ánh xạ tuyến tính có dương hoàn toàn hay không;
- nhận ra một hàm đơn điệu toán tử, và viết nó thành một tích phân của các phân thức đơn giản;
- phân tích một ma trận dương toàn phần thành nhân tử, và đếm các lần đổi dấu của các vectơ riêng của nó;
- viết ra các bất đẳng thức Horn cho các cỡ nhỏ, chứng minh rằng chúng là điều kiện cần, và giải thích vì sao chúng là điều kiện đủ;
- tính một hệ số Littlewood-Richardson bằng các bảng và bằng các tổ ong;
- dùng trung bình của các đa thức chỉ có nghiệm thực để chứng minh rằng có một lựa chọn tốt;
- chứng minh định lý Marcus-Spielman-Srivastava, và giải thích nó nói gì về một bài toán nổi tiếng của Kadison và Singer.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong A2 Đại số tuyến tính nâng cao và N3 Giải tích thực. Người lớn tự học ở nhà cũng dùng được sách, vì mỗi bài tập có lời giải hoặc gợi ý.

Bạn cần những phần sau của các cuốn sách trước.

- Từ A2: Chương 9 về định lý phổ, phân tích cực và các giá trị kỳ dị, và Chương 13 về các chuẩn của ma trận, các đĩa Gershgorin và các bất đẳng thức đầu tiên cho trị riêng. Chương 1 còn dùng các ma trận unita và quá trình Gram-Schmidt của Chương 8, và một kết quả về các ma trận giao hoán của Chương 4. Chương 12 về lũy thừa ngoài cần cho Chương 5, 9 và 10, và tích Kronecker ở Chương 11 cần cho Chương 6 đến 8.
- Từ N3: các tập compact trong không gian định chuẩn, đạo hàm của một ánh xạ giữa các không gian định chuẩn, và định lý hàm ngược. Chương 8 còn cần tích phân Stieltjes và không gian các dãy bình phương khả tổng.
- Từ N1: đạo hàm, tích phân và chuỗi lũy thừa. Chương 8 còn cần định lý Weierstrass về xấp xỉ bằng đa thức.
- Từ A1: phép khử, định thức, trị riêng và phép chiếu trực giao.

Bạn không cần giải tích phức, lý thuyết độ đo, hình học đại số hay lý thuyết đồ thị. Ở những chỗ mà một môn như vậy thường được dùng đến, cuốn sách có một chứng minh bằng ma trận, hoặc chứng minh phần nhỏ mà nó cần. Hãy làm bài kiểm tra @sec:a17-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một trường hợp nhỏ với các con số: một ma trận có hai hoặc ba hàng. Trường hợp ấy trở lại khi đã có định lý giải thích nó.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Trước hết là một ví dụ nhỏ, rồi đến các định lý với chứng minh đầy đủ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Các chương có những chương trình viết bằng ngôn ngữ Go. Chúng vẽ các miền giá trị số, dựng một ma trận có các trị riêng và đường chéo cho trước, và liệt kê các bất đẳng thức Horn. Chúng nằm trong thư mục `examples/A17` của mã nguồn cuốn sách, cùng các bài kiểm thử để kiểm tra các con số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Mỗi chương có nhiều nhất một bài tập trong Lean, và bạn có thể bỏ qua bài đó. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, và phần lớn dẫn bạn đi qua một chứng minh. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý chỉ được phát biểu mà không chứng minh, vì chứng minh của chúng cần cả một cuốn sách riêng. Văn bản đánh dấu từng định lý như vậy và nói nơi tìm chứng minh của nó, và không chứng minh nào của cuốn sách này dùng chúng.

Với một kết quả mới chỉ có dưới dạng bản thảo, cuốn sách này nói rằng nó được công bố nhưng chưa phản biện. Văn bản cho ngày tháng và đường liên kết của nó, và nói rằng chưa có người phản biện nào kiểm tra nó. Không định lý nào của cuốn sách này là một kết quả như vậy, và không chứng minh nào dùng một kết quả như vậy.

## Cách đọc

Hãy cầm bút chì, và tính trường hợp có hai hàng trước khi đọc một chứng minh. Với một ma trận Hermite có hai hàng, vết và định thức cho các trị riêng, và phần lớn các định lý của cuốn sách đều thấy được ở đó.

Ba thói quen sẽ có ích.

Thứ nhất, hãy hỏi khi nào một bất đẳng thức là đẳng thức. Một cận không bao giờ đạt được thường còn làm tốt hơn được. Văn bản cho trường hợp xảy ra dấu bằng, hoặc một ví dụ đạt được cận.

Thứ hai, hãy để ý thứ tự. Các trị riêng của một ma trận Hermite được xếp theo thứ tự giảm dần, và trị riêng thứ $k$ của một tổng không có công thức đơn giản theo các trị riêng thứ $k$ của các số hạng. Nhiều chứng minh sai bắt nguồn từ hai danh sách được xếp theo thứ tự khác nhau.

Thứ ba, hãy thử một phát biểu về ma trận trước hết với các số, sau đó với các ma trận chéo, rồi với hai ma trận không giao hoán. Một phát biểu đúng trong hai trường hợp đầu thường sai trong trường hợp thứ ba. Phép bình phương trong ví dụ ở trên thuộc loại này.

Bốn họ ma trận trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Các ma trận chéo, nơi một định lý trở thành một phát biểu về các danh sách số.
- Các phép chiếu hạng 1, có một trị riêng bằng 1 và mọi trị riêng khác bằng 0.
- Các khối Jordan lũy linh, rất xa với chuẩn tắc.
- Các ma trận hoán vị, và ma trận có mọi phần tử bằng nhau.

## Ký hiệu

Các ma trận là ma trận phức, trừ khi văn bản nói “thực”. $M_n$ là tập các ma trận có $n$ hàng và $n$ cột, và $H_n$ là không gian vectơ thực gồm các ma trận Hermite trong đó. $A^*$ là chuyển vị liên hợp của $A$. Tích trong là $\langle x, y \rangle = x^* y$, như trong A2, nên nó tuyến tính liên hợp theo biến thứ nhất.

Các trị riêng của một ma trận Hermite là $\lambda_1(A) \ge \lambda_2(A) \ge \cdots \ge \lambda_n(A)$, mỗi trị riêng lặp lại theo bội của nó, và $\lambda(A)$ là vectơ gồm các số này. Tương tự, $\sigma_1(A) \ge \sigma_2(A) \ge \cdots$ là các giá trị kỳ dị. $\lVert A \rVert$ là chuẩn toán tử, tức là giá trị kỳ dị lớn nhất, và $\lVert A \rVert_F$ là chuẩn Frobenius.

Hai dấu trông giống nhau. Với hai ma trận Hermite, $A \preceq B$ nói rằng $B - A$ là nửa xác định dương. Với hai vectơ, $x \prec y$ nói rằng $x$ bị trội bởi $y$, và Chương 3 định nghĩa điều này. Cuốn sách không bao giờ viết $A \le B$ cho các ma trận. $A \circ B$ là tích theo từng phần tử, được gọi là tích Schur.

Một tham chiếu như “A2, Mục 9.4” chỉ tới một mục của A2.

## Năm phần

Phần I, Chương 1 và 2, xem các trị riêng như các giá trị cực trị. Chương 1 hỏi khi nào hai ma trận như nhau, sai khác một phép đổi cơ sở unita, và nghiên cứu tập các số $x^* A x$. Chương 2 viết mỗi trị riêng thành một giá trị lớn nhất của các giá trị nhỏ nhất, và từ đó thu được các bất đẳng thức Weyl.

Phần II, Chương 3 đến 6, có ngôn ngữ trong đó các bất đẳng thức như vậy trở nên ngắn gọn. Chương 3 nói khi nào một danh sách số phân tán hơn một danh sách khác. Chương 4 tìm các đường chéo có thể có của một ma trận Hermite có các trị riêng cho trước. Chương 5 so sánh các ma trận trong mọi chuẩn bất biến cùng một lúc, và Chương 6 đo ảnh hưởng của một sai số.

Phần III, Chương 7 đến 9, nói về tính dương. Chương 7 làm việc với các ma trận nửa xác định dương và với các ánh xạ bảo toàn chúng. Chương 8 chứng minh định lý Loewner về các hàm tôn trọng thứ tự giữa các ma trận Hermite. Chương 9 nói về các ma trận có mọi định thức con đều dương.

Phần IV, Chương 10 và 11, có cột mốc. Chương 10 chứng minh rằng một số bất đẳng thức nhất định quyết định những trị riêng nào có thể xảy ra với một tổng. Chương 11 chứng minh rằng danh sách của Horn cho cùng các bất đẳng thức ấy, và giải một bài toán về số nguyên bằng cùng các công cụ.

Phần V, Chương 12 và 13, chọn các ma trận nhờ các đa thức. Chương 12 tìm các dấu tốt cho các cạnh của một đồ thị. Chương 13 chia một tập vectơ thành hai phần có độ lớn gần như bằng nhau theo mỗi phương, và điều này giải bài toán Kadison-Singer.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Một số ví dụ, nhận xét và bài tập nhắc tới một mục nằm ngoài lộ trình. Bạn có thể bỏ qua chúng.

- Lộ trình ngắn nhất tới cột mốc: Mục 2.1 đến 2.4, Chương 10, và Mục 11.1 đến 11.4.
- Định lý bão hòa: lộ trình tới cột mốc, rồi Mục 11.5 đến 11.7.
- Các chuẩn và ảnh hưởng của sai số: Chương 2 đến 6.
- Thứ tự và tính lồi: Mục 1.8, 2.1 đến 2.4 và 2.7, rồi Chương 7 và 8.
- Tính dương toàn phần: Mục 5.7 cho tới hết mệnh đề đầu tiên của nó, rồi Chương 9.
- Đa thức và đồ thị: Mục 2.1 đến 2.5, rồi Chương 12 và 13.
- Một khóa học một học kỳ: Mục 2.1 đến 2.4, 2.7, 3.1 đến 3.5, 3.7, 4.1 đến 4.3, 4.6 và 5.1 đến 5.5. Tiếp theo là Mục 6.1 đến 6.4, 6.6, 6.7 và 7.1 đến 7.5. Khóa học có ba cách kết thúc: Chương 10 cùng Mục 11.1 đến 11.4, hoặc Mục 1.8 và 7.7 cùng Chương 8, hoặc Mục 2.5 cùng Chương 12 và 13.

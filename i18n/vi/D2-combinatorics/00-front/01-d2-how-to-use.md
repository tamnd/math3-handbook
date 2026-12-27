---
title: Cách dùng cuốn sách này
source: content/D2-combinatorics/00-front/01-d2-how-to-use.md
source_hash: "468fb03d"
translator: agent
reviewed_by: ""
---

Có 14 cách đi từ $(0, 0)$ đến $(4, 4)$ bằng các bước sang đông và lên bắc mà không vượt lên trên đường chéo. Có 6 chuỗi hạt gồm bốn hạt với hai màu, khi hai chuỗi hạt khác nhau bởi một phép quay được coi là một. Số phân hoạch của 200 là $3\,972\,999\,029\,388$, và một chương trình ngắn tìm ra nó trong chưa đầy một giây nhờ một định lý của Euler. D1 Toán rời rạc đã dạy bạn đếm. Cuốn sách này dạy các phương pháp đếm những họ đối tượng có cấu trúc: song ánh và phép đối hợp, định thức, hàm sinh như một ngôn ngữ, thứ tự bộ phận và tính đối xứng. Chương cuối của sách nghịch đảo một chuỗi lũy thừa, dùng nó để đếm cây, và chứng minh công thức Cayley lần thứ hai. @fig:d2-chapter-graph cho thấy mười hai chương và cách chúng phụ thuộc vào nhau.

::: figure fig:d2-chapter-graph {fig=d2-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này với tên ngắn, tô màu theo phần. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng trực tiếp chương thứ nhất. Các hàng trên chứa các chương song ánh và đại số, còn hàng dưới cùng chứa các chương về hàm sinh và tiệm cận. Chương 10 dùng cả hai hàng.
:::

## Vì sao nên đọc

Một số đếm thường là sự kiện đầu tiên bạn biết về một họ đối tượng mới, và một chứng minh tốt cho một số đếm thường giải thích được các đối tượng đó. Cùng một vài phương pháp đếm được các đường đi trên lưới, các cách lát một hình lục giác, các hoán vị theo số nghịch thế, các phân hoạch của số, các từ tránh một mẫu, cây và đồ thị, và các cách tô màu sai khác một phép đối xứng. Phân tích thuật toán, vật lý thống kê, lý thuyết mã và lý thuyết biểu diễn dùng các phương pháp này hằng ngày. Cuốn sách cũng chuẩn bị cho bạn đọc D5 Lý thuyết mã, D6 Tổ hợp đại số và D13 Tập sắp thứ tự, dàn và matroid.

Học xong cuốn sách, bạn có thể:

- chứng minh một đồng nhất thức bằng một song ánh hay bằng một phép đối hợp đổi dấu, và đọc một số đếm bao hàm loại trừ hay một định thức như số điểm bất động;
- đếm các họ đường đi không cắt nhau bằng một định thức, theo bổ đề Lindström-Gessel-Viennot, với các ví dụ là phân hoạch phẳng và cách lát bằng hình thoi;
- tính phân phối của số nghịch thế, số điểm xuống và chỉ số chính trên các hoán vị, và chứng minh định lý MacMahon rằng số nghịch thế và chỉ số chính có cùng phân phối;
- tính toán với các q-tương tự, đếm các không gian con của một không gian vectơ trên một trường hữu hạn, và đọc một hệ số nhị thức Gauss như số các phân hoạch nằm trong một hộp;
- chứng minh định lý số ngũ giác của Euler bằng phép đối hợp của Franklin và tích ba Jacobi, và dùng chúng để tính nhanh số phân hoạch;
- giải một bài toán đếm bằng một ma trận chuyển hay một ôtômat hữu hạn, và đọc ra tốc độ tăng từ trị riêng lớn nhất;
- chuyển một lớp đối tượng thành một phương trình cho hàm sinh của nó bằng phương pháp ký hiệu, cho các đối tượng không có nhãn và có nhãn, và dùng công thức mũ;
- tính hàm Möbius của một thứ tự bộ phận, và dùng phép nghịch đảo Möbius trên các tập hợp, các ước số, các không gian con và các phân hoạch tập hợp;
- đếm các đối tượng sai khác một phép đối xứng bằng bổ đề Burnside và định lý Pólya;
- ước lượng các hệ số của một hàm sinh từ các cực của nó, bằng cận điểm yên ngựa, và bằng các quy tắc đầu tiên của giải tích kỳ dị;
- nghịch đảo một chuỗi lũy thừa bằng công thức nghịch đảo Lagrange, và dùng nó để đếm cây phẳng, cây có nhãn và rừng, và cây với các bậc cho trước.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong D1 Toán rời rạc và A1 Đại số tuyến tính. Sách cũng dành cho người lớn tự học và muốn có phần tổ hợp mà khoa học máy tính và đại số dùng đến. Học sinh Olympic đã học xong D11 Tổ hợp Olympic sẽ tìm thấy ở đây lý thuyết đằng sau nhiều mẹo của cuốn đó.

Bạn cần Chương 1 đến 8 và Chương 11 của D1. Các chương này dạy các nguyên lý đếm, hệ số nhị thức và đường đi trên lưới, bao hàm và loại trừ, hệ thức truy hồi và hàm sinh. Chúng cũng dạy các số Catalan, phân hoạch số nguyên và phân hoạch tập hợp, các số Stirling, và cây với công thức Cayley. Bạn cần Chương 3, 4, 7 và 8 của A1: ma trận và lũy thừa của chúng, không gian vectơ, định thức với dấu của một hoán vị, và trị riêng. Bạn cần F1 Chứng minh cho chứng minh quy nạp và cho tập hợp, hàm số và quan hệ. Cuốn sách này không dạy lại các chủ đề đó. Mỗi chương bắt đầu bằng một đoạn ngắn nhắc lại các kết quả của D1 và A1 mà chương dùng, kèm một tham chiếu, rồi đi tiếp.

Hãy làm bài kiểm tra @sec:d2-are-you-ready trước. Bài này mất khoảng 45 phút. Mỗi đáp án nêu tên mục của D1 hay A1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một hình vẽ hay một phép đếm cho trường hợp nhỏ, rồi đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Nhiều mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/D2` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng tính các thống kê hoán vị, hệ số nhị thức Gauss, số phân hoạch, ma trận chuyển, chuỗi lũy thừa và phép hợp của chúng, hàm Möbius, chỉ số chu trình và các hệ số mà phép nghịch đảo Lagrange cho.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một số mục mang dấu của một cuốn sách khác, như “Liên kết: N1”. Các mục Liên kết này dùng giải tích của N1 Giải tích hay xác suất của P1 Xác suất, những thứ mà cuốn sách này không cần. Chúng cho thấy một kết quả đi tới đâu khi các chuỗi là hàm của một biến phức hay biến thực. Chương 11 có ba mục như vậy, về bán kính hội tụ, điểm yên ngựa và các điểm kỳ dị, và Chương 12 có một mục về cây ngẫu nhiên. Bạn có thể bỏ qua một mục Liên kết, và không mục nào không mang dấu này phụ thuộc vào nó.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Nhiều định lý của sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, trong thư viện Lean của bộ sách. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.

## Cách đọc

Hãy kiểm tra mỗi số đếm trên một trường hợp nhỏ. Trước khi đọc chứng minh của một công thức, hãy liệt kê bằng tay các đối tượng với $n = 3$ hay $n = 4$ rồi so sánh. Các danh sách này ngắn, và chúng cho bạn thấy vì sao chứng minh đúng. Phần lớn các hình của sách vẽ một danh sách như vậy.

Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Nhiều chứng minh trong cuốn sách này là song ánh, và tìm ra một song ánh dễ hơn là theo dõi nó. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Một máy tính rất có ích để kiểm tra một công thức trên nhiều giá trị của $n$. Các chương trình Go của sách tính các số hạng đầu của phần lớn các dãy trong sách. Hãy làm các trường hợp nhỏ bằng tay trước.

## Ký hiệu

Cuốn sách dùng ký hiệu của D1. Biến của một chuỗi lũy thừa hình thức là $x$, và $[x^n] F(x)$ là hệ số của $x^n$ trong $F(x)$. Một hàm sinh thường là $A(x) = \sum a_n x^n$, và một hàm sinh mũ là $\hat{A}(x) = \sum a_n x^n / n!$. Trong phương pháp ký hiệu, một lớp đối tượng được ký hiệu bằng một chữ viết tay và hàm sinh của nó bằng cùng chữ đó in nghiêng, như $\mathcal{A}$ và $A(x)$. Chữ $z$ là một biến phức, và nó chỉ xuất hiện trong Chương 11 và trong các mục Liên kết. Chữ $q$ là biến của các q-tương tự trong Chương 4 và 5, và $u$ đánh dấu một tham số thứ hai trong một hàm sinh hai biến.

Một hoán vị là một từ $w = w_1 w_2 \cdots w_n$ viết theo một dòng, nên $w_i$ là ảnh của $i$. Chương 8 và 10 còn dùng cách viết theo chu trình của D1, Chương 8. Chương 4 định nghĩa $[n]_q = 1 + q + \dots + q^{n-1}$, q-giai thừa và hệ số nhị thức Gauss. Hàm Möbius của một thứ tự bộ phận là $\mu(s, t)$, và Chương 9 chỉ ra rằng hàm Möbius $\mu(n)$ của lý thuyết số là $\mu(1, n)$ trong thứ tự của các ước số. Một tham chiếu như “D1, Mục 7.4” chỉ đến một mục của D1.

## Năm phần

Phần I, Chương 1 và 2, đưa ra các phương pháp song ánh: song ánh, phép đối hợp đổi dấu và nguyên lý đối hợp, và phép đếm các đường đi không cắt nhau bằng một định thức. Phần II, Chương 3 đến 5, nghiên cứu các thống kê trên hoán vị và trên từ, các q-tương tự của chúng, và các đồng nhất thức phân hoạch của Euler, của Jacobi và của Rogers và Ramanujan. Phần III, Chương 6 đến 8, dùng hàm sinh như một phương pháp: hàm hữu tỉ và ma trận chuyển, rồi phương pháp ký hiệu cho các đối tượng không có nhãn và có nhãn. Phần IV, Chương 9 và 10, thêm thứ tự và tính đối xứng: các thứ tự bộ phận với hàm Möbius của chúng, và phép đếm sai khác một phép đối xứng bằng bổ đề Burnside và định lý Pólya. Phần V, Chương 11 và 12, ước lượng các hệ số và nghịch đảo chuỗi lũy thừa, và kết thúc bằng phép liệt kê cây.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách sau. Mục 10.6 là phần duy nhất của Chương 10 dùng Phần III, nên một lộ trình không có Phần III dừng ở Mục 10.5.

- Lộ trình cốt lõi, cho một học kỳ: Chương 1, 3, 6, 7, 8 và 12, cùng Mục 4.1 đến 4.3, 5.1 đến 5.3 và 9.1 đến 9.4.
- Lộ trình hàm sinh: Chương 1, 6, 7, 8, 11 và 12.
- Lộ trình đại số, hướng tới D6 Tổ hợp đại số: Chương 1 đến 5 và 9, cùng Mục 10.1 đến 10.5.
- Lộ trình khoa học máy tính, hướng tới phân tích thuật toán: Chương 1, 3, 6, 7, 8, 11 và 12, cùng các chương trình Go.
- Lộ trình thứ tự, hướng tới D13 Tập sắp thứ tự, dàn và matroid: Chương 1, Mục 3.1 và 3.2, Mục 4.1 đến 4.4, Chương 9, và Mục 10.1 đến 10.5.
- Lộ trình Olympic, sau D11 Tổ hợp Olympic: Chương 1, 3, 4 và 5, cùng Mục 10.1 đến 10.5.

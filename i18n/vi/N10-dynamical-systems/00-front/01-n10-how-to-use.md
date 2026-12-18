---
title: Cách dùng cuốn sách này
source: content/N10-dynamical-systems/00-front/01-n10-how-to-use.md
source_hash: "5d61ec7f"
translator: agent
reviewed_by: ""
---

Hãy bấm một nút của máy tính bỏ túi lặp đi lặp lại. Với nút côsin, các số dừng lại ở 0.739085. Với một nút cho $x \mapsto 4x(1 - x)$, chúng nhảy lung tung mãi mãi và không bao giờ lặp lại. Hai giá trị ban đầu giống nhau đến mười chữ số cho các số khác nhau sau bốn mươi lần bấm. Một hệ động lực là một quy tắc đưa một trạng thái về phía trước theo thời gian, và cuốn sách này nghiên cứu điều gì xảy ra khi quy tắc được áp dụng nhiều lần. N4 Phương trình vi phân thường đã nghiên cứu các dòng của phương trình vi phân và chứng minh định lý Poincaré-Bendixson, định lý nói rằng các nghiệm bị chặn trong mặt phẳng là thuần. Cuốn sách này đi tiếp tới các ánh xạ và tới các dòng trong số chiều cao hơn, nơi chúng không nhất thiết thuần. @fig:n10-chapter-graph cho thấy năm phần của cuốn sách, các chương trong mỗi phần, và cách các phần phụ thuộc vào nhau.

::: figure fig:n10-chapter-graph {fig=n10-front-chapter-graph width=0.95}
Năm phần của cuốn sách này và các chương trong mỗi phần. Một mũi tên từ một phần tới một phần khác nói rằng phần thứ hai dùng phần thứ nhất. Một mũi tên suy ra được từ một chuỗi các mũi tên khác thì không được vẽ, nên các phần tạo thành một chuỗi. Phần I, được tô bóng, là phần lõi.
:::

## Vì sao nên đọc

Phép lặp có mặt ở khắp nơi. Phương pháp Newton lặp một ánh xạ để tìm một nghiệm, và một mô hình quần thể lặp một ánh xạ từ năm này sang năm sau. Ánh xạ quay về của một quỹ đạo tuần hoàn biến dòng của một phương trình vi phân thành một ánh xạ lặp. Các hành tinh, thời tiết và trái tim là các hệ động lực, và phép dịch của một dãy chữ số và phép quay của một đường tròn cũng vậy. Hệ động lực cũng nối các phần của toán học thuần túy. Lý thuyết số gặp động lực học trong phép quay của một đường tròn, xác suất gặp nó trong các trung bình của một quỹ đạo, và giải tích phức gặp nó trong các tập Julia của một đa thức.

Cuốn sách đặt hai loại câu hỏi. Loại thứ nhất là địa phương: các quỹ đạo gần một điểm bất động hay một quỹ đạo tuần hoàn làm gì, và bức tranh có còn nguyên khi hệ thay đổi một chút không? Câu trả lời của nó là định lý Hartman-Grobman, định lý đa tạp ổn định và lý thuyết rẽ nhánh. Loại thứ hai là toàn cục: các quỹ đạo của một ánh xạ có thể phức tạp đến mức nào? Câu trả lời của nó là động lực ký hiệu, entropy tô pô và móng ngựa Smale, cột mốc của cuốn sách. Móng ngựa là một ánh xạ của mặt phẳng chứa một bản sao của mọi dãy hai ký hiệu. Vì vậy một miền nhỏ của mặt phẳng chứa các quỹ đạo ngẫu nhiên như các lần tung một đồng xu.

Khi đọc xong cuốn sách, bạn có thể:

- tính các điểm bất động, các điểm tuần hoàn và tính ổn định của chúng cho các ánh xạ của đường thẳng, của đường tròn và của mặt phẳng, và vẽ các biểu đồ mạng nhện và các chân dung pha;
- phát biểu và dùng định lý Hartman-Grobman và định lý đa tạp ổn định cho ánh xạ và dòng, và chứng minh chúng bằng nguyên lý ánh xạ co;
- quyết định một hệ có ổn định cấu trúc hay không trong các trường hợp đơn giản, và tìm các rẽ nhánh yên-nút, rẽ nhánh lật, rẽ nhánh chĩa ba, rẽ nhánh Hopf và rẽ nhánh Neimark-Sacker của một họ;
- tính số quay của một phép đồng phôi đường tròn và quyết định khi nào nó liên hợp với một phép quay;
- giải thích con đường nhân đôi chu kỳ dẫn tới hỗn loạn trong họ logistic, và dùng định lý Sharkovskii và đạo hàm Schwarz;
- mã hóa các quỹ đạo của một ánh xạ bằng các dãy ký hiệu, đếm các điểm tuần hoàn của một phép dịch con bằng các lũy thừa của một ma trận, và chứng minh rằng móng ngựa liên hợp với phép dịch;
- tính entropy tô pô và các số mũ Lyapunov, và nói hỗn loạn có nghĩa là gì;
- tính các trung bình theo thời gian dọc theo các quỹ đạo, chứng minh định lý phân bố đều của Weyl, và dùng nó cho các chữ số của $2^n$;
- nhận ra các ánh xạ bảo toàn diện tích, vẽ chân dung pha của ánh xạ chuẩn và của một bàn bi-a;
- vẽ các tập Julia của $z^2 + c$ và tập Mandelbrot, và chứng minh các sự kiện đầu tiên về chúng.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong N4 Phương trình vi phân thường và G1 Tôpô. Nó cũng dành cho người lớn tự học và muốn có lý thuyết hệ động lực với chứng minh đầy đủ và nhiều hình vẽ. Các nhà khoa học và kỹ sư gặp hỗn loạn trong các mô hình có thể đọc một lộ trình ngắn hơn qua cuốn sách (xem “Các lộ trình đọc” bên dưới). N16 Lý thuyết ergodic và N41 Động lực học chỉnh hình bắt đầu từ cuốn sách này. A23 Nhóm sắp thứ tự được, C20 Toán học của Trái Đất và bầu trời, C23 Sinh học toán học và C24 Lý thuyết điều khiển dùng nó.

Bạn cần các điểm bất động và các phép lặp của N1, đạo hàm và định lý hàm ngược của N2, và không gian mêtric, tính compact, tập Cantor và nguyên lý ánh xạ co của N3. Bạn cần các hệ tuyến tính, các dòng, phép tuyến tính hóa tại một điểm cân bằng, các hàm Lyapunov và ánh xạ Poincaré của N4. Từ G1 bạn cần tôpô tích và khối lập phương Cantor, và từ A2 bạn cần dạng Jordan, bán kính phổ và định lý Perron-Frobenius. Hãy làm bài kiểm tra @sec:n10-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu tên mục của N1, N2, N3, N4, G1 hoặc A2 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và ví dụ. Một định lý mà cuốn sách phát biểu không kèm chứng minh thì nói rõ điều đó, và nêu tên một nguồn. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng các chương trình viết bằng ngôn ngữ Go. Ví dụ là các quỹ đạo và các biểu đồ mạng nhện của một ánh xạ, phép tiếp nối một điểm bất động theo một tham số và số quay của một ánh xạ đường tròn. Các chương trình khác vẽ biểu đồ rẽ nhánh của họ logistic, đếm các điểm tuần hoàn của một phép dịch con và tìm thời gian thoát của một tập Julia. Các chương trình nằm trong thư mục `examples/N10` của mã nguồn cuốn sách, cùng các phép kiểm thử so các con số của chúng với các giá trị chính xác. Phần lớn các hình của cuốn sách được vẽ từ kết quả của một chương trình như vậy.
6. Các khung có tên “Trong Lean”. Một số định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Khung cho biết tên của định lý trong Lean và phát biểu của nó theo cách Lean đọc. Bạn có thể bỏ qua các khung này. F1, Chương 12 dạy cách đọc chúng.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Hãy vẽ hình trước. Trước khi đọc một chứng minh về một ánh xạ của đường thẳng, hãy vẽ đồ thị của nó và đường chéo, và theo một quỹ đạo bằng một biểu đồ mạng nhện. Trước khi đọc một chứng minh về một ánh xạ của mặt phẳng, hãy vẽ một hình vuông và ảnh của nó. Phần lớn các chứng minh trong cuốn sách này biến một hình vẽ như vậy thành các ước lượng.

Hãy chạy các chương trình. Một hệ động lực giấu hành vi của nó cho đến khi nó được lặp nhiều lần, và một máy tính làm việc đó nhanh hơn một cây bút chì. Hãy thay đổi tham số của một họ và xem bức tranh thay đổi. Sau đó hãy hỏi vì sao nó thay đổi, và tìm định lý nói điều đó.

Đừng tin một quỹ đạo tính bằng máy quá xa. Một máy tính làm tròn mọi số, và trong một hệ hỗn loạn một sai số nhỏ tăng nhanh. Chương 10 chỉ ra vì sao các hình vẫn đúng: một quỹ đạo tính được nằm gần một quỹ đạo thật, ngay cả khi nó ở xa quỹ đạo thật có cùng điểm bắt đầu.

## Ký hiệu

Ánh xạ là $f$, và $f^n$ là lần lặp thứ $n$ của nó, $f \circ \cdots \circ f$ với $n$ thừa số; nó không bao giờ là một lũy thừa. Quỹ đạo của $x$ là $x, f(x), f^2(x), \ldots$. Tập các điểm bất động là $\operatorname{Fix}(f)$ và tập các điểm có chu kỳ $n$ là $\operatorname{Per}_n(f)$. Dòng của một hệ ôtônôm là $\varphi_t$, như trong N4. Không gian con ổn định và không gian con không ổn định của một ánh xạ tuyến tính là $E^s$ và $E^u$, và đa tạp ổn định và đa tạp không ổn định của một điểm bất động $p$ là $W^s(p)$ và $W^u(p)$. Số quay của một phép đồng phôi đường tròn là $\rho(f)$; trong A2 cùng chữ này là bán kính phổ, và cuốn sách này nói rõ nó dùng nghĩa nào khi cả hai cùng xuất hiện. Đạo hàm Schwarz là $Sf$. Phép dịch là $\sigma$, không gian các dãy hai ký hiệu là $\Sigma_2$ và một phép dịch con kiểu hữu hạn với ma trận $A$ là $\Sigma_A$. Entropy tôpô là $h_{\mathrm{top}}(f)$ và số mũ Lyapunov tại $x$ là $\lambda(x)$. Mặt xuyến là $\mathbb{T}^2$. Tập Julia đầy và tập Julia của $z^2 + c$ là $K_c$ và $J_c$, và tập Mandelbrot là $M$. Một tham chiếu như “N4, Định lý 9.4” chỉ tới một phát biểu được đánh số trong N4.

## Năm phần

Phần I, Chương 1 đến 3, là phần lõi. Chương 1 dựng các ánh xạ và các dòng, các quỹ đạo, các điểm bất động, các điểm tuần hoàn và phép liên hợp, với ánh xạ nhân đôi, ánh xạ lều và ánh xạ logistic làm ví dụ. Chương 2 chứng minh định lý Hartman-Grobman cho ánh xạ và dòng trong số chiều bất kỳ. Chương 3 chứng minh định lý đa tạp ổn định và gặp các điểm homoclinic. Phần II, Chương 4 và 5, hỏi những hệ nào giữ nguyên bức tranh của chúng dưới các thay đổi nhỏ và điều gì xảy ra khi bức tranh thay đổi: ổn định cấu trúc, và các rẽ nhánh của các điểm bất động và các quỹ đạo tuần hoàn. Phần III, Chương 6 và 7, nói về các ánh xạ một chiều: số quay của một phép đồng phôi đường tròn, và họ logistic với dãy thác các lần nhân đôi chu kỳ của nó. Phần IV, Chương 8 đến 10, nói về hỗn loạn: động lực ký hiệu, móng ngựa Smale, cột mốc của cuốn sách, và entropy tô pô cùng các số mũ Lyapunov. Phần V, Chương 11 đến 13, nhìn ba mặt khác của chủ đề: các trung bình của một quỹ đạo, các ánh xạ bảo toàn diện tích, và các tập Julia của các đa thức phức.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Chương 1 đến 3 là phần lõi, và phần lớn các lộ trình bắt đầu với chúng. Các lộ trình dưới đây thêm các chương cho cuốn sách mà bạn đọc tiếp theo.

- Động lực một chiều: Chương 1, 6, 7, 8 và 10.
- Tới móng ngựa: phần lõi, rồi Chương 4, 7, 8 và 9.
- Tới N16 Lý thuyết ergodic: Chương 1, 6, 8, 10 và 11, cùng các mục Liên kết của chúng.
- Tới N41 Động lực học chỉnh hình: Chương 1, 7, 8 và 13.
- Cho các nhà khoa học và kỹ sư: Chương 1, 2, 3, 5, 7, 10 và 12.
- Một khóa học một học kỳ: Chương 1 đến 3, 5 và 7 đến 9.

Một số mục ở cuối một chương có chữ “Liên kết” trong tiêu đề. Chúng nối chương với một cuốn sách không phải là kiến thức cần có của cuốn sách này: N5 Giải tích phức, N6 Độ đo hoặc T1 Lý thuyết số sơ cấp. Bạn có thể bỏ qua chúng, và không chương nào về sau cần đến chúng.

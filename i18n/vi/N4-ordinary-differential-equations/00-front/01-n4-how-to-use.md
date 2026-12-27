---
title: Cách dùng cuốn sách này
source: content/N4-ordinary-differential-equations/00-front/01-n4-how-to-use.md
source_hash: "1bb2f408"
translator: agent
reviewed_by: ""
---

Một con lắc dao động, một quần thể tăng trưởng cho đến khi hết thức ăn, một dòng điện chạy trong một mạch, hai loài cá cạnh tranh trong một cái hồ. Mỗi hiện tượng này được mô tả bằng một phương trình vi phân: một quy tắc cho tốc độ thay đổi của một trạng thái từ chính trạng thái đó. N1 Giải tích đã giải những ví dụ đầu tiên bằng công thức, và N3 Giải tích thực đã chứng minh rằng nghiệm của một bài toán giá trị ban đầu tồn tại và duy nhất. Phần lớn các phương trình không có nghiệm dưới dạng đóng. Cuốn sách này chỉ ra những gì bạn vẫn có thể nói về chúng. Bạn có thể chứng minh rằng một nghiệm tồn tại với mọi thời gian hoặc rằng nó bùng nổ. Bạn có thể tính nó với một độ chính xác đã biết hoặc khai triển nó thành chuỗi. Bạn có thể quyết định một điểm cân bằng có ổn định hay không, và chứng minh rằng một quỹ đạo đóng tồn tại mà không cần công thức cho nó. @fig:n4-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:n4-chapter-graph {fig=n4-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong bốn phần. Một mũi tên từ một phần tới một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Một mũi tên suy ra được từ một chuỗi hai mũi tên thì không được vẽ. Vì vậy Phần IV cũng dùng Phần I. Phần II và Phần III không dùng lẫn nhau.
:::

## Vì sao nên đọc

Phương trình vi phân là ngôn ngữ của các khoa học tự nhiên và của kỹ thuật. Các định luật Newton, các phương trình của một mạch điện, các mô hình dịch bệnh và phản ứng hóa học, và các phương trình của một cánh tay robot đều là các hệ phương trình vi phân thường. Cũng những phương trình đó xuất hiện bên trong toán học thuần túy. Các đường trắc địa trên một mặt, các dòng của trường vectơ trong tôpô, và các hàm đặc biệt của lý thuyết số và vật lý là nghiệm của những hệ như vậy.

Cuốn sách nhìn một phương trình theo hai cách. Cách nhìn thứ nhất là cách nhìn của N1: tìm nghiệm, bằng một công thức, một chuỗi hoặc một chương trình. Cách nhìn thứ hai xét mọi nghiệm cùng lúc, như các quỹ đạo của một dòng, và đặt câu hỏi về hình dạng của chúng. Các nghiệm đi về đâu khi thời gian tăng? Những trạng thái nào hút các trạng thái gần chúng? Một nghiệm có quay lại nơi nó bắt đầu không? Cách nhìn thứ hai bắt nguồn từ Poincaré, và cột mốc của cuốn sách, định lý Poincaré-Bendixson, là kết quả lớn đầu tiên của nó. Định lý cho biết khi nào một nghiệm trong mặt phẳng phải tiến tới một quỹ đạo đóng.

Khi đọc xong cuốn sách, bạn có thể:

- giải các phương trình cấp một tiêu chuẩn, và đọc hành vi của một phương trình ôtônôm từ đường pha của nó;
- giải mọi hệ tuyến tính hệ số hằng bằng hàm mũ ma trận, và phân loại các hệ tuyến tính trong mặt phẳng theo vết và định thức;
- chứng minh rằng một nghiệm cực đại tồn tại, quyết định nó có tồn tại với mọi thời gian hay không, và dùng dòng của một hệ ôtônôm;
- chặn hiệu của hai nghiệm bằng bất đẳng thức Grönwall, lấy đạo hàm một nghiệm theo giá trị ban đầu của nó, và đánh giá sai số của một phép tính Runge-Kutta;
- làm việc với ma trận cơ bản và định thức Wronski, và quyết định tính ổn định của một hệ tuyến tính có hệ số tuần hoàn bằng lý thuyết Floquet;
- tìm nghiệm chuỗi tại các điểm thường và các điểm kỳ dị chính quy, với phương trình Legendre và phương trình Bessel là các ví dụ chính;
- giải các bài toán biên bằng hàm Green, và khai triển một hàm theo các hàm riêng của một bài toán Sturm-Liouville;
- quyết định tính ổn định của một điểm cân bằng bằng tuyến tính hóa và bằng một hàm Lyapunov;
- vẽ và đọc các chân dung pha trong mặt phẳng, chứng minh rằng một quỹ đạo tuần hoàn tồn tại hoặc không tồn tại, và áp dụng định lý Poincaré-Bendixson.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong N2 Giải tích nhiều biến, N3 Giải tích thực và A2 Đại số tuyến tính nâng cao. Nó cũng dành cho người lớn tự học và muốn có lý thuyết phương trình vi phân với chứng minh đầy đủ. Các nhà khoa học và kỹ sư dùng phương trình vi phân có thể đọc một lộ trình ngắn hơn qua cuốn sách (xem “Các lộ trình đọc” bên dưới). N9 Phương trình đạo hàm riêng, N10 Hệ động lực và N23 Hàm đặc biệt, tiệm cận và xấp xỉ bắt đầu từ cuốn sách này.

Bạn cần các phương trình của N1, Chương 17: phương trình tách biến và phương trình tuyến tính, trường hướng, định lý Picard-Lindelöf trên một khoảng ngắn, và phương pháp Euler. Bạn cần hàm mũ ma trận và dạng Jordan của A1, Chương 9 và A2, Chương 6, đạo hàm và tích phân đường của N2, và nguyên lý ánh xạ co và tính compact của N3. Hãy làm bài kiểm tra @sec:n4-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu tên mục của N1, N2, N3, A1 hay A2 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Phần lớn các chương đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Ví dụ là một bộ giải Runge-Kutta, hàm mũ của một ma trận, một nghiệm chuỗi, một bộ giải bài toán biên và một ánh xạ Poincaré. Các chương trình nằm trong thư mục `examples/N4` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Phần lớn các hình chân dung pha và các hình nghiệm được vẽ từ kết quả của một chương trình như vậy.
6. Các khung có tên “Trong Lean”. Một số định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Khung cho biết tên của định lý trong Lean và phát biểu của nó theo cách Lean đọc. Bạn có thể bỏ qua các khung này. F1 dạy cách đọc chúng, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Hãy vẽ hình trước. Trước khi giải một phương trình, hãy phác họa trường hướng hoặc chân dung pha của nó bằng tay. Tìm các điểm cân bằng, các đường cong mà trên đó một thành phần của trường bằng không, và hướng của trường giữa chúng. Sau đó kiểm tra bản phác họa bằng một chương trình. Phần lớn các định lý của Phần III và Phần IV biến một hình vẽ kiểu này thành một chứng minh.

Hãy đọc mỗi chứng minh với một cây bút chì. Các chứng minh sự tồn tại trong Phần I dùng nguyên lý ánh xạ co và bất đẳng thức Grönwall hết lần này đến lần khác. Các chứng minh trong Phần II dùng đại số tuyến tính của A1 và A2. Các chứng minh trong Phần IV dùng định lý đường cong Jordan của N2. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại nó bằng lời của chính bạn.

Đừng tin một nghiệm tính được bằng máy nếu không có lý do. Một chương trình cho ra các con số với mọi phương trình, kể cả một phương trình có nghiệm bùng nổ hoặc không duy nhất. Chương 4 chỉ ra cách chặn sai số của một phép tính và khi nào không có cận nào.

## Ký hiệu

Một dấu chấm hoặc một dấu phẩy trên là đạo hàm theo thời gian: $\dot x = x' = dx/dt$. Một hệ phương trình là $x' = f(t, x)$, với $x$ trong $\mathbb{R}^n$, và một hệ ôtônôm là $x' = f(x)$. Dòng của một hệ ôtônôm là $\varphi_t(x)$ hoặc $\varphi(t, x)$: giá trị tại thời điểm $t$ của nghiệm bắt đầu tại $x$. Hàm mũ của một ma trận vuông $A$ là $e^{A}$, và $e^{tA}$ là dòng của $x' = Ax$. Với một hệ tuyến tính $x' = A(t)x$, một ma trận cơ bản là $\Phi(t)$ và ma trận nghiệm chính là $\Phi(t, s)$. Định thức Wronski là $W$, một hàm Green là $G(t, s)$, và $\dot V$ là đạo hàm của một hàm $V$ dọc theo các nghiệm của một hệ. Tập $\omega$-giới hạn của một điểm $x$ là $\omega(x)$. Một tham chiếu như “N3, Định lý 8.4” chỉ tới một phát biểu được đánh số trong N3.

## Bốn phần

Phần I, Chương 1 đến 4, nói về nghiệm. Chương 1 giải các phương trình cấp một tiêu chuẩn và đọc các phương trình ôtônôm từ đường pha của chúng. Chương 2 giải mọi hệ tuyến tính hệ số hằng bằng hàm mũ ma trận, và phân loại các hệ tuyến tính trong mặt phẳng. Chương 3 chứng minh sự tồn tại của nghiệm cực đại và dựng dòng. Chương 4 chứng minh rằng nghiệm phụ thuộc liên tục và khả vi vào dữ kiện của chúng, và dùng cùng các ước lượng đó để chặn sai số của các phương pháp số. Phần II, Chương 5 đến 8, nói về các phương trình tuyến tính hệ số biến thiên. Các chủ đề của nó là ma trận cơ bản và lý thuyết Floquet, nghiệm chuỗi và hàm Bessel, bài toán biên và hàm Green, và lý thuyết Sturm-Liouville về trị riêng và dao động. Phần III, Chương 9 và 10, nói về tính ổn định của các điểm cân bằng, bằng tuyến tính hóa và bằng hàm Lyapunov. Phần IV, Chương 11 và 12, nói về mặt phẳng: chân dung pha, tích phân đầu, chỉ số của một đường cong, chu trình giới hạn, và định lý Poincaré-Bendixson, cột mốc của cuốn sách.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Chương 1 đến 4 là phần lõi, và mọi lộ trình đều bắt đầu với chúng, trừ lộ trình cho các nhà khoa học và kỹ sư. Các lộ trình dưới đây thêm các chương cho cuốn sách mà bạn đọc tiếp theo.

- Tới N9 Phương trình đạo hàm riêng: phần lõi, rồi Chương 5 đến 8.
- Tới N10 Hệ động lực: phần lõi, rồi Chương 5 và 9 đến 12.
- Tới N23 Hàm đặc biệt, tiệm cận và xấp xỉ: phần lõi, rồi Chương 5, 6 và 8.
- Cho các nhà khoa học và kỹ sư: Chương 1, 2, 4, 7, 9 và 11.
- Một khóa học một học kỳ: Chương 1 đến 5 và 9 đến 11.

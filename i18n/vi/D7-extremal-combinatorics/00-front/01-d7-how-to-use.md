---
title: "Cách dùng cuốn sách này"
source: content/D7-extremal-combinatorics/00-front/01-d7-how-to-use.md
source_hash: "7912a62d"
translator: agent
reviewed_by: ""
---

Một đồ thị có 10 đỉnh và không có tam giác thì có nhiều nhất bao nhiêu cạnh? Câu trả lời là 25, và chỉ một đồ thị có nhiều cạnh như vậy: hai nhóm, mỗi nhóm 5 đỉnh, có mọi cạnh giữa hai nhóm và không có cạnh nào bên trong mỗi nhóm. Mantel đã chứng minh điều này năm 1907, và chứng minh chỉ dài vài dòng.

Bây giờ hãy hỏi về mọi đồ thị không có tam giác, không chỉ về đồ thị lớn nhất. Trên 7 đỉnh có nhãn có $2^{21} = 2\,097\,152$ đồ thị, và $133\,501$ đồ thị trong số đó không có tam giác. Trong số này, $103\,237$ đồ thị là hai phía, tức là khoảng 77 trên 100. Với 100 đỉnh, không ai lập được một danh sách như vậy. Ở đó đồ thị lớn nhất không có tam giác có 2500 cạnh, và mỗi đồ thị trong số $2^{2500}$ đồ thị con của nó cũng không có tam giác. Số đồ thị không có tam giác có lớn hơn con số đó nhiều không? Phần lớn các đồ thị đó có còn giống đồ thị lớn nhất không?

Cuốn sách này chứng minh câu trả lời cho $n$ lớn. Số đồ thị không có tam giác trên $n$ đỉnh là $2^{n^2/4 + o(n^2)}$. Hầu hết các đồ thị đó trở thành đồ thị hai phía sau khi ta xóa một ít cạnh. Chứng minh đặt tất cả các đồ thị này vào các container, tức là các “hộp chứa”. Số container rất nhỏ so với số đồ thị, và mỗi container có ít tam giác. Định lý cho ta các container này đúng với mọi đồ thị bị cấm có hai cạnh chung một đỉnh. Đó là định lý container cho siêu đồ thị, cột mốc của cuốn sách này. Balogh, Morris và Samotij đã tìm ra định lý này, và Saxton và Thomason cũng vậy. @fig:d7-chapter-graph cho thấy mười hai chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:d7-chapter-graph {fig=d7-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Chương 12, được tô nền, chứa cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng một điều gì đó của chương thứ nhất. Một chương cũng có thể cần các chương mà từ đó có một đường đi theo các mũi tên tới nó, và khi đó hình không vẽ mũi tên riêng. Chương 3 và 9 chỉ cần các cuốn sách trước. Một vài mục nêu tên một kết quả trước đó chỉ để so sánh, và điều này không cho mũi tên nào. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Một bài toán cực trị hỏi một đối tượng có thể lớn đến đâu nếu nó tránh một mẫu. Đối tượng đó có thể là một đồ thị không có tam giác, một họ tập hợp trong đó hai tập bất kỳ đều giao nhau, hoặc một tập các số không có ba số hạng lập thành cấp số cộng. Một câu trả lời tốt có bốn phần: một cận, một ví dụ đạt cận đó, tính duy nhất của ví dụ, và cấu trúc của mọi đối tượng ở gần cận.

Các bài toán này dễ phát biểu. Các phương pháp giải chúng đến từ nhiều lĩnh vực. Một cận có thể đến từ số chiều của một không gian vectơ, từ bậc của một đa thức, từ entropy của một tập ngẫu nhiên, hoặc từ một bài toán quy hoạch nửa xác định mà máy tính giải. Bổ đề chính quy nói rằng mỗi đồ thị lớn trông giống một đồ thị ngẫu nhiên giữa các nhóm đỉnh, với số nhóm bị chặn. Các nhà khoa học máy tính dùng nó để kiểm tra một đồ thị khổng lồ bằng một ít câu hỏi. Các nhà lý thuyết số dùng nó để tìm các cấp số cộng.

Khi học xong cuốn sách, bạn có thể:

- chứng minh tính ổn định cho một bài toán Turán, và dùng nó để tìm đúng đồ thị cực trị;
- tìm số cạnh lớn nhất khi không có một đồ thị cho trước $H$, sai khác $o(n^2)$, và nói những gì đã biết nếu $H$ là đồ thị hai phía;
- phát biểu và chứng minh bổ đề chính quy Szemerédi, và dùng nó cùng một bổ đề đếm và một bổ đề xóa bỏ;
- chặn kích thước của một họ tập hữu hạn bằng các xích, bằng phép dịch và bằng các bóng;
- biến một quy tắc về các tập hợp thành một phát biểu về vectơ hoặc về đa thức, và đọc ra một cận từ đó;
- viết một bài toán về mật độ thành một bài toán quy hoạch nửa xác định, và kiểm tra chứng chỉ mà nó đưa ra;
- đi từ một dãy đồ thị tới giới hạn của nó, và đi ngược lại bằng cách lấy mẫu;
- chứng minh một bổ đề container, đếm các đồ thị không có $H$, và tìm đồ thị con lớn nhất loại này của một đồ thị ngẫu nhiên.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong D4 Phương pháp xác suất. Người lớn tự học ở nhà cũng dùng được sách, vì mỗi bài tập có lời giải hoặc gợi ý. D8 Tổ hợp cộng tính, D10 Lý thuyết đồ thị cấu trúc, D17 Lý thuyết Ramsey, D18 Đồ thị ngẫu nhiên, D19 Thiết kế và phân rã, và D23 Hình học liên thuộc và phương pháp đa thức bắt đầu từ cuốn sách này.

Bạn cần những phần sau của các cuốn sách trước.

- Từ D4: mômen bậc nhất và bất đẳng thức cặp tập ở Chương 1, và bổ đề giao cắt ở Mục 2.5. Bạn cũng cần các đồ thị con của đồ thị ngẫu nhiên ở Chương 4, lựa chọn ngẫu nhiên phụ thuộc ở Chương 6, bất đẳng thức hiệu bị chặn ở Chương 7 và các tập dưới ở Chương 8. Chương 7 của cuốn sách này dùng các họ trải và hoa hướng dương từ Chương 12.
- Từ D3: định lý Turán và các định lý gần với nó ở Chương 8, các trị riêng của một đồ thị ở Chương 10, và các số chính phương modulo một số nguyên tố, định lý tình bạn và các đồ thị Paley ở Chương 11.
- Từ D1: đếm bằng hai cách ở Chương 1, và định lý Ramsey ở Chương 14.
- Từ A1: số chiều ở Chương 5, định thức ở Chương 7, và định lý phổ ở Chương 12.
- Từ P1: kỳ vọng và các bất đẳng thức của nó ở Chương 4, và các cận Chernoff và Hoeffding ở Mục 10.3. Chương 11 của cuốn sách này còn dùng bổ đề Borel-Cantelli thứ nhất ở Mục 2.5 và luật mạnh số lớn ở Mục 10.4.
- Từ N6 và P3, chỉ cho Chương 11: tích phân ở Chương 4 đến 8 của N6, kỳ vọng có điều kiện ở Chương 9 của P3, và sự hội tụ của martingale ở Chương 11 của P3.

Bạn không cần lý thuyết trường hữu hạn, quy hoạch nửa xác định hay lý thuyết thông tin. Cuốn sách chứng minh những gì nó dùng từ các môn đó. Hãy làm bài kiểm tra @sec:d7-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi với các con số. Thường đó là một trường hợp nhỏ mà bạn có thể kiểm tra bằng tay, như một đồ thị có 10 đỉnh hoặc một ma trận có 7 hàng, và chương giải thích câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Một phát biểu tổng quát được gặp lần đầu qua các con số. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng chương trình viết bằng ngôn ngữ Go. Ví dụ là phân hoạch của bổ đề chính quy, phép tìm kiếm các tập mũ, phép kiểm tra một chứng chỉ của đại số cờ và cách chọn một dấu vân tay. Các chương trình nằm trong thư mục `examples/D7` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có định lý Turán, bổ đề chính quy, bổ đề xóa bỏ tam giác, định lý Kruskal-Katona và Nullstellensatz tổ hợp. Nó không có đại số cờ, không có giới hạn đồ thị và không có định lý container, nên nhiều định lý của cuốn sách này vẫn đang chờ một chứng minh hình thức. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần các công cụ khác hoặc cần cả một cuốn sách riêng. Các cận dưới của Gowers cho bổ đề chính quy và đường cong của Razborov cho tam giác là hai trong số đó. Văn bản đánh dấu từng định lý như vậy và nói nơi tìm chứng minh của nó, và không chứng minh nào của cuốn sách này dùng chúng.

Tổ hợp cực trị tiến rất nhanh, và một số câu trả lời còn mới hơn cuốn sách này. Ở đây, một kết quả mới chỉ có dưới dạng bản thảo chưa được bình duyệt được gọi là một tuyên bố. Văn bản cho ngày tháng và đường liên kết của nó, và nói rằng chưa có người phản biện nào kiểm tra nó. Không định lý nào của cuốn sách này là một tuyên bố như vậy, và không chứng minh nào dùng một tuyên bố như vậy.

## Cách đọc

Hãy tính các trường hợp nhỏ trước. Hãy vẽ các đồ thị trên 5 đỉnh, hoặc viết ra các tập con của một tập bốn phần tử. Nhiều chứng minh trong cuốn sách này bắt đầu từ một danh sách như vậy. Hãy đặt ba câu hỏi cho mỗi cận.

Thứ nhất, ví dụ nào đạt được nó? Nếu có một ví dụ, hãy xem từng bước của chứng minh và tìm hiểu vì sao với ví dụ đó bước ấy trở thành đẳng thức. Nếu không có, hãy tìm bước làm cận yếu đi.

Thứ hai, các đối tượng ở gần cận trông như thế nào? Nếu tất cả đều giống ví dụ tốt nhất, bài toán là ổn định, và tính ổn định thường cho câu trả lời chính xác.

Thứ ba, $n$ phải lớn đến đâu? “Với mọi $n$ đủ lớn” có thể nghĩa là $n \ge 10$. Sau bổ đề chính quy, nó có thể nghĩa là một tháp các số 2 mà không máy tính nào viết ra được. Văn bản nói rõ đó là trường hợp nào.

Một vài đối tượng trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Đồ thị hai phía đầy đủ có hai phía bằng nhau, và đồ thị tương tự với $r$ phía, tức là đồ thị Turán.
- Hình ngũ giác và các đồ thị thổi phồng của nó. Phép thổi phồng thay mỗi đỉnh bằng một nhóm đỉnh không có cạnh bên trong.
- Đồ thị ngẫu nhiên $G(n, p)$, và đồ thị Paley, trông ngẫu nhiên nhưng không ngẫu nhiên.
- Các tập con của $\{1, \ldots, n\}$, xem như các đỉnh của một hình lập phương.
- Mặt phẳng Fano: bảy điểm và bảy bộ ba, với mỗi cặp điểm nằm trong đúng một bộ ba.

## Ký hiệu

Chữ $G$ chỉ đồ thị mà ta nghiên cứu, có $n$ đỉnh và $m$ cạnh, và $H$ là đồ thị bị cấm. Các số $v(H)$ và $e(H)$ là số đỉnh và số cạnh của nó. “Không có $H$” nghĩa là không có đồ thị con nào đẳng cấu với $H$, và đồ thị con này không cần là đồ thị con cảm sinh. Số $\operatorname{ex}(n, H)$ là số cạnh lớn nhất của một đồ thị trên $n$ đỉnh không có $H$. Đồ thị $T_r(n)$ là đồ thị Turán có $r$ phần, và $t_r(n)$ là số cạnh của nó. Số $\pi(H)$ là mật độ Turán. Các chữ này giống như trong D3.

Một siêu đồ thị là $\mathcal{H}$, và nó là $k$-đều nếu mỗi cạnh có $k$ đỉnh. Tập $[n]$ là $\{1, \ldots, n\}$, và $\binom{[n]}{k}$ là họ các tập con có kích thước $k$ của nó. Một họ $\mathcal{F}$ là một tập các tập hữu hạn, nên không tập nào xuất hiện hai lần trong nó.

Số $d(A, B)$ là mật độ của các cạnh giữa hai tập đỉnh, và $d(v)$ là bậc của một đỉnh. Số $\delta(G)$ là bậc nhỏ nhất của $G$. Một số nhỏ $\delta$ không có đối số là một tham số đi cùng $\varepsilon$. Hàm $W$ là một graphon, và $t(H, W)$ là mật độ của $H$ trong nó.

Ký hiệu $\log$ là lôgarit tự nhiên, và $\log_2$ có cơ số 2. Ký hiệu $f = o(g)$ nói rằng $f/g$ tiến tới 0 khi $n \to \infty$. Ký hiệu $f = O(g)$ nói rằng $|f| \le C g$ với một hằng số $C$.

Một tham chiếu như “D3, Mục 8.2” chỉ tới một mục của D3.

## Bốn phần

Phần I, Chương 1 đến 3, nói về các bài toán Turán cho đồ thị. Chương 1 nghiên cứu các đồ thị ở gần cận của định lý Turán. Chương 2 tìm số hạng đầu của $\operatorname{ex}(n, H)$ cho mọi đồ thị $H$ không phải là đồ thị hai phía. Chương 3 nói về các đồ thị hai phía $H$, khi đó cấp tăng thường chưa được biết.

Phần II, Chương 4 và 5, có bổ đề chính quy Szemerédi và các ứng dụng của nó. Chương 4 chia các đỉnh của một đồ thị thành các nhóm mà giữa chúng các cạnh gần như ngẫu nhiên. Chương 5 đếm các đồ thị con trong một phân hoạch như vậy. Chương chứng minh rằng với một đồ thị có ít tam giác, ta có thể xóa một ít cạnh để không còn tam giác nào, và từ đó suy ra định lý Roth.

Phần III, Chương 6 đến 9, nói về các họ tập hợp. Chương 6 có các định lý cổ điển của Sperner, của Erdős, Ko và Rado, và của Kruskal và Katona. Chương 7 tìm các hoa hướng dương và nghiên cứu các họ đóng với phép hợp. Chương 8 và 9 chặn kích thước của một họ bằng số chiều của một không gian vectơ hoặc đa thức.

Phần IV, Chương 10 đến 12, làm việc với mọi đồ thị lớn cùng một lúc. Chương 10 tìm các bất đẳng thức giữa các mật độ, với sự giúp đỡ của máy tính. Chương 11 dựng một không gian trong đó một dãy đồ thị có giới hạn. Chương 12 chứng minh định lý container và dùng nó để đếm.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến, và chương trình của @fig:d7-chapter-graph kiểm tra điều này theo từng mục. Một vài mục nêu tên một kết quả trước đó chỉ để so sánh, và một lộ trình có thể bỏ kết quả ấy ra ngoài.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.1 đến 1.5 và 2.1 đến 2.4, và Chương 12 trừ Mục 12.8.
- Lộ trình tới D8 Tổ hợp cộng tính: Mục 1.1 đến 1.5, 2.1 đến 2.4 và 2.6, và Chương 4 và 5. Tiếp theo là Mục 9.1 đến 9.7, 12.1 đến 12.5 và 12.8.
- Lộ trình tới D23 Hình học liên thuộc và phương pháp đa thức: Mục 6.1, và Chương 3, 8 và 9.
- Đồ thị dày: Chương 1, 2, 4, 5, 10 và 11. Mục 10.7 còn dùng một bài tập của Chương 6, và bài tập này cần Mục 6.7.
- Các hệ tập: Chương 6 đến 9.
- Một khóa học một học kỳ gồm hai nửa. Nửa thứ nhất là Mục 1.1 đến 1.5, 2.1 đến 2.4, 3.1 đến 3.4, 4.1 đến 4.4 và 5.1 đến 5.5. Tiếp theo là Mục 6.1 đến 6.7, 8.1 đến 8.5, 9.1, 9.4, 9.5 và 12.1 đến 12.6. Khóa học kết thúc bằng cột mốc và các ứng dụng đầu tiên của nó.

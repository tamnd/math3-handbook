---
title: Cách dùng cuốn sách này
source: content/F5-computability/00-front/01-f5-how-to-use.md
source_hash: "87c14051"
translator: agent
reviewed_by: ""
---

Có chương trình nào đọc một chương trình bất kỳ và cho biết nó có dừng hay không? Có phương pháp nào nhận một phương trình bất kỳ như $x^3 + y^3 + z^3 = 33$ và cho biết nó có nghiệm nguyên hay không? Có máy nào đọc một câu của số học và cho biết nó có đúng hay không? Câu trả lời cho cả ba câu hỏi là không, và cuốn sách này chứng minh điều đó. Để chứng minh rằng không có thuật toán nào, trước hết ta cần một định nghĩa chính xác của thuật toán. F2 Logic đã dùng các từ “tính được”, “quyết định được” và “liệt kê được” với nghĩa thông thường của chúng, và đã phát biểu một số định lý về chúng mà không chứng minh. Cuốn sách này làm cho các từ đó trở nên chính xác, chứng minh phần lớn các định lý đó, và đi tiếp tới các giới hạn của tính toán. @fig:f5-chapter-graph cho thấy bốn phần của cuốn sách, các chương trong mỗi phần, và cách các phần phụ thuộc vào nhau.

::: figure fig:f5-chapter-graph {fig=f5-front-chapter-graph width=0.95}
Bốn phần của cuốn sách này và các chương trong mỗi phần. Một mũi tên từ một phần tới một phần khác nói rằng phần thứ hai dùng phần thứ nhất. Một mũi tên suy ra được từ một chuỗi các mũi tên khác thì không được vẽ, nên các phần tạo thành một chuỗi. Phần I, được tô bóng, chứa các mô hình tính toán mà mọi phần sau đều dùng. Phần cốt lõi của cuốn sách là các Chương 1 đến 4 và 6 đến 8.
:::

## Vì sao nên đọc

Máy tính chạy các chương trình, và mọi lập trình viên đều đã gặp một chương trình không bao giờ dừng. Cuốn sách này chỉ ra rằng đó là một định luật của toán học chứ không phải một điểm yếu của công cụ: không chương trình nào quyết định được, với mọi chương trình, chương trình đó có dừng hay không. Cùng ý tưởng đó, một máy được cho ăn chính mô tả của nó, chứng minh các định lý bất toàn của Gödel, định lý Tarski về chân lý và định lý Church về bài toán quyết định của logic. Nó cũng chỉ ra rằng một mô tả ngắn của một xâu là không tính được, và rằng bài toán thứ mười của Hilbert, bài toán quyết định một phương trình đa thức có nghiệm nguyên hay không, không có thuật toán. Định lý cuối đó, của Matiyasevich, Robinson, Davis và Putnam, là cột mốc của cuốn sách.

Cuốn sách có hai mặt. Mặt thứ nhất là khẳng định: bốn mô hình tính toán khác nhau, máy thanh ghi, máy Turing, các hàm đệ quy và phép tính λ, tính cùng các hàm. Đây là bằng chứng chính cho luận đề Church-Turing, luận đề nói rằng các hàm này đúng là các hàm mà một thuật toán tính được. Mặt thứ hai là phủ định: có những bài toán mà không thuật toán nào giải được, và ta có thể so sánh và xếp hạng chúng. Một số bài toán khó hơn bài toán dừng. Một số nằm ngặt giữa các bài toán quyết định được và bài toán dừng.

Khi đọc xong cuốn sách, bạn có thể:

- viết chương trình cho máy thanh ghi, máy Turing và phép tính λ, chạy chúng trong các trình mô phỏng của cuốn sách, và đọc và kiểm tra các vết chạy của chúng;
- chứng minh rằng các mô hình này và các hàm đệ quy bộ phận tính cùng các hàm, và dùng luận đề Church-Turing một cách cẩn thận;
- chứng minh rằng hàm Ackermann-Péter tính được nhưng không đệ quy nguyên thủy;
- dựng một máy vạn năng, chứng minh định lý s-m-n, và chứng minh rằng bài toán dừng là không quyết định được;
- quy dẫn một bài toán về một bài toán khác, và chứng minh tính không quyết định được của bài toán tương ứng Post, bài toán từ cho nửa nhóm và tính hằng đúng của các câu bậc nhất;
- chứng minh định lý Rice, định lý Rice-Shapiro và định lý đệ quy Kleene, và viết một chương trình in ra chính nó;
- chứng minh rằng một tập là quyết định được khi và chỉ khi nó và phần bù của nó đều liệt kê được bằng thuật toán;
- chứng minh tính biểu diễn được của các hàm tính được trong số học Robinson, các định lý bất toàn và định lý Tennenbaum, mà F2 đã phát biểu;
- đặt một tập vào phân cấp số học, và chứng minh định lý Post về các bước nhảy;
- chứng minh rằng các tập sáng tạo là đầy đủ, dựng một tập đơn giản, và theo dõi phương pháp ưu tiên của Friedberg và Muchnik;
- chứng minh rằng độ phức tạp Kolmogorov là không tính được, và chứng minh định lý bất toàn của Chaitin;
- theo dõi chứng minh rằng mọi tập liệt kê được bằng thuật toán đều là tập Diophantus, và nói vì sao bài toán thứ mười của Hilbert không có thuật toán;
- chuyển giữa các mô hình tính toán với một mất mát thời gian đa thức, và đọc định lý Cook-Levin như một dạng bị chặn của định lý Church.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong F2 Logic. Nó cũng dành cho người lớn tự học muốn có lý thuyết tính toán với chứng minh đầy đủ, nhiều hình vẽ và các chương trình để chạy. Lập trình viên muốn biết một máy tính không làm được gì có thể đọc một lộ trình ngắn hơn qua cuốn sách (xem “Các lộ trình đọc” bên dưới). D14 Độ phức tạp tính toán, F13 Lý thuyết chứng minh và F21 Tính ngẫu nhiên thuật toán bắt đầu từ cuốn sách này, và F15 Lịch sử toán học hiện đại dùng nó.

Bạn cần phép quy nạp, các định nghĩa đệ quy, các tập đếm được và lập luận đường chéo của F1 Chứng minh. Từ F2, bạn cần logic mệnh đề và logic bậc nhất, định lý đầy đủ, số học Peano và số học Robinson, các công thức bị chặn, các số Gödel, hàm $\beta$ và các phát biểu của các định lý bất toàn. Hãy làm bài kiểm tra @sec:f5-are-you-ready trước. Bài này mất khoảng 45 phút. Mỗi đáp án nêu tên mục của F1 hoặc F2 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và ví dụ. Một định lý mà cuốn sách phát biểu không chứng minh thì nói rõ điều đó, và nêu tên một nguồn.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng chương trình viết bằng ngôn ngữ Go. Nhiều chương trình là trình mô phỏng: một máy thanh ghi, một máy Turing, một bộ tính giá trị các hàm đệ quy, một bộ rút gọn các λ-hạng thức. Mỗi trình mô phỏng in ra lần chạy của nó dưới dạng một vết chạy, mỗi dòng một cấu hình, theo cùng dạng với các bảng trong văn bản. Các chương trình khác là bộ biến đổi chương trình, như chương trình vạn năng, định lý s-m-n và phép quy dẫn từ một máy về một tập quân domino. Các chương trình nằm trong thư mục `examples/F5` của mã nguồn cuốn sách, cùng các phép thử kiểm tra mỗi vết chạy mà văn bản in ra. Phần lớn các hình của cuốn sách được vẽ từ đầu ra của một chương trình như vậy.
6. Lean. Một số định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có các hàm đệ quy bộ phận, máy Turing, bài toán dừng và định lý Rice. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. Phần ghi chú của mỗi chương nêu tên các định lý của Mathlib về chủ đề của chương, và một bài tập yêu cầu một chứng minh trong Lean. Bạn có thể bỏ qua chúng. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Hãy chạy máy trước khi đọc chứng minh. Định nghĩa của một máy thì ngắn, và rất dễ đọc nó mà không thấy nó làm gì. Hãy gõ một máy từ văn bản vào trình mô phỏng, chạy nó trên một đầu vào nhỏ, và so sánh vết chạy của nó với bảng trên trang sách. Rồi thay đổi một lệnh và xem điều gì hỏng.

Hãy vẽ phép quy dẫn trước khi viết nó. Phần lớn các chứng minh tính không quyết định được trong cuốn sách này có cùng một dạng: giả sử có một máy quyết định một bài toán, dựng từ nó một máy quyết định một bài toán khác, và đi tới một mâu thuẫn. Hãy vẽ máy mà bạn giả sử như một chiếc hộp, vẽ máy mới bao quanh nó, và ghi các ánh xạ tính được lên các mũi tên. Hình mở đầu của mỗi chứng minh như vậy cho thấy bức tranh này.

Hãy đọc “theo luận đề Church-Turing” như một lời hứa. Khi văn bản nói rằng một hàm tính được theo luận đề, nó có nghĩa là có thể viết một chương trình cho hàm đó, và bạn có thể viết nó. Các chương đầu viết đầy đủ các chương trình như vậy. Các chương sau viết chúng bằng lời, và bạn có thể kiểm tra một vài chương trình trong số đó bằng các trình mô phỏng.

Hãy giữ hai loại phát biểu tách biệt. “Mọi tập trong lớp này đều quyết định được” được chứng minh bằng cách đưa ra một thuật toán. “Tập này không quyết định được” được chứng minh bằng cách chỉ ra rằng không thuật toán nào làm được, và điều đó cần định nghĩa chính xác. Phần lớn các lỗi trong chủ đề này đến từ việc trộn lẫn hai loại.

## Ký hiệu

Một hàm bộ phận từ $\mathbb{N}$ tới $\mathbb{N}$ được viết là $f \colon \mathbb{N} \rightharpoonup \mathbb{N}$. Ta viết $f(x)\!\downarrow$ khi $f$ xác định tại $x$ và $f(x)\!\uparrow$ khi nó không xác định, và $f(x) \simeq g(x)$ khi cả hai vế cùng không xác định hoặc cùng xác định và bằng nhau. Chương trình có chỉ số $e$ tính hàm bộ phận $\varphi_e$, và $W_e$ là miền xác định của nó. $K$ là tập dừng $\{e : \varphi_e(e)\!\downarrow\}$. Hàm ghép cặp của F1 được viết là $\pi(x, y)$, và $\mu y$ là toán tử số nhỏ nhất. $T(e, x, s)$ là vị từ Kleene và $U$ là hàm đọc đầu ra của một phép tính. Các phép quy dẫn là $A \le_m B$, $A \le_1 B$ và $A \le_T B$, và $A'$ là bước nhảy của $A$. Các bậc của các tập quyết định được và của $K$ là $\mathbf{0}$ và $\mathbf{0}'$. Các lớp của phân cấp số học là $\Sigma_n$, $\Pi_n$ và $\Delta_n$. Trong phép tính λ, $\lambda x.M$ là một phép trừu tượng hóa, $M \to_\beta N$ là một bước rút gọn và $M \twoheadrightarrow_\beta N$ là một dãy các bước, và $c_n$ là số Church của $n$. Trong Chương 12, $C(x)$ là độ phức tạp Kolmogorov thường của một xâu $x$ và $K(x)$ là độ phức tạp không tiền tố của nó, và đối số $x$ phân biệt nó với tập dừng $K$. Trong Chương 14, $t_M(n)$ là thời gian của một máy $M$ và $A \le_p B$ là một phép quy dẫn trong thời gian đa thức. Một tham chiếu như “F2, Định lý 11.6” chỉ tới một phát biểu được đánh số trong F2.

## Bốn phần

Phần I, các Chương 1 đến 5, nói về các mô hình tính toán. Chương 1 định nghĩa máy thanh ghi, các hàm tính được và các tập quyết định được, và chỉ ra cách các số mã hóa các xâu và các danh sách. Chương 2 định nghĩa máy Turing và chứng minh rằng nó tính cùng các hàm như máy thanh ghi. Chương 3 nghiên cứu các hàm đệ quy nguyên thủy, các hàm luôn dừng, và hàm Ackermann-Péter, hàm tính được nhưng không đệ quy nguyên thủy. Chương 4 thêm phép tìm kiếm không bị chặn, chứng minh rằng các hàm đệ quy bộ phận chính là các hàm tính được, và bàn về luận đề Church-Turing. Chương 5 là phép tính λ, một mô hình tính toán không có máy nào cả.

Phần II, các Chương 6 đến 8, nói về tính không quyết định được. Chương 6 dựng một chương trình vạn năng và chứng minh rằng bài toán dừng là không quyết định được. Chương 7 so sánh các bài toán bằng các phép quy dẫn, chứng minh định lý Rice, và tìm ra các bài toán không quyết định được về quân domino, từ và logic bậc nhất. Nó cũng phát biểu, không chứng minh, rằng bài toán lát mặt phẳng không quyết định được. Chương 8 nghiên cứu các tập liệt kê được bằng thuật toán và chứng minh định lý đệ quy Kleene.

Phần III, các Chương 9 đến 11, nói về logic và phân cấp của các bài toán không giải được. Chương 9 chứng minh các định lý bất toàn của Gödel từ bài toán dừng. Với định lý thứ hai, nó lấy hai trong số các điều kiện suy dẫn được từ tài liệu. Nó cũng chứng minh định lý biểu diễn và định lý Tennenbaum, những định lý mà F2 đã phát biểu không chứng minh. Chương 10 xếp hạng các tập theo các lượng từ định nghĩa chúng và theo các lời sấm quyết định chúng. Chương 11 nghiên cứu các bậc không giải được và giải bài toán Post bằng phương pháp ưu tiên.

Phần IV, các Chương 12 đến 14, áp dụng lý thuyết. Chương 12 đo lượng thông tin trong một xâu bằng mô tả ngắn nhất của nó. Chương 13 chứng minh rằng bài toán thứ mười của Hilbert không có thuật toán, cột mốc của cuốn sách. Chương 14 đếm các bước của một phép tính và xây cây cầu tới các lớp P và NP và tới định lý Cook-Levin.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các Chương 1 đến 4 và 6 đến 8 là phần cốt lõi, và phần lớn các lộ trình bắt đầu với chúng. Các lộ trình dưới đây thêm các chương cho mục tiêu mà bạn có. Một lộ trình có thể lấy các kết quả mà nó trích dẫn từ một chương nó bỏ qua, như chúng được phát biểu, và phần Kiến thức cần có của mỗi chương nêu tên các kết quả đó.

- Tới tính bất toàn: phần cốt lõi, rồi Chương 9.
- Tới cột mốc: phần cốt lõi, rồi các Chương 9 và 13.
- Tới các bậc và phân cấp: phần cốt lõi, rồi các Chương 9, 10 và 11.
- Cho lập trình viên: các Chương 1, 2, 5, 6, 7, 12 và 14.
- Tới D14 Độ phức tạp tính toán: các Chương 1, 2, 4, 6, 7, 10 và 14.
- Tới F21 Tính ngẫu nhiên thuật toán: phần cốt lõi, rồi các Chương 9, 10 và 12.
- Một khóa học một học kỳ: các Chương 1 đến 4 và 6 đến 9.

Một số mục ở cuối một chương có chữ “Liên kết” trong tiêu đề. Chúng nối chương với một cuốn sách không phải là kiến thức cần có của cuốn sách này. Các cuốn sách đó là D2 Tổ hợp cho các ôtômat hữu hạn, F4 Toán học hình thức cho các hạng thức có kiểu và F3 Lý thuyết tập hợp cho các số thứ tự. Các cuốn còn lại là T1 Lý thuyết số sơ cấp cho phương trình Pell và D12 Thuật toán cho các lớp P và NP. Bạn có thể bỏ qua chúng, và không chương nào về sau cần đến chúng.

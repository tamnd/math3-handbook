---
title: Cách dùng cuốn sách này
source: content/G1-topology/00-front/01-g1-how-to-use.md
source_hash: "2dec5440"
translator: agent
reviewed_by: ""
---

Trong N3 bạn đã học các không gian mêtric. Một khoảng cách cho các hình cầu mở, các hình cầu mở cho các tập mở, và các tập mở cho sự hội tụ, tính liên tục, tính compact và tính liên thông. Nhiều chứng minh của N3 chỉ dùng ba sự kiện về các tập mở. Tập rỗng và cả không gian là mở, một hợp của các tập mở là mở, và giao của hai tập mở là mở. Cuốn sách này lấy ba sự kiện đó làm tiên đề. Một tập cùng một họ tập con thỏa mãn chúng là một không gian tôpô, và cuốn sách hỏi định lý nào của N3 vẫn đúng trong một không gian tôpô và định lý nào cần thêm điều kiện. Câu trả lời cho ta một chiếc thang các điều kiện trên một không gian, từ yếu nhất đến tính khả mêtric. Cuốn sách kết thúc ở cột mốc của Chương 9, định lý Tychonoff: mọi tích của các không gian compact đều compact. Chứng minh dùng siêu lọc, và định lý này tương đương với tiên đề chọn của F3. @fig:g1-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:g1-chapter-graph {fig=g1-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong bốn phần, với tên rút gọn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Mỗi phần dùng mọi phần đứng trước nó.
:::

## Vì sao nên đọc

Tôpô là ngôn ngữ của tính liên tục. Giải tích dùng nó cho các không gian hàm, nơi không có một khoảng cách nào cho đúng kiểu hội tụ cần có. Hình học dùng nó cho các mặt và các đa tạp, vốn được tạo ra bằng cách dán các mảnh của mặt phẳng. Đại số dùng nó cho các nhóm như đường tròn và các nhóm ma trận, và logic dùng nó cho các không gian siêu lọc. Trong mỗi trường hợp, cùng một danh sách ngắn các ý tưởng làm nên công việc: tập mở, ánh xạ liên tục, tích và thương, tính compact và tính liên thông. Một thư viện toán học hình thức như Mathlib phát biểu mọi giới hạn của nó bằng các ý tưởng này, với bộ lọc là công cụ chính, và bài tập Lean của mỗi chương cho thấy cách làm.

Học xong cuốn sách, bạn có thể:

- định nghĩa một tôpô bằng tập mở, tập đóng, một toán tử bao đóng, lân cận, một cơ sở hay một tiền cơ sở, và chuyển qua lại giữa các cách đó;
- xây dựng không gian con, tích, thương và các không gian dán từ nhiều mảnh, và chứng minh các ánh xạ là liên tục bằng các tính chất phổ dụng;
- chứng minh một không gian là liên thông, liên thông đường, compact hay compact địa phương, và dùng các tính chất này để phân biệt các không gian;
- đặt một không gian lên chiếc thang các tiên đề đếm được và tiên đề tách, và đưa ra một phản ví dụ cho mỗi bậc không thỏa;
- chứng minh bổ đề Urysohn và định lý mở rộng Tietze, và dùng các phân hoạch đơn vị;
- làm việc với lưới và bộ lọc khi dãy không đủ dùng, và đặc trưng tính compact bằng siêu lọc;
- chứng minh định lý Tychonoff bằng siêu lọc, và nói rõ nó đòi hỏi bao nhiêu ở tiên đề chọn;
- chứng minh định lý mêtric hóa Urysohn, và phát biểu định lý Nagata-Smirnov và định lý Stone;
- nói được không gian nào khả mêtric đầy đủ hay là không gian Ba Lan, và dùng định lý Baire trong các không gian compact địa phương;
- cho một không gian các ánh xạ liên tục một tôpô đúng, và dùng luật mũ và định lý Ascoli tổng quát.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong N3 Giải tích thực và F3 Lý thuyết tập hợp. Sách cũng dành cho người lớn tự học và muốn có khung chung của các không gian mà họ đã gặp trong giải tích. G5 Tôpô đại số, G4 Đa tạp, N6 Độ đo và F6 Lý thuyết phạm trù bắt đầu từ nó.

Từ N3 bạn cần nhất Chương 2 đến 6: tập mở và tập đóng, tính đầy đủ, tính compact, tính liên tục và tính liên thông trong không gian mêtric. Chương 11 của cuốn sách này dùng N3, Chương 3 và 9 về tính đầy đủ và định lý Baire. Chương 12 dùng N3, Chương 7 và 10 về hội tụ đều và định lý Arzelà-Ascoli. Từ F3 bạn cần các số thứ tự và số thứ tự không đếm được đầu tiên $\omega_1$ (Chương 3 và 6), và bản số của $\mathbb{R}$ và của tập lũy thừa của nó (Chương 6). Bạn cũng cần tiên đề chọn cùng bổ đề Zorn (Chương 7). Chương 8 và 9 còn dùng các bộ lọc và siêu lọc trên một tập của F3, Chương 9. Nhiều người đọc cũng đã đọc N2 Giải tích nhiều biến và F2 Logic. Cuốn sách này không cần đến chúng, nhưng các mục Liên hệ của nó cho biết chỗ chúng gặp nhau. Hãy làm bài kiểm tra @sec:g1-are-you-ready trước. Bài này mất khoảng 50 phút. Mỗi đáp án nêu tên mục của N3 hay F3 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này, của N3 và của F3 mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một ví dụ nhỏ mà bạn kiểm tra được bằng tay: một tôpô trên ba điểm, một tập con của mặt phẳng, một hình vuông có các cạnh được dán lại. Sau đó mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và F1 dạy cách đọc nó, bắt đầu từ Mục 1.6.
5. Thuật toán. Một số mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/G1` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng liệt kê mọi tôpô trên một tập hữu hạn, tìm quỹ đạo của một tập dưới phép lấy bao đóng và phần bù, phân loại các không gian hữu hạn theo các tiên đề tách, và tính một hàm Urysohn trên một lưới điểm.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.
10. Một bài tập bằng Lean. Bài này yêu cầu bạn phát biểu một kết quả của chương trong Mathlib và chứng minh nó, và lời giải là một chứng minh ngắn đã được kiểm tra bằng Lean 4 và Mathlib. Bạn có thể bỏ qua các bài tập này mà không mất gì cho phần còn lại của cuốn sách.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Phần lớn chúng ngắn, và phần lớn suy ra từ các định nghĩa với một ý tưởng. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy thử mỗi định nghĩa trên các không gian nhỏ. Một tôpô trên hai hay ba điểm, đường thẳng thực với tôpô thông thường, tôpô đối hữu hạn trên $\mathbb{N}$ và không gian số thứ tự $[0, \omega_1)$ cho thấy phần lớn các ý tưởng của cuốn sách. Hãy vẽ hình: một không gian là một miền của mặt phẳng, một tập mở là một miền có bờ nét đứt, một thương là một hình có các cạnh được dán lại. Sau đó hãy đối chiếu mỗi hình với định nghĩa, vì một hình vẽ có thể che mất một trường hợp.

Hãy giữ một danh sách các phản ví dụ. Phần lớn tôpô là hiểu biết về điều kiện nào kéo theo điều kiện nào, và mỗi phép kéo theo không đúng có một không gian chỉ ra điều đó. Chương 6 gom các không gian này vào một bảng.

## Ký hiệu

Các không gian là $X$, $Y$ và $Z$, và các điểm của chúng là $x$, $y$ và $z$. Một tôpô là $\mathcal{T}$, và $(X, \mathcal{T})$ là một không gian tôpô; văn bản viết $X$ khi tôpô đã rõ. Các họ tập được viết bằng chữ viết tay, như $\mathcal{B}$ cho một cơ sở và $\mathcal{U}$ cho một phủ mở. $\overline{A}$ hay $\operatorname{cl} A$ là bao đóng của $A$, $\operatorname{int} A$ là phần trong của nó và $\partial A$ là biên của nó. $\mathcal{N}(x)$ là họ các lân cận của $x$, và nó cũng là bộ lọc lân cận của $x$ trong Chương 8.

$\prod_{i \in I} X_i$ là tích của một họ không gian, với các phép chiếu $\pi_i$, và $X^I$ là tích của các bản sao của $X$. $X / {\sim}$ là thương của $X$ theo một quan hệ tương đương, và $X / A$ là thương co tập con $A$ về một điểm. $S^n$ là mặt cầu đơn vị trong $\mathbb{R}^{n+1}$, $D^n$ là hình cầu đơn vị đóng trong $\mathbb{R}^n$ và $\mathbb{R}P^n$ là không gian xạ ảnh thực. $C(X, Y)$ là tập các ánh xạ liên tục từ $X$ vào $Y$, và văn bản nói rõ nó mang tôpô nào. $\omega_1$ là số thứ tự không đếm được đầu tiên của F3, và $\beta X$ là compact hóa Stone-Čech của Chương 9.

Mathlib viết `TopologicalSpace X` cho một tôpô trên một kiểu `X`, `IsOpen s` cho một tập mở, `closure s` cho bao đóng, `𝓝 x` cho bộ lọc lân cận và `Continuous f` cho một ánh xạ liên tục. Các bài tập Lean cho biết mỗi tên có nghĩa gì. Một tham chiếu như “N3, Mục 2.3” chỉ đến một mục của N3.

## Bốn phần

Phần I, Chương 1 đến 3, đưa ra các không gian và các ánh xạ. Phần này phát biểu các tiên đề của một tôpô dưới năm dạng tương đương, và định nghĩa ánh xạ liên tục và phép đồng phôi. Sau đó nó xây dựng các không gian mới từ các không gian cũ dưới dạng không gian con, tích và thương, với mặt xuyến, dải Möbius và mặt phẳng xạ ảnh làm ví dụ. Phần II, Chương 4 đến 7, nghiên cứu các tính chất của không gian: tính liên thông, tính compact, các tiên đề đếm được và các tiên đề tách. Phần này kết thúc với hai định lý tạo ra các hàm liên tục trên một không gian chuẩn tắc, bổ đề Urysohn và định lý mở rộng Tietze. Phần III, Chương 8 và 9, thay dãy bằng lưới và bộ lọc, đặc trưng tính compact bằng siêu lọc, và chứng minh định lý Tychonoff, với compact hóa Stone-Čech là ứng dụng chính. Phần IV, Chương 10 đến 12, quay lại các không gian mêtric. Phần này hỏi không gian nào khả mêtric, không gian nào khả mêtric đầy đủ, và một không gian các ánh xạ liên tục nên mang tôpô nào.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm sách về sau.

- Lộ trình tới cột mốc, định lý Tychonoff: Chương 1 đến 3 và 5, rồi Chương 8 và 9.
- Lộ trình tới đa tạp và tôpô đại số (G4 và G5): Chương 1 đến 7, rồi Mục 10.1, 10.2 và 10.4, và Mục 12.4.
- Lộ trình tới độ đo và giải tích hàm (N6 và N7): Chương 1 đến 3, Chương 5 đến 7, Chương 9, và Chương 11 và 12.
- Lộ trình cho người đọc đã nắm vững không gian mêtric: đọc nhanh Chương 1 đến 3, rồi Chương 6 đến 12.

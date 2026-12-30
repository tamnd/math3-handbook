---
title: "Cách dùng cuốn sách này"
source: content/C7-combinatorial-optimization/00-front/01-c7-how-to-use.md
source_hash: "2b67069e"
translator: agent
reviewed_by: ""
---

Tám thị trấn được nối với nhau bằng mười hai con đường, và tổng độ dài của mọi con đường là 57 km. Một người lái xe muốn xuất phát từ một thị trấn, ghé mỗi thị trấn còn lại đúng một lần rồi về nhà. Lộ trình ngắn nhất là lộ trình nào? Có $5040/2 = 2520$ lộ trình, nên một người kiên nhẫn có thể thử hết. Lộ trình tốt nhất dài 38 km. Với 30 thị trấn, số lộ trình là một số có 31 chữ số, và không máy tính nào thử hết được.

Bốn câu hỏi khác trên cùng bản đồ trông rất giống câu hỏi này. Đường ngắn nhất giữa hai thị trấn A và G dài 15 km. Mạng đường rẻ nhất nối mọi thị trấn dài 31 km. Cách rẻ nhất để ghép các thị trấn thành bốn cặp tốn 18 km. Và nếu ta chia các thị trấn thành hai nhóm, thì nhiều nhất 48 trong 57 km đường chạy giữa hai nhóm. Mỗi câu hỏi có hữu hạn ứng viên, và lần nào số ứng viên cũng bùng nổ. Vậy mà ba câu hỏi đầu có thuật toán nhanh, còn với câu hỏi cuối và với lộ trình thì ta chưa biết thuật toán nhanh nào.

Đằng sau mỗi câu hỏi đó còn có một câu hỏi thứ hai. Làm sao thuyết phục một người bạn rằng không lộ trình nào ngắn hơn 38 km, mà không đưa ra danh sách 2520 lộ trình? Hãy vẽ một hình tròn quanh mỗi thị trấn, với bán kính 3 quanh hai thị trấn A và F và bán kính 2 quanh sáu thị trấn còn lại. Hãy đo dọc theo các con đường. Khi đó không có hai hình tròn nào chồng lên nhau, vì tổng của hai bán kính không bao giờ lớn hơn khoảng cách giữa hai thị trấn. Mỗi lộ trình đi vào và đi ra khỏi mỗi hình tròn, nên độ dài của nó ít nhất bằng hai lần tổng các bán kính, tức là $2 \cdot 18 = 36$. Bây giờ hãy đào một con hào rộng 1 bao quanh cả hai hình tròn của C và F. Mỗi lộ trình đi qua con hào này ít nhất hai lần, và như vậy có thêm ít nhất 2 km. Vậy mỗi lộ trình dài ít nhất 38 km. Chín con số của chứng minh này là một nghiệm của một bài toán quy hoạch tuyến tính, bài toán đối ngẫu của bài toán cho lộ trình. Phần lớn các thuật toán trong cuốn sách này tìm ra một chứng minh như vậy cùng với đáp án của chúng. @fig:c7-chapter-graph cho thấy mười hai chương của cuốn sách trong năm phần và cách chúng phụ thuộc vào nhau.

::: figure fig:c7-chapter-graph {fig=c7-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của năm phần. Chương 12, được tô nền, chứa cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Điều này cũng đúng với các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ các mũi tên mà không dãy mũi tên nào khác cho được. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Một công ty phải gửi từng bưu kiện, xếp từng ca làm việc và đặt từng đường cáp. Mỗi việc đó là một lựa chọn trong một danh sách hữu hạn nhưng dài đến mức không đọc hết được. Cuốn sách này xử lý các lựa chọn như vậy bằng một phương pháp. Hãy viết các ứng viên thành những điểm có tọa độ 0 và 1. Hãy lấy bao lồi của chúng, và mô tả nó bằng các bất đẳng thức tuyến tính. Khi đó một bài toán quy hoạch tuyến tính tìm ra ứng viên tốt nhất, và bài toán đối ngẫu chứng minh rằng nó là tốt nhất.

Với một số bài toán, các bất đẳng thức ít và đơn giản, và phương pháp cho một thuật toán nhanh. Với các cặp ghép của một đồ thị, số bất đẳng thức lớn theo hàm mũ, và năm 1965 Edmonds đã cho thấy điều đó không quan trọng. Với các lộ trình trên một bản đồ, không ai biết hết các bất đẳng thức. Ngay cả khi đó một phần của chúng vẫn có ích, vì bài toán quy hoạch tuyến tính cho một cận, và ta có thể so sánh một thuật toán tốt với cận ấy. Đó là con đường tới cột mốc của cuốn sách. Thuật toán của Christofides và Serdyukov tìm được một lộ trình dài không quá 3/2 lần lộ trình ngắn nhất, với mọi bảng khoảng cách thỏa mãn bất đẳng thức tam giác.

Khi học xong cuốn sách, bạn có thể:

- viết một bài toán tổ hợp thành một bài toán quy hoạch tuyến tính trên một đa diện lồi, và chứng minh rằng các góc của nó có tọa độ nguyên hoặc chỉ ra một góc không như vậy;
- đọc một định lý dạng “số lớn nhất bằng số nhỏ nhất” từ bài toán đối ngẫu của một bài toán quy hoạch tuyến tính;
- tìm luồng có chi phí nhỏ nhất, mọi lát cắt nhỏ nhất của một mạng, và một cặp ghép hoàn hảo rẻ nhất cùng chứng minh của nó;
- lập lộ trình cho một người đưa thư phải đi qua mọi con phố, và giải thích vì sao lộ trình qua mọi thị trấn khó hơn nhiều;
- tìm một tập độc lập trong cả hai matroid, và tìm cực tiểu của một hàm dưới môđun;
- làm tròn nghiệm của một bài toán quy hoạch tuyến tính hoặc quy hoạch nửa xác định, và chứng minh bạn mất bao nhiêu;
- xây dựng một thuật toán xấp xỉ nâng giá lên cho đến khi trả đủ;
- chứng minh tỉ số 3/2 cho lộ trình, và nói chính xác những gì đã biết ở dưới 3/2;
- tính một cận dưới cho một lộ trình, và dùng nó để chứng minh rằng một lộ trình đã cho là ngắn nhất.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong C4 Tối ưu hóa, D3 Lý thuyết đồ thị và D12 Thuật toán. Người lớn tự học ở nhà cũng dùng được sách, vì mỗi bài tập có lời giải hoặc gợi ý. C32 Quy hoạch nửa xác định và tổng bình phương, C33 Quy hoạch nguyên và C34 Thiết kế cơ chế bắt đầu từ cuốn sách này.

Bạn cần những phần sau của các cuốn sách trước.

- Từ C4: các tập đa diện và bổ đề Farkas ở Chương 1, quy hoạch tuyến tính và phương pháp đơn hình ở Mục 5.1 đến 5.5, và tính đối ngẫu ở Mục 5.6. Chương 7 và 12 còn dùng đối ngẫu Lagrange ở Chương 4 và nhánh và cận ở Mục 12.5. Chương 11 còn cần quy hoạch nửa xác định ở Mục 9.7.
- Từ D3 và D1: cây, đường đi Euler, và các định lý về cặp ghép của Hall và Kőnig, có trong D1. Các thuật toán của Kruskal và Dijkstra nằm ở D1, Mục 11.4 và 16.6. Định lý Menger nằm ở D3, Chương 1. Công thức Tutte và Berge cùng các bông hoa của Edmonds nằm ở D3, Chương 2.
- Từ D12: đường đi ngắn nhất và cây khung ở Chương 6 và 7, matroid ở Mục 7.5, quy hoạch động ở Chương 8, luồng và lát cắt ở Chương 9, và các bài toán NP-đầy đủ ở Chương 11.
- Từ A1: định thức, và các ma trận nửa xác định dương ở Chương 12.
- Từ P1: kỳ vọng ở Mục 4.1 đến 4.4. Chương 11 còn dùng phân phối chuẩn ở Mục 6.3.

Bạn không cần lý thuyết độ đo, giải tích hàm hay lý thuyết độ phức tạp ngoài D12. Cuốn sách không nhắc lại phương pháp đơn hình, thuật toán bông hoa không có chi phí, hay các thuật toán tìm luồng lớn nhất. Nó nói lại chúng làm được gì và nêu tên mục có chúng. Hãy làm bài kiểm tra @sec:c7-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi với các con số. Thường đó là một câu hỏi trên bản đồ tám thị trấn, hoặc trên một đồ thị có năm hay sáu đỉnh mà bạn vẽ được. Chương giải thích câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Một khái niệm tổng quát được gặp lần đầu trên một đồ thị nhỏ. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi thuật toán đi kèm một chứng minh rằng nó dừng, một chứng minh rằng đáp án của nó đúng hoặc gần với đáp án tốt nhất, và một cận cho thời gian của nó. Mỗi chương có các chương trình viết bằng ngôn ngữ Go cho những thuật toán chính. Chúng nằm trong thư mục `examples/C7` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có matroid, cặp ghép, ma trận unimodular và định lý Birkhoff. Nó không có luồng, không có lý thuyết về hàm dưới môđun và không có thuật toán xấp xỉ, nên nhiều định lý của cuốn sách này vẫn đang chờ một chứng minh hình thức ở đó. Sau một số phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần cả một cuốn sách riêng. Ví dụ là các kết quả về độ khó ở Chương 10 đến 12 và các cận dưới ở Mục 6.8. Văn bản đánh dấu từng định lý như vậy và cho biết có thể tìm chứng minh của nó ở đâu. Một vài chứng minh của cuốn sách này có dùng một định lý như thế, phần lớn để có một cận về thời gian, và lần nào văn bản cũng nói rõ điều đó. Chẳng hạn, đó là định lý về bài toán tách ở Mục 2.8 và các phương pháp cho bài toán quy hoạch nửa xác định ở Mục 11.5.

Môn học này tiến rất nhanh, và một số kết quả còn mới hơn cuốn sách này. Ở đây, một kết quả mới chỉ có dưới dạng bản thảo được gọi là một tuyên bố. Văn bản cho ngày tháng và đường liên kết của nó, và nói rằng chưa có người phản biện nào kiểm tra nó. Không định lý nào của cuốn sách này là một tuyên bố như vậy, và không chứng minh nào dùng một tuyên bố như vậy.

## Cách đọc

Hãy cầm bút chì và vẽ đồ thị ra. Gần như mọi chứng minh trong cuốn sách này đều có thể thấy trên một đồ thị có nhiều nhất tám đỉnh, và các chương trình trong `examples/C7` cho bạn thay đổi các con số.

Hai thói quen sẽ có ích.

Thứ nhất, hãy đòi chứng chỉ. Nếu một thuật toán nói rằng 38 là tốt nhất, hãy hỏi bảng ngắn nào chứng minh điều đó. Với một đường đi ngắn nhất, bảng là một số cho mỗi thị trấn. Với một luồng, nó là một lát cắt. Với một cặp ghép, nó là một hệ hình tròn và hào. Nếu bạn kiểm tra được bảng bằng tay, bạn không phải tin vào chương trình.

Thứ hai, hãy hỏi một định lý nói về những số nào. Cùng các bất đẳng thức đó có một nghiệm tốt nhất trong các phân số và một nghiệm tốt nhất trong các số nguyên. Nếu hai giá trị trùng nhau thì bài toán dễ, và việc biết vì sao là đáng giá. Nếu chúng không trùng nhau, thương của chúng cho biết một thuật toán làm tròn phải mất bao nhiêu.

Một vài đối tượng trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Bản đồ tám thị trấn từ A đến H, với độ dài của mười hai con đường.
- Tam giác, mà cặp ghép phân số tốt nhất của nó có ba cạnh với giá trị 1/2.
- Chu trình có năm đỉnh, rất xa với đồ thị hai phía và có một nghiệm tốt bằng các vectơ.
- Hai tam giác nối với nhau bằng ba đường đi, trên đó cận cho lộ trình quá nhỏ.
- Đồ thị đầy đủ có bốn đỉnh, với 16 cây khung và 3 cặp ghép hoàn hảo của nó.

## Ký hiệu

$G = (V, E)$ là một đồ thị có $n$ đỉnh và $m$ cạnh, còn $D = (V, A)$ là một đồ thị có hướng với tập cung $A$. Với một tập đỉnh $U$, $\delta(U)$ là tập các cạnh có đúng một đầu trong $U$, và $E[U]$ là tập các cạnh có cả hai đầu trong $U$. Các cung đi ra khỏi $U$ là $\delta^+(U)$, và các cung đi vào $U$ là $\delta^-(U)$. Với một vectơ $x$ có một tọa độ cho mỗi cạnh, $x(F)$ là tổng của $x_e$ trên các cạnh $e$ trong $F$. Vectơ $\chi^F$ có tọa độ 1 trên $F$ và 0 ở các nơi khác.

Chi phí là $c$, khả năng thông qua là $u$ và trọng số là $w$. D12 viết $c$ cho khả năng thông qua, nên hãy cẩn thận khi so sánh hai cuốn sách. Nghiệm gốc là $x$ và nghiệm đối ngẫu là $y$, cùng với $z$ nếu cần chữ thứ hai. Với một tập đa diện $P$, $P_I$ là bao lồi của các điểm có tọa độ nguyên của nó.

$\nu(G)$ là số cạnh lớn nhất của một cặp ghép, $\beta(G)$ là số đỉnh nhỏ nhất của một phủ đỉnh và $\alpha(G)$ là số lớn nhất các đỉnh độc lập. Một matroid là $M = (E, \mathcal{I})$ với hàm hạng $r$, và $M^*$ là đối ngẫu của nó. Với một hàm dưới môđun $f$, $B(f)$ là đa diện cơ sở và $\hat{f}$ là mở rộng Lovász. $X \succeq 0$ nói rằng ma trận đối xứng $X$ là nửa xác định dương, và $\langle C, X \rangle$ là tổng các tích của các phần tử tương ứng.

Tỉ số của một thuật toán xấp xỉ ít nhất là 1 với một bài toán tìm cực tiểu và nhiều nhất là 1 với một bài toán tìm cực đại. Một tham chiếu như “D12, Mục 9.3” chỉ tới một mục của D12.

## Năm phần

Phần I, Chương 1 và 2, có các câu hỏi và công cụ chung. Chương 1 nói thế nào là một thuật toán tốt, chứng chỉ là gì, và ta làm gì nếu một bài toán là NP-khó. Chương 2 mô tả một bài toán bằng một đa diện lồi và đọc các định lý từ bài toán đối ngẫu.

Phần II, Chương 3 và 4, nhìn lại các thuật toán cổ điển. Chương 3 tìm các bài toán quy hoạch tuyến tính đằng sau đường đi ngắn nhất và cây khung. Chương 4 thêm chi phí vào luồng, và đặt mọi lát cắt nhỏ nhất của một mạng vào một cây.

Phần III, Chương 5 và 6, nói về cặp ghép. Chương 5 có thuật toán của Edmonds cho một cặp ghép hoàn hảo rẻ nhất, và bài toán của người đưa thư. Chương 6 chứng minh rằng các bất đẳng thức của thuật toán ấy mô tả đa diện cặp ghép.

Phần IV, Chương 7 đến 9, hỏi khi nào một bài toán quy hoạch tuyến tính có các góc với tọa độ nguyên. Chương 7 có các ma trận unimodular, và các mặt phẳng cắt đầu tiên cho trường hợp không được như vậy. Chương 8 tối ưu trên một matroid và trên giao của hai matroid. Chương 9 bàn về các hàm dưới môđun, vốn đóng vai trò của hàm lồi đối với các tập hợp.

Phần V, Chương 10 đến 12, chấp nhận một đáp án gần với đáp án tốt nhất. Chương 10 làm tròn các bài toán quy hoạch tuyến tính và nâng giá. Chương 11 làm tròn các vectơ bằng một mặt phẳng ngẫu nhiên, và lát cắt của nó trung bình lớn hơn 87 phần trăm lát cắt lớn nhất. Chương 12 có bài toán người du lịch và cột mốc.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến, và chương trình của @fig:c7-chapter-graph kiểm tra điều này theo từng mục.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.1 đến 1.4, 1.6, 1.7, 2.1 đến 2.4, 2.6 và 2.8. Tiếp theo là Mục 3.5, 4.1, 4.2, 4.7, 4.8, 5.1 đến 5.6 và 5.8. Cuối cùng là Mục 6.1 đến 6.3, 6.6 và 12.1 đến 12.5.
- Xấp xỉ: Mục 1.1 đến 1.4, 1.6, 1.7, 2.1 đến 2.3, 3.1 đến 3.3 và 5.1 đến 5.6. Tiếp theo là Chương 10 và 11, và Mục 12.1 đến 12.3.
- Cặp ghép: Mục 1.1 đến 1.4, 1.6 và 1.7, Chương 2, và Mục 3.5, 4.1, 4.2 và 4.7. Tiếp theo là Chương 5 và 6.
- Matroid và hàm dưới môđun: Mục 1.1 đến 1.4, 1.6, 2.1 đến 2.4 và 2.6 đến 2.8. Tiếp theo là Mục 3.5, 4.1, 4.2, 4.7, 7.1, 7.3 và 7.5, và Chương 8 và 9.
- Lộ trình tới C32 Quy hoạch nửa xác định và tổng bình phương: Mục 1.1 đến 1.4 và 1.6, và Chương 2. Tiếp theo là Mục 3.5, 5.1 đến 5.6, 6.1 đến 6.3, 6.8, 10.1 và 10.4, và Chương 11.
- Lộ trình tới C33 Quy hoạch nguyên: Mục 1.1 đến 1.4, 1.6 và 1.7, và Chương 2. Tiếp theo là Mục 3.5, 4.1, 4.2, 4.7, 4.8, 5.1 đến 5.6, 5.8, 5.9, 6.1 đến 6.4, 6.6 và 6.7. Cuối cùng là Chương 7 và Mục 12.1 đến 12.6 và 12.9.
- Lộ trình tới C34 Thiết kế cơ chế: Mục 1.1 đến 1.4, 1.6, 2.1 đến 2.4 và 2.6 đến 2.8. Tiếp theo là Mục 3.1, 3.2, 3.5, 4.1, 4.2, 4.4, 4.5, 4.7, 5.1 và 5.2. Cuối cùng là Mục 7.1, 7.3, 7.5, 8.1, 8.2, 8.4 đến 8.6 và 8.8, và Chương 9.
- Một khóa học một học kỳ: lộ trình ngắn nhất tới cột mốc. Hãy thêm Mục 2.5, 2.7, 7.1 đến 7.3, 7.5, 10.1, 10.2 và 11.1 đến 11.3.

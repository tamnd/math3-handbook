---
title: Cách dùng cuốn sách này
source: content/D1-discrete-mathematics/00-front/01-d1-how-to-use.md
source_hash: "91c4fb4e"
translator: agent
reviewed_by: ""
---

Câu đố Tháp Hà Nội với 64 đĩa cần $2^{64} - 1 \approx 1.8 \cdot 10^{19}$ bước, nhiều hơn $5 \cdot 10^{11}$ năm nếu mỗi giây đi một bước. Trong một phòng có 23 người, xác suất để hai người trong đó có cùng ngày sinh là khoảng $0.507$. Có $1296$ cây trên sáu đỉnh được đánh số, nhưng chỉ có 6 cây khi bạn bỏ các số đi. Sắp xếp trộn xếp một triệu số theo thứ tự trong chưa đầy nửa giây, còn sắp xếp chèn cần gần bảy phút cho cùng danh sách đó trên cùng một máy. Mỗi sự kiện này đến từ cuốn sách này. Cuốn sách dạy bạn đếm các đối tượng hữu hạn, giải các hệ thức truy hồi mà các số đếm cho ra, và chứng minh các định lý đầu tiên về đồ thị, cây, cặp ghép và tô màu. Sách cũng dạy bạn tính xác suất trên các không gian hữu hạn và đo chi phí của một thuật toán. Cuốn sách kết thúc bằng phép phân tích các thuật toán đơn giản bằng ký hiệu O. Sách chứng minh định lý thợ ở dạng đơn giản, và chứng minh rằng thuật toán Dijkstra tìm ra các đường đi ngắn nhất trong một đồ thị. @fig:d1-chapter-graph cho thấy mười sáu chương và cách chúng phụ thuộc vào nhau.

::: figure fig:d1-chapter-graph {fig=d1-front-chapter-graph width=0.95}
Mười sáu chương của cuốn sách này với tên ngắn, tô màu theo phần. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng trực tiếp chương thứ nhất. Chương 1, 2, 3 và 5 nằm ở góc trên bên trái, và Chương 4, chương mà chỉ Chương 14 dùng đến, nằm ở góc dưới bên trái. Chương 9, 10, 12, 13 và 14 chạy dọc hàng thứ hai từ dưới lên, với Chương 11 ở phía trên chúng, và hai chương của Phần IV đi lên ở bên phải. Chương 16 dùng cả bốn phần.
:::

## Vì sao nên đọc

Phần lớn các đối tượng mà một máy tính làm việc cùng là hữu hạn: danh sách, mạng, lịch biểu, mã, tệp dữ liệu. Các câu hỏi về chúng là các câu hỏi của toán rời rạc. Một chương trình phải kiểm tra bao nhiêu trường hợp? Một thuật toán đi bao nhiêu bước trên một đầu vào cỡ $n$? Một nhóm các kỳ thi có xếp vừa vào năm khung giờ không? Bao nhiêu liên kết của một mạng có thể hỏng trước khi mạng bị tách rời? Cuốn sách này cho bạn các công cụ để trả lời những câu hỏi như vậy bằng một chứng minh.

Các phương pháp không nhiều, và chúng trở lại trong mọi cuốn sách sau của kệ rời rạc. Phép đếm bằng một song ánh, phép đếm bằng hai cách, nguyên lý chuồng bồ câu và bao hàm loại trừ giải được phần lớn các bài toán đếm của Phần I. Một hệ thức truy hồi và hàm sinh của nó biến một số đếm thành một công thức. Một đồ thị biến một câu hỏi về một mạng thành một câu hỏi về đỉnh và cạnh. Xác suất trên một không gian hữu hạn và kỳ vọng của một biến ngẫu nhiên cho các chứng minh ngắn rằng một đối tượng tồn tại. Cuốn sách chuẩn bị cho bạn đọc D2 Tổ hợp, D3 Lý thuyết đồ thị, D11 Tổ hợp Olympic và P1 Xác suất, và qua P1 thì đọc D12 Thuật toán.

Học xong cuốn sách, bạn có thể:

- đếm các cách sắp xếp, các cách chọn và các phân hoạch, và chứng minh một số đếm bằng một song ánh hay bằng phép đếm bằng hai cách;
- chứng minh các đồng nhất thức cho hệ số nhị thức bằng phép đếm và bằng đại số, và đếm các đường đi trên lưới bằng nguyên lý phản xạ;
- dùng nguyên lý chuồng bồ câu ở dạng tổng quát và dạng vô hạn, và chứng minh định lý Erdős-Szekeres về dãy con đơn điệu;
- đếm bằng bao hàm và loại trừ: hoán vị không điểm bất động, toàn ánh và hàm phi Euler $\varphi$;
- giải các hệ thức truy hồi tuyến tính hệ số hằng, và chứng minh công thức Binet cho các số Fibonacci;
- tính toán với chuỗi lũy thừa hình thức, giải một hệ thức truy hồi bằng một hàm sinh, và dùng hàm sinh để đếm cây nhị phân, đường Dyck và phân hoạch số nguyên;
- tính các số Stirling cả hai loại và các số Bell từ các hệ thức truy hồi của chúng;
- chứng minh các định lý đầu tiên về đồ thị: bổ đề bắt tay, định lý Euler về chu trình Euler, phép thử đồ thị hai phía bằng chu trình lẻ, và các đặc trưng của cây;
- chạy tìm kiếm theo chiều rộng, tìm kiếm theo chiều sâu và thuật toán Kruskal, và chứng minh những gì chúng tìm ra;
- chứng minh công thức Cayley $n^{n-2}$ cho cây có nhãn bằng mã Prüfer;
- chứng minh các định lý Hall và Kőnig về cặp ghép, tìm một cặp ghép lớn nhất bằng đường tăng, và tìm một cặp ghép ổn định bằng thuật toán Gale và Shapley;
- tô màu đồ thị, dùng công thức Euler cho đồ thị phẳng, và chứng minh định lý năm màu;
- chứng minh các sự kiện Ramsey nhỏ, như $R(3, 3) = 6$, và cận dưới của Erdős bằng phép đếm;
- tính xác suất, kỳ vọng và phương sai trên các không gian hữu hạn, và dùng tính tuyến tính của kỳ vọng và bất đẳng thức Chebyshev;
- phát biểu và chứng minh thời gian chạy của một thuật toán đơn giản bằng ký hiệu O.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất đại học, ngành toán hay ngành khoa học máy tính, đã học xong F1 Chứng minh. Sách cũng dành cho các lập trình viên muốn biết các chứng minh đằng sau các phương pháp mà họ dùng. Sách cũng dành cho người lớn học theo nhịp của mình, cùng một người bạn hay một nhóm học. Học sinh giỏi chuẩn bị cho một kỳ thi Olympic toán cũng có thể đọc. Ngoài các mục Liên kết dưới đây, cuốn sách không dùng đại số tuyến tính, và từ giải tích nó chỉ dùng ba bất đẳng thức cho $e^x$ và $\ln x$, được nêu tên dưới đây. Mọi thứ khác đến từ F1 và đại số phổ thông.

Bạn cần F1 cho ngôn ngữ của chứng minh và cho các chương sau của nó:

- F1, Chương 4: tập hợp, hợp, giao và phần bù, tích Descartes và tập lũy thừa. Chương 1 đếm chúng.
- F1, Chương 5: hàm số, nhất là song ánh và hàm ngược của chúng, dãy như hàm trên $[n]$, và phần nguyên $\lfloor x \rfloor$.
- F1, Chương 6: quan hệ, quan hệ tương đương và các phân hoạch của một tập hợp. Chương 1, 8, 9 và 10 dùng chúng.
- F1, Chương 7: chứng minh quy nạp và quy nạp mạnh, định nghĩa đệ quy, các số Fibonacci, giai thừa, và hệ số nhị thức với quy tắc Pascal và định lý nhị thức. Gần như mọi chương dùng chúng.
- F1, Chương 8: phép chia có dư và ước chung lớn nhất, cho Chương 4 và 5.
- F1, Chương 9: số nguyên tố, đồng dư và hàm phi Euler, cho Mục 3.6 và 5.5.
- F1, Chương 10: tập hữu hạn và tập vô hạn và nguyên lý chuồng bồ câu, cho Chương 4 và 9.

Từ đại số phổ thông, bạn cần đa thức, nghiệm của chúng và công thức nghiệm của phương trình bậc hai cho Chương 6, và phép chia đa thức cho Chương 7. Mục 7.3 nhắc lại phân thức đơn giản. Mục 15.6 dùng bất đẳng thức $1 - x \le e^{-x}$. Mục 16.3 dùng lôgarit tự nhiên và hai bất đẳng thức cho nó, và văn bản nói rõ chỗ dùng.

Hãy làm bài kiểm tra @sec:d1-are-you-ready trước. Bài này mất khoảng 40 phút. Mỗi đáp án nêu tên mục của F1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

D2 Tổ hợp, D3 Lý thuyết đồ thị, D11 Tổ hợp Olympic và P1 Xác suất bắt đầu từ cuốn sách này. D2 dùng Chương 1 đến 9, 11 và 16. D3 dùng Chương 9 đến 13 và phần xác suất của Chương 15. D11 dùng Chương 1 đến 15, và một mục dùng Chương 16. P1 bắt đầu từ các không gian xác suất hữu hạn của Chương 15, và chương về xích Markov của nó dùng các hành trình của Chương 9 và 10 và các hệ thức truy hồi của Chương 6. D12 Thuật toán đi tiếp từ Chương 16.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của F1 mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một trường hợp nhỏ mà bạn có thể đếm hay vẽ bằng tay, rồi đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Nhiều mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/D1` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng liệt kê các hoán vị và các tập con, tính hệ số nhị thức, số Stirling và số phân hoạch, và kiểm tra một danh sách bậc. Chúng cũng chạy các phép tìm kiếm của Chương 10, dựng cây khung nhỏ nhất và mã Prüfer, tìm cặp ghép và cặp ghép ổn định, và tô màu đồ thị. Các chương trình khác mô phỏng ngày sinh và phiếu thưởng, sắp xếp danh sách, và chạy thuật toán Dijkstra.
6. Các khung có tên “Trong Lean”. Phần lớn các định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Khung này cho biết tên của định lý trong Lean và phát biểu của nó theo cách Lean đọc. Bạn có thể bỏ qua các khung này. F1 dạy cách đọc chúng, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Các bài tập đánh dấu (Tính trên máy) yêu cầu bạn chạy một chương trình của chương, sửa nó, hay viết một chương trình. Các bài tập đánh dấu (Lean) yêu cầu bạn phát biểu hay chứng minh một sự kiện nhỏ trong Lean. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó. Nhiều chương kết thúc phần bài tập bằng “Cùng trao đổi”: các câu hỏi để thảo luận với một người bạn hay một nhóm.

Một số mục mang dấu của một cuốn sách khác, như “Liên kết: N1”. Các mục Liên kết này dùng giải tích của N1 Giải tích hay ma trận của A1 Đại số tuyến tính, những thứ mà cuốn sách này không cần. Có bốn mục như vậy. Cuối Mục 5.3 chỉ ra rằng tỉ lệ các hoán vị không điểm bất động dần tới $1/e$. Mục 7.7 đọc một chuỗi lũy thừa hình thức như một hàm có bán kính hội tụ. Cuối Mục 9.7 đếm các hành trình bằng các lũy thừa của ma trận kề, và Mục 11.7 đếm các cây khung bằng một định thức. Bạn có thể bỏ qua một mục Liên kết, và không mục nào không mang dấu này phụ thuộc vào nó.

Cuốn sách phát biểu một vài định lý mà không có chứng minh đầy đủ, vì chứng minh của chúng dài: định lý Tutte về cặp ghép hoàn hảo, định lý Brooks, định lý Vizing, định lý ma trận-cây, và định lý Kuratowski. Mỗi phát biểu đi kèm các ví dụ và phần ngắn của chứng minh. D3 Lý thuyết đồ thị chứng minh cả năm định lý. Định lý bốn màu được phát biểu cùng lịch sử của nó, và Chương 13 chứng minh định lý năm màu.

## Cách đọc

Hãy đếm các trường hợp nhỏ bằng tay. Trước khi đọc chứng minh của một công thức, hãy liệt kê các đối tượng với $n = 3$ hay $n = 4$ rồi so sánh danh sách với công thức. Các danh sách này ngắn, và chúng thường cho thấy vì sao chứng minh đúng. Trước khi đọc một định lý về đồ thị, hãy vẽ hai hay ba đồ thị và thử phát biểu trên chúng. Phần lớn các hình của sách là những danh sách và hình vẽ như vậy.

Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn. Nhiều chứng minh trong cuốn sách này là song ánh hay phép đếm bằng hai cách, và chúng dễ nhớ hơn khi bạn đã giải thích chúng cho người khác. Nếu bạn học cùng người khác, hãy lần lượt thay phiên: một người giải thích một chứng minh trên bảng, và những người khác hỏi vì sao mỗi bước đúng.

Một máy tính giúp thử một công thức trên nhiều giá trị của $n$ và chạy một thuật toán trên một đầu vào lớn. Các chương trình Go của sách tính các số hạng đầu của phần lớn các dãy trong sách. Hãy làm các trường hợp nhỏ bằng tay trước, rồi dùng một chương trình để kiểm tra đáp án của bạn.

## Ký hiệu

Cuốn sách dùng ký hiệu của F1. Với một số nguyên $n \ge 0$, $[n] = \{1, 2, \dots, n\}$, và $\lvert A \rvert$ là cỡ của một tập hữu hạn $A$. Tập các tập con $k$ phần tử của $A$ là $\binom{A}{k}$, và giai thừa giảm là $n^{\underline{k}} = n (n - 1) \cdots (n - k + 1)$. Các số Stirling loại hai và loại một là $S(n, k)$ và $c(n, k)$, và cuốn sách chỉ dùng các số không dấu $c(n, k)$. Các số Fibonacci là $F_n$, các số hoán vị không điểm bất động là $D_n$, các số Bell là $B_n$, và $p(n)$ là số phân hoạch của số nguyên $n$. Hệ số của $x^n$ trong một chuỗi lũy thừa hình thức $A(x)$ là $[x^n] A(x)$.

Một đồ thị là $G = (V, E)$, và $uv$ là cạnh có hai đầu mút $u$ và $v$. Bậc của một đỉnh là $\deg(v)$, tập các đỉnh kề của nó là $N(v)$, và $\delta(G)$ và $\Delta(G)$ là bậc nhỏ nhất và bậc lớn nhất. Sắc số là $\chi(G)$ và chỉ số sắc là $\chi'(G)$. Đồ thị đầy đủ, đường đi và chu trình là $K_n$, $P_n$ và $C_n$. Trong Chương 7 và 11, $C_n$ cũng là số Catalan; văn bản luôn nói rõ nó chỉ cái nào.

Một xác suất là $\mathbb{P}(A)$, một kỳ vọng là $\mathbb{E}[X]$, và một phương sai là $\operatorname{Var}(X)$. Chương 16 viết $f(n) = O(g(n))$, $\Omega(g(n))$ và $\Theta(g(n))$ cho tốc độ tăng của một chi phí. Lôgarit cơ số 2 là $\log_2$, và $\ln$ là lôgarit tự nhiên. Bên trong $O$ và $\Theta$, cuốn sách viết $\log n$ không ghi cơ số, vì hai cơ số cho cùng tốc độ tăng sai khác một hằng số nhân. Một tham chiếu như “F1, Mục 7.6” chỉ đến một mục của F1.

## Bốn phần

Phần I, Chương 1 đến 5, nói về phép đếm. Phần này bắt đầu từ quy tắc cộng và quy tắc nhân, đếm các cách sắp xếp và các cách chọn, và chứng minh các đồng nhất thức cho hệ số nhị thức. Sau đó phần này dùng nguyên lý chuồng bồ câu để chứng minh rằng một đối tượng tồn tại, và dùng bao hàm loại trừ để đếm các đối tượng tránh một danh sách tính chất. Phần II, Chương 6 đến 8, biến các số đếm thành công thức. Phần này giải các hệ thức truy hồi tuyến tính, rồi dùng hàm sinh để giải hệ thức truy hồi và để đếm cây và phân hoạch, và kết thúc bằng các số Stirling và các số Bell. Phần III, Chương 9 đến 14, nói về đồ thị. Phần này định nghĩa đồ thị, hành trình và đồ thị liên thông, và nghiên cứu cây, cặp ghép, tô màu và đồ thị phẳng. Phần này kết thúc bằng các kết quả đầu tiên của lý thuyết Ramsey. Phần IV, Chương 15 và 16, thêm may rủi và chi phí. Chương 15 dựng xác suất trên các tập hữu hạn và dùng nó để chứng minh rằng có các đồ thị với một tính chất cho trước. Chương 16 đo chi phí của các thuật toán, chứng minh định lý thợ ở dạng đơn giản, và chứng minh rằng thuật toán Dijkstra đúng.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và phần lớn chúng dẫn tới một cuốn sách sau.

- Một khóa học đầu tiên trong một học kỳ: Chương 1 đến 6, 9, 10 và 12, Chương 11 trừ Mục 11.5, và Mục 13.1 đến 13.3. Mục 11.5 dùng các số Catalan của Chương 7.
- Lộ trình đếm, hướng tới D2 Tổ hợp: Chương 1 đến 8, rồi Chương 9 đến 11 cho cây và công thức Cayley, và Mục 16.1 đến 16.3 cho ký hiệu O.
- Lộ trình đồ thị, hướng tới D3 Lý thuyết đồ thị: Chương 1, 2 và 9 đến 13, trừ Mục 11.5. Sau đó thêm Chương 3, 4 và 14 cho lý thuyết Ramsey, và Chương 15 cho phương pháp xác suất ở mục cuối của nó.
- Lộ trình khoa học máy tính, hướng tới D12 Thuật toán: Chương 1 đến 3, 5 và 6, Mục 7.1 và 7.4, Chương 9 đến 12, Mục 15.1 đến 15.6 và Chương 16. Hãy chạy cả các chương trình Go.
- Lộ trình xác suất, hướng tới P1 Xác suất: Chương 1 đến 3, 5 và 6, và Mục 15.1 đến 15.6. Thêm Chương 9 và 10 cho các hành trình trên đồ thị mà P1 dùng trong chương về xích Markov.
- Lộ trình Olympic, hướng tới D11 Tổ hợp Olympic: Chương 1 đến 15, với nhiều bài tập ba sao và bốn sao.

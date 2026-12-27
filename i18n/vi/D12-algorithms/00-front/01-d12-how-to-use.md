---
title: "Cách dùng cuốn sách này"
source: content/D12-algorithms/00-front/01-d12-how-to-use.md
source_hash: "4e069dd2"
translator: agent
reviewed_by: ""
---

Sắp xếp trộn xếp một triệu số theo thứ tự với ít hơn 19 triệu phép so sánh, và không có phương pháp nào chỉ so sánh các số mà làm được với ít hơn 18,4 triệu phép so sánh trong trường hợp xấu nhất. Một chương trình đọc một văn bản lớn một lần và dựng một chỉ mục. Sau đó, nó tìm mọi chỗ mà một từ xuất hiện trong một thời gian tăng theo độ dài của từ và chỉ tăng như lôgarit của độ dài văn bản. Một chương trình tìm luồng dầu lớn nhất mà một mạng đường ống có thể chuyển, và cũng chương trình đó chứng minh rằng không có luồng nào lớn hơn. Với các bài toán khác, như tô một bản đồ bằng ba màu, không ai biết một phương pháp nhanh. Chương cuối của cuốn sách này chỉ ra vì sao: một phương pháp nhanh cho một bài toán trong số đó cho một phương pháp nhanh cho mỗi bài toán trong số đó. Cuốn sách này dạy cách thiết kế một thuật toán, cách chứng minh rằng nó đúng, và cách chứng minh một cận cho chi phí của nó. Cột mốc của sách là định lý Cook-Levin, nói rằng tính thỏa được của các công thức Boole là NP-đầy đủ. @fig:d12-chapter-graph cho thấy năm phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:d12-chapter-graph {fig=d12-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong năm phần, với tên ngắn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Phần II được Phần III dùng, và Phần III được Phần IV và V dùng.
:::

## Vì sao nên đọc

D1 Toán rời rạc kết thúc bằng một cái nhìn đầu tiên về thuật toán: tìm kiếm nhị phân, sắp xếp trộn, định lý thợ, thuật toán Dijkstra và cận dưới cho sắp xếp bằng phép so sánh. Cuốn sách này đi tiếp từ đó. Mỗi thuật toán đi kèm một chứng minh rằng nó cho câu trả lời đúng và một chứng minh về chi phí của nó. Chi phí có bốn loại. Đó là chi phí trong trường hợp xấu nhất, chi phí trung bình trên các đầu vào ngẫu nhiên, chi phí kỳ vọng của một thuật toán có các lựa chọn ngẫu nhiên, và chi phí khấu hao của một dãy các thao tác. Cuốn sách dùng xác suất của P1 cho loại thứ hai và thứ ba, và phương pháp thế năng của Chương 1 cho loại thứ tư. Các phương pháp của cuốn sách là công cụ của mỗi lập trình viên làm việc với dữ liệu lớn. Lý thuyết về tính NP-đầy đủ ở cuối sách cho bạn biết khi nào nên dừng việc tìm một phương pháp chính xác và nhanh.

Học xong cuốn sách, bạn có thể:

- nêu mô hình chi phí của một thuật toán, chứng minh nó đúng bằng một bất biến và một biến thiên, và chặn chi phí của nó trong trường hợp xấu nhất, trung bình, theo kỳ vọng và theo khấu hao;
- sắp xếp và chọn bằng đống, sắp xếp nhanh, sắp xếp đếm, sắp xếp theo cơ số và trung vị của các trung vị, và chứng minh rằng cần $\log_2 n!$ phép so sánh trong trường hợp xấu nhất và trung bình;
- giải các hệ thức truy hồi chia để trị bằng định lý Akra-Bazzi, nhân các số nguyên bằng phương pháp Karatsuba, và nhân các đa thức bằng biến đổi Fourier nhanh;
- chọn và phân tích một từ điển hay một hàng đợi ưu tiên: đống nhị phân, cây tìm kiếm cân bằng và bảng băm;
- chứng minh cận $O(m\,\alpha(n))$ cho union-find với hợp theo hạng và nén đường đi;
- tìm các thành phần liên thông mạnh và một thứ tự tôpô của một đồ thị có hướng, và các đường đi ngắn nhất với trọng số âm, từ một nguồn và giữa mọi cặp đỉnh;
- thiết kế các thuật toán tham lam, chứng minh chúng tối ưu bằng một lập luận trao đổi, và nói khi nào một thuật toán tham lam hoạt động;
- thiết kế các thuật toán quy hoạch động, chứng minh các hệ thức truy hồi của chúng, và tìm các lời giải tối ưu từ các bảng;
- tính một luồng cực đại và một lát cắt cực tiểu, chứng minh định lý luồng cực đại lát cắt cực tiểu, và giải các bài toán cặp ghép và đường đi bằng luồng;
- tìm mọi lần xuất hiện của một mẫu trong một văn bản trong thời gian tuyến tính, và dựng và dùng một mảng hậu tố;
- định nghĩa P, NP và các phép quy dẫn thời gian đa thức, chứng minh định lý Cook-Levin, và chứng minh một bài toán là NP-đầy đủ bằng một phép quy dẫn từ 3-SAT;
- đọc các phát biểu Lean của các kết quả chính của cuốn sách trong Mathlib.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong P1 Xác suất, và do đó cả D1 Toán rời rạc, N1 Giải tích và F1 Chứng minh. Sách cũng dành cho các lập trình viên muốn biết các chứng minh đằng sau các thuật toán mà họ dùng. D14 Độ phức tạp tính toán, D15 Thuật toán ngẫu nhiên hóa và C7 Tối ưu tổ hợp bắt đầu từ cuốn sách này.

Bạn cần P1, và qua nó cần D1, N1 và F1. Cuốn sách này dùng một số chương của chúng nhiều nhất. Từ D1 sách dùng Chương 16 về tiệm cận và thuật toán, Chương 9 đến 13 về đồ thị, cây, cặp ghép và tô màu đồ thị, và Chương 15 về xác suất rời rạc. Từ P1 sách dùng Chương 4 và 5 về kỳ vọng và phân phối hình học. Từ N1 sách dùng tổng và tích phân, và từ F1 dùng các chứng minh quy nạp của Chương 7. Từ trường phổ thông bạn cần các căn của đơn vị trong mặt phẳng phức (S23, Chương 10) cho Chương 3. Nhiều bạn đọc cũng đã đọc D3 Lý thuyết đồ thị, F2 Logic và A1 Đại số tuyến tính. Cuốn sách này không cần chúng, nhưng nó nói chỗ chúng gặp nhau. Hãy làm bài kiểm tra @sec:d12-are-you-ready trước. Bài mất khoảng 40 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một lần chạy nhỏ của một thuật toán mà bạn có thể làm bằng tay: tám số cần sắp xếp, một đồ thị có sáu đỉnh, một mạng có năm nút. Rồi mục đưa ra định nghĩa, thuật toán, định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và F1 dạy cách đọc nó, bắt đầu từ Mục 1.6.
5. Thuật toán. Mỗi thuật toán được viết bằng mã giả, và phần lớn chúng cũng được viết thành một chương trình bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/D12` của mã nguồn cuốn sách, cùng các phép thử so sánh chúng với các phương pháp chậm hơn trên nhiều đầu vào ngẫu nhiên.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Một mục về Lean ở cuối chương. Mục này cho thấy cách Mathlib phát biểu một số kết quả của chương, và phần văn bản giải thích từng dòng. Bạn có thể đọc mục này mà không cần chạy Lean, và bạn có thể bỏ qua nó mà không mất gì cho phần còn lại của cuốn sách. Mỗi đoạn mã đã được kiểm tra với Lean 4 và Mathlib.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Một số bài tập yêu cầu bạn tính toán bằng một chương trình. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Một thuật toán có ba phần cần hiểu: nó làm gì, vì sao câu trả lời đúng, và nó tốn bao nhiêu. Trước khi đọc một chứng minh, hãy chạy thuật toán bằng tay trên ví dụ nhỏ của mục, và ghi lại điều gì vẫn đúng sau mỗi bước. Phát biểu đó thường là bất biến của chứng minh. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Rồi hãy chạy chương trình Go trên các đầu vào lớn hơn, và so sánh chi phí mà nó đo được với cận của định lý. Một cận như $O(n \log n)$ giấu đi một hằng số, và một phép đo cho thấy hằng số đó. Hai thuật toán có cùng một cận có thể khác nhau mười lần trong thực tế, và phần ghi chú của mỗi chương nói các lập trình viên dùng phương pháp nào.

## Ký hiệu

Cuốn sách viết $\log_2 n$ cho lôgarit cơ số hai và $\ln n$ cho lôgarit tự nhiên. Bên trong $O$, $\Omega$ và $\Theta$ cơ số không quan trọng, và cuốn sách viết $\log n$. Số điều hòa thứ $n$ là $H_n = 1 + 1/2 + \dots + 1/n$. Đầu vào của một thuật toán đồ thị có $n$ đỉnh và $m$ cạnh hay cung. Mã giả đánh chỉ số các mảng từ 1, còn các chương trình Go đánh chỉ số chúng từ 0. Chi phí đếm các bước của máy RAM theo từ của Chương 1, trừ khi một mục nói rằng nó đếm các phép so sánh hay các phép toán trên bit.

Một số ký hiệu có nghĩa trong cuốn sách này khác với nghĩa của chúng trong các cuốn khác của bộ sách. $\Phi$ là một thế năng ở Chương 1, không phải hàm phân phối chuẩn của P1. $\alpha(n)$ là hàm ngược của hàm Ackermann ở Chương 5, và $\log^* n$ là lôgarit lặp. $\delta(u, v)$ là trọng số của một đường đi ngắn nhất từ $u$ đến $v$ ở Chương 6. $\pi(q)$ là hàm tiền tố của một mẫu ở Chương 10, không phải số pi. P, NP và coNP là các lớp bài toán, và $A \le_p B$ nói rằng bài toán $A$ quy dẫn về bài toán $B$ trong thời gian đa thức. Một tham chiếu như “D1, Mục 16.5” chỉ đến một mục của D1.

## Năm phần

Phần I, Chương 1 và 2, đặt nền tảng. Phần này cố định mô hình tính toán, chứng minh các thuật toán đúng bằng các bất biến, và đo chi phí của chúng trong trường hợp xấu nhất, trung bình, theo kỳ vọng và theo khấu hao. Rồi phần này sắp xếp bằng đống và sắp xếp nhanh, chứng minh các cận dưới cho sắp xếp, sắp xếp các số nguyên trong thời gian tuyến tính và tìm trung vị trong thời gian tuyến tính. Phần II, Chương 3 đến 5, chia nhỏ các bài toán và lưu trữ dữ liệu. Phần này giải các hệ thức truy hồi bằng định lý Akra-Bazzi, nhân nhanh các số nguyên và các đa thức, dựng các hàng đợi ưu tiên, các cây tìm kiếm cân bằng và các bảng băm, và chứng minh cận Ackermann ngược cho union-find. Phần III, Chương 6 đến 8, nghiên cứu đồ thị và hai phương pháp thiết kế chính. Phần này tìm các thành phần liên thông mạnh và các đường đi ngắn nhất với trọng số âm, rồi thiết kế các thuật toán tham lam với các lập luận trao đổi và matroid, và các thuật toán quy hoạch động. Phần IV, Chương 9 và 10, tính các luồng cực đại bằng định lý luồng cực đại lát cắt cực tiểu cùng các ứng dụng của nó cho cặp ghép, và so khớp xâu bằng thuật toán Knuth-Morris-Pratt và mảng hậu tố. Phần V, Chương 11 và 12, định nghĩa P, NP và các phép quy dẫn, chứng minh định lý Cook-Levin, và chuyển tính khó của bài toán thỏa được sang clique, tô màu, chu trình Hamilton và tổng tập con.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách sau.

- Lộ trình cốt lõi, cho một học kỳ: Chương 1, 2 và 6 đến 8, cùng các phần của các chương khác. Từ Phần II lộ trình lấy Mục 3.1 đến 3.4, 4.1 đến 4.4, 4.6 và 5.1 đến 5.3. Từ Phần IV và V lộ trình lấy Mục 9.1 đến 9.6, 11.1 đến 11.5 và 12.1 đến 12.4.
- Lộ trình tới cột mốc và tới D14 Độ phức tạp tính toán: Mục 1.1 đến 1.3, Mục 6.1 đến 6.4, Mục 8.4 và 8.6, và Chương 11 và 12.
- Lộ trình cấu trúc dữ liệu: Chương 1, Mục 2.2 và 2.6, Chương 4 và 5, và Chương 10.
- Lộ trình tới C7 Tối ưu tổ hợp và D15 Thuật toán ngẫu nhiên hóa: Mục 1.6, 1.7, 2.3, 2.6, 4.6 và 4.7, Chương 7 và 9, và Mục 10.2.
- Lộ trình Lean, sau F1, Chương 12: mục cuối của mỗi chương.

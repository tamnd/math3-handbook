---
title: Cách dùng cuốn sách này
source: content/D3-graph-theory/00-front/01-d3-how-to-use.md
source_hash: "c2fca97a"
translator: agent
reviewed_by: ""
---

Đồ thị Petersen có 10 đỉnh và 15 cạnh, và mỗi đỉnh có ba đỉnh kề. Nó không có chu trình nào đi qua mọi đỉnh, nó cần bốn màu trên các cạnh, và không thể vẽ nó trên mặt phẳng mà không có giao điểm. Mỗi sự kiện trong ba sự kiện này có một chứng minh ngắn, và mỗi sự kiện là trường hợp đầu tiên của một định lý trong cuốn sách này. D1 Toán rời rạc đã dạy bạn đồ thị, cây, cặp ghép, tô màu và đồ thị phẳng. Cuốn đó phát biểu một số định lý chính của môn học mà không chứng minh. Cuốn sách này chứng minh chúng, rồi đi tiếp tới tính liên thông, tô màu theo danh sách, đồ thị cực trị, đồ thị có hướng và trị riêng của đồ thị. Sách kết thúc bằng định lý Kuratowski: một đồ thị là phẳng khi và chỉ khi nó không chứa phép chia nhỏ nào của $K_5$ hay $K_{3,3}$. @fig:d3-chapter-graph cho thấy mười hai chương và cách chúng phụ thuộc vào nhau.

::: figure fig:d3-chapter-graph {fig=d3-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này với tên ngắn, tô màu theo phần. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng trực tiếp chương thứ nhất. Hàng giữa chứa các chương về tính liên thông, cặp ghép và tô màu, dẫn tới định lý Kuratowski ở Chương 12. Hàng trên dẫn từ chu trình Hamilton và đồ thị có hướng tới các ma trận của một đồ thị.
:::

## Vì sao nên đọc

Đồ thị mô hình hóa các mạng lưới đường sá, máy tính, phân tử, con người và công việc. Một câu hỏi về một mạng lưới thường là một câu hỏi về một đồ thị. Bao nhiêu liên kết có thể hỏng trước khi mạng rời ra từng mảnh? Ta ghép cặp các nút, xếp lịch các công việc xung đột nhau, hay vẽ mạng mà không có giao điểm như thế nào? Các định lý của cuốn sách này trả lời chính xác những câu hỏi như vậy, và nhiều chứng minh của chúng cũng là thuật toán. Cuốn sách chuẩn bị cho bạn đọc D4 Phương pháp xác suất, D7 Tổ hợp cực trị, D10 Lý thuyết đồ thị cấu trúc và D12 Thuật toán. Sách cũng chuẩn bị cho bạn đọc D13 Tập sắp thứ tự, dàn và matroid, D22 Lý thuyết đồ thị phổ và đồ thị giãn nở, và C7 Tối ưu tổ hợp.

D1 phát biểu năm định lý mà không chứng minh, và cuốn sách này chứng minh tất cả. Đó là định lý Tutte về cặp ghép hoàn hảo (Chương 2), định lý Brooks (Chương 5), định lý Vizing (Chương 6), định lý ma trận-cây (Chương 10) và định lý Kuratowski (Chương 12).

Học xong cuốn sách, bạn có thể:

- tìm các khối và các đỉnh cắt của một đồ thị, dựng một phân tích tai của một đồ thị 2-liên thông, và chứng minh định lý Menger ở dạng đỉnh và dạng cạnh;
- chứng minh định lý Tutte và công thức Tutte-Berge, tìm phân tích Gallai-Edmonds của một đồ thị, và chạy thuật toán bông hoa của Edmonds bằng tay;
- chứng minh các định lý của Petersen về 1-nhân tử và 2-nhân tử, và kiểm tra xem một đồ thị có $f$-nhân tử hay không bằng phép quy dẫn của Tutte;
- chứng minh một đồ thị có chu trình Hamilton bằng các điều kiện của Ore, của Bondy và Chvátal, và của Chvátal và Erdős, và chứng minh một đồ thị không có chu trình nào như vậy bằng độ bền hay bằng công thức Grinberg;
- chứng minh định lý Brooks, dựng các đồ thị không có tam giác mà có sắc số lớn, và dùng cấu trúc của các đồ thị tới hạn;
- chứng minh các định lý của Kőnig và của Vizing về tô màu cạnh, và tô màu các cạnh của một đồ thị bằng $\Delta + 1$ màu theo thuật toán Misra-Gries;
- chứng minh mọi đồ thị phẳng đều tô màu được từ các danh sách năm màu bất kỳ, và các cạnh của một đồ thị hai phía tô màu được từ các danh sách $\Delta$ màu bất kỳ;
- chứng minh các định lý của Mantel và của Turán theo bốn cách, và chặn số cạnh của một đồ thị không có chu trình độ dài 4;
- làm việc với đồ thị có hướng, thành phần liên thông mạnh và giải đấu, và chứng minh các định lý của Rédei, của Camion, của Landau và của Gallai và Roy;
- đếm cây khung bằng một định thức, kiểm tra một cặp ghép hoàn hảo bằng một định thức ngẫu nhiên, và chặn sắc số và số độc lập bằng trị riêng;
- tính các trị riêng của một đồ thị chính quy mạnh từ các tham số của nó, và chứng minh định lý Hoffman-Singleton và định lý tình bạn;
- chứng minh định lý Kuratowski, kiểm tra tính phẳng của một đồ thị, vẽ một đồ thị phẳng 3-liên thông với các mặt lồi, và chứng minh cận Heawood cho các đồ thị trên các mặt khác.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong D1 Toán rời rạc và A1 Đại số tuyến tính. Sách cũng dành cho người lớn tự học và muốn có phần lý thuyết đồ thị mà khoa học máy tính, vận trù học và tổ hợp dùng đến. Học sinh Olympic đã học xong D11 Tổ hợp Olympic sẽ tìm thấy ở đây lý thuyết đằng sau các bài toán đồ thị của cuốn đó.

Bạn cần Chương 9 đến 13 của D1. Các chương này dạy đồ thị và bậc, hành trình và tính liên thông, chu trình Euler và chu trình Hamilton, cây, cặp ghép, tô màu và đồ thị phẳng. Bạn cần Mục 15.4 và Mục 15.7 của D1 cho kỳ vọng và phương pháp xác suất, mà Chương 5 và Chương 10 mỗi chương dùng một lần. Bạn cần Chương 3, 7, 8 và 12 và Mục 9.3 của A1: ma trận và hành trình, định thức, trị riêng, định lý phổ cho ma trận đối xứng và ma trận Laplace của một đồ thị. Chương 10 và 11 dùng chúng, còn phần còn lại của cuốn sách chỉ cần Mục 3.8. Bạn cần F1 Chứng minh cho chứng minh quy nạp và chứng minh phản chứng, và cho đồng dư. Cuốn sách này không dạy lại các chủ đề đó. Mỗi chương bắt đầu bằng một đoạn ngắn nhắc lại các kết quả của D1 và A1 mà chương dùng, kèm một tham chiếu, rồi đi tiếp.

Hãy làm bài kiểm tra @sec:d3-are-you-ready trước. Bài này mất khoảng 45 phút. Mỗi đáp án nêu tên mục của D1 hay A1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng hình vẽ của một đồ thị nhỏ, rồi đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Nhiều mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/D3` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng tìm các khối, các đường đi rời nhau, cặp ghép lớn nhất, nhân tử, chu trình Hamilton, cách tô màu đỉnh và cạnh, thành phần liên thông mạnh, số cây khung, trị riêng và các cách vẽ phẳng. Chúng dùng kiểu đồ thị của `examples/D1/graphs`.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Nhiều định lý của sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, trong thư viện Lean của bộ sách. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6. Chương 12 của cuốn sách này kết thúc bằng định lý bốn màu, mà chứng minh của nó đã được một chương trình như vậy kiểm tra.

## Cách đọc

Hãy vẽ đồ thị. Trước khi đọc một chứng minh, hãy vẽ một ví dụ nhỏ của định lý, với năm đến mười đỉnh, và thử phát biểu trên đó. Rồi vẽ một đồ thị không thỏa một giả thiết của định lý, và xem phát biểu hỏng ở đâu. Phần lớn các hình của sách là những ví dụ như vậy, và đồ thị Petersen, $K_5$, $K_{3,3}$ và hình lập phương xuất hiện nhiều lần.

Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Nhiều chứng minh trong cuốn sách này lấy một đối tượng cực trị (một đường đi dài nhất, một cặp ghép lớn nhất, một đồ thị có nhiều cạnh nhất) và chỉ ra rằng nó có tính chất cần tìm. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Một máy tính rất có ích để kiểm tra một giả thuyết trên mọi đồ thị nhỏ. Các chương trình Go của sách làm việc này cho phần lớn các định lý trong sách. Hãy làm các trường hợp nhỏ bằng tay trước.

## Ký hiệu

Cuốn sách dùng ký hiệu của D1. Một đồ thị $G$ có tập đỉnh $V(G)$ và tập cạnh $E(G)$, với $n$ đỉnh và $m$ cạnh. Cạnh có hai đầu $u$ và $v$ là $uv$. Bậc của một đỉnh $v$ là $\deg(v)$, còn $\delta(G)$ và $\Delta(G)$ là bậc nhỏ nhất và bậc lớn nhất. Các số $\omega(G)$, $\alpha(G)$, $\chi(G)$ và $\chi'(G)$ là số clique, số độc lập, sắc số và chỉ số sắc, còn $\nu(G)$ là kích thước của một cặp ghép lớn nhất. Với một tập $S$ các đỉnh, $G - S$ là đồ thị bỏ đi các đỉnh đó và $G[S]$ là đồ thị con mà chúng cảm sinh. Số thành phần lẻ của một đồ thị $H$ là $\operatorname{odd}(H)$.

Các ký hiệu mới như sau. Chương 1 viết $\kappa(G)$ và $\kappa'(G)$ cho độ liên thông đỉnh và độ liên thông cạnh, $G/e$ cho một phép co cạnh, và $\deg^+(v)$ và $\deg^-(v)$ cho bậc ra và bậc vào của một đỉnh của một đồ thị có hướng. Chương 4 viết $t(G)$ cho độ bền. Chương 5 viết $P(G, k)$ cho đa thức sắc số, và Chương 7 viết $\operatorname{ch}(G)$ và $\operatorname{ch}'(G)$ cho số chọn và chỉ số sắc danh sách. Chương 8 viết $\operatorname{ex}(n, H)$ cho số cực trị và $T_r(n)$ cho đồ thị Turán có $t_r(n)$ cạnh. Chương 10 dùng các ma trận của A1: $A$ cho ma trận kề, $D$ cho ma trận đường chéo của các bậc, $L = D - A$ cho ma trận Laplace và $B$ cho ma trận liên thuộc của một phép định hướng. Chương đó viết $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ cho các trị riêng của $A$, $0 = \mu_1 \le \mu_2 \le \dots \le \mu_n$ cho các trị riêng của $L$, và $\tau(G)$ cho số cây khung. Chương 11 viết $(n, k, a, c)$ cho các tham số của một đồ thị chính quy mạnh. Một tham chiếu như “D1, Mục 12.2” chỉ đến một mục của D1.

## Năm phần

Phần I, Chương 1 đến 3, nghiên cứu tính liên thông và cặp ghép: các khối và phân tích tai, định lý Menger, định lý Tutte cùng phân tích Gallai-Edmonds và thuật toán bông hoa, và các nhân tử của một đồ thị. Phần II, Chương 4 đến 7, nghiên cứu chu trình và tô màu: chu trình Hamilton, tô màu đỉnh và tô màu cạnh, và tô màu theo danh sách. Phần III, Chương 8 và 9, nghiên cứu các đồ thị lớn nhất không chứa một đồ thị con cho trước, và đồ thị có hướng cùng các giải đấu. Phần IV, Chương 10 và 11, đọc ra các sự kiện về một đồ thị từ các ma trận của nó và trị riêng của chúng, và nghiên cứu đồ thị chính quy mạnh. Phần V, Chương 12, chứng minh định lý Kuratowski, kiểm tra tính phẳng, nghiên cứu đồ thị trên các mặt khác, và kết thúc bằng định lý bốn màu cùng chứng minh hình thức của nó.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách sau.

- Lộ trình cốt lõi, cho một học kỳ: Chương 1, 2, 4, 5, 6 và 12, cùng Mục 8.1 và 8.2 và Mục 10.1 và 10.2.
- Lộ trình cấu trúc, hướng tới D10 Lý thuyết đồ thị cấu trúc: Chương 1 đến 5 và 12.
- Lộ trình tô màu: Mục 1.1 đến 1.4, rồi Chương 5, 6, 7 và 12.
- Lộ trình cực trị, hướng tới D4 Phương pháp xác suất và D7 Tổ hợp cực trị: Mục 1.7, rồi Chương 5, 8 và 10.
- Lộ trình đại số, hướng tới D22 Lý thuyết đồ thị phổ và đồ thị giãn nở và D6 Tổ hợp đại số: Mục 1.1, Mục 2.1 đến 2.3 và Mục 9.1 và 9.2, rồi Chương 10 và 11.
- Lộ trình thuật toán, hướng tới D12 Thuật toán và C7 Tối ưu tổ hợp: Chương 1, 2, 6 và 9, cùng Mục 4.6, 10.2, 10.4 và 12.5 và các chương trình Go.
- Lộ trình Olympic, sau D11 Tổ hợp Olympic: Mục 1.1 đến 1.3 và Mục 3.1 đến 3.3, rồi Chương 4, 8 và 9.

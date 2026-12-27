---
title: Cách dùng cuốn sách này
source: content/C5-data-analysis/00-front/01-c5-how-to-use.md
source_hash: "6909a667"
translator: agent
reviewed_by: ""
---

Mỗi bông trong 150 bông hoa diên vĩ của Fisher và Anderson có bốn số đo, tính bằng centimét [@fisher1936; @anderson1935]. Ma trận hiệp phương sai mẫu của bốn số đo có các trị riêng $4.2282$, $0.2427$, $0.0782$ và $0.0238$. Phương sai toàn phần là vết $4.5730$ của ma trận, và trị riêng thứ nhất chiếm $92.46$ phần trăm của nó. Hãy chuẩn hóa bốn số đo cơ thể của 342 con chim cánh cụt Palmer có đủ cả bốn số đo [@gorman2014], và tỷ phần của các trị riêng là $68.84$, $19.31$, $9.13$ và $2.71$ phần trăm. Một phép chiếu ngẫu nhiên $n$ điểm vào $k$ chiều giữ mọi bình phương khoảng cách giữa hai điểm trong phạm vi một thừa số $1 \pm \varepsilon$, với một xác suất dương, khi $k \ge 4 \ln n / (\varepsilon^2/2 - \varepsilon^3/3)$. Đây là cận của Dasgupta và Gupta. Với $1797$ chữ số viết tay và $\varepsilon = 0.5$, vế phải bằng $359.7$, nên $k = 360$ chiều là đủ. Các chữ số $8$ nhân $8$ điểm ảnh vốn chỉ có $64$ tọa độ, nên ở đó cận này không cho gì. Vì thế Chương 10 dùng chính các chữ số ấy dưới dạng ảnh bitmap $32$ nhân $32$ điểm ảnh, nơi $360$ tọa độ thay cho $1024$.

Các chương trình của cuốn sách tính từng con số trên từ các tệp dữ liệu, và cuốn sách này giải thích chúng. Nó xem một bảng dữ liệu như một ma trận và áp dụng cho bảng ấy các định lý về bình phương tối thiểu, thành phần chính, SVD, đối ngẫu lồi và phổ đồ thị từ A1, P2, C3, C4 và D3. Cột mốc của nó là định lý Eckart, Young và Mirsky: phân tích giá trị kỳ dị cắt cụt cho xấp xỉ tốt nhất có hạng thấp hơn trong mọi chuẩn bất biến unita. @fig:c5-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:c5-chapter-graph {fig=c5-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong bốn phần, với tên rút gọn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Ba chỗ dùng định hình các lộ trình đọc: Chương 6 dùng Chương 5, Mục 8.6 dùng Chương 6, và Mục 11.7 dùng Chương 10. Các lộ trình đến phân cụm và đến C30 bỏ qua Chương 2 và 4.
:::

## Vì sao nên đọc

Cuốn sách này đưa các định lý ấy đến những bảng dữ liệu thật về rượu vang, khối u, chữ số và xe hơi. Nó hỏi những cột nào quan trọng, các hàng tạo thành bao nhiêu nhóm, và một mô hình khớp có dự đoán được một hàng mới hay không. Nó kiểm tra mỗi câu trả lời trên dữ liệu mà phương pháp chưa thấy.

Khi học xong cuốn sách, bạn có thể:

- nạp một bảng dữ liệu, mã hóa các biến của nó, quy tâm và co giãn nó, và chọn một khoảng cách cho nó;
- khớp một mô hình tuyến tính với các khai triển cơ sở, hàm mất mát Huber hay một hàm mất mát phân vị, và đọc các chẩn đoán của nó;
- tính các thành phần chính, chọn số thành phần, chứng minh định lý Eckart, Young và Mirsky trong mọi chuẩn bất biến unita, và đặt các điểm từ một bảng khoảng cách bằng phép thang đo cổ điển;
- khớp hồi quy ridge và lasso, đi theo đường đi lasso, và nói khi nào lasso tìm ra đúng giá;
- dựng một bộ phân loại bằng phân tích phân biệt, hồi quy logistic hay láng giềng gần nhất, và đo nó bằng một ma trận nhầm lẫn và một đường cong ROC;
- chọn một mô hình bằng kiểm định chéo, $C_p$ của Mallows, AIC hay BIC, và giải thích độ chệch và phương sai của mỗi lựa chọn;
- phân cụm dữ liệu bằng k-means, k-means++, phân cụm phân cấp, một hỗn hợp Gauss khớp bằng EM, và các vectơ riêng của ma trận Laplace của một đồ thị;
- giảm số chiều của dữ liệu bằng một phép chiếu ngẫu nhiên với một cận đã chứng minh cho độ méo, và giải bài toán bình phương tối thiểu trên một bản phác;
- dùng một hạch để khớp hồi quy phi tuyến, một máy vectơ hỗ trợ và các thành phần chính hạch;
- hoàn thiện một ma trận hạng thấp từ một vài phần tử của nó bằng chuẩn hạt nhân.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong P2 Thống kê, C3 Đại số tuyến tính số, C4 Tối ưu hóa và D3 Lý thuyết đồ thị. Qua các cuốn ấy, nó dùng A1, A2, C1, D1, F1, N1, N2, N3 và P1, cùng các tập dành cho phổ thông trừ S22. Từ C3 nó dùng các Chương 1, 2, 4, 5, 6 và 10, với Chương 6 cho định lý Davis và Kahan ở các Mục 3.5 và 9.6. Từ C4 nó dùng phần lõi, các Chương 1 đến 4 và 6, rồi các Chương 7, 10 và 11, và các Mục 12.1 đến 12.3 và 12.6. Nó cũng dành cho các nhà khoa học, nhà phân tích và lập trình viên khớp mô hình bằng một thư viện và muốn biết câu trả lời của thư viện bảo đảm điều gì. Trước hết hãy làm bài kiểm tra @sec:c5-are-you-ready. Bài kiểm tra mất khoảng 45 phút, và mỗi đáp án trong @sec:c5-answers nêu tên mục của một cuốn sách trước dạy kỹ năng ấy.

## Bốn quy tắc và cách dùng chúng

1. Mỗi phương pháp gặp dữ liệu thật trước khi gặp một định lý. @sec:c5-data cho nguồn, giấy phép và kích thước của chín tập dữ liệu. Hãy chạy chương trình của một mục trên dữ liệu của nó trước khi đọc chứng minh.
2. Sau mỗi định lý là một phép kiểm tra trên dữ liệu: chương trình in ra đại lượng mà định lý chặn và cận. Hãy nói định lý dự đoán điều gì trước khi đọc chứng minh. Khi hai vế cách xa nhau, hãy hỏi giả thiết nào là lỏng đối với dữ liệu này.
3. Mọi khẳng định về dự đoán đều được kiểm tra trên dữ liệu mà mô hình khớp chưa thấy, với cách chia và hạt giống được nêu rõ. Hãy đổi hạt giống và chạy lại chương trình. Một kết quả thay đổi nhiều theo hạt giống thì yếu hơn vẻ ngoài của nó.
4. Mọi hình đều được vẽ bằng một chương trình trong `figs/C5/`, và mọi con số đều đến từ một chương trình trong `examples/C5/`. Hãy hỏi mỗi hình sẽ trông thế nào nếu phương pháp thất bại.

Hãy làm việc theo nhóm nếu có thể. Hai người bạn chạy một chương trình với hai hạt giống và so sánh. Sau một chứng minh, hãy gấp sách lại, viết lại chứng minh, và giải thích nó cho một người bạn hỏi xem mỗi giả thiết được dùng ở đâu.

## Một chương diễn ra thế nào

1. Một hình của một tập dữ liệu và một câu hỏi mà chương trả lời.
2. Mục tiêu, và các chương của cuốn sách này và của các cuốn trước mà chương dùng.
3. Bảy mục. Mục đầu tiên đặt câu hỏi trên một tập dữ liệu. Các mục sau cho định nghĩa, phương pháp, định lý với chứng minh đầy đủ, và các phép kiểm tra trên dữ liệu. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước đánh số. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và F1 dạy cách đọc nó, bắt đầu từ Mục 1.6. Mục cuối cùng nói chương chưa bàn đến điều gì và điều đó được trình bày ở đâu.
4. Mỗi phương pháp được viết bằng mã giả và thành một chương trình trong ngôn ngữ Go.
5. Các câu hỏi “Tự kiểm tra” ở cuối mỗi mục, với đáp án ở cuối chương.
6. Ghi chú, với lịch sử của các ý tưởng và các sách khác, và một bản tóm tắt.
7. Mười tám bài tập. Một sao (★) là một áp dụng trực tiếp của một mục, hai sao (★★) cần hai mục hay một lựa chọn phương pháp, ba sao (★★★) cần một ý tưởng, và bốn sao (★★★★) đến từ các bài báo nghiên cứu. Các bài đánh dấu (Tính trên máy) yêu cầu bạn chạy và sửa một chương trình trên một tập dữ liệu. Một bài tập dùng Lean. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Các Mục 8.7 và 10.7 dẫn đến P3 Lý thuyết xác suất, và Mục 11.3 dẫn đến N6 Độ đo. Đây là các mục Liên kết tới những cuốn sách không phải là kiến thức cần có, và không có gì về sau phụ thuộc vào chúng.

## Ký hiệu

Ma trận dữ liệu $X$ có cỡ $n$ nhân $p$, với một hàng cho mỗi cá thể và một cột cho mỗi biến. Các hàng của nó là $x_i^{\mathsf T}$ với $i = 1$ đến $n$. A1 viết $N$ nhân $d$ cho cùng ma trận này. $X_c$ là dữ liệu đã quy tâm, $y \in \mathbb{R}^n$ là biến đáp ứng, và $\beta \in \mathbb{R}^p$ là một vectơ hệ số. Dấu mũ đánh dấu một ước lượng, như $\hat\beta$. $S = X_c^{\mathsf T} X_c / (n - 1)$ là ma trận hiệp phương sai mẫu, như trong A1. $H = X (X^{\mathsf T} X)^{-1} X^{\mathsf T}$ là ma trận mũ của P2. Với một mô hình khớp tuyến tính theo $y$, $S_\lambda$ là ma trận làm trơn với $\hat y = S_\lambda y$. $\lambda \ge 0$ là trọng số của một hạng phạt, như trong hàm mục tiêu lasso $\lVert y - X\beta \rVert^2 / (2n) + \lambda \lVert \beta \rVert_1$. Khi có chỉ số, $\lambda_j$ là một trị riêng, đánh số từ lớn nhất với một ma trận hiệp phương sai và từ nhỏ nhất với một ma trận Laplace.

$\sigma_j$ là giá trị kỳ dị thứ $j$ của một ma trận, theo thứ tự giảm dần, và $\lVert A \rVert_* = \sum_j \sigma_j$ là chuẩn hạt nhân. $K$ là ma trận Gram của một hạch $k$, với các phần tử $K_{ij} = k(x_i, x_j)$. Với một đồ thị có ma trận trọng số $W$ và ma trận đường chéo $D$ của các bậc, $L = D - W$ là ma trận Laplace, $L_{\mathrm{sym}} = D^{-1/2} L D^{-1/2}$ là ma trận Laplace chuẩn hóa và $L_{\mathrm{rw}} = D^{-1} L$ là ma trận Laplace bước ngẫu nhiên. $\varphi(G)$ là độ dẫn của đồ thị $G$. Một tham chiếu như “P2, Định lý 10.2” chỉ đến một định lý của P2. Các chương trình Go đánh chỉ số mảng từ 0.

## Bốn phần

Phần I, gồm các Chương 1 đến 4, biến một bảng thành một ma trận, khớp các mô hình tuyến tính, chứng minh cột mốc và co mô hình khớp lại. Phần II, gồm Chương 5 và 6, dựng các bộ phân loại và chọn một mô hình. Phần III, gồm các Chương 7 đến 9, tìm các nhóm trong dữ liệu không có nhãn. Phần IV, gồm các Chương 10 đến 12, trình bày phép chiếu ngẫu nhiên, các hạch và hoàn thiện ma trận.

## Các chương trình

Các chương trình Go nằm trong `examples/C5`, trong module `github.com/tamnd/math3-handbook/examples`, với một gói cho mỗi chương và gói `dataset`, gói đọc các tệp trong `examples/C5/data`. Chúng chỉ dùng thư viện chuẩn của Go, và các phép kiểm thử của chúng so chúng với các định lý và với các đáp số tìm được bằng tay.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình là khép kín: mọi mục trên một lộ trình chỉ dùng các mục trên cùng lộ trình ấy.

- Phần lõi, cho mọi bạn đọc: các Chương 1 đến 6.
- Đến cột mốc: Chương 1 và 3.
- Dự đoán: phần lõi, rồi các Mục 11.1 đến 11.6.
- Phân cụm: các Chương 1, 3 và 7, các Mục 8.1 đến 8.5 và 8.7, và Chương 9. Mục 8.6 dùng các tiêu chuẩn của Chương 6, nên lộ trình này bỏ qua nó.
- Số chiều cao: phần lõi, rồi các Chương 10, 11 và 12.
- Đến C12 Toán học của học máy: mọi chương. Các Chương 5, 6, 10 và 11 quan trọng nhất đối với C12.
- Đến C30 Phân tích dữ liệu tôpô: các Chương 1, 3, 7 và 9.
- Một khóa học một học kỳ: các Chương 1 đến 7 và 9.

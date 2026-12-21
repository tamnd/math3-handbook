---
title: "Đi tiếp từ đây"
source: content/D1-discrete-mathematics/99-back/04-d1-where-next.md
source_hash: "0946d96c"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể đếm các cách sắp xếp, các cách chọn và các phân hoạch, và bạn có thể biến một số đếm thành một hệ thức truy hồi hay một hàm sinh rồi giải nó. Bạn có thể chứng minh các định lý đầu tiên về đồ thị, cây, cặp ghép và tô màu, và các định lý đầu tiên của lý thuyết Ramsey. Bạn có thể tính xác suất và kỳ vọng trên các không gian hữu hạn, và bạn có thể đo chi phí của một thuật toán bằng ký hiệu O. Các kỹ năng này mở ra nhiều con đường. Trong các cuốn sách dưới đây, D2, D3, D11, P1 và D12 đã được viết, D4 đã được viết gần hết, và các cuốn trong mục cuối chưa được viết. Với các cuốn đó, trang này nói chúng sẽ trình bày những gì.

## D2 Tổ hợp

Chương 1 đến 8 đã đếm bằng song ánh, bằng bao hàm và loại trừ, và bằng hàm sinh, mỗi lần một bài toán. D2 làm cho các phương pháp này trở thành tổng quát. Phương pháp ký hiệu biến một mô tả của một lớp đối tượng thành một phương trình cho hàm sinh của nó, và công thức mũ làm điều tương tự cho các đối tượng có nhãn. Phép nghịch đảo Möbius trên một tập sắp thứ tự chứa bao hàm và loại trừ của Chương 5 như một trường hợp. Bổ đề Burnside và định lý Pólya đếm sai khác một phép đối xứng, và phép nghịch đảo Lagrange đếm lại cây, cho một chứng minh thứ hai của công thức Cayley trong @sec:cayley-formula. Chương 11 ước lượng các hệ số của một hàm sinh từ các cực và các điểm yên ngựa của nó, tiếp tục phần tiệm cận của Chương 16. D2 cần A1 Đại số tuyến tính cùng với cuốn sách này, cho định thức và cho phương pháp ma trận chuyển.

## D3 Lý thuyết đồ thị

Chương 9 đến 13 đã phát biểu năm định lý mà không có chứng minh đầy đủ. D3 chứng minh cả năm định lý. Định lý Tutte về cặp ghép hoàn hảo nằm trong Chương 2 của nó, định lý Brooks trong Chương 5 và định lý Vizing trong Chương 6. Định lý ma trận và cây nằm trong Chương 10, và định lý Kuratowski trong Chương 12. Trên đường đi, D3 chứng minh định lý Menger về các đường đi rời nhau, định lý Turán về các đồ thị không chứa đồ thị con đầy đủ, và định lý Thomassen rằng mọi đồ thị phẳng tô được màu từ các danh sách cỡ 5. D3 cũng đọc cấu trúc của một đồ thị từ các trị riêng của các ma trận của nó. D3 cần A1 cùng với cuốn sách này.

## D11 Tổ hợp Olympic

Nguyên lý chuồng bồ câu của Chương 4, phép đếm bằng hai cách của Chương 1 và các đồ thị của Chương 9 cũng là công cụ của các kỳ thi Olympic. D11 rèn cho bạn dùng chúng trên các bài toán không nói chúng cần công cụ nào. D11 thêm bất biến và đơn biến, nguyên lý cực hạn, các lập luận tô màu và lát hình, hình học tổ hợp và trò chơi. D11 chỉ cần cuốn sách này, và nó dùng Chương 1 đến 15 và một mục của Chương 16.

## P1 Xác suất

Chương 15 làm việc trên các không gian hữu hạn, nơi mọi xác suất là một tổng. P1 bắt đầu từ cùng các tiên đề và đi tiếp tới các không gian đếm được và liên tục, các phân phối kinh điển, các luật số lớn và định lý giới hạn trung tâm. Chương về xích Markov của nó dùng các hành trình của Chương 10 và các hệ thức truy hồi của Chương 6, và các hàm sinh xác suất của nó là các hàm sinh của Chương 7 với các hệ số là xác suất. P1 cần N1 Giải tích cùng với cuốn sách này, cho chuỗi và tích phân.

## D12 Thuật toán

Chương 16 đã đo chi phí của phép sắp xếp và của thuật toán Dijkstra, và đã chứng minh định lý thợ ở dạng đơn giản. D12 biến điều này thành chủ đề chính. D12 trình bày các phương pháp chung chia để trị, thuật toán tham lam và quy hoạch động, các cấu trúc dữ liệu đằng sau các thuật toán nhanh, và cấu trúc union-find mà @sec:minimum-spanning-trees đã dùng cho thuật toán Kruskal. Luồng trong mạng của D12 cho một định lý mà định lý Kőnig của @sec:konig-theorem là một trường hợp, và các chương cuối của nó hỏi bài toán nào không có thuật toán nhanh. D12 bắt đầu từ P1, cho phép phân tích các thuật toán có lựa chọn ngẫu nhiên, nên bạn đến D12 qua P1.

## D4 Phương pháp xác suất

@sec:erdos-lower-bound đã chứng minh một cận dưới cho các số Ramsey bằng một cách tô màu ngẫu nhiên, và @sec:probabilistic-method đã đi các bước đầu tiên của phương pháp này. D4 biến nó thành một công cụ, với phương pháp moment bậc nhất và bậc hai, phép sửa đổi, đồ thị ngẫu nhiên và bổ đề địa phương Lovász. Các chương sau của nó trình bày lựa chọn ngẫu nhiên phụ thuộc, martingale phơi bày, các bất đẳng thức tương quan, bất đẳng thức Janson và độ lệch. D4 cần D3 và P3 Lý thuyết xác suất trước. Mười trong mười hai chương của nó đã được viết. Hai chương còn lại sẽ trình bày phép khử ngẫu nhiên và ngưỡng.

## Về sau

D7 Tổ hợp cực trị sẽ bắt đầu từ D4 và sẽ hỏi một cấu trúc có thể có bao nhiêu cạnh hay bao nhiêu tập trước khi một mẫu buộc phải xuất hiện, như định lý Turán làm trong D3. D17 Lý thuyết Ramsey sẽ đi sau D7 và tiếp tục Chương 14, nơi định lý Schur trong @sec:schur là một định lý đầu tiên kiểu Ramsey cho các số. D19 Thiết kế và phân rã sẽ cần D7 và D5.

D5 Lý thuyết mã sẽ cần D2 và A5 Lý thuyết Galois. D5 sẽ dựng các mã Hamming, Reed-Solomon và Reed-Muller trên các trường hữu hạn, và sẽ chứng minh các chặn cho kích thước của chúng bằng phép đếm. D6 Tổ hợp đại số sẽ cần D2 và A8 Biểu diễn của nhóm hữu hạn. D6 sẽ xây dựng các hàm đối xứng và tương ứng RSK, trong đó các phân hoạch của Chương 8 đánh chỉ số cho các biểu diễn của các nhóm đối xứng.

D13 Tập sắp thứ tự, dàn và matroid sẽ cần D2 và D3. Các rừng của một đồ thị là ví dụ đầu tiên về một matroid, và thuật toán tham lam của @sec:minimum-spanning-trees chạy đúng trên một matroid vì cùng lý do mà nó chạy đúng trên một đồ thị. C7 Tối ưu tổ hợp sẽ cần C4 Tối ưu hóa, D3 và D12. C7 sẽ coi các định lý Kőnig và Hall trong Chương 12 là các trường hợp của tính đối ngẫu của quy hoạch tuyến tính. D14 Độ phức tạp tính toán sẽ cần F5 Tính toán được, D4 và D12, và cột mốc của nó sẽ là định lý PCP. D15 Thuật toán ngẫu nhiên sẽ cần D4, D12 và P4 Quá trình ngẫu nhiên, và sẽ biến các lựa chọn ngẫu nhiên thành một phương pháp thiết kế thuật toán. Trong các kiến thức cần có khác này, A5, A8, C4 và F5 đã được viết, và P4 chưa được viết.

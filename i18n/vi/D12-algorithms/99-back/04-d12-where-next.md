---
title: "Đi tiếp từ đây"
source: content/D12-algorithms/99-back/04-d12-where-next.md
source_hash: "371c6e32"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể chứng minh một thuật toán đúng bằng một bất biến, và chặn chi phí của nó trong trường hợp xấu nhất, theo kỳ vọng và theo khấu hao. Bạn có thể giải các hệ thức truy hồi bằng định lý Akra-Bazzi, nhân bằng FFT, và chọn giữa đống, cây cân bằng, bảng băm và union-find. Bạn có thể thiết kế các thuật toán tham lam và các quy hoạch động, tính luồng cực đại và lát cắt cực tiểu, và tìm kiếm trong văn bản bằng hàm tiền tố và mảng hậu tố. Bạn đã chứng minh định lý Cook-Levin, và bạn có thể chuyển tính khó của bài toán thỏa được sang các bài toán khác bằng các khối ghép. Các kỹ năng này mở ra nhiều con đường.

## D14 Độ phức tạp tính toán

Chương 11 đã định nghĩa P và NP bằng máy Turing và thời gian mà chúng dùng, và chương đó để ngỏ câu hỏi hai lớp này có bằng nhau không. D14 tiếp tục với không gian, hệ phân cấp đa thức, các lớp ngẫu nhiên, mạch và phép đếm, và với các rào cản giải thích vì sao câu hỏi này khó. Cột mốc của nó là định lý PCP. Nó cần F5 và D4 cùng với cuốn sách này.

## D15 Thuật toán ngẫu nhiên

Sắp xếp nhanh ngẫu nhiên, chọn ngẫu nhiên hóa, băm và các dấu vân tay của Rabin và Karp đã dùng các lựa chọn ngẫu nhiên với một phép phân tích theo kỳ vọng. D15 biến tính ngẫu nhiên thành một phương pháp thiết kế: lát cắt cực tiểu bằng phép co, sức mạnh của hai lựa chọn, kiểm tra đồng nhất thức đa thức, bước ngẫu nhiên, bản phác thảo và phương pháp Monte Carlo xích Markov. Nó cũng cần D4 và P4.

## C7 Tối ưu tổ hợp

Định lý luồng cực đại lát cắt cực tiểu, định lý Kőnig và định lý Rado và Edmonds về matroid là những phát biểu của đối ngẫu quy hoạch tuyến tính dưới dạng ẩn. C7 làm cho điều này chính xác bằng đa diện, tính unimodular hoàn toàn và thuật toán cặp ghép của Edmonds. Với các bài toán NP-khó của Chương 12, nó đưa ra các thuật toán xấp xỉ, tới thuật toán của Christofides và Serdyukov cho bài toán người du lịch. Nó cũng cần C4 và D3.

## D13 Tập sắp thứ tự, dàn và matroid

Thuật toán tham lam của Chương 7 tối ưu trên mọi matroid có trọng số, và chỉ trên chúng. D13 nghiên cứu matroid như một đối tượng riêng, với hạng, bao đóng, minor và đối ngẫu của chúng và đa thức Tutte, cùng với các tập sắp thứ tự và dàn của D2. Nó cần D2 và D3.

## F5 Tính toán được

Chương 11 đã dùng máy Turing để định nghĩa thời gian, và Chương 5 đã gặp hàm Ackermann. F5 hỏi một máy có thể tính được những hàm nào. Nó chứng minh rằng bài toán dừng là không quyết định được, nghiên cứu các hàm đệ quy nguyên thủy mà hàm Ackermann thoát ra khỏi, và chứng minh định lý bất toàn thứ nhất của Gödel. Với định lý thứ hai, nó lấy từ tài liệu hai điều kiện về tính chứng minh được. Nó cần F2.

## Về sau

D16 Giả ngẫu nhiên hỏi khi nào có thể loại bỏ tính ngẫu nhiên khỏi một thuật toán. D24 Độ phức tạp mạch và chứng minh tìm các cận dưới có thể tách các lớp của Chương 11. D25 Chứng minh kiểm tra được theo xác suất chỉ ra rằng nhiều bài toán NP-khó cũng khó xấp xỉ. D26 Độ phức tạp chi tiết hỏi vì sao các bài toán như khoảng cách chỉnh sửa và đường đi ngắn nhất giữa mọi cặp đỉnh không có thuật toán nhanh hơn các thuật toán của Chương 6 và Chương 8. Tính khó của các bài toán trong NP cũng là nền tảng của C9 Mật mã học.

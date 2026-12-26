---
title: "Đi tiếp từ đây"
source: content/C7-combinatorial-optimization/99-back/02-c7-where-next.md
source_hash: "e6a15c68"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể nhìn một bài toán trên một đồ thị và đặt ba câu hỏi. Các lời giải của nó sinh ra đa diện lồi nào? Những bất đẳng thức nào mô tả đa diện ấy, hay ít nhất một phần của nó? Bài toán đối ngẫu nói gì? Với các bài toán dễ, các câu trả lời cho một thuật toán và một chứng minh rằng kết quả của nó là tốt nhất. Với các bài toán khó, chúng cho một cận, và một thuật toán tốt ở gần cận đó. Các câu hỏi này dẫn tới nhiều cuốn sách khác.

## C32 Quy hoạch nửa xác định và tổng bình phương

Chương 11 đã làm tròn một bài toán quy hoạch nửa xác định. C32 bắt đầu từ các đa thức: nếu một đa thức là một tổng bình phương thì nó không âm ở đâu cả, và một bài toán quy hoạch nửa xác định có thể tìm ra các bình phương đó. Điều này cho một dãy các bài toán nới lỏng tốt dần theo từng bước. Bài toán nới lỏng của Mục 11.2 là bài toán đầu tiên trong dãy đó cho lát cắt lớn nhất. Cột mốc của C32 là định lý Putinar và sự hội tụ của dãy này. Nó cũng cần C17 và G7.

## C33 Quy hoạch nguyên

Chương 7 đã cắt các góc khỏi một tập đa diện, và Mục 7.8 đã đặt giá cho các điều kiện khó. C33 xây dựng toàn bộ lý thuyết về các nhát cắt, và kết hợp chúng với việc rẽ nhánh. Sau đó nó thêm các dàn vào phương pháp. Cột mốc của nó là định lý Lenstra: với số biến cố định, một bài toán quy hoạch nguyên giải được trong thời gian đa thức.

## C34 Thiết kế cơ chế

Nhiều biến đối ngẫu trong cuốn sách này là giá. Trong C34, hàng hóa và các giá trị thuộc về những người có thể không nói thật, và luật chơi phải làm cho sự trung thực là lựa chọn tốt nhất. Phép phân công và tính đối ngẫu trở lại ở đó, trước hết trong các cuộc đấu giá một món hàng, rồi trong các cuộc đấu giá nhiều món. Nó cũng cần C21.

## D13 Tập sắp thứ tự, dàn và matroid

Chương 8 đã dùng matroid để tối ưu. D13 nghiên cứu cấu trúc của chúng: dàn của các phẳng, những matroid nào đến từ các vectơ, và các đa thức làm nhiệm vụ đếm. Cột mốc của nó là định lý Zaslavsky, định lý đếm các miền của một cách sắp xếp các siêu phẳng.

## D14 Độ phức tạp tính toán

Chương 10, 11 và 12 đã phát biểu rằng có những tỉ số không thể đạt được trừ khi P = NP, hoặc trừ khi một giả thuyết sai. D14 chứng minh các kết quả đầu tiên thuộc loại này. Cột mốc của nó là định lý PCP: mỗi câu trả lời “có” của một bài toán trong NP có một chứng minh mà một bộ kiểm chứng có thể thử ở một số không đổi các vị trí ngẫu nhiên.

## D15 Thuật toán ngẫu nhiên hóa và P8 Xác suất nhiều chiều

Chương 10 làm tròn bằng đồng xu, và Chương 11 làm tròn bằng một mặt phẳng ngẫu nhiên. D15 là cuốn sách về các thuật toán dùng ngẫu nhiên. Nó bắt đầu với các lát cắt nhỏ nhất bằng phép co và kết thúc với một bước ngẫu nhiên trên các cặp ghép, để đếm gần đúng số cặp ghép. P8 có phần xác suất nhiều chiều đằng sau Chương 11. Mục 2.8 của nó chứng minh bất đẳng thức Grothendieck, bất đẳng thức nói một giá trị lớn nhất có thể tăng bao nhiêu nếu các số trở thành các vectơ.

## Các sách khác

Bốn cuốn sách bao quát phần lớn nội dung của cuốn này, mỗi cuốn có thứ tự và phong cách riêng.

- A. Schrijver, *Combinatorial Optimization: Polyhedra and Efficiency*, là bộ tra cứu lớn gồm ba tập. Sách có gần như mọi định lý của Chương 3 đến 9 cùng lịch sử đầy đủ. Hãy tìm ở đó trước nếu bạn muốn biết ai đã chứng minh một kết quả.
- B. Korte và J. Vygen, *Combinatorial Optimization: Theory and Algorithms*, gần với cuốn sách này nhất. Sách trình bày phần lớn các thuật toán của Chương 3 đến 12, với các cận chính xác cho thời gian của chúng.
- D. P. Williamson và D. B. Shmoys, *The Design of Approximation Algorithms*, sắp xếp chủ đề của Chương 10 đến 12 theo phương pháp: tham lam, làm tròn, gốc-đối ngẫu và nửa xác định.
- V. Traub và J. Vygen, *Approximation Algorithms for Traveling Salesman Problems*, đi tiếp từ Chương 12. Sách có các kết quả ở dưới 3/2 và các kết quả cho chi phí phụ thuộc vào chiều đi.

Hãy đọc lại ghi chép của bạn với một câu hỏi trong đầu: chứng chỉ là gì? Hãy lập một bảng với một dòng cho mỗi bài toán của cuốn sách. Hãy viết ở cột thứ nhất các bất đẳng thức, ở cột thứ hai các biến đối ngẫu, và ở cột thứ ba ý nghĩa của chúng trên bản đồ: khoảng cách, hào, giá hay lát cắt. Một số dòng kết thúc với một khe giữa hai bài toán. Ở các dòng này hãy viết tỉ số tốt nhất mà bạn biết, và tên định lý chứng minh tỉ số ấy.

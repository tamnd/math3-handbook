---
title: Ghi chú
source: content/D4-probabilistic-method/09-janson/notes.md
source_hash: "a430ad92"
translator: agent
reviewed_by: ""
---

## Lịch sử

S. Janson, T. Łuczak và A. Ruciński chứng minh một cận mũ cho xác suất để $G(n, p)$ không chứa bản sao nào của một đồ thị cố định, trong một bài báo năm 1990 xuất phát từ một hội nghị năm 1987. S. Janson chứng minh dạng tổng quát cho các biến cố tăng dạng $B_i \subseteq R$, cùng với cận cho đuôi dưới, năm 1990 [@janson1990]. R. Boppana và J. Spencer tìm ra chứng minh ngắn trong @sec:jsn-janson năm 1989 [@boppanaspencer1989]. Cuốn sách của Janson, Łuczak và Ruciński tập hợp các kết quả này [@jansonluczakrucinski2000].

V. Brun xây dựng phương pháp sàng của ông khoảng năm 1919 để đếm các cặp số nguyên tố sinh đôi, và trong xác suất, các tổng riêng đan dấu của @thm:jsn-brun mang tên ông. Đầu những năm 1970, D. W. Matula nhận thấy số clique của $G(n, 1/2)$ chỉ nhận ít giá trị, và năm 1976 B. Bollobás và P. Erdős chứng minh sự tập trung tại hai điểm [@bollobaserdos1976]. Năm 1975, G. R. Grimmett và C. J. H. McDiarmid chứng minh rằng cách tô tham lam dùng khoảng $n/\log_2 n$ màu, và đặt câu hỏi liệu sắc số có gần $n/(2 \log_2 n)$ không [@grimmettmcdiarmid1975]. B. Bollobás trả lời câu hỏi này năm 1988 bằng một martingale phơi bày [@bollobas1988]. Chứng minh trong @sec:jsn-chromatic, dùng bất đẳng thức Janson thay cho martingale, theo [@alon2016, Chapter 10].

## Đi tiếp từ đây

Chương 11 quay lại các clique có kích thước $2 \log_2 n$ trong trò chơi Ramsey của Erdős và Selfridge, trong đó một người chơi cố ý xây dựng một clique và phương pháp kỳ vọng có điều kiện ngăn người đó lại. Chương 12 hỏi một tính chất tăng của một tập ngẫu nhiên xuất hiện ở đâu, và so sánh ngưỡng với ngưỡng kỳ vọng, một cận đến từ các mômen bậc nhất. Các đuôi trên của @sec:jsn-limits và dáng điệu tinh hơn của $\chi(G(n, p))$ thuộc về tập D18 Đồ thị ngẫu nhiên.

## Sách khác

[@alon2016, Chapter 8] chứng minh bất đẳng thức Janson và sàng Brun dưới tên gọi nguyên lý Poisson, và [@alon2016, Chapter 10] áp dụng chúng cho số clique và sắc số. [@jansonluczakrucinski2000, Chapter 2] trình bày bất đẳng thức này bằng biến đổi Laplace cùng với đuôi dưới, và [@jansonluczakrucinski2000, Chapter 7] xét sắc số của $G(n, p)$ với mọi $p$.

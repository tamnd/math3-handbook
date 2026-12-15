---
title: Ghi chú
source: content/D1-discrete-mathematics/06-recurrence-relations/notes.md
source_hash: "942f2891"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leonardo xứ Pisa đưa bài toán về những con thỏ vào cuốn sách số học của ông, Liber Abaci năm 1202 [@sigler2002]. Tên gọi “số Fibonacci” xuất hiện muộn hơn nhiều, từ E. Lucas, người đã nghiên cứu chúng và các số $L_n$ của @exr:rec-binet-identities trong một công trình dài năm 1878 [@lucas1878]. Công trình đó cũng chứa các sự kiện về tính chia hết của @exr:rec-fibonacci-gcd. Lucas cũng là người nghĩ ra tháp Hà Nội. Ông bán câu đố này như một món đồ chơi vào năm 1883, dưới một tên giả, kèm theo câu chuyện về một ngôi đền nơi các thầy tu chuyển 64 chiếc đĩa bằng vàng. Câu chuyện được in trong cuốn sách về các trò chơi toán học của ông [@lucas1893].

Phương pháp của Mục 2 đến Mục 4 hình thành trong thế kỷ mười tám, trong các công trình của A. de Moivre, D. Bernoulli, L. Euler và J. L. Lagrange về chuỗi truy hồi và về phương trình sai phân. De Moivre đã biết công thức của @thm:binet vào năm 1730. J. Binet công bố nó năm 1843 [@binet1843], trong một công trình về phương trình sai phân tuyến tính, và tên ông gắn liền với công thức. J. Steiner đếm các miền của mặt phẳng và của không gian bị cắt bởi các đường thẳng và các mặt phẳng năm 1826 [@steiner1826], như trong @prop:lines-regions và @exr:rec-regions-space. D. D. Wall nghiên cứu chu kỳ của các số Fibonacci modulo $m$ năm 1960 [@wall1960]. Một số câu hỏi về chúng vẫn còn mở.

Cũng các phương trình $F_{2k} = F_k(2F_{k+1} - F_k)$ và $F_{2k+1} = F_k^2 + F_{k+1}^2$ đứng sau phương pháp nhân đôi nhanh còn suy ra được từ các lũy thừa của ma trận có các hàng $(1, 1)$ và $(1, 0)$, và cả hai ý tưởng đều xuất hiện trong phân tích thuật toán. G. Lamé dùng các số Fibonacci năm 1844 để chặn số bước của thuật toán Euclid [@knuth1997, Section 4.5.3].

## Đi tiếp từ đây

Chương 7 giải lại các hệ thức truy hồi tuyến tính bằng hàm sinh và phân thức đơn giản, và giải quy tắc Catalan của Mục 6, vốn không tuyến tính. Chương 16 xét quy tắc chia để trị $T(n) = aT(n/b) + f(n)$ với mọi $n$. A1 Đại số tuyến tính giải thích các định lý của Mục 2 và Mục 3. Ở đó các nghiệm của một quy tắc thuần nhất cấp $k$ tạo thành một không gian vectơ chiều $k$. Bước chuyển từ $(a_n, \dots, a_{n+k-1})$ sang cửa sổ tiếp theo là một ma trận, và các giá trị riêng của nó là các nghiệm của đa thức đặc trưng. Các phương trình vi phân tuyến tính của N1 Chương 17 theo cùng khuôn mẫu đó, với $e^{rx}$ thay cho $r^n$ và $x e^{rx}$ cho một nghiệm kép. Trong lý thuyết số, các số Fibonacci và Lucas cho các phép kiểm tra tính nguyên tố, và các chu kỳ của @exr:rec-pisano dẫn đến những bài toán mở.

## Sách khác

[@graham1994, Chapter 1] bắt đầu với tháp Hà Nội và các đường thẳng trong mặt phẳng, và giải chúng bằng phỏng đoán và quy nạp như ở Mục 1. [@graham1994, Section 6.6] có nhiều đẳng thức về các số Fibonacci. [@levin2019, Section 2.4] giải hệ thức truy hồi bằng đa thức đặc trưng ở mức độ của chương này, với nhiều bài tập. [@lovasz2003, Chapter 4] là một chương ngắn và dễ đọc về các số Fibonacci và công thức Binet. [@stanley2012, Chapter 4] xét các hệ thức truy hồi tuyến tính qua các hàm sinh hữu tỉ, ở mức độ cao hơn.

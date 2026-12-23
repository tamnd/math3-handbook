---
title: "Ghi chú"
source: content/T5-local-fields/11-hilbert-symbol/notes.md
source_hash: "6e633eb2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert đưa ra ký hiệu của mình trong bản báo cáo năm 1897 về các trường số [@hilbert1897]. Ông định nghĩa nó bằng các chuẩn modulo các lũy thừa của một số nguyên tố, và mục đích của ông là luật thuận nghịch bậc hai. Khẳng định rằng tích của mọi ký hiệu bằng $1$ chính là dạng của luật này theo cách phát biểu của ông. Ông chưa có các trường $\mathbb{Q}_p$. Hensel tạo ra chúng trong cùng những năm đó.

Hasse là học trò của Hensel. Ông lấy các dạng toàn phương trên $\mathbb{Q}$ và xét chúng trong mọi trường đầy đủ hóa, để tìm các số mà một dạng biểu diễn [@hasse1923]. Các lớp của các dạng là chủ đề của một bài báo thứ hai trong cùng năm. Một năm sau, ông làm việc trên mọi trường số [@hasse1924]. Ở đó, ông cần ký hiệu trên các mở rộng hữu hạn của $\mathbb{Q}_2$.

Witt làm thay đổi lĩnh vực này vào năm 1937 [@witt1937]. Ông thay các ma trận bằng một không gian vectơ với một dạng toàn phương, và ông chứng minh định lý giản ước trên mỗi trường có đặc số khác $2$. Trong bài báo của ông, các phần không đẳng hướng của mọi dạng trên một trường lập thành một vành. Đối với $\mathbb{Q}_p$, số phần tử của vành này là số các lớp không đẳng hướng, kể cả dạng hạng $0$. Với $p$ lẻ, số đó là $4 + 6 + 4 + 1 + 1 = 16$, và với $p = 2$, số đó là $32$.

## Đi tiếp từ đây

Chương 12 kết hợp các chỗ lại với nhau. Chương đó chứng minh công thức tích của Hilbert và định lý Hasse-Minkowski. Theo định lý này, một dạng toàn phương trên $\mathbb{Q}$ có một nghiệm không tầm thường nếu nó có một nghiệm như vậy trên $\mathbb{R}$ và trên mỗi $\mathbb{Q}_p$. Trên $\mathbb{Q}_p$, luôn có một nghiệm khi số biến từ $5 = 2^2 + 1$ trở lên. Đối với các dạng bậc cao hơn, câu hỏi này khó. Chương 10 xét câu hỏi đó, và đưa ra một dạng bậc $4$ có $18$ biến không có nghiệm không tầm thường nào trên $\mathbb{Q}_2$.

Trong T6, ký hiệu trở thành một trường hợp riêng của ánh xạ thuận nghịch: $(a, b)$ cho biết tự đẳng cấu ứng với $b$ tác động lên $\sqrt a$ như thế nào. Có một ký hiệu như vậy cho các căn bậc $n$ nếu $K$ chứa các căn bậc $n$ của đơn vị.

Mathlib có các dạng toàn phương trên một vành và chứng minh rằng mỗi dạng trên một trường đều tương đương với một dạng chéo nếu $2$ khả nghịch (`QuadraticForm.equivalent_weightedSumSquares`). Nó có luật quán tính trên $\mathbb{R}$, và các đại số quaternion dưới tên `QuaternionAlgebra` [@mathlib2026]. Theo như ta biết, Mathlib chưa có ký hiệu Hilbert, bất biến Hasse cũng như các định lý của Witt.

## Sách khác

Cuốn [@serre1973, Các chương III và IV] ngắn gọn và đầy đủ đối với $\mathbb{Q}_p$. Cuốn này chứng minh các công thức từ các bình phương, như @prop:lqfm-direct đã làm. Cuốn [@cassels1978, Các chương 1 đến 4] có cùng lý thuyết đó và đi tiếp tới các dạng trên $\mathbb{Z}_p$ và $\mathbb{Z}$. Cuốn [@lam2005, Các chương I và VI] có lý thuyết đại số của các dạng trên một trường bất kỳ, với vành Witt. Sau đó, cuốn này xét các trường địa phương với các đại số quaternion của chúng.

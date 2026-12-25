---
title: "Ghi chú"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/notes.md
source_hash: "6365f592"
translator: agent
reviewed_by: ""
---

## Lịch sử

Câu hỏi giả thuyết có đúng trên trung bình hay không đã có từ trước định lý này. Năm 1948, A. Rényi dùng một trung bình theo các môđun để viết các số chẵn thành một số nguyên tố cộng với một số có ít thừa số nguyên tố [@renyi1948]. M. B. Barban phát triển một phương pháp dùng mật độ của các không điểm [@barban1966]. Năm 1965, E. Bombieri chứng minh định lý của chương này bằng sàng lớn của ông [@bombieri1965]. Cùng năm đó, A. I. Vinogradov công bố định lý này cho các môđun tới $x^{1/2 - \varepsilon}$, theo con đường của Barban [@vinogradov1965]. Năm 1968, P. X. Gallagher đưa ra một chứng minh ngắn hơn không cần đến các không điểm [@gallagher1968]. R. C. Vaughan thay việc dùng $\frac{L'}{L}$ bằng đồng nhất thức của ông [@vaughan1980], và đây là chứng minh trong sách này.

H. Davenport và H. Halberstam chứng minh định lý về trung bình bình phương vào năm 1966 [@davenporthalberstam1966]. Tên của định lý còn ghi công Barban [@barban1966]. Năm 1930, E. C. Titchmarsh tìm ra hằng số cho $\sum \tau(p - 1)$ khi thừa nhận giả thuyết tổng quát [@titchmarsh1930]. Yu. V. Linnik chứng minh công thức này mà không cần giả thuyết nào, bằng phương pháp phân tán của ông [@linnik1963]. P. D. T. A. Elliott và H. Halberstam phát biểu giả thuyết của họ trong một bài báo công bố năm 1970 [@elliotthalberstam1970].

## Đi tiếp từ đây

Chương 12 tập hợp những điều đã biết về giả thuyết Riemann. Ở đó các không điểm được đếm trên trung bình, giống như các sai số ở đây. Tập T9 (Phương pháp sàng), một tập đã có trong kế hoạch, dùng định lý này thay cho giả thuyết.

## Sách khác

Cuốn [@davenport2000, Chương 28] chứng minh định lý theo cách này, và Chương 29 của cuốn đó có trung bình bình phương. Cuốn [@iwanieckowalski2004, Chương 17] xét các dãy tổng quát hơn các số nguyên tố. Cuốn [@bombieri1987] là một bản trình bày đầy đủ của chính người tìm ra định lý, với cái sàng và các ứng dụng.

Mathlib [@mathlib2026] có đặc trưng nguyên thủy đứng sau một đặc trưng, với tên `DirichletCharacter.primitiveCharacter`. Nó cũng có phép đổi môđun cho hàm $L(s, \chi)$, với tên `DirichletCharacter.LFunction_changeLevel`. Kết quả sau là khuôn mẫu cho @lem:anbv-reduction. Ta không tìm thấy ở đó một giá trị trung bình theo các môđun. Một mô-đun Lean cho chương này sẽ là `Math3/T3/Ch11BombieriVinogradov.lean`. Điều mới trong đó sẽ là @lem:anbv-reduction và @thm:anbv-bombieri-vinogradov.

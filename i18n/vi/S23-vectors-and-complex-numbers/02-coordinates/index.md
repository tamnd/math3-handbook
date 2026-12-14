---
title: Vectơ trong tọa độ
source: content/S23-vectors-and-complex-numbers/02-coordinates/index.md
source_hash: "d1cb3d2a"
translator: agent
reviewed_by: ""
---

Một robot chuyển các thùng hàng trên sàn của một nhà kho. Trên sàn có một lưới đường kẻ cách nhau một mét, và robot đọc mỗi lệnh dưới dạng hai số. Lệnh “4, 3” có nghĩa là: đi 4 m dọc theo các hàng và 3 m dọc theo các cột. @fig:coord-opening vẽ hai lệnh như vậy. Robot thực hiện lệnh thứ nhất từ chỗ đỗ $P$ của nó, và thực hiện lệnh thứ hai từ chỗ nó dừng lại.

::: figure fig:coord-opening {fig=s23-coord-opening width=0.7}
Robot thực hiện lệnh $(4, 3)$, rồi lệnh $(2, -2)$. Nó dừng ở $R$. Chỉ một lệnh $(6, 1)$ đưa nó từ $P$ đến $R$ ngay một lần.
:::

Hai lệnh này là hai vectơ, và robot cộng chúng. Robot không vẽ hình bình hành. Nó cộng các số thứ nhất, $4 + 2 = 6$, và cộng các số thứ hai, $3 + (-2) = 1$. Ở Chương 1, ta cộng các mũi tên bằng hình vẽ. Trong chương này, mỗi vectơ trở thành một cặp số, và hình vẽ trở thành những phép tính mà máy tính bỏ túi hay robot cũng làm được.

Ý tưởng này đã có từ lâu. Vào những năm 1630, René Descartes và Pierre de Fermat gọi tên các điểm của mặt phẳng bằng các cặp số. Ở đây ta làm điều tương tự với các dịch chuyển của mặt phẳng.

## Mục tiêu

Học xong chương này, bạn có thể:

1. viết một vectơ qua các thành phần của nó, và cộng các vectơ cũng như nhân chúng với một số theo từng thành phần;
2. tìm vectơ đi từ một điểm đến một điểm khác khi biết tọa độ của hai điểm;
3. tính độ dài của một vectơ và khoảng cách giữa hai điểm;
4. tìm điểm chia một đoạn thẳng theo một tỉ số cho trước, và tìm trọng tâm của một tam giác;
5. phân biệt một điểm với một vectơ khi cả hai được viết thành một cặp số.

## Kiến thức cần có

Bạn cần Chương 1: tổng và bội của các vectơ, và @thm:two-directions. Từ các tập trước, bạn cần tọa độ của điểm trong mặt phẳng, định lý Pythagoras, và sin, côsin của một góc trong tam giác vuông.

::: note {for=teachers}
Chương này biến hình học của Chương 1 thành tính toán. Mỗi quy tắc về thành phần đều được chứng minh từ một quy tắc của Chương 1, để người đọc thấy vì sao phép tính đúng. Khó khăn thường gặp là cặp số $(3, 4)$ có thể là tên của một điểm và cũng có thể là tên của một vectơ. @pit:coord-point-or-vector và @exr:coord-point-or-vector xử lý khó khăn này, và vectơ vị trí làm cho mối liên hệ trở nên chính xác. Khó khăn thứ hai là thứ tự của các trọng số trong công thức chia đoạn thẳng (@pit:coord-ratio-order). Mục 1 và Mục 2 mỗi mục vừa một tiết học. Mục 4 có thể cần hai tiết nếu lớp làm các bài tập về đường trung tuyến và hình bình hành.
:::

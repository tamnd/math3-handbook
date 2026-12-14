---
title: Ghi chú
source: content/S23-vectors-and-complex-numbers/02-coordinates/notes.md
source_hash: "d8f3992f"
translator: agent
reviewed_by: ""
---

## Lịch sử

René Descartes công bố phương pháp tọa độ của ông năm 1637, như một phụ lục của cuốn *Discourse on Method*. Pierre de Fermat có cùng ý tưởng vào khoảng thời gian đó, trong một bản thảo được chuyền tay giữa bạn bè [@stillwell2010, Chương 7]. Cả hai đều gọi tên các điểm bằng các cặp số và biến các đường cong thành phương trình. Không ai trong hai người viết vectơ thành cặp số.

Thành phần của vectơ xuất hiện cùng với các quaternion của William Rowan Hamilton năm 1843. Một quaternion có một phần gồm ba số đi với ba ký hiệu đơn vị $i$, $j$ và $k$, và Hamilton gọi phần này là một vectơ [@crowe1967]. Vào những năm 1880, Josiah Willard Gibbs và Oliver Heaviside giữ các chữ $\mathbf{i}$, $\mathbf{j}$ và $\mathbf{k}$ cho các vectơ đơn vị trên các trục [@crowe1967]. Đó là lý do nhiều sách ngày nay vẫn dùng các chữ này. Cuốn sách này viết $\mathbf{e}_1$, $\mathbf{e}_2$ và $\mathbf{e}_3$, giống như A1 Đại số tuyến tính (@rem:coord-ij).

## Đi tiếp từ đây

Chương 3 dùng thành phần để tính góc giữa hai vectơ bằng một phép nhân mới, tích vô hướng. Chương 5 thêm thành phần thứ ba cho vectơ trong không gian. Công thức chia đoạn thẳng của @thm:coord-section có cùng dạng trong không gian.

Trong A1 Đại số tuyến tính, một vectơ là một danh sách $n$ số, viết thành cột, và các quy tắc của @prop:coord-rules trở thành định nghĩa của tổng và bội. Số $u_1 v_2 - u_2 v_1$ của @prop:coord-parallel là định thức của hai vectơ. Nó đo diện tích của hình bình hành dựng trên hai vectơ đó (@exr:coord-area), và A1 Đại số tuyến tính dành cả một chương cho nó.

Trong thư viện Lean của cuốn sách, một vectơ của mặt phẳng viết theo thành phần là một hàm cho một số thực ứng với mỗi chỉ số trong hai chỉ số. Khi đó các quy tắc của @prop:coord-rules đúng bằng cách tính từng thành phần.

## Sách khác

Gelfand, Glagoleva và Kirillov [@gelfand1990] viết một cuốn sách ngắn về phương pháp tọa độ cho học sinh, với nhiều bài toán. Strang và Herman [@strang2016, Mục 2.1] trình bày thành phần với các ví dụ từ vật lý. Rusczyk [@rusczyk2009] có các bài toán về vectơ trong tọa độ ở mức thi học sinh giỏi. Hefferon [@hefferon2020, Chương One, Mục II] đi từ mũi tên đến các cột số, như A1 Đại số tuyến tính.

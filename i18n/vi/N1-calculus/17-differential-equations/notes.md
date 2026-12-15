---
title: Ghi chú
source: content/N1-calculus/17-differential-equations/notes.md
source_hash: "bce13f5b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Newton và Leibniz đã giải phương trình vi phân ngay từ khi phép tính vi tích phân ra đời, thường bằng chuỗi. Euler giải các phương trình tuyến tính bằng thừa số tích phân, và ông mô tả phương pháp của @sec:ode-euler trong cuốn *Institutiones calculi integralis* xuất bản từ 1768 đến 1770 [@oconnor1998e]. Trong một thời gian dài, một nghiệm có nghĩa là một công thức. Cauchy thay đổi điều này trong các bài giảng của ông vào những năm 1820: ông chứng minh rằng các đa giác Euler hội tụ tới một nghiệm, đó là một chứng minh sự tồn tại mà không cần công thức. Năm 1868, Lipschitz tìm ra điều kiện của @def:lipschitz để chứng minh này có hiệu lực.

Émile Picard công bố phương pháp xấp xỉ liên tiếp trong một bài báo dài năm 1890 về phương trình đạo hàm riêng [@picard1890]. Năm 1894, Ernst Lindelöf áp dụng phương pháp này cho các phương trình cấp một, và mở rộng khoảng mà trên đó các xấp xỉ hội tụ [@lindelof1894]. Cùng năm với Picard, Giuseppe Peano chứng minh rằng tính liên tục của $f$ đủ để có một nghiệm [@peano1890], và ông đưa ra một phương trình có nhiều nghiệm. Thomas Grönwall chứng minh bất đẳng thức mang tên ông năm 1919, trong một bài báo về sự phụ thuộc của nghiệm vào tham số [@gronwall1919].

Pierre-François Verhulst đề xuất phương trình logistic năm 1838, trong một ghi chú ngắn về sự tăng dân số của Pháp, Bỉ và các nước khác [@verhulst1838]. Karl Heun công bố phương pháp của ông năm 1900, và Carl Runge cùng Wilhelm Kutta tìm ra các phương pháp cấp cao hơn của @exr:ode-heun-order vào khoảng cùng thời gian đó.

## Đi tiếp từ đây

Tập về giải tích nhiều biến xét các hệ $\mathbf y' = \mathbf f(x, \mathbf y)$, trong đó cùng chứng minh của @thm:picard-lindelof vẫn có hiệu lực với vectơ thay cho số. Các đường dòng của một trường vectơ là nghiệm của một hệ như vậy. Phần đại số tuyến tính trong A1, Chapter 9 giải các hệ tuyến tính $\mathbf x' = A\mathbf x$ bằng vectơ riêng. Một tập sau về phương trình vi phân thường nghiên cứu nghiệm cực đại, tính ổn định, mặt phẳng pha và bài toán biên. Một tập về giải tích số nghiên cứu các phương pháp của Runge và Kutta và các phương trình cứng của @pit:ode-euler-unstable. Thư viện Lean Mathlib chứng minh định lý Picard và Lindelöf và tính duy nhất thông qua bất đẳng thức Grönwall.

## Sách khác

- Teschl, *Ordinary Differential Equations and Dynamical Systems* [@teschl2012]. Chapter 2 chứng minh định lý Picard và Lindelöf và định lý Peano, và cuốn sách tiếp tục tới lý thuyết định tính. Một bản miễn phí có trên trang web của tác giả.
- Hairer, Nørsett và Wanner, *Solving Ordinary Differential Equations I* [@hairer1993]. Chapter I trình bày lý thuyết cổ điển cùng lịch sử của nó, từ Newton và Euler tới Picard và Peano. Chapter II xét các phương pháp của Runge và Kutta, là những cải tiến của phương pháp Heun.

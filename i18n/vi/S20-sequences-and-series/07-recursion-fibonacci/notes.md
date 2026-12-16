---
title: Ghi chú
source: content/S20-sequences-and-series/07-recursion-fibonacci/notes.md
source_hash: "bdeb2a59"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leonardo xứ Pisa, ngày nay được biết đến với tên Fibonacci, hoàn thành cuốn *Liber Abaci* vào năm 1202, và một ấn bản thứ hai ra đời vào năm 1228 [@oconnor1998fi]. Bài toán về những con thỏ nằm trong phần thứ ba của cuốn sách [@oconnor1998fi]. Bản dịch tiếng Anh của Laurence Sigler có bài toán này và danh sách các số đếm mà Leonardo ghi ở lề trang [@sigler2002, pages 404 and 405]. Édouard Lucas đã nghiên cứu kỹ dãy số này và dãy số họ hàng của nó 1, 3, 4, 7, 11 vào năm 1878 [@lucas1878].

Các số này cổ hơn những con thỏ. Parmanand Singh chỉ ra rằng các học giả Ấn Độ nghiên cứu về vần luật đã dùng các số này để đếm các nhịp điệu của âm tiết ngắn và âm tiết dài. Virahanka, giữa năm 600 và năm 800, Gopala, trước năm 1135, và Hemacandra, khoảng năm 1150, đều đã đưa ra quy tắc rằng mỗi số đếm là tổng của hai số đếm đứng trước nó [@singh1985].

Euclid đã định nghĩa phép chia một đoạn thẳng theo tỉ số cực và trung, tức là tỉ số vàng của chúng ta. Kepler liên hệ nó với các tỉ số của các số Fibonacci trong một bức thư năm 1609, và tên gọi “lát cắt vàng” xuất hiện trên sách in vào năm 1835 [@oconnor2001gr]. Công thức tường minh của @thm:rcs-binet mang tên Jacques Binet, người đã công bố nó vào năm 1843 trong một công trình về phương trình sai phân tuyến tính [@binet1843]. De Moivre đã tìm ra nó vào năm 1718 [@oconnor2015bi].

## Đọc thêm

Graham, Knuth và Patashnik dành trọn một mục cho các số Fibonacci, với đẳng thức Cassini, đẳng thức vết cắt của @sec:rcs-counting và nhiều đẳng thức khác [@graham1994, Section 6.6]. Giáo trình miễn phí OpenStax trình bày công thức truy hồi và các số Fibonacci với các ví dụ có lời giải [@abramson2021, section 11.1]. Gelfand và Shen [@gelfand1993] cùng Rusczyk và Crawford [@rusczyk2008] đưa ra các bài toán về dãy số và truy hồi ở trình độ của cuốn sách này. Trong trợ lý chứng minh Lean, thư viện Mathlib định nghĩa các số Fibonacci là `Nat.fib`, với $F_0 = 0$. Thư viện chứng minh đẳng thức Cassini, đẳng thức vết cắt của @sec:rcs-counting, công thức Binet và giới hạn của các tỉ số. Tỉ số vàng là `Real.goldenRatio` [@mathlib2026].

## Kiến thức này dẫn tới đâu

Chương 8 biến lập luận domino của @prop:rcs-same-start thành nguyên lý chứng minh quy nạp, và chứng minh đẳng thức Cassini và công thức Binet theo dạng đó. Chương 10 và Chương 11 làm chính xác ý nghĩa của việc các tỉ số $F_{n+1} / F_n$ ổn định gần $\phi$. D1 Toán rời rạc giải mọi hệ thức truy hồi tuyến tính với hệ số cố định bằng phương pháp của @thm:rcs-binet, và F1 Chứng minh dùng các định nghĩa truy hồi cho tập hợp và hàm số. Trong N1 Giải tích, một quy tắc $a_{n+1} = f(a_n)$ xuất hiện lại trong phương pháp Newton tìm nghiệm của một phương trình. A1 Đại số tuyến tính viết bước $(F_n, F_{n+1}) \mapsto (F_{n+1}, F_{n+1} + F_n)$ dưới dạng một ma trận, và các lũy thừa của ma trận đó cho các số Fibonacci.

---
title: Đi tiếp từ đây
source: content/T4-elliptic-curves/99-back/02-t4-where-next.md
source_hash: "31b9480e"
translator: agent
reviewed_by: ""
---

Giờ đây bạn có thể cộng các điểm trên một đường cong bậc ba và chứng minh rằng chúng tạo thành một nhóm. Bạn có thể tìm các điểm có cấp hữu hạn của một đường cong trên $\mathbb{Q}$ và chứng minh định lý Mordell, và bạn có thể tính hạng bằng phương pháp xuống thang bậc 2. Bạn có thể đếm các điểm trên một trường hữu hạn, chứng minh chặn Hasse, và chạy các phương pháp mật mã và phương pháp phân tích thừa số dựng trên nó. Bạn có thể chuyển qua lại giữa các dàn trong $\mathbb{C}$ và các đường cong, tính các đẳng giống và cặp ghép Weil, và tìm các đường cong có phép nhân phức. Bạn đã gặp bài toán số đồng dư, giả thuyết Birch và Swinnerton-Dyer, và định lý modula đứng sau định lý lớn Fermat. Các kỹ năng này mở ra nhiều con đường.

## T16 Số học của đường cong eliptic

Chương 5 đã tính hạng trên $\mathbb{Q}$ bằng phương pháp xuống thang bậc 2 và gặp nhóm Ш ở nơi phương pháp thất bại. T16 làm phương pháp xuống thang trên một trường số bất kỳ, với nhóm Selmer và định lý Mordell-Weil yếu một cách đầy đủ. Nó thêm các nhóm hình thức, phép rút gọn một đường cong tại một số nguyên tố, và thuật toán Tate cho mô hình tối tiểu. Nó cần T6 Lý thuyết trường lớp cùng với cuốn sách này.

## T12 Biểu diễn Galois

Chương 9 đã cho nhóm Galois của $\overline{\mathbb{Q}}/\mathbb{Q}$ tác động lên môđun Tate của một đường cong, và điều đó cho một biểu diễn trong $\mathrm{GL}_2(\mathbb{Z}_\ell)$. T12 nghiên cứu các biểu diễn này một cách tổng quát. Nó chứng minh các định lý nâng modula và theo dõi chứng minh định lý lớn Fermat mà Chương 12 đã phác thảo. Nó cũng cần T6, T7 Dạng modula và G19 Đối đồng điều étale.

## T10 Đa tạp abel

Một đường cong eliptic là một đường cong có giống 1, và các điểm của nó tạo thành một nhóm. Một đường cong có giống cao hơn có một đa tạp Jacobi, một đa tạp abel có số chiều lớn hơn, và luật nhóm nằm ở đó. T10 dựng các đa tạp Jacobi, nghiên cứu các đẳng giống và các môđun Tate của chúng, và chứng minh định lý đẳng giống của Tate trên các trường hữu hạn. Nó cũng cần G14 Đối đồng điều của lược đồ.

## C9 Mật mã học

Chương 7 đã chạy Diffie-Hellman trên đường cong eliptic và phương pháp của Lenstra. C9 đặt chúng cạnh RSA và các phương pháp khác của mật mã học hiện đại. Nó bàn về các cặp ghép trên các đường cong trên trường hữu hạn, mà cặp ghép Weil của Chương 9 làm cho khả thi, và các sơ đồ dựa trên đẳng giống nhằm chống lại máy tính lượng tử. Nó cũng cần P1 Xác suất.

## Song song với cuốn sách này

G2 Hình học cổ điển có mặt phẳng xạ ảnh mà trong đó Chương 1 vẽ các đường cong bậc ba của nó. G3 Đường cong và mặt và G6 Mặt Riemann cho giống của một đường cong và xuyến của Chương 8 một chỗ đứng hình học. D12 Thuật toán cho các thời gian chạy và ký hiệu $O$ mà Chương 7 dùng để so sánh các thuật toán của nó. A6 Môđun nghiên cứu vành tự đồng cấu của một môđun, mà Mục 9.7 so sánh với $\operatorname{End}(E)$ tác động lên môđun Tate.

## Sách

Silverman và Tate, Rational Points on Elliptic Curves, bao quát các Chương 1 đến 7 ở cùng trình độ, và nhiều ví dụ của cuốn sách này lấy từ đó. Washington, Elliptic Curves: Number Theory and Cryptography, đi sâu hơn vào các phép tính của Chương 6 và 7. Koblitz, Introduction to Elliptic Curves and Modular Forms, bắt đầu từ bài toán số đồng dư của Chương 11 và đi tới định lý Tunnell qua các dạng modula có trọng số nửa nguyên. Silverman, The Arithmetic of Elliptic Curves, là giáo trình sau đại học chuẩn và dẫn vào T16. Cox, Primes of the Form $x^2 + ny^2$, kể câu chuyện về phép nhân phức mà Chương 10 mở đầu. Husemöller, Elliptic Curves, và Cassels, Lectures on Elliptic Curves, cho thêm hai cách nhìn về cùng một vùng đất.

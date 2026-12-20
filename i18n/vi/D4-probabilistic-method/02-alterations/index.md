---
title: Sửa đổi và xóa bỏ
source: content/D4-probabilistic-method/02-alterations/index.md
source_hash: "c6fa1fe7"
translator: agent
reviewed_by: ""
---

Chương 1 đã tô các cạnh của $K_n$ một cách ngẫu nhiên. Khi số bản sao đơn sắc trung bình của $K_k$ nhỏ hơn 1, có một cách tô không có bản sao nào như vậy, và do đó $R(k, k) > n$. Nếu trung bình là 5, hay 50, trong khi $n$ cỡ hàng trăm thì sao? Khi đó có một cách tô chỉ có vài bản sao xấu, và @fig:altr-opening cho thấy ta có thể làm gì với nó. Ta bỏ một đỉnh khỏi mỗi bản sao xấu, và phần còn lại là một cách tô của một đồ thị đầy đủ nhỏ hơn mà không có bản sao xấu nào.

::: figure fig:altr-opening {fig=d4-altr-opening width=1}
(a) Một phép tô hai màu ngẫu nhiên của $K_8$, với cạnh đỏ vẽ nét liền và cạnh xanh vẽ nét đứt. Hai tập bốn đỉnh tạo thành các bản sao đơn sắc của $K_4$, vẽ đậm. (b) Một đỉnh rỗng của mỗi bản sao bị bỏ đi. Cách tô của $K_6$ còn lại không có $K_4$ đơn sắc nào.
:::

Bước sửa này là phương pháp xóa. Một đối tượng ngẫu nhiên được phép có vài lỗi, và một thay đổi sau lựa chọn ngẫu nhiên sẽ loại bỏ chúng. Chương này dùng nó cho số Ramsey, tập độc lập, đồ thị có chu vi vòng lớn, tập thống trị, giao điểm của các hình vẽ, liên thuộc giữa điểm và đường thẳng, và mã. Trong mỗi trường hợp, thay đổi tốn một ít, và trung bình cho ta biết ít đến đâu.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh $R(k, k) > n - \binom{n}{k} 2^{1 - \binom{k}{2}}$ với mọi $n$, và tìm $n$ tốt nhất cho một $k$ cho trước;
- tìm tập độc lập và tập thống trị bằng một tập ngẫu nhiên và một bước sửa, và so sánh các cận với phương pháp tham lam;
- tính số chu trình ngắn trung bình trong $G(n, p)$, và giải thích phép xóa trong định lý Erdős về chu vi vòng;
- chứng minh bổ đề giao cắt bằng một đồ thị con cảm sinh ngẫu nhiên, và dùng nó để chặn số liên thuộc giữa điểm và đường thẳng;
- chứng minh một cận dưới cho kích thước của một mã nhị phân bằng cách xóa các cặp gần nhau;
- giải thích vì sao phép xóa cho $R(3, k) \ge c (k / \ln k)^{3/2}$, và phương pháp dừng lại ở đâu.

## Kiến thức cần có

Bạn cần phương pháp mômen bậc nhất của Chương 1: tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite), và tính chất: một biến ngẫu nhiên nhận một giá trị không vượt quá trung bình của nó với xác suất dương. Từ D1, bạn cần [[ramsey-number|các số Ramsey]] và cận của Erdős (@thm:erdos-lower-bound), [[independent-set|các tập độc lập]], [[chromatic-number|sắc số]], và công thức Euler cho [[planar-graph|các đồ thị phẳng]] (@thm:euler-formula, @prop:planar-edge-bound). Từ D3, bạn cần chặn của Caro và Wei (@thm:tur-caro-wei) và định lý Erdős về chu vi vòng (@thm:vcol-erdos-girth). @sec:altr-codes dùng [[hamming-distance|khoảng cách Hamming]] $d_H(u, v)$ của hai từ.

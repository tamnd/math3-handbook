---
title: "Tóm tắt"
source: content/D15-randomized-algorithms/03-randomized-hashing/summary.md
source_hash: "150730b2"
translator: agent
reviewed_by: ""
---

- Nếu $u > (n - 1)m$, mỗi hàm cố định $h \colon U \to \{0, \dots, m - 1\}$ gửi $n$ khóa nào đó vào cùng một ô. Chọn $h$ một cách ngẫu nhiên loại bỏ các tập xấu, nhưng một hàm ngẫu nhiên hoàn toàn tốn $u\log_2 m$ bit (@sec:hash-opening).
- Một họ là phổ quát mạnh nếu mỗi hai khóa khác nhau nhận mỗi cặp giá trị với xác suất $1/m^2$ (@def:hash-strongly-universal). Các ánh xạ afin $ax + b$ trên $\mathbb{F}_p$ tạo thành một họ như vậy (@prop:hash-affine), và các đa thức bậc nhỏ hơn $k$ cho tính độc lập $k$-bộ (@prop:hash-polynomial). Phép lấy số dư theo môđun $m < p$ với $a \ne 0$ giữ tính phổ quát, nhưng không giữ tính đều.
- Hai tầng của Fredman, Komlós và Szemerédi lưu $n$ khóa với $n^2 < p$ trong $n$ ô và ít hơn $4n$ ngăn. Thời gian kỳ vọng là $O(n)$, và một phép tra cứu đọc một ngăn trong trường hợp xấu nhất (@thm:hash-fks).
- Ta đặt được các khóa của một bảng băm chim cu đúng khi không thành phần nào của đồ thị chim cu có nhiều cạnh hơn đỉnh (@prop:hash-cuckoo-placeable). Các đường đi dài và các thành phần như vậy đều hiếm khi $r \ge (1 + \varepsilon)n$ (@lem:hash-cuckoo-paths).
- Với các hàm ngẫu nhiên hoàn toàn và $r \ge (1 + \varepsilon)n$ ô trong mỗi bảng, một phép tra cứu trong băm chim cu đọc hai ô. Một phép chèn thực hiện $O(1)$ lần đặt theo kỳ vọng, và gây ra băm lại với xác suất nhiều nhất $c_\varepsilon/n^2$ (@thm:hash-cuckoo).
- Trong một bộ lọc Bloom với các hàm ngẫu nhiên hoàn toàn, số $X$ các bit không có trung bình $m(1 - \frac{1}{m})^{kn}$ và tập trung trong phạm vi $O(\sqrt{kn})$ quanh trung bình (@prop:hash-bloom-zeros). Tỷ lệ cổ điển $(1 - p_0)^k$ là một cận dưới của tỷ lệ thật $\rho$, và gần với nó khi $m$ lớn (@prop:hash-bloom-rate).
- Với $c = m/n$ bit cho mỗi khóa, số hàm tốt nhất gần $k^* = c\ln 2$, và khi đó tỷ lệ vào khoảng $0.6185^c$. Một tỷ lệ $\varepsilon$ cần khoảng $1.4427\log_2(1/\varepsilon)$ bit cho mỗi khóa (@prop:hash-bloom-best).
- Mỗi bộ lọc với tỷ lệ $\varepsilon$ cần ít nhất $n\log_2(u/(n + \varepsilon(u - n)))$ bit, tức là khoảng $n\log_2(1/\varepsilon)$ khi tập vũ trụ lớn (@prop:hash-space-lower). Vậy bộ lọc Bloom chỉ kém tốt nhất nhiều nhất một thừa số $1.4427$.
- Một phương pháp tham lam của địa chỉ mở bác bỏ phỏng đoán của Yao, dò tuyến tính chạy tốt với tính độc lập 5-bộ, và một kho phụ gồm $s$ ô hạ xác suất thất bại của băm chim cu xuống $O(n^{-s-1})$. Mỗi cận chỉ đúng trong mô hình của riêng nó (@sec:hash-known).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $U$, $u$ | tập tất cả các khóa và cỡ $u = \lvert U \rvert$ của nó | @sec:hash-opening |
| $S$, $n$ | tập các khóa cần lưu và cỡ $n = \lvert S \rvert$ của nó | @sec:hash-opening |
| $m$ | số ô của một bảng, hoặc số bit của một bộ lọc Bloom | @sec:hash-opening |
| $\alpha$ | hệ số tải $\alpha = n/m$ | @sec:hash-opening |
| $\mathbb{F}_p$ | các số $0, \dots, p - 1$ với số học theo môđun một số nguyên tố $p$ | @sec:hash-families |
| $g_{a,b}$ | ánh xạ afin $g_{a,b}(x) = ax + b$ trong $\mathbb{F}_p$ | @sec:hash-families |
| $n_c$ | số các $y \in \mathbb{F}_p$ với $y \equiv c \pmod{m}$ | @sec:hash-families |
| $b_i$ | số khóa trong ô $i$ của tầng thứ nhất, với $b_i^2$ ngăn trong $T_i$ | @sec:hash-fks |
| $T_1$, $T_2$ | hai bảng của băm chim cu | @sec:hash-cuckoo-graph |
| $r$ | số ô của mỗi bảng băm chim cu | @sec:hash-cuckoo-graph |
| $q$ | tỉ số $q = n/r$ giữa số khóa và số ô của một bảng | @sec:hash-cuckoo-graph |
| $\varepsilon$ | phần dư trong $r \ge (1 + \varepsilon)n$, hoặc tỷ lệ dương tính giả của một bộ lọc | @sec:hash-cuckoo-graph |
| $L$ | cận $3\lceil 2\log_{1+\varepsilon} r \rceil + 3$ của số lần đặt trong một phép chèn | @sec:hash-cuckoo |
| $c_\varepsilon$ | hằng số $2 + 48(1 + \varepsilon)^5/\varepsilon^5$ của cận băm lại | @sec:hash-cuckoo |
| $k$ | số hàm của một bộ lọc Bloom | @sec:hash-bloom |
| $X$ | số bit của một bộ lọc Bloom vẫn là $0$ | @sec:hash-bloom |
| $p_0$ | tỷ phần kỳ vọng $(1 - \frac{1}{m})^{kn}$ của các bit không | @sec:hash-bloom |
| $\rho$ | xác suất để một truy vấn $y \notin S$ cố định nhận câu trả lời “có” | @sec:hash-bloom |
| $c$ | số $c = m/n$ bit cho mỗi khóa | @sec:hash-bloom-best |
| $k^*$ | số thực tốt nhất cho số hàm, $k^* = c\ln 2$ | @sec:hash-bloom-best |
| $B$ | số bit mà một bộ lọc viết ra | @sec:hash-bloom-best |
| $Q(w)$ | tập các khóa nhận câu trả lời “có” với xâu $w$ | @sec:hash-bloom-best |
| $M$ | cận $n + \varepsilon(u - n)$ của cỡ của $Q(w)$ | @sec:hash-bloom-best |

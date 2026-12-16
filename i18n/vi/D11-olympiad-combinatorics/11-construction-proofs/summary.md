---
title: Tóm tắt
source: content/D11-olympiad-combinatorics/11-construction-proofs/summary.md
source_hash: "74865d32"
translator: agent
reviewed_by: ""
---

- Một bài toán hỏi giá trị lớn nhất hay nhỏ nhất cần một cận và một ví dụ đạt được cận đó. Với $n$ quân xe hòa bình, hình vuông trống lớn nhất luôn tồn tại có cạnh $\lfloor \sqrt{n - 1} \rfloor$ (@prop:cons-rooks). Các khối cột cho cận, và việc đổi chỗ hai chữ số của số hàng trong cơ số $m$ cho ví dụ.
- Quy nạp dựng một đối tượng từ một đối tượng nhỏ hơn. Phép phản chiếu biến $G_d$ thành $G_{d+1}$, một danh sách mọi từ nhị phân trong đó hai từ kề nhau khác nhau ở một vị trí (@prop:cons-gray). Một chu trình Euler của đồ thị de Bruijn $D_k$ cho một dãy vòng có độ dài $2^k$ chứa mỗi từ có độ dài $k$ đúng một lần (@lem:cons-directed-euler, @thm:cons-de-bruijn).
- Một quy tắc tham lam lấy mảnh tốt nhất ở mỗi bước. Với các phân số đơn vị, nó luôn kết thúc với các mẫu số khác nhau (@prop:cons-egyptian), với các đồng xu nó có thể thất bại, và với đồ thị nó cho một tập độc lập có $n/(\Delta + 1)$ đỉnh (@ex:cons-independent).
- Một thuật toán là một chứng minh rằng đầu ra của nó tồn tại. Các vòng lặp thao tác trên ba và bốn hộp nhân đôi số đồng xu và dựng các tháp lũy thừa của 2, và điều này đạt tới $2010^{2010^{2010}}$ đồng xu trong IMO 2010 (@lem:cons-double, @lem:cons-tower, @prop:cons-boxes). Một chỗ chuyển giữa hai hộp ép các hộp của những lá bài xung quanh nó, và chỉ còn lại 12 cách đặt trong IMO 2000 (@lem:cons-change, @prop:cons-magician).
- Trong những bài toán khó nhất, ví dụ cho thấy chỗ nào cận phải chính xác. Một hình tròn đỏ cho mỗi nhóm hàng từ $2^t$ đến $2^{t+1} - 1$ khớp với cận $\lfloor \log_2 n \rfloor + 1$ thu được từ tổng các hàng trong IMO 2023 (@lem:cons-ninja-sum, @prop:cons-japanese). Trong IMO 2018, Amy dùng một nửa số vị trí, Ben đáp trả trong các chu trình bốn vị trí, và cả hai cho 100 (@prop:cons-stones).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G_d$ | mã Gray phản chiếu có độ dài $d$ | @sec:cons-induction |

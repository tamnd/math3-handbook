---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/03-order-dimension/summary.md
source_hash: "64fb2de2"
translator: agent
reviewed_by: ""
---

- Một bộ hiện thực của một tập sắp thứ tự hữu hạn $P$ là một họ các mở rộng tuyến tính có giao bằng thứ tự của $P$. Số chiều $\dim P$ là kích thước nhỏ nhất của một bộ hiện thực (@def:odm-dimension). Số chiều bằng $1$ khi và chỉ khi tập sắp thứ tự là một xích, và một tập sắp thứ tự con không bao giờ có số chiều lớn hơn.
- Số chiều $\dim P$ cũng là số $t$ nhỏ nhất sao cho $P$ nhúng được vào một tích của $t$ xích (@prop:odm-embedding).
- Ví dụ chuẩn $S_n$ có $2n$ phần tử, chiều cao $2$ và số chiều $n$ (@prop:odm-standard). Do đó $\dim B_n = n$ (@cor:odm-cube), và $\dim (P \times Q) \le \dim P + \dim Q$ (@prop:odm-product).
- Một tập các cặp không so sánh được đảo được bằng một mở rộng tuyến tính khi và chỉ khi nó không chứa chu trình xen kẽ nào (@lem:odm-alternating). Số chiều là số phần nhỏ nhất trong một cách chia các cặp tới hạn thành các phần không chứa chu trình xen kẽ (@prop:odm-coloring).
- Mỗi xích có thể được đẩy lên bằng một mở rộng tuyến tính (@lem:odm-chain-up). Kết hợp với định lý Dilworth, điều này cho $\dim P \le w(P)$ (@prop:odm-width).
- Bỏ đi một phần tử làm số chiều giảm nhiều nhất $1$ (@lem:odm-remove). Với một phản xích $A$, $\dim P \le \max(2, \lvert P \setminus A \rvert)$ (@lem:odm-antichain).
- Định lý Hiraguchi: một tập sắp thứ tự có $n \ge 4$ phần tử có số chiều nhiều nhất là $\lfloor n/2 \rfloor$, và $S_k$ cho thấy cận này là chính xác (@thm:odm-hiraguchi).
- Một tập sắp thứ tự có số chiều nhiều nhất là $2$ khi và chỉ khi nó có một thứ tự liên hợp, tức là khi và chỉ khi đồ thị bù của đồ thị so sánh của nó là một đồ thị so sánh (@thm:odm-two). Các tập sắp thứ tự này chính là các tập sắp thứ tự các điểm của các hoán vị.
- Một tập sắp thứ tự là một thứ tự khoảng khi và chỉ khi nó không có tập sắp thứ tự con nào đẳng cấu với $2 + 2$ (@thm:odm-fishburn). Thứ tự khoảng có thể có số chiều lớn (@exr:odm-interval-four).
- Các đồ thị phẳng là các đồ thị có tập sắp thứ tự liên thuộc với số chiều nhiều nhất là $3$, và phép thử $\dim P \le 3$ là NP-đầy đủ; chương này chỉ phát biểu cả hai kết quả, không chứng minh (@sec:odm-interval).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x \parallel y$ | $x$ và $y$ khác nhau và không so sánh được | @sec:odm-opening |
| $x <_L y$ | $x$ đứng trước $y$ trong mở rộng tuyến tính $L$ | @sec:odm-realizers |
| $\dim P$ | số chiều của tập sắp thứ tự $P$ | @sec:odm-realizers |
| $P \times Q$ | tích của hai tập sắp thứ tự, sắp thứ tự theo từng tọa độ | @sec:odm-realizers |
| $2 + 1$ | một xích có hai phần tử và thêm một phần tử đứng riêng | @sec:odm-realizers |
| $S_n$ | ví dụ chuẩn có $2n$ phần tử | @sec:odm-standard |
| $B_n$ | các tập con của $\{1, \dots, n\}$, sắp thứ tự theo quan hệ bao hàm | @sec:odm-standard |
| $C_m$ | xích có $m$ phần tử | @sec:odm-standard |
| $w(P)$ | độ rộng, kích thước lớn nhất của một phản xích | @sec:odm-width |
| $P - x$ | tập sắp thứ tự $P$ bỏ đi phần tử $x$ | @sec:odm-hiraguchi |
| $\lfloor t \rfloor$ | số nguyên lớn nhất không vượt quá $t$ | @sec:odm-hiraguchi |
| $D_z$, $U_z$ | các phần tử của phản xích nằm ngặt dưới hoặc ngặt trên $z$ | @sec:odm-hiraguchi |
| $r_i(x)$ | vị trí của $x$ trong danh sách $L_i$ | @sec:odm-two |
| $\pi$ | dãy các vị trí trong $L_2$, đọc theo thứ tự của $L_1$ | @sec:odm-two |
| $Q^*$ | thứ tự ngược của thứ tự $Q$ | @sec:odm-two |
| $G(P)$ | đồ thị so sánh của $P$ | @sec:odm-two |
| $[\ell(x), r(x)]$ | đoạn của $x$ trong một biểu diễn bằng đoạn | @sec:odm-interval |
| $2 + 2$ | hai xích, mỗi xích có hai phần tử, không có quan hệ nào giữa chúng | @sec:odm-interval |
| $D(x)$ | tập các phần tử nằm ngặt dưới $x$ | @sec:odm-interval |
| $P^*$ | tập sắp thứ tự đối ngẫu của $P$, với mọi quan hệ bị đảo ngược | @exr:odm-dual |
| $I_n$ | thứ tự khoảng của các đoạn nguyên $[i, j]$ với $1 \le i < j \le n$ | @exr:odm-interval-four |
| $x \vee y$ | cận trên nhỏ nhất của $x$ và $y$ trong một dàn | @exr:odm-planar-lattice |

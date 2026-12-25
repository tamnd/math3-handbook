---
title: "Đối đồng điều của nhóm và đối đồng điều Galois"
source: content/A10-homological-algebra/06-group-cohomology/index.md
source_hash: "d5d29412"
translator: agent
reviewed_by: ""
---

Có bốn nhóm cấp $8$ có một nhóm con chuẩn tắc cyclic cấp $4$ với nhóm thương cấp $2$: $C_8$, $C_4 \times C_2$, nhóm nhị diện $D_4$ và nhóm quaternion $Q_8$. @fig:grco-opening cho thấy chúng. Trong hai nhóm đầu, nhóm con nằm trong tâm, nên tác động của nhóm thương lên nó là tầm thường. Trong hai nhóm cuối, nhóm thương tác động bằng phép nghịch đảo. Vậy tác động chia danh sách thành hai cặp. Danh sách có đầy đủ không? Và điều gì tách hai nhóm của một cặp, khi chúng có cùng nhóm con, cùng nhóm thương và cùng tác động?

::: figure fig:grco-opening {fig=a10-grco-opening width=0.95}
Bốn nhóm trên một hạt nhân. Trong mỗi nhóm, vòng bên trái là nhóm con $\langle x \rangle$ cấp $4$, và vòng bên phải là lớp kề còn lại của nó. Mũi tên đi từ một phần tử $u$ của lớp kề đến bình phương $u^2$ của nó. Bình phương nằm trong nhóm con, và nó tách hai nhóm trong mỗi hàng.
:::

Câu trả lời là một phần tử của một nhóm cấp $2$. Nhóm đó là nhóm đối đồng điều thứ hai của nhóm thương với giá trị trong nhóm con. Đối đồng điều của một nhóm $G$ gồm các hàm tử dẫn xuất của $A \mapsto A^G$, hàm tử lấy các phần tử cố định. Nhóm thứ nhất của nó đếm các phần bù, và nhóm thứ hai của nó đếm các mở rộng. Ta tính nó cho các nhóm cyclic và các nhóm tự do, so sánh một nhóm với các nhóm con của nó, và nhân các lớp. Hai mục cuối áp dụng tất cả những điều này cho các nhóm Galois. Ở đó nhóm thứ nhất giải thích Định lý 90 của Hilbert, và nhóm thứ hai là nhóm Brauer của một trường.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa $H^n(G, A)$ và $H_n(G, A)$, và tính chúng bằng giải thức bar;
- tìm đối đồng điều của các nhóm cyclic và các nhóm tự do với mọi môđun;
- mô tả các phần bù bằng các đồng cấu chéo, và các mở rộng với hạt nhân abel bằng các hệ nhân tử;
- dùng ánh xạ hạn chế, ánh xạ đối hạn chế và bổ đề Shapiro, và chuyển sang các nhóm con Sylow;
- nhân các lớp đối đồng điều, và chuyển sang một giới hạn của các nhóm hữu hạn;
- chứng minh Định lý 90 của Hilbert ở dạng của Noether, và mô tả các đại số mà một mở rộng Galois phân rã.

## Kiến thức cần có

Bạn cần [[derived-functor|các hàm tử dẫn xuất]] và phép dịch chuyển số chiều từ Chương 4, và từ Chương 5 việc Ext và Tor có thể tính được bằng một giải thức của biến nào cũng được. Từ A3 ta dùng tích nửa trực tiếp và phần bù (@def:sdp-semidirect, @def:sdp-complement), nhóm tự do (@def:pres-free-group) và các định lý Sylow. Hai mục liên kết ở cuối nhắc lại các mở rộng Galois từ A5. @sec:grco-brauer cũng dùng các đại số đơn tâm của A6, Chương 13.

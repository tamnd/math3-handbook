---
title: "Nhóm Frobenius"
source: content/A15-finite-group-theory/06-frobenius-groups/index.md
source_hash: "31d3ad09"
translator: agent
reviewed_by: ""
---

Một nhóm gồm 72 hoán vị di chuyển chín điểm. Với hai cặp có thứ tự bất kỳ, mỗi cặp gồm hai điểm khác nhau, có đúng một phần tử của nhóm đưa cặp thứ nhất tới cặp thứ hai. Có hai nhóm như thế không đẳng cấu với nhau. @fig:frbg-opening cho thấy phần của mỗi nhóm giữ cố định điểm ở giữa. Trong một nhóm, phần này là cyclic. Trong nhóm kia, nó là nhóm quaternion.

::: figure fig:frbg-opening {fig=a15-frbg-opening width=0.95}
Chín điểm $s + ti$ của trường $\mathbb{F}_9$, và các hoán vị giữ cố định 0. Các điểm trên vòng là các lũy thừa của $1 + i$, theo chiều kim đồng hồ bắt đầu từ 1. Bên trái: ánh xạ $x \mapsto (1 + i)x$ có cấp 8, và các lũy thừa của nó là toàn bộ nhóm con ổn định. Bên phải: các ánh xạ $x \mapsto ix$ (mũi tên liền nét) và $x \mapsto (1 + i)x^3$ (mũi tên đứt nét) có cấp 4, và chúng cùng nhau sinh ra một nhóm quaternion.
:::

Trong cả hai nhóm, các phần tử không có điểm bất động cùng với phép đồng nhất tạo thành một nhóm con. Một định lý của Frobenius năm 1901 nói rằng điều này luôn xảy ra khi chỉ phép đồng nhất giữ cố định hai điểm. A8 đã chứng minh định lý này bằng các đặc trưng. Chương này nghiên cứu các nhóm có tính chất đó, tức là các nhóm Frobenius. Một nhóm như thế có một nhóm con chuẩn tắc $N$, gọi là hạt nhân, và một nhóm con $H$, gọi là phần bù. Mỗi phần tử khác 1 của $H$ tác động lên $N$ mà không có điểm bất động nào khác 1. Điều này cho biết gì về $H$ và về $N$?

Mục 6.1 nghiên cứu hai nhóm cấp 72, và Mục 6.2 đưa ra ba cách mô tả một nhóm Frobenius. Mục 6.3 tổng quát hóa định lý của Frobenius. Mục 6.4 nói về $H$, Mục 6.5 nói về một tự đẳng cấu không có điểm bất động, và Mục 6.6 chứng minh rằng $N$ lũy linh. Mục 6.7 biến các nhóm 2-bắc cầu chính xác thành các gần trường. Mục 6.8 dùng các đặc trưng, và Mục 6.9 có một chương trình tìm hạt nhân.

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận ra một nhóm Frobenius qua các nhóm con của nó, qua tác động của nó hoặc qua một tích nửa trực tiếp, và tìm hạt nhân cùng phần bù của nó;
- dùng định lý Frobenius-Wielandt để tìm một nhóm con chuẩn tắc;
- chỉ ra rằng một nhóm cho trước không phải là một phần bù Frobenius, hoặc không phải là một hạt nhân Frobenius;
- chứng minh các tính chất của một nhóm hữu hạn từ một tự đẳng cấu không có điểm bất động;
- dựng một gần trường không phải là một trường, và nhóm 2-bắc cầu chính xác ứng với nó;
- cảm sinh các hàm lớp từ chuẩn hóa tử của một nhóm con giao tầm thường, và từ đó tìm bậc của các đặc trưng.

## Kiến thức cần có

Từ A8, bạn cần các nhóm Frobenius và định lý về hạt nhân (@def:bpq-frobenius-group, @thm:bpq-frobenius-kernel, @exr:bpq-frobenius-count). Mục 6.3 và Mục 6.8 dùng các hệ thức trực giao (@thm:chor-orthogonality, @thm:ctab-column-orthogonality), các đặc trưng ảo (@prop:chor-virtual-irreducible), hạt nhân của các đặc trưng (@prop:ctab-kernel) và các đặc trưng cảm sinh (@def:indr-induced-character, @thm:indr-induced-character, @thm:indr-frobenius-reciprocity). Một ví dụ dùng bảng đặc trưng của $A_5$ (@thm:ctab-a5).

Từ A3, bạn cần định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer), tâm của một $p$-nhóm (@prop:act-p-group-center), các định lý Sylow (@thm:syl-second), các tích nửa trực tiếp (@def:sdp-semidirect), và các nhóm giải được và lũy linh (@thm:solv-closure, @thm:solv-finite-nilpotent). Một kết quả nhỏ hơn cũng cần đến là: mọi nhóm hữu hạn gồm các phần tử khả nghịch của một trường đều cyclic (@prop:fab-field-cyclic). Mục 6.9 dùng thuật toán Schreier-Sims (@alg:alt-schreier-sims).

Từ các chương trước của tập này, bạn cần các nhóm con ổn định của các điểm và các tác động bắc cầu bội (@lem:prim-transitive, @def:prim-multiply-transitive), và các nhóm con đặc trưng (@lem:prim-characteristic). Bạn cũng cần các $p$-nhóm có đúng một nhóm con cấp $p$ (@thm:pgrp-unique-subgroup) và nhóm con Thompson (@prop:pgrp-thompson). Mục 6.4 và Mục 6.6 dùng tác động nguyên tố cùng nhau (@thm:schz-coprime-action), các nhóm có mọi nhóm con Sylow đều cyclic (@thm:tnsf-metacyclic) và định lý $p$-phần bù chuẩn tắc của Thompson (@thm:fusn-thompson). Một ví dụ dùng phủ của $A_5$ (@prop:tnsf-a5-cover). Một số bài tập dùng các hoán tử (@lem:pgrp-commutator-rules, @lem:pgrp-hall-witt, @thm:pgrp-lower-central), nhóm $\mathrm{PGL}_2(q)$ (@prop:prim-pgl2, @lem:prim-one-point-more) và tính liên hợp của các phần bù (@thm:schz-conjugacy).

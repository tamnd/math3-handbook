---
title: "p-nhóm"
source: content/A15-finite-group-theory/02-p-groups/index.md
source_hash: "0a951643"
translator: agent
reviewed_by: ""
---

Có bao nhiêu nhóm cấp 16? Có mười bốn nhóm, và Mục 2.8 có một bảng liệt kê chúng. Với cấp 32 có 51 nhóm, với cấp 64 có 267 nhóm, và với cấp 128 có 2328 nhóm. Với cấp 512, con số là 10494213. @fig:pgrp-opening cho thấy số nhóm của mỗi cấp đến 1000. Các lũy thừa của 2 nổi bật hẳn lên, và các bội của chúng với một số nhỏ cũng vậy.

::: figure fig:pgrp-opening {fig=a15-pgrp-opening width=0.95}
Số nhóm cấp $n$ với $1 \le n \le 1000$, sai khác một phép đẳng cấu. Mỗi nấc đi lên trên trục đứng là gấp 10 lần. Các vạch đậm thuộc về các lũy thừa của 2, và cấp được ghi phía trên những vạch cao nhất trong số đó. Tất cả các cấp đến 1000 cộng lại có 11758814 nhóm, và 10494213 nhóm trong số đó có cấp 512.
:::

Một nhóm có cấp là lũy thừa của một số nguyên tố $p$ là một [[p-group|p-nhóm]]. Các [[sylow-subgroup|nhóm con Sylow]] của mọi nhóm hữu hạn đều là những nhóm như thế, nên phần còn lại của cuốn sách này cần hiểu rõ chúng. Nhưng không ai nhớ nổi mười triệu nhóm trong đầu, và với cấp 2048 thì ngay cả con số cũng chưa biết. Vậy ta còn nói được gì về tất cả các nhóm ấy, hay về những nhóm xuất hiện trong thực tế?

Chương này trả lời bằng cấu trúc thay cho một danh sách. Mục 2.1 có các con số và những sự kiện đầu tiên về mọi $p$-nhóm. Mục 2.2 tính toán với các hoán tử, thước đo cho biết một nhóm cách một nhóm abel bao xa. Mục 2.3 cho thấy một $p$-nhóm có một cái bóng, là một không gian vectơ trên $\mathbb{F}_p$, và từ đó ta đọc ra mọi tập sinh. Mục 2.4 tìm các nhóm con abel lớn. Mục 2.5 có câu trả lời đầy đủ cho một họ nhỏ: các nhóm có một nhóm con cyclic chỉ số $p$. Mục 2.6 mô tả các nhóm siêu đặc biệt (extraspecial) bằng một dạng trên một không gian vectơ. Mục 2.7 giải thích vì sao các con số tăng nhanh đến thế. Mục 2.8 đi tới đầu bên kia, nơi dãy tâm dưới dài nhất có thể. Mục 2.9 dựng các nhóm con Sylow của các nhóm đối xứng và cho thấy máy tính nhân trong một $p$-nhóm như thế nào.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính toán với các hoán tử, và dùng bổ đề ba nhóm con để chặn hoán tử của hai nhóm con;
- tìm nhóm con Frattini của một $p$-nhóm, đếm các nhóm con tối đại của nó, và quyết định một số phần tử có sinh ra nó hay không;
- nhận ra các nhóm nhị diện, nửa nhị diện và quaternion suy rộng từ các nhóm con cyclic, các phép đối hợp hoặc nhóm con hoán tử của chúng;
- biến một nhóm siêu đặc biệt thành một không gian symplectic, và dùng một phép đếm duy nhất để quyết định hai nhóm như thế có đẳng cấu hay không;
- giải thích vì sao có ít nhất $p^{(2/27)n^3 - 2n^2}$ nhóm cấp $p^n$;
- viết một nhóm con Sylow của $S_n$ thành một tích của các tích vòng hoa, và nhân trong một $p$-nhóm bằng phép gom (collection).

## Kiến thức cần có

Từ A3, bạn cần phương trình lớp và tâm của một $p$-nhóm (@prop:act-p-group-center), cùng các định lý Sylow với lập luận Frattini (@prop:syl-frattini). Bạn cũng cần các nhóm lũy linh với các dãy tâm của chúng (@def:solv-lower-central, @thm:solv-finite-nilpotent). Tiếp theo là tích nửa trực tiếp và tích vòng hoa (@def:sdp-semidirect, @def:sdp-wreath), nhóm tự do (@thm:pres-universal), và các nhóm cấp $p^3$ (@prop:cls-p-cubed). Từ A2, bạn cần các dạng thay phiên và dạng toàn phương (@thm:form-symplectic-basis, @def:form-quadratic-field). Từ Chương 1, bạn cần các nhóm con đặc trưng và các nhóm abel sơ cấp, cả hai đều ở @sec:prim-minimal-normal. Một số chứng minh dùng cấu trúc của các nhóm abel hữu hạn (@thm:fab-structure) và định lý von Dyck (@thm:pres-dyck). Một bài tập dùng bổ đề Schur (@thm:ssm-schur) và các hệ thức trực giao (@thm:chor-orthogonality).

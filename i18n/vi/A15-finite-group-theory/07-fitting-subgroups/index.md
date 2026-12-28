---
title: "Nhóm con Fitting và nhóm con Fitting suy rộng"
source: content/A15-finite-group-theory/07-fitting-subgroups/index.md
source_hash: "a263732a"
translator: agent
reviewed_by: ""
---

Lấy sáu phần tử của $S_4$, mỗi lớp kề của $V_4$ một phần tử. Chúng tác động lên $V_4$ bằng phép liên hợp theo sáu cách khác nhau. Lý do là chỉ các phần tử của $V_4$ giao hoán với cả $V_4$. Trong $S_5$, không nhóm con chuẩn tắc lũy linh nào làm được như thế, vì nhóm con chuẩn tắc lũy linh duy nhất là $1$. Ở đó nhóm đơn $A_5$ giữ vai trò này: chỉ $1$ giao hoán với cả $A_5$. @fig:gfit-opening so sánh hai nhóm. Có phải nhóm hữu hạn nào cũng có một nhóm con chuẩn tắc như thế không, và nó có dạng thế nào?

::: figure fig:gfit-opening {fig=a15-gfit-opening width=0.9}
Các chấm là các phần tử của $S_4$ ở bên trái và của $S_5$ ở bên phải. Mỗi khối là một lớp kề của $V_4$ hoặc của $A_5$, và khối tô màu chính là nhóm con chuẩn tắc này. Các chấm lớn là những phần tử giao hoán với toàn bộ nhóm con ấy.
:::

Chương này trả lời là có. Trong một nhóm giải được, nhóm con chuẩn tắc lũy linh lớn nhất $F(G)$ chứa tâm hóa tử của nó. Trong trường hợp tổng quát, ta phải thêm các thành phần của $G$, là các nhóm đơn hoặc các mở rộng tâm hoàn hảo của các nhóm đơn. Tích thu được là nhóm con Fitting suy rộng $F^*(G)$. Nó gần với một nhóm lũy linh hoặc một tích của các nhóm đơn, vậy mà vẫn chỉ có hữu hạn nhóm $G$ có một $F^*(G)$ cho trước. Điều này giải thích vì sao các nhóm đơn hữu hạn và các tự đẳng cấu của chúng quan trọng đến thế đối với mọi nhóm hữu hạn.

Mục 7.1 xét hai nhóm mà ở đó một nhóm con lũy linh là không đủ. Mục 7.2 định nghĩa $F(G)$ và nghiên cứu các nhóm giải được. Mục 7.3 nói về các nhóm con á chuẩn tắc và có định lý Baer. Tiếp theo là các thành phần trong Mục 7.4, và Mục 7.5 chứng minh định lý chính về $F^*(G)$. Mục 7.6 cố định một số nguyên tố $p$ và chứng minh bổ đề Hall-Higman. Trong Mục 7.7, ta nghiên cứu các nhóm nằm giữa một nhóm đơn và nhóm tự đẳng cấu của nó, với $S_6$ là ví dụ chính. Mục 7.8 chia một nhóm hữu hạn thành bốn lớp, và Mục 7.9 có các chương trình.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính $F(G)$ từ các $p$-lõi của $G$, và tìm dãy Fitting của một nhóm giải được;
- quyết định một phần tử có nằm trong $F(G)$ hay không bằng cách mỗi lần chỉ xét hai phần tử sinh;
- tìm các thành phần của một nhóm, và các nhóm $E(G)$ và $F^*(G)$;
- dùng bổ đề Hall-Higman trong một nhóm $p$-giải được;
- chứng minh rằng $S_6$ có một tự đẳng cấu không phải là tự đẳng cấu trong, và giải thích vì sao không có $S_n$ nào khác có một tự đẳng cấu như thế;
- mô tả một nhóm hữu hạn bằng căn giải được của nó, các nhóm đơn nằm trên căn này và các hoán vị của những nhóm đơn này.

## Kiến thức cần có

Từ A3, bạn cần các định lý Sylow (@thm:syl-second), lập luận Frattini (@prop:syl-frattini), các nhóm lũy linh và giải được (@thm:solv-finite-nilpotent, @prop:solv-normalizers-grow, @thm:solv-closure), và các tích trực tiếp trong (@lem:sdp-commute, @thm:sdp-internal-direct). Về các nhóm đối xứng, bạn cần các nhóm con chuẩn tắc (@cor:alt-normal-sn), cỡ của các lớp (@prop:alt-class-size, @prop:alt-class-split) và sự kiện rằng các chuyển vị sinh ra $S_n$ (@prop:alt-transpositions-generate). Mục 7.7 dùng các tích vòng hoa (@def:sdp-wreath, @eq:sdp-shuffle). Một lời giải dùng các tự đẳng cấu của một nhóm cyclic (@prop:hom-aut-cyclic). Mục 7.8 dùng kết quả rằng không có nhóm nào có cấp là hợp số nhỏ hơn 60 là đơn (@prop:syl-not-simple).

Từ Chương 1, bạn cần các nhóm con đặc trưng (@lem:prim-characteristic), các nhóm con chuẩn tắc tối tiểu và đế (@thm:prim-minimal-normal, @def:prim-socle). Từ Chương 2, bạn cần bổ đề ba nhóm con (@lem:pgrp-three-subgroups) và nhóm con Frattini (@thm:pgrp-frattini-nilpotent). Mục 7.2 dùng dãy chính (@def:schz-chief). Mục 7.6 dùng định lý Schur-Zassenhaus cho một nhóm con chuẩn tắc abel (@thm:schz-abelian) và tác động nguyên tố cùng nhau (@thm:schz-coprime-action, @cor:schz-trivial-series). Các nhóm hoàn hảo và nhóm $\mathrm{SL}_2(5)$ được lấy từ Mục 4.8 (@def:tnsf-perfect, @prop:tnsf-a5-cover).

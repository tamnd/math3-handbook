---
title: "Fusion và định lý fusion Alperin"
source: content/A15-finite-group-theory/05-fusion/index.md
source_hash: "6c05607f"
translator: agent
reviewed_by: ""
---

Các phép đối xứng của một hình vuông tạo thành nhóm $D_4$ cấp 8. Năm phần tử của nó có cấp 2: phép quay nửa vòng và bốn phép phản xạ. Trong $D_4$, chúng tạo thành ba lớp liên hợp. Bây giờ ta làm cho nhóm lớn hơn, nhưng không làm tăng lũy thừa của 2 trong cấp của nó. Trong $S_4$, phép quay nửa vòng trở thành liên hợp với hai trong số các phép phản xạ, còn trong $\mathrm{GL}_3(2)$ thì cả năm phần tử liên hợp với nhau. @fig:fusn-opening cho thấy các kiểu này. Có thể có bao nhiêu kiểu, và phần nào của nhóm lớn tạo ra chúng?

::: figure fig:fusn-opening {fig=a15-fusn-opening width=1.0}
Nhóm $D_4$ là một 2-nhóm con Sylow của năm nhóm. Mỗi hình cho thấy tám phần tử của $D_4$, với $r$ có cấp 4 và một phép phản xạ $s$. Các số bằng nhau trong các hình tròn có nghĩa là hai phần tử liên hợp trong nhóm lớn hơn.
:::

Trong Chương 4, ta đã thấy vì sao điều này quan trọng. Định lý Burnside cho một $p$-phần bù chuẩn tắc khi không có hai phần tử khác nhau nào của một nhóm con Sylow abel $P$ liên hợp trong $G$. Nếu $P$ không abel, phép chuyển vẫn cần biết những phần tử nào của $P$ liên hợp trong $G$. Quan hệ này được gọi là fusion.

Kết quả chính của chương nói rằng fusion có tính địa phương. Nếu một phần tử của $G$ biến một nhóm con của $P$ vào trong $P$, thì ánh xạ này là một tích của các ánh xạ đơn giản hơn. Mỗi nhân tử đến từ chuẩn hóa tử của một nhóm con của $P$. Vậy một danh sách hữu hạn các chuẩn hóa tử chứa toàn bộ fusion. Với $D_4$, chỉ có hai nhóm con cấp 4 là quan trọng, và có ba kiểu.

Mục 5.1 so sánh năm nhóm. Mục 5.2 định nghĩa fusion và trình bày hai trường hợp trong đó chỉ một chuẩn hóa tử kiểm soát nó. Mục 5.3 tính $P \cap G'$ từ fusion. Mục 5.4 có định lý Alperin, và Mục 5.5 cho biết cần những chuẩn hóa tử nào. Mục 5.6 chứng minh định lý Frobenius về các $p$-phần bù chuẩn tắc. Mục 5.7 chứng minh định lý Thompson, định lý này chỉ cần hai nhóm con khi $p$ lẻ. Mục 5.8 xem fusion như một phạm trù mà không có nhóm bao quanh nó. Mục 5.9 bàn về các chương trình.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm các lớp fusion của một nhóm con Sylow trong một nhóm nhỏ, và nói những nhóm con nào gây ra chúng;
- tính nhóm con tiêu điểm $P \cap G'$ và $p$-thương abel lớn nhất;
- viết một phép liên hợp thành tích của các ánh xạ đến từ chuẩn hóa tử của các nhóm con của $P$;
- tìm các nhóm con cốt yếu của một nhóm;
- dùng các định lý của Frobenius và Thompson để quyết định một nhóm có một $p$-phần bù chuẩn tắc hay không;
- giải thích một hệ fusion bão hòa là gì.

## Kiến thức cần có

Từ A3, bạn cần các định lý Sylow (@thm:syl-second), lập luận Frattini (@prop:syl-frattini), các điểm bất động của một $p$-nhóm (@prop:act-fixed-points-mod-p) và sự lớn lên của các chuẩn hóa tử (@prop:solv-normalizers-grow). Một bước trong Mục 5.7 dùng sự kiện rằng một nhóm con hữu hạn của $F^\times$ là cyclic với mọi trường $F$ (@prop:fab-field-cyclic), và một bước khác dùng định lý Maschke từ A8 (@thm:msk-maschke). Cũng mục ấy dùng một trường chứa một nghiệm của một đa thức cho trước từ A4 (@cor:rquo-root-exists) và các vectơ riêng chung từ A2 (@thm:inv-simultaneous-diagonal). Một số lời giải dùng các tự đẳng cấu của một nhóm cyclic (@prop:hom-aut-cyclic), cấp của $\mathrm{GL}_n(\mathbb{F}_p)$ (@prop:syl-gl-order) và cấu trúc của các nhóm lũy linh (@thm:solv-finite-nilpotent).

Từ Chương 1, bạn cần sự kiện rằng một nhóm con đặc trưng của một nhóm con chuẩn tắc là chuẩn tắc (@lem:prim-characteristic). Từ Chương 2 là các sự kiện cơ bản về $p$-nhóm (@lem:pgrp-basic), các 2-nhóm có một nhóm con cyclic chỉ số 2 (@prop:pgrp-two-groups) và nhóm con Thompson $J(P)$ (@def:pgrp-thompson-subgroup, @prop:pgrp-thompson). Từ Chương 3, bạn cần quy tắc Dedekind (@lem:schz-dedekind), định lý Schur-Zassenhaus (@thm:schz-existence) cùng trường hợp nhóm con chuẩn tắc abel của nó (@thm:schz-abelian, @cor:schz-abelian-split), và tác động nguyên tố cùng nhau (@thm:schz-coprime-action). Từ Chương 4, bạn cần phép chuyển và cách tính nó (@def:tnsf-transfer, @lem:tnsf-evaluation), định lý Burnside và bổ đề của nó (@thm:tnsf-burnside, @lem:tnsf-burnside-fusion), phép chuyển đến một nhóm con Sylow abel (@thm:tnsf-abelian-sylow) và nhóm con $O^p(G)$ (@exr:tnsf-kernel). Mục 5.8 dùng @cor:tnsf-smallest-prime trong một ví dụ.

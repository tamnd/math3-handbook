---
title: "Phép chuyển và định lý Burnside về p-phần bù chuẩn tắc"
source: content/A15-finite-group-theory/04-transfer/index.md
source_hash: "0fb0dbdf"
translator: agent
reviewed_by: ""
---

Trong các số từ 2 đến 1000, có 831 số không phải là số nguyên tố. Chỉ năm số trong đó là cấp của các nhóm đơn: 60, 168, 360, 504 và 660. Làm sao biết được điều này mà không có danh sách tất cả các nhóm? Các định lý Sylow loại bỏ phần lớn các số, nhưng một vài số vẫn trụ lại. Một ví dụ là cấp 90. Nếu chỉ dựa vào các định lý Sylow, một nhóm cấp này có thể có sáu 5-nhóm con Sylow, mười 3-nhóm con Sylow và bốn mươi lăm 2-nhóm con Sylow. Tuy vậy nó không bao giờ là nhóm đơn, và @fig:tnsf-opening cho thấy vì sao.

::: figure fig:tnsf-opening {fig=a15-tnsf-opening width=0.95}
Một phần tử $x$ cấp 2 tác động lên nhóm của nó theo $g \mapsto xg$, và nó đổi chỗ các phần tử theo từng cặp. Trong một nhóm cấp 90 có 45 cặp, và dấu của hoán vị này là $-1$. Trong một nhóm cấp 60 có 30 cặp, và dấu là $+1$.
:::

Một nhóm cấp 90 có một đồng cấu lên một nhóm cấp 2. Ta tìm được nó vì ta tính được dấu của một hoán vị. Với một số nguyên tố $p > 2$, không có dấu nào như thế. Cái gì thay cho nó?

Câu trả lời là phép chuyển, một đồng cấu từ một nhóm $G$ đến nhóm abel $H/H'$, ứng với mỗi nhóm con $H$ có chỉ số hữu hạn. Nó tồn tại trong mọi nhóm, nhưng nó có thể tầm thường. Câu hỏi của chương là khi nào nó không tầm thường. Nếu $H$ là một $p$-nhóm con Sylow, thì một phép chuyển không tầm thường cho một nhóm con chuẩn tắc chỉ số $p$, và $G$ không phải là nhóm đơn trừ khi $|G| = p$.

Mục 4.1 giải thích trường hợp cấp 90. Mục 4.2 định nghĩa phép chuyển và chỉ ra cách tính nó. Trong Mục 4.3, nhóm con nằm trong tâm, và phép chuyển là một ánh xạ lũy thừa. Mục 4.4 trình bày định lý Burnside, là kết quả chính: nếu một $p$-nhóm con Sylow nằm trong tâm của chuẩn hóa tử của nó, thì các phần tử có cấp nguyên tố cùng nhau với $p$ tạo thành một nhóm con chuẩn tắc. Mục 4.5 mô tả tất cả các nhóm có mọi nhóm con Sylow đều cyclic. Mục 4.6 tính trọn vẹn phép chuyển đến một nhóm con Sylow abel. Mục 4.7 đi qua các cấp dưới 1000. Trong Mục 4.8, phép chuyển giới hạn các mở rộng tâm của một nhóm. Mục 4.9 nói về các chương trình.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính phép chuyển của một phần tử từ các chu trình của nó trên các lớp kề của một nhóm con;
- từ chuẩn hóa tử của một $p$-nhóm con Sylow, chứng minh một nhóm có một $p$-phần bù chuẩn tắc;
- mô tả các nhóm có mọi nhóm con Sylow đều cyclic, và đếm các nhóm có cấp không có ước chính phương;
- với nhiều số cho trước, xác định rằng không có nhóm đơn nào có cấp này;
- giải thích nhân tử Schur của một nhóm hoàn hảo là gì, và tìm nhân tử Schur của $A_5$.

## Kiến thức cần có

Từ A3, bạn cần tác động lên các lớp kề (@prop:act-coset-action), dấu của một hoán vị (@prop:alt-sign-hom), nhóm con hoán tử (@prop:hom-abelianization) và các định lý Sylow (@thm:syl-second, @thm:syl-third). Bạn cũng cần các tự đẳng cấu của một nhóm cyclic (@prop:hom-aut-cyclic), các tích nửa trực tiếp (@def:sdp-semidirect, @prop:sdp-isomorphic-twists) và các nhóm giải được (@thm:solv-closure). Những sự kiện nhỏ hơn từ A3 là định lý Cauchy (@thm:act-cauchy), các nhóm cấp $p^2$ (@cor:act-order-p-squared) và cấu trúc của các nhóm lũy linh (@thm:solv-finite-nilpotent). Mục 4.7 dùng các phép thử đầu tiên cho nhóm đơn (@prop:syl-not-simple), còn Mục 4.7 và Mục 4.8 dùng các nhóm con chuẩn tắc của $S_n$ (@cor:alt-normal-sn). Mục 4.9 dùng thuật toán Schreier-Sims (@alg:alt-schreier-sims). Một vài lời giải dùng @cor:solv-pq và @prop:solv-normalizers-grow. Mục 4.8 dùng các nhóm tự do (@thm:pres-universal), và Mục 4.3 dùng các nhóm con chỉ số hữu hạn của chúng (@prop:pres-schreier-index). Cấp của $\mathrm{GL}_n(\mathbb{F}_q)$ (@prop:syl-gl-order) được dùng trong Mục 4.4 và Mục 4.8, và tính đơn của $A_n$ được dùng trong Mục 4.7 và Mục 4.8 (@thm:alt-an-simple). Từ A8, cái sàng lấy định lý Burnside về hai số nguyên tố (@thm:bpq-burnside). Từ Chương 1, bạn cần các tác động chính quy (@def:prim-regular). Mục 4.5 và bổ đề Gauss cần sự kiện rằng các phần tử khả nghịch modulo một số nguyên tố tạo thành một nhóm cyclic (@prop:fab-field-cyclic). Mục 4.5 cũng dùng các nhóm con của một nhóm cyclic (@thm:cos-cyclic-subgroups) và các phần tử khả nghịch modulo một tích (@cor:sdp-units-crt). Hai nhận xét nhắc đến @thm:schz-abelian của Chương 3 và đến đồng điều của nhóm trong A10 (@eq:grss-hopf). Không có chứng minh nào dùng chúng.

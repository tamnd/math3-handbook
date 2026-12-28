---
title: "Định lý Schur-Zassenhaus và các nhóm con Hall"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/index.md
source_hash: "5391d077"
translator: agent
reviewed_by: ""
---

Một nhóm cấp 1001 có một nhóm con cấp 77, và một nhóm cấp 12 có một nhóm con chuẩn tắc cấp 4 thì có một nhóm con cấp 3. Với phát biểu thứ hai, định lý Cauchy là đủ. Với phát biểu thứ nhất, chính con số 1001 quyết định, như ta sẽ thấy. Nhưng với nhóm $A_5$ cấp 60, số 15 không là cấp của một nhóm con nào, mặc dù 15 và $60/15 = 4$ không có ước nguyên tố chung. @fig:schz-opening so sánh $A_5$ với một nhóm khác cấp 60.

::: figure fig:schz-opening {fig=a15-schz-opening width=0.95}
Mười hai ước của 60. Mỗi đường đi lên từ một ước đến tích của nó với một số nguyên tố. Khung đậm đánh dấu các ước $d$ nguyên tố cùng nhau với $60/d$. Các ô được tô màu là cấp của các nhóm con, bên trái là của $A_5$ và bên phải là của $S_3 \times D_5$. Ở bên trái, hai khung đậm để trống.
:::

Khi nào một nhóm có một nhóm con cấp $d$, nếu $d$ nguyên tố cùng nhau với $|G|/d$?

Có hai tình huống cho câu trả lời tốt. Trong tình huống thứ nhất, nhóm có một nhóm con chuẩn tắc cấp $|G|/d$. Khi đó một nhóm con cấp $d$ là một [[semidirect-product|phần bù]] của nó, và phần bù ấy luôn tồn tại. Trong tình huống thứ hai, nhóm là giải được. Khi đó có một nhóm con cho mỗi $d$ như thế, và tất cả các nhóm con cùng cấp $d$ liên hợp với nhau. Và chỉ các nhóm giải được mới có tính chất này.

Chương này chứng minh các phát biểu ấy theo đúng thứ tự đó. Mục 3.1 so sánh hai nhóm cấp 60. Mục 3.2 tìm phần bù của các nhóm con chuẩn tắc abel bằng cách lấy trung bình trên các lớp kề, và Mục 3.3 mở rộng kết quả này cho mọi nhóm con chuẩn tắc. Mục 3.4 nghiên cứu các tự đẳng cấu có cấp nguyên tố cùng nhau với $|G|$. Đây là công cụ của chương mà phần còn lại của cuốn sách dùng nhiều nhất. Mục 3.5 và Mục 3.6 trình bày định lý của P. Hall và định lý đảo của nó. Mục 3.7 xét các nhóm con Sylow khớp với nhau, và xét một lớp các nhóm con lũy linh trong mỗi nhóm giải được. Mục 3.8 mô tả các nhóm mà mọi nhóm con tối đại đều có chỉ số nguyên tố. Mục 3.9 tìm các phần bù và các nhóm con Hall bằng đại số tuyến tính.

## Mục tiêu

Học xong chương này, bạn có thể:

- sửa một tập các phần tử đại diện bằng cách lấy trung bình, và dùng một nhóm con Sylow để quyết định một $p$-nhóm con chuẩn tắc abel có phần bù hay không;
- chứng minh định lý Schur-Zassenhaus, và nói rõ phần nào cần một nhóm giải được;
- tách một nhóm thành các điểm bất động và các hoán tử dưới một tác động nguyên tố cùng nhau, và tìm các nhóm con Sylow bất biến;
- tìm các nhóm con Hall của một nhóm giải được, và dùng những nhóm con Hall bị thiếu để chứng minh một nhóm không giải được;
- nhận ra một nhóm siêu giải được từ các nhân tử chính của nó hoặc từ các nhóm con tối đại của nó;
- tính các phần bù từ các phương trình tuyến tính, và tính một nhóm con Hall dọc theo một dãy chính.

## Kiến thức cần có

Từ A3, bạn cần tác động nhóm (@prop:act-coset-action, @thm:act-orbit-stabilizer), các định lý Sylow với lập luận Frattini (@thm:syl-second, @prop:syl-frattini) và tích nửa trực tiếp với các phần bù (@def:sdp-complement). Bạn cũng cần các nhóm giải được và các nhóm lũy linh (@def:solv-solvable, @thm:solv-closure, @thm:solv-finite-nilpotent). Từ A8, định lý đảo của định lý Hall dùng định lý Burnside về hai số nguyên tố (@thm:bpq-burnside), và Mục 3.8 dùng định lý Maschke (@thm:msk-maschke). Từ Chương 1, bạn cần các nhóm con chuẩn tắc tối tiểu và các nhóm con đặc trưng, cả hai đều ở @sec:prim-minimal-normal. Từ Chương 2, bạn cần các quy tắc tính với hoán tử (@lem:pgrp-commutator-rules) và nhóm con Frattini của một $p$-nhóm cùng với @thm:pgrp-coprime-automorphism. Mục 3.9 dùng các phép trình bày nhóm (@thm:pres-dyck).

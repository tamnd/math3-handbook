---
title: "Định lý O'Nan-Scott"
source: content/A15-finite-group-theory/10-onan-scott/index.md
source_hash: "8100097d"
translator: agent
reviewed_by: ""
---

Hãy lấy một bàn cờ vuông có 25 ô. Nhóm thứ nhất hoán vị năm hàng, hoán vị năm cột, và có thể đổi chỗ các hàng với các cột. Nhóm thứ hai nhìn chính các ô ấy như mặt phẳng trên trường $\mathbb{F}_5$ và di chuyển chúng bằng các ánh xạ afin. @fig:onan-opening cho thấy một phần tử của mỗi nhóm. Cả hai nhóm đều nguyên thủy, nên không nhóm nào trong hai nhóm giữ nguyên một cách chia các ô thành những phần nhỏ hơn. Thế nhưng chúng có ít điểm chung. Có thêm loại nhóm nguyên thủy nào khác không, và có bao nhiêu loại?

::: figure fig:onan-opening {fig=a15-onan-opening width=0.95}
Hai cách di chuyển 25 ô. Bên trái: một hoán vị của các hàng di chuyển mỗi ô trong phạm vi cột của nó. Ba mũi tên đậm cho thấy một chu trình của ba hàng ở cột thứ nhất, và mọi cột khác di chuyển theo cùng cách đó. Bên phải: ánh xạ afin $(x, y) \mapsto (x + y, y)$ của mặt phẳng trên $\mathbb{F}_5$. Nó giữ cố định hàng dưới cùng, và nó dịch hàng $y$ sang phải $y$ ô. Các mũi tên cho thấy điều này với cột ở giữa. Một mũi tên đi ra khỏi bàn cờ thì đi vào lại từ bên trái.
:::

Định lý O'Nan-Scott nói rằng có năm loại. Nó xét đế $N$ của nhóm. Theo Chương 1, đế là một tích $T_1 \times \dots \times T_k$ của các nhóm đơn đẳng cấu với nhau. Loại của nhóm phụ thuộc vào việc nhóm con ổn định của một điểm giao với tích này như thế nào. Định lý biến các câu hỏi về mọi nhóm nguyên thủy thành các câu hỏi về nhóm đơn và về nhóm tuyến tính.

Mục 10.1 so sánh hai nhóm trên bàn cờ. Mục 10.2 giải thích vì sao đế quyết định một nhóm có nguyên thủy hay không. Mục 10.3 mô tả các nhóm con của một tích mà phép chiếu của chúng lên mỗi nhân tử là toàn ánh. Sau đó, mỗi loại nhóm nguyên thủy có một mục. Mục 10.4 có các nhóm afin và các nhóm hầu đơn, và Mục 10.5 có các nhóm kiểu đường chéo. Mục 10.6 bàn về tác động tích, và Mục 10.7 bàn về các tích vòng hoa xoắn. Mục 10.8 chứng minh rằng không có loại nào khác. Mục 10.9 dùng định lý để mô tả các nhóm con tối đại của $A_n$ và $S_n$, và nó có một chương trình tìm kiểu của một nhóm.

## Mục tiêu

Học xong chương này, bạn có thể:

- dựa vào đế và nhóm con ổn định của một điểm để quyết định một nhóm bắc cầu có nguyên thủy hay không;
- mô tả mỗi nhóm con của $T^k$ mà phép chiếu của nó lên mọi nhân tử là toàn ánh, với một nhóm đơn không abel $T$;
- dựng các nhóm nguyên thủy kiểu afin, kiểu hầu đơn, kiểu đường chéo, kiểu tích và kiểu tích vòng hoa xoắn, và tính bậc của chúng;
- chứng minh định lý O'Nan-Scott, và nói phần nào của nó cần giả thuyết Schreier;
- tìm kiểu của một nhóm nguyên thủy được cho bằng các hoán vị;
- liệt kê các nhóm con tối đại của $A_n$ và $S_n$, không kể các nhóm hầu đơn.

## Kiến thức cần có

Từ Chương 1, bạn cần khối và nhóm nguyên thủy (@lem:prim-transitive, @prop:prim-cosets, @thm:prim-blocks, @cor:prim-maximal, @thm:prim-normal-transitive, @pit:prim-quasiprimitive, @cor:prim-regular-primitive), tâm hóa tử của một nhóm bắc cầu (@thm:prim-centralizer) và nhóm toàn hình (@thm:prim-holomorph). Bạn cũng cần các nhóm con chuẩn tắc tối tiểu và đế (@thm:prim-minimal-normal, @def:prim-socle, @thm:prim-two-minimal, @ex:prim-two-minimal, @thm:prim-affine). Mục 10.6 và Mục 10.9 dùng các tích vòng hoa không nguyên thủy và việc tìm các khối nhỏ nhất (@thm:prim-imprimitive, @thm:prim-minimal-block). Từ Chương 7 có các nhóm hầu đơn (@def:gfit-almost-simple, @eq:gfit-inner-conjugate), các tự đẳng cấu của $T^k$ (@thm:gfit-power) và giả thuyết Schreier, được phát biểu ở Mục 7.7. Mục 10.7 dùng một sự kiện về tác động nguyên tố cùng nhau (@thm:schz-coprime-action). Các bài tập dùng đồ thị quỹ đạo (@thm:prim-higman), nhóm $\mathrm{PGL}_2(7)$ (@prop:prim-pgl2) và hai kết quả của Chương 4 về các nhóm có cấp nhỏ hoặc có cấp không có ước chính phương (@thm:tnsf-metacyclic, @thm:tnsf-below-168). Chúng cũng dùng các tự đẳng cấu của $A_5$ và $A_6$ (@thm:gfit-aut-symmetric, @exr:gfit-aut-a5, @ex:gfit-a6).

Từ A3, bạn cần các tác động lên các lớp kề (@prop:act-coset-action), định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism) và một phép đếm điểm bất động modulo $p$ (@prop:act-fixed-points-mod-p). Bạn cũng cần tích trực tiếp và tích nửa trực tiếp (@lem:sdp-commute, @thm:sdp-internal-semidirect) cùng các tích vòng hoa (@def:sdp-wreath, @eq:sdp-shuffle). Về $A_n$ và $S_n$, bạn cần biết rằng $A_n$ là đơn với $n \ge 5$ (@thm:alt-an-simple), các lớp của $A_n$ (@prop:alt-class-split) và các nhóm con chuẩn tắc của $S_n$ (@cor:alt-normal-sn). Cuối cùng là các nhóm giải được (@thm:solv-closure, @lem:solv-simple, @thm:solv-sn) và sự kiện rằng không có nhóm đơn nào có cấp là một hợp số nhỏ hơn 60 (@prop:syl-not-simple). Từ A8, bạn cần hạng của một tác động hoán vị (@def:indr-rank).

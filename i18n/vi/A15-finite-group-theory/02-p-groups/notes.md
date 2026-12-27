---
title: "Ghi chú"
source: content/A15-finite-group-theory/02-p-groups/notes.md
source_hash: "97f6a846"
translator: agent
reviewed_by: ""
---

## Lịch sử

Sylow chứng minh năm 1872 rằng một nhóm cấp $p^n$ có tâm khác 1 [@sylow1872]. Frattini định nghĩa nhóm con mang tên ông năm 1885 và chứng minh rằng nó lũy linh [@frattini1885]. Cuốn sách năm 1911 của Burnside có một chương về các nhóm có cấp là lũy thừa của một số nguyên tố, cùng với các nhóm có một nhóm con cyclic chỉ số $p$ [@burnside1911]. Lý thuyết có hệ thống bắt đầu với bài báo năm 1934 của P. Hall, trong đó có công thức gom và các $p$-nhóm chính quy [@hall1934]. Gaschütz nghiên cứu nhóm con Frattini của các nhóm hữu hạn bất kỳ năm 1953 [@gaschutz1953].

Định lý về các 2-nhóm với $|P : P'| = 4$ thường được ghi công cho Taussky, trong một bài báo năm 1937 về các trường lớp [@taussky1937]. Kaloujnine mô tả các nhóm con Sylow của các nhóm đối xứng bậc $p^k$ năm 1948, với một phép tính viết các phần tử của chúng thành các bảng đa thức [@kaloujnine1948]. Baer tìm ra sự tương ứng của @exr:pgrp-baer năm 1938 [@baer1938]. Thompson đưa ra nhóm con $J(P)$ trong một bài báo ngắn năm 1964 [@thompson1964]. Trong chứng minh rằng các nhóm cấp lẻ là giải được, các $p$-nhóm và các tự đẳng cấu của chúng chiếm một phần lớn số trang [@feitthompson1963].

Cận dưới của Higman có từ năm 1960, và cận của Sims có từ năm 1965 [@higman1960; @sims1965]. Năm 2002, Besche, Eick và O'Brien mô tả việc dựng các nhóm có cấp nhiều nhất là 2000 [@besche2002]. Hai mươi năm sau, Burrell sửa lại con số cho cấp 1024 [@burrell2022]. Các giả thuyết về đối lớp của Leedham-Green và Newman có từ năm 1980, và các chứng minh của phát biểu trong @sec:pgrp-maximal-class xuất hiện năm 1994 [@leedhamgreennewman1980; @leedhamgreen1994; @shalev1994].

## Đi tiếp từ đây

Chương 3 nghiên cứu các tự đẳng cấu có cấp nguyên tố cùng nhau với cấp của nhóm, và @thm:pgrp-coprime-automorphism là điểm xuất phát của chương ấy cho các $p$-nhóm. Chương 5 dùng nhóm con Thompson để quyết định khi nào một nhóm có một $p$-phần bù chuẩn tắc. Trong Chương 6, @thm:pgrp-unique-subgroup cho các nhóm con Sylow của một phần bù Frobenius. Chương 7 dùng các hoán tử để dựng nhóm con Fitting của một nhóm hữu hạn bất kỳ. A10 giải thích việc dán các tầng bằng nhóm $H^2$.

## Sách khác

[@huppert1967, Chapter III] là một bản trình bày dài và chi tiết về các nhóm lũy linh và các $p$-nhóm. [@kurzweil2004, Chapter 5] và [@aschbacher2000, Chapter 8] ngắn hơn và hướng tới việc nghiên cứu các nhóm đơn. [@isaacs2008, Chapter 4] trình bày các hoán tử rất cẩn thận. [@leedhamgreen2002] là một cuốn sách về đối lớp và lớp cực đại. Về thuật toán, xem [@holt2005].

Mathlib có $p$-nhóm dưới tên `IsPGroup`, nhóm con Frattini dưới tên `frattini` với các định lý `frattini_nongenerating` và `frattini_nilpotent`, các nhóm nhị diện dưới tên `DihedralGroup` và các nhóm quaternion suy rộng dưới tên `QuaternionGroup` [@mathlib2026]. Phần 1 của @thm:pgrp-sylow-symmetric là `Sylow.mulEquivIteratedWreathProduct`. Các nhóm siêu đặc biệt, nhóm con Thompson và @thm:pgrp-cyclic-maximal không có ở đó.

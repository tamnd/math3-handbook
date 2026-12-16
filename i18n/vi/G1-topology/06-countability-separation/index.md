---
title: Các tiên đề đếm được và tiên đề tách
source: content/G1-topology/06-countability-separation/index.md
source_hash: "d354ba50"
translator: agent
reviewed_by: ""
---

Một không gian mêtric có hai kiểu tính chất tốt mà một không gian tôpô có thể mất. Mỗi điểm có đếm được hình cầu bán kính $1/n$ quanh nó, và hai tập đóng rời nhau nằm trong hai tập mở rời nhau. @fig:sax-opening vẽ ba bậc của kiểu thứ hai: hai điểm, một điểm và một tập đóng, và hai tập đóng, mỗi cặp nằm trong hai tập mở rời nhau.

::: figure fig:sax-opening {fig=g1-sax-opening width=0.95}
Ba tính chất tách. Trái: hai điểm $x$ và $y$ nằm trong hai tập mở rời nhau, như trong một không gian Hausdorff. Giữa: một điểm $x$ và một tập đóng $F$ nằm trong hai tập mở rời nhau, như trong một không gian chính quy. Phải: hai tập đóng rời nhau $F$ và $G$ nằm trong hai tập mở rời nhau, như trong một không gian chuẩn tắc.
:::

Chương này đặt tên cho các tính chất đó và so sánh chúng. Các tiên đề đếm được đòi hỏi các họ tập mở đếm được: quanh mỗi điểm, cho cả tôpô, hay bên trong mỗi phủ mở. Các tiên đề tách đòi hỏi các tập mở giữ các điểm và các tập đóng cách xa nhau. Các không gian mêtric có mọi tiên đề tách, và với chúng các tiên đề đếm được gần như là một. Trong trường hợp tổng quát chúng tách rời nhau, và đường thẳng Sorgenfrey, mặt phẳng Sorgenfrey và mặt phẳng Moore cho thấy điều đó. Chương kết thúc với một bảng gồm mười lăm không gian và mười tính chất, bạn có thể dùng nó như một bản đồ các ví dụ của tập sách.

## Mục tiêu

Sau chương này bạn có thể:

- kiểm tra một không gian có thỏa các tiên đề đếm được thứ nhất và thứ hai, tính khả li và tính chất Lindelöf hay không, và dùng các dãy trong một không gian thỏa tiên đề đếm được thứ nhất;
- phát biểu các tiên đề $T_0$, $T_1$, Hausdorff, chính quy và chuẩn tắc, và sắp xếp chúng theo độ mạnh;
- chứng minh rằng các không gian Hausdorff compact, các không gian chính quy Lindelöf, các không gian mêtric và các tập sắp thứ tự tốt là chuẩn tắc;
- xác định những tiên đề nào chuyển sang không gian con và sang tích;
- dùng bổ đề Jones để chứng minh rằng mặt phẳng Sorgenfrey và mặt phẳng Moore không chuẩn tắc;
- tìm trong bảng của @sec:sax-table một không gian có một danh sách tính chất cho trước.

## Kiến thức cần có

Từ N3 bạn cần các không gian mêtric khả li và việc tách các tập đóng trong một không gian mêtric (@def:mtop-separable, @exr:mtop-countable-base, @cor:mcont-closed-sets). Từ F1 và F3 bạn cần định lý Cantor và bản số $\mathfrak{c} = 2^{\aleph_0}$ (@thm:cantor-power-set, @prop:crd-continuum), cùng số thứ tự không đếm được đầu tiên (@sec:wo-countable). Từ các chương 1 đến 5 bạn cần cơ sở, bao đóng, sự hội tụ, tôpô thứ tự, không gian con, tích, không gian compact và không gian Hausdorff (@def:tsp-basis, @def:tsp-closure, @def:tsp-convergence, @def:tsp-order-topology, @def:spq-subspace, @def:spq-product, @def:tcpt-compact, @def:tcpt-hausdorff).

---
title: "Phân loại các nhóm đơn hữu hạn"
source: content/A15-finite-group-theory/11-cfsg-classification/index.md
source_hash: "217f69a3"
translator: agent
reviewed_by: ""
---

Có 56 nhóm đơn không abel với cấp nhỏ hơn 1000000. @fig:cfsg-opening cho thấy cấp của chúng trên một đường thẳng. Trong số đó, 51 nhóm là nhóm thay phiên hoặc nhóm ma trận giống như các nhóm của Chương 8 và Chương 9. Năm nhóm còn lại có các cấp 7920, 95040, 175560, 443520 và 604800, và chúng không thuộc họ nào. Ta đã gặp một nhóm trong số này. Nhóm gồm 95040 hoán vị là nhóm của hai cách tráo trong Mục 1.1.

::: figure fig:cfsg-opening {fig=a15-cfsg-opening width=0.95}
Tất cả 56 nhóm đơn không abel có cấp nhỏ hơn 1000000, trên thang logarit. Hàng trên: năm nhóm thay phiên $A_5, \dots, A_9$. Hàng giữa: 46 nhóm ma trận. Hàng dưới: năm nhóm còn lại, kèm theo cấp của chúng. Các nhóm $A_8$ và $\mathrm{PSL}_3(4)$ có cùng cấp 20160, và chúng nằm trên cùng một đường thẳng đứng.
:::

Định lý phân loại nói rằng bức tranh này không bao giờ trở nên phức tạp hơn nhiều. Mỗi nhóm đơn hữu hạn là nhóm cyclic cấp nguyên tố, hoặc nhóm thay phiên, hoặc nhóm kiểu Lie, hoặc là một trong vỏn vẹn 26 nhóm khác. Chứng minh chiếm hàng nghìn trang tạp chí, và cuốn sách này không chứa nó. Vì vậy, chương này có hai loại kết quả. Một số kết quả có chứng minh đầy đủ ở đây. Các kết quả khác chỉ được phát biểu, có kèm nguồn, và ta đánh dấu từng kết quả như thế. Ta cũng nói người đọc có thể tự kiểm tra điều gì mà không cần trợ giúp, và phải tin điều gì.

Mục 11.1 tìm các nhóm đơn có cấp nhỏ. Mục 11.2 phát biểu định lý phân loại và giải thích các từ của nó. Mục 11.3 dựng năm nhóm của Mathieu, từng điểm một, và chứng minh rằng chúng là nhóm đơn. Mục 11.4 có một định lý của Brauer và Fowler về các phần tử cấp 2, và kế hoạch của chứng minh ra đời từ định lý này. Mục 11.5 kể câu chuyện của chứng minh, với tình trạng của nó vào ngày viết chương này. Mục 11.6 có một bảng gồm 26 nhóm ngoại lệ. Mục 11.7 liệt kê một số định lý suy ra từ định lý phân loại, và Mục 11.8 mô tả những bài toán đã được giải nhờ nó. Trong Mục 11.9, một chương trình tìm tên của một nhóm đơn.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu định lý phân loại, và nêu tên các trường hợp trùng nhau giữa các họ của nó;
- thêm một điểm vào một nhóm bắc cầu bội, và chứng minh rằng năm nhóm Mathieu là nhóm đơn;
- chặn cấp của một nhóm đơn bằng tâm hóa tử của một phép đối hợp;
- giải thích các trường hợp chính của chứng minh, và nói những phần nào đã được công bố;
- dựa vào nguồn của một định lý để biết nó có cần định lý phân loại hay không;
- gọi tên một nhóm hoán vị đơn nhờ cấp của nó.

## Kiến thức cần có

Từ Chương 1, bạn cần các nhóm bắc cầu bội (@lem:prim-one-point-more, @prop:prim-pgl2), và các sự kiện rằng một nhóm 2-bắc cầu là nguyên thủy và các nhóm con chuẩn tắc không tầm thường của nó bắc cầu (@prop:prim-two-transitive, @thm:prim-normal-transitive). Bạn cũng cần tâm hóa tử và nhóm con chuẩn tắc chính quy (@thm:prim-centralizer, @thm:prim-regular-normal, @prop:prim-simple-stabilizer) cùng phép tìm kiếm của @alg:prim-giant. Từ Chương 8 và Chương 9 có các nhóm $\mathrm{PSL}_n(q)$ (@lem:pslq-points, @thm:pslq-orders, @thm:pslq-simple, @prop:pslq-20160), các đẳng cấu giữa những nhóm nhỏ (@thm:pslq-168, @thm:pslq-isomorphisms, @thm:liet-a8) và bảng các họ, @thm:liet-table.

Một số chỗ dùng một sự kiện từ một chương khác. Đó là các 2-nhóm có đúng một phép đối hợp (@thm:pgrp-unique-subgroup), ba kết quả về các cấp nhỏ và các nhóm con Sylow cyclic (@cor:tnsf-smallest-prime, @cor:tnsf-eight-or-twelve, @eq:tnsf-survivors), và nhóm $M_{10}$ (@ex:gfit-a6). Mục 11.7 nhắc đến @thm:onan-scott và @exr:onan-two-transitive. Các từ thành phần, giả thuyết Schreier và hệ fusion lấy từ các Mục 7.5, 7.7 và 5.8, còn Mục 6.8 phát biểu định lý cấp lẻ.

Từ A3, bạn cần các tác động (@prop:act-coset-action, @prop:act-class-size), các định lý Sylow (@thm:syl-third, @prop:syl-frattini) và các chuỗi ổn định hóa (@prop:alt-chain-order, @alg:alt-schreier-sims). Bạn cũng cần các nhóm giải được (@thm:solv-closure) và các nhóm nhị diện (@prop:grp-dihedral-relations). Từ A8, Mục 11.4 dùng số các căn bậc hai và tổng các bình phương của các bậc (@thm:fsi-square-roots, @cor:chor-sum-squares). Một bài tập dùng định lý Burnside (@thm:bpq-burnside), và Mục 11.8 nhắc lại các khối (@def:modr-block).

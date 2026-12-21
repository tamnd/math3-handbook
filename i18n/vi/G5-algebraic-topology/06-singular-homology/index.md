---
title: "Đồng điều đơn hình và đồng điều kỳ dị"
source: content/G5-algebraic-topology/06-singular-homology/index.md
source_hash: "db82158e"
translator: agent
reviewed_by: ""
---

Hãy vẽ một đường tròn nhỏ trên mặt xuyến. Nó cắt ra một cái đĩa, nên nó là biên của một mảnh của mặt. Giờ hãy vẽ đường tròn đi quanh ống một lần (@fig:shom-opening). Nó không cắt ra mảnh nào: mặt xuyến vẫn liên thông khi ta cắt dọc theo nó. Đồng điều biến sự khác biệt này thành đại số. Một đường cong đóng là một chu trình, mép của một mảnh mặt là một biên, và nhóm đồng điều là nhóm các chu trình modulo các biên.

::: figure fig:shom-opening {fig=g5-shom-opening width=0.8}
Hai đường cong đóng trên mặt xuyến. Đường cong $z_1$ là mép của cái đĩa được tô bóng, nên nó là một biên. Đường cong $z_2$ đi quanh ống một lần. Nó không là mép của mảnh nào của mặt, và nó cho một lớp có cấp vô hạn trong $H_1(T^2) \cong \mathbb{Z}^2$.
:::

Nhóm cơ bản của Chương 2 đo các vòng sai khác một phép biến dạng, và các nhóm của nó thường không abel và khó tính. Đồng điều cộng các xích thay vì hợp thành các vòng. Các nhóm của nó là abel, chúng tồn tại ở mỗi số chiều, và với một phức hữu hạn, chúng đến từ các ma trận nguyên qua dạng chuẩn Smith. Cái giá phải trả là đồng điều thấy ít hơn: Mục 6.6 chỉ ra rằng $H_1$ là abel hóa của $\pi_1$.

Mục 6.1 đếm các đỉnh, các cạnh và các mặt, và hỏi những đường cong đóng nào là biên. Mục 6.2 định nghĩa các phức xích, các ánh xạ xích và các đồng luân xích, và tính đồng điều từ các ma trận. Mục 6.3 cắt các không gian thành các đơn hình và tính đồng điều của mặt xuyến, $\mathbb{R}P^2$ và chai Klein. Mục 6.4 định nghĩa đồng điều kỳ dị cho mỗi không gian. Mục 6.5 chứng minh rằng các ánh xạ đồng luân với nhau cảm sinh cùng một ánh xạ trên đồng điều. Mục 6.6 so sánh $H_1$ với $\pi_1$. Mục 6.7 so sánh đồng điều đơn hình với đồng điều kỳ dị và định nghĩa các số Betti.

## Mục tiêu

Sau chương này, bạn có thể:

- tính đồng điều của một phức xích gồm các nhóm abel tự do hữu hạn sinh từ các dạng chuẩn Smith của các ma trận biên của nó, bằng tay và bằng gói Go `homology`;
- chứng minh rằng các ánh xạ xích cảm sinh các ánh xạ trên đồng điều, và rằng các ánh xạ đồng luân xích với nhau cảm sinh cùng một ánh xạ;
- viết một phức Delta cho mặt xuyến, $\mathbb{R}P^2$, chai Klein và các không gian khác được dán từ các đơn hình, và tính đồng điều đơn hình của nó;
- phát biểu định nghĩa của đồng điều kỳ dị, và tính $H_0$ cùng đồng điều của một điểm;
- dùng tính bất biến đồng luân để tính đồng điều của các không gian co rút được và của các không gian tương đương đồng luân với chúng;
- tìm $H_1$ của một không gian liên thông đường từ nhóm cơ bản của nó bằng định lý Hurewicz;
- đọc ra các số Betti và phần xoắn của một không gian, và liên hệ chúng với đặc trưng Euler.

## Kiến thức cần có

Từ Chương 5 bạn cần các phức CW (@def:cw-complex), phép trình bày nhóm của một phức CW (@prop:cw-presentation), chai Klein như $\mathbb{R}P^2 \# \mathbb{R}P^2$ (@prop:cw-klein-rp2) và mặt xuyến được tam giác phân của @fig:cw-triangulation. Từ Chương 4 bạn cần các nhóm của các không gian xạ ảnh và các không gian thấu kính (@cor:covr-rpn, @prop:covr-lens). Từ Chương 3 bạn cần các nhóm của các mặt và các abel hóa của chúng (@prop:svk-surfaces, @cor:svk-abelianization-distinguishes). Từ Chương 2 bạn cần các đường, đồng luân đường và các luật cho đường (@def:fgrp-path-homotopy, @prop:fgrp-path-laws), và nhóm của đường tròn (@thm:fgrp-circle). Từ Chương 1 bạn cần các tương đương đồng luân và các không gian co rút được (@def:htpy-equivalence, @def:htpy-contractible) và các ánh xạ vào các tập lồi (@prop:htpy-convex). Từ A3 bạn cần các nhóm abel tự do và các nhóm con của chúng (@def:fab-rank, @thm:fab-subgroup-free), dạng Smith của một ma trận nguyên (@thm:fab-smith) và abel hóa (@prop:hom-abelianization). A4 cho dạng chuẩn Smith trên mỗi miền iđêan chính (@thm:snf-smith), và A2 cho các dãy khớp (@def:quo-exact-sequence).

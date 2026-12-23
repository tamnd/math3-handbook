---
title: "Định lý Seifert-van Kampen"
source: content/G5-algebraic-topology/03-van-kampen/index.md
source_hash: "9859165c"
translator: agent
reviewed_by: ""
---

Chương 2 đã tính nhóm cơ bản của đường tròn, của các mặt cầu và của các tích. Phần lớn các không gian của tập sách này không thuộc loại nào trong số đó. Hình số tám là hai đường tròn dán tại một điểm, xuyến là một hình vuông có các cạnh được dán (@fig:svk-opening), còn phần bù của một nút là không gian bị lấy đi một đường cong. Mỗi không gian ấy được dán từ những mảnh mà ta đã biết nhóm. Chương này chứng minh định lý Seifert-van Kampen, định lý tính nhóm của một hợp từ nhóm của các mảnh. Sau đó chương tìm nhóm của sáu không gian xuyên suốt, của mọi đồ thị hữu hạn, của các mặt đóng và của nút ba lá.

::: figure fig:svk-opening {fig=g5-svk-opening width=0.9}
Hình số tám $S^1 \vee S^1$ với các vòng $a$ và $b$ tại điểm $x_0$. (a) Vòng $a \cdot b$ chạy quanh đường tròn bên trái rồi quanh đường tròn bên phải. (b) Vòng $b \cdot a$ chạy qua hai đường tròn theo thứ tự ngược lại. (c) Xuyến là hình vuông với từ $a b a^{-1} b^{-1}$. Trong xuyến, hai vòng ấy đồng luân với nhau, băng qua hình vuông.
:::

Các câu trả lời là những nhóm cho bởi phần tử sinh và quan hệ, tức các phép trình bày nhóm của A3. Hai vòng trên hình số tám không giao hoán, và nhóm của hình số tám là nhóm tự do trên hai chữ cái. Dán một đĩa vào một không gian thêm một quan hệ, và mọi nhóm đều là nhóm cơ bản của một không gian hai chiều.

Mục 3.1 hỏi liệu hai vòng của hình số tám có giao hoán hay không, và nhắc lại nhóm tự do và phép trình bày nhóm. Mục 3.2 dựng tích tự do và tích tự do hỗn hợp của các nhóm. Mục 3.3 phát biểu và chứng minh định lý. Mục 3.4 áp dụng định lý cho đồ thị: nhóm của một đồ thị liên thông là nhóm tự do, có hạng $E - V + 1$. Mục 3.5 dán các ô. Mục 3.6 tìm nhóm của các mặt từ các từ của chúng, phân biệt chúng bằng abel hóa của chúng, và tính nhóm của nút ba lá. Mục 3.7 phát biểu định lý dưới dạng một đối tích thớ, ngôn ngữ của F6.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán trong tích tự do và tích tự do hỗn hợp, với các từ rút gọn và các phép trình bày;
- phát biểu định lý Seifert-van Kampen cho một phủ bởi các tập mở, và kiểm tra các giả thiết của nó;
- tìm nhóm cơ bản của một đồ thị liên thông từ một cây tối đại;
- tìm nhóm của một không gian dựng từ một đồ thị bằng cách dán các đĩa, và đặc biệt là của mỗi mặt cho bởi một từ;
- phân biệt các nhóm bằng abel hóa của chúng, bằng tay và bằng gói Go `freegroup`;
- tính nhóm của phần bù của một đường tròn và của nút ba lá trong $\mathbb{R}^3$.

## Kiến thức cần có

Từ Chương 2 bạn cần nhóm cơ bản và các đồng cấu cảm sinh của nó (@def:fgrp-fundamental-group, @def:fgrp-induced), phép đổi điểm gốc (@thm:fgrp-basepoint) và tính bất biến đồng luân (@thm:fgrp-homotopy-invariance). Bạn cũng cần nhóm của đường tròn (@thm:fgrp-circle), của một tích (@prop:fgrp-product) và của các mặt cầu (@prop:fgrp-sphere). Từ Chương 1 bạn cần các phép co rút biến dạng (@lem:htpy-deformation-equivalence), các đồng luân trên không gian thương (@cor:htpy-quotient-homotopy) và phép co một không gian con co rút được (@thm:htpy-collapse). Từ A3 bạn cần [[free-group|các nhóm tự do]] và [[group-presentation|các phép trình bày nhóm]] (@def:pres-free-group, @def:pres-presentation, @thm:pres-dyck, @prop:pres-every-group), abel hóa (@prop:hom-abelianization), và dạng Smith cùng cấu trúc của các nhóm abel hữu hạn sinh (@thm:fab-smith, @thm:fab-structure). Từ G1 bạn cần [[quotient-topology|các không gian thương]] (@thm:spq-quotient-universal), tổng nêm và không gian dán (@def:spq-wedge, @def:spq-adjunction) và phép dán các đa giác (@fig:spq-gluing-words). Từ N3 bạn cần bổ đề số Lebesgue (@thm:cpt-lebesgue-number), và từ F3 cần bổ đề Zorn (@thm:cho-zorn).

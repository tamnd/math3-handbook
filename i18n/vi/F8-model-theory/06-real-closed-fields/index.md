---
title: "Trường đóng thực và định lý Tarski"
source: content/F8-model-theory/06-real-closed-fields/index.md
source_hash: "06c66b17"
translator: agent
reviewed_by: ""
---

Đa thức $x^3 - 3x + 1$ có bao nhiêu nghiệm thực, và các nghiệm ấy ở đâu? Ta có thể trả lời mà không cần hình vẽ và không cần phép tính gần đúng nào. Hãy viết ra bốn đa thức, thay một số vào, rồi đếm số lần đổi dấu. @fig:rcfm-opening đặt phép đếm này cạnh đồ thị.

::: figure fig:rcfm-opening {fig=f8-rcfm-opening width=0.9}
Đồ thị của $p(x) = x^3 - 3x + 1$ trên khoảng $[-2.2, 2.2]$. Dưới mỗi điểm trong các điểm $-2, 0, 1, 2$ là dấu của bốn đa thức trong dãy Sturm của $p$, và số lần đổi dấu. Số này giảm đi một tại mỗi nghiệm. Hình vẽ bỏ qua phần đồ thị ở ngoài khoảng, nơi không còn nghiệm nào nữa.
:::

Phương pháp này là của Sturm. Phương pháp chỉ dùng các phép toán của một trường và thứ tự. Vì vậy phương pháp dùng được trong mỗi trường sắp thứ tự mà ở đó các đa thức có tính chất giá trị trung gian. Các trường ấy là các *trường đóng thực*. Chúng có một mô tả thuần túy đại số, do Artin và Schreier tìm ra: phần tử $-1$ không phải là một tổng bình phương, và không có mở rộng đại số lớn hơn nào có tính chất này.

Tarski đã chứng minh rằng lý thuyết các trường đóng thực có tính chất khử lượng từ trong ngôn ngữ của các trường sắp thứ tự. Khi đó mỗi mệnh đề về các số thực dùng $+$, $\cdot$, $<$ và các lượng từ chạy trên các số thực đều tương đương với một mệnh đề không có lượng từ, và do đó quyết định được. Hình học sơ cấp là một phần của điều này, vì các điểm là các cặp số.

Mục 6.1 đếm nghiệm và tìm một điều kiện để một đa thức bậc bốn không âm. Các Mục 6.2 và 6.3 xét các thứ tự và các trường đóng thực, và Mục 6.4 chứng minh định lý Sturm. Mục 6.5 dựng bao đóng thực của một trường sắp thứ tự. Mục 6.6 chứng minh định lý Tarski bằng tiêu chuẩn của Chương 4. Mục 6.7 mô tả các tập định nghĩa được, và Mục 6.8 giải bài toán thứ mười bảy của Hilbert. Mục 6.9 đưa ra một chứng minh thứ hai, và chứng minh này là một thuật toán.

## Mục tiêu

Sau chương này bạn có thể:

1. quyết định xem một trường có thứ tự hay không, và tìm mọi thứ tự của các trường nhỏ;
2. chứng minh rằng một trường là đóng thực bằng một trong bốn điều kiện tương đương;
3. đếm các nghiệm thực phân biệt của một đa thức trong một khoảng bằng dãy Sturm, bằng tay và bằng một chương trình;
4. dựng bao đóng thực của một trường sắp thứ tự và chứng minh rằng bao đóng ấy là duy nhất;
5. chứng minh rằng lý thuyết các trường đóng thực có tính chất khử lượng từ, đầy đủ và quyết định được;
6. mô tả các tập con định nghĩa được của đường thẳng và sự tăng của các hàm định nghĩa được, và chứng minh rằng một số hàm không định nghĩa được;
7. viết một đa thức không bao giờ âm thành một tổng bình phương của các hàm hữu tỉ, và giải thích vì sao chỉ dùng các đa thức thì không đủ.

## Kiến thức cần có

Từ Chương 4, bạn cần tiêu chuẩn khử lượng từ (@thm:qelm-test), cách suy ra tính đầy đủ từ một cấu trúc nhỏ (@prop:qelm-complete) và con đường từ phép khử lượng từ tới thủ tục quyết định (@rem:qelm-decision). Từ đại số, bạn cần [[ordered-field|trường sắp thứ tự]] của N1 (@def:reals-ordered-field), trường các thương (@thm:idom-fraction-field), phần tử nguyên thủy (@thm:sepn-primitive-element), tương ứng Galois (@thm:ftgt-fundamental), các nhóm con Sylow (@thm:syl-first) và bao đóng đại số (@thm:aclo-existence, @thm:aclo-uniqueness). Bổ đề Zorn (@thm:cho-zorn) cho ta các thứ tự và các bao đóng thực. Bạn không cần Chương 5, nhưng việc so sánh với chương ấy là có ích.

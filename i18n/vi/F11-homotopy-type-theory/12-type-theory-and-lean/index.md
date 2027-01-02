---
title: "Lý thuyết kiểu đồng luân và Lean"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/index.md
source_hash: "568f8e14"
translator: agent
reviewed_by: ""
---

Lean kiểm tra chứng minh trong một lý thuyết kiểu có các kiểu Π, các kiểu Σ, các kiểu quy nạp và các vũ trụ. Nó có một đẳng thức `Eq` với một hàm tạo `rfl` và với quy nạp đường. Vì vậy ta có thể hy vọng gõ cuốn sách này vào Lean, từng chương một. Định nghĩa đầu tiên của Chương 6 đã cho thấy việc này thất bại. Trong Lean mỗi vòng đều là `rfl`, đường tròn có một điểm, và tính đơn trị sai. Một quy tắc của nhân kiểm tra gây ra tất cả những điều này, và chương này tìm ra quy tắc đó.

Sau đó ta xem cái gì còn lại. Một số định lý của cuốn sách là định lý của Lean, một số khác đúng ở đó vì một lý do tầm thường, và một số sai. Lean vẫn có thể nói về các không gian, nhưng nó dựng chúng từ các tập hợp: như các grupoit, như các tập đơn hình, hoặc như các không gian tôpô. Ta chứng minh rằng thần kinh của một grupoit lấp đầy mọi sừng, và ta liệt kê những gì Mathlib biết về các nhóm đồng luân của các không gian. Một bộ kiểm tra kiểu nhỏ viết bằng Go cho thấy một lý thuyết kiểu không có quy tắc đó. Mục cuối là một bản đồ của cuốn sách, với các tiên đề của mỗi định lý chính. @fig:hlea-two-equalities cho thấy sự khác biệt mà mọi thứ khác dựa vào.

::: figure fig:hlea-two-equalities {fig=f11-hlea-two-equalities width=0.9}
Hai đẳng thức có cùng quy tắc đưa vào và cùng nguyên lý quy nạp. Bên trái là đẳng thức của Lean, một mệnh đề: hai chứng minh $p$ và $q$ của $a = b$ bằng nhau theo một quy tắc của nhân kiểm tra. Bên phải là kiểu đồng nhất của cuốn sách này, một kiểu như mọi kiểu khác: giữa hai phần tử của nó lại có một kiểu đồng nhất, và kiểu đó có thể rỗng.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nêu tên quy tắc của Lean làm cho mỗi kiểu là một tập hợp, và chứng minh rằng tính đơn trị sai trong Lean;
- chứng minh rằng một kiểu của Lean có tính chất phổ dụng của đường tròn thì có một phần tử, và nói chứng minh dùng nửa nào của tính chất đó;
- nói với một định lý của cuốn sách này rằng trong Lean nó sai, tầm thường hay hữu ích, và vì sao;
- mang một cấu trúc đại số dọc theo một `Equiv`, và so sánh việc này với phép vận chuyển dọc theo một đường giữa các kiểu;
- lấp đầy các sừng trong thần kinh của một grupoit, và tìm những chỗ chứng minh cần các nghịch đảo;
- đọc các quy tắc của một bộ kiểm tra nhỏ cho các kiểu đồng nhất, và giải thích vì sao nó từ chối một chứng minh của tiên đề K;
- tìm với mỗi định lý chính của cuốn sách các tiên đề mà chứng minh của nó dùng.

## Kiến thức cần có

Từ F7, bạn cần các [[identity-type|kiểu đồng nhất]] với [[path-induction|quy nạp đường]], [[axiom-k]] và [[uniqueness-of-identity-proofs|tính duy nhất của chứng minh đồng nhất]] (@def:idty-uip). Bạn cũng cần [[definitional-proof-irrelevance|tính không phân biệt chứng minh]] của nhân kiểm tra của Lean (@prop:lkern-proof-irrelevance). Từ F4, bạn cần đọc được các chương trình và chứng minh nhỏ trong Lean. Từ cuốn sách này, bạn cần Mục 1.2 đến 1.6, các grupoit tác động của @sec:pths-groupoid-models và phép vận chuyển cấu trúc của @sec:uafe-structure. Bạn cũng cần các [[h-set|tập hợp]] của Chương 5, cùng đường tròn và phép treo của Chương 6. Các bảng của @sec:hlea-sets và @sec:hlea-known nêu tên các định lý của mọi chương, và bạn có thể đọc các hàng mà bạn biết.

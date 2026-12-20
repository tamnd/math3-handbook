---
title: "Nhóm cơ bản"
source: content/G5-algebraic-topology/02-fundamental-group/index.md
source_hash: "71e2f0cb"
translator: agent
reviewed_by: ""
---

Hãy đặt một sợi dây chun lên bề mặt một cái bánh vòng và cho nó trượt, nhưng giữ nó luôn nằm trên bề mặt. Một sợi dây nhỏ quấn quanh một mảnh nhỏ của bề mặt co lại được về một điểm. Một sợi dây quấn quanh ống, đường kinh tuyến, dường như không co lại được, và một sợi dây đi một lần quanh lỗ, đường vĩ tuyến, dường như không biến thành đường kinh tuyến. @fig:fgrp-opening cho thấy ba sợi dây. Chương này biến các quan sát đó thành định lý. Nó gắn với một không gian và một điểm một nhóm, nhóm cơ bản, có các phần tử là các vòng tại điểm đó sai khác phép biến dạng. Với xuyến, nhóm đó là $\mathbb{Z}^2$, và đường kinh tuyến cùng đường vĩ tuyến là hai phần tử sinh của nó.

::: figure fig:fgrp-opening {fig=g5-fgrp-opening width=0.95}
Ba vòng trên xuyến. (a) Một vòng nhỏ $c$ gần điểm gốc $x_0$ co lại về điểm $x_0$. (b) Đường kinh tuyến $a$ đi một lần quanh ống. (c) Đường vĩ tuyến $b$ đi một lần quanh lỗ của bánh vòng. Cả $a$ lẫn $b$ đều không co lại về một điểm trên bề mặt, và $a$ không biến dạng thành $b$.
:::

Mục 2.1 nêu câu hỏi và nhắc lại các đường đi. Mục 2.2 định nghĩa đồng luân của các đường đi với hai đầu cố định, và Mục 2.3 chứng minh rằng các lớp vòng tạo thành một nhóm, nhóm này chỉ thay đổi sai khác đẳng cấu khi điểm gốc di chuyển. Mục 2.4 chứng minh rằng các ánh xạ cảm sinh các đồng cấu, và các không gian tương đương đồng luân có các nhóm đẳng cấu. Mục 2.5 tính nhóm của đường tròn bằng cách nâng các vòng lên đường thẳng thực, và nhờ đó tính nhóm của xuyến. Mục này kết thúc bằng hai chương trình tính bậc của một vòng đa giác. Mục 2.6 rút ra các hệ quả đầu tiên. Không có phép co rút nào của đĩa lên biên của nó, và định lý điểm bất động Brouwer đúng trong mặt phẳng. Định lý cơ bản của đại số và định lý Borsuk-Ulam cho mặt cầu $S^2$ suy ra từ đó. Mục 2.7 nối bậc của một vòng với số vòng quấn của N2.

## Mục tiêu

Sau chương này, bạn có thể:

- viết các đồng luân đường bằng công thức và chứng minh các luật nhóm cho các vòng bằng phép tham số hóa lại;
- tính các nhóm cơ bản của các tập lồi, đường tròn, xuyến, mặt phẳng bị thủng và các mặt cầu;
- dùng các đồng cấu cảm sinh để chứng minh rằng một ánh xạ không tồn tại, như với một phép co rút của đĩa lên đường tròn;
- tính bậc của một vòng đa giác bằng các bước góc và bằng các lần cắt có dấu, bằng tay và bằng gói Go `winding`.

## Kiến thức cần có

Từ Chương 1 bạn cần [[homotopy-rel|các đồng luân tương đối với một không gian con]] (@def:htpy-rel), [[homotopy-equivalence|các tương đương đồng luân]] và [[contractible-space|các không gian co rút được]] (@def:htpy-equivalence, @def:htpy-contractible), [[topological-retraction|các phép co rút]] (@def:htpy-retraction), và đồng luân đường thẳng (@prop:htpy-convex). Từ G1 bạn cần [[path-connected-space|các không gian liên thông đường]] (@def:tcon-path-connected), đường tròn và xuyến như các không gian thương (@prop:spq-circle), [[product-topology|các không gian tích]] (@thm:spq-product-universal) và [[topological-group|các nhóm tôpô]] (@def:spq-topological-group). Từ N3 bạn cần các đường đi (@def:mcon-path) và bổ đề [[lebesgue-number|số Lebesgue]] (@thm:cpt-lebesgue-number). Từ A3 bạn cần [[group|các nhóm]], [[group-homomorphism|các đồng cấu]] và [[group-isomorphism|các đẳng cấu]]. Mục 2.7 dùng số vòng quấn của N2, và nó nhắc tới chỉ số của N5 và bậc của một ánh xạ đường tròn của N10.

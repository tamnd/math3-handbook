---
title: Định thức
source: content/A1-linear-algebra/07-determinants/index.md
source_hash: "e31ce754"
translator: agent
reviewed_by: ""
---

Một ma trận biến đổi mặt phẳng. Nó đưa hình vuông đơn vị thành một hình bình hành, và đưa mọi ô vuông khác của lưới thành một bản sao của hình bình hành đó. Vì vậy ánh xạ nhân mọi diện tích với cùng một số, đó là diện tích ảnh của hình vuông đơn vị. Với ma trận $\begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ trong @fig:determinants-opening, số này là $3 \cdot 2 - 1 \cdot 1 = 5$. Số này còn có dấu. Nó âm khi ánh xạ lật mặt phẳng lại, như một tấm gương. Số có dấu này là định thức của ma trận.

::: figure fig:determinants-opening {fig=a1-determinants-opening width=0.95}
Định thức là một diện tích. (a) Hình vuông đơn vị biến thành hình bình hành dựng trên các cột $(3, 1)$ và $(1, 2)$ của $A$, có diện tích $\det A = 5$. Thứ tự các cạnh vẫn ngược chiều kim đồng hồ. (b) Ma trận $B$ với các cột $(1, 2)$ và $(2, 1)$ lật mặt phẳng lại: phép quay từ ảnh của $\mathbf{e}_1$ đến ảnh của $\mathbf{e}_2$ đi theo chiều kim đồng hồ, và $\det B = -3$.
:::

Định thức là một số gắn với mỗi ma trận vuông, và nó trả lời cùng lúc nhiều câu hỏi. Ma trận có khả nghịch không? Có, khi và chỉ khi định thức của nó khác không. Ánh xạ làm thể tích thay đổi bao nhiêu lần? Bằng giá trị tuyệt đối của định thức. Ánh xạ giữ hay đảo định hướng? Dấu của định thức cho biết điều đó. Ta sẽ gặp bốn cách tính định thức: ba quy tắc về hàng, phép khử, một tổng theo các hoán vị, và khai triển theo các định thức nhỏ hơn. Các quy tắc đến trước, vì chúng giải thích ba cách còn lại. Sau đó ta chứng minh quy tắc tích $\det AB = \det A \det B$, tìm công thức cho $A^{-1}$ và cho nghiệm của $A\mathbf{x} = \mathbf{b}$, và cuối cùng trở lại với thể tích.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính diện tích của một hình bình hành và thể tích của một hình hộp từ tọa độ các cạnh của chúng, kèm theo một dấu chỉ định hướng;
- phát biểu ba quy tắc xác định định thức, và suy ra từ chúng tác động của từng phép biến đổi hàng;
- tính định thức bằng phép khử, và giải thích vì sao các chương trình máy tính dùng phương pháp này;
- viết định thức thành một tổng theo các hoán vị, và tìm dấu của một hoán vị từ các nghịch thế của nó;
- khai triển định thức theo phần bù đại số dọc theo một hàng hay một cột bất kỳ;
- dùng quy tắc tích, và dùng định thức để xác định một ma trận có khả nghịch hay không;
- viết $A^{-1}$ qua ma trận phụ hợp, giải một hệ nhỏ bằng quy tắc Cramer, và giải thích vì sao các hệ lớn cần phép khử;
- tìm xem một ánh xạ tuyến tính làm diện tích và thể tích thay đổi thế nào.

## Kiến thức cần có

Bạn cần các [[elementary-matrix|ma trận sơ cấp]], [[inverse-matrix|ma trận nghịch đảo]] và ma trận [[transpose]] của Chương 3, cùng các [[row-operation|phép biến đổi hàng]] và [[echelon-form|dạng bậc thang]] của Chương 2. @sec:volume và @sec:volume-scaling dùng [[cross-product|tích có hướng]] và tích hỗn tạp của Chương 1. @sec:permutations dùng các [[permutation-matrix|ma trận hoán vị]] và tự trình bày những điều cần biết về hoán vị. Từ tập sách đi kèm về chứng minh, chương này dùng phép chứng minh quy nạp.

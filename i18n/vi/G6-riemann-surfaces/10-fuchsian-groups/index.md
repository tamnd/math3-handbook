---
title: "Mặt hyperbolic và nhóm Fuchs"
source: content/G6-riemann-surfaces/10-fuchsian-groups/index.md
source_hash: "df3a2ca2"
translator: agent
reviewed_by: ""
---

Hầu hết các mặt Riemann là thương của đĩa theo một nhóm các tự đẳng cấu. Chương này nghiên cứu các nhóm đó. Một phép lát đĩa bằng các bản sao của một đa giác (@fig:fuch-opening) cho ta thấy một nhóm. Các phần tử của nhóm di chuyển các viên lát, và một viên lát với các cạnh được dán lại chính là mặt. Các góc của viên lát cho diện tích và giống. Cùng các phương pháp đó áp dụng được cho nhóm modula và các nhóm con của nó, mà các thương là các đường cong modula.

::: figure fig:fuch-opening {fig=g6-fuch-opening width=0.75}
Phép lát đĩa bằng các bát giác đều có các góc $\frac{\pi}{4}$. Mọi bát giác đều tương đẳng trong mêtric hyperbolic. Bát giác được tô đậm, với các cạnh được dán lại, là một mặt có giống $2$.
:::

Mục 10.1 tính diện tích của các đa giác và dựng bát giác. Mục 10.2 định nghĩa các nhóm Fuchs. Mục 10.3 tìm một viên lát cho mỗi nhóm, và Mục 10.4 tìm một nhóm cho mỗi đa giác có các góc phù hợp. Mục 10.5 tính diện tích của một viên lát và tìm diện tích nhỏ nhất. Mục 10.6 biến các thương thành mặt Riemann và tính giống của các đường cong modula. Mục 10.7 hỏi có bao nhiêu mặt có giống $g$. Mục 10.8 là một liên kết tới các dạng modula, và Mục 10.9 là một liên kết tới các phép lát của G2.

## Mục tiêu

Sau chương này bạn có thể:

- tính diện tích của một đa giác trắc địa từ các góc của nó;
- xác định loại của một phần tử của $\operatorname{PSL}(2, \mathbb{R})$ và giải thích thế nào là một nhóm rời rạc;
- tìm các miền Dirichlet, và đưa một điểm về miền modula bằng tay và bằng gói Go `fuchsian`;
- dùng định lý Poincaré để chứng tỏ rằng một đa giác có một phép ghép cạnh là một viên lát;
- tính diện tích từ ký hiệu và dùng nó để chứng minh cận Hurwitz;
- tính giống của một đường cong modula;
- mô tả tập mọi xuyến, và đếm số tham số của các mặt có giống cao hơn.

## Kiến thức cần có

Từ cuốn sách này, bạn cần mêtric hyperbolic và danh sách các thương (@prop:unfm-hyperbolic-metric, @thm:unfm-quotients), cùng công thức Riemann-Hurwitz (@thm:brc-riemann-hurwitz). Bạn cũng cần danh sách các trường hợp của cận Hurwitz (@thm:brc-hurwitz-bound) và định lý Riemann-Roch cho bậc lớn (@prop:rroc-large-degree). Từ N5, bạn cần các loại ánh xạ Möbius (@thm:conf-types) và bất biến $j$ cùng với các lưới của nó (@def:ell-j-invariant, @prop:ell-similar-lattices). Từ G5, bạn cần các ánh xạ phủ và các phép nâng (@cor:covr-simply-connected-lift) và các mặt được dán từ đa giác (@prop:svk-surfaces, @thm:cw-classification). Một bài tập, @exr:fuch-klein-modular, còn dùng Chương 8 (@prop:acrv-genus-three).

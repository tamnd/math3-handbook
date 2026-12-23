---
title: "Phủ rẽ nhánh và công thức Riemann-Hurwitz"
source: content/G6-riemann-surfaces/02-branched-coverings/index.md
source_hash: "acc5df62"
translator: agent
reviewed_by: ""
---

Gần mỗi điểm, một ánh xạ chỉnh hình khác hằng giữa các mặt Riemann trông giống $z \mapsto z^k$ với một số $k \ge 1$ nào đó, theo dạng chuẩn tắc địa phương @thm:rsurf-local-normal-form. Tại nơi $k = 1$, ánh xạ là một đồng phôi địa phương. Tại nơi $k \ge 2$, có $k$ lá phía trên một đĩa thủng nhỏ, và chúng nối với nhau tại một điểm (@fig:brc-opening). Trên một mặt compact chỉ có hữu hạn điểm với $k \ge 2$, nên ánh xạ là một ánh xạ phủ bên ngoài hữu hạn điểm. Chương này áp dụng các không gian phủ của G5 cho những ánh xạ như vậy. Kết quả chính, công thức Riemann-Hurwitz, tính giống của một mặt từ một ánh xạ của nó lên một mặt đơn giản hơn.

::: figure fig:brc-opening {fig=g6-brc-opening width=0.62}
Ánh xạ $z \mapsto z^3$ gần $0$. Bên trái, đĩa $|z| < 1$ được cắt thành ba hình quạt góc $2 \pi / 3$; bên phải, mỗi hình quạt được biến lên toàn bộ đĩa $|w| < 1$ bỏ đi một tia. Một điểm $w \ne 0$ có ba nghịch ảnh, mỗi hình quạt chứa một nghịch ảnh, và chúng gặp nhau tại $0$ khi $w = 0$. Một đường đóng nhỏ quanh $w = 0$ nâng lên thành các cung mang mỗi nghịch ảnh tới nghịch ảnh kế tiếp.
:::

Các Mục 2.1 đến 2.3 thiết lập bậc và đơn đạo của một ánh xạ. Mục 2.4 chứng minh công thức và áp dụng nó cho các mặt siêu eliptic. Mục 2.5 dựng mặt của một hàm đại số và tìm giống của một đường cong phẳng trơn, còn Mục 2.6 dựng một mặt từ một đơn đạo cho trước. Mục 2.7 chia một mặt cho một nhóm hữu hạn, và Mục 2.8 nối chương này với F6.

## Mục tiêu

Sau chương này bạn có thể:

- tính các bội và bậc của một ánh xạ chỉnh hình;
- mô tả một phủ rẽ nhánh bằng các hoán vị đơn đạo của nó quanh các điểm rẽ nhánh, bằng tay và bằng gói Go `monodromy`;
- chứng minh công thức Riemann-Hurwitz, và dùng nó để tính giống của $y^2 = h(x)$, của các đường cong Fermat và của mọi đường cong phẳng trơn;
- dựng mặt Riemann compact của một hàm đại số, và một phủ rẽ nhánh của $\mathbb{P}^1$ có đơn đạo cho trước;
- chia một mặt cho một nhóm hữu hạn các tự đẳng cấu, và chứng minh rằng một mặt giống $g \ge 2$ có nhiều nhất $84(g - 1)$ tự đẳng cấu.

## Kiến thức cần có

Từ Chương 1 bạn cần mặt Riemann (@def:rsurf-riemann-surface), ánh xạ chỉnh hình (@def:rsurf-holomorphic-map, @thm:rsurf-local-normal-form), các mặt xuyên suốt (@thm:rsurf-projective-curve) và giống (@def:rsurf-genus). Từ G5 bạn cần các không gian phủ: phép nâng (@thm:covr-homotopy-lifting, @cor:covr-path-lifting, @cor:covr-simply-connected-lift), tác động trên một thớ và các hoán vị của các lá (@lem:covr-sheets-constant, @cor:covr-permutations), và định lý phân loại (@thm:covr-classification). Từ G5 bạn cũng cần đặc trưng Euler của một phức CW và của một phép phủ (@thm:cell-euler-invariance, @prop:cell-covering-euler), còn từ G4 là phép tam giác phân một mặt trơn (@thm:pou-triangulation). Từ N5 bạn cần dạng địa phương của một hàm chỉnh hình (@thm:argp-local-form), hàm $\wp$ (@def:ell-wp, @prop:ell-distinct-roots) và thác triển giải tích (@def:gz-continuation-path, @thm:gz-monodromy). Từ G1 bạn cần không gian quỹ đạo (@def:spq-orbit-space).

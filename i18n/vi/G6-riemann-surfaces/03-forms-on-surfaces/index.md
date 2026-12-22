---
title: "Dạng vi phân trên một mặt"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/index.md
source_hash: "3785902c"
translator: agent
reviewed_by: ""
---

Một hàm có thể được tính giá trị tại các điểm của một mặt, còn một vi phân $f(z) \, dz$ có thể được lấy tích phân dọc các đường đi trên mặt. Trên một mặt Riemann compact, các hàm chỉnh hình chỉ là các hằng số, nhưng có thể có những vi phân chỉnh hình khác $0$. Hình @fig:sdf-opening cho thấy vi phân đầu tiên như vậy, $dz$ trên một xuyến. Các tích phân của nó dọc các vòng của xuyến cho lại lưới. Chương này nghiên cứu các vi phân thông qua không điểm, cực điểm, thặng dư và tích phân của chúng. Định lý Riemann-Roch và định lý Abel-Jacobi được xây dựng trên các vi phân này.

::: figure fig:sdf-opening {fig=g6-sdf-opening width=0.9}
Vi phân $dz$ trên một xuyến. Mỗi mũi tên là vectơ tiếp xúc $v$ với $dz(v) = 1$, sai khác một tỉ lệ chung. (a) Trong một hình bình hành của lưới, mọi mũi tên đều bằng nhau, nên chúng khớp nhau dọc các cạnh được dán. (b) Trên xuyến, chúng tạo thành một trường vectơ tiếp xúc không có không điểm. Xuyến trong không gian làm thay đổi độ dài, nên ở đó các mũi tên trông không bằng nhau.
:::

Mục 3.1 tính cụ thể bốn vi phân trong các bản đồ, và các Mục 3.2 và 3.3 đưa ra các định nghĩa tổng quát cùng thêm ví dụ. Các Mục 3.4 đến 3.6 đếm không điểm và cực điểm, lấy tích phân dọc các vòng, và chứng minh định lý thặng dư. Mục 3.7 định nghĩa toán tử sao và tích trong của các $1$-dạng, những thứ Chương 4 cần đến.

## Mục tiêu

Sau chương này bạn có thể:

- tách một $1$-dạng thành hai phần theo hai kiểu, và tính $\partial$ và $\bar{\partial}$ trong một bản đồ;
- đổi bản đồ của một vi phân, và tìm các không điểm, cực điểm và thặng dư của nó, kể cả tại các điểm nằm trên $\infty$;
- viết ra $g$ vi phân chỉnh hình độc lập tuyến tính trên $y^2 = h(x)$ và trên một đường cong phẳng trơn giống $g$;
- giải thích vì sao một chu kỳ chỉ phụ thuộc vào một lớp đồng điều, và tính chu kỳ bằng trung bình cộng-nhân và bằng gói Go `periods`;
- dùng định lý thặng dư để loại trừ các hàm có những cực điểm cho trước;
- tính $\star \omega$ và $\| \omega \|^2$, và chứng minh $\dim \Omega(X) \leq g$ trên một mặt compact.

## Kiến thức cần có

Từ Chương 1, bạn cần bản đồ và cấp (@def:rsurf-complex-chart, @eq:rsurf-order), định lý đồng nhất (@prop:rsurf-identity), @thm:rsurf-compact-constant, các đường cong phẳng (@thm:rsurf-affine-curve, @thm:rsurf-projective-curve) và mặt $y^2 = x^5 - 1$ cùng @eq:rsurf-second-chart. Từ Chương 2, bạn cần bội và bậc của một ánh xạ chỉnh hình (@def:brc-multiplicity, @thm:brc-degree), công thức Riemann-Hurwitz (@thm:brc-riemann-hurwitz), và giống của $y^2 = h(x)$ và của một đường cong phẳng trơn (@prop:brc-hyperelliptic-genus, @prop:brc-plane-curve-genus). Từ G4, bạn cần dạng vi phân, đạo hàm ngoài (@def:dfm-k-form, @def:dfm-exterior-derivative), định lý Stokes (@thm:stk-stokes) và định lý de Rham (@thm:drc-de-rham). Từ G5, bạn cần $H_1$ và định lý Hurewicz (@thm:shom-hurewicz). Từ N5, bạn cần các đạo hàm Wirtinger (@def:hol-wirtinger), thặng dư (@def:res-residue, @thm:res-residue-theorem) và trung bình cộng-nhân (@def:ell-agm, @thm:ell-agm-period). Từ A2, bạn cần toán tử sao Hodge (@def:wedge-hodge-star).

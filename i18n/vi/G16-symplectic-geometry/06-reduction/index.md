---
title: "Phép rút gọn symplectic"
source: content/G16-symplectic-geometry/06-reduction/index.md
source_hash: "271727bf"
translator: agent
reviewed_by: ""
---

Hai vật chuyển động trên một đường thẳng và kéo nhau. Khối tâm chuyển động với tốc độ không đổi, nên ta bỏ qua nó và xét khoảng cách. @fig:redu-two-bodies cho thấy cả hai bức tranh. Không gian pha của hai vật có số chiều $4$, và không gian pha của khoảng cách có số chiều $2$. Chỉ có một phép đối xứng, đó là phép tịnh tiến của đường thẳng, nhưng hai chiều đã mất đi. Một chiều mất đi khi ta cố định tổng động lượng, và một chiều mất đi khi ta quên vị trí của khối tâm.

::: figure fig:redu-two-bodies {fig=g16-redu-two-bodies width=0.95}
Hai vật có các khối lượng $1$ và $3$ cùng với một lò xo. (a) Các vị trí như các hàm của thời gian. Khối tâm, vẽ nét đứt, chuyển động với tốc độ không đổi. (b) Các tọa độ của không gian pha, trước và sau hai bước. Tổng động lượng là $P$, khối tâm là $Q$, còn $r$ và $p$ thuộc về khoảng cách.
:::

Hai câu hỏi dẫn dắt chương này. Vì sao mỗi phép đối xứng được tính hai lần? Vì sao kết quả lại là một không gian pha?

@sec:redu-opening trả lời hai câu hỏi này cho hai vật. @sec:redu-quotient chỉ ra khi nào các quỹ đạo của một nhóm tạo thành một đa tạp, và @sec:redu-coisotropic làm điều tương tự cho các lá của một đa tạp con đối đẳng hướng. @sec:redu-mwm có định lý chính: một mức của ánh xạ mômen chia cho nhóm là symplectic. @sec:redu-examples áp dụng định lý đó cho các không gian con phức, các phân thớ đối tiếp xúc và các đa giác trong không gian. @sec:redu-stages xét các mức khác và các tích của các nhóm. @sec:redu-duistermaat-heckman thay đổi mức, và @sec:redu-cuts dùng phép rút gọn để cắt các đa tạp.

## Mục tiêu

Sau chương này bạn có thể:

- rút gọn một không gian pha theo một nhóm compact, và tìm số chiều cùng với dạng;
- nhận ra các không gian xạ ảnh, các đa tạp Grassmann và các không gian đa giác như các không gian rút gọn;
- rút gọn tại một mức khác không, và tìm số hạng từ trong một phân thớ đối tiếp xúc;
- dự đoán diện tích và thể tích của các không gian rút gọn khi mức thay đổi;
- cắt một đa tạp dọc theo một mức, và nổ một điểm.

## Kiến thức cần có

Ta dùng các ánh xạ mômen và các quỹ đạo đối phụ hợp (@def:momt-moment-map, @thm:momt-kks), thương $W/W^\omega$ (@prop:slin-reduction) và các lân cận của các đa tạp con (@thm:darb-tubular, @cor:darb-equivariant). Từ G4 ta dùng các phép ngập, định lý Frobenius (@thm:frb-global-frobenius) và các lớp de Rham (@thm:drc-homotopy-invariance).

Các dấu là các dấu của cả cuốn sách: $\omega_0 = \sum_i dq_i \wedge dp_i$ và $\omega(X_H, \cdot) = dH$. Đường tròn là $S^1 = \mathbb{R}/\mathbb{Z}$, và trên $\mathbb{C}$ nó có ánh xạ mômen $\pi\lvert z\rvert^2$ với $z \mapsto e^{-2\pi it}z$.

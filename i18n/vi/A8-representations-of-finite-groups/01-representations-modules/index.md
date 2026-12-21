---
title: "Biểu diễn và môđun trên đại số nhóm"
source: content/A8-representations-of-finite-groups/01-representations-modules/index.md
source_hash: "3409664a"
translator: agent
reviewed_by: ""
---

Một tam giác đều có sáu phép đối xứng: ba phép quay và ba phép phản xạ. Mỗi phép là một ánh xạ tuyến tính của mặt phẳng, nên mỗi phép có một ma trận $2 \times 2$, và tích của hai phép đối xứng có ma trận là tích các ma trận của chúng. @fig:rgal-opening cho thấy sáu ma trận ấy. Cũng sáu phép đối xứng này hoán vị ba đỉnh, nên chúng tác động lên $\mathbb{R}^3$ bằng các ma trận hoán vị $3 \times 3$. Một nhóm có thể tác động bằng ma trận theo bao nhiêu cách, và các tác động ấy cho ta biết gì về nhóm?

::: figure fig:rgal-opening {fig=a8-rgal-opening width=0.95}
Sáu phép đối xứng của tam giác có các đỉnh $1, 2, 3$. Mỗi ô cho thấy phép đối xứng đưa các đỉnh được đánh số tới đâu, cùng ma trận $2 \times 2$ của phép đối xứng trong cơ sở chuẩn. Hàng trên chứa các phép quay $1, r, r^2$, và hàng dưới chứa các phép phản xạ $s_1, s_2, s_3$, trong đó $s_i$ giữ nguyên đỉnh $i$.
:::

Chương này đặt ra ngôn ngữ của cuốn sách. Một biểu diễn của một nhóm $G$ là một đồng cấu từ $G$ vào nhóm các ánh xạ tuyến tính khả nghịch của một không gian vectơ. Ta xem nhiều ví dụ: các ma trận hoán vị, biểu diễn chính quy, các căn của đơn vị cho các nhóm cyclic, hình vuông, các quaternion, và các phép quay của một tứ diện và một hình lập phương. Các ánh xạ đan xen so sánh hai biểu diễn, và các biểu diễn bất khả quy là những biểu diễn không có phần nào nhỏ hơn. Sau đó ta chứng minh rằng một biểu diễn cũng chính là một môđun trên đại số nhóm, để các kết quả của A6 áp dụng được. Ta dựng các biểu diễn mới từ các biểu diễn cũ, tìm các vectơ mà nhóm giữ nguyên, và tìm bằng tay mọi biểu diễn bất khả quy của một vài nhóm nhỏ. Một gói Go dựng một nhóm từ các phần tử sinh của nó và kiểm tra xem các ma trận có xác định một biểu diễn hay không.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một biểu diễn của một nhóm nhỏ dưới dạng ma trận, kiểm tra nó, và đổi cơ sở;
- nêu các biểu diễn tầm thường, biểu diễn dấu, biểu diễn hoán vị, biểu diễn chính quy và biểu diễn chuẩn, cùng các biểu diễn của $C_n$, $D_4$, $Q_8$, $A_4$ và $S_4$ trong chương này;
- quyết định xem một ánh xạ có là ánh xạ đan xen không và một không gian con có là biểu diễn con không, và chứng minh một biểu diễn là bất khả quy;
- chuyển qua lại giữa các biểu diễn của $G$ trên $k$ và các môđun trên $k[G]$, và dùng bổ đề Schur;
- dựng biểu diễn đối ngẫu, tích tensor và biểu diễn trên $\operatorname{Hom}(V, W)$, và tìm các vectơ bất biến và các đặc trưng tuyến tính;
- liệt kê mọi biểu diễn bất khả quy của $C_n$, $C_2 \times C_2$, $S_3$ và $D_4$ trên $\mathbb{C}$.

## Kiến thức cần có

Từ A6, bạn cần [[group-algebra|đại số nhóm]] $k[G]$ và các môđun trên nó (Chương 1), [[dual-module|môđun đối ngẫu]] (Chương 6), và [[simple-module|các môđun đơn]] cùng [[schur-lemma|bổ đề Schur]] (Chương 10). Từ A3, bạn cần [[group-action|tác động nhóm]], quỹ đạo và nhóm con ổn định (Chương 4), [[dihedral-group|các nhóm nhị diện]] (Chương 1), [[quaternion-group|nhóm quaternion]] (Chương 2) và [[commutator-subgroup|nhóm con hoán tử]] (Chương 3). Từ A2, bạn cần [[dual-space|không gian đối ngẫu]] (Chương 3) và [[tensor-product|tích tensor]] cùng [[kronecker-product|tích Kronecker]] (Chương 11).

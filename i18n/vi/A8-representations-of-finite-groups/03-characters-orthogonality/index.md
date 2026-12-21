---
title: "Đặc trưng và các hệ thức trực giao"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/index.md
source_hash: "a8758a03"
translator: agent
reviewed_by: ""
---

Trong Chương 1, mặt phẳng của tam giác cho $S_3$ sáu ma trận, và một cơ sở khác của cùng mặt phẳng ấy cho sáu ma trận khác. @fig:chor-opening cho thấy hai bộ ma trận này. Các hệ số khác nhau, nhưng hai ma trận của mỗi phần tử có cùng vết, và sáu vết là $2, -1, -1, 0, 0, 0$ ở cả hai hàng. Phép đổi cơ sở giữ nguyên vết. Liệu danh sách các vết có đủ để phân biệt hai biểu diễn không?

::: figure fig:chor-opening {fig=a8-chor-opening width=0.95}
Sáu phần tử $1, r, r^2, s_1, s_2, s_3$ của $S_3$ tác động lên mặt phẳng của tam giác. Hàng trên cho ma trận của chúng trong cơ sở chuẩn, trong đó $r$ là phép quay một góc $120^\circ$. Hàng dưới cho ma trận của chúng trong cơ sở $v_1, v_2$ gồm hai vectơ đỉnh. Dưới mỗi cặp là vết chung của chúng.
:::

Chương này trả lời là có, trên $\mathbb{C}$. Đặc trưng của một biểu diễn là hàm $g \mapsto \operatorname{tr}\rho(g)$. Nó không đổi trên các lớp liên hợp, và nó biến tổng trực tiếp, đối ngẫu và tích tensor thành tổng, liên hợp và tích của các hàm. Một tích trong trên các hàm này làm cho các đặc trưng của các biểu diễn bất khả quy trở thành trực chuẩn. Các hệ thức trực giao này là xương sống của chương. Chúng cho bội của mỗi biểu diễn bất khả quy, một phép thử tính bất khả quy, số các biểu diễn bất khả quy, và công thức $|G| = \sum \chi(1)^2$. Bên trong đại số nhóm, cũng những sự kiện ấy xuất hiện dưới dạng các phần tử lũy đẳng tâm và các đặc trưng trung tâm. Một gói Go tính chính xác các tích trong và tách một đặc trưng thành các đặc trưng bất khả quy.

## Mục tiêu

Sau chương này, bạn có thể:

- tính một đặc trưng từ các ma trận, từ các trị riêng, hoặc bằng cách đếm các điểm bất động;
- tìm đặc trưng của tổng trực tiếp, biểu diễn đối ngẫu, tích tensor, không gian các ánh xạ, cùng bình phương đối xứng và bình phương ngoài;
- tính tích trong của các hàm lớp và dùng các hệ thức trực giao;
- tách một biểu diễn thành các biểu diễn bất khả quy nhờ đặc trưng của nó, và kiểm tra tính bất khả quy bằng $\langle \chi, \chi \rangle = 1$;
- đếm các biểu diễn bất khả quy của một nhóm, và dùng $|G| = \sum \chi(1)^2$;
- viết các phần tử lũy đẳng tâm và các đặc trưng trung tâm của $\mathbb{C}[G]$, và nghịch đảo biến đổi Fourier của một nhóm hữu hạn.

## Kiến thức cần có

Từ Chương 1, bạn cần biểu diễn (@def:rgal-representation), ánh xạ đan xen (@def:rgal-intertwining), cùng biểu diễn hoán vị và biểu diễn chính quy (@def:rgal-permutation, @def:rgal-regular). Bạn cũng cần biểu diễn đối ngẫu, tích tensor và đồng nhất thức $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$ (@def:rgal-dual, @def:rgal-tensor, @thm:rgal-hom-invariants). Từ Chương 2, bạn cần định lý Maschke: trên $\mathbb{C}$, mọi biểu diễn của một nhóm hữu hạn là tổng trực tiếp của các biểu diễn bất khả quy. Từ A6, bạn cần [[schur-lemma|bổ đề Schur]] và [[isotypic-component|các thành phần đẳng hình]] (Chương 10), cùng cấu trúc của $\mathbb{C}[G]$ (Chương 11). Từ A3, bạn cần [[conjugacy-class|các lớp liên hợp]] (Chương 4) và các lớp của $S_n$ (Chương 6). Từ A2, bạn cần [[hermitian-inner-product|tích trong Hermite]] (Chương 8) và [[exterior-power|lũy thừa ngoài]] (Chương 12). Từ A1, bạn cần [[trace|vết]] và các ma trận [[diagonalizable|chéo hóa được]].

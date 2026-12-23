---
title: Ghi chú
source: content/A6-modules/11-artin-wedderburn/notes.md
source_hash: "69193d6f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1893, Molien nghiên cứu các hệ thống số siêu phức hữu hạn chiều trên $\mathbb{C}$ [@molien1893]. Ông chỉ ra rằng một hệ đơn, tức một hệ không có ảnh đồng cấu thực sự nào, là một đại số ma trận đầy đủ. Năm 1898, Cartan đạt được cùng các kết quả đó bằng những phương pháp khác, và ông cũng xét cả trường hợp thực [@cartan1898]. Trên $\mathbb{C}$, đây là @cor:artw-closed.

Năm 1908, Wedderburn chứng minh rằng một đại số hữu hạn chiều trên một trường bất kỳ có một iđêan lũy linh lớn nhất, như trong @exr:artw-wedderburn1908. Thương là một tích của các đại số đơn, và mỗi đại số đơn là một đại số ma trận trên một đại số chia [@wedderburn1908]. Năm 1927, Artin thay giả thiết hữu hạn chiều bằng cả hai điều kiện dây chuyền trên các iđêan trái [@artin1927]. Bước đó cho @thm:artw-wedderburn và @thm:artw-artin-wedderburn đối với các vành. Năm 1939, Hopkins chỉ ra rằng điều kiện dây chuyền giảm kéo theo điều kiện dây chuyền tăng [@hopkins1939], nên chỉ điều kiện tối tiểu là đủ. Chứng minh bằng các lũy đẳng trong @lem:artw-brauer theo Brauer. Năm 1965, Rieffel đưa ra chứng minh ngắn của @prop:artw-rieffel [@rieffel1965].

## Đi tiếp từ đây

Chương 12 giới thiệu căn Jacobson $J(R)$. Với một vành Artin trái, nó là iđêan lũy linh lớn nhất, và $R/J(R)$ nửa đơn, điều này mở rộng @exr:artw-wedderburn1908. A8 chứng minh định lý Maschke cho mỗi nhóm hữu hạn và nghiên cứu các nhân tử $M_{n_i}(\mathbb{C})$ của $\mathbb{C}[G]$ bằng các đặc trưng. Ở đó @thm:artw-sum-of-squares trở thành $|G| = \sum \chi_i(1)^2$.

Trong Mathlib [@mathlib2026], `IsSimpleRing` là @def:artw-simple-ring, và thể hiện `IsSimpleRing.matrix` cùng `DivisionRing.isSimpleRing` cho phần đầu của @thm:artw-matrix-simple. `TwoSidedIdeal.orderIsoMatrix` là @prop:artw-matrix-ideals. `IsSimpleRing.tfae` và `IsSimpleRing.isSemisimpleRing_iff_isArtinianRing` chỉ ra rằng một vành đơn là nửa đơn khi và chỉ khi nó là vành Artin. `IsSimpleRing.exists_ringEquiv_matrix_divisionRing` và `IsSimpleRing.exists_ringEquiv_matrix_end_mulOpposite` là @thm:artw-wedderburn. `IsSemisimpleRing.exists_ringEquiv_pi_matrix_divisionRing`, `IsSemisimpleRing.exists_algEquiv_pi_matrix_divisionRing` và `isSemisimpleRing_iff_pi_matrix_divisionRing` là @thm:artw-artin-wedderburn, và `IsSemisimpleRing.exists_algEquiv_pi_matrix_of_isAlgClosed` là @cor:artw-closed. `IsArtinianRing.isSemisimpleRing_of_isReduced` cho phần 2 của @thm:artw-commutative, và `IsArtinianRing.equivPi` viết một vành Artin giao hoán rút gọn thành tích của các trường thặng dư $R/\mathfrak{m}$ của nó. `IsArtinianRing.isSemisimpleRing_iff_jacobson` là một dạng của @thm:artw-no-nilpotent với căn. Định lý Rieffel, bổ đề Brauer, đại số Weyl, @thm:artw-sum-of-squares và @thm:artw-no-nilpotent ở dạng các iđêan trái lũy linh chưa có trong Mathlib.

## Sách khác

[@lam2001] chứng minh định lý Wedderburn và định lý Artin-Wedderburn trong Mục 3, với bổ đề Brauer và nhiều ví dụ. [@andersonfuller1992] xử lý định lý bằng các phương pháp của môđun, với đế và các vành tự đồng cấu của các môđun nửa đơn.

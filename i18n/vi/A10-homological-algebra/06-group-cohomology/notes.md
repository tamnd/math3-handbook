---
title: "Ghi chú"
source: content/A10-homological-algebra/06-group-cohomology/notes.md
source_hash: "e2dccbe9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các bậc thấp có trước định nghĩa. Báo cáo của Hilbert về các trường số đại số có Định lý 90 cho các mở rộng cyclic [@hilbert1897]. Các hệ nhân tử xuất hiện trong công trình của Schur về các biểu diễn xạ ảnh [@schur1904], và Schreier cho cách trình bày có hệ thống đầu tiên về các mở rộng với một hạt nhân cho trước, không nhất thiết abel [@schreier1926]. Brauer dùng các hệ nhân tử để mô tả các đại số đơn tâm [@brauer1929]. Baer thấy rằng có thể cộng các lớp mở rộng với hạt nhân abel mà không cần chọn các hệ nhân tử [@baer1934].

Các bậc cao hơn đến từ tôpô. Hopf chỉ ra rằng nhóm cơ bản của một không gian xác định thương của nhóm đồng điều thứ hai của nó theo các lớp của các ánh xạ từ một mặt cầu, và cho một công thức cho thương này [@hopf1942a]. Việc tìm một phát biểu tương tự ở mọi bậc dẫn đến đồng điều của một nhóm. Eilenberg và Mac Lane công bố định nghĩa năm 1943, còn Freudenthal, Hopf và Eckmann tìm ra nó một cách độc lập vào khoảng cùng thời gian. Bài đầu tiên trong một loạt bài của Eilenberg và Mac Lane [@eilenbergmaclane1947] trình bày lý thuyết tổng quát. Hochschild đặt tên cho đối đồng điều Galois năm 1950. Bổ đề Shapiro được in lần đầu trong một bài của Hochschild và Nakayama năm 1952. Lang và Tate viết về các nhóm profinite và các đối xích liên tục năm 1958. Chúng tôi theo [@weibel1999] trong phần lịch sử này.

## Đi tiếp từ đây

Chương 7 lặp lại chương trình này cho các đại số Lie và cho các đại số kết hợp. Ở đó nhóm thứ nhất cũng gồm các phép suy dẫn modulo các phép suy dẫn trong, và nhóm thứ hai gồm các mở rộng. Chương 10 có dãy phổ Hochschild-Serre, so sánh một nhóm với một nhóm con chuẩn tắc và nhóm thương của nó. Ở các bậc thấp, nó bổ sung các ánh xạ hạn chế của @sec:grco-subgroups thành một dãy khớp. A8 (Biểu diễn của nhóm hữu hạn) gặp $H^2(G, \mathbb{C}^\times)$ trong các biểu diễn xạ ảnh của $G$. Cuốn sách đang được lên kế hoạch T6 (Lý thuyết trường các lớp) chứng minh hai kết quả về $\operatorname{Br}(\mathbb{Q}_p)$ và $\operatorname{Br}(\mathbb{Q})$ mà @sec:grco-brauer phát biểu.

Mathlib [@mathlib2026] có `groupCohomology` và giải thức bar `Rep.barComplex`. Các nhóm của một nhóm cyclic là `Rep.FiniteCyclicGroup.groupCohomologyIsoEven` và `groupCohomologyIsoOdd`, và bổ đề Shapiro là `groupCohomology.coindIso`. Định lý 90 là `groupCohomology.isMulCoboundary₁_of_isMulCocycle₁_of_aut_to_units`, và tài liệu của Mathlib gọi nó là dạng tổng quát của Noether. Các mở rộng là cấu trúc `GroupExtension`, với `GroupExtension.Splitting` cho các phần bù. Nhóm Brauer được định nghĩa là `BrauerGroup`.

## Sách khác

[@brown1982] là một cuốn sách về đối đồng điều của nhóm cho người đọc biết một ít tôpô, và các nhóm trong đó thường là vô hạn. [@serre1979] trình bày các nhóm hữu hạn, đối đồng điều Galois và nhóm Brauer trên đường đến lý thuyết trường các lớp địa phương. [@neukirchschmidtwingberg2008] làm việc với các nhóm profinite ngay từ đầu.

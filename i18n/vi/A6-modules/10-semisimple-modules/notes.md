---
title: Ghi chú
source: content/A6-modules/10-semisimple-modules/notes.md
source_hash: "64b3740a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1899, Maschke chứng minh rằng một nhóm hữu hạn các phép thế tuyến tính với hệ số phức giữ cố định một không gian con thì cũng giữ cố định một phần bù của nó [@maschke1899]. Bài báo năm 1898 của ông chứng minh một trường hợp riêng của kết quả này [@maschke1898]. Năm 1905, Schur đưa ra một nền tảng mới cho lý thuyết đặc trưng của nhóm hữu hạn [@schur1905]. Bước đầu tiên của nó là bổ đề của @thm:ssm-schur, phát biểu cho ma trận: một ma trận đan xen hai biểu diễn bất khả quy thì bằng $0$ hoặc khả nghịch.

Năm 1908, Wedderburn nghiên cứu các đại số hữu hạn chiều trên một trường bất kỳ [@wedderburn1908]. Ông chứng minh rằng một đại số không có iđêan lũy linh là tích của các đại số ma trận trên các đại số chia, đó là điều ngược lại của @prop:ssm-matrix-ring cho các đại số. Năm 1929, Noether viết lại lý thuyết bằng ngôn ngữ môđun [@noether1929]. Một biểu diễn trở thành một môđun trên đại số nhóm, và tính hoàn toàn khả quy trở thành tính nửa đơn của @thm:ssm-equivalent.

## Đi tiếp từ đây

Chương 11 chứng minh định lý Artin-Wedderburn: một vành nửa đơn là tích hữu hạn của các vành ma trận trên các vành chia. Chương 12 giới thiệu căn Jacobson, đại lượng đo một vành cách tính nửa đơn bao xa. A8 chứng minh định lý Maschke cho mọi nhóm hữu hạn, và phân tích các biểu diễn trên $\mathbb{C}$ nhờ các đặc trưng. Khi đó @prop:ssm-schur-closed là bước chính trong chứng minh tính trực giao của các đặc trưng.

Trong Mathlib [@mathlib2026], `IsSimpleModule` là @def:ssm-simple-module, và `IsSemisimpleModule` là @def:ssm-semisimple-module ở dạng phần bù, phần 3 của @thm:ssm-equivalent. `sSup_simples_eq_top_iff_isSemisimpleModule` là sự tương đương với phần 1, và `isSemisimpleModule_of_isSemisimpleModule_submodule` chứng minh rằng một tổng của các môđun con nửa đơn là nửa đơn. `LinearMap.bijective_or_eq_zero` và `LinearMap.bijective_of_ne_zero` là @thm:ssm-schur, và thể hiện `Module.End.instDivisionRing` làm cho $\operatorname{End}_R(S)$ thành một vành chia. `Module.End.IsSemisimple` là một toán tử nửa đơn, được định nghĩa là một môđun nửa đơn trên vành đa thức. `Module.End.IsSemisimple.minpoly_squarefree` và `Module.End.isSemisimple_of_squarefree_aeval_eq_zero` cho hai chiều của @thm:ssm-operator. `isotypicComponent` là @def:ssm-isotypic. `IsSemisimpleRing` là @def:ssm-semisimple-ring, `IsSemisimpleRing.isSemisimpleModule` và `Module.projective_of_isSemisimpleRing` cho phần 2 và phần 3 của @thm:ssm-ring-modules, và `MonoidAlgebra.Submodule.exists_isCompl` là định lý Maschke. Tệp `Mathlib/RepresentationTheory/Maschke.lean` cũng cho các thể hiện `IsSemisimpleModule k[G] V` và `IsSemisimpleRing k[G]` dưới giả thiết `[NeZero (Nat.card G : k)]`. Chúng cho nửa “nếu” của phần 1 và phần 2 của @thm:ssm-cyclic-group. Chỉ có điều ngược lại của phần 1 và phân tích trên $\mathbb{Q}$ của phần 3 là mới.

## Sách khác

[@lam2001] trình bày các môđun và vành nửa đơn cùng với bổ đề Schur, và chứng minh định lý Maschke ở (6.1) trong Section 6. [@andersonfuller1992] trình bày các môđun nửa đơn, đế và các thành phần đẳng hình.

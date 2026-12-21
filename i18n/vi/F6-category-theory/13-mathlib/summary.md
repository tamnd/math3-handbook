---
title: Tóm tắt
source: content/F6-category-theory/13-mathlib/summary.md
source_hash: "01699c87"
translator: agent
reviewed_by: ""
---

- Một phạm trù trong Mathlib là một thể hiện của `Category.{v} C` với `C : Type u`, có các cấu xạ `X ⟶ Y : Type v` (@def:ctml-category). Nó có các cấu xạ đồng nhất `𝟙 X` và các hợp thành `f ≫ g`, viết theo thứ tự của các mũi tên. Các phạm trù nhỏ có `v = u`, còn các phạm trù lớn, chẳng hạn `Type u`, có các vật ở cao hơn một vũ trụ.
- Một tiền thứ tự là một phạm trù mỏng, nhờ `homOfLE` và `leOfHom` (@prop:ctml-preorder-thin). Một vị nhóm cho `SingleObj M`, và phạm trù đối là `Cᵒᵖ`, với `op` và `unop`.
- Nhóm, vành, môđun và không gian lập thành các phạm trù đóng gói như `GrpCat`, `RingCat`, `ModuleCat R` và `TopCat`, có các vật gói một kiểu cùng một thể hiện và các cấu xạ bọc một đồng cấu (@def:ctml-bundled). Lớp `ConcreteCategory` cho `f.hom` và hàm tử `forget`.
- Hàm tử và phép biến đổi tự nhiên là các cấu trúc. Tactic `cat_disch` mặc định chứng minh các tiên đề của chúng, với các bổ đề cho `simp` là `Category.assoc`, `Functor.map_comp` và các bổ đề `_assoc` do `@[reassoc]` tạo ra.
- Một nón giới hạn mang dữ liệu `IsLimit`, còn `HasLimit F` là một mệnh đề, từ đó `limit F` được chọn (@def:ctml-has-limit). Giới hạn của các kiểu là các kiểu của các lát cắt, nhờ `Types.limitCone` (@prop:ctml-types-limits).
- Một phép liên hợp là một cấu trúc với một đơn vị, một đối đơn vị và các đẳng thức tam giác. Phép liên hợp nhóm tự do là `GrpCat.adj` (@thm:ctml-free-group-adjunction), bổ đề Yoneda là `yonedaEquiv` (@thm:ctml-yoneda), và định lý hàm tử liên hợp tổng quát còn đòi hỏi thêm rằng `D` nhỏ địa phương.
- Thư mục `Mathlib/CategoryTheory` chứa $1140$ tệp ở phiên bản Mathlib mà cuốn sách dùng. Các tên của Chương 8 đến 12 nằm trong `Monad`, `Preadditive`, `Abelian`, `Monoidal`, `Functor/KanExtension`, `Sites` và `Mathlib/Topology/Sheaves`.
- Một ánh xạ đơn điệu là một hàm tử nhờ `Monotone.functor` (@prop:ctml-functor-monotone), và một liên thông Galois là một phép liên hợp nhờ `GaloisConnection.adjunction` (@thm:ctml-galois-adjunction). Các đẳng thức tam giác của nó đúng nhờ `Subsingleton.elim`.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f \gg g$ | hợp thành của hai cấu xạ của một phạm trù theo thứ tự của các mũi tên, trước là cấu xạ bên trái rồi đến cấu xạ bên phải | @sec:ctml-categories |

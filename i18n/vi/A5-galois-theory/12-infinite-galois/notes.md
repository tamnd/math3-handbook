---
title: Ghi chú
source: content/A5-galois-theory/12-infinite-galois/notes.md
source_hash: "3ebbb782"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1910, Steinitz [@steinitz1910] dựng bao đóng đại số của mọi trường, và mô tả các mở rộng đại số của $\mathbb{F}_p$ bằng các số ngày nay mang tên ông (@exr:igal-steinitz). Với các mở rộng vô hạn, định lý cơ bản sai nếu phát biểu như cũ, vì quá nhiều nhóm con có cùng trường cố định. Năm 1928, Krull [@krull1928] sửa lại định lý đó. Ông trang bị cho nhóm Galois tôpô của @def:igal-krull và chứng minh rằng các nhóm con đóng tương ứng với các trường trung gian.

Các số nguyên $p$-adic ra đời sớm hơn. Hensel đưa chúng vào khoảng năm 1897 để nghiên cứu các số modulo mọi lũy thừa của $p$ cùng một lúc. Phép làm đầy profinite $\widehat{\mathbb{Z}}$ và khái niệm tổng quát về nhóm profinite xuất hiện muộn hơn, cùng với đối đồng điều Galois của những năm 1950. Năm 1853, Kronecker [@kronecker1853] phát biểu rằng các mở rộng abel của $\mathbb{Q}$ nằm trong các trường chia đường tròn, và năm 1886, Weber [@weber1886] công bố một chứng minh. Trong ngôn ngữ của chương này, $\operatorname{Gal}(\mathbb{Q}^{\mathrm{ab}}/\mathbb{Q}) \cong \widehat{\mathbb{Z}}^\times$.

## Đi tiếp về đâu

T2 Lý thuyết số đại số nghiên cứu nhóm Galois tuyệt đối của một trường số qua các phần tử Frobenius của nó, định lý Chebotarev và lý thuyết trường lớp, lý thuyết mô tả thương abel của nhóm đó. T4 Đường cong eliptic cho $G_{\mathbb{Q}}$ tác động lên các điểm có cấp hữu hạn của một đường cong eliptic, một đồng cấu vào $\operatorname{GL}_2(\mathbb{Z}_\ell)$. Các số nguyên $p$-adic trở lại trong N3 như hình cầu đơn vị đóng của $\mathbb{Q}_p$.

Gói `profinite` kiểm tra các con số của chương: họ `Odd`, các lũy thừa mà `Match` tìm được, các số đếm `CountIrreducible` và các cấp `FrobOrder` và `Order`. Trong Mathlib [@mathlib2026], `krullTopology` là tôpô của @def:igal-krull, và `krullTopology_t2` nói rằng tôpô đó tách các điểm. `InfiniteGalois.IntermediateFieldEquivClosedSubgroup` là @thm:igal-fundamental cho mọi mở rộng Galois. Hai nửa của nó là `InfiniteGalois.fixedField_fixingSubgroup` và `InfiniteGalois.fixingSubgroup_fixedField`. `InfiniteGalois.isOpen_iff_finite` là phần 3, và `InfiniteGalois.normal_iff_isGalois` là phần 4. `InfiniteGalois.mulEquivToLimit` là @thm:igal-galois-limit, và `InfiniteGalois.profiniteGalGrp` biến nhóm Galois thành một `ProfiniteGrp`. `Field.absoluteGaloisGroup` là $\operatorname{Aut}(\overline{K}/K)$, đẳng cấu với $G_K$ qua phép thu hẹp, và `PadicInt` là $\mathbb{Z}_p$.

## Sách khác

[@dummitfoote2004, Section 14.9] trình bày các nhóm Galois vô hạn và tôpô Krull, với $\overline{\mathbb{F}}_p$ và các tháp chia đường tròn làm ví dụ. Neukirch [@neukirch1999, Chapter IV, Section 1] phát biểu định lý cơ bản cho các mở rộng vô hạn và dùng nó cho lý thuyết trường lớp. Ribes và Zalesskii [@ribeszalesskii2010] là tài liệu tham khảo về các nhóm profinite, các nhóm con đóng của chúng và các trình bày của chúng.

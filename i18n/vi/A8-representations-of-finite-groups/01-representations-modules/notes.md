---
title: "Ghi chú"
source: content/A8-representations-of-finite-groups/01-representations-modules/notes.md
source_hash: "39addfc9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lý thuyết biểu diễn bắt đầu từ một định thức. Dedekind lấy ma trận của biểu diễn chính quy, với một biến $x_g$ cho mỗi phần tử, và nghiên cứu cách định thức của nó phân tích thành nhân tử. Ông kể với Frobenius về điều này trong các lá thư năm 1896 [@hawkins1971]. Được định thức này dẫn dắt, Frobenius định nghĩa các đặc trưng của một nhóm hữu hạn ngay trong năm đó, từ các hằng số của tích các lớp của nhóm, và chứng minh tính trực giao của chúng [@frobenius1896b]. Một bài báo thứ hai năm 1896 gắn các đặc trưng với các nhân tử của định thức. Mãi đến năm sau ông mới mô tả các đặc trưng như vết của các biểu diễn ma trận. Cuốn sách năm 1897 của Burnside [@burnside1897] trình bày lý thuyết nhóm hữu hạn trước khi có đặc trưng. Lần tái bản thứ hai năm 1911 [@burnside1911] bổ sung biểu diễn và đặc trưng, và dùng chúng để chứng minh các kết quả về chính các nhóm. Năm 1905, Schur xây dựng lại lý thuyết từ bổ đề của ông [@schur1905], như trong @exr:rgal-schur1905. Năm 1929, Noether biến các biểu diễn thành môđun trên đại số nhóm [@noether1929], và đó là @thm:rgal-modules.

## Đi tiếp từ đây

Chương 2 chứng minh định lý Maschke: trên $\mathbb{C}$, và trên mọi trường có đặc số không chia hết $|G|$, mỗi biểu diễn con có một phần bù bất biến, nên mỗi biểu diễn là một tổng của các biểu diễn bất khả quy. Phép trượt của @sec:rgal-small cho thấy vì sao cần điều kiện về đặc số. Chương 3 biến các vết của @sec:rgal-opening thành các đặc trưng và chứng minh rằng chúng quyết định sự tương đương trên $\mathbb{C}$. Công cụ đầu tiên của nó là phép lấy trung bình của @exr:rgal-schur1905.

Trong Mathlib [@mathlib2026], một biểu diễn là `Representation k G V`, một đồng cấu vị nhóm `G →* (V →ₗ[k] V)`. Các ánh xạ đan xen là `Representation.IntertwiningMap`. Bộ từ điển của @thm:rgal-modules là `Representation.asModule` cùng với `Representation.ofModule`, và tính bất khả quy là `Representation.IsIrreducible`, với `Representation.irreducible_iff_isSimpleModule_asModule`. @thm:rgal-abelian-degree-one là `Representation.IsIrreducible.finrank_eq_one_of_isMulCommutative`. Biểu diễn hoán vị là `Representation.ofMulAction`, biểu diễn đối ngẫu là `Representation.dual`, tích tensor là `Representation.tprod`, và các bất biến là `Representation.invariants`. Với @thm:rgal-hom-invariants, Mathlib có `Representation.linHom` và `Representation.invariantsEquivIntertwiningMap`. @prop:rgal-linear-abelianization chưa có trong Mathlib ở dạng này.

## Sách khác

[@serre1977, Chapter 1] trình bày biểu diễn, biểu diễn con, biểu diễn bất khả quy và tích tensor trong vài trang, và Mục 6.1 của cùng cuốn sách xem biểu diễn như môđun. [@fultonharris1991, Lecture 1] bắt đầu với cùng các định nghĩa và tìm các biểu diễn của các nhóm abel và của $S_3$, như trong @sec:rgal-small. [@jamesliebeck2001, Chapters 3 to 9] đi chậm từ biểu diễn nhóm tới $FG$-môđun, đại số nhóm, đồng cấu, định lý Maschke và bổ đề Schur, với nhiều ví dụ giải sẵn.

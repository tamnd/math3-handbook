---
title: Ghi chú
source: content/A6-modules/06-hom-adjunction/notes.md
source_hash: "bf96681a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Frobenius đưa ra các đặc trưng cảm sinh năm 1898, và ông chứng minh luật thuận nghịch của @prop:hadj-frobenius-reciprocity bằng ngôn ngữ đặc trưng [@frobenius1898]. Năm 1910, ông tìm ra số chiều của không gian các ma trận giao hoán với một ma trận cho trước, từ các ước sơ cấp của nó [@frobenius1910]. Đây là phép đếm của @eq:hadj-commutant và @exr:hadj-frobenius1910. Eilenberg và Mac Lane định nghĩa hàm tử và phép biến đổi tự nhiên năm 1945, để giải thích vì sao ánh xạ $V \to V^{**}$ là tự nhiên còn $V \cong V^*$ thì không [@eilenbergmaclane1945]. Các ví dụ của họ có cả các nhóm các đặc trưng. Với một nhóm hữu hạn $A$, nhóm các đặc trưng là nhóm $\operatorname{Hom}(A, \mathbb{Q}/\mathbb{Z})$ của @exr:hadj-pontryagin. Kan định nghĩa hàm tử liên hợp năm 1958, với tích tensor và Hom của các nhóm abel là ví dụ đầu tiên [@kan1958]. Sau bài báo của ông, các kết quả như @thm:hadj-scalars và luật thuận nghịch Frobenius trở thành các trường hợp của cùng một ý tưởng.

## Đi tiếp từ đây

Chương 7 nghiên cứu các môđun làm cho các hàm tử này khớp: $P$ là xạ ảnh khi $\operatorname{Hom}(P, -)$ khớp, $E$ là nội xạ khi $\operatorname{Hom}(-, E)$ khớp, và $N$ là phẳng khi $- \otimes N$ khớp. Phép liên hợp nối hai tính chất cuối: $\operatorname{Hom}(N, \mathbb{Q}/\mathbb{Z})$ là nội xạ khi và chỉ khi $N$ phẳng. A8 dùng môđun cảm sinh và luật thuận nghịch Frobenius để dựng các đặc trưng của một nhóm hữu hạn từ các đặc trưng của các nhóm con của nó. Các nhóm $\operatorname{Ext}$ của đại số đồng điều đo mức độ $\operatorname{Hom}$ không khớp.

Trong Mathlib [@mathlib2026], `Module.Dual R M` là môđun đối ngẫu của @def:hadj-dual-module, `Module.Dual.eval` là ánh xạ $\mathrm{ev}$, và `Module.evalEquiv` là đẳng cấu trong phần 2 của @prop:hadj-double-dual. `dualTensorHom` là ánh xạ $\theta$ của @thm:hadj-dual-tensor, và `dualTensorHomEquiv` là đẳng cấu khi $M$ xạ ảnh hữu hạn sinh. Với $R$ giao hoán, `TensorProduct.lift.equiv`, `TensorProduct.curry` và `TensorProduct.uncurry` cho @thm:hadj-adjunction. `ModuleCat.extendRestrictScalarsAdj` là @thm:hadj-scalars cho các vành giao hoán, và `Rep.indResAdjunction` là @prop:hadj-frobenius-reciprocity. `LinearMap.exact_lcomp_of_exact_of_surjective` là một phần của @thm:hadj-left-exact. @thm:hadj-commuting-dimension không có trong Mathlib.

## Sách khác

[@dummitfoote2004, Section 10.5] trình bày Hom, tính khớp trái và môđun xạ ảnh với nhiều ví dụ trên $\mathbb{Z}$. [@lang2002, Chapter XVI] đưa ra phép liên hợp tensor-Hom trên một vành giao hoán, và [@lang2002, Chapter III] đưa ra môđun đối ngẫu. [@lam1999, Sections 2 and 3] nghiên cứu môđun xạ ảnh và môđun nội xạ, với tính khớp của Hom là công cụ chính.

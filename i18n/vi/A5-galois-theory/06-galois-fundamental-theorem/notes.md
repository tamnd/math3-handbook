---
title: Ghi chú
source: content/A5-galois-theory/06-galois-fundamental-theorem/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

Galois viết bản luận văn chứa định lý này vào năm 1830 và 1831, và nó được in năm 1846, mười bốn năm sau khi ông mất [@galois1846]. Ông làm việc với nhóm của một phương trình như một tập các hoán vị của các nghiệm của nó, tức là các hoán vị chấp nhận được của @exr:ftgt-galois1846. Mệnh đề thứ nhất của ông nói rằng một hàm hữu tỉ của các nghiệm có giá trị không đổi dưới nhóm thì hữu tỉ trên trường cơ sở, và ngược lại. Đó là điều kiện (d) của @thm:ftgt-galois-equiv. Việc ông ghép thêm một nghiệm của một phương trình phụ, và cách nhóm thu nhỏ lại thành một nhóm con, là nửa đầu của @thm:ftgt-fundamental. Ông không có khái niệm trường hay nhóm thương, và ông không phát biểu tương ứng như một song ánh.

Dedekind viết lại lý thuyết bằng ngôn ngữ của các trường và các tự đẳng cấu của chúng. Phụ lục XI của ông cho các bài giảng về lý thuyết số của Dirichlet [@dedekind1894] xem nhóm của một trường chuẩn tắc trên một trường con như một nhóm các ánh xạ. Phụ lục chứng minh tính độc lập của các đồng cấu trường phân biệt, tức là @thm:ftgt-dedekind. Các bài giảng ở Notre Dame của Artin [@artin1944] cho dạng trình bày của chương này. Ông xuất phát từ một nhóm hữu hạn các tự đẳng cấu, chứng minh $[L : L^H] = \lvert H\rvert$ bằng đại số tuyến tính (@thm:ftgt-artin), và suy ra tương ứng mà không dùng phần tử nguyên thủy. Chứng minh định lý cơ bản của đại số ở @sec:ftgt-consequences, bằng định lý Sylow và sự không tồn tại mở rộng bậc hai của $\mathbb{C}$, cũng là của Artin.

Kleiner [@kleiner2007] theo dõi chặng đường từ Lagrange và Galois đến Dedekind và Artin, còn Tignol [@tignol2016] đọc kỹ luận văn của Galois, với các lập luận cho các mệnh đề của ông trong ngôn ngữ hiện đại.

## Đi tiếp về đâu

Chương 7 áp dụng tương ứng cho các trường chia đường tròn. $\operatorname{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q}) \cong (\mathbb{Z}/n)^\times$, và các trường con của $\mathbb{Q}(\zeta_7)$ ở @fig:ftgt-zeta7-preview là trường hợp đầu tiên. Chương 8 dùng @thm:ftgt-dedekind để chứng minh rằng một mở rộng cyclic của một trường có đủ căn của đơn vị được sinh bởi một căn thức. Chương đó kết hợp điều này với phần 3 của @thm:ftgt-fundamental để chứng minh tiêu chuẩn của Galois cho tính giải được bằng căn thức, và Chương 9 áp dụng tiêu chuẩn đó cho phương trình bậc năm. Chương 10 tính nhóm của một đa thức cho trước như một nhóm hoán vị của các nghiệm của nó, bắt đầu từ @prop:ftgt-transitive.

Gói `galois` tìm dàn các nhóm con của một nhóm hoán vị nhỏ và một phần tử sinh của mỗi trường cố định bằng các tổng quỹ đạo. Trong Mathlib [@mathlib2026], các tự đẳng cấu của $L/K$ là `L ≃ₐ[K] L`, xây dựng trên `AlgEquiv`, và nhóm của một đa thức là `Polynomial.Gal`, nhóm này tác động trung thành lên các nghiệm theo `Polynomial.Gal.galActionHom_injective`. Tác động là bắc cầu với một đa thức bất khả quy theo `Polynomial.Gal.galAction_isPretransitive`. Các trường cố định là `IntermediateField.fixedField`, và @thm:ftgt-dedekind là `linearIndependent_monoidHom`. @thm:ftgt-artin là `FixedPoints.finrank_eq_card`. Các mở rộng Galois là lớp `IsGalois`, và `IsGalois.tfae` liệt kê các điều kiện tương đương của @thm:ftgt-galois-equiv. Tương ứng của @thm:ftgt-fundamental là `IsGalois.intermediateFieldEquivSubgroup`, với hai luật nghịch đảo `IsGalois.fixedField_fixingSubgroup` và `IntermediateField.fixingSubgroup_fixedField`, chỉ số `IntermediateField.finrank_eq_fixingSubgroup_index`, và nhóm thương `IsGalois.normalAutEquivQuotient`. Định lý cơ bản của đại số là `Complex.isAlgClosed`, được chứng minh trong Mathlib bằng giải tích.

## Sách khác

[@dummitfoote2004, Section 14.1] định nghĩa nhóm tự đẳng cấu của một mở rộng và các trường cố định. Mục 14.2 chứng minh định lý cơ bản với các ví dụ $\mathbb{Q}(\sqrt 2, \sqrt 3)$, $\mathbb{Q}(\sqrt[3]{2}, \omega)$ và trường phân rã của $x^4 - 2$. Mục 14.4 bổ sung các mở rộng hợp thành, và Mục 14.6 tính nhóm của các đa thức bậc ba và bậc bốn.

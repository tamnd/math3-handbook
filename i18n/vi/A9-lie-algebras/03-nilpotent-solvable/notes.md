---
title: "Ghi chú"
source: content/A9-lie-algebras/03-nilpotent-solvable/notes.md
source_hash: "db6a09e4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lie nghiên cứu các nhóm biến đổi qua các phép biến đổi vô cùng bé của chúng, là các trường vectơ mà ngày nay một đại số Lie mô tả. Tập đầu tiên của bộ chuyên luận ông viết cùng Engel ra đời năm 1888 [@lie1888]. Lie gọi một nhóm là khả tích khi nó có một dãy nhóm con làm cho các phương trình vi phân tương ứng giải được bằng cầu phương. Các nhóm này là các nhóm giải được của chương này. Lie chỉ ra rằng một nhóm như thế gồm các phép biến đổi phức có thể đưa về dạng tam giác, chính là nội dung của @thm:nsol-lie và @cor:nsol-triangular. Ông cũng tìm ra rằng các đại số Lie gồm các trường vectơ trên đường thẳng có số chiều nhiều nhất $3$, kết quả của @exr:nsol-vector-fields [@hawkins2000].

Killing bắt đầu phép phân loại các đại số Lie đơn trên $\mathbb{C}$ của ông vào năm 1888 [@killing1888]. Ông làm việc với iđêan giải được lớn nhất của một đại số, khởi đầu của căn và của các đại số nửa đơn trong @sec:nsol-semisimple. Engel phác thảo một chứng minh của @thm:nsol-engel trong một bức thư gửi Killing vào tháng 7 năm 1890, và học trò Umlauf của ông công bố một chứng minh đầy đủ trong luận án năm 1891 [@hawkins2000].

Jacobson đưa định lý Engel về dạng tổng quát của nó, cho các tập đóng yếu gồm các ánh xạ lũy linh [@jacobson1962, Chapter II]. @exr:nsol-weakly-closed theo chứng minh của ông.

## Đi tiếp từ đây

Chương 4 cho các tiêu chuẩn Cartan, kiểm tra tính giải được và tính nửa đơn bằng dạng vết $\operatorname{tr}(xy)$. Một trong số đó nói rằng, trong đặc số $0$, $L$ nửa đơn khi và chỉ khi dạng Killing của nó không suy biến, và chứng minh dùng @prop:nsol-no-abelian. Chương 4 cũng chỉ ra rằng mỗi đại số nửa đơn là một tổng trực tiếp của các iđêan đơn. Chương 5 chứng minh định lý Weyl về tính hoàn toàn khả quy và trở lại với định lý Levi. Chương 6 dựng các đại số con Cartan. Chúng là các đại số con lũy linh, nên định lý Engel và các không gian trọng của định lý Lie xuất hiện ở đó.

Trong Mathlib [@mathlib2026] hai dãy là `LieAlgebra.derivedSeries` và `LieModule.lowerCentralSeries`. Các đại số giải được và lũy linh là `LieAlgebra.IsSolvable` và `LieRing.IsNilpotent`, và căn là `LieAlgebra.radical`. @lem:nsol-ad-of-nilpotent là `LieAlgebra.isNilpotent_ad_of_isNilpotent`, và @thm:nsol-engel là `LieAlgebra.isNilpotent_iff_forall`. @thm:nsol-lie là `LieModule.exists_nontrivial_weightSpace_of_isSolvable`. Các đại số nửa đơn theo nghĩa của chương này là `LieAlgebra.HasTrivialRadical`, còn `LieAlgebra.IsSemisimple` là dạng của Chương 4, một tổng các iđêan đơn. Ngoài ra @prop:nsol-no-abelian là `LieAlgebra.hasTrivialRadical_iff_no_abelian_ideals`. @prop:nsol-char-p và @prop:nsol-dim-three chưa có trong Mathlib.

## Sách khác

[@humphreys1972, Chapters I and II] trình bày các đại số giải được và lũy linh và chứng minh các định lý Engel và Lie trong các Mục 3 và 4, với cùng phép quy nạp như chương này. [@erdmannwildon2006] phân loại các đại số có số chiều nhỏ trong Chương 3, trình bày các đại số giải được và lũy linh trong Chương 4, và chứng minh các định lý Engel và Lie trong Chương 6. [@jacobson1962, Chapter II] trình bày cùng các kết quả ấy trên một trường bất kỳ, với định lý Engel cho các tập đóng yếu.

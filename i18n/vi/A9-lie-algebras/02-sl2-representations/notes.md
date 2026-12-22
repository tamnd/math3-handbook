---
title: "Ghi chú"
source: content/A9-lie-algebras/02-sl2-representations/notes.md
source_hash: "f8eb053a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các môđun $V(m)$ có trước các đại số Lie. Trong thế kỷ 19 lý thuyết bất biến nghiên cứu các dạng nhị phân, tức các đa thức thuần nhất bậc $m$ theo $x$ và $y$, dưới các phép đổi biến tuyến tính. Sylvester chứng minh định lý của Mục 2.9 bằng ngôn ngữ này năm 1878 [@sylvester1878b]. Chứng minh bằng một tác động của $\mathfrak{sl}_2$ lên các phân hoạch là của Stanley [@stanley1980], và Proctor viết một phiên bản chỉ dùng đại số tuyến tính [@proctor1982].

Trong cơ học lượng tử cũng chính các môđun này mô tả spin và mômen động lượng. Ở đó $e$ và $f$ là các toán tử bậc thang, $\tfrac12 c$ là bình phương của mômen động lượng toàn phần, và @thm:sltw-clebsch-gordan là quy tắc cộng hai mômen động lượng [@hall2015]. @exr:sltw-spin thực hiện việc chuyển ngôn ngữ này.

## Đi tiếp từ đây

Chương 5 định nghĩa toán tử $c$ cho mọi đại số Lie nửa đơn và chứng minh rằng các môđun hữu hạn chiều của nó là nửa đơn. Chương 6 tìm một bộ ba sl2 cho mỗi nghiệm. Khi đó các số nguyên của Mục 2.4 trở thành các phần tử của ma trận Cartan. Chương 11 phân loại các môđun bất khả quy của mọi đại số Lie nửa đơn bằng các trọng cao nhất, với $V(m)$ là trường hợp đầu tiên.

Trong Mathlib [@mathlib2026] một bộ ba sl2 là `IsSl2Triple`, và một vectơ nguyên thủy là `IsSl2Triple.HasPrimitiveVectorWith`. @prop:sltw-primitive-exists là `IsSl2Triple.exists_hasPrimitiveVectorWith`. Trọng nguyên trong @thm:sltw-classification là `IsSl2Triple.HasPrimitiveVectorWith.exists_nat`. Danh sách các môđun bất khả quy, @thm:sltw-clebsch-gordan và @prop:sltw-c-scalar chưa có trong Mathlib.

## Sách khác

[@fultonharris1991] trình bày $\mathfrak{sl}_2(\mathbb{C})$ trong Lecture 11, với nhiều phân tích của các lũy thừa tensor và lũy thừa đối xứng, và dùng nó làm mẫu cho $\mathfrak{sl}_3$. [@humphreys1972, Section 7] đưa ra phân loại sau định lý tổng quát về các môđun nửa đơn. [@erdmannwildon2006] dựng các môđun từ các đa thức, như chương này. [@hall2015] trình bày cùng lý thuyết với các nhóm $SU(2)$ và $SO(3)$.

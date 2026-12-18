---
title: Ghi chú
source: content/A6-modules/02-exact-sequences/notes.md
source_hash: "e136072e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Dãy khớp đến từ tôpô. Đầu những năm 1940, Hurewicz đã dùng các dãy nhóm đồng điều và nhóm đồng luân trong đó mỗi ảnh là hạt nhân kế tiếp, và năm 1947 Kelley và Pitcher gọi chúng là *khớp*. Trong cuốn sách năm 1952 của mình, Eilenberg và Steenrod lấy dãy khớp dài của một cặp làm một trong các tiên đề của đồng điều. Bổ đề năm và phép săn biểu đồ trở thành công cụ hằng ngày của tôpô đại số. Sau đó Cartan và Eilenberg xây dựng đại số đồng điều cho môđun trên một vành bất kỳ [@cartaneilenberg1956]. Cuốn sách của họ đưa ra đồng cấu nối, dãy khớp dài của @thm:exsq-long-exact, và lý thuyết hàm tử dẫn xuất mà A10 sẽ phát triển.

Mở rộng có lịch sử lâu hơn. Năm 1934, Baer nghiên cứu các mở rộng của nhóm và định nghĩa tổng của hai mở rộng của nhóm abel, phép tổng ngày nay mang tên ông [@baer1934]. Cuốn *Homology* của Mac Lane [@maclane1963] đưa ra nhóm các lớp mở rộng môđun và chứng minh rằng đó chính là nhóm Ext thứ nhất. Cuốn sách này cũng phát biểu các bổ đề của chương này ở một dạng đúng trong mọi phạm trù abel, trong đó có bổ đề $3 \times 3$ của @exr:exsq-three-by-three.

## Đi tiếp từ đây

Chương 3 dùng bổ đề chẻ ra để mô tả môđun xạ ảnh, và các Chương 5 và 6 hỏi những dãy khớp nào vẫn còn khớp sau khi lấy tích tensor hoặc lấy $\operatorname{Hom}$. Chương 9 dùng dãy khớp ngắn để định nghĩa độ dài của một môđun, và độ dài cộng lại dọc theo các dãy này, giống như cấp nhân lại dọc theo chúng trong @lem:exsq-alternating-product. A10 biến các lớp của @prop:exsq-zp-extensions thành nhóm $\operatorname{Ext}^1$, và G5 tính đồng điều của các không gian bằng @alg:exsq-homology.

Trong Mathlib [@mathlib2026], `Function.Exact f g` nói rằng miền giá trị của `f` là hạt nhân của `g`, và `LinearMap.exact_iff` biến điều đó thành `LinearMap.ker g = LinearMap.range f` cho các ánh xạ tuyến tính. `LinearMap.exact_subtype_mkQ` là dãy khớp $0 \to N \to M \to M/N \to 0$. Bổ đề con rắn là `CategoryTheory.ShortComplex.SnakeInput`, với ánh xạ nối `SnakeInput.δ`, được phát biểu trong một phạm trù abel bất kỳ. Bổ đề năm là `CategoryTheory.Abelian.isIso_of_epi_of_isIso_of_isIso_of_mono`, và nửa đầu của bổ đề bốn là `CategoryTheory.Abelian.mono_of_epi_of_mono_of_mono`. Mathlib chưa có chỉ số của một ánh xạ theo nghĩa của @def:exsq-index.

## Sách khác

[@maclane1963, Chapters I to III] trình bày dãy khớp, mở rộng và tổng Baer với đầy đủ chứng minh. [@cartaneilenberg1956, Chapters III to V] đưa ra đồng cấu nối và dãy khớp dài cho môđun trên một vành bất kỳ.

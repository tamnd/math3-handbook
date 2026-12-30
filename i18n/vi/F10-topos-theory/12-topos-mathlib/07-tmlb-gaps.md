---
title: Những gì chưa có
source: content/F10-topos-theory/12-topos-mathlib/07-tmlb-gaps.md
source_hash: "1f480ec6"
translator: agent
reviewed_by: ""
---

Mục này so sánh 26 định lý chính được chọn từ Chương 1 đến Chương 11 với Mathlib tại commit `fc4f59e5`, ngày 16 tháng 11 năm 2026. Một thư viện thay đổi hằng tuần, nên bảng này là một bản ghi tại một ngày. Hãy đọc “không tìm thấy” như một khẳng định về phép tìm kiếm của chúng tôi, không phải về thư viện. Một kết quả có thể có mặt dưới một cái tên mà chúng tôi đã không thử.

## Phép tìm kiếm

Chúng tôi đã tìm trong tên và nội dung của mọi tệp dưới `Mathlib/` ba loại từ.

- Tên người: Giraud, Lawvere, Kripke và Diaconescu.
- Tên theo kiểu Lean: GeometricMorphism, LawvereTierney, PowerObject, NNO, ClassifyingTopos, GrothendieckTopos, ElementaryTopos, IsTopos, RepresentablyFlat và LocalOperator.
- Các cụm từ: “realizab”, “internal logic”, “internal language”, “elementary topos”, “forcing”, “flat functor”, “Condensed” và “effective topos”.

Chín trong số các từ này cho kết quả. Ngoài các tệp về hàm tử phẳng và về tập cô đặc, không kết quả nào là phát biểu của một định lý của tập sách này. Chẳng hạn, mười hai tệp có chữ “forcing” thuộc các chủ đề khác, như lý thuyết mô hình, hoặc dùng từ này theo nghĩa thông thường của nó trong tiếng Anh. Từ Lawvere-Tierney có mặt trong phần đầu tệp `Sites/Grothendieck.lean` như một mục tiêu. Phần đầu tệp `Topos/Sheaf.lean` nói rằng các phạm trù bó là các topos sơ cấp, nhưng không có lớp nào phát biểu điều đó. Sau đó, với mỗi định lý, chúng tôi đọc các tệp dưới `CategoryTheory/Sites`, `CategoryTheory/Topos` và `CategoryTheory/Subobject`. “Một phần” nghĩa là thư viện có một trường hợp đặc biệt hoặc một bước chính. Cột cuối nêu tên phần đó.

## Bảng

| Định lý | Trạng thái | Thư viện có gì |
|---|---|---|
| @thm:pshf-classifier | có trong Mathlib | `Presheaf.classifier` |
| @thm:pshf-slice | có trong Mathlib | `overEquivPresheafCostructuredArrow` |
| @thm:gtop-canonical | có trong Mathlib | `Sheaf.canonicalTopology` |
| @thm:gtop-zariski-subcanonical | một phần | site Zariski lớn của các lược đồ, `subcanonical_zariskiTopology` |
| @thm:shfs-sheafification | có trong Mathlib | `presheafToSheaf`, với các thể hiện của Mục 12.3 |
| @thm:shfs-classifier | có trong Mathlib | `Sheaf.classifier` |
| @thm:shfs-comparison | có trong Mathlib | `IsDenseSubsite.sheafEquiv` |
| @thm:shfs-epi | có trong Mathlib | `Sheaf.Hom.mono_iff_presheaf_mono` và `Sheaf.isLocallySurjective_iff_epi` |
| @thm:gira-slice | một phần | các tiền bó, và tôpô `J.over X` trên phạm trù lát cắt của một site |
| @thm:gira-giraud | không tìm thấy | năm điều kiện dưới dạng các khái niệm riêng rẽ |
| @thm:etop-grothendieck | một phần | một bộ phân loại và các vật hàm, không có lớp nào của Lean cho các topos |
| @thm:etop-ccc | một phần | các trường hợp tiền bó và bó (Mục 12.6), nhưng không có chứng minh từ các vật tập lũy thừa |
| @thm:intl-kripke-joyal | không tìm thấy | không tìm thấy phát biểu nào |
| @thm:intl-diaconescu | không tìm thấy | không tìm thấy phát biểu nào |
| @thm:gmor-lex-extension | một phần | `preservesFiniteLimits_iff_flat` |
| @thm:gmor-filtering | một phần | `RepresentablyFlat`, và `lan_preservesFiniteLimits_of_flat` cho các phạm trù nhỏ |
| @thm:gmor-continuous | một phần | `GrothendieckTopology.Point`, trường hợp topos các tập |
| @thm:gmor-diaconescu | không tìm thấy | không tìm thấy phát biểu nào |
| @thm:gmor-deligne | không tìm thấy | không tìm thấy phát biểu nào |
| @thm:lawt-grothendieck | một phần | song ánh với các toán tử bao đóng tự nhiên trên các sàng, `topologyOfClosureOperator`, không có khái niệm toán tử trên $\Omega$ |
| @thm:lawt-associated-sheaf | một phần | trường hợp một tôpô Grothendieck trên các tiền bó, `presheafToSheaf` |
| @thm:cotp-ch-fails | không tìm thấy | không tìm thấy phát biểu nào |
| @cor:cotp-independence | không tìm thấy | không tìm thấy phát biểu nào |
| @thm:clto-classifying-topos | không tìm thấy | không tìm thấy phát biểu nào |
| @thm:clto-barr | không tìm thấy | không tìm thấy phát biểu nào |
| @thm:eftp-effective-topos | không tìm thấy | không tìm thấy phát biểu nào |

Bản đồ của @fig:tmlb-map vẽ cùng bảng đó theo từng chương.

::: figure fig:tmlb-map {fig=f10-tmlb-map width=0.95}
Các định lý của bảng, mỗi chương một hàng. Màu nhấn đánh dấu “có trong Mathlib”, màu đen đánh dấu “một phần”, và chữ nghiêng màu xám đánh dấu “không tìm thấy”. Các số đếm là 7, 9 và 10.
:::

Thư viện có lý thuyết site và bó của Chương 1 đến Chương 3, phần lớn ở mức tổng quát cao hơn tập sách này. Phép tìm kiếm của chúng tôi không tìm thấy lý thuyết nào bắt đầu từ một topos sơ cấp. Từ Chương 5 và Chương 8, nó chỉ tìm thấy các trường hợp tiền bó và bó. Nó không tìm thấy gì về ngôn ngữ nội tại, forcing trong một topos, các topos phân loại và các topos hiện thực hóa. Các cấu xạ hình học là ranh giới giữa hai phần. Mục 12.6 đã chỉ ra rằng định nghĩa của chúng ngắn. Phần việc còn thiếu là lý thuyết xây dựng trên chúng.

## Định lý Giraud

Các điều kiện của định lý Giraud đều có trong thư viện dưới dạng các khái niệm riêng rẽ. Các giới hạn hữu hạn là `HasFiniteLimits`. Các đối tích rời nằm trong `Limits/Shapes/DisjointCoproduct.lean`, và danh sách việc cần làm của tệp này nêu tính rời là một trong các điều kiện của định lý Giraud. Các đối tích ổn định là các đối giới hạn phổ dụng, `IsUniversalColimit`. Các quan hệ tương đương hữu hiệu được đưa vào năm 2026, trong `EquivalenceRelation.lean`. Các toàn cấu hữu hiệu là `EffectiveEpi`, và tính ổn định qua kéo lùi là `IsStableUnderBaseChange`. Một tập sinh là một họ tách có kích thước nhỏ: `ObjectProperty.Small` và `IsSeparating`. Vậy ngày nay phát biểu của @thm:gira-giraud viết được trong Lean, và @exr:tmlb-giraud yêu cầu bạn viết nó. Phần “nếu” của chứng minh dựng site của một tập sinh, với các sàng toàn cấu đồng thời làm các phủ (@lem:gira-topology). Mathlib có các công cụ cho bước này, chẳng hạn `Functor.inducedTopology`, nhưng phép tìm kiếm của chúng tôi không tìm thấy chứng minh nào.

Tập sách này không có tệp Lean riêng nào. Vậy bảng này phản ánh Mathlib, và mã Lean của chương này là mã thử mà máy của chúng tôi đã biên dịch tại commit nêu trên.

::: check chk:tmlb-gaps
Vì sao bảng đánh dấu @thm:etop-grothendieck là “một phần” mà không phải “có trong Mathlib”, mặc dù Mathlib có bộ phân loại của mỗi topos các bó?
:::

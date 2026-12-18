---
title: Ghi chú
source: content/F6-category-theory/04-yoneda/notes.md
source_hash: "3b557c2f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1854, Cayley chứng minh rằng mọi nhóm là một nhóm các hoán vị, qua các phép nhân trái của @thm:yon-cayley [@cayley1854]. Chứng minh rằng một vật được biết qua các ánh xạ đi vào nó chính là lập luận đó trong một phạm trù tổng quát. Yoneda tìm ra nó vào đầu những năm 1950. Bài báo năm 1954 của ông về đồng điều của các môđun định nghĩa các nhóm $\operatorname{Ext}^n$ qua các lớp dãy khớp, như trong @exr:yon-ext, và song ánh của @thm:yon-lemma xuất hiện ở đó cho các hàm tử trên môđun [@yoneda1954]. Mac Lane nghe bổ đề này từ Yoneda ở Paris và đặt tên cho nó; cuốn sách của ông phát biểu nó ở dạng của @thm:yon-lemma [@maclane1998]. Grothendieck biến các hàm tử biểu diễn được thành một công cụ chính của hình học đại số, nơi một không gian được nghiên cứu qua hàm tử các điểm của nó. Kelly chứng minh bổ đề cho các phạm trù làm giàu, chẳng hạn các phạm trù tuyến tính của @exr:yon-enriched [@kelly1982].

Tính chất phổ dụng có trước bổ đề. Nhóm tự do, tích tensor và trường các thương của @ex:yon-universal đều đã được định nghĩa bằng một tính chất phổ dụng trước năm 1950, và mỗi chứng minh tính duy nhất lại được viết ra từ đầu. @thm:yon-unique là một chứng minh duy nhất bao trùm tất cả.

## Đi tiếp từ đây

Chương 5 định nghĩa giới hạn và đối giới hạn như các phép biểu diễn: một giới hạn của một biểu đồ biểu diễn tiền bó các nón trên biểu đồ đó. Phạm trù các phần tử của @sec:yon-elements là chỉ số của đối giới hạn dựng một tiền bó từ các tiền bó biểu diễn được. Chương 6 định nghĩa các hàm tử liên hợp qua các song ánh tự nhiên giữa các tập hom, và bổ đề Yoneda cho thấy một hàm tử liên hợp là duy nhất sai khác một đẳng cấu tự nhiên. Chương 12 nghiên cứu bó, tức là các tiền bó có một điều kiện dán, chẳng hạn tiền bó các hàm liên tục của @ex:yon-presheaves. Chương 13 đọc các tên trong Mathlib của chương này.

Gói `yoneda` dựng các tiền bó trên phạm trù hữu hạn, liệt kê các phép biến đổi tự nhiên bằng một phép tìm kiếm, và dựng phạm trù các phần tử. Với gói này, @thm:yon-lemma và @thm:yon-elements trở thành các phép thử hữu hạn.

Trong Mathlib [@mathlib2026], phép nhúng Yoneda là `CategoryTheory.yoneda : C ⥤ Cᵒᵖ ⥤ Type v`, và `Yoneda.fullyFaithful` nói rằng nó đầy đủ và trung thành, như trong @thm:yon-embedding. Song ánh của @thm:yon-lemma là `yonedaEquiv`, biến một phép biến đổi thành giá trị của nó tại `𝟙 X`, và tính tự nhiên của nó theo cả hai biến là đẳng cấu `yonedaLemma`. Các dạng hiệp biến là `coyoneda` và `coyonedaEquiv`. Một phép biểu diễn của một tiền bó `F` bởi `X` là cấu trúc `F.RepresentableBy X`, với song ánh tự nhiên `homEquiv`, và `F.IsRepresentable` nói rằng có một phép biểu diễn như thế. @thm:yon-unique là `RepresentableBy.uniqueUpToIso`. Phạm trù các phần tử là `Functor.Elements`, với các trường `obj` và `val`. Mathlib đảo chiều các mũi tên của nó: với một tiền bó, một cấu xạ của `F.Elements` từ `(X, x)` đến `(Y, y)` là một cấu xạ `Y ⟶ X` của `C`. Vì vậy các vật cuối của @thm:yon-elements là các vật đầu trong Mathlib, và định lý là `Functor.Elements.hasInitial_iff_isRepresentable`, cùng với `Functor.Elements.isInitialOfRepresentableBy`.

## Sách khác

[@maclane1998, Section III.2] chứng minh bổ đề Yoneda và bàn về các phần tử phổ dụng, còn Section III.1 trình bày các mũi tên phổ dụng. [@riehl2016, Chapter 2] là một trình bày dài về các hàm tử biểu diễn được, bổ đề Yoneda và phạm trù các phần tử, với nhiều ví dụ. [@leinster2014, Chapter 4] cho một trình bày sơ cấp với cùng các ví dụ như chương này. [@kelly1982] đưa ra bổ đề cho các phạm trù làm giàu.

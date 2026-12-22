---
title: Ghi chú
source: content/F6-category-theory/12-sheaves/notes.md
source_hash: "8925635c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leray đưa vào khái niệm bó, dưới tên faisceaux, trong các ghi chú năm 1946 của ông về đồng điều của một ánh xạ liên tục, cùng với các dãy phổ [@leray1946]. Các bó của ông gán môđun cho các tập đóng của một không gian. Xêmina Cartan chuyển định nghĩa sang các tập mở, và không gian étalé của @sec:shv-etale trở thành một cách chuẩn để định nghĩa một bó.

Bài báo của Serre về các bó mạch lạc đưa bó vào hình học đại số, với tôpô Zariski và các bó môđun trên bó các hàm chính quy [@serre1955]. Cuốn sách của Godement biến lý thuyết bó và đối đồng điều của nó thành một công cụ chuẩn [@godement1958]. Dãy khớp của @prop:shv-exponential cho một ví dụ chuẩn về các dãy khớp dài của đối đồng điều đó.

## Đi tiếp từ đây

G13 dựng các lược đồ từ các bó vành trên các không gian, và G7 nghiên cứu các hàm chính quy trên các đa tạp đại số, chúng tạo thành một bó. G4 làm việc với các hàm trơn trên đa tạp, chúng cũng tạo thành một bó, và G5 liên hệ các bó hằng địa phương với các không gian phủ. Điều kiện bó chỉ phụ thuộc vào các phủ. Thay các tập mở bằng các vật của một phạm trù có một khái niệm phủ, ta được các bó trên một site và các topos của Grothendieck.

Gói `sheaf` cài đặt các thuật toán của chương, và các phép thử của nó kiểm tra các phép đếm của @sec:shv-sheaves trên không gian Sierpiński và không gian span. Trên tất cả $29$ tôpô trên $3$ điểm, chúng kiểm tra rằng bó hóa là một bó có cùng các thớ.

## Mathlib

Trong Mathlib [@mathlib2026], các tập mở của một không gian là `TopologicalSpace.Opens`, một tiền bó là một `TopCat.Presheaf`, và một bó là một `TopCat.Sheaf`, với điều kiện `TopCat.Presheaf.IsSheaf`. Dạng bộ cân bằng của @thm:shv-equalizer là `TopCat.Presheaf.isSheaf_iff_isSheafEqualizerProducts`. Dạng dán là `TopCat.Presheaf.IsSheafUniqueGluing`, cùng với `TopCat.Sheaf.existsUnique_gluing` và `TopCat.Sheaf.eq_of_locally_eq`.

Thớ và mầm là `TopCat.Presheaf.stalk` và `TopCat.Presheaf.germ`, và @prop:shv-germs-equal là `TopCat.Presheaf.section_ext`. @thm:shv-stalks-iso là `TopCat.Presheaf.isIso_iff_stalkFunctor_map_iso` và `TopCat.Presheaf.app_injective_iff_stalkFunctor_map_injective`. Không gian étalé là `TopCat.Presheaf.EtaleSpace`. Bó hóa là `TopCat.Presheaf.sheafify`, được dựng từ các mầm, cùng với `TopCat.Presheaf.toSheafify`, `TopCat.Presheaf.sheafifyStalkIso` và, cho các site, `CategoryTheory.sheafificationAdjunction`.

Các bó ánh xạ liên tục của @prop:shv-continuous là `TopCat.sheafToTypes` và `TopCat.continuousLocal`. Bó chọc trời là `skyscraperSheaf`. Ảnh trực tiếp và ảnh ngược là `TopCat.Presheaf.pushforward` và `TopCat.Presheaf.pullback`, với phép liên hợp `TopCat.Presheaf.pullbackPushforwardAdjunction`. Mở rộng Kan phải của @prop:shv-finite là `Topology.IsUpperSet.isSheaf_of_isRightKanExtension`, cho tôpô Alexandrov của một tiền thứ tự.

## Sách khác

[@tennison1975] là một nhập môn ngắn về tiền bó, bó, thớ, không gian étalé và bó hóa. [@maclanemoerdijk1992, Chapter II] trình bày các bó tập hợp trên một không gian, cùng với ảnh trực tiếp và ảnh ngược, như bước đầu tiên tới topos.

---
title: "Ghi chú"
source: content/G13-schemes/06-separated-and-proper/notes.md
source_hash: "6a9fef76"
translator: agent
reviewed_by: ""
---

## Lịch sử

Zariski đặt một tôpô trên tập mọi định giá của một trường các hàm đại số, và ông chứng minh rằng không gian này là tựa compact [@zariski1944]. Weil ghép các đa tạp từ các mảnh afin [@weil1946]. Một đa tạp như vậy không nhất thiết nằm trong một không gian xạ ảnh. Nagata chứng minh rằng mỗi đa tạp như vậy là một phần mở của một đa tạp đầy đủ [@nagata1962b].

Grothendieck nói về các cấu xạ chứ không chỉ về các đa tạp. Ông định nghĩa các cấu xạ tách bằng đường chéo trong phần đầu của bộ *Éléments* [@grothendieck1960, Chapter I, Definition 5.4.1]. Định nghĩa của các cấu xạ riêng và hai tiêu chuẩn nằm trong phần thứ hai [@grothendieck1961a, Definition 5.4.1 and Sections 7.2 and 7.3]. Ở đó Hệ quả 7.3.10 là một tiêu chuẩn cho các lược đồ nguyên. Tiêu chuẩn này xét một vành định giá của trường hàm của $X$. Nó đòi hỏi rằng nếu vành ấy trội hơn một vành địa phương của cơ sở thì nó trội hơn một vành địa phương của $X$. Nhận xét 7.3.12 nói rằng hình học đại số cổ điển lấy điều này làm định nghĩa của một cấu xạ riêng.

## Đi tiếp từ đây

Chương 7 dựng các lược đồ xạ ảnh trên một cơ sở, và tất cả chúng đều là riêng. Chương 9 dùng các hằng số của @prop:vlc-constants và các lược đồ tách với các phủ afin của chúng. Trong Chương 12, các đường cong chuẩn tắc và các trường hàm của chúng trở thành hai cách nhìn về một đối tượng, nhờ @thm:vlc-extend và @exr:vlc-curves-isomorphic. Các vành định giá và định lý về quan hệ trội hơn nằm trong Chương 10 của A7. Phía tôpô là Mục 5.6 của G1. Các đa tạp của chương này nằm trong các Mục 3.5, 12.4 và 12.5 của G7.

Trong Mathlib [@mathlib2026], các tính chất là `AlgebraicGeometry.IsSeparated`, `UniversallyClosed` và `IsProper`. Một biểu đồ định giá là một `ValuativeCommSq`, và `ValuativeCriterion` nói rằng mỗi biểu đồ có đúng một phép nâng. Hai định lý là `IsSeparated.eq_valuativeCriterion` và `IsProper.eq_valuativeCriterion`. Trong thư viện, @prop:vlc-agree có tên `ext_of_isDominant_of_isSeparated`. Ngoài ra, @lem:vlc-spread là một trường hợp của `spread_out_of_isGermInjective'`, và @exr:vlc-quasi-finite là một trường hợp của `IsFinite.iff_isProper_and_locallyQuasiFinite`. Ta không tìm thấy @thm:vlc-extend trong thư viện này.

## Sách khác

Hartshorne chứng minh cả hai tiêu chuẩn cho các lược đồ Noether trong Chương II, Mục 4 [@hartshorne1977]. Vakil bắt đầu từ đường chéo trong Chương 11, và các tiêu chuẩn xuất hiện sau, trong Chương 13 [@vakil2025]. Görtz và Wedhorn trình bày các cấu xạ tách trong Chương 9, các cấu xạ riêng trong Chương 12 và các tiêu chuẩn trong Chương 15 [@gortzwedhorn2010]. Stacks Project chứng minh các tiêu chuẩn cho các cấu xạ tựa tách và tựa compact [@stacksproject2026].

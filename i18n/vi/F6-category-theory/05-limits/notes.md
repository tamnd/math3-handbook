---
title: Ghi chú
source: content/F6-category-theory/05-limits/notes.md
source_hash: "a1ead06a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Giới hạn đến với lý thuyết phạm trù từ tôpô. Eilenberg và Steenrod dựng đồng điều Čech của một không gian như một giới hạn ngược của các nhóm đồng điều của các thần kinh của các phủ mở hữu hạn của nó. Họ cũng trình bày một cách có hệ thống các giới hạn ngược và các giới hạn thuận của nhóm và của không gian [@eilenbergsteenrod1952]. Đó là các giới hạn của các tháp và của các hệ định hướng, tức các hình dạng của @sec:lim-general và @sec:lim-filtered. Các số nguyên $p$-adic, xem như giới hạn ngược của các vành $\mathbb{Z}/p^n$, là một ví dụ cũ hơn của cùng ý tưởng đó.

Kan định nghĩa giới hạn và đối giới hạn của các hàm tử từ một phạm trù nhỏ bất kỳ, trong bài báo giới thiệu các hàm tử liên hợp [@kan1958]. Ông mô tả giới hạn như một liên hợp phải của hàm tử đường chéo, như trong @exr:lim-kan, và đối giới hạn như liên hợp trái của nó. Tích, bộ cân bằng, tích thớ và các khái niệm đối ngẫu của chúng trở thành các trường hợp riêng của một khái niệm duy nhất, và @thm:lim-products-equalizers trở thành một phát biểu tổng quát. Cuốn sách của Mac Lane cố định ngôn ngữ về nón, giới hạn và phạm trù đầy đủ mà chương này dùng, và nó chứng minh rằng đối giới hạn lọc của tập giao hoán với giới hạn hữu hạn [@maclane1998].

## Đi tiếp từ đây

Chương 6 định nghĩa các hàm tử liên hợp, và chứng minh rằng một liên hợp phải bảo toàn giới hạn và một liên hợp trái bảo toàn đối giới hạn. Điều này giải thích vì sao hàm tử quên của @prop:lim-grp-creates bảo toàn giới hạn, và nó giải thích các thất bại của @sec:lim-preservation. Chương 7 dùng các phạm trù đầy đủ để dựng các hàm tử liên hợp: các định lý hàm tử liên hợp cần giới hạn, và định lý của Freyd cho thấy một phạm trù nhỏ đầy đủ là một tiền thứ tự. Chương 9 nghiên cứu hạt nhân và đối hạt nhân trong các phạm trù abel, nơi một tích hữu hạn cũng là một đối tích, như trong @sec:lim-products. Chương 12 định nghĩa một bó bằng một điều kiện bộ cân bằng và các thớ của nó bằng các đối giới hạn lọc của @sec:lim-filtered. G5 tính nhóm cơ bản của hợp của hai tập mở như một đối tích thớ của các nhóm, tức tích tự do hợp nhất của @ex:lim-pushouts.

Gói `finlim` tính giới hạn và đối giới hạn của các biểu đồ hữu hạn gồm các tập hữu hạn, bằng một phép tìm kiếm các họ tương thích và bằng union-find. Nó kiểm tra tính chất phổ dụng của một nón bằng cách vét cạn, và các phép thử của nó kiểm tra @thm:lim-products-equalizers và @thm:lim-filtered-commute trên các ví dụ nhỏ.

Trong Mathlib [@mathlib2026], một nón trên `F : J ⥤ C` là `CategoryTheory.Limits.Cone F`, và một đối nón là `Cocone F`. Một chứng minh rằng một nón là một giới hạn là một hạng tử của `IsLimit c`, và `IsLimit.uniqueUpToIso` là @thm:lim-unique. Lớp `HasLimit F` nói rằng một giới hạn tồn tại, và khi đó `limit F` là một giới hạn được chọn. Các hình dạng đặc biệt có tên riêng: `prod X Y` và `coprod X Y`, `equalizer f g` và `coequalizer f g`, `pullback f g` và `pushout f g`. Vị từ `IsPullback` phát biểu rằng một hình vuông là một tích thớ, và `IsPullback.paste_horiz` là một nửa của @prop:lim-pasting. Một vật cuối là `IsTerminal T`, với các cấu xạ `IsTerminal.from` và tính duy nhất `IsTerminal.hom_ext`. Một phạm trù đầy đủ có `HasLimits C`, và `has_limits_of_hasEqualizers_and_products` là @thm:lim-products-equalizers. Bảo toàn và tạo giới hạn là các lớp `PreservesLimit K F` và `CreatesLimit K F`, và `CreatesLimit` mở rộng việc phản ánh giới hạn, như trong @def:lim-preserves. Một phạm trù lọc là `IsFiltered J`, và @thm:lim-filtered-commute là thể hiện `colimitLimitToLimitColimit_isIso`. Với các không gian, `TopCat.limitCone` dựng giới hạn của @thm:lim-top, và `TopCat.limit_topology` cùng `TopCat.colimit_topology` nhận diện các tôpô là tôpô đầu và tôpô cuối.

## Sách khác

[@maclane1998, Chapter III] định nghĩa giới hạn và đối giới hạn và chứng minh rằng tích và bộ cân bằng cho mọi giới hạn, còn Chapter IX trình bày đối giới hạn lọc và sự giao hoán của chúng với giới hạn hữu hạn. [@riehl2016, Chapter 3] trình bày giới hạn, đối giới hạn, sự bảo toàn và sự tạo giới hạn với nhiều ví dụ, và bàn về các phạm trù không gian thuận tiện của @exr:lim-compactly-generated. [@leinster2014, Chapter 5] là một trình bày sơ cấp, với cùng các ví dụ trong tập, nhóm và không gian.

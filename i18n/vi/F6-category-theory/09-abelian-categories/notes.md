---
title: Ghi chú
source: content/F6-category-theory/09-abelian-categories/notes.md
source_hash: "7f9fc1cb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Mac Lane tìm một tính đối ngẫu đổi chỗ các nhóm con và các nhóm thương. Năm 1950 ông định nghĩa các song phạm trù abel, một dạng sớm của các tiên đề của chương này [@maclane1950]. Buchsbaum định nghĩa các phạm trù khớp năm 1955, với các tiên đề gần với các tiên đề của một phạm trù abel ngày nay [@buchsbaum1955].

Grothendieck đặt tên phạm trù abel trong bài báo Tôhoku năm 1957 của ông [@grothendieck1957]. Ông liệt kê các tiên đề AB3 đến AB5 về các tổng vô hạn của @exr:abc-grothendieck. Ông chứng minh rằng một phạm trù có AB5 và một phần tử sinh có đủ vật nội xạ, nhờ đó các bó nhóm abel trên một không gian có các hàm tử dẫn xuất.

Định lý nhúng đầy đủ xuất hiện năm 1964, trong một bài báo của Mitchell [@mitchell1964] và trong cuốn sách của Freyd [@freyd1964]. Nó biến các phép săn phần tử của lý thuyết môđun thành các chứng minh cho mọi phạm trù abel nhỏ.

## Đi tiếp từ đây

Chương 12 chứng minh rằng các bó nhóm abel trên một không gian lập thành một phạm trù abel, trong đó đối hạt nhân không phải là đối hạt nhân của các tiền bó. Tập A6 chứng minh bổ đề năm và bổ đề con rắn cho môđun và xây dựng tích tensor, môđun xạ ảnh và môđun nội xạ, như mục liên kết ở cuối @sec:abc-embedding mô tả. Tập A10 xây dựng các hàm tử dẫn xuất và đối đồng điều trên các nền tảng này.

Gói `abelian` tìm hạt nhân và đối hạt nhân của các ma trận nguyên bằng @alg:abc-kernel, với dạng chuẩn Smith của A4. Nó kiểm tra tính khớp của một dãy các nhóm abel hữu hạn bằng @alg:abc-exact, và nó xây dựng ánh xạ nối của bổ đề con rắn bằng @alg:abc-snake. Các bài kiểm thử của nó kiểm tra bổ đề năm trên các biểu đồ ngẫu nhiên và dãy sáu số hạng của bổ đề con rắn.

## Mathlib

Trong Mathlib [@mathlib2026], một vật không là `Limits.HasZeroObject`, các cấu xạ không là `Limits.HasZeroMorphisms`, và một phạm trù tiền cộng tính là `Preadditive`. @prop:abc-mono-kernel là `Preadditive.mono_iff_cancel_zero`. Các song tích là `Limits.biprod`, với các lớp `HasBinaryBiproducts` và `HasFiniteBiproducts`, và một hàm tử cộng tính là `Functor.Additive`. Hạt nhân và đối hạt nhân là `Limits.kernel` và `Limits.cokernel`.

Lớp `Abelian` mở rộng `Preadditive` với các tích hữu hạn, các hạt nhân và các đối hạt nhân, và đòi hỏi mỗi đơn cấu là một hạt nhân và mỗi toàn cấu là một đối hạt nhân. Đối ảnh và ảnh là `Abelian.coimage` và `Abelian.image`, và @thm:abc-coimage-image cho `Abelian.coimageIsoImage`. Các phạm trù `ModuleCat R` và các phạm trù hàm tử vào một phạm trù abel là các thể hiện abel.

Một hàm tử khớp trái là một hàm tử có `Limits.PreservesFiniteLimits`, và một hàm tử khớp phải là một hàm tử có `Limits.PreservesFiniteColimits`. Các dãy khớp là `ShortComplex.Exact` và `ShortComplex.ShortExact`. Bổ đề bốn nằm trong `Abelian.mono_of_epi_of_mono_of_mono` và `Abelian.epi_of_epi_of_epi_of_mono`, và @thm:abc-five là `Abelian.isIso_of_epi_of_isIso_of_isIso_of_mono`. Bổ đề con rắn là `ShortComplex.SnakeInput`, với ánh xạ `SnakeInput.δ`. Phép nhúng của @thm:abc-freyd-mitchell là `CategoryTheory.Abelian.freyd_mitchell`, và hàm tử nhúng là `Abelian.FreydMitchell.functor`.

## Sách khác

[@maclane1998, Chapter VIII] trình bày các phạm trù cộng tính và các phạm trù abel và chứng minh các bổ đề về biểu đồ. [@freyd1964] phát triển các phạm trù abel từ các tiên đề và chứng minh định lý nhúng.

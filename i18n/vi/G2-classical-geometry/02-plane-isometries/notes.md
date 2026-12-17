---
title: Ghi chú
source: content/G2-classical-geometry/02-plane-isometries/notes.md
source_hash: "b18aa35d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euclid chứng minh định lý bằng nhau đầu tiên, Mệnh đề 4 của Quyển I, bằng cách đặt tam giác này chồng lên tam giác kia, và bản dịch của Thomas Heath bàn kỹ về phương pháp chồng hình này [@heath1908]. Các phép dời mà Euclid dùng mà không đặt tên chính là các phép đẳng cự của chương này. Năm 1830, Michel Chasles chứng minh rằng mỗi phép dời của một vật rắn trong không gian là một chuyển động đinh vít, tức là một phép quay quanh một trục rồi một phép tịnh tiến dọc theo trục đó [@chasles1830]. Dạng phẳng của kết quả này là @thm:ipl-chasles, và dạng không gian là @exr:ipl-chasles-motion.

Năm 1932, Stanisław Mazur và Stanisław Ulam chứng minh rằng mỗi phép đẳng cự từ một không gian định chuẩn thực lên một không gian định chuẩn thực khác là ánh xạ afin [@mazurulam1932]. Trong mặt phẳng với tích vô hướng, chứng minh của @thm:ipl-affine ngắn hơn. Trong các bài giảng năm 1952 về tính đối xứng, Hermann Weyl đặt tên Leonardo da Vinci cho danh sách các nhóm hữu hạn các phép đẳng cự của mặt phẳng [@weyl1952]. Leonardo đã dùng các nhóm này để đặt các nhà nguyện quanh một tòa nhà trung tâm. Sách của Weyl cũng bàn về các đường diềm và các mẫu giấy dán tường sẽ gặp ở Chương 4.

## Đi tiếp từ đây

Chương 3 tìm các phép đẳng cự của không gian, ở đó cần tích của nhiều nhất bốn phép phản xạ và các chuyển động đinh vít của @exr:ipl-chasles-motion xuất hiện. Chương 4 tìm các nhóm rời rạc các phép đẳng cự của mặt phẳng có phép tịnh tiến theo hai phương, tức là mười bảy nhóm giấy dán tường. Chương 5 bỏ điều kiện trực giao của $A$ và nghiên cứu mọi ánh xạ afin $x \mapsto Ax + b$. Chương 7 nghiên cứu các phép đẳng cự của mặt cầu, đó là các phần tử của $O(3)$. Chương 11 thêm các phép nghịch đảo qua đường tròn vào các phép phản xạ qua đường thẳng và thu được các phép biến đổi Möbius, chúng mở rộng dạng phức của @prop:ipl-complex-form. Chương 12 chứng tỏ rằng định lý ba phép phản xạ cũng đúng trong mặt phẳng hyperbolic và mặt phẳng eliptic.

## Sách khác

[@armstrong1988] trình bày các phép đẳng cự của mặt phẳng và các nhóm đối xứng hữu hạn theo quan điểm của lý thuyết nhóm. [@martin1982] xây dựng hình học phẳng trên các tích của phép phản xạ, với nhiều bài tập theo kiểu của @sec:ipl-composition. [@hartshorne2000, Section 17], “Rigid Motions and SAS”, liên hệ các chuyển động cứng của mặt phẳng với tiên đề bằng nhau c.g.c (cạnh, góc, cạnh). Trong Mathlib [@mathlib2026], phép phản xạ qua một không gian con afin là `EuclideanGeometry.reflection`, với `EuclideanGeometry.reflection_reflection` và `EuclideanGeometry.dist_reflection`. Định lý của Mazur và Ulam là `IsometryEquiv.toRealAffineIsometryEquiv`, và các nhóm ma trận $O(n)$ và $SO(n)$ là `Matrix.orthogonalGroup` và `Matrix.specialOrthogonalGroup`. Một phép vị tự là `AffineMap.homothety`.

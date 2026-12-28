---
title: "Ghi chú"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/notes.md
source_hash: "2edd8111"
translator: agent
reviewed_by: ""
---

## Lịch sử

Serre đã dùng “phương pháp của Čech” cho các đa tạp đại số vào năm 1955, với một giới hạn trên mọi phủ mở [@serre1955]. Ông đã chứng minh @thm:cech-affine cho các bó mạch lạc trên các đa tạp afin (Định lý 3 trong No. 46), và chứng minh rằng một phủ afin hữu hạn là đủ (Định lý 4 trong No. 47). Các đối xích của ông và các phép đồng luân từ các ánh xạ giữa các dãy nằm ở Mục 3 của Chương I trong bài báo của ông.

Grothendieck và Dieudonné đã chứng minh định lý này cho mọi lược đồ afin và mọi bó tựa mạch lạc [@grothendieck1961, 1.3.1]. Họ cũng dùng phức Čech. Phép đổi cơ sở phẳng là 1.4.15 trong cùng tập đó, cho các cấu xạ tách kiểu hữu hạn. Công thức Künneth là một trường hợp đặc biệt của Định lý 6.7.8 trong phần thứ hai [@grothendieck1963].

Họ gọi @thm:cech-serre-criterion là “critère de Serre” và suy ra từ nó định lý của @exr:cech-chevalley [@grothendieck1961a, 5.2.1 và 6.7.1]. Trước đó, Chevalley đã chứng minh định lý này cho các lược đồ đại số bằng các phương pháp khác. Ba bước của bài tập đi theo chứng minh của họ.

## Đi tiếp từ đây

Chương 3 lấy $n + 1$ tập chuẩn của $\mathbb{P}^n$ và tìm mọi nhóm $H^i(\mathbb{P}^n_A, \mathcal{O}(d))$ bằng phép đếm của @ex:cech-three-pieces. Phép ghép cặp của @ex:cech-pairing trở thành tính đối ngẫu Serre trong Chương 5. Chương 8 nghiên cứu đối đồng điều thay đổi như thế nào trong một họ khi phép đổi cơ sở không phẳng.

Mathlib [@mathlib2026] có phức Čech của một họ vật dưới tên `CategoryTheory.cechComplexFunctor`, và nguyên lý của @lem:cech-induction dưới tên `AlgebraicGeometry.compact_open_induction_on`. Các cấu xạ afin là `AlgebraicGeometry.IsAffineHom`. Trong phiên bản tháng 11 năm 2026, ta không tìm thấy @thm:cech-affine, @thm:cech-serre-criterion hay các ảnh trực tiếp bậc cao của các bó tựa mạch lạc.

## Sách khác

Hartshorne chứng minh định lý triệt tiêu cho các vành Noether bằng các môđun nội xạ trong Mục III.3, và có phức Čech trong Mục III.4 [@hartshorne1977]. Dự án Stacks có đối đồng điều Čech của các bó tựa mạch lạc trong Mục 30.2, tiêu chuẩn Serre trong Mục 30.3, và phép đổi cơ sở phẳng ở Bổ đề 30.5.2 [@stacksproject2026]. Vakil bắt đầu từ phức Čech và chứng minh các tính chất của đối đồng điều từ phức đó [@vakil2025].

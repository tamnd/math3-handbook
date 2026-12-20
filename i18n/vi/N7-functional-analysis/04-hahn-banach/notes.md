---
title: Ghi chú
source: content/N7-functional-analysis/04-hahn-banach/notes.md
source_hash: "77f6de95"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1927, Hans Hahn chứng minh định lý mở rộng với cùng chuẩn cho các không gian định chuẩn thực [@hahn1927]. Câu hỏi của ông là khi nào một hệ phương trình tuyến tính $f(x_i) = c_i$ có một nghiệm $f$ với chuẩn bị chặn bởi một cận cho trước, như trong @exr:hahn-moments-1927. Hahn thực hiện mở rộng từng bước một, như trong @prop:hahn-one-step, và dùng quy nạp siêu hạn cho toàn bộ không gian.

Năm 1929, Stefan Banach tìm lại định lý này, và ông thay chuẩn bằng một phiếm hàm dưới tuyến tính [@banach1929]. Đây là @thm:hahn-dominated. Bài báo thứ hai của loạt bài rút ra các hệ quả cho đối ngẫu của các không gian Banach và cho các phương trình tuyến tính [@banach1929b]. Cuốn sách năm 1932 của Banach đặt định lý này làm nền móng của lý thuyết, và dựng các giới hạn Banach của Mục 4.7 [@banach1932]. Banach đã dùng cùng kiểu lập luận này từ năm 1923, cho một độ đo bất biến trên đường thẳng, như trong @exr:hahn-invariant-mean-1923 [@banach1923].

Năm 1933, Stanisław Mazur đưa ra dạng hình học [@mazur1933]. Ông tách một tập lồi có một điểm trong khỏi một điểm nằm ngoài nó bằng một siêu phẳng đóng, nhờ phiếm hàm Minkowski, như trong Mục 4.5 và 4.6. Năm 1938, H. F. Bohnenblust và A. Sobczyk chứng minh dạng phức, bằng bước chuyển từ phần thực sang phiếm hàm của @thm:hahn-complex [@bohnenblustsobczyk1938].

## Đi tiếp từ đây

Chương 5 dùng các phiếm hàm đạt chuẩn của @thm:hahn-norming để chứng minh rằng một tập bị chặn yếu thì bị chặn. Chương 6 tìm đối ngẫu của các không gian $L^p$. Chương này chỉ ra rằng đối ngẫu của $L^\infty[0, 1]$ lớn hơn $L^1[0, 1]$, bằng một phiếm hàm dựng từ một giới hạn Banach, và nghiên cứu các không gian phản xạ, nơi phép nhúng chính tắc $J$ là toàn ánh. Chương 7 chỉ ra trong Mục 7.3 rằng các tập lồi đóng là đóng yếu, nhờ @cor:hahn-closed-convex. Mục 7.7 chứng minh định lý Krein-Milman bằng @thm:hahn-separation-strict.

## Sách khác

[@folland1999, Section 5.2] chứng minh định lý Hahn-Banach ở dạng giải tích, dạng phức và các hệ quả của Mục 4.3. [@brezis2011, Chapter 1] chứng minh dạng giải tích, hai dạng hình học của Mục 4.6 với cỡ của một tập lồi, và phép nhúng vào song đối ngẫu.

Trong Mathlib [@mathlib2026], @thm:hahn-dominated là `exists_extension_of_le_sublinear`, và mở rộng với cùng chuẩn của @thm:hahn-norming là `exists_extension_norm_eq`. Phiếm hàm đạt chuẩn là `exists_dual_vector`, như trong @exr:hahn-lean. Đối ngẫu của một không gian định chuẩn là `StrongDual 𝕜 E`. Phiếm hàm Minkowski của một tập là `gauge`. Các định lý tách là `geometric_hahn_banach_open` (@thm:hahn-separation-open), `geometric_hahn_banach_closed_compact` (@thm:hahn-separation-strict) và `geometric_hahn_banach_point_closed` (@cor:hahn-closed-convex). Phép nhúng chính tắc vào song đối ngẫu, cùng với @prop:hahn-bidual-isometry, là `NormedSpace.inclusionInDoubleDualLi`.

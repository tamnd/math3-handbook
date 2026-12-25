---
title: "Ghi chú"
source: content/G13-schemes/05-properties-of-morphisms/notes.md
source_hash: "95d8f46e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Chevalley chứng minh định lý về ảnh trong xêmina về hình học đại số các năm 1955 và 1956 [@chevalley1955, Exposé 7]. Cũng bài trình bày ấy có phép chuẩn hóa của một lược đồ theo nghĩa của ông. Bài ấy cũng nhận xét rằng một tập xây dựng được là đóng khi nó ổn định qua đặc biệt hóa. Bài báo của Zariski về các tương ứng song hữu tỉ [@zariski1943] là nguồn gốc của tên gọi @thm:mph-zariski. Grothendieck đưa ra các dạng tổng quát với các cấu xạ trình bày hữu hạn: định lý về ảnh [@grothendieck1964, Theorem 1.8.4], phép trải rộng và định lý chính [@grothendieck1966, Section 8]. Ax tìm ra chứng minh của @exr:mph-ax bằng các tập hữu hạn [@ax1969].

## Đi tiếp từ đây

Chương 6 thêm các từ tách và riêng, và trả lời khi nào thì ảnh của một tập đóng vẫn đóng sau mỗi phép đổi cơ sở. Chương 8 mô tả các cấu xạ afin bằng các bó đại số. Chương 11 trở lại với phép trải rộng và với các điểm mà tại đó một tính chất của các thớ đúng, và xét số chiều của thớ của một cấu xạ phẳng. Phần đại số phía sau chương này nằm trong A7: các mở rộng nguyên trong Chương 5, phép chuẩn hóa trên một trường trong Chương 6, và số chiều của các thớ trong Chương 7. Các dạng của những kết quả này cho các đa tạp nằm trong Chương 4 và Chương 12 của G7.

Trong Mathlib [@mathlib2026], các tính chất là `AlgebraicGeometry.IsAffineHom`, `QuasiCompact`, `LocallyOfFiniteType`, `LocallyOfFinitePresentation`, `IsFinite`, `IsIntegralHom` và `LocallyQuasiFinite`, tất cả trong cùng một không gian tên. Định lý Chevalley là `AlgebraicGeometry.Scheme.Hom.isConstructible_image`, cho các cấu xạ trình bày hữu hạn. Tệp `Normalization.lean` có phép chuẩn hóa tương đối, `Scheme.Hom.normalization`. Với $\operatorname{Spec} L \to X$, nó là lược đồ $X'$ của @thm:mph-normalization. Định lý chính trong `ZariskisMainTheorem.lean` dùng nó: một cấu xạ tựa hữu hạn tách $X \to Y$ là một phép nhúng mở vào phép chuẩn hóa của $Y$ trong $X$, tiếp theo là một cấu xạ nguyên. Theo như ta biết, Mathlib chưa có lớp nào cho các lược đồ chuẩn tắc.

## Sách khác

Hartshorne có hầu hết các tính chất của chương này trong Chương II, Mục 3, và nhiều tính chất trong số đó ở dạng bài tập [@hartshorne1977]. Görtz và Wedhorn trình bày các điều kiện hữu hạn và định lý Chevalley trong Chương 10, và các cấu xạ afin, hữu hạn và tựa hữu hạn trong Chương 12 [@gortzwedhorn2010]. Vakil có một chương về các lớp cấu xạ với nhiều hình vẽ, và ông chứng minh định lý Chevalley từ sớm [@vakil2025]. Stacks Project tập hợp các phát biểu mà không kèm những điều kiện bạn không cần [@stacksproject2026].

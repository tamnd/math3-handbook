---
title: "Ghi chú"
source: content/P5-information-theory/10-gaussian-channel/notes.md
source_hash: "3237d406"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1928, Ralph Hartley viết rằng lượng thông tin mà một hệ thống có thể gửi tỉ lệ với tích của độ rộng dải tần và thời gian [@hartley1928]. Ông đo thông tin bằng lôgarit của số thông điệp có thể có, và ông không có phân phối nào cho nhiễu.

Bài báo năm 1948 của Claude Shannon có entropy của một mật độ và có kết quả rằng phân phối chuẩn có entropy lớn nhất. Công thức $W \log \frac{P + N}N$ là Định lý 17 của bài báo đó, và bất đẳng thức công suất entropy là Định lý 15 [@shannon1948]. Năm 1949, ông đưa ra bức tranh của @fig:gchn-spheres, với các từ mã trong một hình cầu và các hình cầu nhỏ của nhiễu [@shannon1949b]. Trong bài báo năm 1949 này, ông gọi định lý lấy mẫu là kiến thức chung của ngành truyền thông. Ông nhắc đến J. M. Whittaker, Harry Nyquist, Dennis Gabor và W. R. Bennett về định lý đó. Cũng bài báo này chia công suất cho các tần số có nhiễu khác nhau, với một hình vẽ giống @fig:gchn-water.

Lập luận của Shannon cho bất đẳng thức công suất entropy chưa đầy đủ. A. J. Stam chứng minh bất đẳng thức này vào năm 1959 [@stam1959], và N. M. Blachman đưa ra một dạng của chứng minh đó vào năm 1965 [@blachman1965]. Bài báo của Olivier Rioul so sánh các chứng minh này và đưa ra một chứng minh mới [@rioul2011]. Luận án năm 2010 của Yury Polyanskiy trình bày kênh Gauss với các từ có độ dài hữu hạn. Luận án này có định lý về công suất trung bình là cơ sở của @exr:gchn-mean-power [@polyanskiy2010b].

## Đi tiếp từ đây

Chương 11 hỏi cần bao nhiêu bit để mô tả một biến chuẩn với một sai số bình phương trung bình cho trước, và câu trả lời trông giống như $C$ đọc ngược. Chương 12 có hai bên gửi trên một kênh có nhiễu chuẩn và dùng @lem:gchn-product-bound cho phần đảo của chương đó. C4 (Tối ưu hóa) tìm mực nước bằng các điều kiện của Karush, Kuhn và Tucker. N8 (Giải tích Fourier) chứng minh định lý lấy mẫu.

Số hạng tiếp theo sau $nC$ là $-\sqrt{nV} \, Q^{-1}(\delta)$ với một sai số cho phép $\delta$, như trong @cor:ccth-dispersion. Với ràng buộc công suất của chương này, $V$ là số trong @eq:gchn-dispersion [@polyanskiy2010].

## Sách khác

Cover và Thomas trình bày entropy vi phân trong Chương 8, kênh Gauss trong Chương 9 và bất đẳng thức công suất entropy trong Chương 17 [@coverthomas2006]. Polyanskiy và Wu trình bày bất đẳng thức công suất entropy trong Mục 3.8, các kênh Gauss trong Chương 20 và năng lượng cho một bit trong Chương 21 [@polyanskiywu2025].

## Lean

Mathlib có phân phối chuẩn dưới tên `ProbabilityTheory.gaussianReal` và độ phân kỳ của hai độ đo dưới tên `InformationTheory.klDiv` [@mathlib2026]. Chúng tôi không tìm thấy ở đó entropy vi phân và kênh Gauss. Bất đẳng thức `Real.log_le_sub_one_of_pos` là cơ sở của gần như mọi chứng minh trong chương này. @exr:gchn-lean-water dùng bất đẳng thức đó cho hai kênh.

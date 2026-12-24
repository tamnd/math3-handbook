---
title: "Ghi chú"
source: content/N20-geometric-measure-theory/05-densities-marstrand/notes.md
source_hash: "cc3d031d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1928, Besicovitch chứng minh rằng một tập phẳng có độ dài hữu hạn với mật độ $1$ hầu khắp nơi là khả trường [@besicovitch1928a; @besicovitch1938]. Marstrand xét các tập phẳng có số chiều khác vào năm 1954, và định lý về các phép chiếu nằm trong cùng bài báo đó [@marstrand1954]. Định lý rằng một mật độ trong $\mathbb{R}^n$ đòi hỏi số chiều nguyên nằm trong bài báo năm 1964 của ông [@marstrand1964]. Preiss đưa ra các độ đo tiếp xúc và chứng minh @thm:mdns-preiss vào năm 1987 [@preiss1987]. Sự phân loại của Kowalski và Preiss cũng có từ năm đó [@kowalskipreiss1987].

Bổ đề Frostman có từ công trình của ông về các thế vị và dung lượng năm 1935 [@frostman1935]. Kaufman đưa ra chứng minh ngắn của định lý phép chiếu vào năm 1968 [@kaufman1968].

## Đi tiếp từ đây

Các độ đo tiếp xúc trở lại trong cuốn sách này dưới dạng các nón tiếp xúc của các dòng, các varifold và các mặt cực tiểu. Ở đó, một thương đơn điệu làm cho mật độ tồn tại tại mọi điểm.

## Sách khác

[@mattila1995] trình bày các mật độ, các độ đo tiếp xúc, các năng lượng và các phép chiếu với chứng minh đầy đủ. [@delellis2008] là một giáo trình về định lý Preiss. [@mattila2015] dùng biến đổi Fourier cho các năng lượng, các phép chiếu và các tập Kakeya. [@falconer2014] là một cuốn sách nhập môn về các fractal.

Thư viện Mathlib [@mathlib2026] có độ đo Hausdorff và phép so sánh `MeasureTheory.Measure.le_hausdorffMeasure`, mà @exr:mdns-lean dùng.

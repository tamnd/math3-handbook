---
title: Ghi chú
source: content/P1-probability/01-probability-spaces/notes.md
source_hash: "8719acd8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Xác suất ra đời từ các trò chơi may rủi, và trong hai thế kỷ nó chỉ sống trên các không gian mẫu hữu hạn và trên hình học của diện tích. Cây kim của Buffon, từ năm 1777, là một trong những bài toán đầu tiên của xác suất hình học, nơi khả năng xảy ra một biến cố là một tỉ số diện tích [@buffon1777]. Cuốn sách kinh điển của William Feller (1968) kể lại phần lớn câu chuyện thời kỳ đầu này bằng các ví dụ rời rạc [@feller1968].

Khoảng năm 1900, các bài toán có vô hạn kết cục cho thấy “đồng khả năng” không phải là một chỉ dẫn an toàn. Năm 1902, Henri Lebesgue xây dựng một độ dài cho nhiều tập hơn hẳn các khoảng, với tính cộng tính đếm được [@lebesgue1902]. Ba năm sau, Giuseppe Vitali chỉ ra rằng không có độ dài nào như vậy đo được mọi tập con của đường thẳng, bằng tập của @sec:ps-vitali [@vitali1905].

Andrey Kolmogorov hợp nhất hai dòng chảy này năm 1933 [@kolmogorov1933]. Cuốn sách ngắn của ông định nghĩa không gian xác suất là một không gian độ đo có tổng khối lượng 1, như ở @def:probability-space, và xây dựng trên nền tảng đó lý thuyết về biến ngẫu nhiên và về dãy vô hạn các phép thử. Patrick Billingsley (1995) trình bày lý thuyết độ đo đằng sau khung này cùng với xác suất [@billingsley1995].

## Đọc thêm

Charles Grinstead và Laurie Snell (1997) xuất phát từ mô phỏng và các mô hình hữu hạn, với nhiều chương trình [@grinstead1997]. Joseph Blitzstein và Jessica Hwang (2019) đưa ra nhiều bài toán giải mẫu và nhiều câu chuyện ở trình độ của chương này [@blitzstein2019]. Geoffrey Grimmett và David Stirzaker (2020) phát biểu các tiên đề như ở đây và dùng chúng trong rất nhiều ví dụ [@grimmett2020]. Về cách xây dựng xác suất đều trên một khoảng, bạn hãy chờ học phần giải tích N6 hoặc đọc các chương đầu của Billingsley (1995) [@billingsley1995].

## Lean

Mathlib đi theo khung của Kolmogorov. Một không gian xác suất là một kiểu `Ω` với một instance `MeasurableSpace Ω` (chính là σ-đại số) và một độ đo `P : Measure Ω` với `IsProbabilityMeasure P` (nói rằng `P univ = 1`). Các quy tắc của @sec:ps-rules là những định lý của Mathlib, chẳng hạn: `MeasureTheory.measure_union`, `MeasureTheory.measure_mono` và `MeasureTheory.measure_iUnion_le` (@exr:ps-lean-union-bound dùng định lý cuối cùng). Có một khác biệt quan trọng: một độ đo trong Mathlib gán cho mọi tập con một giá trị thuộc $[0, \infty]$ thông qua độ đo ngoài của nó, còn tính cộng tính đếm được thì đúng cho các tập đo được.

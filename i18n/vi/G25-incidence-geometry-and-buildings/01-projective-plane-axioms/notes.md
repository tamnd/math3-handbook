---
title: "Ghi chú"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/notes.md
source_hash: "ff429551"
translator: agent
reviewed_by: ""
---

## Lịch sử

Moulton công bố mặt phẳng của ông năm 1902 [@moulton1902]. Tên bài báo của ông nói về một hình học đơn giản không phải là hình học Desargues. Trong bài báo của ông, các đường thẳng có hệ số góc dương bị gãy. Phép phản xạ $(x, y) \mapsto (-x, y)$ biến các mặt phẳng của ông thành các mặt phẳng $M_c$ của @exr:plax-moulton-factor. Hall đưa ra các mặt phẳng tự do năm 1943, trong một bài báo dài cũng giới thiệu tọa độ cho mỗi mặt phẳng xạ ảnh [@hall1943]. Ông chỉ ra rằng một mặt phẳng tự do không chứa cấu hình khép nào, và đây là @thm:plax-free cho một tập $X$ không chứa cấu hình khép nào.

De Bruijn và Erdős công bố định lý của họ năm 1948 như một mệnh đề về các tập con của một tập hữu hạn [@debruijnerdos1948]. Một hệ quả nói về các điểm của mặt phẳng xạ ảnh thực, và bài báo cũng chứng minh hệ quả này theo một cách khác, từ một định lý của Gallai. Một chú thích trong bài báo nói rằng Szekeres cũng đã chứng minh định lý này. Chứng minh bằng hai tổng phân số được cho là của Motzkin hoặc Conway [@aigner2018, Chapter 11]. Mục 1.3 có chứng minh này, và @exr:plax-fisher cho một chứng minh khác bằng một ma trận.

Năm 1946, Baer nghiên cứu các phép cộng tuyến có một điểm bất động trên mỗi đường thẳng, trong đó có các phép cấp hai [@baer1946b]. Tên gọi mặt phẳng con Baer đến từ bài báo này. Bruck chứng minh cận của @thm:plax-bruck trong một bài báo về các tập hiệu [@bruck1955, Lemma 3.1]. Một tập hiệu modulo $n^2 + n + 1$ là thứ ta đã dùng trong @ex:plax-small-decks và trong @ex:plax-order-four.

## Đi tiếp từ đây

Chương 2 chứng minh rằng một mặt phẳng có mọi phép cộng tuyến có tâm mà ta có thể mong đợi khi và chỉ khi nó là mặt phẳng Desargues, và dựng tọa độ từ chúng. Chương 5 dùng các phép đếm của chương này cho định lý Bruck-Ryser. Chương 6 dựng các mặt phẳng cấp $9$ không phải là mặt phẳng Desargues. Chương 8 mở rộng @prop:plax-graph cho các đa giác suy rộng, và chúng cũng có một bổ sung tự do.

Trong Mathlib [@mathlib2026], tệp `Mathlib/Combinatorics/Configuration.lean` xem các điểm và các đường thẳng là hai kiểu `P` và `L` với một quan hệ `p ∈ l`. Lớp `Configuration.Nondegenerate` nói rằng hai điểm nằm trên nhiều nhất một đường thẳng chung, rằng mỗi đường thẳng không chứa một điểm nào đó, và mỗi điểm không nằm trên một đường thẳng nào đó. Lớp `Configuration.HasLines` thêm một đường thẳng qua hai điểm bất kỳ, và `Configuration.HasPoints` thêm một điểm chung của hai đường thẳng bất kỳ. Một `Configuration.ProjectivePlane` có cả hai, và thay cho P3, nó có ba điểm và ba đường thẳng ở một vị trí đặc biệt. Định lý `Configuration.HasLines.card_le` là bất đẳng thức của @thm:plax-de-bruijn-erdos, và `Configuration.ProjectivePlane.card_points` là phép đếm $n^2 + n + 1$. Mathlib không có bổ sung tự do, không có mặt phẳng con và không có phép cộng tuyến có tâm.

## Các sách khác

Cuốn của Hughes và Piper [@hughespiper1973] là giáo trình chuẩn về mặt phẳng xạ ảnh. Cuốn sách trình bày kỹ các mặt phẳng tự do, các mặt phẳng con và các phép cộng tuyến. Dembowski [@dembowski1968] gom lại những gì đã được biết về các hình học hữu hạn vào năm 1968, cùng với các nguồn. Tập bài giảng của Cameron [@cameronpps] đi nhanh từ các mặt phẳng tới các không gian xạ ảnh và các không gian cực, và tập bài giảng của Moorhouse [@moorhouse2007] có nhiều ví dụ về các mặt phẳng cấp nhỏ. Cả hai đều có thể đọc miễn phí.

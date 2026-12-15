---
title: Giả thuyết continuum và tiên đề chọn
source: content/F1-proofs/10-cardinality/08-continuum-choice.md
source_hash: "8360fc14"
translator: agent
reviewed_by: ""
---

Chương này đã tìm ra hai cỡ vô hạn: cỡ của $\mathbb{N}$, và cỡ lớn hơn của $\mathbb{R}$ và $\mathcal{P}(\mathbb{N})$. Định lý Cantor cho các cỡ ngày càng lớn hơn ở phía trên chúng. Còn hai câu hỏi mà chương này để ngỏ. Có cỡ nào nằm giữa hai cỡ đó không? Và có phải hai tập bất kỳ luôn so sánh được với nhau không? Cả hai câu hỏi dẫn ra ngoài tập sách này, tới các tiên đề của lý thuyết tập hợp. Mục này phát biểu chúng và kể lại những gì đã biết. Các chứng minh thuộc về F3, tập sách về lý thuyết tập hợp.

## Bản số

Với các tập hữu hạn, số $\lvert A \rvert$ đo cỡ của tập. Cantor cũng gán cỡ cho các tập vô hạn, và gọi chúng là các bản số. Cỡ của $\mathbb{N}$ được viết là $\aleph_0$, đọc là “alep không”, theo tên chữ cái đầu tiên của bảng chữ cái Hebrew. Vậy một tập có cỡ $\aleph_0$ khi và chỉ khi nó vô hạn đếm được. Cỡ của $\mathbb{R}$ được gọi là cỡ của continuum, từ cũ để chỉ đường thẳng. F3 định nghĩa bản số là các tập, sao cho mỗi tập có một bản số và hai tập có cùng bản số khi và chỉ khi chúng cùng lực lượng. Trong chương này ta chỉ cần các quan hệ $\approx$, $\preceq$ và $\prec$ giữa các tập.

## Giả thuyết continuum

::: remark rem:card-continuum-hypothesis (Giả thuyết continuum)
Mỗi tập con vô hạn của $\mathbb{R}$ mà Cantor mô tả được đều hoặc đếm được, hoặc cùng lực lượng với $\mathbb{R}$. Năm 1878, ông phỏng đoán rằng điều này luôn đúng [@cantor1878]. Đó là giả thuyết continuum: không có tập $S$ nào với $\mathbb{N} \prec S \prec \mathbb{R}$. Cantor cố chứng minh nó trong suốt phần đời còn lại. Năm 1900, David Hilbert đặt nó ở vị trí đầu tiên trong danh sách 23 bài toán cho thế kỷ mới. Năm 1938, Kurt Gödel chỉ ra rằng các tiên đề thông thường của lý thuyết tập hợp, tức là các tiên đề của Zermelo và Fraenkel cùng với tiên đề chọn, không bác bỏ được giả thuyết này [@godel1938]. Năm 1963, Paul Cohen chỉ ra rằng chúng cũng không chứng minh được nó [@cohen1963]. Vậy giả thuyết continuum độc lập với các tiên đề thông thường. Phương pháp của Cohen, gọi là phương pháp cưỡng bức (forcing), từ đó đã chỉ ra nhiều phát biểu khác cũng độc lập.
:::

Tính độc lập là một phát biểu về các chứng minh xuất phát từ tiên đề, và Chương 1 cùng Chương 3 cho biết một chứng minh là gì. Nó có nghĩa là một số mô hình của các tiên đề, tức là những thế giới tập hợp trong đó mọi tiên đề đều đúng, có một tập nằm giữa $\mathbb{N}$ và $\mathbb{R}$, còn những mô hình khác thì không. Các nhà lý thuyết tập hợp vẫn đang tìm hiểu những tiên đề mới nào sẽ giải quyết được câu hỏi này.

## Tiên đề chọn

Tiên đề chọn nói rằng với mỗi họ các tập khác rỗng, có một hàm chọn ra một phần tử từ mỗi tập của họ. Chương 5 dùng nó để dựng nghịch đảo phải của các toàn ánh, và @rem:card-countable-choice dùng một dạng yếu của nó.

::: remark rem:card-axiom-of-choice (Tiên đề chọn và việc so sánh cỡ)
Ernst Zermelo phát biểu tiên đề chọn năm 1904, và dùng nó để chứng minh rằng mỗi tập đều có thể được sắp thứ tự tốt [@zermelo1904]. Điều này có nghĩa là có thể sắp xếp các phần tử của nó sao cho mỗi tập con khác rỗng có một phần tử nhỏ nhất, như trong $\mathbb{N}$. Tiên đề này bị tranh cãi trong nhiều năm, vì nó khẳng định một hàm tồn tại mà không có quy tắc nào cho hàm đó. Công trình năm 1938 của Gödel chỉ ra rằng không thể bác bỏ nó từ các tiên đề khác, và công trình năm 1963 của Cohen chỉ ra rằng không thể chứng minh nó từ các tiên đề đó. Với tiên đề chọn, ta chứng minh được rằng hai tập bất kỳ đều so sánh được: với mọi tập $A$ và $B$, $A \preceq B$ hoặc $B \preceq A$. Năm 1915, Friedrich Hartogs chứng minh điều ngược lại: nếu hai tập bất kỳ đều so sánh được, thì tiên đề chọn đúng. Vậy “các cỡ luôn so sánh được” là thêm một dạng nữa của tiên đề này.
:::

Toán học ngày nay dùng tiên đề chọn một cách tự do, và cuốn sách này cùng thư viện Mathlib của Lean cũng vậy. Lean gọi nó là `Classical.choice`. Một số kết quả, như định lý Cantor và định lý Schröder-Bernstein, không cần đến phép chọn, và việc để ý khi nào một chứng minh thực hiện vô số lần chọn mà không có quy tắc là một thói quen tốt. Tiên đề này cũng có những hệ quả kỳ lạ. Chẳng hạn, nó cho phép cắt một quả cầu thành năm mảnh rồi ghép các mảnh lại, bằng các phép quay và phép dời, thành hai quả cầu có cùng kích thước với quả cầu ban đầu. Đây là nghịch lý Banach-Tarski, và các mảnh là những tập không có thể tích. F3 chứng minh sự tương đương của tiên đề chọn với định lý sắp thứ tự tốt và với bổ đề Zorn.

::: pitfall pit:card-ch-open
Giả thuyết continuum không phải là một bài toán mở theo nghĩa thông thường, đang chờ một chứng minh khéo léo. Người ta đã biết rằng các tiên đề thông thường không chứng minh được cũng không bác bỏ được nó. Một chứng minh nào tự nhận là đi từ các tiên đề này thì có chỗ sai.
:::

::: check chk:card-ch
1. Giả thuyết continuum liên quan tới hai cỡ nào?
2. Kết quả nào của chương này dùng một dạng yếu của tiên đề chọn, và kết quả nào không cần đến nó?
:::

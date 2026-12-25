---
title: "Kỳ vọng có điều kiện và phân tích ergodic"
source: content/N16-ergodic-theory/10-ergodic-decomposition/index.md
source_hash: "cc69b5ce"
translator: agent
reviewed_by: ""
---

Một hệ không ergodic có một phần, với độ đo nằm thực sự giữa $0$ và $1$, mà không quỹ đạo nào rời khỏi. Nếu phần này không ergodic, ta có thể cắt tiếp. Quá trình này có kết thúc không, và nó có kết thúc với các hệ ergodic không? Ánh xạ $(x, y) \mapsto (x, y + x)$ của xuyến cho thấy khó khăn. Nó biến mỗi đường tròn của @fig:edc-opening thành chính nó, và nó ergodic trên hầu mọi đường tròn đó. Nhưng các đường tròn nhiều không đếm được, và mỗi đường tròn có độ đo $0$.

Trong chương này ta xây dựng một độ đo trên mỗi phần từ các kỳ vọng có điều kiện. Mỗi hệ trên một không gian chuẩn là một trung bình của các hệ ergodic, theo một cách duy nhất. Trên mỗi nhân tử, một hệ là một họ các độ đo trên các thớ. Điều này dẫn tới các phép nối trên một nhân tử, và tới một đại số tuyến tính mà các vô hướng là các hàm của nhân tử. Chương 11 chứng minh định lý Furstenberg bằng các công cụ này.

::: figure fig:edc-opening {fig=n16-edc-opening width=0.95}
Đây là $60$ điểm đầu tiên của một quỹ đạo của $(x, y) \mapsto (x, y + x)$ trên mỗi đường tròn trong bốn đường tròn. Trên đường tròn $x = \frac13$ quỹ đạo có ba điểm. Trên ba đường tròn kia $x$ là số vô tỉ, và quỹ đạo lấp đầy đường tròn một cách đều đặn.
:::

## Mục tiêu

Sau chương này bạn có thể:

- đi từ một σ-đại số bất biến đến một ánh xạ nhân tử và ngược lại;
- tính các độ đo có điều kiện, và chứng minh rằng chúng tồn tại trên một không gian chuẩn;
- tìm các phần ergodic của một hệ, và chứng minh rằng chúng là ergodic và duy nhất;
- xây dựng phép nối độc lập tương đối trên một nhân tử, và dùng nó cho các tích phân của tích các kỳ vọng có điều kiện;
- chứng minh rằng hai hệ rời nhau bằng cách so sánh các hàm riêng của chúng.

## Kiến thức cần có

Từ tập này bạn cần các hệ chuẩn, các hệ khả nghịch và các nhân tử (@def:mps-standard, @def:mps-invertible, @def:mps-factor), σ-đại số $\mathcal{I}$ (@def:bkh-invariant-algebra, @lem:bkh-invariant) và định lý ergodic từng điểm (@thm:bkh-birkhoff). @sec:edc-joinings cũng dùng các hệ trộn yếu (@thm:wmx-eigenfunctions), phổ rời rạc (@def:kpm-discrete) và định nghĩa của một phép nối (@def:orn-joining). @sec:edc-unique dùng các điểm cực biên (@thm:uqe-extreme) và entropy (@def:kse-entropy). Từ P3 bạn cần kỳ vọng có điều kiện (@thm:cexp-existence-l1, @thm:cexp-properties), và từ N6 bạn cần định lý Riesz về các độ đo (@thm:rmk-riesz).

Trong chương này $(X, \mathcal{B}, \mu, T)$ là một hệ, tức là một không gian xác suất cùng với một ánh xạ bảo toàn độ đo. Một không gian chuẩn là một tập con Borel của một không gian mêtric compact, cùng với một độ đo xác suất trên các tập Borel của nó. Trong mỗi phát biểu ta nói rõ không gian có cần là chuẩn hay không, và $T$ có cần khả nghịch hay không.

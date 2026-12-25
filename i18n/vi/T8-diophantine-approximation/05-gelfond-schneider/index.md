---
title: "Định lý Gelfond-Schneider"
source: content/T8-diophantine-approximation/05-gelfond-schneider/index.md
source_hash: "622fee27"
translator: agent
reviewed_by: ""
---

Số $2^{\sqrt2}$ có phải là số đại số không? Các định lý của Chương 4 không nói gì ở đây, vì số mũ của $e$ trong $2^{\sqrt2} = e^{\sqrt2\log2}$ không phải là số đại số. Chương này chứng minh rằng số đó siêu việt. Cùng với nó, mọi lũy thừa $\alpha^\beta$ với $\alpha \neq 0, 1$ đại số và $\beta$ đại số vô tỉ cũng siêu việt (@fig:dgsc-power).

::: figure fig:dgsc-power {fig=t8-dgsc-power width=0.8}
Đồ thị của $2^x$. Các điểm đặc có $x$ hữu tỉ và có tung độ là số đại số. Điểm rỗng có $x = \sqrt2$. Theo định lý của chương này, hai tọa độ của nó không cùng là số đại số.
:::

Chứng minh dùng một khuôn mẫu sẽ trở lại trong mọi chương sau của quyển này. Ta giả sử rằng số đang xét là số đại số, và ta lập một hàm có nhiều không điểm. Một trong các giá trị của hàm khác không, và ta chặn giá trị này từ cả hai phía. Hai cận loại trừ nhau kết thúc chứng minh. Ta thực hiện khuôn mẫu này hai lần: với một định thức cho các số thực, và với bổ đề Siegel cho trường hợp tổng quát.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu định lý Gelfond-Schneider, cẩn thận với các giá trị của $\log\alpha$, và dùng nó để quyết định khi nào một lũy thừa hoặc một thương của các lôgarit là siêu việt;
- chặn dưới một số đại số khác không bằng mẫu số và nhà của nó;
- chứng minh bổ đề Siegel trên $\mathbb{Z}$ và trên một trường số, và tính cận của nó;
- chứng minh trường hợp thực bằng một định thức nội suy;
- theo dõi độ lớn của từng hằng số qua chứng minh của Gelfond, và nói mỗi giả thiết được dùng ở đâu;
- phát biểu định lý sáu hàm mũ, và cho biết tình trạng của giả thuyết bốn hàm mũ.

## Kiến thức cần có

Từ T2, bạn cần các [[number-field|trường số]], các phép nhúng của chúng, nhà của một số đại số (*house*, @def:nfld-house), chuẩn (@prop:nrmd-embeddings) và các cơ sở nguyên. Từ N5, bạn cần công thức tích phân Cauchy (@thm:cif-integral-formula) và nguyên lý môđun cực đại (@cor:cif-maximum-boundary). Từ Chương 4, ta dùng việc $\log\alpha$ siêu việt với $\alpha \neq 0, 1$ đại số (@cor:dlwt-functions), nhưng chỉ để giải thích vì sao chứng minh chia cho các lũy thừa của nó. Một bài tập dùng định lý Minkowski về các dạng tuyến tính, trong Chương 5 của T2 (@prop:geon-linear-forms).

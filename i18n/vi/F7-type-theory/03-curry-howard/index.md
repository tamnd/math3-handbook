---
title: "Tương ứng Curry-Howard"
source: content/F7-type-theory/03-curry-howard/index.md
source_hash: "ef8b9fa7"
translator: agent
reviewed_by: ""
---

Chương 2 gán cho mỗi hạng thức λ một kiểu, và các quy tắc của nó trông giống các quy tắc của logic: quy tắc ${\to}\mathrm{E}$ cho một phép áp dụng là modus ponens, và quy tắc ${\to}\mathrm{I}$ cho một phép trừu tượng hóa là quy tắc của F2 chứng minh một phép kéo theo từ một phép suy dẫn dưới một giả thiết. Chương này chỉ ra rằng sự giống nhau đó là chính xác. Một kiểu là một công thức, một hạng thức có kiểu đó là một phép suy dẫn của công thức trong suy diễn tự nhiên trực giác, và một bước rút gọn của hạng thức loại bỏ một đường vòng khỏi phép suy dẫn. @fig:cuho-opening cho thấy một phép suy dẫn và hạng thức của nó đặt cạnh nhau.

::: figure fig:cuho-opening {fig=f7-cuho-opening width=1.0}
Một chứng minh dưới hai dạng. Bên trái, phép suy dẫn trong suy diễn tự nhiên của $(p \to q) \to (q \to r) \to p \to r$, với các nhãn $1$, $2$, $3$ trên các giả thiết và trên các quy tắc rút bỏ chúng. Bên phải, hạng thức chứng minh của nó, $\lambda x_1{:}p \to q.\lambda x_2{:}q \to r.\lambda x_3{:}p.x_2(x_1 x_3)$, dưới dạng một cây. Mỗi quy tắc ${\to}\mathrm{I}$ có nhãn $n$ là một $\lambda x_n$, mỗi quy tắc ${\to}\mathrm{E}$ là một phép áp dụng, và mỗi giả thiết có nhãn $n$ là biến $x_n$.
:::

Chương bắt đầu từ cách đọc của Brouwer, Heyting và Kolmogorov, trong đó một chứng minh là một phép dựng và một chứng minh của một phép kéo theo là một phương pháp. Tương ứng của Curry và Howard làm cho cách đọc này chính xác: nó biến các phép suy dẫn thành các hạng thức và các hạng thức thành các phép suy dẫn, mỗi lần một phép nối. Khi đó tính chuẩn hóa mạnh của Chương 2 trở thành một định lý về các chứng minh: mọi phép suy dẫn đều đưa được về một dạng chuẩn tắc, các phép suy dẫn chuẩn tắc có tính chất công thức con, và vì thế logic là phi mâu thuẫn và có tính chất tuyển. Ba công cụ quyết định logic trực giác chứng minh được gì. Một cuộc tìm kiếm hạng thức tìm ra một chứng minh hoặc chỉ ra rằng không có chứng minh nào. Các mô hình Kripke cho một ngữ nghĩa mà đối với nó logic là đúng đắn và đầy đủ, nên một công thức không có chứng minh có một phản mô hình hữu hạn. Và phép dịch của Gödel và Gentzen nhúng logic cổ điển vào logic trực giác. Gói Go `examples/F7/cuho` biến các phép suy dẫn của bộ kiểm tra của F2 thành các hạng thức và ngược lại, loại bỏ các đường vòng kèm một vết, tìm kiếm các hạng thức và các phản mô hình, và dựng mô hình chính tắc của chứng minh tính đầy đủ, để mỗi khẳng định về một công thức trong văn bản đều kiểm tra được trên máy tính.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một công thức của logic trực giác như một kiểu, và một phép suy dẫn như một hạng thức, theo cả hai chiều;
- tìm các đường vòng trong một phép suy dẫn, loại bỏ chúng, và dùng các phép suy dẫn chuẩn tắc để chứng minh tính phi mâu thuẫn, tính chất công thức con và tính chất tuyển;
- quyết định bằng một cuộc tìm kiếm hạng thức xem một công thức dựng bằng $\to$, $\wedge$ và $\bot$ có suy dẫn được theo lối trực giác hay không;
- dựng một phản mô hình Kripke cho một công thức không suy dẫn được, và chứng minh tính đúng đắn và tính đầy đủ của logic trực giác đối với các mô hình Kripke hữu hạn;
- dịch một phép suy dẫn cổ điển thành một phép suy dẫn trực giác bằng phủ định kép, và nói Lean làm gì với logic cổ điển.

## Kiến thức cần có

Bạn cần Chương 2: các phán đoán định kiểu (@def:stlc-typing), các tích và các tổng của @sec:stlc-rules, tính bảo toàn kiểu qua rút gọn (@thm:stlc-subject-reduction) và phương pháp của Tait (@sec:stlc-tait). Từ F2 bạn cần suy diễn tự nhiên (@def:pnd-rule, @def:pnd-derivation), [[intuitionistic-logic|logic trực giác]] (@def:pnd-intuitionistic) và bộ kiểm tra của @alg:pnd-check, mà các chương trình của chương này đọc định dạng văn bản của nó cho các phép suy dẫn. Từ F4 bạn cần cách đọc mệnh đề là kiểu trong Lean (@def:typ-propositions-as-types).

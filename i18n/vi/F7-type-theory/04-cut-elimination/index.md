---
title: "Phép tính dãy suy diễn và khử cắt"
source: content/F7-type-theory/04-cut-elimination/index.md
source_hash: "e354a2ef"
translator: agent
reviewed_by: ""
---

Chương 3 đã chứng minh rằng mọi phép suy dẫn của suy diễn tự nhiên có thể đưa về một dạng chuẩn, và từ các dạng chuẩn rút ra tính chất công thức con, tính phi mâu thuẫn và tính chất tuyển. Chương này chứng minh cùng các sự kiện đó trong một phép tính khác, phép tính dãy suy diễn của Gentzen. Một dãy suy diễn $\Gamma \Rightarrow C$ nói rằng các công thức của $\Gamma$ cho ta $C$. Mỗi quy tắc của phép tính đưa vào một phép nối, ở bên phải mũi tên hoặc ở bên trái, và quy tắc duy nhất mà tiền đề có thể chứa một công thức không xuất hiện trong kết luận của nó là phép cắt. Hauptsatz của Gentzen nói rằng không cần đến phép cắt. @fig:cutel-opening cho thấy một phép suy dẫn có một phép cắt và phép suy dẫn không có phép cắt mà chứng minh của Hauptsatz tạo ra từ nó.

::: figure fig:cutel-opening {fig=f7-cutel-opening width=1.0}
Một dãy suy diễn, hai phép suy dẫn. Bên trái, một phép suy dẫn của $p \wedge q \Rightarrow q$ với một phép cắt trên $q \wedge p$, được tạo từ hạng thức chứng minh $\lambda x{:}p \wedge q.\operatorname{fst} \langle \operatorname{snd} x, \operatorname{fst} x \rangle$ của Chương 3; phép cắt và hai quy tắc cho $q \wedge p$ phía trên nó được đánh dấu. Bên phải, phép suy dẫn không có phép cắt mà chương trình của @alg:cutel-eliminate tạo ra từ nó. Các số dưới các cây là kích thước của chúng, $8$ và $2$ quy tắc.
:::

Đọc từ dưới lên, một quy tắc không phải phép cắt là một bước của việc tìm kiếm chứng minh, và mọi công thức trong quá trình tìm kiếm là một phần của công thức xuất phát. Điều này khiến phép tính dãy suy diễn là chỗ tự nhiên cho các thủ tục quyết định, và chương kết thúc với hai thủ tục như vậy. Phép tính G4ip của Dyckhoff thay đổi quy tắc cho phép kéo theo ở bên trái để việc tìm kiếm không thể lặp vô hạn, và phép tính cổ điển LK, với nhiều công thức ở bên phải, quyết định các hằng đúng cổ điển mà hoàn toàn không cần quay lui. Gói Go `examples/F7/seq` kiểm tra các phép suy dẫn, biến hạng thức chứng minh thành phép suy dẫn và ngược lại, khử các phép cắt kèm một vết, chứng minh và bác bỏ các dãy suy diễn bằng G4ip, đọc ra công thức nội suy từ các phép suy dẫn và chạy LK, để bạn có thể chạy lại mỗi ví dụ của văn bản. Tactic `itauto` của Lean là một cài đặt của G4ip, và ta dùng nó bên cạnh chương trình.

## Mục tiêu

Sau chương này, bạn có thể:

- suy dẫn các dãy suy diễn trong phép tính LJ và kiểm tra một phép suy dẫn theo từng quy tắc;
- chứng minh rằng phép làm yếu và phép co là chấp nhận được, và dùng các bổ đề nghịch đảo;
- chuyển đổi giữa suy diễn tự nhiên và phép tính dãy suy diễn, và xem một phép cắt như một đường vòng;
- chứng minh Hauptsatz bằng quy nạp theo công thức cắt và chiều cao của các tiền đề, và cho biết kích thước của một phép suy dẫn có thể tăng thế nào khi các phép cắt của nó bị khử;
- rút ra từ các phép suy dẫn không có phép cắt tính chất công thức con, tính phi mâu thuẫn, tính chất tuyển, tính quyết định được và nội suy Craig;
- chạy bộ chứng minh G4ip của Dyckhoff và bộ chứng minh cổ điển LK, và đọc các phép suy dẫn cùng các nhánh thất bại của chúng.

## Kiến thức cần có

Bạn cần Chương 3: hạng thức chứng minh (@def:cuho-proof-term) và tương ứng Curry-Howard (@thm:cuho-curry-howard), đường vòng và hạng thức chuẩn tắc (@def:cuho-detour), và các mô hình Kripke của @sec:cuho-kripke, là các mô hình bác bỏ những dãy suy diễn không có phép suy dẫn. Từ Chương 2, bạn cần bổ đề thế (@prop:stlc-substitution). Từ F2, bạn cần suy diễn tự nhiên (@def:pnd-rule, @def:pnd-intuitionistic), [[subformula|công thức con]] (@def:plf-subformula), phép gán chân trị (@def:plf-truth-assignment) và bổ đề König (@thm:psc-konig). @sec:cutel-g4ip dùng các thứ tự không có dãy giảm vô hạn, và chứng minh sự kiện duy nhất về chúng mà nó cần.

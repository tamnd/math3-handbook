---
title: Tính đúng đắn và tính đầy đủ của logic mệnh đề
source: content/F2-logic/04-propositional-completeness/index.md
source_hash: "9829f9ee"
translator: agent
reviewed_by: ""
---

Chương 1 định nghĩa $\Gamma \models \varphi$ bằng chân trị: mỗi phép gán chân trị làm mọi công thức của $\Gamma$ đúng đều làm $\varphi$ đúng. Chương 3 định nghĩa $\Gamma \vdash \varphi$ bằng chứng minh: có một phép suy dẫn của suy diễn tự nhiên kết thúc bằng $\varphi$ và có các giả thiết mở nằm trong $\Gamma$. Thoạt nhìn hai định nghĩa không có gì chung. Một định nghĩa nói về các hàm từ các biến vào $\{0, 1\}$, còn định nghĩa kia nói về các cây hữu hạn gồm các công thức. Chương này chứng minh rằng chúng trùng nhau. @fig:pnd-opening của Chương 3 cho thấy một phép suy dẫn, và @fig:psc-opening cho thấy hai chiều của sự trùng nhau này.

::: figure fig:psc-opening {fig=f2-psc-opening width=0.95}
Hai quan hệ của chương. Bên trái, $\Gamma \vdash \varphi$: một cây hữu hạn gồm các công thức được dựng bằng các quy tắc của Chương 3. Bên phải, $\Gamma \models \varphi$: một điều kiện trên mọi phép gán chân trị. Tính đúng đắn đi từ trái sang phải (@sec:psc-soundness), và tính đầy đủ đi từ phải sang trái (@sec:psc-completeness). Tính compact (@sec:psc-compactness) suy ra từ hai điều đó, vì một phép suy dẫn chỉ dùng hữu hạn giả thiết.
:::

Chiều từ $\vdash$ sang $\models$ là tính đúng đắn: mỗi quy tắc giữ chân trị, nên mỗi công thức suy dẫn được đều đúng ở nơi các giả thiết đúng. Chứng minh là một phép quy nạp trên phép suy dẫn. Chiều từ $\models$ sang $\vdash$ là tính đầy đủ, và nó khó hơn. Với một tập $\Gamma$ mà từ đó $\varphi$ không suy dẫn được, ta phải dựng một phép gán chân trị làm $\Gamma$ đúng và $\varphi$ sai. Ta dựng nó từ chính các công thức. Ta mở rộng $\Gamma \cup \{\neg \varphi\}$ thành một tập quyết định mỗi công thức, và đọc phép gán ra từ tập đó.

Hai kết quả theo sau. Tính suy dẫn được từ một tập hữu hạn là quyết định được, nhờ một bảng chân trị. Và một tập công thức là thỏa được khi mỗi tập con hữu hạn của nó thỏa được: đây là định lý compact. Ta chứng minh tính compact lần thứ hai bằng một bổ đề về các cây vô hạn, bổ đề König, và dùng nó để tô màu các bản đồ vô hạn và để lát mặt phẳng. Chương 7 chứng minh cùng các định lý này cho logic bậc nhất, và chứng minh của nó đi theo kế hoạch của chương này từng bước một.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh định lý đúng đắn bằng quy nạp trên phép suy dẫn, và dùng một phép gán chân trị để chỉ ra rằng một công thức không suy dẫn được;
- chỉ ra bằng một bảng ba giá trị rằng một công thức không suy dẫn được trong logic trực giác;
- làm việc với các tập phi mâu thuẫn và tập phi mâu thuẫn tối đại, và chứng minh bổ đề Lindenbaum;
- chứng minh định lý đầy đủ qua bổ đề chân trị, và quyết định tính suy dẫn được bằng một bảng chân trị;
- chứng minh định lý compact theo hai cách, bằng tính đầy đủ và bằng bổ đề König;
- áp dụng tính compact cho các tập điều kiện vô hạn, như các phép tô màu bản đồ vô hạn và các cách lát mặt phẳng.

## Kiến thức cần có

Bạn cần Chương 1 và Chương 3 của cuốn sách này. Từ Chương 1: phép gán chân trị và sự mở rộng của chúng lên các công thức (@def:plf-truth-assignment, @thm:plf-valuation-extension), tập thỏa được (@def:plf-satisfiable), hệ quả ngữ nghĩa (@def:plf-consequence, @prop:plf-consequence-unsat) và quy nạp theo công thức (@thm:plf-induction-formulas). Từ Chương 3: phép suy dẫn (@def:pnd-derivation, @def:pnd-derivable), quy tắc RAA, quy nạp trên phép suy dẫn (@lem:pnd-induction-derivations), và các sự kiện về phép suy dẫn của @sec:pnd-derived-rules. Từ F1 bạn cần [[countable-set|tập đếm được]] (@def:countable) và tập đếm được các danh sách hữu hạn của F1, Chương 10 (@prop:card-finite-sequences). Chương 2 chỉ được dùng cho chương trình của @sec:psc-soundness.

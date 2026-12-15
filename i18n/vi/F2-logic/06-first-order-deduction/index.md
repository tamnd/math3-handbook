---
title: Suy diễn tự nhiên cho logic bậc nhất
source: content/F2-logic/06-first-order-deduction/index.md
source_hash: "8fb338af"
translator: agent
reviewed_by: ""
---

Chương 3 đã cho các quy tắc chứng minh cho các phép nối, và Chương 5 đã cho các công thức bậc nhất cùng nghĩa của chúng. Chương này nối hai phần đó lại. Nó thêm các quy tắc cho $\forall$, $\exists$ và $=$ vào các quy tắc của Chương 3, và nó chứng minh rằng hệ mới chỉ suy dẫn ra các hệ quả. Các quy tắc chép lại các bước của các chứng minh trong F1. Để chứng minh “với mọi $x$, $P(x)$”, ta lấy một $x$ tùy ý và chứng minh $P(x)$. Để dùng “có một $x$ với $P(x)$”, ta nói “gọi $c$ là một phần tử như vậy” và đi tiếp với $c$.

::: figure fig:fnd-opening {fig=f2-fnd-opening width=0.95}
Một phép suy dẫn của $\forall x \, (P(x) \wedge Q(x)) \to \forall x \, P(x)$ (bên trái) và cùng chứng minh đó viết thành một đoạn văn (bên phải). Bước ${\forall}\mathrm{I}$, được tô màu, kết luận $\forall x \, P(x)$ từ $P(x)$. Bước này được phép vì biến $x$ không tự do trong giả thiết mở $\forall x \, (P(x) \wedge Q(x))$: đó chính là nghĩa của “$x$ là tùy ý”.
:::

@fig:fnd-opening cho thấy điểm mới chính. Chữ “tùy ý” trở thành một điều kiện trên các biến, điều kiện biến riêng, và một bộ kiểm tra có thể thử nó. Không có điều kiện này, các quy tắc suy dẫn ra những mệnh đề sai, như @sec:fnd-forall cho thấy.

Chương có ba phần. @sec:fnd-forall tới @sec:fnd-equality cho các quy tắc cho các lượng từ và cho đẳng thức, và @sec:fnd-practice dùng chúng cho các luật của F1, cho công thức người uống rượu và cho các tiên đề của nhóm. @sec:fnd-soundness chứng minh rằng mỗi công thức suy dẫn được là một hệ quả, và @sec:fnd-theories áp dụng điều này cho các lý thuyết và tính phi mâu thuẫn của chúng. @sec:fnd-checking mở rộng bộ kiểm tra của Chương 3 cho các quy tắc mới, và @sec:fnd-lean trình bày cùng các quy tắc đó dưới dạng các tactic của Lean.

## Mục tiêu

Học xong chương này, bạn có thể:

- dùng các quy tắc ${\forall}\mathrm{I}$, ${\forall}\mathrm{E}$, ${\exists}\mathrm{I}$, ${\exists}\mathrm{E}$ và các quy tắc cho đẳng thức, và kiểm tra các điều kiện phụ của chúng;
- tìm các phép suy dẫn của các công thức bậc nhất, như các luật phủ định của các lượng từ và công thức người uống rượu;
- chứng minh định lý đúng đắn bằng quy nạp trên phép suy dẫn, và dùng một phản mô hình để chỉ ra rằng một công thức không có phép suy dẫn nào;
- chỉ ra rằng một lý thuyết có một mô hình thì phi mâu thuẫn, và phát biểu định lý suy diễn cho các câu;
- kiểm tra các phép suy dẫn bậc nhất bằng chương trình, với phép thử biến riêng nằm trong cùng lượt duyệt với các phép thử khác.

## Kiến thức cần có

Bạn cần Chương 3: các quy tắc suy luận, các phép suy dẫn, các giả thiết mở và các giả thiết đã rút bỏ, và quy nạp trên phép suy dẫn (@def:pnd-rule, @def:pnd-derivation, @def:pnd-open-assumption, @def:pnd-derivable, @lem:pnd-induction-derivations, @alg:pnd-check). Từ Chương 4 bạn cần định lý đúng đắn và các tập phi mâu thuẫn (@thm:psc-soundness, @def:psc-consistent). Từ Chương 5 bạn cần công thức, biến tự do, sự thỏa mãn, hệ quả và phép thế (@def:fol-formula, @def:fol-free-occurrence, @def:fol-satisfaction, @def:fol-consequence, @def:fol-substitutable, @thm:fol-coincidence, @thm:fol-substitution). Từ F1 bạn cần lượng từ [[universal-quantifier|phổ dụng]] và lượng từ [[existential-quantifier|tồn tại]] và các chứng minh của F1, Chương 2 và Chương 3.

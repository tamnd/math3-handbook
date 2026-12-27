---
title: Phạm trù làm giàu
source: content/F14-monoidal-categories/07-enriched-categories/index.md
source_hash: "296be195"
translator: agent
reviewed_by: ""
---

Bạn có thể hợp thành một cấu xạ $x \to y$ với một cấu xạ $y \to z$. Bạn cũng có thể cộng khoảng cách từ $x$ đến $y$ với khoảng cách từ $y$ đến $z$, và tổng ít nhất bằng khoảng cách từ $x$ đến $z$. Hai hình của @fig:enrc-two-readings có cùng một hình dạng. Đó có phải là ngẫu nhiên không?

::: figure fig:enrc-two-readings {fig=f14-enrc-two-readings width=0.95}
Hai cách đọc cùng một tam giác. Bên trái: phép hợp thành các cấu xạ. Với $2$ cấu xạ $x \to y$ và $3$ cấu xạ $y \to z$, có $6$ cặp. Bên phải: bất đẳng thức tam giác cho các khoảng cách $2$ và $3$. Tổng $5$ của chúng ít nhất bằng khoảng cách từ $x$ đến $z$.
:::

Không phải ngẫu nhiên. Các quy tắc của một phạm trù vẫn có nghĩa nếu ta thay các tập $\operatorname{Hom}(x, y)$ bằng các vật của một phạm trù monoidal $\mathcal{V}$ bất kỳ. Với các không gian vectơ, ta được các phạm trù tuyến tính. Với các giá trị chân lý, ta được các tiền thứ tự. Với các khoảng cách và phép cộng, ta được một loại không gian mêtric tổng quát hơn, trong đó đường về có thể dài hơn đường đi. Mục cuối tìm lại các dãy Cauchy của một không gian mêtric trong một định nghĩa nói về các cặp liên hợp.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các phạm trù, hàm tử và phép biến đổi làm giàu trên các tập hợp, không gian vectơ, giá trị chân lý và khoảng cách;
- nói mệnh đề nào cần một phép bện, một phép đối xứng, một hom trong hay các giới hạn, và đổi cơ sở;
- tính với hom trong $(v - u)^+$ của $[0, \infty]$, với các đối tensor và với các giới hạn có trọng;
- chứng minh bổ đề Yoneda yếu và mạnh, và mô tả bổ sung đầy đủ của một không gian mêtric bằng các cặp liên hợp.

## Kiến thức cần có

Từ F6 bạn cần [[yoneda-lemma|bổ đề Yoneda]] với @cor:yon-iso, các giới hạn, và từ Chương 10 của quyển đó các phép bện (@def:mcc-braided), các phạm trù monoidal đóng (@def:mcc-closed) và tính nhất quán (@thm:mcc-coherence). Từ Chương 1 bạn cần các hàm tử monoidal lỏng (@sec:mnct-functors) và các không gian phân bậc (@def:mnct-graded). Các Chương 2 đến 6 không cần thiết. Để đọc @sec:enrc-lawvere và @sec:enrc-cauchy, bạn cần các không gian mêtric và [[completion|bổ sung đầy đủ]] từ N3 (@def:ms-metric-space, @def:cmpl-cauchy, @thm:cmpl-completion-exists).

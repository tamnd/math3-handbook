---
title: Tính đầy đủ và bổ sung đầy đủ
source: content/N3-real-analysis/03-complete-spaces/index.md
source_hash: "fea789b2"
translator: agent
reviewed_by: ""
---

Các số hữu tỉ có những lỗ hổng. Các xấp xỉ thập phân $1$, $1.4$, $1.41$, $1.414$, $\dots$ của $\sqrt 2$ là các số hữu tỉ, và kể từ một chỗ nào đó trở đi, hai số bất kỳ trong chúng gần nhau tùy ý. Thế nhưng không số hữu tỉ nào là giới hạn của chúng, vì $\sqrt 2$ không phải là số hữu tỉ. Trong N1, tiên đề đầy đủ lấp các lỗ hổng này, và tiêu chuẩn Cauchy suy ra từ nó: một dãy số thực có các số hạng tiến sát nhau thì có giới hạn.

::: figure fig:cmpl-opening {fig=n3-cmpl-opening width=1}
Các xấp xỉ thập phân của $\sqrt 2$ dưới dạng một chuỗi các lần phóng to. Mỗi hàng chia một khoảng thành mười phần và tô màu phần chứa $\sqrt 2$, và hàng tiếp theo phóng to phần đó. Các đầu mút trái $1$, $1.4$, $1.41$, $1.414$ là các số hữu tỉ và tiến sát nhau, nhưng điểm mà chúng dồn về không phải là số hữu tỉ.
:::

Chương này đặt cùng câu hỏi đó trong mỗi không gian mêtric. Một dãy có các số hạng tiến sát nhau là một dãy Cauchy, và một không gian trong đó mỗi dãy Cauchy đều hội tụ là đầy đủ. Chuỗi phóng to của @fig:cmpl-opening cho thấy một dãy Cauchy của $\mathbb{Q}$ không có giới hạn trong $\mathbb{Q}$. Các không gian $\mathbb{R}^m$, $\ell^1$, $\ell^2$, $\ell^\infty$, $B(X)$ và $C[a, b]$ với khoảng cách đều là đầy đủ, còn $C[a, b]$ với khoảng cách $L^1$ thì không. Trong một không gian đầy đủ, một dãy lồng nhau các tập đóng có đường kính co về $0$ có đúng một điểm chung. Mỗi không gian mêtric nằm như một tập con trù mật trong một không gian đầy đủ, gọi là bổ sung đầy đủ của nó, và một ánh xạ liên tục đều thác triển được lên bổ sung đầy đủ. Bổ sung đầy đủ của $\mathbb{Q}$ là $\mathbb{R}$, và bổ sung đầy đủ của $\mathbb{Q}$ theo khoảng cách $p$-adic là một trường mới, trường các số $p$-adic, trong đó $-1$ có thể có căn bậc hai.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh một dãy trong một không gian mêtric là một dãy Cauchy, và chỉ ra rằng một dãy Cauchy không có giới hạn;
- xác định một không gian mêtric có đầy đủ hay không, và dùng sự kiện rằng các tập con đóng của một không gian đầy đủ là đầy đủ;
- chứng minh rằng $B(X)$, $C[a, b]$, $\ell^2$ và $\ell^\infty$ là đầy đủ, còn $C[a, b]$ với khoảng cách $L^1$ thì không;
- dùng các tập đóng lồng nhau trong một không gian đầy đủ để tìm một điểm;
- dựng bổ sung đầy đủ của một không gian mêtric từ các lớp dãy Cauchy, và thác triển các ánh xạ liên tục đều lên nó;
- tính các chữ số của một căn bậc hai trong các số $p$-adic.

## Kiến thức cần có

Từ Chương 1, bạn cần không gian mêtric, tập bị chặn, đường kính, các không gian dãy, $B(X)$, khoảng cách $L^1$, khoảng cách $p$-adic và phép đẳng cự (@def:ms-metric-space, @def:ms-bounded, @def:ms-diameter, @def:ms-sequence-spaces, @thm:ms-uniform-distance, @prop:ms-l1-distance, @def:ms-p-adic, @def:ms-isometry). Từ Chương 2, bạn cần giới hạn, tập đóng và các dãy của chúng, bao đóng và tập trù mật (@def:mtop-limit, @thm:mtop-closed-sequential, @thm:mtop-closure-limits, @def:mtop-dense). Từ N1, bạn cần dãy Cauchy các số thực và tiêu chuẩn Cauchy (@def:cauchy-sequence, @thm:cauchy-criterion), tiên đề đầy đủ (@def:reals-complete-field), các khoảng lồng nhau (@prop:reals-nested-intervals), tính liên tục đều (@def:uniformly-continuous) và giới hạn đều của các hàm liên tục (@thm:uniform-limit-continuous). Từ F1, bạn cần quan hệ tương đương và tập thương (@def:equivalence-relation, @def:quotient-set, @prop:well-defined-quotient-map).

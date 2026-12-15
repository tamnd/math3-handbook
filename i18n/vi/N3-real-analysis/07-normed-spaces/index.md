---
title: Hội tụ đều, không gian định chuẩn và C(K)
source: content/N3-real-analysis/07-normed-spaces/index.md
source_hash: "4121aaff"
translator: agent
reviewed_by: ""
---

N1 đã nghiên cứu sự hội tụ đều của các hàm thực, và Chương 1 biến nó thành sự hội tụ trong không gian $B(X)$ các hàm bị chặn với khoảng cách đều. Chương này đi xa hơn theo cách nhìn đó. Một dãy hàm trở thành một dãy điểm của một không gian, và một câu hỏi về các hàm trở thành một câu hỏi về không gian này. Trong @fig:nsp-opening, đồ thị của các $f_n$ đi vào một dải quanh đồ thị của $f$, và các điểm $f_n$ đi vào một hình cầu quanh điểm $f$.

::: figure fig:nsp-opening {fig=n3-nsp-opening width=1}
Hai cách nhìn sự hội tụ đều. Bên trái, đồ thị của $f_4$ và $f_8$ nằm trong dải có nửa bề rộng $\varepsilon$ quanh đồ thị của $f$. Bên phải, các hàm là những điểm của không gian $C[0, 1]$, và các điểm $f_n$ với $n \ge 4$ nằm trong hình cầu bán kính $\varepsilon$ quanh $f$.
:::

Các không gian hàm và không gian dãy của những chương trước có nhiều cấu trúc hơn một mêtric. Chúng là các không gian vectơ, và khoảng cách của chúng đến từ một độ dài, chuẩn, vốn hành xử tốt với tổng và bội. Một không gian như vậy là một không gian định chuẩn, và một không gian định chuẩn đầy đủ là một không gian Banach. Không gian $C(K)$ các hàm liên tục trên một không gian mêtric compact là một không gian Banach, và $\ell^1$, $\ell^2$ và $\ell^\infty$ cũng vậy.

Tính đầy đủ cho một phép thử đối với chuỗi: trong một không gian Banach, mỗi chuỗi có tổng các chuẩn hữu hạn đều hội tụ. Tiêu chuẩn M của Weierstrass chính là phép thử này trong không gian $B(X)$. Tích phân và đạo hàm là các ánh xạ tuyến tính giữa các không gian định chuẩn, và chương này hỏi ánh xạ tuyến tính nào là liên tục. Câu trả lời là các ánh xạ bị chặn. Tích phân là một trong số đó, còn đạo hàm thì không. Chương kết thúc với các không gian hữu hạn chiều, nơi mọi chuẩn đều tương đương và hình cầu đơn vị đóng là compact. Một bổ đề của Riesz chỉ ra rằng hình cầu đơn vị đóng không compact trong bất kỳ không gian định chuẩn nào khác.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra các tiên đề của một chuẩn, và tính chuẩn của các dãy và các hàm trong $\ell^p$, $B(X)$ và $C(K)$;
- xác định một dãy ánh xạ có hội tụ đều hay không, và dùng sự hội tụ đều để chỉ ra rằng một giới hạn là liên tục;
- chứng minh rằng một không gian định chuẩn là đầy đủ, hoặc tìm một dãy Cauchy không có giới hạn;
- dùng tiêu chuẩn M, và chuyển qua giới hạn dưới dấu tích phân và dưới dấu đạo hàm;
- tính hoặc chặn chuẩn toán tử của một ánh xạ tuyến tính, chẳng hạn một toán tử tích phân, và chỉ ra rằng một ánh xạ tuyến tính không bị chặn;
- dùng sự tương đương của các chuẩn trong không gian hữu hạn chiều, và bổ đề Riesz trong không gian vô hạn chiều;
- tính một chuẩn sup với một cận sai số được bảo đảm bằng một chương trình.

## Kiến thức cần có

Từ Chương 1, bạn cần các không gian $\ell^1$, $\ell^2$, $\ell^\infty$ và $B(X)$ (@def:ms-sequence-spaces, @thm:ms-uniform-distance). Từ Chương 3, bạn cần các không gian đầy đủ và tính đầy đủ của $B(X)$ (@def:cmpl-complete, @prop:cmpl-cauchy-bounded, @thm:cmpl-closed-subspace, @thm:cmpl-bounded-functions). Từ Chương 4 và 5, bạn cần các tập compact, định lý giá trị cực trị và tính liên tục đều (@def:cpt-compact, @thm:cpt-heine-borel, @thm:mcont-extreme-value, @thm:mcont-heine-cantor). Từ N1, bạn cần sự hội tụ đều của các hàm thực và tích phân Riemann (@def:uniform-convergence, @thm:uniform-limit-continuous, @thm:uniform-limit-derivative, @thm:riemann-criterion).

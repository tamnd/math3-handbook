---
title: "Một giếng thế trên đường thẳng"
source: content/N12-spectral-theory/08-essential-spectrum/01-essp-opening.md
source_hash: "983c1e15"
translator: agent
reviewed_by: ""
---

Cho $H_V = -\frac{d^2}{dx^2} + V$ trên $L^2(\mathbb{R})$ với $V = -c \operatorname{sech}^2 x$ và $c > 0$. Thế này bị chặn và thực, nên $H_V$ tự liên hợp trên $H^2(\mathbb{R})$ theo phần 3 của @prop:sadj-sum-product. Viết $s = \operatorname{sech} x$ và $t = \tanh x$, nên $s' = -st$, $t' = s^2$ và $t^2 = 1 - s^2$. Khi đó
$$ s'' = s - 2s^3 , \qquad (s^2)'' = 4s^2 - 6s^4 , \qquad (st)'' = st - 6s^3 t . $$ {#eq:essp-sech-derivatives}
Với $c = 2$, đẳng thức thứ nhất cho $-s'' - 2s^2 \cdot s = -s$, nên $\operatorname{sech} x$ là một hàm riêng với trị riêng $-1$, như trong @ex:ston-sech-well. Với $c = 6$, hai đẳng thức kia cho $H_V s^2 = -4 s^2$ và $H_V (st) = -st$. Vậy giếng sâu hơn có các trị riêng $-4$ và $-1$, với một hàm riêng chẵn và một hàm riêng lẻ.

Các hàm này giảm như $e^{-|x|}$ và $e^{-2|x|}$, nên chúng thuộc $H^2(\mathbb{R})$. Với $E = k^2 > 0$, phương trình $H_V u = E u$ cũng có nghiệm, là $(\tanh x - ik) e^{ikx}$ với $c = 2$ (@exr:essp-sech-one), nhưng chúng không giảm và không phải là hàm riêng. Toán tử tự do $H_0 = -\frac{d^2}{dx^2}$ có phổ $[0, \infty)$ và không có trị riêng (@prop:spub-laplacian). Vậy có vẻ như giếng thế thêm các trị riêng ở dưới $0$ và giữ nguyên $[0, \infty)$.

Có hai câu hỏi tiếp theo. $[0, \infty)$ có còn nằm trong phổ không, và vì sao một nhiễu loạn có thể thêm các điểm mà không thể bỏ đi nửa đường thẳng? Có những trị riêng khác ở dưới $0$ không? Chương này trả lời câu hỏi thứ nhất cho mọi thế giảm dần tại vô cực. Phần của phổ không thể dịch chuyển là phổ cốt yếu, và định lý Weyl nói rằng phần này của $H_0$ và của $H_V$ là như nhau. @exr:essp-sech-family trả lời câu hỏi thứ hai cho các giếng $-n(n + 1) \operatorname{sech}^2 x$.

::: check chk:essp-opening
1. Chứng minh rằng $\lVert \operatorname{sech} \rVert^2 = 2$ và $\lVert \operatorname{sech}^2 \rVert^2 = \frac43$.
2. Vì sao hai hàm riêng của giếng $-6 \operatorname{sech}^2 x$ trực giao với nhau? Nêu hai lý do.
:::

---
title: Tóm tắt
source: content/N1-calculus/07-derivative/summary.md
source_hash: "2fc29609"
translator: agent
reviewed_by: ""
---

- Đạo hàm của $f$ tại $a$ là giới hạn của tỉ sai phân: $f'(a) = \lim_{h \to 0} \big(f(a + h) - f(a)\big)/h$ (@def:derivative). Nó là hệ số góc của tiếp tuyến $y = f(a) + f'(a)(x - a)$ (@def:tangent-line) và là tốc độ biến thiên của $f$ tại $a$.
- $f$ khả vi tại $a$ với $f'(a) = L$ khi và chỉ khi $f(a + h) = f(a) + Lh + h\,\varepsilon(h)$ với $\varepsilon(h) \to 0 = \varepsilon(0)$ (@prop:linear-approximation). Tiếp tuyến là đường thẳng duy nhất đi qua $(a, f(a))$ có sai số nhỏ so với $h$.
- Hàm khả vi thì liên tục (@thm:differentiable-continuous). Mệnh đề đảo sai tại một điểm góc ($|x|$), tại một tiếp tuyến thẳng đứng ($\sqrt[3]{x}$) và tại một dao động ($x\sin(1/x)$).
- Các quy tắc: $(f + g)' = f' + g'$, $(cf)' = cf'$, $(fg)' = f'g + fg'$ và $(f/g)' = (f'g - fg')/g^2$ (@thm:derivative-rules); $(x^n)' = n x^{n - 1}$ (@prop:power-rule).
- Quy tắc dây chuyền: $(f \circ g)'(a) = f'(g(a))\,g'(a)$ (@thm:chain-rule).
- Nếu $f$ liên tục và đơn điệu ngặt và $f'(a) \ne 0$, thì $(f^{-1})'(f(a)) = 1/f'(a)$ (@thm:inverse-derivative). Từ đó, $(x^r)' = r x^{r - 1}$ với $r$ hữu tỉ và $x > 0$ (@cor:der-rational-power).
- Đạo hàm cấp cao: $f'' = (f')'$ và $f^{(n)} = (f^{(n - 1)})'$ (@def:higher-derivative). $f$ thuộc lớp $C^k$ khi $f^{(k)}$ tồn tại và liên tục (@def:class-ck); $x^k|x|$ thuộc lớp $C^k$ và không thuộc lớp $C^{k+1}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f'$ | đạo hàm của $f$, với giá trị $f'(a)$ tại $a$ | @sec:der-definition |
| $\frac{df}{dx}$ | đạo hàm của $f$, theo ký hiệu của Leibniz | @sec:der-definition |
| $f'_{+}$, $f'_{-}$ | đạo hàm bên phải và đạo hàm bên trái của $f$ tại $a$ | @sec:der-definition |
| $f''$, $f^{(n)}$ | đạo hàm cấp hai và đạo hàm cấp $n$ | @sec:der-higher |
| $C^k$, $C^\infty$ | các hàm có $k$ đạo hàm liên tục, và các hàm trơn | @sec:der-higher |

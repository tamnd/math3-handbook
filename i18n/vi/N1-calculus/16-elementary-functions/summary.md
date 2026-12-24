---
title: Tóm tắt
source: content/N1-calculus/16-elementary-functions/summary.md
source_hash: "c3e34e59"
translator: agent
reviewed_by: ""
---

- Hàm mũ là $\exp x = \sum x^n/n!$ (@def:exp). Chuỗi hội tụ tuyệt đối với mọi $x$. Tích Cauchy cho $\exp(x + y) = \exp x \exp y$ (@thm:exp-add), và phép lấy đạo hàm từng số hạng cho $\exp' = \exp$ (@thm:exp-derivative). $\exp$ dương và tăng ngặt, $\exp x \ge 1 + x$, $\exp 1 = e$, và $\exp r = e^r$ với $r$ hữu tỉ.
- Lôgarit tự nhiên là hàm ngược của $\exp : \mathbb{R} \to (0, \infty)$ (@def:log). Nó biến tích thành tổng (@prop:log-rules), $\ln' x = 1/x$, và $\ln x = \int_1^x dt/t$ (@prop:elem-log-integral).
- Với $a > 0$, lũy thừa với số mũ thực là $a^x = \exp(x \ln a)$ (@def:real-power). Nó thỏa mãn các tính chất của lũy thừa (@prop:power-rules), và $(x^r)' = r x^{r-1}$ với $r$ thực và $x > 0$.
- $\exp$ tăng nhanh hơn mọi lũy thừa, còn $\ln$ tăng chậm hơn mọi lũy thừa dương (@prop:exp-dominates-polynomials, @prop:elem-log-slow); $(1 + x/n)^n \to e^x$ (@prop:elem-exp-limit).
- Máy tính tìm $e^x$ dưới dạng $2^k e^r$ với $|r| \le (\ln 2)/2$ và một chuỗi ngắn cho $e^r$ (@alg:exp-series), và tìm $\sin x$ theo cùng cách với $|r| \le \pi/4$ (@alg:sin-series).
- Sin và côsin là tổng của chuỗi của chúng (@def:sin, @def:cos). $\sin' = \cos$, $\cos' = -\sin$ (@thm:sin-cos-derivatives), $\sin^2 + \cos^2 = 1$ (@prop:sin-sq-add-cos-sq), và các công thức cộng đúng (@prop:elem-addition).
- Hàm côsin có một không điểm dương nhỏ nhất, nằm giữa $\sqrt2$ và $1.5925$ (@thm:pi-well-defined), và $\pi$ bằng hai lần không điểm này (@def:pi). $\sin$ và $\cos$ có chu kỳ $2\pi$, các không điểm của chúng nằm đúng chỗ mà chương trình phổ thông đặt chúng (@prop:elem-periodic), và $t \mapsto (\cos t, \sin t)$ chạy đúng một vòng quanh đường tròn đơn vị trên $[0, 2\pi)$ (@prop:elem-circle).
- $\tan = \sin/\cos$ có $\tan' = 1 + \tan^2$ (@def:tan); hàm ngược của nó trên $(-\pi/2, \pi/2)$ là $\arctan$ (@def:arctan), với $\arctan' x = 1/(1 + x^2)$. Lấy tích phân một tổng hình học hữu hạn cho $\pi/4 = 1 - 1/3 + 1/5 - \cdots$ (@prop:leibniz-pi), với sai số không quá $1/(2n + 1)$.
- $\sinh$ và $\cosh$ là phần lẻ và phần chẵn của $\exp$ (@def:sinh, @def:cosh). Chúng thỏa mãn $\cosh^2 - \sinh^2 = 1$ và vạch nên một hypebol (@prop:elem-hyperbolic).
- $\sum_{k \le n} 1/k! < e < \sum_{k \le n} 1/k! + 1/(n!\,n)$, và $e$ là số vô tỉ (@prop:e-irrational). Từ $\sin x < x < \tan x$ (@prop:elem-sin-x-tan), ta có $n \sin(\pi/n) < \pi < n \tan(\pi/n)$, và $\pi$ là số vô tỉ (@thm:pi-irrational).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\exp x$ | hàm mũ, tổng của chuỗi các $x^n/n!$ | @sec:elem-exp |
| $\ln x$ | lôgarit tự nhiên, hàm ngược của exp | @sec:elem-log |
| $a^x$ | lũy thừa với số mũ thực $\exp(x \ln a)$, với $a > 0$ và $x$ thực | @sec:elem-powers |
| $\sin x$ | hàm sin, tổng của chuỗi lũy thừa của nó | @sec:elem-sin-cos |
| $\cos x$ | hàm côsin, tổng của chuỗi lũy thừa của nó | @sec:elem-sin-cos |
| $\pi$ | số $\pi$, hai lần không điểm dương nhỏ nhất của $\cos$, xấp xỉ 3.14159 | @sec:elem-pi |
| $\tan x$ | hàm tang, $\sin x/\cos x$ | @sec:elem-tan-arctan |
| $\arctan x$ | hàm arctang, hàm ngược của $\tan$ trên $(-\pi/2, \pi/2)$ | @sec:elem-tan-arctan |
| $\sinh x$ | hàm sin hyperbolic, $(e^x - e^{-x})/2$ | @sec:elem-hyperbolic |
| $\cosh x$ | hàm côsin hyperbolic, $(e^x + e^{-x})/2$ | @sec:elem-hyperbolic |

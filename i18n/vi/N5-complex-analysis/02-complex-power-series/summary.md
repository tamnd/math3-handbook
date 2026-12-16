---
title: Tóm tắt
source: content/N5-complex-analysis/02-complex-power-series/summary.md
source_hash: "e4b55164"
translator: agent
reviewed_by: ""
---

- Một chuỗi lũy thừa $\sum a_n (z - c)^n$ hội tụ tuyệt đối trên đĩa hội tụ $|z - c| < R$ của nó, với $1/R = \limsup |a_n|^{1/n}$ (@thm:cps-cauchy-hadamard). Trên đường tròn thì điều gì cũng có thể xảy ra (@ex:cps-boundary).
- Tổng của một chuỗi lũy thừa chỉnh hình trong đĩa của nó, và $a_n = f^{(n)}(c)/n!$ (@thm:cps-holomorphic, @prop:cps-coefficients).
- Hàm mũ thỏa $e^{z + w} = e^z e^w$ và $e^{x + iy} = e^x(\cos y + i \sin y)$. Các chu kỳ của nó là $2\pi i \mathbb{Z}$ (@thm:cps-exp-add, @prop:cps-euler-formula, @thm:cps-exp-periodic). @alg:cps-exp tính nó khi $|z|$ lớn.
- Sin và côsin phức chỉ có các không điểm thực (@prop:cps-trig-zeros).
- Hai nhánh của lôgarit trên một miền chênh nhau $2\pi i k$, và $L'(z) = 1/z$ (@thm:cps-branches). Lôgarit chính sống trên mặt phẳng có vết cắt, và không có nhánh nào trên $\mathbb{C} \setminus \{0\}$ (@prop:cps-no-global-log).
- Lũy thừa là $z^a = e^{a L(z)}$ với một nhánh $L$, và $(1 + z)^a = \sum \binom{a}{n} z^n$ với $|z| < 1$ (@def:cps-power, @prop:cps-binomial).
- Một chuỗi lũy thừa là giải tích trong đĩa của nó (@thm:cps-recentering), và các hàm giải tích là chỉnh hình (@cor:cps-analytic-holomorphic).

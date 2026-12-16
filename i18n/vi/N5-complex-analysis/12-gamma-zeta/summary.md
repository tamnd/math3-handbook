---
title: Tóm tắt
source: content/N5-complex-analysis/12-gamma-zeta/summary.md
source_hash: "873a188e"
translator: agent
reviewed_by: ""
---

- Một phần tử hàm là một hàm chỉnh hình trên một đĩa. Một thác triển dọc một đường là một dãy các phần tử trên các đĩa phủ đường đó, và kết quả cuối của nó không phụ thuộc vào dãy (@def:gz-function-element, @def:gz-continuation-path, @thm:gz-uniqueness).
- Các thác triển dọc các đường đồng luân với các đầu mút cố định thì trùng nhau. Trên một miền đơn liên, một phần tử thác triển được dọc mọi đường thì mở rộng được lên toàn miền (@thm:gz-monodromy). Dọc các đường quanh $0$, $\log z$ và $\sqrt z$ thay đổi giá trị.
- Một chuỗi có thể có đường tròn hội tụ của nó là biên tự nhiên, như $\sum z^{2^n}$ (@def:gz-natural-boundary, @prop:gz-lacunary). Định lý khoảng trống Hadamard cho nhiều ví dụ hơn nữa (@thm:gz-gap).
- Tích phân Euler xác định $\Gamma$ trên $\operatorname{Re} z > 0$, và $\Gamma(z + 1) = z \Gamma(z)$ thác triển nó lên $\mathbb{C}$ trừ các số nguyên $n \le 0$, nơi nó có các cực điểm đơn với thặng dư $\frac{(-1)^n}{n!}$ (@thm:gz-gamma-continuation, @prop:gz-gamma-residues).
- Giới hạn Gauss và tích Weierstrass cho thấy $\frac1\Gamma$ là hàm nguyên, nên $\Gamma$ không có không điểm (@thm:gz-gamma-product, @cor:gz-gamma-no-zeros). Công thức phản xạ $\Gamma(z) \Gamma(1 - z) = \frac{\pi}{\sin \pi z}$ và công thức nhân đôi suy ra từ đó (@thm:gz-reflection, @thm:gz-duplication). Hàm beta bằng $\frac{\Gamma(a) \Gamma(b)}{\Gamma(a + b)}$ (@def:gz-beta, @prop:gz-beta-gamma).
- Hàm zeta $\sum n^{-s}$ chỉnh hình trên $\operatorname{Re} s > 1$ và bằng tích Euler trên các số nguyên tố, nên nó không có không điểm ở đó (@def:gz-zeta, @thm:gz-euler-product). Nó thác triển lên $\operatorname{Re} s > 0$ với một cực điểm đơn tại $1$ có thặng dư $1$ (@thm:gz-zeta-continuation).
- Hàm theta thỏa $\theta(\frac1t) = \sqrt t \, \theta(t)$ (@def:gz-theta, @prop:gz-theta). Cùng với tích phân Riemann, nó cho phương trình hàm $\Lambda(s) = \Lambda(1 - s)$ với $\Lambda(s) = \pi^{-s/2} \Gamma(\frac s2) \zeta(s)$, và thác triển của $\zeta$ lên $\mathbb{C} \setminus \{1\}$ (@thm:gz-functional-equation).
- $\zeta$ có các không điểm tầm thường $-2, -4, -6, \dots$, và $\zeta(-n) = (-1)^n \frac{B_{n + 1}}{n + 1}$ (@prop:gz-zeta-bernoulli). Các không điểm khác của nó nằm trong dải $0 \le \operatorname{Re} s \le 1$, đối xứng qua đường thẳng $\operatorname{Re} s = \frac12$.
- $\zeta(1 + it) \ne 0$, theo bất đẳng thức $3 + 4 \cos \phi + \cos 2\phi \ge 0$ (@thm:gz-no-zeros-line). Đây là đầu vào giải tích của định lý số nguyên tố $\pi(x) \sim \frac{x}{\ln x}$ (@thm:gz-prime-number). Giả thuyết Riemann nói rằng mọi không điểm trong dải nằm trên đường thẳng $\operatorname{Re} s = \frac12$.
- Chuỗi Lanczos cùng với công thức phản xạ tính $\Gamma$, và các trọng số Borwein tính $\zeta$. Các lần đổi dấu của hàm Hardy tìm ra các không điểm $14.1347$, $21.0220$ và $25.0109$ trên đường tới hạn (@alg:gz-lanczos, @alg:gz-zeta).

---
title: 'Các số Liouville và tính siêu việt của $e$ và $\pi$'
source: content/T8-diophantine-approximation/03-liouville-e-pi/index.md
source_hash: "a36dcc93"
translator: agent
reviewed_by: ""
---

Làm thế nào để chứng minh rằng một số không phải là nghiệm của đa thức khác không nào với hệ số nguyên? Trong @fig:dliu-constant, các chữ số thập phân của một số cho thấy điều đó: các phân số xấp xỉ nó quá tốt. Với $e$ và $\pi$, không phân số nào đủ tốt. Khi đó chứng minh cần một mẫu số cho nhiều số.

::: figure fig:dliu-constant {fig=t8-dliu-constant width=0.95}
Trong hình là $30$ chữ số thập phân đầu tiên của hằng số Liouville, và các phân số có mẫu số $10$, $10^2$, $10^6$ và $10^{24}$. Mỗi dãy chữ số không liên tiếp cho một phân số tốt hơn nhiều so với những gì mẫu số của nó gợi ra.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- nói tập các số Liouville lớn theo nghĩa nào, và nhỏ theo nghĩa nào;
- biến một dãy phân số tốt thành một cận dưới cho mọi phân số;
- chứng minh bằng tích phân Hermite rằng $e$ và $\pi$ siêu việt;
- kể ra bốn bước của một chứng minh tính siêu việt;
- chứng minh rằng $\pi$ không phải là số Liouville.

## Kiến thức cần có

Từ A5, bạn cần các [[algebraic-number|số đại số]], định lý Liouville về xấp xỉ (@thm:aclo-liouville) và các đa thức đối xứng (@thm:splf-symmetric-fundamental). Từ N3, bạn cần định lý Baire (@cor:baire-category), từ N6 là số chiều Hausdorff (@def:haus-dimension), và từ N5 là tích phân dọc theo một đoạn thẳng (@thm:cint-primitive-integral). @sec:dliu-zeta-two dùng hàm Chebyshev của T1 (@def:cheb-theta-psi) và tích phân kép suy rộng của N2. Từ Chương 2 của tập này, bạn cần số mũ vô tỉ (@def:dcfr-irrationality-exponent).

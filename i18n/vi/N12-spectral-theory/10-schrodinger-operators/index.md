---
title: "Các toán tử Schrödinger: dao động tử điều hòa và nguyên tử hiđrô"
source: content/N12-spectral-theory/10-schrodinger-operators/index.md
source_hash: "3fe7e0dd"
translator: agent
reviewed_by: ""
---

Một **toán tử Schrödinger** là một toán tử $-\Delta + V$ trên $L^2(\mathbb{R}^n)$, với một hàm thực $V$ gọi là thế. Có thể giải chính xác hai toán tử trong số đó. Một là dao động tử $-\frac{d^2}{dx^2} + x^2$, với các trị riêng $1, 3, 5, \ldots$. Hai là hiđrô $-\Delta - 1/|x|$ trên $L^2(\mathbb{R}^3)$, với các trị riêng $-1/(4n^2)$ có bội $n^2$ ở dưới phổ cốt yếu $[0, \infty)$ (@fig:schr-opening). Chương này chứng minh cả hai điều đó bằng các công cụ của các Chương 4 đến 9. Từ đó, chương rút ra nhân nhiệt của dao động tử, định lý virial và các cận dưới của nguyên tử.

::: figure fig:schr-opening {fig=n12-schr-opening width=0.95}
(a) Các trị riêng $-1/(4n^2)$ của hiđrô với $n = 1, \ldots, 8$, ở dưới phổ cốt yếu $[0, \infty)$ (được tô màu), với bốn bước chuyển Balmer từ $n = 3, 4, 5, 6$ xuống $n = 2$ vẽ bằng các mũi tên. (b) Các vạch Balmer tại các tần số $\frac14 - \frac1{n^2}$, lấy tần số thứ nhất làm đơn vị; chúng dồn lại về phía giới hạn $\frac95$ (nét đứt), tức là tần số $\frac14$ tính theo đơn vị này.
:::

## Mục tiêu

Sau chương này bạn có thể:

- giải dao động tử bằng các toán tử bậc thang, và tính nhân nhiệt của nó bằng công thức Mehler;
- phát biểu các hệ thức giao hoán chính tắc ở dạng Weyl và giải dao động tử trong $n$ chiều;
- đưa một toán tử Schrödinger xuyên tâm trong $\mathbb{R}^3$ về các toán tử trên nửa đường thẳng bằng các hàm điều hòa cầu;
- chứng minh rằng phổ của hiđrô là $\{ -1/(4n^2) : n \ge 1 \} \cup [0, \infty)$, với bội $n^2$;
- dùng định lý virial và cận $-\Delta - Z/|x| \ge -Z^2/4$, và tính các trị riêng xuyên tâm.

## Kiến thức cần có

Từ các Chương 4 và 5: dao động tử (@prop:spub-oscillator) và nhóm co giãn (@prop:ston-dilation). Từ Chương 7: định lý Kato (@thm:krel-kato) và các cận của nó. Từ các Chương 8 và 9: phổ cốt yếu của hiđrô (@ex:essp-hydrogen) và vô hạn trị riêng của nó (@thm:mmax-coulomb-infinite). Từ N8: các hàm Hermite (@def:plch-hermite) và bất đẳng thức Heisenberg. Từ N7, N6 và N3: toán tử lớp vết, tọa độ cực, định lý Stone-Weierstrass và định lý Picard-Lindelöf.

Các quy ước của Chương 8 vẫn được dùng: $\langle x, y \rangle$ tuyến tính theo $y$, và $H_0 = -\Delta$. Trong chương này, dao động tử là $-\frac{d^2}{dx^2} + x^2$, và $r = |x|$ trong $\mathbb{R}^3$.

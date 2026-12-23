---
title: "Nghe ra diện tích của mặt trống"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/01-trid-opening.md
source_hash: "2490d4cf"
translator: agent
reviewed_by: ""
---

Các trị riêng Dirichlet của hình vuông $Q = (0, \pi)^2$ là các số $j^2 + k^2$ với $j, k \ge 1$ (@ex:qfrm-box). Đếm các trị riêng nhỏ hơn $\lambda$ chính là đếm các điểm nguyên trong một phần tư hình tròn, và số đếm này không có công thức đóng. Một số đếm được làm trơn thì có.

::: example ex:trid-square-trace (Vết nhiệt của hình vuông)
Với $0 < t \le 1$,
$$ \sum_{j, k \ge 1} e^{-t(j^2 + k^2)} = \frac{\pi}{4t} - \frac12 \sqrt{\frac{\pi}{t}} + \frac14 + r(t) , \qquad 0 < r(t) \le \frac{2\pi}{t} \, e^{-\pi^2/t} . $$ {#eq:trid-square-trace}
Tổng này là $S(t)^2$ với $S(t) = \sum_{j \ge 1} e^{-tj^2}$. Theo ký hiệu của @thm:psum-theta, $2S(t) + 1 = \vartheta(t/\pi) = \sqrt{\pi/t} \, \vartheta(\pi/t)$, nên $S(t) = a + \delta$ với $a = \frac12 \sqrt{\pi/t} - \frac12$ và $\delta = \sqrt{\pi/t} \sum_{m \ge 1} e^{-\pi^2 m^2/t}$. Khi đó $a^2$ cho ba số hạng, và $r = \delta (2a + \delta)$. Với $t \le 1$, tổng trong $\delta$ không quá $1.01 \, e^{-\pi^2/t}$, từ đó có cận đã nêu.
:::

Hình vuông có diện tích $|Q| = \pi^2$ và chu vi $|\partial Q| = 4\pi$. Vậy số hạng thứ nhất là $|Q| / (4\pi t)$, số hạng thứ hai là $-|\partial Q| / (8\sqrt{\pi t})$, còn hằng số $\frac14$ đến từ bốn góc (@exr:trid-polygon). Do đó các trị riêng xác định diện tích và chu vi. Năm 1966, Kac hỏi các trị riêng Dirichlet của một miền phẳng xác định miền đó đến mức nào [@kac1966]. Năm 1992, Gordon, Webb và Wolpert tìm ra hai đa giác khác nhau có cùng các trị riêng [@gordonwebbwolpert1992].

Với một tập mở tổng quát $U$ có $|U| < \infty$, không có công thức nào, nhưng số hạng thứ nhất vẫn còn đúng (@sec:trid-heat-trace), và như thế là đủ cho định luật Weyl (@sec:trid-weyl). Các Mục 2 đến 4 dựng các iđêan vết, và Mục 5 dùng chúng để đếm các trạng thái liên kết.

::: check chk:trid-opening
1. Tính ba số hạng của @eq:trid-square-trace tại $t = 0.1$.
2. Hình vuông cạnh $a$ có các trị riêng $(\pi/a)^2 (j^2 + k^2)$. Tìm ba số hạng của nó, và kiểm tra rằng hằng số không phụ thuộc vào $a$.
:::

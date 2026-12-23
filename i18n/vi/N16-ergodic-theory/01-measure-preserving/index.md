---
title: "Các hệ bảo toàn độ đo và ví dụ"
source: content/N16-ergodic-theory/01-measure-preserving/index.md
source_hash: "9a95b18a"
translator: agent
reviewed_by: ""
---

Hãy lấy số $0.1$, nhân đôi nó rồi bỏ phần nguyên. Hãy làm lại như vậy nhiều lần. Một máy tính nói rằng quỹ đạo tới $0$ sau $55$ bước và ở lại đó. Tính bằng tay, bạn được $\frac{1}{10}, \frac15, \frac25, \frac45, \frac35$ rồi lại $\frac15$, nên quỹ đạo chạy mãi qua bốn điểm. @fig:mps-opening cho thấy cả hai câu trả lời. Câu trả lời nào đúng, và mỗi câu trả lời nói gì về quỹ đạo của một số khác?

::: figure fig:mps-opening {fig=n16-mps-opening width=0.95}
Đây là $70$ bước đầu tiên của $x \mapsto 2x \bmod 1$ từ $0.1$. Trên: trong số dấu phẩy động, quỹ đạo đi theo quỹ đạo thật trong khoảng $50$ bước, và nó bằng $0$ từ bước $55$ trở đi. Dưới: quỹ đạo chính xác của $\frac{1}{10}$ có chu kỳ $4$ từ điểm thứ hai trở đi.
:::

Hai điểm xuất phát mà một máy tính không phân biệt được lại có hai quỹ đạo khác nhau. Vì vậy cuốn sách này không hỏi một điểm đi tới đâu. Nó hỏi tập các điểm đi tới một nơi cho trước lớn bao nhiêu, và với nhiều ánh xạ độ lớn này không thay đổi theo thời gian. Chương này định nghĩa những ánh xạ như vậy và xây dựng các ví dụ mà mọi chương sau đều dùng. Nó cũng nói khi nào một hệ không thể tách thành hai phần.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng một ánh xạ bảo toàn một độ đo, từ một vài tập hoặc từ các hệ số Fourier;
- xây dựng các phép quay, các ánh xạ của xuyến, các phép dịch Bernoulli và các phép dịch Markov, và nói những hệ nào trong số đó khả nghịch;
- tìm và kiểm tra một mật độ bất biến nhờ toán tử chuyển;
- tạo ra các hệ mới bằng tích, tích lệch và nhân tử, và làm cho một hệ trở thành khả nghịch;
- đọc ra tính khả nghịch và tính ergodic từ toán tử $f \mapsto f \circ T$;
- chứng minh theo năm cách rằng một hệ là ergodic hay không;
- tính các quỹ đạo chính xác và các mật độ bất biến.

## Kiến thức cần có

Từ N6 bạn cần độ đo ảnh (@def:mfn-image), định lý duy nhất cho các độ đo hữu hạn (@thm:salg-uniqueness), định lý Tonelli (@thm:fub-tonelli), phép đổi biến (@thm:cvar-change-of-variables) và định lý Riesz (@thm:rmk-riesz). Từ N3 bạn cần định lý Stone và Weierstrass (@thm:sw-stone-weierstrass). Từ P3 bạn cần định lý mở rộng và luật 0-1 của Kolmogorov (@thm:indep-kolmogorov-extension, @thm:indep-kolmogorov-01). N10 có các phép dịch và các tập trụ (@def:symb-shift, @def:symb-cylinder).

Độ đo Lebesgue là $m$, trên $[0, 1)$, trên đường thẳng và trên xuyến $\mathbb{T}^d = \mathbb{R}^d / \mathbb{Z}^d$. Một tập không là một tập có độ đo $0$.

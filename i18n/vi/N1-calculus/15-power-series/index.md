---
title: Chuỗi lũy thừa
source: content/N1-calculus/15-power-series/index.md
source_hash: "f30caf0b"
translator: agent
reviewed_by: ""
---

Với $|x| < 1$, chuỗi hình học cho $1 + x + x^2 + \cdots = \frac{1}{1 - x}$, và với $|x| \ge 1$ nó phân kỳ, điều này là tự nhiên, vì $1/(1 - x)$ không xác định tại $x = 1$. Bây giờ thay $x$ bằng $-x^2$:
$$ 1 - x^2 + x^4 - x^6 + \cdots = \frac{1}{1 + x^2} \qquad\text{với } |x| < 1 . $$
Hàm $1/(1 + x^2)$ xác định và trơn trên toàn bộ $\mathbb{R}$, nhưng chuỗi dừng lại tại $|x| = 1$ theo cùng một cách. @fig:ps-opening cho thấy cả hai. Vì sao chuỗi thứ hai dừng lại ở nơi hàm số không có khuyết điểm nào?

::: figure fig:ps-opening {fig=n1-geometric-partial-sums width=1}
Các tổng riêng của hai chuỗi hình học. (a) $1/(1 - x)$ và các tổng riêng $s_2$, $s_5$ và $s_{10}$ của $\sum x^n$. Chúng gần trùng với hàm số bên trong $(-1, 1)$, và hàm số tăng không bị chặn tại $x = 1$. (b) $1/(1 + x^2)$ và các tổng riêng bậc 4, 10 và 20 của $\sum (-1)^n x^{2n}$. Chúng tách khỏi hàm số tại $|x| = 1$, mặc dù hàm số không có khuyết điểm nào tại đó.
:::

Một chuỗi lũy thừa $\sum c_n x^n$ là một đa thức bậc vô hạn. Chương này chứng minh rằng một chuỗi lũy thừa hội tụ trên một khoảng, đối xứng qua 0, với một bán kính mà các hệ số xác định. Bên trong khoảng đó, chuỗi hoạt động như một đa thức: nó hội tụ đều trên các khoảng nhỏ hơn, và bạn có thể lấy đạo hàm và tích phân nó từng số hạng. Điều này cho chuỗi của $\ln(1 + x)$ và $\arctan x$, chuỗi nhị thức, định lý Abel cho các đầu mút, và $\pi$ tới 1000 chữ số. Phần ghi chú trả lời câu hỏi của @fig:ps-opening bằng số phức.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm bán kính hội tụ của một chuỗi lũy thừa, và xét hai đầu mút;
- lấy đạo hàm và tích phân một chuỗi lũy thừa từng số hạng bên trong khoảng của nó;
- tìm chuỗi Taylor của một hàm số, và chứng minh rằng nó hội tụ về hàm số đó;
- dùng chuỗi nhị thức để tính căn;
- dùng định lý Abel để tìm tổng của một chuỗi tại một đầu mút;
- nhân các chuỗi lũy thừa, và tính $\pi$ với một chặn sai số đã được chứng minh.

## Kiến thức cần có

Từ Chương 4, bạn cần chuỗi số và các tiêu chuẩn hội tụ (@def:series-converges, @prop:ser-geometric, @thm:comparison-test, @thm:ratio-test, @thm:alternating-series-test, @def:absolute-convergence) và tích Cauchy (@thm:cauchy-product). Từ Chương 2 và 3, bạn cần $\sqrt[n]{n} \to 1$ (@prop:seq-nth-root-n) và giới hạn trên (@def:limsup, @prop:limsup-characterization). Từ Chương 7 đến 11, bạn cần đạo hàm (@def:derivative, @thm:derivative-rules, @thm:chain-rule, @def:higher-derivative, @def:class-ck, @prop:zero-derivative-constant), định lý Taylor (@thm:taylor-lagrange) và định lý cơ bản (@thm:ftc-second). Từ Chương 14, bạn cần hội tụ đều và các định lý về nó (@def:uniform-convergence, @thm:weierstrass-m-test, @thm:uniform-limit-continuous, @thm:uniform-limit-integral, @thm:uniform-limit-derivative). Các hàm $\exp$, $\ln$, $\sin$, $\cos$ và $\arctan$ chỉ xuất hiện trong các ví dụ và bài tập. Chương 16 định nghĩa chúng, và không định lý nào ở đây phụ thuộc vào chúng.

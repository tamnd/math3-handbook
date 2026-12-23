---
title: "Định lý số nguyên tố"
source: content/T3-analytic-number-theory/03-prime-number-theorem/index.md
source_hash: "3a0e2ca3"
translator: agent
reviewed_by: ""
---

Có 46 số nguyên tố không vượt quá 200. Tại mỗi số đó, bậc thang trong @fig:anpt-opening lên thêm một bậc. Nhìn gần các bậc, bạn không thấy quy luật nào: sau 113 là một khoảng cách bằng 14, rồi đến 127 và 131. Nhưng nếu lùi ra xa, bậc thang trông giống một đường cong trơn hơi uốn. Đường nét đứt có độ dốc $\frac{1}{\log x}$ tại mỗi điểm $x$. Nó kết thúc ở $49.1$, chỉ cao hơn ba bậc.

::: figure fig:anpt-opening {fig=t3-anpt-opening width=0.95}
Số $\pi(x)$ các số nguyên tố không vượt quá $x$, với $x \le 200$, dưới dạng một bậc thang. Đường nét đứt là $\operatorname{li}(x) = \int_2^x \frac{dt}{\log t}$, và đường chấm chấm là $\frac{x}{\log x}$.
:::

Định lý số nguyên tố nói rằng $\pi(x) \sim \frac{x}{\log x}$. Nói bằng lời, ở gần một số lớn $x$, cứ khoảng $\log x$ số thì có một số nguyên tố. T1 và N5 phát biểu định lý này, và chương này chứng minh nó. Chứng minh có ba phần. Hàm $-\frac{\zeta'(s)}{\zeta(s)}$ có các hệ số nằm tại các lũy thừa nguyên tố. Hàm zeta không có không điểm trên đường $\sigma = 1$, nên trên đường đó $-\frac{\zeta'(s)}{\zeta(s)}$ chỉ có cực điểm tại $s = 1$. Sau đó, một tích phân chu tuyến chuyển hiểu biết này từ hàm trở lại các tổng của hệ số.

Phần thứ ba là một định lý tổng quát về các dãy $a_n \ge 0$, và ta dùng lại nó cho hàm Möbius. Chương này cũng trình bày công thức Selberg, từ đó có thể chứng minh định lý mà không cần số phức. Ở cuối chương, bạn đếm các số nguyên tố không vượt quá $10^{10}$ mà không cần danh sách của chúng.

## Mục tiêu

Sau chương này bạn có thể:

- chuyển qua lại giữa các phát biểu về $\pi(x)$, $\theta(x)$, $\psi(x)$ và số nguyên tố thứ $n$, kể cả khi có số hạng sai số;
- khai triển $\operatorname{li}(x)$ theo các lũy thừa của $\frac{1}{\log x}$ và nói nên dừng ở đâu;
- chứng minh định lý Newman và suy ra định lý số nguyên tố từ đó;
- giải thích vì sao một không điểm của $\zeta(s)$ trên đường $\sigma = 1$ mâu thuẫn với định lý số nguyên tố;
- dùng định lý Wiener-Ikehara, và nói vì sao nó cần $a_n \ge 0$;
- chứng tỏ rằng tổng của $\mu(n)$ tới $x$ là $o(x)$, và tìm $\sum \frac{\mu(n)}{n}$;
- chứng minh công thức Selberg, và nói chứng minh sơ cấp dùng nó như thế nào;
- tính $\pi(x)$ với khoảng $x^{3/4}$ bước.

## Kiến thức cần có

Từ Chương 1 bạn cần phép lấy tổng từng phần (@thm:ands-partial-summation), công thức tích phân (@prop:ands-integral-formula), các chuỗi của $\mu$ và $\Lambda$ (@prop:ands-first-series), phương pháp hyperbol và các định lý Mertens. T1 cho các hàm $\theta$ và $\psi$ (@def:cheb-theta-psi) và các cận Chebyshev (@thm:cheb-bounds). N5 cho định lý thặng dư (@thm:res-residue-theorem), thác triển của $\zeta(s)$ tới $\sigma > 0$ (@thm:gz-zeta-continuation) và định lý nói rằng $\zeta(1 + it) \ne 0$ (@thm:gz-no-zeros-line). Chữ $p$ luôn chỉ một số nguyên tố.

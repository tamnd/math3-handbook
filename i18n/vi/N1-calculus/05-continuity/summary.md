---
title: Tóm tắt
source: content/N1-calculus/05-continuity/summary.md
source_hash: "8658657b"
translator: agent
reviewed_by: ""
---

- $\lim_{x \to a} f(x) = L$ nghĩa là: với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $|f(x) - L| < \varepsilon$ với mọi $x$ trong miền xác định mà $0 < |x - a| < \delta$ (@def:function-limit). Giá trị tại $a$ không đóng vai trò gì.
- Giới hạn một phía chỉ dùng $x > a$ hoặc chỉ dùng $x < a$ (@def:one-sided-limit). Giới hạn tồn tại đúng khi cả hai giới hạn một phía tồn tại và bằng nhau (@prop:cont-two-sides). Giới hạn tại vô cùng thay $\delta$ bằng một cận $M$ (@def:limit-at-infinity).
- Tiêu chuẩn dãy: $\lim_{x \to a} f(x) = L$ đúng khi $f(x_n) \to L$ với mọi dãy $x_n \to a$ có $x_n \ne a$ (@thm:sequential-criterion). Hai dãy mà các dãy $f(x_n)$ tương ứng có giới hạn khác nhau cho thấy giới hạn không tồn tại.
- Giới hạn của tổng, tích và thương bằng tổng, tích và thương của các giới hạn, khi các giới hạn này tồn tại và giới hạn của mẫu khác 0 (@prop:cont-limit-algebra). Định lý kẹp đúng cho hàm số (@prop:cont-squeeze).
- $f$ liên tục tại $a$ khi $|f(x) - f(a)| < \varepsilon$ với $|x - a| < \delta$ (@def:continuous-at); tại một điểm có các điểm khác của miền xác định ở gần, điều này nghĩa là $\lim_{x \to a} f(x) = f(a)$. Một cách tương đương, $x_n \to a$ kéo theo $f(x_n) \to f(a)$ (@cor:cont-sequential).
- Tổng, tích, thương (@thm:continuity-algebra) và hợp (@thm:composition-continuous) của các hàm liên tục là hàm liên tục. Đa thức và hàm hữu tỉ liên tục trên miền xác định của chúng (@prop:polynomials-continuous), và $|x|$ và $\sqrt x$ cũng vậy.
- Một hàm liên tục với $f(a) > 0$ thì dương trên một khoảng quanh $a$ (@prop:cont-sign).
- Một điểm gián đoạn là bước nhảy khi cả hai giới hạn một phía tồn tại và khác nhau (@def:jump-discontinuity), là bỏ được khi giới hạn tồn tại nhưng khác giá trị của hàm, và là cốt yếu trong các trường hợp còn lại.
- Một hàm đơn điệu có giới hạn một phía tại mọi điểm, nên các điểm gián đoạn của nó là bước nhảy, và có nhiều nhất đếm được điểm như vậy (@prop:monotone-discontinuities-countable).
- Hàm Dirichlet không liên tục tại điểm nào, hàm Thomae liên tục đúng tại các số vô tỉ (@prop:cont-thomae), và $x \sin(1/x)$, với giá trị 0 tại 0, liên tục tại mọi điểm.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lim_{x \to a} f(x)$ | giới hạn của hàm $f$ tại $a$ | @sec:cont-function-limits |
| $\lim_{x \to a^+} f(x)$ | giới hạn bên phải của $f$ tại $a$; $a^-$ cho giới hạn bên trái | @sec:cont-function-limits |
| $\lim_{x \to \infty} f(x)$ | giới hạn của $f$ khi $x$ tăng không bị chặn | @sec:cont-function-limits |

---
title: Tóm tắt
source: content/N1-calculus/06-intervals/summary.md
source_hash: "a16ccb6f"
translator: agent
reviewed_by: ""
---

- Định lý giá trị trung gian: một hàm liên tục trên $[a, b]$ nhận mọi giá trị nằm giữa $f(a)$ và $f(b)$ (@thm:intermediate-value). Ảnh của một khoảng là một khoảng (@cor:int-image-interval).
- Phương pháp chia đôi giữ lại một lần đổi dấu và chia đôi khoảng ở mỗi bước (@alg:bisection). Sau $n$ bước, khoảng có độ dài $(b - a)/2^n$, và trung điểm của nó cách một nghiệm không quá một nửa độ dài này.
- Mỗi đa thức bậc lẻ có một nghiệm thực (@prop:odd-degree-root).
- Mỗi ánh xạ liên tục từ $[a, b]$ vào $[a, b]$ có một điểm bất động, tức là một điểm với $f(p) = p$ (@prop:fixed-point-interval).
- Một hàm liên tục $f$ trên $[0, 1]$ với $f(0) = f(1)$ có một dây cung nằm ngang dài $\tfrac12$ (@prop:int-half-chord), và dài $1/n$ với mỗi $n$.
- Một hàm liên tục trên $[a, b]$ thì bị chặn (@lem:int-bounded) và đạt giá trị lớn nhất và giá trị nhỏ nhất (@thm:extreme-value). Ảnh của nó là $[m, M]$ (@cor:int-image-closed). Định lý không còn đúng trên khoảng mở hoặc khoảng không bị chặn, và với hàm không liên tục.
- $f$ liên tục đều trên $D$ khi có một $\delta$ dùng được cho mọi điểm của $D$ cùng một lúc (@def:uniformly-continuous). Hai dãy với $x_n - y_n \to 0$ và $|f(x_n) - f(y_n)| \ge \varepsilon$ chứng tỏ điều này không xảy ra (@prop:int-not-uniform).
- Định lý Heine-Cantor: một hàm liên tục trên $[a, b]$ thì liên tục đều (@thm:heine-cantor).
- Một hàm liên tục và đơn ánh trên một khoảng thì đơn điệu ngặt (@prop:int-injective-monotone), và hàm ngược của một hàm liên tục đơn điệu ngặt trên một khoảng thì liên tục (@thm:continuous-inverse). Vậy $\sqrt[n]{x}$ liên tục.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f^{-1}$ | hàm ngược của một hàm đơn ánh $f$ | @sec:int-inverse |
| $\sqrt[n]{x}$ | căn bậc $n$ của $x \ge 0$, hàm ngược của $x^n$ | @sec:int-inverse |

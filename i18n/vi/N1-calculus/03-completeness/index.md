---
title: Vận dụng tính đầy đủ
source: content/N1-calculus/03-completeness/index.md
source_hash: "6eac71eb"
translator: agent
reviewed_by: ""
---

Trong Chương 2, mọi chứng minh về sự hội tụ đều bắt đầu từ một giới hạn $L$ đã biết, rồi đánh giá $\lvert a_n - L \rvert$. Nhưng ta thường không biết trước giới hạn. Các số Heron $2, \tfrac32, \tfrac{17}{12}, \tfrac{577}{408}, \dots$ giảm dần về $\sqrt{2}$, nhưng nếu chỉ biết các số hữu tỉ thì bạn không gọi tên được số mà chúng tiến tới. Các tổng riêng $1 + \tfrac14 + \tfrac19 + \dots + 1/n^2$ tăng dần và luôn nhỏ hơn 2, còn giới hạn $\pi^2/6$ của chúng thì khó tìm. Chương này chứng minh các dãy như vậy hội tụ mà không cần gọi tên giới hạn. Mọi chứng minh đều dùng tiên đề đầy đủ của Chương 1, và mỗi chứng minh đều không còn đúng trong $\mathbb{Q}$.

@fig:cpl-monotone-bounded minh họa công cụ đầu tiên và quan trọng nhất: một dãy tăng và bị chặn trên có giới hạn là cận trên đúng của nó.

::: figure fig:cpl-monotone-bounded {fig=n1-monotone-bounded width=1}
Dãy $a_n = 2n/(n + 1)$, tức là $1, \tfrac43, \tfrac32, \tfrac85, \dots$, tăng và có cận trên đúng $s = 2$. Với $\varepsilon = \tfrac14$, số hạng $a_8 = \tfrac{16}{9}$ là số hạng đầu tiên lớn hơn $s - \varepsilon$. Vì dãy tăng nên mọi số hạng sau đó đều nằm trong dải tô đậm giữa $s - \varepsilon$ và $s$.
:::

Từ định lý này, ta thu được số $e$, định lý Bolzano-Weierstrass về dãy bị chặn, và tiêu chuẩn Cauchy, một tiêu chuẩn xét sự hội tụ chỉ từ các số hạng mà không cần giới hạn. Mục cuối đo độ phân tán của một dãy bị chặn không hội tụ bằng giới hạn trên và giới hạn dưới.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh một dãy đơn điệu và bị chặn thì hội tụ, và dùng điều này cho các dãy cho bởi hệ thức truy hồi;
- định nghĩa $e$ là giới hạn của $(1 + 1/n)^n$ và tìm các cận trên, cận dưới cho nó;
- tìm các dãy con, và dùng chúng để chứng minh một dãy phân kỳ;
- phát biểu và chứng minh định lý Bolzano-Weierstrass theo hai cách;
- xác định một dãy có là dãy Cauchy hay không, và dùng tiêu chuẩn Cauchy;
- tính giới hạn trên và giới hạn dưới của một dãy bị chặn;
- chạy phép lặp Heron trên các số hữu tỉ chính xác và giải thích vì sao nó hội tụ.

## Kiến thức cần có

Bạn cần Chương 1, trước hết là cận trên đúng và tiên đề đầy đủ (@def:reals-supremum, @def:reals-complete-field) cùng các khoảng lồng nhau (@prop:reals-nested-intervals). Từ Chương 2, bạn cần định nghĩa giới hạn (@def:sequence-limit), các phép toán về giới hạn (@thm:limit-algebra), các quy tắc về thứ tự (@prop:limit-preserves-le) và định lý kẹp (@thm:squeeze). Từ F1, bạn cần phép quy nạp và bất đẳng thức Bernoulli (F1, Chương 7).

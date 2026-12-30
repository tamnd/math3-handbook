---
title: "Một thước đo biết vách ở đâu"
source: content/C17-convex-analysis/11-self-concordant-barriers/01-scbr-opening.md
source_hash: "c95b5dcf"
translator: agent
reviewed_by: ""
---

Lấy $\phi(x) = -\log x$ trên $Q = (0, \infty)$. Khi đó $\phi''(x) = 1/x^2$. Ta đo một bước $h$ tại điểm $x$ bằng đạo hàm bậc hai tại đó:
$$ \lVert h \rVert_x = \sqrt{\phi''(x)} \, \lvert h \rvert = \frac{\lvert h \rvert}{x} . $$
Thước đo này giãn ra gần vách $x = 0$. Một bước có độ dài $1$ tại $x = 1000$ là một bước dài $1000$ theo nghĩa thông thường, còn một bước có độ dài $1$ tại $x = 0.001$ là một bước dài $0.001$.

Đặt $r = \lVert h \rVert_x < 1$. Khi đó $\lvert h \rvert < x$, nên $x + h > 0$. Một bước có độ dài nhỏ hơn $1$ không bao giờ ra khỏi $Q$, mà ta không hề tính khoảng cách đến vách. Ngoài ra
$$ \frac{\phi''(x + h)}{\phi''(x)} = \frac{x^2}{(x + h)^2} = \frac{1}{(1 + h/x)^2} , $$
và $\lvert h/x \rvert = r$. Vậy tỉ số này nằm giữa $(1 + r)^{-2}$ và $(1 - r)^{-2}$. Bên trong khoảng đơn vị $(0, 2x)$ quanh $x$, độ cong thay đổi theo một hệ số chỉ phụ thuộc vào $r$ (@fig:scbr-ruler).

Sự kiện thứ ba nói về độ dốc. Ta có $\phi'(x) = -1/x$, nên $\phi'(x)^2 = \phi''(x)$. Trong thước đo tại $x$, độ dốc của $\phi$ có độ lớn $1$ tại mọi điểm. Số này sẽ là tham số $\nu = 1$ của một hàm chắn. Nó quyết định [[newton-method-minimization|phương pháp Newton]] có thể bám theo một đường tiến đến vách nhanh đến đâu (Chương 12).

Điều tương tự đúng cho $-\sum_i \log (b_i - \langle a_i, x \rangle)$ trên một đa diện có $m$ hàng, với $m$ thay cho $1$. Chương này trả lời các câu hỏi sau.

1. Những hàm lồi nào trên một tập lồi mở $Q \subseteq \mathbb{R}^n$ cho một thước đo có hai sự kiện đầu? Đó là các hàm [[self-concordant-function|tự tương hợp]] của C4 (@def:ipm-self-concordant), cùng với một điều kiện tại biên của $Q$ (@sec:scbr-functions).
2. Phương pháp Newton cực tiểu hóa một hàm như vậy nhanh đến đâu, với các con số không phụ thuộc vào hệ tọa độ (@sec:scbr-newton)?
3. Sự kiện thứ ba, $\phi'^2 \le \nu \phi''$, cho ta điều gì, và những tập nào có một hàm chắn với $\nu$ nhỏ (từ @sec:scbr-parameter đến @sec:scbr-entropic)?

::: check chk:scbr-opening
1. Với $\phi(x) = -\log x$, khoảng đơn vị tại $x = 3$ là gì?
2. Tìm $r$ cho bước từ $x = 4$ đến $x + h = 5$, và tỉ số $\phi''(5)/\phi''(4)$. Kiểm tra rằng tỉ số này nằm giữa $(1 + r)^{-2}$ và $(1 - r)^{-2}$.
3. Vì sao một bước với $r < 1$ vẫn ở trong $(0, \infty)$?
:::

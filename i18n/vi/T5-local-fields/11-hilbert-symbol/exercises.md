---
title: "Bài tập"
source: content/T5-local-fields/11-hilbert-symbol/exercises.md
source_hash: "2dca9353"
translator: agent
reviewed_by: ""
---

::: exercise exr:lqfm-six-fifteen {level=1}
Hãy tính $(6, 15)_v$ tại mỗi chỗ $v$ của $\mathbb{Q}$. Có bao nhiêu dấu bằng $-1$?
:::

::: exercise exr:lqfm-two-three-five {level=1}
Phương trình $2x^2 + 3y^2 = 5z^2$ có nghiệm không tầm thường trên $\mathbb{Q}_2$, trên $\mathbb{Q}_3$ và trên $\mathbb{Q}_5$ hay không? Hãy làm tương tự với $2x^2 + 3y^2 = z^2$.
:::

::: exercise exr:lqfm-invariants-three {level=1}
Hãy tìm $d$ và $\varepsilon$ của $\langle 1, 2, 3 \rangle$ trên $\mathbb{Q}_3$. Dạng này có đẳng hướng không?
:::

::: exercise exr:lqfm-steinberg {level=1}
Hãy chứng tỏ rằng $(a, -a) = 1$ với $a \in K^\times$, và $(a, 1 - a) = 1$ với $a \neq 0, 1$, bằng cách viết ra các nghiệm. Từ đó hãy suy ra rằng $(a, b) = (a + b, -ab)$ nếu $a + b \neq 0$.
:::

::: exercise exr:lqfm-forms-five {level=2}
Hãy liệt kê các dạng toàn phương hạng $2$ trên $\mathbb{F}_5$, sai khác một phép tương đương. Với mỗi dạng, hãy tìm số các $(x, y) \in \mathbb{F}_5^2$ với $Q(x, y) = c$, cho mỗi $c \in \mathbb{F}_5$.
:::

::: exercise exr:lqfm-two-squares {level=2}
Những số nào trong $\mathbb{Q}_p^\times$ là tổng của hai bình phương trong $\mathbb{Q}_p$? Hãy xét $p \equiv 1$ và $p \equiv 3$ modulo $4$, và $p = 2$.
:::

::: exercise exr:lqfm-real {level=2}
1. Hãy tìm ký hiệu $(a, b)$ trên $\mathbb{C}$ và trên $\mathbb{R}$. @thm:lqfm-symbol có đúng với các trường này không?
2. Cho $Q$ là một dạng thực có $s$ hệ số âm trong một dạng chéo. Ta định nghĩa $\varepsilon(Q)$ bằng @eq:lqfm-epsilon với ký hiệu của $\mathbb{R}$. Theo phần 1, chứng minh của @thm:lqfm-hasse-invariant cũng đúng với $\mathbb{R}$. Hãy biểu diễn $\varepsilon(Q)$ theo $s$. Với những $n$ nào thì hạng, $d$ và $\varepsilon$ quyết định lớp trên $\mathbb{R}$?
:::

::: exercise exr:lqfm-infinitely-many {level=2}
Cho $K$ là một trường vô hạn có đặc số khác $2$. Cho $Q$ là một dạng đẳng hướng không suy biến hạng $n \geq 2$ trên $K$. Ta coi hai nghiệm là như nhau nếu chúng là bội của nhau. Hãy chứng tỏ rằng $Q$ có đúng hai nghiệm với $n = 2$, và có vô hạn nghiệm với $n \geq 3$.
:::

::: exercise exr:lqfm-ones-threes {level=2}
Với những $p$ nào thì $\langle 1, 1 \rangle$ và $\langle 3, 3 \rangle$ tương đương trên $\mathbb{Q}_p$?
:::

::: exercise exr:lqfm-quaternary-three {level=2}
Hãy tìm một dạng chéo hạng $4$ trên $\mathbb{Q}_3$ không có nghiệm không tầm thường nào. Hãy chứng minh điều đó bằng các đồng dư, và kiểm tra lại bằng $d$ và $\varepsilon$.
:::

::: exercise exr:lqfm-cancellation-integers {level=2}
Hai dạng trên $\mathbb{Z}$ là tương đương nếu một ma trận có các hệ số trong $\mathbb{Z}$ và định thức $\pm1$ biến dạng này thành dạng kia.

1. Hãy chứng tỏ rằng $2xy + z^2$ và $x^2 + y^2 - z^2$ tương đương trên $\mathbb{Z}$.
2. Hãy chứng tỏ rằng $2xy$ và $x^2 - y^2$ không tương đương trên $\mathbb{Z}$.
3. Vì sao điều này chứng tỏ rằng @thm:lqfm-cancellation sai trên $\mathbb{Z}$?
:::

::: exercise exr:lqfm-gaussian {level=3}
Cho $K = \mathbb{Q}_2(i)$ với $i^2 = -1$, $\pi = 1 + i$ và $\eta = 3 + 2i$.

1. Hãy chứng tỏ rằng $5$, $i$, $\eta$ và $\pi$ là một cơ sở của không gian vectơ $K^\times/K^{\times 2}$. Gợi ý: chuẩn từ $K$ xuống $\mathbb{Q}_2$ biến các bình phương thành các bình phương.
2. Hãy chứng tỏ rằng $(5, b) = (-1)^{v_K(b)}$ và $(a, a) = 1$ với mọi $a, b$.
3. Hãy dùng $\pi = 1 - i^3$ và $\eta = 1 - i\pi^3$ để tìm $(i, \pi)$ và $(i\pi, \eta)$. Hãy tìm bảng của ký hiệu đối với cơ sở này.
:::

::: exercise exr:lqfm-nine-variables {level=3}
Một định lý của Chevalley và Warning [@serre1973, Chương I] nói về các đa thức $f_1, \dots, f_r$ trên $\mathbb{F}_q$ có $n$ biến và không có hệ số tự do. Theo định lý này, chúng có một nghiệm chung khác $0$ nếu $\sum \deg f_i < n$. Cho $Q_1$ và $Q_2$ là các dạng toàn phương có $9$ biến trên $K = \mathbb{F}_q((t))$. Hãy chứng tỏ rằng chúng có một nghiệm chung không tầm thường. Gợi ý: trước hết hãy cho các hệ số là đa thức theo $t$, và tìm một nghiệm mà các tọa độ là đa thức có bậc nhỏ hơn $m$.
:::

::: exercise exr:lqfm-class-count {level=3}
Cho $K$ là một mở rộng bậc $d$ của $\mathbb{Q}_2$. Hãy tìm số các lớp dạng toàn phương hạng $n$ trên $K$ với mỗi $n \geq 1$, và số tất cả các lớp không đẳng hướng có hạng $n \geq 1$.
:::

::: exercise exr:lqfm-other-convention {level=3}
Đặt $\tilde\varepsilon(\langle a_1, \dots, a_n \rangle) = \prod_{i \leq j}(a_i, a_j)$. Hãy chứng tỏ rằng $\tilde\varepsilon(Q) = \varepsilon(Q) \cdot (-1, d(Q))$. Hãy viết @eq:lqfm-hasse-sum và các điều kiện trong @thm:lqfm-isotropy với $n = 2, 3, 4$ theo $\tilde\varepsilon$.
:::

::: exercise exr:lqfm-even-clifford {level=4 source=lam2005}
Cho $K$ là một trường có đặc số khác $2$, và cho $Q$ và $Q'$ là các dạng hạng $3$ có biệt thức $1$. Hãy chứng tỏ rằng $Q \cong Q'$ khi và chỉ khi các phần chẵn $\operatorname{Cl}^0(Q)$ và $\operatorname{Cl}^0(Q')$ của các đại số Clifford đẳng cấu với nhau (@exr:talg-even-clifford).
:::

::: exercise exr:lqfm-compute-random {level=2 compute=true}
Hãy chọn $1000$ dạng $\langle a, b, c \rangle$ có các hệ số là số nguyên ngẫu nhiên từ $-1000$ đến $1000$, trừ $0$. Hãy tìm lớp của mỗi dạng trên $\mathbb{Q}_2$, và đếm xem mỗi lớp xuất hiện bao nhiêu lần. Có bao nhiêu dạng đẳng hướng? Hãy giải thích các tỉ lệ mà bạn dự đoán.
:::

::: exercise exr:lqfm-lean-three-squares {level=2 lean=true}
Hãy chứng minh trong Lean rằng $\langle 1, 1, 1 \rangle$ không có nghiệm không tầm thường nào trên $\mathbb{Q}_2$. Hãy chia cho tọa độ có giá trị tuyệt đối lớn nhất, và xét các lớp thặng dư modulo $4$ bằng ánh xạ `PadicInt.toZModPow 2`.

```lean
import Mathlib.NumberTheory.Padics.RingHoms

example (x y z : ℚ_[2]) (h : x ^ 2 + y ^ 2 + z ^ 2 = 0) :
    x = 0 ∧ y = 0 ∧ z = 0 := by
  sorry
```
:::

::: lean exr:lqfm-lean-three-squares
:::

## Thảo luận

- Ba người quyết định xem $\langle 1, 2, 5, 10 \rangle$ có nghiệm trên $\mathbb{Q}_5$ hay không. Một người dùng các đồng dư, một người dùng $d$ và $\varepsilon$, và một người dùng các quaternion. Mỗi người viết ra những gì? Ai trong số họ trả lời được cả cho $\mathbb{Q}_2$?
- Trên một trường hữu hạn, một số cùng với hạng quyết định lớp của một dạng. Trên $\mathbb{Q}_p$, ta cần hai số, và trên $\mathbb{R}$, ta cần ký số. Bạn dự đoán điều gì trên $\mathbb{Q}$?
- Hãy nhìn hàng của $5$ trong @fig:lqfm-table đối với $\mathbb{Q}_2$ và đường của $\mathbb{Q}_2(\sqrt5)$ trong @fig:lqfm-norms. Cả hai cho thấy tính chất nào của trường này?
- Một người bạn tìm được $x$ với $x_1^2 + x_2^2 + x_3^2 \equiv 0 \pmod{2^{20}}$ và nói rằng dạng này đẳng hướng trên $\mathbb{Q}_2$. Bạn sẽ hỏi câu gì?
- *Dạy lại.* Hãy giải thích trong năm phút vì sao $x^2 + y^2 = 3z^2$ không có nghiệm trên $\mathbb{Q}_2$ và $\mathbb{Q}_3$, trước hết bằng các đồng dư rồi bằng ký hiệu. Hãy để người nghe làm $x^2 + y^2 = 7z^2$.
- Dự án: hãy mở rộng chương trình cho trường $\mathbb{Q}_2(i)$ với bảng trong @exr:lqfm-gaussian. Làm thế nào để tìm các số mũ của một số trong cơ sở này từ hữu hạn chữ số?

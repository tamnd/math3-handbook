---
title: Tính liên tục tuyệt đối
source: content/N6-measure/09-radon-nikodym/04-radn-absolute.md
source_hash: "256929d9"
translator: agent
reviewed_by: ""
---

Một độ đo có mật độ, $\nu = g \cdot \mu$, cho giá trị $0$ với mỗi tập $A$ có $\mu(A) = 0$ (@prop:mct-density-measure). Đây là tính chất mà mục sau biến thành một phép thử cho sự tồn tại của mật độ.

::: definition def:radn-absolutely-continuous (Tính liên tục tuyệt đối)
Cho $\mu$ là một độ đo trên $\mathcal{A}$, và $\nu$ là một độ đo hoặc một độ đo có dấu trên $\mathcal{A}$. Khi đó $\nu$ là **liên tục tuyệt đối** đối với $\mu$ nếu $\nu(A) = 0$ với mọi $A \in \mathcal{A}$ có $\mu(A) = 0$. Ta viết $\nu \ll \mu$.
:::

Nếu $\mu(A) = 0$, thì mọi tập con đo được của $A$ cũng là tập không đối với $\mu$. Nên với một độ đo có dấu, $\nu \ll \mu$ có nghĩa là các tập không đối với $\mu$ là tập không đối với $\nu$, và điều này xảy ra đúng khi $|\nu| \ll \mu$, và đúng khi $\nu^+ \ll \mu$ và $\nu^- \ll \mu$.

Liên tục tuyệt đối và kỳ dị lẫn nhau là hai điều đối lập. Nếu $\nu \ll \mu$ và $\nu \perp \mu$, lấy $E$ với $\mu(E) = 0$ và $\nu(X \setminus E) = 0$. Khi đó cũng có $\nu(E) = 0$, nên $\nu = 0$. @fig:radn-singular vẽ ba độ đo trên $[0, 1]$, mỗi độ đo kỳ dị với hai độ đo còn lại.

::: figure fig:radn-singular {fig=n6-radn-singular width=0.95}
Các hàm phân phối $x \mapsto \lambda([0, x])$ của ba độ đo trên $[0, 1]$. Trái: độ đo Lebesgue $m$, đường thẳng $y = x$. Giữa: khối lượng điểm $\delta_{1/2}$, một bước nhảy duy nhất. Phải: độ đo Cantor $\mu_c$, hàm Cantor $c$. Dưới mỗi đồ thị, một đoạn đậm hoặc một chấm đánh dấu một tập mang toàn bộ độ đo: $[0, 1]$ với $m$, rồi $\{\frac12\}$, rồi tập Cantor $C$. Tập $C$ được vẽ ở bước 4 của cách dựng nó, gồm 16 khoảng. Vì $m(C \cup \{\frac12\}) = 0$, tập $[0, 1] \setminus (C \cup \{\frac12\})$ cũng mang $m$.
:::

::: example ex:radn-lebesgue-dirac-cantor (Ba độ đo kỳ dị)
1. $\delta_{1/2}$ không liên tục tuyệt đối đối với $m$: $m(\{\frac12\}) = 0$ nhưng $\delta_{1/2}(\{\frac12\}) = 1$. Hàm phân phối của nó có bước nhảy.
2. Độ đo Cantor $\mu_c$ của @prop:omeas-cantor-measure có $\mu_c([0, 1] \setminus C) = 0$ và $m(C) = 0$, nên $\mu_c \perp m$. Hàm phân phối $c$ của nó liên tục, nên $\mu_c$ không có khối lượng điểm nào. Tính liên tục của hàm phân phối không cho tính liên tục tuyệt đối.
3. Điểm $\frac12$ nằm trong phần ba ở giữa, nên nó không thuộc $C$. Do đó cũng có $\delta_{1/2} \perp \mu_c$.
:::

Cái tên đến từ một điều kiện $\varepsilon$-$\delta$, như với tính liên tục tuyệt đối của tích phân (@thm:lint-absolute-continuity).

::: theorem thm:radn-epsilon-delta (Dạng ε-δ của tính liên tục tuyệt đối)
Cho $\mu$ là một độ đo, và $\nu$ là một độ đo có dấu với $\nu \ll \mu$. Với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $|\nu|(A) < \varepsilon$ với mọi $A \in \mathcal{A}$ có $\mu(A) < \delta$.
:::

@exr:radn-epsilon-delta-proof cho chứng minh. Nếu khẳng định sai, thì có các tập $A_n$ với $\mu(A_n) < 2^{-n}$ và $|\nu|(A_n) \ge \varepsilon$. Bổ đề thứ nhất của Borel và Cantelli làm cho $\limsup_n A_n$ là một tập không đối với $\mu$, trong khi tính liên tục từ trên cho nó độ đo $|\nu|$ ít nhất là $\varepsilon$. Bước này cần $|\nu|$ hữu hạn. Với độ đo vô hạn $\nu(A) = \int_A \frac{dx}{x}$ trên $(0, 1)$, liên tục tuyệt đối đối với $m$, định lý sai: các khoảng $(0, \delta)$ có độ dài nhỏ và độ đo $\nu$ vô hạn.

::: check chk:radn-absolute
1. $m$ có liên tục tuyệt đối đối với $\delta_0$ trên $\mathcal{B}(\mathbb{R})$ không? Độ đo đếm trên $\mathcal{B}(\mathbb{R})$ có liên tục tuyệt đối đối với $m$ không?
2. Cho $\nu = f \cdot m$ với $f \ge 0$ khả tích. Chứng minh rằng $\nu \ll m$ và $\nu \perp \mu_c$.
3. Cho một tập mang $\mu_c$ và có độ đo Lebesgue $0$, và một tập mang $m$ và có độ đo $\mu_c$ bằng $0$.
:::

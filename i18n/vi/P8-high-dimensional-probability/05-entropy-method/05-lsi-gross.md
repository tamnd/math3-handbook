---
title: "Các bất đẳng thức Sobolev lôgarit"
source: content/P8-high-dimensional-probability/05-entropy-method/05-lsi-gross.md
source_hash: "3a532f8b"
translator: agent
reviewed_by: ""
---

Theo @thm:lsi-tensorization, một bất đẳng thức cho một dấu cho ta một bất đẳng thức trên hình lập phương, rồi định lý giới hạn trung tâm chuyển nó sang không gian Gauss.

::: lemma lem:lsi-two-points (Một dấu ngẫu nhiên) {lean="none: dự định; không có trong Mathlib"}
Cho $\varepsilon_1$ là một dấu ngẫu nhiên và $f : \{-1, 1\} \to \mathbb{R}$. Khi đó
$$ \operatorname{Ent}\big( f(\varepsilon_1)^2 \big) \le \tfrac12 \big( f(1) - f(-1) \big)^2 . $$ {#eq:lsi-two-points}
:::

Đây là một khẳng định về hai số thực (@exr:lsi-two-points). @fig:lsi-two-points cho thấy hai vế. Hai vế trùng nhau đến cấp hai khi hai giá trị của $f$ gần nhau.

::: figure fig:lsi-two-points {fig=p8-lsi-two-points width=0.75 panels=1}
Hai vế của @eq:lsi-two-points với $f(x) = 1 + sx$: entropy (nét liền) và cận $2s^2$ (nét đứt). Tại $s = 1$, một trong hai giá trị của $f$ bằng $0$, và hai vế là $2 \log 2 = 1.386$ và $2$ (các chấm).
:::

::: theorem thm:lsi-cube (Bất đẳng thức Sobolev lôgarit trên hình lập phương) {lean="none: dựa trên lem:lsi-two-points"}
Với mỗi $f : \{-1, 1\}^n \to \mathbb{R}$
$$ \operatorname{Ent}\big( f(\varepsilon)^2 \big) \le \frac12 \sum_{i=1}^n \mathbb{E} \big( f(\varepsilon) - f(\varepsilon^{(i)}) \big)^2 . $$ {#eq:lsi-cube}
:::

::: proof
Cố định mọi dấu trừ $\varepsilon_i$. Bổ đề nói rằng $\operatorname{Ent}^{(i)}(f(\varepsilon)^2) \le \frac12 (f(\varepsilon) - f(\varepsilon^{(i)}))^2$. Vế phải là như nhau với cả hai giá trị của $\varepsilon_i$. Lấy kỳ vọng, lấy tổng theo $i$ và dùng @thm:lsi-tensorization.
:::

::: theorem thm:lsi-gauss (Bất đẳng thức Sobolev lôgarit trong không gian Gauss) {lean="none: không có trong Mathlib"}
Cho $f : \mathbb{R}^n \to \mathbb{R}$ khả vi liên tục, và giả sử $f(g)$ và $\lvert \nabla f(g) \rvert$ bình phương khả tích. Khi đó
$$ \operatorname{Ent}\big( f(g)^2 \big) \le 2 \, \mathbb{E} \lvert \nabla f(g) \rvert^2 . $$ {#eq:lsi-gauss}
:::

Đây là **bất đẳng thức Sobolev lôgarit** của Gross. Nó cho biết về độ lớn của $f(g)$ nhiều hơn một cận cho phương sai: nếu vế phải hữu hạn thì $f(g)^2 \log f(g)^2$ khả tích. @fig:lsi-clt cho thấy bước chuyển từ hình lập phương sang không gian Gauss.

::: figure fig:lsi-clt {fig=p8-lsi-clt width=1.0 panels=2}
Hàm $f(x) = 1 + \sin x$ của một tổng chuẩn hóa $S_m$ gồm $m$ dấu. Bên trái: đồ thị của $f$ và các giá trị của $f$ tại $17$ giá trị của $S_{16}$ (các chấm). Khi đổi một dấu, $S_{16}$ chuyển sang một giá trị kề, cách $\frac12$. Bên phải: entropy của $f(S_m)^2$ (nét liền) và cận của @eq:lsi-cube (nét đứt) với $m \le 40$. Các đường mảnh là các giới hạn $0.718$ và $1.135$, tức là hai vế của @eq:lsi-gauss với hàm $f$ này.
:::

::: proof
Trước hết giả sử $f$ có các đạo hàm liên tục mọi cấp và bằng $0$ bên ngoài một hình cầu. Lấy các tổng $S_m$ gồm $nm$ dấu từ chứng minh của @thm:lsi-poincare. Ước lượng đã cho @eq:lsi-clt-step bây giờ cho
$$ \operatorname{Ent}\big( f(S_m)^2 \big) \le 2 \, \mathbb{E} \lvert \nabla f(S_m) \rvert^2 + \frac{n C'}{2\sqrt m} , $$
vì hằng số là $\frac12$ thay cho $\frac14$. Hàm $y^2 \log y^2$ liên tục, với giá trị $0$ tại $y = 0$. Vậy $f^2 \log f^2$, $f^2$ và $\lvert \nabla f \rvert^2$ bị chặn và liên tục, và khi $m \to \infty$ ta được @eq:lsi-gauss.

Bây giờ cho $f$ như trong định lý, và cho $f_R$ là các hàm ở Bước 2 của chứng minh đó. Phép xấp xỉ đều ở Bước 2 cho @eq:lsi-gauss với $f_R$. Khi $R \to \infty$ ta có $\mathbb{E} f_R(g)^2 \to \mathbb{E} f(g)^2$ và $\mathbb{E} \lvert \nabla f_R(g) \rvert^2 \to \mathbb{E} \lvert \nabla f(g) \rvert^2$. Các hàm $f_R^2 \log f_R^2$ hội tụ đến $f^2 \log f^2$ tại mỗi điểm, và tất cả đều ít nhất là $-\frac1e$. Theo bổ đề Fatou
$$ \mathbb{E}\big[ f(g)^2 \log f(g)^2 \big] \le \liminf_{R \to \infty} \mathbb{E}\big[ f_R(g)^2 \log f_R(g)^2 \big] , $$
nên $\operatorname{Ent}(f(g)^2) \le \liminf \operatorname{Ent}(f_R(g)^2) \le 2 \, \mathbb{E} \lvert \nabla f(g) \rvert^2$.
:::

::: example ex:lsi-exponential (Các hàm làm cho đẳng thức xảy ra)
Cho $n = 1$ và $f(x) = e^{ax}$ với $a \in \mathbb{R}$. Từ $\mathbb{E} e^{sg} = e^{s^2/2}$ và đạo hàm của nó $\mathbb{E}[g e^{sg}] = s e^{s^2/2}$, với $s = 2a$ ta được
$$ \operatorname{Ent}(e^{2ag}) = 2a \cdot 2a e^{2a^2} - e^{2a^2} \cdot 2a^2 = 2a^2 e^{2a^2} , \qquad 2 \, \mathbb{E} f'(g)^2 = 2a^2 e^{2a^2} . $$
Vậy các hàm mũ cho đẳng thức, và hằng số $2$ là hằng số tốt nhất. Với phương sai, đẳng thức xảy ra tại các hàm tuyến tính.
:::

Bất đẳng thức Sobolev lôgarit mạnh hơn bất đẳng thức Poincaré. Nếu một phân phối thỏa mãn @eq:lsi-gauss với hằng số $2v$ thay cho $2$ thì nó thỏa mãn @eq:lsi-poincare với hằng số $v$ (@exr:lsi-poincare-from-log). Chiều ngược lại là sai: phân phối mũ trên đường thẳng có một bất đẳng thức Poincaré [@bakrygentilledoux2014, Chương 4], nhưng không có bất đẳng thức Sobolev lôgarit nào (@exr:lsi-exponential-law). Trên hình lập phương, @thm:lsi-cube còn dẫn đến các cận cho chuẩn $L^q$ của các trung bình (@exr:lsi-hypercontractive).

::: check chk:lsi-gross
1. Cho $A \subseteq \{-1, 1\}^n$ có $k > 0$ điểm. Áp dụng @thm:lsi-cube cho $\mathbf{1}_A$. Bạn được gì về số cạnh của hình lập phương có đúng một đầu thuộc $A$?
2. Giả thiết $f$ bằng $0$ bên ngoài một hình cầu được dùng ở đâu trong chứng minh của @thm:lsi-gauss?
:::

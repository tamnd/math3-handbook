---
title: "Nghiệm suy rộng"
source: content/N9-partial-differential-equations/02-transport-characteristics/07-pfo-generalized.md
source_hash: "2b1ba470"
translator: agent
reviewed_by: ""
---

Công thức $u(x, t) = g(x - bt)$ có nghĩa với mọi hàm $g$. Với một đám mây có mép sắc, $g$ là hàm chỉ thị của một tập. Khi đó $u$ không có đạo hàm tại mép, và ta không thể kiểm tra @eq:pfo-constant ở đó. Nhưng phát biểu vật lý vẫn như trước: đám mây di chuyển với vận tốc $b$.

Một lối thoát là thử phương trình với các hàm thử thay vì lấy đạo hàm của $u$. Cho $\psi$ thuộc lớp $C^1$ trên $\mathbb{R}^n \times [0, \infty)$ và có giá compact; các giá trị của nó tại $t = 0$ không nhất thiết bằng $0$. Cho $u$ là một nghiệm $C^1$ của @eq:pfo-constant. Nhân phương trình với $\psi$ và lấy tích phân từng phần theo mọi biến. Số hạng biên duy nhất đến từ $t = 0$:
$$ \int_0^\infty \int_{\mathbb{R}^n} u \, (\psi_t + b \cdot \nabla \psi) \, dx \, dt + \int_{\mathbb{R}^n} g(x) \psi(x, 0) \, dx = 0 . $$ {#eq:pfo-integrated}
Bây giờ mọi đạo hàm đều rơi vào $\psi$. Phương trình có nghĩa khi $u$ và $g$ là [[locally-integrable-function|khả tích địa phương]]. Ta nói $u$ là nghiệm của phương trình vận chuyển theo nghĩa tích phân, với giá trị ban đầu $g$, nếu @eq:pfo-integrated đúng với mọi hàm $\psi$ như vậy.

::: proposition prop:pfo-integrated (Giá trị ban đầu thô) {lean="none: Mathlib has no weak solutions of the transport equation tested against C1 functions with compact support"}
Cho $b \in \mathbb{R}^n$, và cho $g$ khả tích địa phương trên $\mathbb{R}^n$. Khi đó $u(x, t) = g(x - bt)$ thỏa mãn @eq:pfo-integrated với mọi hàm $C^1$ $\psi$ trên $\mathbb{R}^n \times [0, \infty)$ có giá compact. Ngược lại, nếu $u$ khả tích địa phương trên $\mathbb{R}^n \times [0, \infty)$ và thỏa mãn @eq:pfo-integrated với mọi hàm $\psi$ đó, thì $u(x, t) = g(x - bt)$ với hầu khắp $(x, t)$.
:::

::: proof
Hãy đi theo gió: đặt $v(y, t) = u(y + bt, t)$ và $\eta(y, t) = \psi(y + bt, t)$. Khi đó $\eta_t = \psi_t + b \cdot \nabla \psi$ tại điểm $(y + bt, t)$. Ánh xạ $(y, t) \mapsto (y + bt, t)$ tuyến tính với định thức $1$, nên @eq:pfo-integrated trở thành
$$ \int_0^\infty \int_{\mathbb{R}^n} v(y, t) \, \eta_t(y, t) \, dy \, dt + \int_{\mathbb{R}^n} g(y) \eta(y, 0) \, dy = 0 . $$ {#eq:pfo-moving-frame}
Khi $\psi$ chạy qua mọi hàm $C^1$ có giá compact, $\eta$ cũng vậy. Vì $\eta$ bằng $0$ khi $t$ lớn, ta có $\int_0^\infty \eta_t \, dt = -\eta(y, 0)$. Theo định lý Fubini (@thm:fub-fubini)
$$ \int_0^\infty \int_{\mathbb{R}^n} g(y) \eta_t(y, t) \, dy \, dt = -\int_{\mathbb{R}^n} g(y) \eta(y, 0) \, dy . $$
Vậy @eq:pfo-moving-frame đúng với $v(y, t) = g(y)$. Đây là khẳng định thứ nhất.

Ngược lại, cho $u$ thỏa mãn @eq:pfo-integrated, và đặt $w(y, t) = v(y, t) - g(y)$. Hai phương trình cuối cho $\iint w \, \eta_t = 0$ với mọi $\eta$. Cho $\chi$ là một hàm $C^1$ có giá compact trong $\mathbb{R}^n \times (0, \infty)$. Hàm $\eta(y, t) = -\int_t^\infty \chi(y, s) \, ds$ thuộc lớp $C^1$, có giá compact trong $\mathbb{R}^n \times [0, \infty)$, và $\eta_t = \chi$. Vậy $\iint w\chi = 0$ với mọi hàm $\chi$ như vậy.

Điều này kéo theo $w = 0$ hầu khắp nơi. Cho $K \subset \mathbb{R}^n \times (0, \infty)$ là compact. Cho $K' \subset \mathbb{R}^n \times (0, \infty)$ là một tập compact chứa mọi điểm có khoảng cách tới $K$ không quá $\delta$, với một $\delta > 0$ nào đó. Đặt $w_0 = w$ trên $K'$ và bằng $0$ ở nơi khác; đây là một hàm khả tích. Với một hàm làm trơn $(\zeta_\varepsilon)$ với $\varepsilon < \delta$ và một điểm $p \in K$, tích chập $w_0 * \zeta_\varepsilon(p)$ bằng $\iint w\chi$ với $\chi(q) = \zeta_\varepsilon(p - q)$, nên nó bằng $0$. Theo @prop:lsp-mollify, $w_0 * \zeta_\varepsilon \to w_0$ trong $L^1$, nên $w = 0$ hầu khắp nơi trên $K$. Một họ đếm được các tập $K$ như vậy phủ $\mathbb{R}^n \times (0, \infty)$. Do đó $v(y, t) = g(y)$ hầu khắp nơi, tức là $u(x, t) = g(x - bt)$.
:::

Vậy phương trình dạng tích phân có đúng một nghiệm cho mỗi $g$, sai khác một tập có độ đo $0$. Với $g$ thuộc lớp $C^1$, đó là nghiệm của @prop:pfo-constant. Với $g$ thuộc $L^p(\mathbb{R}^n)$, $1 \le p < \infty$, chuẩn $\lVert u(\cdot, t) \rVert_p$ là hằng, và $u(\cdot, t) \to g$ trong $L^p$ khi $t \to 0$, vì phép tịnh tiến liên tục trong $L^p$ (@prop:lsp-translation).

::: example ex:pfo-jump (Một bước nhảy di chuyển với tốc độ $b$)
Cho $n = 1$, cho $g = 1$ khi $x < 0$ và $g = 0$ khi $x > 0$. Theo @prop:pfo-integrated, nghiệm bằng $1$ khi $x < bt$ và bằng $0$ khi $x > bt$. Liệu bước nhảy có thể di chuyển với một tốc độ $s$ khác không? Cho $u = 1$ khi $x < st$ và $0$ khi $x > st$. Với một khoảng $[\alpha, \beta]$ chứa bước nhảy, lượng chất trong nó, $\int_\alpha^\beta u \, dx = st - \alpha$, tăng với tốc độ $s$. Dòng chảy qua đầu mút trái mang vào $b \cdot 1$, và không có gì đi ra ở đầu mút phải. Vậy sự cân bằng đòi hỏi $s = b$, và mệnh đề cũng nói như vậy.
:::

Các bước nhảy trong giá trị ban đầu vẫn là các bước nhảy cùng độ lớn, và các điểm gãy vẫn là các điểm gãy. Phương trình không làm trơn gì cả, trái với phương trình truyền nhiệt của Chương 5.

Với một phương trình phi tuyến như $u_t + uu_x = 0$, ta cũng có thể viết một phương trình dạng tích phân, từ luật bảo toàn $u_t + (\frac12 u^2)_x = 0$. Nó cho phép nghiệm đi tiếp sau thời điểm $T$ của @thm:pfo-breaking, với một bước nhảy. Nhưng khi đó tính duy nhất không còn, và cần thêm một điều kiện để chọn ra một nghiệm. Chương 10 xử lý vấn đề này.

::: check chk:pfo-generalized
1. Cho $g(x) = |x|$ trên $\mathbb{R}$. Hàm $u(x, t) = g(x - bt)$ thỏa mãn @eq:pfo-constant theo nghĩa thông thường trên tập nào?
2. Tính vế trái của @eq:pfo-integrated với $n = 1$, $b = 0$, $u = 1$ và $g = 0$. Những hàm $\psi$ nào cho thấy $u$ không phải là nghiệm với $g$ này?
3. Cho $g_k \to g$ đều, với $g_k \in C^1(\mathbb{R}^n)$. Chứng tỏ rằng các nghiệm với giá trị ban đầu $g_k$ hội tụ đều về $g(x - bt)$.
:::

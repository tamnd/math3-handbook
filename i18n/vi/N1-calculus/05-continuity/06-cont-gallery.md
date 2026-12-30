---
title: Một bộ sưu tập các hàm
source: content/N1-calculus/05-continuity/06-cont-gallery.md
source_hash: "4c761dc2"
translator: agent
reviewed_by: ""
---

Hình ảnh hàm liên tục như một đồ thị vẽ được mà không nhấc bút là một chỉ dẫn tốt cho các hàm ở phổ thông. Định nghĩa bằng $\varepsilon$ và $\delta$ cho phép những hàm kỳ lạ hơn nhiều, và mục này giới thiệu ba hàm như vậy. Mỗi hàm thử định nghĩa theo một cách khác nhau, và mỗi hàm sẽ trở lại ở phần sau của sách.

Hàm thứ nhất là hàm Dirichlet của @ex:cont-sequential-no-limit, với $D(x) = 1$ khi $x$ hữu tỉ và $D(x) = 0$ khi $x$ vô tỉ. @fig:cont-dirichlet thử vẽ hàm này. Một hình vẽ chỉ thể hiện được hữu hạn điểm, nên nó cho thấy hai đường chấm chấm. Đồ thị thật không có chỗ hở nào mà ta có thể nhìn thấy trên cả hai đường, vì mỗi khoảng đều chứa điểm của cả hai loại.

::: figure fig:cont-dirichlet {fig=n1-dirichlet width=0.8}
Hàm Dirichlet trên $[0, 1]$: giá trị 1 tại các số hữu tỉ (ở đây là các phân số có mẫu số không quá 30) và 0 tại các số vô tỉ (ở đây là 120 bội của $\sqrt2$, đưa về $[0, 1]$). Mỗi khoảng đều chứa điểm của cả hai đường, nên hàm không có giới hạn tại điểm nào.
:::

::: proposition prop:cont-dirichlet (Hàm Dirichlet không liên tục tại điểm nào)
Hàm Dirichlet gián đoạn tại mọi số thực.
:::

::: proof
@ex:cont-sequential-no-limit cho, với mỗi $a$, các dãy số hữu tỉ $x_n \to a$ và các dãy số vô tỉ $y_n \to a$, với $D(x_n) = 1$ và $D(y_n) = 0$ với mọi $n$. Nhiều nhất một trong hai dãy hằng này dần tới $D(a)$, nên điều kiện của @cor:cont-sequential không thỏa mãn.
:::

::: lean prop:cont-dirichlet
:::

Nhân $D$ với $x$, ta được hàm $x D(x)$ liên tục tại đúng một điểm 0 và không liên tục ở mọi điểm khác (@exr:cont-one-point). Một thay đổi nhỏ hơn cho một hàm liên tục tại nhiều điểm. Viết mỗi số hữu tỉ $x$ thành phân số tối giản $p/q$ với $q \ge 1$, và gọi **hàm Thomae** là
$$ T(x) = \begin{cases} 1/q & \text{nếu } x = p/q \text{ tối giản}, \\ 0 & \text{nếu } x \text{ vô tỉ}. \end{cases} $$
Như vậy $T(0) = T(1) = 1$, $T(\tfrac12) = \tfrac12$, $T(\tfrac13) = T(\tfrac23) = \tfrac13$, và $T(\tfrac{7}{10}) = \tfrac1{10}$. @fig:cont-thomae cho thấy vì sao đồ thị này được gọi là hàm bỏng ngô. Các giá trị lớn thì ít: trên mỗi mức $\varepsilon$ chỉ có hữu hạn điểm trong $[0, 1]$.

::: figure fig:cont-thomae {fig=n1-thomae width=0.8}
Hàm Thomae trên $[0, 1]$, vẽ tại các phân số có mẫu số không quá 40. Trên mức nét đứt $\varepsilon = \tfrac15$ chỉ có bảy điểm, là các phân số có $q \le 4$ (vẽ to hơn). Gần mọi $a$ khác bảy điểm này, mọi giá trị đều không quá $\varepsilon$.
:::

::: proposition prop:cont-thomae (Hàm Thomae)
Với mọi số thực $a$, $\lim_{x \to a} T(x) = 0$. Do đó $T$ liên tục tại mọi số vô tỉ và gián đoạn tại mọi số hữu tỉ.
:::

::: proof
Hàm có chu kỳ 1, vì $p/q$ và $p/q + 1 = (p + q)/q$ có cùng mẫu số khi viết dưới dạng tối giản. Vậy chỉ cần xét $a$ với $0 < a < 1$; các điểm khác chỉ cần thay đổi nhỏ. Cho $\varepsilon > 0$, và chọn một số nguyên $m$ với $1/m < \varepsilon$. Các phân số trong $[0, 1]$ có mẫu số $q \le m$ chỉ có hữu hạn, nhiều nhất là $2 + 3 + \dots + (m + 1)$. Vậy trong các phân số đó mà khác $a$, có một phân số gần $a$ nhất, ở khoảng cách $\delta > 0$. Khi đó mỗi $x \ne a$ với $|x - a| < \delta$ hoặc là số vô tỉ, với $T(x) = 0$, hoặc là một phân số có mẫu số $q > m$, với $T(x) = 1/q < 1/m < \varepsilon$. Vậy $|T(x) - 0| < \varepsilon$, và giới hạn bằng 0.

Nếu $a$ vô tỉ thì $T(a) = 0$ bằng giới hạn, và $T$ liên tục tại $a$. Nếu $a = p/q$ hữu tỉ thì $T(a) = 1/q > 0$ khác giới hạn, và $T$ có một gián đoạn bỏ được tại $a$.
:::

::: lean prop:cont-thomae
:::

Hàm Thomae liên tục tại các số vô tỉ và chỉ tại đó. Điều ngược lại là không thể: không có hàm nào liên tục tại các số hữu tỉ và gián đoạn tại các số vô tỉ. Đây là nội dung của @exr:cont-thomae-volterra, ở mức 4.

Hàm thứ ba dao động, nhưng ngày càng yếu đi. Nó dùng $\sin$, hàm mà Chương 16 định nghĩa; ở đây ta chỉ cần biết $\sin$ xác định trên $\mathbb{R}$ và $|\sin t| \le 1$. Đặt
$$ g(x) = x \sin(1/x) \text{ với } x \ne 0 , \qquad g(0) = 0 . $$
Đồ thị trong @fig:cont-x-sin-inv-x cắt trục hoành tại các điểm $1/(k\pi)$, vô số lần ở gần 0. Nó gặp các đường thẳng $y = x$ và $y = -x$ vô số lần ở gần 0, tại những chỗ $\sin(1/x) = \pm 1$, và không bao giờ ra khỏi miền nằm giữa hai đường thẳng đó.

::: figure fig:cont-x-sin-inv-x {fig=n1-x-sin-inv-x width=0.8}
Đồ thị của $x \sin(1/x)$ (Chương 16 định nghĩa $\sin$) giữa hai đường nét đứt $y = x$ và $y = -x$. Gần 0 có vô số dao động, nhưng biên độ của chúng giảm theo $|x|$, nên hàm liên tục tại 0 với giá trị 0.
:::

::: example ex:cont-x-sin (Dao động tắt dần)
Vì $|\sin(1/x)| \le 1$ nên $-|x| \le g(x) \le |x|$. Cả hai cận đều dần tới 0, nên @prop:cont-squeeze cho $\lim_{x \to 0} g(x) = 0 = g(0)$, và $g$ liên tục tại 0. Tại $x \ne 0$, hàm liên tục theo @thm:continuity-algebra và @thm:composition-continuous, khi Chương 16 đã chứng minh $\sin$ liên tục. So sánh với $\sin(1/x)$ của @ex:cont-sequential-no-limit: hàm này không có giới hạn tại 0, nên không có giá trị nào tại 0 làm nó liên tục. Thừa số $x$ ép dao động về 0.
:::

Bộ sưu tập này sẽ trở lại ở các chương sau. Chương 7 chỉ ra rằng $x \sin(1/x)$ không có đạo hàm tại 0, còn $x^2 \sin(1/x)$ thì có. Chương 10 chỉ ra rằng hàm Thomae có tích phân Riemann, còn hàm Dirichlet thì không. Cả hai sự kiện đều đến từ cùng một khác biệt: $T$ nhỏ trừ tại một số ít điểm, còn $D$ không bao giờ gần một giá trị duy nhất.

::: pitfall pit:cont-pen-picture
Hình ảnh đồ thị vẽ không nhấc bút có thể gây hiểu lầm theo cả hai chiều. Hàm Thomae liên tục tại mọi số vô tỉ, nhưng không có mảnh nào của đồ thị của nó vẽ được bằng bút. Còn $1/x$ trên $\mathbb{R} \setminus \{0\}$ là một hàm liên tục mà đồ thị cần hai nét vẽ. Tính liên tục là một tính chất tại từng điểm, được định nghĩa bằng $\varepsilon$ và $\delta$. Hình ảnh cây bút khớp với nó đối với các hàm trên một khoảng, và Chương 6 chứng minh phần còn đúng của hình ảnh đó: định lý giá trị trung gian.
:::

::: check chk:cont-gallery
1. Tính $T(0.75)$, $T(\tfrac{6}{9})$ và $T(\sqrt2 - 1)$.
2. Với $\varepsilon = \tfrac14$, hãy tìm một $\delta$ dùng được trong chứng minh của @prop:cont-thomae tại $a = 1/\sqrt2 \approx 0.7071$.
3. Hàm $x^2 D(x)$ có liên tục tại 0 không? Có liên tục tại 1 không?
:::

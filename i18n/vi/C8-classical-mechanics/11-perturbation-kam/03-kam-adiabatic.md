---
title: "Bất biến đoạn nhiệt"
source: content/C8-classical-mechanics/11-perturbation-kam/03-kam-adiabatic.md
source_hash: "64057ded"
translator: agent
reviewed_by: ""
---

Hãy treo một chiếc đèn trên một sợi dây và kéo dây lên thật chậm trong khi đèn đu đưa. Năng lượng thay đổi, vì bạn sinh công. Biên độ và tần số cũng thay đổi. Nhưng có một đại lượng gần như không đổi, và đó là tác dụng.

## Một tham số thay đổi chậm

Cho $H(q, p, \tau)$ là một hàm Hamilton có một bậc tự do phụ thuộc vào một tham số $\tau$. Ta cho tham số di chuyển chậm, với $\tau = \varepsilon t$. Cho đến thời điểm $1/\varepsilon$ tham số đi từ $0$ đến $1$, nên nó thay đổi một lượng hữu hạn. Nói chung năng lượng cũng vậy.

::: definition def:kam-adiabatic-invariant (Bất biến đoạn nhiệt)
Một hàm $A(q, p, \tau)$ là một **bất biến đoạn nhiệt** của $H(q, p, \varepsilon t)$ nếu với mỗi $\kappa > 0$ tồn tại một $\varepsilon_0 > 0$ sao cho với $0 < \varepsilon < \varepsilon_0$ các nghiệm đang xét thỏa mãn
$$ \bigl\lvert A\bigl( q(t), p(t), \varepsilon t \bigr) - A\bigl( q(0), p(0), 0 \bigr) \bigr\rvert < \kappa \qquad \text{với } 0 \le t \le \frac1\varepsilon . $$ {#eq:kam-adiabatic-def}
:::

::: lean def:kam-adiabatic-invariant
:::

::: proposition prop:kam-adiabatic (Tác dụng là một bất biến đoạn nhiệt)
Giả sử với mỗi $\tau$ cố định trong một khoảng mở chứa $[0, 1]$ hệ $H(q, p, \tau)$ có các biến tác dụng-góc $(\varphi, I)$ trên một miền với $a < I < b$. Ở đây $I$ là diện tích bên trong quỹ đạo kín chia cho $2\pi$. Cho các biến phụ thuộc trơn vào $\tau$, và cho tần số là $\nu(I, \tau) > 0$. Cho $a < a' < b' < b$. Khi đó tồn tại $C$ và $\varepsilon_0 > 0$ sao cho với $0 < \varepsilon < \varepsilon_0$ mỗi nghiệm có $a' \le I(0) \le b'$ thỏa mãn
$$ \lvert I(t) - I(0)\rvert \le C\varepsilon \qquad \text{với } 0 \le t \le \frac1\varepsilon . $$ {#eq:kam-adiabatic-bound}
:::

::: lean prop:kam-adiabatic
:::

Bạn chứng minh điều này trong @exr:kam-adiabatic. Hai sự kiện làm nên chứng minh. Thứ nhất, dọc theo một nghiệm $I' = \varepsilon g(\varphi, I, \tau)$, vì $I$ không đổi khi $\tau$ đứng yên. Thứ hai, trung bình của $g$ theo $\varphi$ là $0$. Lý do là một diện tích. Ánh xạ $(\varphi, I) \mapsto (q, p)$ giữ nguyên diện tích với mỗi $\tau$. Vậy đường cong $I = \text{const}$ bao cùng một diện tích $2\pi I$ với mỗi $\tau$, và các điểm của nó di chuyển ra ngoài nhiều như vào trong. Khi đó nguyên lý trung bình hóa cho $J' = 0$, và với một góc và $\nu > 0$ nó đúng với sai số cỡ $\varepsilon$.

Giả thiết $\nu > 0$ là cần thiết. Gần một đường phân lưu tần số dần tới $0$, và ở đó sự thay đổi của tác dụng không phải là $O(\varepsilon)$.

## Con lắc trên một sợi dây

::: example ex:kam-pendulum-rope (Một con lắc có độ dài tăng chậm)
Cho con lắc có khối lượng $1$ và độ dài $\ell(\tau)$ với $\tau = \varepsilon t$. Hàm Hamilton là
$$ H(q, p, \tau) = \frac{p^2}{2\ell(\tau)^2} - g\ell(\tau)\cos q , $$ {#eq:kam-rope}
sai khác một số hạng chỉ phụ thuộc vào thời gian. Với các dao động nhỏ quanh $q = 0$ có năng lượng $E$ tính từ điểm thấp nhất, hệ là một dao động tử với $\nu = \sqrt{g/\ell}$. Tác dụng của nó là $I \approx E/\nu$. Vậy một tác dụng không đổi có nghĩa là
$$ E \propto \ell^{-1/2} , \qquad \text{biên độ} \propto \ell^{-3/4} . $$ {#eq:kam-rope-laws}
Quy luật thứ hai suy ra từ $E \approx \frac12g\ell\,q_{\max}^2$. Nếu độ dài tăng gấp đôi một cách chậm rãi, năng lượng tính từ điểm thấp nhất giảm theo thừa số $0.71$, và góc đu giảm theo thừa số $0.59$.
:::

Với một dao động lớn tác dụng không có công thức sơ cấp, nhưng @prop:larn-pendulum viết nó bằng các tích phân eliptic. Gói `examples/C8/kam` tính tác dụng từ trung bình cộng-nhân và theo dõi con lắc bằng phương pháp của @alg:foe-rk4. Ta lấy $g = 1$, $\ell = 1 + \varepsilon t$ và xuất phát từ trạng thái nghỉ với $q(0) = 1$.

| $\varepsilon$ | 0.01 | 0.005 | 0.0025 |
| --- | --- | --- | --- |
| thay đổi tương đối lớn nhất của $I$ | 0.0083 | 0.0041 | 0.0021 |

Với $\varepsilon = 0.01$ năng lượng tính từ điểm thấp nhất giảm từ $0.4597$ xuống $0.3329$, và đây là một sự mất mát $28$ phần trăm. Tác dụng thay đổi ít hơn $1$ phần trăm, và sự thay đổi tỉ lệ với $\varepsilon$.

Trong @fig:kam-adiabatic quỹ đạo đổi hình dạng và giữ diện tích của nó.

::: figure fig:kam-adiabatic {fig=c8-kam-adiabatic width=0.95}
Con lắc với $\ell = 1 + \varepsilon t$ và $\varepsilon = 0.01$. (a) Quỹ đạo trong mặt phẳng của $q$ và $p$ trong lần đu đầu tiên (nét đứt) và lần đu cuối cùng (màu nhấn). Đường cong trở nên hẹp và cao, và diện tích của nó giữ nguyên. (b) Năng lượng tính từ điểm thấp nhất (màu nhạt) và tác dụng (màu nhấn), mỗi đại lượng chia cho giá trị đầu tiên của nó, theo $\varepsilon t$.
:::

Hãy nhìn hai đường cong của @fig:kam-adiabatic(a) như một bức tranh của chứng minh. Một họ điểm trên đường cong đầu tiên di chuyển đến một họ điểm gần đường cong cuối cùng. Dòng giữ nguyên diện tích theo @thm:hmec-liouville, và sự thay đổi chậm đối xử với mọi điểm của đường cong gần như nhau.

::: check chk:kam-adiabatic
1. Một quả bóng có khối lượng $1$ nảy giữa hai bức tường cách nhau một khoảng $L$ với tốc độ $v$. Tìm tác dụng của nó. Điều gì xảy ra với năng lượng của nó nếu $L$ giảm chậm còn một nửa?
2. Một đứa trẻ trên xích đu làm biên độ tăng gấp đôi trong vài lần đu bằng cách cử động cơ thể. Vì sao điều này không mâu thuẫn với @prop:kam-adiabatic?
:::

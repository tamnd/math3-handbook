---
title: "Cộng hưởng và hỗn loạn"
source: content/C8-classical-mechanics/11-perturbation-kam/07-kam-resonances.md
source_hash: "05e8efbb"
translator: agent
reviewed_by: ""
---

Định lý KAM nói về các xuyến còn tồn tại. Ở đây ta nhìn vào những nơi mà các xuyến vỡ. Gần mỗi cộng hưởng hệ trông như một con lắc, và con lắc cho thấy thiệt hại lớn đến đâu.

## Cộng hưởng như một con lắc

Cho $\langle z, \nu(I_*)\rangle = 0$ với một vectơ $z \in \mathbb{Z}^n$, $z \ne 0$. Gần $I_*$ góc $\psi = \langle z, \varphi\rangle$ là chậm. Các tổ hợp khác của các góc là nhanh, và sau khi lấy trung bình chỉ còn lại các số hạng của $H_1$ phụ thuộc vào $\psi$. Ta giữ số hạng lớn nhất trong chúng.

::: proposition prop:kam-resonance-pendulum (Gần một cộng hưởng)
Cho $\langle z, \nu(I_*)\rangle = 0$, cho $c \ne 0$, và cho
$$ \bar H(\varphi, I) = H_0(I) + \varepsilon c\cos\langle z, \varphi\rangle , \qquad a = \Bigl\langle z, \frac{\partial^2H_0}{\partial I^2}(I_*)z\Bigr\rangle \ne 0 . $$ {#eq:kam-resonant}

1. Đường thẳng $I = I_* + Jz$ là bất biến. Trên nó, $\psi = \langle z, \varphi\rangle$ và $J$ thỏa mãn các phương trình Hamilton với hàm
$$ \mathcal{K}(\psi, J) = H_0(I_* + Jz) + \varepsilon c\cos\psi = H_0(I_*) + \tfrac12aJ^2 + \varepsilon c\cos\psi + O(J^3) . $$ {#eq:kam-pendulum}

2. Với $\varepsilon > 0$ nhỏ điểm $J = 0$, $\cos\psi = -\operatorname{sign}(ac)$ là một tâm. Các dao động nhỏ quanh nó có tần số $\sqrt{\varepsilon\lvert ac\rvert}$.
3. Với $\varepsilon > 0$ nhỏ đường phân lưu đi qua điểm yên ngựa bao quanh tâm, và độ rộng lớn nhất của nó theo $J$ là
$$ 4\sqrt{\varepsilon\Bigl\lvert\frac ca\Bigr\rvert} + O(\varepsilon) . $$ {#eq:kam-width}
:::

::: lean prop:kam-resonance-pendulum
:::

Bạn chứng minh điều này trong @exr:kam-resonance-pendulum. Độ rộng có cỡ $\sqrt\varepsilon$, dù nhiễu có cỡ $\varepsilon$. Vậy một cộng hưởng phá hủy các xuyến trong một lớp dày hơn nhiều so với điều ta mong đợi từ @eq:kam-trivial. Chuyển động trong lớp là chậm: chu kỳ của nó có cỡ $1/\sqrt\varepsilon$.

Với một $H_1$ giải tích các hệ số $c = c_z$ giảm theo hàm mũ của $\lvert z\rvert$. Vậy các lớp của các cộng hưởng bậc cao là mỏng, và tổng kích thước của chúng nhỏ. Điều này phù hợp với khẳng định 2 của @thm:kam-kam.

::: example ex:kam-rotor-resonances (Các đảo của rôto)
Các cú kích của @eq:kam-rotor-hamiltonian có chuỗi Fourier $\sum_m\delta(t - m) = 1 + 2\sum_{m \ge 1}\cos 2\pi mt$. Vậy
$$ H = \frac{p^2}2 + K\sum_{m \in \mathbb{Z}}\cos(q - 2\pi mt) . $$ {#eq:kam-rotor-fourier}
Mỗi số hạng là một cộng hưởng tại $p = 2\pi m$ với $a = 1$ và $\varepsilon c = K$. Mệnh đề dự đoán một độ rộng $4\sqrt K$. Ta đo đảo chính trên đường $q = \pi$:

| $K$ | 0.1 | 0.3 | 0.5 | 0.7 |
| --- | --- | --- | --- | --- |
| độ rộng từ các quỹ đạo | 1.25 | 2.13 | 2.69 | khoảng 3 |
| $4\sqrt K$ | 1.26 | 2.19 | 2.83 | 3.35 |

Công thức tốt với $K$ nhỏ. Với $K$ lớn hơn một lớp hỗn loạn ăn mòn mép của đảo.
:::

@fig:kam-islands so sánh các quỹ đạo với con lắc.

::: figure fig:kam-islands {fig=c8-kam-islands width=0.95}
Đảo chính của rôto bị kích. (a) Các quỹ đạo với $K = 0.3$ và các đường phân lưu của con lắc (màu nhấn) tại $p = 0$ và tại $p = 2\pi$. (b) Độ rộng trên đường $q = \pi$ từ các quỹ đạo (các điểm) và dự đoán $4\sqrt K$ (màu nhấn). Đường nét đứt đánh dấu khoảng cách $2\pi$ của các cộng hưởng cạnh nhau.
:::

## Sự chồng lấn

Chirikov hỏi khi nào các con lắc riêng rẽ thôi không còn riêng rẽ [@chirikov1979]. Các cộng hưởng của rôto cách nhau $2\pi$. Trong bức tranh con lắc, các đảo của chúng chạm nhau khi
$$ 4\sqrt K = 2\pi , \qquad K = \frac{\pi^2}4 \approx 2.47 . $$ {#eq:kam-chirikov}
Vượt quá giá trị này một quỹ đạo có thể đi từ một cộng hưởng sang cộng hưởng tiếp theo. Đây là một quy tắc chứ không phải một định lý. Giá trị thật ở gần $0.97$, nên quy tắc quá lạc quan về trật tự. Nó bỏ qua các cộng hưởng ở giữa các cộng hưởng chính, chẳng hạn cộng hưởng tại $p = \pi$, và nó bỏ qua các lớp hỗn loạn ở các đường phân lưu. Điểm mạnh của nó là nó cho một ước lượng nhanh ở nơi không có gì khác cho được.

## Hỗn loạn trong một thế trơn

Các hệ thật có cư xử như rôto không? Hénon và Heiles nghiên cứu chuyển động của một ngôi sao trong một thiên hà với mô hình
$$ H = \tfrac12(p_1^2 + p_2^2 + x^2 + y^2) + x^2y - \tfrac13y^3 $$ {#eq:kam-henon-heiles}
và tìm một tích phân đầu thứ hai [@henon1964]. Họ vẽ các điểm mà tại đó các quỹ đạo cắt mặt $x = 0$. Tại năng lượng $1/12$ các điểm có vẻ nằm trên các đường cong, như thể có một tích phân đầu thứ hai. Tại năng lượng $1/8$ có các đường cong và cũng có một miền mà ở đó các điểm của một quỹ đạo nằm rải rác. Tại năng lượng $1/6$, năng lượng lớn nhất có chuyển động bị chặn, hầu hết các điểm đều nằm rải rác. Năng lượng đóng vai trò của $\varepsilon$, vì các số hạng bậc ba nhỏ với $x$ và $y$ nhỏ. Theo @prop:kam-section-area mỗi bức tranh thuộc về một ánh xạ giữ nguyên diện tích, nên các bức tranh trông giống các bức tranh của rôto. Con lắc kép của @fig:lagm-chaos là một ví dụ khác.

## Các khe trong số chiều cao hơn

Một mặt năng lượng có số chiều $2n - 1$, và một xuyến bất biến có số chiều $n$. Với $n = 2$ các số này là $3$ và $2$. Vậy một xuyến chia đôi mặt năng lượng, và một quỹ đạo ở giữa hai xuyến không bao giờ thoát ra được. Trong trường hợp này định lý KAM cho sự ổn định với mọi điểm ban đầu, kể cả các điểm nằm trong các khe, nếu $H$ thỏa mãn một điều kiện không suy biến trên mỗi mặt năng lượng.

Với $n \ge 3$ các số chiều là $5$ và $3$, hoặc tệ hơn. Một xuyến có số chiều $3$ không chia đôi một không gian có số chiều $5$, cũng như một đường cong không chia đôi $\mathbb{R}^3$. Các khe tạo thành một mạng lưới liên thông. Arnold đưa ra một ví dụ về một hệ mà trong đó một quỹ đạo di chuyển qua mạng lưới, nên tác dụng của nó thay đổi một lượng cố định, dù nhiễu nhỏ đến đâu [@arnold1964]. Chuyển động này được gọi là khuếch tán Arnold. Nó có xảy ra trong các hệ điển hình hay không là một bài toán khó.

::: check chk:kam-resonances
1. Tìm $z$, $a$ và độ rộng của lớp với $H_0 = \frac12(I_1^2 + I_2^2)$ và $\varepsilon H_1 = \varepsilon\cos(\varphi_1 - \varphi_2)$. Các tác dụng di chuyển theo hướng nào?
2. Quy tắc Chirikov với $H = \frac12p^2 + \varepsilon\cos q + \varepsilon\cos(q - t)$: tại $\varepsilon$ nào các đảo chạm nhau?
3. Vì sao $a$ có thể bằng $0$ dù @eq:kam-nondegenerate đúng?
:::

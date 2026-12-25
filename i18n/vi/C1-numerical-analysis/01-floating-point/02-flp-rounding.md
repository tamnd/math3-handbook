---
title: Làm tròn và mô hình chuẩn
source: content/C1-numerical-analysis/01-floating-point/02-flp-rounding.md
source_hash: "6d2e63e5"
translator: agent
reviewed_by: ""
---

Tổng chính xác của $\operatorname{fl}(0.1)$ và $\operatorname{fl}(0.2)$ là
$$ 0.3000000000000000166533453693773481063544750213623046875 . $$
Nó nằm đúng chính giữa hai số lân cận của nó trong độ chính xác kép, $0.29999999999999998889\ldots$ và $0.30000000000000004440\ldots$, và máy tính lưu số trên. Máy giữ số nào, và số đó có thể cách giá trị đúng bao xa, là chủ đề của mục này.

## Làm tròn đến số gần nhất

Phép làm tròn đến số gần nhất ánh xạ một số thực $x$ trong miền của $F$ thành $\operatorname{fl}(x)$, phần tử của $F$ gần $x$ nhất. Một trường hợp hòa đi đến số lân cận có chữ số cuối $d_{p - 1}$ là chẵn. Quy tắc này, hòa về chẵn, là mặc định của chuẩn [@ieee2019], và nó không để sai số của các trường hợp hòa trôi về một hướng. Trong @fig:flp-opening, trường hợp hòa $5.5$ đi đến $6 = (1.10)_2 \cdot 2^2$, không đến $5 = (1.01)_2 \cdot 2^2$. Tổng ở trên đi lên vì cùng lý do đó.

::: theorem thm:flp-rounding (Sai số làm tròn là tương đối)
Cho $x$ là một số thực với $\beta^{e_{\min}} \le \lvert x \rvert \le x_{\max}$, số lớn nhất của $F$. Khi đó
$$ \operatorname{fl}(x) = x (1 + \delta) , \qquad \lvert \delta \rvert \le u , $$ {#eq:flp-rounding}
và cũng có $\operatorname{fl}(x) = x / (1 + \eta)$ với $\lvert \eta \rvert \le u$.
:::

::: proof
Cho $x > 0$, vì phép làm tròn đối xứng, và cho $\beta^{e} \le x < \beta^{e + 1}$. Khi đó $e \ge e_{\min}$, và $x$ nằm giữa hai phần tử của $F$ cách nhau $\operatorname{ulp}(x) = \beta^{e - p + 1}$; với $e = e_{\max}$, điều này dùng $x \le x_{\max}$. Phần tử gần hơn cách $x$ không quá nửa khoảng cách này, nên
$$ \lvert \operatorname{fl}(x) - x \rvert \le \frac{1}{2} \beta^{e - p + 1} = \frac{1}{2} \beta^{1 - p} \beta^{e} \le u \lvert x \rvert . $$
Đặt $\delta = (\operatorname{fl}(x) - x)/x$. Với dạng thứ hai, $\operatorname{fl}(x) \ge \beta^{e}$, vì $\beta^{e}$ thuộc $F$ và phép làm tròn giữ thứ tự, nên cùng cận đó không quá $u \operatorname{fl}(x)$; đặt $\eta = (x - \operatorname{fl}(x))/\operatorname{fl}(x)$.
:::

::: lean thm:flp-rounding
:::

Đây là @prop:num-rounding của N1 cho một hệ bất kỳ. Với trường hợp hòa $x = 1 + u$, $\lvert \delta \rvert = u/(1 + u)$, trường hợp xấu nhất. @fig:flp-rounding cho thấy sai số tương đối với nhiều số thực.

::: figure fig:flp-rounding {fig=c1-flp-rounding width=0.9}
Sai số làm tròn tương đối $\lvert \operatorname{fl}(x) - x \rvert / (u x)$ trong độ chính xác kép với 2000 số thực ngẫu nhiên $x$ trong $[1, 8]$, mỗi số có 80 chữ số nhị phân. Mọi điểm đều nằm dưới 1, cận của @thm:flp-rounding. Trong $[2^{E}, 2^{E + 1})$, sai số tuyệt đối không quá $2^{E} u$, nên các điểm nằm dưới đường cong $2^{E}/x$ (màu nhấn).
:::

Dưới $\beta^{e_{\min}}$, khoảng cách cố định, và sai số tương đối có thể lớn đến 1. Với mọi $x$ trong miền, $\operatorname{fl}(x) = x(1 + \delta) + \eta$ với $\lvert \delta \rvert \le u$, $\lvert \eta \rvert \le \frac{1}{2} \beta^{e_{\min} - p + 1}$ và $\delta \eta = 0$. Cuốn sách này hiếm khi đến gần miền đó, và từ đây ta bỏ qua nó.

## Mô hình chuẩn

Chuẩn yêu cầu rằng $+$, $-$, $\times$, $/$ và $\sqrt{\phantom{x}}$ cho kết quả chính xác được làm tròn một lần (@rem:num-ieee). Vì vậy @thm:flp-rounding cho một mô hình cho mọi phép toán, và phân tích của chương này chỉ dùng mô hình này.

::: definition def:flp-standard-model (Mô hình chuẩn)
Cho $x$ và $y$ là các số của $F$, và cho $\operatorname{op}$ là một trong $+$, $-$, $\times$, $/$. **Mô hình chuẩn của số học dấu phẩy động** nói rằng kết quả tính được thỏa mãn
$$ \operatorname{fl}(x \operatorname{op} y) = (x \operatorname{op} y)(1 + \delta) , \qquad \lvert \delta \rvert \le u , $$ {#eq:flp-model}
và $\operatorname{fl}(\sqrt{x}) = \sqrt{x} (1 + \delta)$ với $\lvert \delta \rvert \le u$, miễn là không có kết quả nào bị tràn hoặc có độ lớn rơi xuống dưới $\beta^{e_{\min}}$. Số $\delta$ có thể khác nhau với mỗi phép toán.
:::

::: lean def:flp-standard-model
:::

Theo dạng thứ hai của @thm:flp-rounding, ta cũng có thể dùng $\operatorname{fl}(x \operatorname{op} y) = (x \operatorname{op} y) / (1 + \eta)$ với $\lvert \eta \rvert \le u$. Mô hình cho phép mọi sai số có độ lớn $u$, nên các cận của nó đúng trên mọi máy tính theo chuẩn. Một số sự kiện chính xác của phần cứng không suy ra được từ nó, và một vài thuật toán dùng chúng. Đây là sự kiện có ích nhất.

::: lemma lem:flp-sterbenz (Bổ đề Sterbenz)
Cho $x$ và $y$ là các số của $F$ với $\beta = 2$ và $y/2 \le x \le 2y$. Khi đó $x - y$ thuộc $F$, nên $\operatorname{fl}(x - y) = x - y$ một cách chính xác.
:::

::: proof
Cả hai số đều dương. Giả sử $y \le x$; trường hợp kia giống vậy, với $x$ và $y$ đổi chỗ cho nhau. Cho $y = M_y 2^{e - p + 1}$ với $e$ là số mũ của $y$ và một số nguyên $0 < M_y < 2^{p}$. Số mũ của $x$ ít nhất là $e$, nên $x = M_x 2^{e - p + 1}$ với một số nguyên $M_x$. Khi đó
$$ x - y = (M_x - M_y) \, 2^{e - p + 1} , \qquad 0 \le x - y \le 2y - y = y , $$
nên $0 \le M_x - M_y \le M_y < 2^{p}$. Mọi $M 2^{e - p + 1}$ với một số nguyên $0 \le M < 2^{p}$ và $e \ge e_{\min}$ đều thuộc $F$, nên $x - y$ thuộc $F$.
:::

::: lean lem:flp-sterbenz
:::

Vậy phép trừ hai số gần nhau không tạo ra sai số mới. Nhưng @sec:flp-cancellation chỉ ra mặt tối: nó giữ lại các sai số cũ của $x$ và $y$, và các sai số này trở nên lớn so với kết quả.

::: example ex:flp-model-chain (Một chuỗi phép toán)
Tính $z = (x + y) \cdot w$ với các số $x$, $y$, $w$ của $F$. Theo @eq:flp-model hai lần,
$$ \hat{z} = \bigl((x + y)(1 + \delta_1)\bigr) w (1 + \delta_2) = z (1 + \delta_1)(1 + \delta_2) , \qquad \lvert \delta_1 \rvert, \lvert \delta_2 \rvert \le u . $$
Vậy $\hat{z} = z(1 + \theta)$ với $\lvert \theta \rvert \le 2u + u^2$. Tổng quát, một tích của $n$ thừa số $1 + \delta_i$ là $1 + \theta$ với $\lvert \theta \rvert \le \gamma_n = nu/(1 - nu)$ khi $nu < 1$, theo @lem:nla-gamma.
:::

Nhiều bộ xử lý có phép nhân cộng hợp nhất $\operatorname{fma}(x, y, z) = \operatorname{fl}(xy + z)$, chỉ làm tròn một lần. Nó nhanh hơn và chính xác hơn, nhưng nó thay đổi các chữ số tính được. Go có thể hợp nhất `x*y + z` trên một số bộ xử lý; phép chuyển kiểu `float64(x*y) + z` ngăn điều này, và các chương trình của ta dùng nó ở những chỗ các chữ số có ý nghĩa.

::: pitfall pit:flp-model-range
Mô hình chuẩn chỉ đúng trong miền chuẩn. Tích $10^{200} \cdot 10^{200}$ bị tràn thành $+\infty$, và $10^{-200} \cdot 10^{-200}$ rơi về $0$. Hãy đổi tỉ lệ dữ liệu, hoặc dùng lôgarit, khi các số có thể ra khỏi miền.
:::

::: check chk:flp-rounding
1. Làm tròn $x = 2.6$ và $x = 4.5$ trong $F(2, 3, -1, 2)$ của @fig:flp-opening.
2. Trong độ chính xác kép, $\operatorname{fl}(1 + 3u)$ bằng bao nhiêu? Đó có phải là một trường hợp hòa không?
3. Hai số $x = 3$ và $y = 7$ có thỏa mãn điều kiện của @lem:flp-sterbenz không? Dù sao thì $\operatorname{fl}(7 - 3)$ có chính xác không?
:::

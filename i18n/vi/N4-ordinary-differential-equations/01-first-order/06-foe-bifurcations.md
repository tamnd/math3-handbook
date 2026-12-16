---
title: Rẽ nhánh
source: content/N4-ordinary-differential-equations/01-first-order/06-foe-bifurcations.md
source_hash: "59b24617"
translator: agent
reviewed_by: ""
---

Trong mô hình đánh bắt, đường pha giữ nguyên dạng với $h < \tfrac14$, với một điểm đẩy nằm dưới một điểm hút, và mất cả hai điểm cân bằng với $h > \tfrac14$. Mục này nghiên cứu những thay đổi như vậy cho một phương trình có tham số,
$$ y' = f(r, y) , $$ {#eq:foe-parameter}
trong đó $f$ thuộc lớp $C^2$ trên một tập mở của mặt phẳng $(r, y)$.

::: definition def:foe-bifurcation (Rẽ nhánh)
Một giá trị $r_0$ là một giá trị **rẽ nhánh** của @eq:foe-parameter nếu các đường pha với $r$ gần $r_0$ không cùng một dạng. Tức là có những giá trị $r$ gần $r_0$ tùy ý mà với chúng số lượng hoặc loại của các điểm cân bằng khác với tại $r_0$. Tập $\{ (r, y) : f(r, y) = 0 \}$, được vẽ cùng với loại của mỗi điểm cân bằng, là **biểu đồ rẽ nhánh**.
:::

Trong một biểu đồ rẽ nhánh, tham số chạy sang phải và các điểm cân bằng được vẽ phía trên nó. Một đường thẳng đứng tại $r$ cắt biểu đồ tại các điểm cân bằng của đường pha tại $r$. Ta vẽ các điểm hút bằng nét liền và các điểm đẩy bằng nét đứt.

## Nơi rẽ nhánh có thể xảy ra

::: lemma lem:foe-no-bifurcation (Không có rẽ nhánh tại một điểm cân bằng đơn)
Cho $f(r_0, c) = 0$ và $f_y(r_0, c) \ne 0$. Khi đó có $\varepsilon, \delta > 0$ và một hàm $\gamma$ thuộc lớp $C^2$ trên $(r_0 - \varepsilon, r_0 + \varepsilon)$ với $\gamma(r_0) = c$, sao cho với mỗi $r$ trong khoảng này, điểm cân bằng duy nhất trong $(c - \delta, c + \delta)$ là $\gamma(r)$, và nó cùng loại với $c$.
:::

::: proof
Theo định lý hàm ẩn (@thm:implicit-function-two-variables), có $\varepsilon$, $\delta$ và $\gamma$ sao cho các không điểm của $f$ trong hình chữ nhật $(r_0 - \varepsilon, r_0 + \varepsilon) \times (c - \delta, c + \delta)$ là các điểm $(r, \gamma(r))$. Thu nhỏ $\varepsilon$, ta có thể giả sử $f_y(r, \gamma(r))$ cùng dấu với $f_y(r_0, c)$ với mọi $r$. Theo @prop:foe-sign-test, loại của $\gamma(r)$ là loại của $c$.
:::

Vậy một rẽ nhánh cần một điểm cân bằng $c$ với $f(r_0, c) = 0$ và $f_y(r_0, c) = 0$. Đây là một điều kiện cần. Phần còn lại của mục chỉ ra ba dạng hay gặp nhất.

## Rẽ nhánh yên-nút

Phương trình
$$ y' = r + y^2 $$ {#eq:foe-saddle-node}
có hai điểm cân bằng $\pm\sqrt{-r}$ với $r < 0$, một điểm với $r = 0$ và không có điểm nào với $r > 0$. Đạo hàm $f_y = 2y$ âm tại $-\sqrt{-r}$, một điểm hút, và dương tại $\sqrt{-r}$, một điểm đẩy. Khi $r$ tăng tới $0$, hai điểm gặp nhau và biến mất. @fig:foe-saddle-node vẽ chúng theo $r$. Đây là một **rẽ nhánh yên-nút**. Tên gọi đến từ các hệ trong mặt phẳng, nơi cùng một sự kiện nối một điểm yên ngựa với một điểm nút (Chương 9). Một số sách gọi là [rẽ nhánh gấp]{.idx} hay [rẽ nhánh tiếp xúc]{.idx}.

::: figure fig:foe-saddle-node {fig=n4-foe-saddle-node width=0.8}
Biểu đồ rẽ nhánh của $y' = r + y^2$: parabol $r = -y^2$, với các điểm hút $-\sqrt{-r}$ nét liền và các điểm đẩy $\sqrt{-r}$ nét đứt. Các đường pha tại $r = -1, 0, 1$ được vẽ thành các đường thẳng đứng có mũi tên.
:::

Mô hình đánh bắt có cùng dạng: $y(1 - y) - h = \tfrac14 - h - (y - \tfrac12)^2$, nên $u = y - \frac12$ cho $u' = (\tfrac14 - h) - u^2$, ảnh phản xạ $u \mapsto -u$ của @eq:foe-saddle-node với $r = h - \tfrac14$. Mệnh đề tiếp theo nói rằng dạng này là điển hình.

::: proposition prop:foe-saddle-node (Một tiêu chuẩn cho rẽ nhánh yên-nút)
Cho $f(r_0, c) = 0$, $f_y(r_0, c) = 0$, và cho
$$ f_{yy}(r_0, c) \ne 0 , \qquad f_r(r_0, c) \ne 0 . $$ {#eq:foe-saddle-node-test}
Khi đó gần $(r_0, c)$, các không điểm của $f$ lập thành một đường cong $r = \rho(y)$ với $\rho(c) = r_0$, $\rho'(c) = 0$ và
$$ \rho''(c) = -\frac{f_{yy}(r_0, c)}{f_r(r_0, c)} \ne 0 . $$
Vậy ở một phía của $r_0$ có hai điểm cân bằng gần $c$, và ở phía kia không có điểm nào.
:::

::: proof
Vì $f_r(r_0, c) \ne 0$, định lý hàm ẩn, với vai trò của $r$ và $y$ đổi chỗ, cho một hàm $\rho$ thuộc lớp $C^2$ gần $c$ với $f(\rho(y), y) = 0$, và đó là tất cả các không điểm gần $(r_0, c)$. Lấy đạo hàm:
$$ f_r \rho' + f_y = 0 , \qquad f_{rr} \rho'^2 + 2 f_{ry} \rho' + f_r \rho'' + f_{yy} = 0 . $$
Tại $y = c$, đẳng thức thứ nhất cho $\rho'(c) = 0$, vì $f_y(r_0, c) = 0$, và khi đó đẳng thức thứ hai cho $f_r \rho''(c) + f_{yy} = 0$. Vậy $\rho$ có một cực trị địa phương ngặt tại $c$. Nếu đó là một cực tiểu thì với $r$ lớn hơn $r_0$ một chút, phương trình $\rho(y) = r$ có hai nghiệm gần $c$, và với $r < r_0$ nó không có nghiệm nào. Một cực đại cho điều ngược lại.
:::

Với @eq:foe-saddle-node, $f_{yy} = 2$ và $f_r = 1$, nên $\rho''(0) = -2$, và $\rho(y) = -y^2$.

## Rẽ nhánh chĩa ba

Một số phương trình có một tính đối xứng: $f(r, -y) = -f(r, y)$. Khi đó $y = 0$ là một điểm cân bằng với mỗi $r$, và $f_r(r, 0) = 0$, nên tiêu chuẩn @eq:foe-saddle-node-test không áp dụng được. Ví dụ đơn giản nhất là
$$ y' = r y - y^3 . $$ {#eq:foe-pitchfork}
Với $r \le 0$, điểm cân bằng duy nhất là $0$, và nó là một điểm hút: với $r < 0$ theo tiêu chuẩn đạo hàm, và với $r = 0$ vì $y' = -y^3$. Với $r > 0$ có ba điểm cân bằng, $0$ và $\pm\sqrt{r}$. Ở đây $f_y(r, 0) = r > 0$, nên $0$ là một điểm đẩy, và $f_y(r, \pm\sqrt{r}) = r - 3r = -2r < 0$, nên hai điểm cân bằng mới là các điểm hút. Tại $r = 0$, điểm hút tại $0$ tách thành ba điểm cân bằng, như các răng của một cái chĩa. Đây là một **rẽ nhánh chĩa ba**, thuộc loại [trên tới hạn]{.idx}, vì các điểm cân bằng mới là các điểm hút và xuất hiện khi $0$ mất tính ổn định.

Phương trình $y' = ry + y^3$ có điều ngược lại: hai điểm đẩy $\pm\sqrt{-r}$ với $r < 0$ khép lại quanh điểm hút $0$ và để lại một điểm đẩy tại $r = 0$. Đó là một rẽ nhánh chĩa ba [dưới tới hạn]{.idx}. Trong trường hợp dưới tới hạn, một nghiệm gần $0$ bị đẩy qua $\pm\sqrt{-r}$ sẽ đi xa khỏi $0$, và với $r > 0$, mọi nghiệm trừ $0$ đều rời khỏi mọi tập bị chặn. Một hệ vật lý ở gần một rẽ nhánh chĩa ba dưới tới hạn có thể nhảy tới một trạng thái xa mà không có dấu hiệu báo trước.

Một dạng thứ ba là [rẽ nhánh trao đổi ổn định]{.idx} của $y' = ry - y^2$: các điểm cân bằng $0$ và $r$ cắt nhau tại $r = 0$ và đổi loại cho nhau. @exr:foe-transcritical yêu cầu vẽ biểu đồ của nó.

## Hiện tượng trễ

Xét
$$ y' = r + y - y^3 . $$ {#eq:foe-hysteresis}
Các điểm cân bằng nằm trên đường cong $r = y^3 - y$, và $f_y = 1 - 3y^2$ triệt tiêu tại $y = \pm 1/\sqrt3$, nơi $r = \mp 2/(3\sqrt3) = \mp 0.385$. Tại cả hai điểm, $f_{yy} = -6y \ne 0$ và $f_r = 1$, nên @prop:foe-saddle-node cho thấy hai rẽ nhánh yên-nút. Với $|r| < 0.385$ có ba điểm cân bằng: hai điểm ngoài là các điểm hút và điểm ở giữa là một điểm đẩy. Với $|r| > 0.385$ có một điểm hút. @fig:foe-hysteresis cho thấy đường cong các điểm cân bằng.

::: figure fig:foe-hysteresis {fig=n4-foe-hysteresis width=0.8}
Biểu đồ rẽ nhánh của $y' = r + y - y^3$: đường cong $r = y^3 - y$, với hai nhánh điểm hút nét liền và nhánh điểm đẩy ở giữa nét đứt. Khi $r$ tăng chậm, trạng thái đi theo nhánh dưới tới nếp gấp tại $r = 0.385$ rồi nhảy lên $2/\sqrt3$; khi tham số giảm chậm, trạng thái đi theo nhánh trên tới $r = -0.385$ rồi nhảy xuống.
:::

Cho $r$ tăng chậm từ $-1$. Trạng thái ở gần điểm hút dưới, điểm này đi lên dọc theo nhánh dưới của @fig:foe-hysteresis. Tại $r = 2/(3\sqrt3)$, điểm hút này gặp điểm đẩy và biến mất, và trạng thái chuyển tới điểm hút duy nhất, $y = 2/\sqrt3$, trên nhánh trên. Nếu bây giờ $r$ giảm, trạng thái ở lại trên nhánh trên, vượt qua giá trị mà tại đó nó đã nhảy, xuống tới $r = -2/(3\sqrt3)$, rồi nhảy xuống. Trạng thái ứng với một $r$ cho trước phụ thuộc vào quá khứ của $r$. Đây là [hiện tượng trễ]{.idx}.

Phân tích này coi $r$ là một hằng số và để nghiệm ổn định lại. Khi $r$ thay đổi theo thời gian, phương trình là $y' = f(r(t), y)$, không ôtônôm, và cách mô tả trên chỉ đúng nếu $r$ thay đổi chậm hơn nhiều so với tốc độ các nghiệm tiến về các điểm hút của chúng.

::: pitfall pit:foe-diagram-not-solutions
Một biểu đồ rẽ nhánh không phải là hình vẽ các nghiệm. Trục hoành của nó là tham số, không phải thời gian, và mỗi đường thẳng đứng là một đường pha. Một đường cong trong nó là một họ điểm cân bằng. Đọc một nhánh của biểu đồ như đồ thị của một nghiệm $y(t)$ dẫn tới những khẳng định sai, chẳng hạn “nghiệm tách làm hai tại $t = 0$”.
:::

::: check chk:foe-bifurcations
1. Tìm các giá trị rẽ nhánh của $y' = y^2 - 2y + r$ và vẽ các đường pha ở hai phía.
2. Chứng tỏ rằng $y' = r - e^{y}$ có một rẽ nhánh yên-nút tại $r = 0$, hoặc giải thích vì sao không.
3. Trong @eq:foe-pitchfork với $r = 1$ và $y(0) = -0.1$, giới hạn của $y(t)$ khi $t \to \infty$ là gì?
:::

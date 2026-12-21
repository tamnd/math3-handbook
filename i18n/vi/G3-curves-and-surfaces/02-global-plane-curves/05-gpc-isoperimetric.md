---
title: Bất đẳng thức đẳng chu
source: content/G3-curves-and-surfaces/02-global-plane-curves/05-gpc-isoperimetric.md
source_hash: "5ca88413"
translator: agent
reviewed_by: ""
---

Trong mọi hàng rào khép kín có độ dài cho trước, hàng rào nào bao được cánh đồng rộng nhất? Câu trả lời là đường tròn. Mục này chứng minh bất đẳng thức $L^2 \ge 4\pi A$ giữa độ dài và diện tích của một miền, với dấu bằng chỉ xảy ra cho đường tròn. Chứng minh là của Erhard Schmidt, và nó so sánh đường cong với một đường tròn có cùng bề rộng.

## Diện tích và độ dài

Cho $\boldsymbol{\beta}$ là một đường cong đóng đơn, chính quy và thuộc lớp $C^1$ trên mỗi mảnh trong hữu hạn mảnh, có độ dài $L$. Theo định lý đường cong Jordan (@thm:jordan-curve), nó bao một miền, và ta gọi $A$ là diện tích của miền đó. Ta cho đường cong chạy như [[positively-oriented-boundary|biên định hướng dương]] của miền này. Khi đó định lý Green cho diện tích dưới dạng một tích phân đường (@prop:area-line-integral):
$$ A = \oint_{\boldsymbol{\beta}} x\,dy = -\oint_{\boldsymbol{\beta}} y\,dx = \int_0^L x(s)\,y'(s)\,ds . $$ {#eq:gpc-area}

::: theorem thm:gpc-isoperimetric (Bất đẳng thức đẳng chu)
Cho $\boldsymbol{\beta}$ là một đường cong phẳng đóng đơn, chính quy và thuộc lớp $C^1$ trên mỗi mảnh trong hữu hạn mảnh, có độ dài $L$, và cho $A$ là diện tích của miền mà nó bao. Khi đó
$$ L^2 \ge 4\pi A , $$ {#eq:gpc-isoperimetric}
với dấu bằng khi và chỉ khi $\boldsymbol{\beta}$ là một đường tròn.
:::

::: proof
Cho $\boldsymbol{\beta}$ có tốc độ đơn vị và chạy như biên định hướng dương. Tọa độ thứ nhất $x$ của nó đạt một giá trị lớn nhất và một giá trị nhỏ nhất. Sau một phép tịnh tiến, các giá trị này là $r$ và $-r$, với một $r > 0$ nào đó, nên đường cong nằm giữa hai đường thẳng $x = r$ và $x = -r$ và chạm cả hai. Sau khi đổi điểm đầu, $x(0) = r$ và $x(s_1) = -r$ với một $s_1 \in (0, L)$ nào đó.

Bây giờ lấy đường tròn bán kính $r$ tâm tại gốc tọa độ, nó chạm cùng hai đường thẳng đó. Cho nó chạy với cùng tọa độ thứ nhất như đường cong. Với $s \in [0, L]$, đặt
$$ \bar y(s) = \sqrt{r^2 - x(s)^2} \ \text{ với } 0 \le s \le s_1 , \qquad \bar y(s) = -\sqrt{r^2 - x(s)^2} \ \text{ với } s_1 \le s \le L . $$
Điểm $\bar{\boldsymbol{\alpha}}(s) = (x(s), \bar y(s))$ nằm trên đường tròn, trên nửa trên khi $\boldsymbol{\beta}$ chạy từ đường thẳng bên phải sang đường thẳng bên trái và trên nửa dưới khi nó chạy ngược lại, như trong @fig:gpc-schmidt. Hàm $F(x) = \int_{-r}^x \sqrt{r^2 - u^2}\,du$ có $F' = \sqrt{r^2 - x^2}$, nên quy tắc dây chuyền cho
$$ -\int_0^{s_1} \bar y\,x'\,ds = -\big( F(x(s_1)) - F(x(0)) \big) = F(r) - F(-r) = \frac{\pi r^2}{2} , $$
là diện tích của một nửa hình tròn. Tương tự, tích phân trên $[s_1, L]$ bằng $\pi r^2/2$. Vậy $-\int_0^L \bar y\,x'\,ds = \pi r^2$. Bước này không cần $x$ đơn điệu.

Cộng điều này vào @eq:gpc-area:
$$ A + \pi r^2 = \int_0^L \big( x\,y' - \bar y\,x' \big)\,ds = \int_0^L (x, -\bar y) \cdot (y', x')\,ds . $$
Tại mỗi $s$, vectơ $(x, -\bar y)$ có độ dài $r$, và $(y', x')$ có độ dài $1$. Theo bất đẳng thức Cauchy-Schwarz, hàm dưới dấu tích phân không quá $r$, nên
$$ A + \pi r^2 \le L r . $$ {#eq:gpc-schmidt}
Bất đẳng thức giữa trung bình cộng và trung bình nhân (@prop:lag-am-gm) cho $2\sqrt{A\,\pi r^2} \le A + \pi r^2 \le Lr$. Bình phương rồi chia cho $r^2$: $4\pi A \le L^2$.

Dấu bằng. Nếu $L^2 = 4\pi A$ thì cả hai bất đẳng thức đều là đẳng thức. Từ bất đẳng thức thứ nhất, $A = \pi r^2$, nên $L = 2\pi r$ và $r = L/2\pi$. Từ @eq:gpc-schmidt, hàm liên tục $r - (x, -\bar y) \cdot (y', x')$, vốn $\ge 0$, có tích phân bằng $0$ trên mỗi mảnh, nên nó bằng $0$. Dấu bằng trong bất đẳng thức Cauchy-Schwarz cho $(x, -\bar y) = r\,(y', x')$, và đặc biệt $x = r\,y'$. Lập luận tương tự dùng được trong hệ tọa độ đã quay, và $r = L/2\pi$ không phụ thuộc vào hướng. Lấy hệ tọa độ $(X, Y) = (y, -x)$, quay một góc $-\pi/2$. Phép quay là thuận, nên đường cong vẫn được định hướng dương. Hai đường thẳng của nó là $X = c \pm r$ với một hằng số $c$, và kết quả $X - c = r\,dY/ds$ trở thành $y - c = -r\,x'$. Khi đó
$$ x^2 + (y - c)^2 = r^2\big( y'^2 + x'^2 \big) = r^2 , $$
nên $\boldsymbol{\beta}$ nằm trên một đường tròn. Vì nó đơn và đóng, nó chạy một vòng quanh đường tròn. Ngược lại, đường tròn bán kính $r$ có $L^2 = 4\pi^2 r^2 = 4\pi A$.
:::

::: figure fig:gpc-schmidt {fig=g3-gpc-schmidt width=0.7}
Đường tròn so sánh của Schmidt. Đường cong nằm giữa hai đường thẳng $x = \pm r$ và chạm cả hai. Đường tròn bán kính $r$ chạm cùng hai đường thẳng đó. Điểm $\bar{\boldsymbol{\alpha}}(s)$ của đường tròn có cùng tọa độ thứ nhất với $\boldsymbol{\beta}(s)$, trên nửa trên khi $\boldsymbol{\beta}$ chạy từ phải sang trái.
:::

## Tỉ số đẳng chu

::: definition def:gpc-isoperimetric-ratio (Tỉ số đẳng chu)
[Tỉ số đẳng chu]{.idx} của một đường cong đóng đơn có độ dài $L$ bao một diện tích $A$ là $Q = 4\pi A/L^2$.
:::

::: lean def:gpc-isoperimetric-ratio
:::

Tỉ số này không đổi qua các phép dời hình và các phép vị tự. Theo @thm:gpc-isoperimetric, $0 < Q \le 1$, và $Q = 1$ chỉ với đường tròn. Vậy $Q$ đo mức độ tròn của một đường cong. Hình vuông cạnh $1$ có $Q = 4\pi/16 = \pi/4 \approx 0.785$. Bất đẳng thức $L^2 \ge 4\pi A$ của @thm:gpc-isoperimetric là **bất đẳng thức đẳng chu** của mặt phẳng. @fig:gpc-polygons cho thấy tỉ số của các đa giác đều.

::: proposition prop:gpc-polygons (Đa giác đều)
Đa giác đều $n$ cạnh có tỉ số đẳng chu
$$ Q_n = \frac{\pi}{n\tan(\pi/n)} . $$ {#eq:gpc-polygon-ratio}
Tỉ số này tăng theo $n$ và dần tới $1$.
:::

::: proof
Lấy đa giác đều $n$ cạnh nội tiếp đường tròn đơn vị. Nó gồm $n$ tam giác có hai cạnh bằng $1$ và góc giữa chúng là $2\pi/n$. Vậy $A = \frac{n}{2}\sin(2\pi/n) = n\sin(\pi/n)\cos(\pi/n)$, và mỗi cạnh có độ dài $2\sin(\pi/n)$, nên $L = 2n\sin(\pi/n)$. Khi đó $Q_n = 4\pi n \sin\cos/(4n^2\sin^2) = \pi/(n\tan(\pi/n))$.

Đặt $x = \pi/n$, để $Q_n = x/\tan x$ với $0 < x \le \pi/3$. Hàm $g(x) = \tan x/x$ có đạo hàm $(x - \sin x\cos x)/(x^2\cos^2 x)$, dương vì $\sin 2x < 2x$. Vậy $g$ tăng, và $Q_n = 1/g(\pi/n)$ tăng theo $n$. Khi $x \to 0$, $\tan x/x \to 1$.
:::

::: lean prop:gpc-polygons
:::

::: figure fig:gpc-polygons {fig=g3-gpc-polygons width=1.0}
Bên trái: các đa giác đều $n$ cạnh với $n = 3, 4, 6, 12$ nội tiếp đường tròn đơn vị. Bên phải: tỉ số $Q_n$ của @eq:gpc-polygon-ratio với $3 \le n \le 24$, dần tới giá trị $1$ của đường tròn. Các tỉ số $0.605$, $0.785$, $0.907$ và $0.977$ của bốn đa giác bên trái được đánh dấu.
:::

Một đa giác là một đường cong đóng đơn có góc, nên định lý áp dụng được cho nó. Trong @sec:gpc-numeric, một chương trình tính tỉ số của hàng nghìn đa giác ngẫu nhiên, và không đa giác nào vượt được đa giác đều có cùng số cạnh. Việc trong mọi đa giác $n$ cạnh, đa giác đều có tỉ số lớn nhất là một định lý cổ điển, mà ta không chứng minh.

Có nhiều chứng minh khác của @thm:gpc-isoperimetric. Adolf Hurwitz đưa ra một chứng minh năm 1902 bằng chuỗi Fourier [@hurwitz1902]. Ông viết các tọa độ của một đường cong theo độ dài cung dưới dạng chuỗi Fourier và so sánh các hệ số trong các công thức của $L^2$ và $A$. @exr:gpc-wirtinger thực hiện chứng minh của ông cho các đường cong có tọa độ là đa thức lượng giác.

::: check chk:gpc-isoperimetric
1. Tìm tỉ số đẳng chu của một hình chữ nhật có các cạnh $1$ và $2$, và của tam giác đều.
2. Một hàng rào khép kín dài $100$ m bao một cánh đồng. Diện tích lớn nhất có thể là bao nhiêu?
3. Trong chứng minh của Schmidt, chỗ nào dùng việc đường cong chạm cả hai đường thẳng $x = \pm r$?
:::

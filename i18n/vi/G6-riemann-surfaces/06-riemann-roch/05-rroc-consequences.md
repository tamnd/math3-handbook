---
title: "Các hệ quả"
source: content/G6-riemann-surfaces/06-riemann-roch/05-rroc-consequences.md
source_hash: "d30ccef3"
translator: agent
reviewed_by: ""
---

Định lý Riemann-Roch có hai số hạng chưa biết. Trong nhiều trường hợp ta biết một trong hai, và khi đó định lý cho số hạng còn lại.

## Ước chính tắc và bậc lớn

::: proposition prop:rroc-canonical (Ước chính tắc) {lean="none: chứng minh dùng định lý Riemann-Roch, mà Mathlib không có"}
Cho $K$ là một ước chính tắc trên $X$. Khi đó $l(K) = g$ và $\deg K = 2g - 2$. Nếu $g \geq 1$ thì $|K|$ không có điểm cơ sở. Vậy với mỗi $p \in X$, có một vi phân chỉnh hình khác $0$ tại $p$.
:::

::: proof
Khẳng định thứ nhất gom hai phép kiểm tra sau @thm:rroc-riemann-roch. Cho $g \geq 1$ và $p \in X$. Một hàm khác hằng trong $L(p)$ sẽ có đúng một cực điểm, cấp $1$, và khi đó $X$ sẽ là $\mathbb{P}^1$ theo @cor:brc-simple-pole. Vậy $l(p) = 1$. Định lý với $D = p$ cho $1 - l(K - p) = 2 - g$, nên $l(K - p) = g - 1 = l(K) - 1$. Đây là @eq:divl-base-point-free. Theo @eq:rroc-omega-dimension, nó nói rằng $\Omega(p) \neq \Omega(0)$.
:::

::: proposition prop:rroc-large-degree (Bậc lớn) {lean="none: chứng minh dùng định lý Riemann-Roch, mà Mathlib không có"}
Cho $D$ là một ước trên $X$.

1. Nếu $\deg D > 2g - 2$ thì $l(D) = \deg D + 1 - g$.
2. Nếu $\deg D \geq 2g$ thì $|D|$ không có điểm cơ sở.
3. Nếu $\deg D \geq 2g + 1$ thì $l(D - p - q) = l(D) - 2$ với mọi $p, q \in X$, kể cả khi $p = q$.
:::

::: proof
1. Ở đây $\deg(K - D) < 0$, nên $l(K - D) = 0$ theo @thm:divl-dimension-bound.
2. Theo phần 1 cho $D$ và cho $D - p$, ta có $l(D) = \deg D + 1 - g \geq g + 1 \geq 1$ và $l(D - p) = l(D) - 1$. Đây là @eq:divl-base-point-free.
3. Bậc của $D - p - q$ ít nhất là $2g - 1$, nên phần 1 áp dụng được cho nó và cho $D$.
:::

Vậy dãy $l(np) - (n + 1 - g)$ của Mục 6.2 bằng $0$ với $n \geq 2g - 1$, tại mọi điểm $p$. Với $g \geq 1$, không thể hạ cận $2g - 2$ trong phần 1: ước $D = K$ có bậc $2g - 2$, và $l(K) = g$ lớn hơn $\deg K + 1 - g$ đúng một đơn vị.

## Giống 0

::: theorem thm:rroc-genus-zero (Các mặt giống 0) {lean="none: chứng minh dùng định lý Riemann-Roch và mặt cầu Riemann như một đa tạp phức, mà Mathlib không có"}
Với một mặt Riemann compact $X$, các khẳng định sau tương đương.

1. $X$ có giống $0$.
2. Có hai điểm khác nhau $p, q \in X$ với $p \sim q$.
3. Có một hàm phân hình trên $X$ với đúng một cực điểm, cấp $1$.
4. $X$ song chỉnh hình với $\mathbb{P}^1$.
:::

::: proof
*Từ 1 suy ra 2.* Cho $p \neq q$ và $D = p - q$. Bậc $0$ lớn hơn $2g - 2 = -2$, nên $l(p - q) = 1$. Một phần tử khác không $f \in L(p - q)$ thỏa mãn $\operatorname{div} f + p - q \geq 0$. Ước hữu hiệu này có bậc $0$, nên nó bằng $0$, và $p - q = \operatorname{div}(1/f)$. *Từ 2 suy ra 3.* Một hàm có ước $q - p$ chỉ có một cực điểm tại $p$, cấp $1$. *Từ 3 suy ra 4.* Đây là @cor:brc-simple-pole. *Từ 4 suy ra 1.* Một ánh xạ song chỉnh hình là một phép đồng phôi, và $\mathbb{P}^1$ là một mặt cầu.
:::

Vậy, sai khác các ánh xạ song chỉnh hình, mặt cầu chỉ có một cấu trúc phức. Đây là một lời hứa của Chương 1, và Mục 4.7 đã tìm ra điều này từ bất đẳng thức.

## Giống 1

Trên một mặt giống $1$, phần 1 của @prop:rroc-large-degree nói rằng $l(D) = \deg D$ khi $\deg D \geq 1$, giống như trên một xuyến. Chừng đó đủ để tìm một phương trình bậc ba, không cần lưới và không cần hàm $\wp$.

::: proposition prop:rroc-genus-one-cubic (Giống 1 và các đường bậc ba phẳng) {lean="none: chứng minh dùng định lý Riemann-Roch và ánh xạ của một hệ tuyến tính vào không gian xạ ảnh, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $1$ và $p \in X$. Có $x \in L(2p)$ và $y \in L(3p)$ với cực điểm cấp $2$ và $3$ tại $p$, cùng các số $A, B \in \mathbb{C}$ sao cho
$$ y^2 = x^3 + A x + B , $$ {#eq:rroc-cubic}
trong đó đa thức ở vế phải có các nghiệm phân biệt. Các hàm $x, y, 1$ lập thành một cơ sở của $L(3p)$, và $\varphi = (x : y : 1)$ là một phép nhúng $X$ vào $\mathbb{P}^2$. Ảnh của nó là đường cong phẳng xạ ảnh trơn $C$ với phương trình $Y^2 Z = X^3 + A X Z^2 + B Z^3$, và $\varphi \colon X \to C$ là song chỉnh hình.
:::

::: proof
*Bước 1. Phương trình.* Ta có $l(np) = n$ với $n \geq 1$. Vậy $L(p) = \mathbb{C}$, có $x \in L(2p)$ với cực điểm cấp đúng bằng $2$, và có $y \in L(3p)$ với cực điểm cấp đúng bằng $3$. Các hàm
$$ 1, \ x, \ y, \ x^2, \ xy, \ x^3, \ y^2 $$ {#eq:rroc-seven}
có cực điểm cấp lần lượt $0, 2, 3, 4, 5, 6, 6$ tại $p$ và không có cực điểm nào khác. Chúng là bảy phần tử của $L(6p)$, một không gian có số chiều $6$, nên có một hệ thức tuyến tính không tầm thường. Năm hàm đầu và một trong hai hàm cuối có các cấp khác nhau, nên chúng độc lập. Do đó $y^2$ và $x^3$ đều xuất hiện trong hệ thức, chẳng hạn với các hệ số $a \neq 0$ và $b \neq 0$. Đặt $x = -ab \, x_1$ và $y = a b^2 \, y_1$. Khi đó $a y^2 + b x^3 = a^3 b^4 (y_1^2 - x_1^3)$. Sau khi chia cho $a^3 b^4$, hệ thức trở thành
$$ y_1^2 + (c x_1 + e) \, y_1 = x_1^3 + (\text{một đa thức bậc nhiều nhất } 2 \text{ theo } x_1) . $$
Hàm $y_2 = y_1 + \frac{1}{2}(c x_1 + e)$ khử số hạng thứ hai ở vế trái, rồi cộng một hằng số vào $x_1$ thì khử được số hạng chứa $x_1^2$. Các hàm mới vẫn có cực điểm cấp $2$ và $3$ như trước. Ta lại gọi chúng là $x$ và $y$, và đây là @eq:rroc-cubic. Các cấp cho thấy $1, x, y$ độc lập, nên chúng lập thành một cơ sở của $L(3p)$.

*Bước 2. Các nghiệm phân biệt.* Giả sử vế phải là $(x - a)^2 (x - b)$, và đặt $w = y/(x - a)$. Khi đó $w^2 = x - b$ chỉ có một cực điểm tại $p$, cấp $2$. Vậy $w$ chỉ có một cực điểm tại $p$, cấp $1$. Điều này mâu thuẫn với $L(p) = \mathbb{C}$.

*Bước 3. Đường cong trơn.* Đặt $F = Y^2 Z - X^3 - A X Z^2 - B Z^3$. Nếu $Z = 0$ trên $C$ thì $X = 0$, và tại $(0 : 1 : 0)$ ta có $F_Z = Y^2 \neq 0$. Tại một điểm với $Z = 1$ và $F_X = F_Y = 0$, ta sẽ có $Y = 0$, và $X$ sẽ là một nghiệm bội của $X^3 + A X + B$. Vậy $C$ trơn. Theo @prop:brc-plane-curve-genus, nó liên thông.

*Bước 4. Ánh xạ là một phép nhúng.* Vì $\deg 3p = 3 = 2g + 1$ nên $|3p|$ không có điểm cơ sở, và $l(3p - q) = 2$, $l(3p - q - r) = 1$ với mọi $q, r \in X$. Cho $q \neq r$. Chọn $f = a_0 x + a_1 y + a_2$ thuộc $L(3p - q)$ nhưng không thuộc $L(3p - q - r)$. Ước $\operatorname{div} f + 3p$ chứa $q$ và không chứa $r$. Theo phần 3 của @thm:divl-linear-system-map, đường thẳng $a_0 X + a_1 Y + a_2 Z = 0$ chứa $\varphi(q)$ và không chứa $\varphi(r)$. Vậy $\varphi$ là đơn ánh. Với $r = q$, chọn $f$ thuộc $L(3p - q)$ nhưng không thuộc $L(3p - 2q)$. Gần $q$, viết $\varphi = (F_0 : F_1 : F_2)$ như trong @thm:divl-linear-system-map. Khi đó $a_0 F_0 + a_1 F_1 + a_2 F_2$ có một không điểm đơn tại $q$. Cho $F_k(q) \neq 0$. Nếu mọi thương $F_j/F_k$ đều có đạo hàm $0$ tại $q$ thì $\sum_j a_j F_j/F_k$ cũng có đạo hàm $0$, trái với tính đơn của không điểm. Vậy $\varphi$ là một phép dìm.

*Bước 5. Ảnh là $C$.* Theo @eq:rroc-cubic và tính liên tục, $\varphi(X) \subseteq C$. Gần mỗi điểm của $C$, thương của hai tọa độ là một bản đồ, nên $\varphi \colon X \to C$ chỉnh hình. Nó không là hằng, nên nó là toàn ánh theo @prop:rsurf-onto. Một ánh xạ chỉnh hình song ánh có ánh xạ ngược chỉnh hình theo @thm:rsurf-local-normal-form.
:::

@fig:rroc-cubic minh họa ánh xạ này. Chương 7 chứng minh nhiều hơn: mọi mặt compact giống $1$ đều là một xuyến $\mathbb{C}/\Lambda$. Với một xuyến, mệnh đề lại cho phương trình của $\wp$ và $\wp'$, sai khác các thừa số hằng.

::: figure fig:rroc-cubic {fig=g6-rroc-cubic width=0.95}
Ánh xạ $\varphi$ của @prop:rroc-genus-one-cubic cho xuyến vuông, với $p = 0$. (a) Hai đường cong đóng trên đó $x$ và $y$ nhận giá trị thực, trong một hình vuông cơ bản. Đường liền đi qua $p$ và vừa là cạnh dưới vừa là cạnh trên. Đường đứt nét nằm ở giữa chiều cao. (b) Ảnh của chúng trong $y^2 = x^3 - x$. Đường liền là nhánh không bị chặn, với $\varphi(p) = (0 : 1 : 0)$ ở vô cùng, còn đường đứt nét là ôvan.
:::

## Các đường cong phẳng

::: proposition prop:rroc-cubic-genus (Các đường bậc ba phẳng không phải mặt cầu) {lean="none: chứng minh dùng mô tả các mặt giống 0, điều này dựa trên định lý Riemann-Roch mà Mathlib không có"}
Mỗi đường bậc ba phẳng xạ ảnh trơn có giống $1$. Cho $C$ là một đường cong phẳng xạ ảnh trơn bậc $d \geq 3$. Khi đó $C$ không song chỉnh hình với $\mathbb{P}^1$, và mỗi ánh xạ chỉnh hình $\mathbb{P}^1 \to C$ đều là hằng.
:::

::: proof
Theo @prop:brc-plane-curve-genus, giống của $C$ là $g = (d - 1)(d - 2)/2$. Với $d = 3$ nó bằng $1$, và với $d \geq 3$ nó ít nhất bằng $1$. Giả sử $f \colon \mathbb{P}^1 \to C$ chỉnh hình và khác hằng, có bậc $n \geq 1$. Công thức Riemann-Hurwitz @eq:brc-riemann-hurwitz nói rằng $-2 = n(2g - 2) + b$ với $b \geq 0$. Vế phải ít nhất bằng $0$, mâu thuẫn. Một ánh xạ song chỉnh hình sẽ là một $f$ như vậy.
:::

::: proposition prop:rroc-plane-differentials (Mọi vi phân trên một đường cong phẳng) {lean="none: chứng minh dùng các vi phân trên một đường cong phẳng trơn và định lý Riemann-Roch, mà Mathlib không có"}
Cho $C$ là một đường cong phẳng xạ ảnh trơn bậc $d \geq 3$, với phương trình afin $f(x, y) = 0$. Mỗi vi phân chỉnh hình trên $C$ có dạng $P \, dx/f_y$ với đúng một đa thức $P(x, y)$ bậc nhiều nhất $d - 3$.
:::

::: proof
Theo @thm:sdf-plane-curve-differentials, các vi phân này lập thành một không gian số chiều $(d - 1)(d - 2)/2$ trong $\Omega(C)$. Theo @prop:brc-plane-curve-genus, số này là giống của $C$, và $\dim \Omega(C) = g$ theo @thm:hodg-dimension.
:::

## Định lý Clifford

Trong khoảng $0 \leq \deg D \leq 2g - 2$, cả hai số hạng $l(D)$ và $l(K - D)$ đều có thể dương. Định lý chỉ cho hiệu của chúng. Một cận cho từng số hạng đến từ tích của các hàm.

::: lemma lem:rroc-products (Tích) {lean="none: chứng minh cần l(D) hữu hạn, điều này dựa trên bậc của một ánh xạ chỉnh hình mà Mathlib không có"}
Cho $A$ và $B$ là các ước trên $X$ với $l(A) > 0$ và $l(B) > 0$. Khi đó $l(A) + l(B) \leq l(A + B) + 1$.
:::

::: proof
Cho $p \in X$. Các phần tử khác không của một không gian các hàm phân hình có số chiều $a$ có đúng $a$ cấp khác nhau tại $p$. Thật vậy, nếu hai phần tử có cùng cấp thì một tổ hợp của chúng có cấp cao hơn hoặc bằng $0$. Vậy các phần tử có cấp ít nhất $m + 1$ có đối chiều nhiều nhất $1$ trong các phần tử có cấp ít nhất $m$. Cho $a_1 < \dots < a_s$ là các cấp tại $p$ trong $L(A)$ và $b_1 < \dots < b_t$ là các cấp trong $L(B)$, với $s = l(A)$ và $t = l(B)$. Tích của các phần tử của $L(A)$ và $L(B)$ nằm trong $L(A + B)$. Các cấp của chúng gồm
$$ a_1 + b_1 < a_1 + b_2 < \dots < a_1 + b_t < a_2 + b_t < \dots < a_s + b_t , $$
tức là $s + t - 1$ số khác nhau. Các hàm có cấp khác nhau thì độc lập, nên $l(A + B) \geq s + t - 1$.
:::

::: proposition prop:rroc-clifford (Định lý Clifford) {lean="none: chứng minh dùng định lý Riemann-Roch, mà Mathlib không có"}
Cho $D$ là một ước trên $X$ với $l(D) > 0$ và $l(K - D) > 0$. Khi đó
$$ 2 (l(D) - 1) \leq \deg D . $$ {#eq:rroc-clifford}
:::

::: proof
Theo @lem:rroc-products cho $D$ và $K - D$, ta có $l(D) + l(K - D) \leq l(K) + 1 = g + 1$. Theo @thm:rroc-riemann-roch, $l(D) - l(K - D) = \deg D + 1 - g$. Cộng hai hệ thức, ta được $2 l(D) \leq \deg D + 2$.
:::

Đây là **định lý Clifford về các ước đặc biệt**. Một ước hữu hiệu $D$ được gọi là *đặc biệt* nếu $l(K - D) > 0$. Cả hai giả thiết đều cần thiết: khi bậc lớn, $l(D)$ gần với $\deg D$ chứ không gần với một nửa của nó. Với $g = 0$, không có $D$ nào thỏa mãn cả hai, vì $l(D) > 0$ đòi $\deg D \geq 0$ còn $l(K - D) > 0$ đòi $\deg D \leq -2$. Với $D = 0$ và với $D = K$ khi $g \geq 1$, hai vế của @eq:rroc-clifford bằng nhau. Đẳng thức cũng xảy ra với $D = 2k \infty$, $0 \leq k \leq g - 1$, trên mặt $y^2 = h(x)$, trong đó $h$ có các nghiệm phân biệt và $\deg h = 2g + 1$. Lý do là $1, x, \dots, x^k$ là một cơ sở của $L(2k \infty)$ (@prop:divl-hyperelliptic-basis). Có một sự kiện mà ta không chứng minh và không dùng: với $D \not\sim 0$ và $D \not\sim K$, đẳng thức chỉ xảy ra trên các mặt siêu eliptic. @fig:rroc-clifford cho các giá trị mà các định lý cho phép.

::: figure fig:rroc-clifford {fig=g6-rroc-clifford width=0.8}
Các cặp $(\deg D, l(D))$ mà các định lý cho phép ở giống $4$. Các chấm đặc thỏa mãn $l(D) \geq 1$, $l(K - D) \geq 1$ và @eq:rroc-clifford, với cận là đường liền phía trên. Các chấm rỗng là các cặp với $l(K - D) = 0$, nằm trên đường đứt nét $l = \deg D + 1 - g$, và các cặp với $l(D) = 0$.
:::

::: check chk:rroc-consequences
1. Cho $p \neq q$ trong $X$. Tìm $l(K + p + q)$ và $l(K + p)$, rồi suy ra rằng có một vi phân với các cực điểm đơn tại $p$ và $q$ và không có cực điểm nào khác.
2. Ở giống $2$, với những bậc $d$ nào thì $l(D)$ như nhau với mọi $D$ bậc $d$, và giá trị đó bằng bao nhiêu?
3. Cho $g \geq 2$ và $l(D) \geq 2$ với $\deg D = 2$. Định lý Clifford nói gì về $l(D)$?
:::

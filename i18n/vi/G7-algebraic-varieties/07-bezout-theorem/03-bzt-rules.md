---
title: "Bảy quy tắc"
source: content/G7-algebraic-varieties/07-bezout-theorem/03-bzt-rules.md
source_hash: "b7ab1bca"
translator: agent
reviewed_by: ""
---


## Các quy tắc

Để tìm một cơ sở gồm các đơn thức ta cần một chút may mắn. Định lý tiếp theo thay may mắn bằng các quy tắc: chúng tính mọi số giao từ các hệ số của hai phương trình.

::: theorem thm:bzt-rules (Các quy tắc cho số giao) {lean="none: thư viện này chỉ có quy tắc 4 và 7, chưa có các quy tắc khác và tính duy nhất"}
Cho $f$, $g$, $h$ là các đa thức khác không trong $k[x, y]$ và $p \in \mathbb{A}^2$.

1. Nếu $f$ và $g$ có một nhân tử chung triệt tiêu tại $p$ thì $i_p(f, g) = \infty$. Nếu không thì $i_p(f, g)$ là một số nguyên $\ge 0$.
2. $i_p(f, g) = 0$ khi và chỉ khi $f(p) \ne 0$ hoặc $g(p) \ne 0$.
3. Nếu $T$ là một phép đổi tọa độ afin của $\mathbb{A}^2$ thì $i_p(f \circ T, g \circ T) = i_{T(p)}(f, g)$.
4. $i_p(f, g) = i_p(g, f)$.
5. $i_{(0, 0)}(x, y) = 1$.
6. $i_p(f, gh) = i_p(f, g) + i_p(f, h)$, trong đó một tổng có $\infty$ là $\infty$.
7. $i_p(f, g + af) = i_p(f, g)$ với mọi $a \in k[x, y]$ có $g + af \ne 0$.

Chỉ có một cách gán một số hoặc $\infty$ cho mọi $p$, $f$, $g$ sao cho bảy quy tắc đúng.
:::

::: proof
Trước hết ta kiểm tra các quy tắc, sau đó ta tính toán với chúng.

*Các quy tắc đúng.* Quy tắc 1 và 2 là @prop:bzt-finite. Quy tắc 3 đúng vì $T$ cho một đẳng cấu của các vành địa phương. Trong quy tắc 4 và 7 các iđêan ở hai vế bằng nhau. Trong quy tắc 5 vành thương là $\mathcal{O}/(x, y) = k$.

*Quy tắc 6.* Viết $\mathcal{O}$ cho vành địa phương tại $p$. Một đa thức bất khả quy chia hết $gh$ khi và chỉ khi nó chia hết $g$ hoặc $h$. Vậy theo quy tắc 1 vế trái vô hạn khi và chỉ khi vế phải vô hạn. Bây giờ cho $f$ và $gh$ không có nhân tử chung nào triệt tiêu tại $p$. Ta chứng tỏ rằng dãy
$$ 0 \longrightarrow \mathcal{O}/(f, h) \xrightarrow{\ g\ } \mathcal{O}/(f, gh) \longrightarrow \mathcal{O}/(f, g) \longrightarrow 0 $$ {#eq:bzt-additive}
là khớp. Khi đó các số chiều cộng lại với nhau. Ánh xạ thứ hai là toàn ánh, và hạt nhân của nó được sinh bởi lớp của $g$, tức là ảnh của ánh xạ thứ nhất. Ta phải chứng tỏ rằng ánh xạ thứ nhất là đơn ánh. Cho $gu = af + bgh$ với $u, a, b \in \mathcal{O}$. Sau khi nhân với một mẫu chung, vốn khả nghịch trong $\mathcal{O}$, chúng là các đa thức. Cho $c$ là một ước chung lớn nhất của $f$ và $g$, và $f = cf_1$, $g = cg_1$. Khi đó $g_1(u - bh) = af_1$, vậy $f_1$ chia hết $u - bh$. Do đó $u \in (f_1, h)\mathcal{O}$. Ở đây $c(p) \ne 0$, vậy $c$ khả nghịch và $(f_1, h)\mathcal{O} = (f, h)\mathcal{O}$.

*Các quy tắc cho số giao.* Ta chứng tỏ rằng các quy tắc xác định $i_p(f, g)$ mà không cần định nghĩa. Nếu $f$ và $g$ có một nhân tử chung đi qua $p$ thì đây là quy tắc 1. Nếu không thì số $n = i_p(f, g)$ hữu hạn, và ta dùng quy nạp theo $n$. Theo quy tắc 3 cho $p$ là gốc tọa độ. Nếu $n = 0$ thì quy tắc 2 quyết định. Cho $n \ge 1$. Khi đó $f$ và $g$ triệt tiêu tại gốc tọa độ.

*Bước 1.* Giả sử $f(x, 0)$ và $g(x, 0)$ đều khác không, với bậc $r$ và $s$. Theo quy tắc 4 cho $r \le s$. Trừ khỏi $g$ một bội $cx^{s - r}f$ với $c \in k$, sao cho các hạng tử cao nhất của $f(x, 0)$ và $g(x, 0)$ triệt tiêu nhau. Đa thức mới khác $0$, vì $f$ không chia hết $g$. Theo quy tắc 7 số giao vẫn như cũ. Tổng của các bậc giảm, hoặc hạn chế mới lên $y = 0$ bằng $0$. Vậy sau hữu hạn bước một hạn chế bằng $0$.

*Bước 2.* Theo quy tắc 4 cho $f(x, 0) = 0$, vậy $f = yf_1$. Khi đó $g(x, 0) \ne 0$, vì $y$ không phải là nhân tử chung. Theo quy tắc 4 và 6
$$ i_p(f, g) = i_p(y, g) + i_p(f_1, g) . $$
Cho $g(x, 0) = x^mq(x)$ với $q(0) \ne 0$. Ở đây $m \ge 1$, vì $g$ triệt tiêu tại gốc tọa độ. Hiệu $g - g(x, 0)$ là một bội của $y$. Vậy theo quy tắc 7, 6, 4, 5 và 2
$$ i_p(y, g) = i_p(y, x^mq) = m\,i_p(y, x) + i_p(y, q) = m . $$
Số $i_p(f_1, g) = n - m$ nhỏ hơn $n$, và theo quy nạp các quy tắc xác định nó.
:::

Chứng minh này là một thuật toán, và @sec:bzt-computing biến nó thành một chương trình. Trong @ex:bzt-cusp-node quy tắc 7 cho $i_0(f, x^2)$ và quy tắc 6 cho $2\,i_0(y^2 - x^3, x) = 2\,i_0(y^2, x) = 4$. Với hình bậc thang ở bên phải của @fig:bzt-stairs ta được
$$ i_0(y^2 - x^3, x^2y) = 4 + i_0(x^3, y) = 4 + 3 = 7 . $$

## Điểm trơn và bội

Tại một điểm trơn của $F$ số giao là một cấp mà ta đã biết.

::: proposition prop:bzt-order (Số giao tại một điểm trơn) {lean="none: Mathlib has no local ring of a plane curve at a smooth point as a discrete valuation ring, so the comparison of i_p(F, G) with the order of G has no statement there"}
Cho $F$ và $G$ là các dạng khác không, cho $p$ là một điểm trơn của đường cong $F$, và cho $F_1$ là thành phần của $F$ đi qua $p$.

1. Nếu $F_1$ không chia hết $G$ thì $i_p(F, G) = \operatorname{ord}_p(G)$, cấp của dạng $G$ tại $p$ trên $V(F_1)$.
2. Nếu $F_1$ chia hết $G$ thì $i_p(F, G) = \infty$.
:::

Đường cong $F$ có thể có các thành phần khác, kể cả thành phần bội, không chứa $p$. Nếu $F$ không có nhân tử bội thì cấp trong phần 1 là cấp tại $p$ trên $V(F)$ của @def:pcrv-order.

::: proof
Phần 2 nằm trong @prop:bzt-finite. Với phần 1 ta chuyển sang một phần afin và cho $f_1$ và $g$ là các phương trình của $F_1$ và $G$. Các nhân tử bất khả quy khác của $F$ không triệt tiêu tại $p$, và $F_1$ không phải là nhân tử bội (@prop:pcrv-simple). Vậy $(F, G)_p = (f_1, g)\mathcal{O}_p$. Vành $V = \mathcal{O}_p/(f_1)$ là vành địa phương của $V(F_1)$ tại $p$ (@prop:pcrv-local-ring), và nó là một vành định giá rời rạc (@thm:pcrv-dvr). Cho $t$ là một phần tử đơn trị hóa và $n = \operatorname{ord}_p(G)$. Khi đó $g = ut^n$ với một phần tử khả nghịch $u$. Vậy $\mathcal{O}_p/(f_1, g) = V/(t^n)$. Vành này có số chiều $n$, vì mỗi $t^iV/t^{i + 1}V$ đẳng cấu với trường thặng dư $k$.
:::

Nếu $p$ kỳ dị trên cả hai đường cong thì các bội cho một cận dưới.

::: proposition prop:bzt-multiplicities (Bội và số giao) {lean="none: Mathlib has no multiplicities of plane curves together with intersection numbers in the local ring, so this inequality and its case of equality have no statement there"}
Cho $F$ và $G$ là các dạng khác không và $p \in \mathbb{P}^2$. Khi đó
$$ i_p(F, G) \ge m_p(F)\,m_p(G) . $$
Đẳng thức xảy ra khi và chỉ khi $F$ và $G$ không có tiếp tuyến chung tại $p$.
:::

Ta cho phép các nhân tử bội, và cả hai vế bằng $0$ nếu $p$ không nằm trên cả hai đường cong. @exr:bzt-multiplicities dẫn bạn qua chứng minh. Nó so sánh $\mathcal{O}_p/(F, G)_p$ với các đa thức có bậc nhỏ hơn $m_p(F) + m_p(G)$. Nói riêng, $i_p(F, G) = 1$ nghĩa là $p$ trơn trên cả hai đường cong, với hai tiếp tuyến khác nhau ở đó.

::: example ex:bzt-fourteen (Một điểm bội ba và một điểm bội bốn)
Cho $\operatorname{char} k \ne 2, 5$, và tại gốc tọa độ lấy
$$ f = (x^2 + y^2)^2 + 3x^2y - y^3 , \qquad g = (x^2 + y^2)^3 - 4x^2y^2 . $$
Các bội là $3$ và $4$, và $y = 0$ là một tiếp tuyến của cả hai. Vậy số giao lớn hơn $12$. Quy tắc 7 cho $g - (x^2 + y^2)f = yh$ với
$$ h = y^4 - 2x^2y^2 - 3x^4 - 4x^2y , \qquad h + 3f = yq , \quad q = 5x^2 - 3y^2 + 4x^2y + 4y^3 . $$
Vì $f(x, 0) = x^4$, ta có $i_0(f, y) = 4$. Vậy
$$ i_0(f, g) = i_0(f, y) + i_0(f, y) + i_0(f, q) = 4 + 4 + i_0(f, q) . $$
Các phần thấp nhất của $f$ và $q$ là $y(3x^2 - y^2)$ và $5x^2 - 3y^2$. Chúng không có không điểm chung trong $\mathbb{P}^1$: với $y = 0$ phần thứ hai là $5x^2$, và với $y^2 = 3x^2$ nó là $-4x^2$. Vậy $i_0(f, q) = 3 \cdot 2 = 6$, và $i_0(f, g) = 14$. Fulton tính ví dụ này trong Chương 3 của cuốn sách của ông [@fulton1969].
:::

::: check chk:bzt-rules
1. Tính $i_0(y^2 - x^3, y - x)$ bằng các quy tắc, và so sánh với @prop:bzt-multiplicities.
2. Dùng các quy tắc để chứng tỏ rằng $i_0(f, g) = 1$ với $f = x + y^2$ và $g = y + x^3$.
3. Cho $p$ là một điểm trơn của $F$ và của $G$. Khi nào thì $i_p(F, G) \ge 2$?
4. Iđêan $(x^2, xy, y^2)$ cho một vành thương có số chiều $3$ tại gốc tọa độ. Vì sao đây không phải là số giao của hai đường cong $f$ và $g$ với $m_0(f) = m_0(g) = 2$?
:::

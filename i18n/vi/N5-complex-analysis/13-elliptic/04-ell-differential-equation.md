---
title: Phương trình vi phân
source: content/N5-complex-analysis/13-elliptic/04-ell-differential-equation.md
source_hash: "be802a39"
translator: agent
reviewed_by: ""
---

Các hàm $\wp$ và $\wp'$ không độc lập với nhau. Bình phương của $\wp'$ là một đa thức bậc ba theo $\wp$, và mọi hàm eliptic là một biểu thức hữu tỉ theo hai hàm này. Chúng biến giải tích của các hàm eliptic thành đại số của một phương trình bậc ba duy nhất.

## Phương trình

Ta viết $g_2 = 60 G_4$ và $g_3 = 140 G_6$, với các chuỗi Eisenstein của @def:ell-eisenstein. Hai số này là các *bất biến* của dàn, và ta viết $g_2(\Lambda)$ và $g_3(\Lambda)$ khi cần nhấn mạnh dàn.

::: theorem thm:ell-differential-equation (Phương trình vi phân của ℘)
Với mọi $z \notin \Lambda$,
$$ \wp'(z)^2 = 4 \wp(z)^3 - g_2 \wp(z) - g_3 . $$ {#eq:ell-differential-equation}
:::

::: proof
Theo @eq:ell-wp-laurent, gần $0$,
$$ \wp(z) = z^{-2} + 3 G_4 z^2 + 5 G_6 z^4 + O(z^6) , \qquad \wp'(z) = -2 z^{-3} + 6 G_4 z + 20 G_6 z^3 + O(z^5) . $$
Ta bình phương và lập phương các chuỗi này và giữ các số hạng tới $z^0$:
$$ \wp'(z)^2 = 4 z^{-6} - 24 G_4 z^{-2} - 80 G_6 + O(z^2) , \qquad \wp(z)^3 = z^{-6} + 9 G_4 z^{-2} + 15 G_6 + O(z^2) . $$
Vậy
$$ \wp'(z)^2 - 4 \wp(z)^3 = -60 G_4 z^{-2} - 140 G_6 + O(z^2) = -g_2 \wp(z) - g_3 + O(z^2) , $$
vì $g_2 \wp(z) = 60 G_4 z^{-2} + O(z^2)$. Hàm $F = \wp'^2 - 4\wp^3 + g_2 \wp + g_3$ là hàm eliptic, và các cực điểm có thể có của nó chỉ là các điểm dàn. Tại $0$ nó là $O(z^2)$, nên kỳ dị khử được và $F(0) = 0$. Theo tính tuần hoàn, điều tương tự đúng tại mọi điểm dàn. Theo @thm:ell-liouville-constant, $F$ là hằng, và hằng số đó là $F(0) = 0$.
:::

::: lean thm:ell-differential-equation
:::

Cùng phương pháp này cho thêm nhiều hệ thức. Lấy đạo hàm @eq:ell-differential-equation và chia cho $2\wp'$, không phải hàm không:
$$ \wp'' = 6 \wp^2 - \frac{g_2}{2} . $$ {#eq:ell-wp-second}
So sánh các hệ số trong @eq:ell-wp-second cho mọi $G_{2k}$ với $k \ge 4$ dưới dạng các đa thức theo $G_4$ và $G_6$. @exr:ell-g8 tìm ra $G_8 = \frac37 G_4^2$.

Phương trình này là một phép kiểm tra cho tính toán số. @alg:ell-wp tính $\wp$, $\wp'$, $g_2$ và $g_3$ bằng các tổng cắt cụt, và @exr:ell-wp-compute dùng chúng để kiểm tra @eq:ell-differential-equation.

## Ba nghiệm

::: proposition prop:ell-distinct-roots (Các nửa chu kỳ) {lean="none: thư viện này chỉ có việc đạo hàm bằng không tại các nửa chu kỳ, chưa có việc ba giá trị là phân biệt"}
Cho $e_1 = \wp(\frac{\omega_1}{2})$, $e_2 = \wp(\frac{\omega_1 + \omega_2}{2})$ và $e_3 = \wp(\frac{\omega_2}{2})$. Khi đó $\wp'$ có các không điểm đơn tại ba nửa chu kỳ và không có không điểm nào khác trong một hình bình hành cơ bản. Các số $e_1, e_2, e_3$ phân biệt, và
$$ 4x^3 - g_2 x - g_3 = 4 (x - e_1)(x - e_2)(x - e_3) . $$ {#eq:ell-roots}
Vậy $e_1 + e_2 + e_3 = 0$, và biệt thức $\Delta = g_2^3 - 27 g_3^2$ khác $0$.
:::

::: proof
Cho $u$ là một nửa chu kỳ, tức là $2u \in \Lambda$ và $u \notin \Lambda$. Khi đó $-u \equiv u$, và vì $\wp'$ lẻ và là hàm eliptic, $\wp'(u) = \wp'(-u) = -\wp'(u)$. Vậy $\wp'(u) = 0$. Ba nửa chu kỳ không đồng dư với nhau. Theo @thm:ell-zeros-poles, $\wp'$ có đúng ba không điểm trong một hình bình hành cơ bản, vì cấp của nó là $3$. Vậy đây là mọi không điểm của nó, và mỗi không điểm là đơn.

Hàm $\wp - e_1$ triệt tiêu tại $\frac{\omega_1}{2}$, và đạo hàm $\wp'$ của nó cũng vậy. Vậy $\frac{\omega_1}{2}$ là một không điểm cấp ít nhất $2$. Cấp của $\wp - e_1$ là $2$, nên theo @thm:ell-zeros-poles nó không có không điểm nào khác trong một hình bình hành cơ bản. Nói riêng $\wp(\frac{\omega_1 + \omega_2}{2}) \ne e_1$ và $\wp(\frac{\omega_2}{2}) \ne e_1$. Cùng lập luận cho $e_2$ chứng tỏ $e_2 \ne e_3$.

Theo @eq:ell-differential-equation, mỗi $e_j$ là một nghiệm của $4x^3 - g_2 x - g_3$, vì $\wp'$ triệt tiêu tại các nửa chu kỳ. Một đa thức bậc ba có ba nghiệm phân biệt $e_1, e_2, e_3$ và hệ số cao nhất $4$ chính là @eq:ell-roots. Hệ số của $x^2$ bằng $0$, nên $e_1 + e_2 + e_3 = 0$. Sai khác một thừa số dương, biệt thức của đa thức bậc ba là $\Delta$, và nó khác $0$ vì các nghiệm phân biệt.
:::

Với một dàn có $\bar\Lambda = \Lambda$, chẳng hạn một dàn chữ nhật $\mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$ với $\omega_1 > 0$ và $\omega_2 \in i \mathbb{R}$, các bất biến $g_2$ và $g_3$ là số thực. Trong @fig:ell-wp-real, ba nghiệm là $e_1 > e_2 > e_3$, với $e_1$ là giá trị nhỏ nhất của $\wp$ trên trục thực.

## Mọi hàm eliptic đều đến từ ℘

::: theorem thm:ell-rational-in-wp (Các hàm eliptic là hữu tỉ theo ℘ và ℘′) {lean="none: needs the zeros and poles of the Weierstrass function with their orders; the proof is long"}
Mọi hàm eliptic $f$ đối với $\Lambda$ viết được thành
$$ f = R_1(\wp) + \wp' \, R_2(\wp) $$ {#eq:ell-rational-in-wp}
với các hàm hữu tỉ $R_1$ và $R_2$. Nếu $f$ chẵn, thì $f = R_1(\wp)$.
:::

::: proof
Viết $f(z) = \frac{f(z) + f(-z)}{2} + \frac{f(z) - f(-z)}{2}$. Phần thứ nhất chẵn. Phần thứ hai lẻ, và thương của nó với hàm lẻ $\wp'$ là chẵn. Vậy chỉ cần chứng minh rằng một hàm eliptic chẵn $f \ne 0$ là một hàm hữu tỉ của $\wp$.

Xét các không điểm và cực điểm của $f$ không phải là điểm dàn. Viết $\operatorname{ord}_a f$ cho cấp của một không điểm tại $a$, hoặc số đối của cấp của một cực điểm. Vì $f$ chẵn, $\operatorname{ord}_{-a} f = \operatorname{ord}_a f$. Nếu $a$ là một nửa chu kỳ, thì $f(a + u) = f(-a - u) = f(a - u)$, nên $u \mapsto f(a + u)$ chẵn, và $\operatorname{ord}_a f$ chẵn.

Giờ ta gom các thừa số. Lấy một điểm $a$ từ mỗi cặp $\{ a, -a \}$ các không điểm hay cực điểm không đồng dư trong một hình bình hành cơ bản mà không phải nửa chu kỳ. Gán cho nó thừa số $(\wp - \wp(a))^{\operatorname{ord}_a f}$. Với mỗi nửa chu kỳ $u$ có $\operatorname{ord}_u f \ne 0$, lấy thừa số $(\wp - \wp(u))^{\operatorname{ord}_u f / 2}$. Cho $g$ là tích của tất cả các thừa số này. Với $a$ không phải nửa chu kỳ, $\wp - \wp(a)$ có các không điểm đơn tại $a$ và $-a$, hai điểm không đồng dư. Với một nửa chu kỳ $u$, nó có một không điểm kép tại $u$. Trong cả hai trường hợp, các cực điểm duy nhất của nó là các điểm dàn.

Vậy $f/g$ là hàm eliptic, và các không điểm và cực điểm của nó chỉ có thể là các điểm dàn. Nếu nó không là hằng, nó sẽ có một cực điểm tại $0$ và, theo @thm:ell-zeros-poles, cũng có một không điểm trong hình bình hành cơ bản. Không điểm đó cũng phải nằm tại $0$, điều này không thể. Vậy $f/g$ là một hằng số $c$, và $f = c \, g$ là một hàm hữu tỉ của $\wp$.
:::

Chứng minh này có tính kiến thiết: nó chỉ cần các không điểm và các cực điểm của $f$. Chẳng hạn, $\wp(2z)$ chẵn và là hàm eliptic, nên nó là một hàm hữu tỉ của $\wp(z)$; @exr:ell-duplication tìm ra hàm đó. Hàm lẻ $\wp'(z)^{-1}$ bằng $\wp' \cdot \frac{1}{\wp'^2} = \wp' \cdot \frac{1}{4\wp^3 - g_2\wp - g_3}$, một dạng @eq:ell-rational-in-wp với $R_1 = 0$.

::: check chk:ell-differential-equation
Với dàn vuông $\mathbb{Z} + \mathbb{Z} i$, ta đã tìm được $e_2 = 0$ và $e_3 = -e_1$. (a) Biểu diễn $g_2$ và $g_3$ theo $e_1$. (b) Với $e_1 \approx 6.8752$ từ @fig:ell-wp-real, tính $g_2$. (c) $\wp''$ tại nửa chu kỳ $\frac12$ bằng bao nhiêu?
:::

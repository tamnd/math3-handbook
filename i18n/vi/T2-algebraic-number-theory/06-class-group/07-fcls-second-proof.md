---
title: "Một chứng minh không dùng thể tích"
source: content/T2-algebraic-number-theory/06-class-group/07-fcls-second-proof.md
source_hash: "87e7edc9"
translator: agent
reviewed_by: ""
---


Chứng minh thứ nhất dùng hình học của các số của Chương 5. Adolf Hurwitz tìm ra một chứng minh khác năm 1895 [@hurwitz1895a]. Nó dựa trên một dạng yếu của phép chia có dư. Ta chứng minh bổ đề này bằng nguyên lý chuồng bồ câu.

## Gần như một phép chia

Trong một vành có phép chia có dư, với $a$ và $b \neq 0$ ta tìm được một $w$ sao cho $a - wb$ nhỏ hơn $b$. Trong hầu hết các vành $\mathcal{O}_K$, điều này không đúng, vì các số $a/b$ có thể ở xa mọi số nguyên. Nhưng một trong những bội đầu tiên của $a/b$ luôn ở gần một số nguyên.

::: lemma lem:fcls-hurwitz (Bổ đề chia của Hurwitz)
Cho $K$ là một trường số. Có một số nguyên dương $T$ sao cho với mọi $a, b \in \mathcal{O}_K$ có $b \neq 0$, có một số nguyên $t$ với $1 \leq t \leq T$ và một $w \in \mathcal{O}_K$ với
$$ \lvert\operatorname{N}(ta - wb)\rvert < \lvert\operatorname{N}(b)\rvert . $$
:::

::: lean lem:fcls-hurwitz
:::

Đây là **bổ đề chia của Hurwitz**. Với $T = 1$, nó là một phép chia có dư theo chuẩn. Ý tưởng như sau. Cho $\gamma = a/b$, và viết các bội $0, \gamma, 2\gamma, \dots$ theo các tọa độ của một cơ sở nguyên $\omega_1, \dots, \omega_n$. Các phần lẻ của chúng là các điểm của khối lập phương đơn vị. Ta cắt khối lập phương thành $m^n$ khối nhỏ bằng nhau. Trong $m^n + 1$ bội, có hai bội nằm trong cùng một khối nhỏ, và hiệu của hai bội này là một bội $t\gamma$ với $1 \leq t \leq m^n$ ở gần một số nguyên $w$. @exr:fcls-hurwitz thực hiện điều này và cho giá trị
$$ T = m^n \quad \text{với} \quad m \geq C = \max_{\sigma}\sum_{i=1}^n \lvert\sigma(\omega_i)\rvert , $$ {#eq:fcls-hurwitz-constant}
trong đó $\sigma$ chạy qua các phép nhúng của $K$ vào $\mathbb{C}$.

Với một trường bậc hai ảo, bổ đề có một hình ảnh. Chia cho $b$ và đặt $z = a/b$. Chuẩn là bình phương của giá trị tuyệt đối, nên bổ đề đòi hỏi $\lvert tz - w \rvert < 1$, tức là
$$ \Bigl\lvert z - \frac wt \Bigr\rvert < \frac1t . $$
Vậy các đĩa mở bán kính $1/t$ quanh các điểm $w/t$ với $w \in \mathcal{O}_K$ và $t \leq T$ phải phủ mọi điểm của $K$. Chỉ cần chúng phủ mặt phẳng là đủ. @fig:fcls-hurwitz cho thấy điều này với $\mathbb{Q}(\sqrt{-5})$.

::: figure fig:fcls-hurwitz {fig=t2-fcls-hurwitz width=0.85}
Các số nguyên của $\mathbb{Q}(\sqrt{-5})$ trong mặt phẳng phức. Ở bên trái, các đĩa bán kính $1$ quanh các số nguyên để lại các khe hở, nên không có phép chia có dư. Ở bên phải, các đĩa bán kính $\frac12$ quanh các nửa của các số nguyên lấp đầy các khe hở, nên $T = 2$ là đủ.
:::

## Từ bổ đề tới tính hữu hạn

::: proposition prop:fcls-divisors (Các lớp của các ước của một iđêan)
Cho $T$ là một số như trong @lem:fcls-hurwitz. Khi đó mỗi lớp của $\operatorname{Cl}(K)$ chứa một iđêan của $\mathcal{O}_K$ chia hết iđêan $(T!)$. Vậy $\operatorname{Cl}(K)$ hữu hạn.
:::

::: proof
Cho $\mathfrak{a}$ là một iđêan khác không của $\mathcal{O}_K$ trong lớp đã cho. Các số $\lvert\operatorname{N}(\beta)\rvert$ với $0 \neq \beta \in \mathfrak{a}$ là các số nguyên dương. Chọn $b \in \mathfrak{a}$ sao cho số này nhỏ nhất.

Cho $a \in \mathfrak{a}$. Bổ đề cho $t \leq T$ và $w \in \mathcal{O}_K$ với $\lvert\operatorname{N}(ta - wb)\rvert < \lvert\operatorname{N}(b)\rvert$. Số $ta - wb$ nằm trong $\mathfrak{a}$, vì $a$ và $b$ nằm trong đó. Theo cách chọn $b$, nó bằng $0$. Vậy $ta = wb$ nằm trong $(b)$. Số $t$ phụ thuộc vào $a$, nhưng nó chia hết $T!$ trong mọi trường hợp. Vậy $T!\,a \in (b)$ với mọi $a \in \mathfrak{a}$, tức là
$$ T!\,\mathfrak{a} \subseteq (b) . $$
Giờ đặt $\mathfrak{c} = T!\,b^{-1}\mathfrak{a}$. Theo bao hàm thức, $\mathfrak{c} \subseteq \mathcal{O}_K$, và $\mathfrak{c}$ là một iđêan của $\mathcal{O}_K$. Nó là $\mathfrak{a}$ nhân với một phần tử của $K^\times$, nên nó nằm trong lớp của $\mathfrak{a}$. Vì $b \in \mathfrak{a}$, ta có $T! \in \mathfrak{c}$. Vậy $(T!) \subseteq \mathfrak{c}$, và $\mathfrak{c}$ chia hết $(T!)$ (@prop:idfn-divides).

Theo tính phân tích duy nhất của các iđêan, $(T!)$ chỉ có hữu hạn ước. Vậy chỉ có hữu hạn lớp.
:::

::: lean prop:fcls-divisors
:::

Chứng minh không dùng thể tích và không dùng biệt thức. Nó chỉ cần một cơ sở hữu hạn của $\mathcal{O}_K$, chuẩn với các giá trị nguyên của nó, và tính phân tích duy nhất của các iđêan. Cùng lập luận đó cũng dùng được cho các vành tọa độ của các đường cong afin trơn trên các trường hữu hạn.

## So sánh hai chứng minh

::: example ex:fcls-two-bounds (Cả hai chứng minh với $\mathbb{Q}(\sqrt{-5})$)
Với cơ sở $1, \sqrt{-5}$, ta có $C = 1 + \sqrt5 = 3.236\ldots$, nên $m = 4$ và $T = 4^2 = 16$ trong @eq:fcls-hurwitz-constant. Mệnh đề nói rằng mỗi lớp chứa một ước của $(16!)$, và $16! = 20922789888000$. Iđêan này có nhiều ước, với chuẩn lên tới $(16!)^2$. Chứng minh thứ nhất chỉ cần các iđêan có chuẩn nhiều nhất là $M_K = 2.847\ldots$, và có hai iđêan như vậy.

Nhưng @fig:fcls-hurwitz cho thấy $T = 2$ là đủ ở đây. Khi đó mỗi lớp chứa một ước của $(2) = \mathfrak{p}_2^2$. Các ước là $\mathcal{O}_K$, $\mathfrak{p}_2$ và $(2)$, và ta được $h_K \leq 2$ ngay lập tức.
:::

Để thấy rằng các đĩa phủ mặt phẳng, chỉ cần xét một ô. Do đối xứng và tịnh tiến, cho $z = x + yi$ với $0 \leq x \leq \frac12$ và $0 \leq y \leq \frac12\sqrt5$. Nếu $x^2 + y^2 < 1$, thì $z$ nằm trong đĩa quanh $0$. Nếu không thì $y \geq \sqrt{1 - x^2} \geq \frac12\sqrt3$. Vậy $z$ có khoảng cách thẳng đứng nhiều nhất là $\frac12\sqrt5 - \frac12\sqrt3 < 0.26$ đến đường thẳng $y = \frac12\sqrt5$. Các điểm $\frac12\sqrt{-5}$ và $\frac12(1 + \sqrt{-5})$ nằm trên đường thẳng này, và một trong hai điểm có khoảng cách nằm ngang nhiều nhất là $\frac14$ đến $z$. Vậy $z$ cách điểm đó một khoảng nhỏ hơn $\frac12$.

Nói chung, chứng minh thứ nhất cho cận tốt hơn, và nó là chứng minh dùng để tính toán. Chứng minh thứ hai cần ít lý thuyết hơn, và nó là chứng minh mà Mathlib dùng: thư viện này của Lean suy ra tính hữu hạn từ một bổ đề loại này (xem phần ghi chú).

::: check chk:fcls-second-proof
1. Tính $C$, $m$ và $T$ từ @eq:fcls-hurwitz-constant với $\mathbb{Q}(i)$ và cơ sở $1, i$. Giá trị $T$ nào là tốt nhất có thể?
2. Vì sao chứng minh dùng $T!$ chứ không dùng $T$?
3. Chứng minh của @prop:fcls-divisors dùng việc $\mathfrak{a}$ là một iđêan, chứ không chỉ là một nhóm cộng, ở đâu?
:::

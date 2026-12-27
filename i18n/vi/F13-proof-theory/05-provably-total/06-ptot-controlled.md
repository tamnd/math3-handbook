---
title: "Đường đi có giới hạn tốc độ"
source: content/F13-proof-theory/05-provably-total/06-ptot-controlled.md
source_hash: "2c6df90f"
translator: agent
reviewed_by: ""
---

Bây giờ ta chuyển sang nửa còn lại của câu hỏi. Những hàm nào mà $\mathsf{PA}$ *không* chứng minh được là toàn phần? Trong Chương 4, một chứng minh trong $\mathsf{PA}$ đã trở thành một đường đi xuống dọc theo các số thứ tự dưới $\varepsilon_0$. Nếu chặn được độ dài của một đường đi như vậy, ta chặn được những gì mà chứng minh có thể làm. Mục này chỉ nói về các đường đi.

## Không có cận nếu không có điều kiện

Một dãy mã giảm ngặt bắt đầu bằng $\omega$ có thể dài bao nhiêu? Bước đầu tiên có thể đi đến một số $m$ bất kỳ, và khi đó $m, m - 1, \dots, 0$ có $m + 1$ phần tử. Vậy mọi độ dài đều có thể xảy ra, và không có cận nào. Lý do là bước nhảy đầu tiên, vì nó đi đến một mã có kích thước tùy ý.

Một cái máy làm việc với các mã không nhảy như vậy. Trong một đơn vị thời gian, nó có thể viết thêm một ký hiệu, hoặc có thể nhân đôi cái nó đang có. Kích thước của mã sau $i$ bước không vượt quá một hàm tính được nào đó của $i$ và của kích thước lúc bắt đầu. Ta đo kích thước của một mã bằng chuẩn $N$ của nó, tức là số ký hiệu $\omega$ (@def:onot-norm). Chỉ có hữu hạn mã có chuẩn nhiều nhất bằng $m$. Chính điều này làm nên toàn bộ sự khác biệt.

::: definition def:ptot-controlled (Dãy có kiểm soát) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}
Cho $g \colon \mathbb{N} \to \mathbb{N}$, cho $n$ là một số và $\alpha$ là một mã. Một **dãy giảm có kiểm soát** từ $\alpha$, đối với $g$ và $n$, là một dãy hữu hạn các mã
$$ \alpha > \alpha_1 > \alpha_2 > \dots > \alpha_l \qquad \text{với} \qquad N(\alpha_i) \le g^{(i)}(n) \; \text{ khi } i = 1, \dots, l . $$ {#eq:ptot-controlled}
*Độ dài* của nó là $l$. Mã bắt đầu $\alpha$ không được đếm, và không có điều kiện nào về $N(\alpha)$.
:::

Vậy $\alpha_1$ có chuẩn nhiều nhất bằng $g(n)$, còn $\alpha_2$ có chuẩn nhiều nhất bằng $g(g(n))$, và cứ thế tiếp tục. Số $n$ là hạn mức lúc bắt đầu, và $g$ cho biết hạn mức được phép tăng nhanh đến mức nào.

::: example ex:ptot-controlled (Một hạn mức tăng từng đơn vị)
Đặt $g(x) = x + 1$. Khi đó điều kiện là $N(\alpha_i) \le n + i$. Ta bắt đầu với $\omega \cdot 2$ và $n = 2$, rồi tìm một dãy dài. Phần tử đầu tiên được phép có chuẩn 3. Mã $\omega + 2$ có chuẩn 4 và chưa được phép, và mã lớn nhất dưới $\omega \cdot 2$ được phép là $\omega + 1$. Sau đó ta có thể đi đến $\omega$. Từ $\omega$, ta phải nhảy đến một số, và lúc này hạn mức là 5. Vậy ta đi đến 5, rồi đi xuống từng đơn vị:
$$ \omega \cdot 2 \; > \; \omega + 1 > \omega > 5 > 4 > 3 > 2 > 1 > 0 . $$
Độ dài là 8. @fig:ptot-controlled so sánh các chuẩn với hạn mức.
:::

::: figure fig:ptot-controlled {fig=f13-ptot-controlled width=0.9}
Dãy dài nhất từ $\omega \cdot 2$ đối với $g(x) = x + 1$ và $n = 2$. Đường biểu diễn hạn mức tăng một đơn vị tại mỗi bước. Các cột là chuẩn của tám phần tử. Chúng chạm đường này tại bước đầu tiên và tại bước nhảy từ $\omega$ đến 5, và không chạm ở chỗ nào khác.
:::

Đây có phải là dãy dài nhất không? Trong mỗi bước, ta đã lấy mã lớn nhất mà hạn mức cho phép, và đây luôn là cách chọn tốt nhất. Để thấy điều này, hãy chú ý rằng một dãy có kiểm soát từ một mã $\beta$ cũng là một dãy có kiểm soát từ mỗi mã lớn hơn, đối với cùng $g$ và $n$. Vậy từ một mã lớn hơn, ta có các dãy ít nhất cũng dài như thế. Sau bước đầu tiên đến $\alpha_1$, phần còn lại là một dãy có kiểm soát từ $\alpha_1$ đối với $g$ và $g(n)$. Do đó, trong hữu hạn mã có thể chọn làm $\alpha_1$, mã lớn nhất là tốt nhất. Với $g(x) = x + 1$, điều này cho ta các độ dài sau.

| Bắt đầu | $n = 0$ | $n = 1$ | $n = 2$ | $n = 3$ | $n = 4$ | $n = 5$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\omega$ | 2 | 3 | 4 | 5 | 6 | 7 |
| $\omega \cdot 2$ | 2 | 5 | 8 | 11 | 14 | 17 |
| $\omega^2$ | 2 | 5 | 8 | 15 | 22 | 37 |
| $\omega^2 \cdot 2$ | 2 | 5 | 16 | 39 | 182 | 757 |
| $\omega^3$ | 2 | 5 | 16 | 39 | 182 | 12277 |
| $\omega^\omega$ | 2 | 5 | 16 | 183 | > 20000 | > 20000 |
| $\omega^{\omega^\omega}$ | 2 | 5 | 184 | > 20000 | > 20000 | > 20000 |

Các độ dài đều hữu hạn, và chúng bùng nổ khi ta chọn mã bắt đầu lớn hơn. Điều này trông giống hệ thống phân cấp tăng nhanh, và bây giờ ta sẽ chứng minh một nửa của điều này.

## Các cận nằm dưới $\varepsilon_0$

Trước định lý, ta cần sắp xếp lại các cận cho gọn. Các chứng minh về sự tăng trưởng thường kết thúc bằng một phép hợp của nhiều hàm, mỗi hàm có cận riêng. Ta gộp mọi cận như vậy thành một. Ta nói rằng một hàm $f \colon \mathbb{N}^k \to \mathbb{N}$ *có một cận nằm dưới* $\varepsilon_0$ nếu có một mã $\alpha$ nhỏ hơn $\varepsilon_0$ sao cho
$$ f(x_1, \dots, x_k) \le F_\alpha \bigl( \max(x_1, \dots, x_k) + 1 \bigr) \qquad \text{với mọi } x_1, \dots, x_k . $$ {#eq:ptot-bound}
Vì sao có $+ 1$? Mọi hàm $F_\alpha$ có giá trị 1 tại 0. Cột đầu tiên của bảng cho thấy một độ dài bằng 2 với $n = 0$, và không $F_\alpha(0)$ nào là cận của số ấy.

::: lemma lem:ptot-bounds (Có thể gộp các cận lại với nhau) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}

1. Với mọi mã $\alpha_1, \dots, \alpha_r$, có một mã $\delta$ sao cho $F_{\alpha_i}(y) \le F_\delta(y)$ với mọi $i$ và mọi $y \ge 1$.
2. Nếu $f$ và $g_1, \dots, g_r$ có một cận nằm dưới $\varepsilon_0$ thì hàm $x \mapsto f(g_1(x), \dots, g_r(x))$ cũng vậy.
3. Mỗi hàm đệ quy nguyên thủy, mỗi $F_\alpha$ và mỗi $H_\alpha$ có một cận nằm dưới $\varepsilon_0$.
:::

::: proof

1. Gọi $\mu$ là mã lớn nhất trong các mã đã cho và $c$ là chuẩn lớn nhất của chúng. Nếu $c = 0$ thì mọi mã là 0. Cho $c \ge 1$ và đặt $\delta = \mu + c$. Nếu $y \ge c$ thì @thm:ptot-domination và @eq:ptot-succ-step cho ta $F_{\alpha_i}(y) \le F_\mu(y) \le F_\delta(y)$. Bây giờ cho $1 \le y < c$. Theo @eq:ptot-fast, $F_{\mu + j + 1}(1) = F_{\mu + j}(F_{\mu + j}(1)) > F_{\mu + j}(1)$, nên $F_{\mu + j}(1) \ge j + 2$ bằng quy nạp theo $j$. Vì vậy
$$ F_\delta(y) \ge F_{\mu + c}(1) \ge F_\mu(F_{\mu + c - 1}(1)) \ge F_\mu(c) \ge F_{\alpha_i}(c) > F_{\alpha_i}(y) . $$

2. Lấy một $\delta$ chung cho các mã trong tất cả các cận, và đặt $y = \max(x) + 1$. Khi đó $f(g_1(x), \dots, g_r(x)) \le F_\delta(F_\delta(y) + 1)$. Vì $F_\delta(y) + 1 \le F_\delta(F_\delta(y))$, số này nhiều nhất bằng $F_\delta^{(3)}(y)$. Với $y \ge 1$, ta có $F_{\delta + 1}(y) \ge F_\delta^{(2)}(y)$ và
$$ F_{\delta + 2}(y) \ge F_{\delta + 1}^{(2)}(y) \ge F_\delta^{(4)}(y) . $$
Vậy $\delta + 2$ cho ta một cận.

3. Cho $f$ là một hàm đệ quy nguyên thủy, và lấy $m$ từ @prop:ptot-primitive-recursive. Ta được phép làm cho $m$ lớn hơn, nên giả sử $m \ge f(0, \dots, 0)$. Nếu $\max(x) \ge 1$ thì $f(x) < F_m(\max x) < F_m(\max(x) + 1)$. Nếu mọi đối số là 0 thì $f(x) \le m < F_m(1)$. Với $F_\alpha$, hãy dùng việc hàm này tăng. Với $H_\alpha$, đặt $c = N(\alpha)$. Vì $\alpha \le \omega^\alpha$, @lem:ptot-hardy-monotone và @thm:ptot-hardy cho ta
$$ H_\alpha(n) \le H_\alpha(n + c) \le H_{\omega^\alpha}(n + c) = F_\alpha(n + c) . $$ {#eq:ptot-h-below-f}
Đây là một phép hợp của $F_\alpha$ với một hàm đệ quy nguyên thủy, nên có thể áp dụng phần 2.
:::

Từ đây trở đi, ta không tính các mã như vậy. Ta nói “có một cận nằm dưới $\varepsilon_0$” và dẫn bổ đề này.

## Định lý

::: theorem thm:ptot-controlled (Độ dài của các dãy có kiểm soát) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}
Cho $g$ là một hàm đệ quy nguyên thủy và $\alpha$ là một mã dưới $\varepsilon_0$. Có một mã $\beta$ dưới $\varepsilon_0$, chỉ phụ thuộc vào $\alpha$ và $g$, với tính chất sau. Với mỗi $n$, mọi dãy giảm có kiểm soát từ $\alpha$ đối với $g$ và $n$ có độ dài nhiều nhất bằng $F_\beta(n + 1)$.
:::

Ý tưởng là cho một đường đi Hardy chạy bên cạnh dãy đã cho. Đường đi ấy là một cái máy có một bộ đếm tăng dần. Ta muốn bộ đếm luôn lớn hơn chuẩn của phần tử tiếp theo $\alpha_{i + 1}$. Khi đó $H_{\alpha_{i + 1}}$ ở dưới $H_{\alpha_i}$ tại giá trị của bộ đếm, theo @lem:ptot-hardy-monotone, và mỗi phần tử lấy đi một phần của giá trị $H_\alpha$. Nhưng giữa hai phần tử, hạn mức tăng theo $g$, nên bộ đếm cũng phải tăng theo $g$. Để làm việc này, nó cần một số bước tự do. Ta tạo chỗ cho các bước ấy: ở chỗ của mỗi số hạng $\omega^\eta$ của một mã, ta đặt $\omega^{\eta + k}$. Khi đó giữa hai mã luôn có một số hạng $\omega^k$ để chi dùng, và $H_{\omega^k} = F_k$ tăng nhanh hơn $g$ nếu $k$ đủ lớn.

::: proof
*Một hàm $g$ tốt hơn.* Hàm $x \mapsto x + 1 + g(0) + \dots + g(x)$ đệ quy nguyên thủy, tăng ngặt, lớn hơn $x$ và không nhỏ hơn $g$. Bằng quy nạp theo $i$, các phép lặp của nó không nhỏ hơn các phép lặp của $g$. Vậy mỗi dãy có kiểm soát đối với $g$ cũng là một dãy có kiểm soát đối với hàm này. Ta có thể giả sử rằng $g$ tăng ngặt và $g(x) \ge x + 1$.

*Số $k$.* Hàm $x \mapsto x \cdot (g(x) + 1)$ đệ quy nguyên thủy. Theo @prop:ptot-primitive-recursive, có một $k$ sao cho
$$ x \cdot (g(x) + 1) \le F_k(x) \qquad \text{với mọi } x \ge 1 . $$ {#eq:ptot-choice-of-k}

*Các mã có thêm chỗ.* Với một mã $\eta = \omega^{\eta_1} + \dots + \omega^{\eta_r}$, đặt
$$ \hat{\eta} = \omega^{\eta_1 + k} + \dots + \omega^{\eta_r + k} , \qquad \hat{0} = 0 . $$ {#eq:ptot-room}
Ta cần hai điều sau.

(a) *Nếu $\eta < \xi$ thì $\hat{\eta} + \omega^k$ là tổng chuẩn và $\hat{\eta} + \omega^k \le \hat{\xi}$.* Mọi số mũ trong $\hat{\eta}$ đều lớn hơn hoặc bằng $k$, nên tổng này là tổng chuẩn. Hãy so sánh danh sách số mũ của $\eta$ với danh sách số mũ của $\xi$. Nếu danh sách của $\eta$ là một đoạn đầu thực sự của danh sách của $\xi$ thì $\hat{\xi}$ là $\hat{\eta}$ có thêm ít nhất một số hạng nữa, và số hạng này lớn hơn hoặc bằng $\omega^k$. Nếu không phải như vậy, hãy xét vị trí đầu tiên mà hai danh sách khác nhau. Tại đó $\eta$ có số mũ nhỏ hơn $\xi$, và điều này vẫn đúng sau khi ta cộng $k$. Vậy $\hat{\eta} + \omega^k < \hat{\xi}$.

(b) *Ta có $N(\hat{\eta} + \omega^k) \le (k + 1)(N(\eta) + 1)$.* Mỗi số hạng trong $r$ số hạng nhận thêm $k$ ký hiệu $\omega$, và $r \le N(\eta)$. Vậy $N(\hat{\eta}) \le (k + 1) N(\eta)$, và $\omega^k$ có chuẩn $k + 1$.

*Bộ đếm.* Đặt $q(m) = (k + 1)(g(m) + 1)$, và đặt
$$ M_0 = q(n) , \qquad M_{i + 1} = F_k(M_i) . $$
Ta khẳng định rằng $M_i \ge q(g^{(i)}(n))$. Điều này đúng với $i = 0$. Để làm bước quy nạp, đặt $m = g^{(i)}(n)$ và $x = q(m)$, khi đó $x \ge k + 1$ và $x \ge g(m)$. Theo @eq:ptot-choice-of-k,
$$ q(g(m)) = (k + 1)(g(g(m)) + 1) \le x \cdot (g(x) + 1) \le F_k(x) \le F_k(M_i) = M_{i + 1} . $$

*Quá trình đi xuống.* Đặt $\alpha_0 = \alpha$, và cho $\alpha_1, \dots, \alpha_l$ là một dãy có kiểm soát. Với $i < l$, đặt $\eta = \alpha_{i + 1}$. Theo (b),
$$ N(\hat{\eta} + \omega^k) \le (k + 1) \bigl( g^{(i + 1)}(n) + 1 \bigr) = q(g^{(i)}(n)) \le M_i . $$
Vậy ta có thể so sánh hai hàm Hardy tại $M_i$. Theo (a), phần 3 của @lem:ptot-hardy-monotone và @thm:ptot-hardy,
$$ H_{\hat{\alpha}_i}(M_i) \ge H_{\hat{\alpha}_{i + 1} + \omega^k}(M_i) = H_{\hat{\alpha}_{i + 1}}(F_k(M_i)) = H_{\hat{\alpha}_{i + 1}}(M_{i + 1}) . $$ {#eq:ptot-pay}
Ta ghép các bất đẳng thức này lại với $i = 0, \dots, l - 1$ và dùng $H_\eta(x) \ge x$ và $M_{i + 1} > M_i$:
$$ H_{\hat{\alpha}}(q(n)) \ge H_{\hat{\alpha}_l}(M_l) \ge M_l > l . $$ {#eq:ptot-length}

*Mã $\beta$.* Mã $\hat{\alpha}$ chỉ phụ thuộc vào $\alpha$ và $k$, còn $q$ chỉ phụ thuộc vào $g$ và $k$. Theo @lem:ptot-bounds, hàm $n \mapsto H_{\hat{\alpha}}(q(n))$ có một cận $F_\beta(n + 1)$ với $\beta < \varepsilon_0$.
:::

Trong chứng minh này không có phép quy nạp nào theo số thứ tự, ngoài những phép quy nạp trong các kết quả về $F_\alpha$ và $H_\alpha$ mà nó dùng. Phép quy nạp trong @eq:ptot-pay là theo $i$. Giá trị $H_{\hat{\alpha}}(q(n))$ là một tài khoản, và mỗi phần tử của dãy lấy đi một ít từ đó. Vậy $\mathsf{PA}$ theo được chứng minh này ngay khi nó biết rằng tài khoản tồn tại. Ta dùng điều này trong @exr:ptot-totality-consistency.

Các số $n$ nhỏ không cần được xử lý riêng ở đây. Bộ đếm bắt đầu với $q(n)$, một số lớn hơn hoặc bằng $k + 1$, và điều kiện về chuẩn đúng ngay từ bước đầu tiên.

::: check chk:ptot-controlled

1. Tìm dãy có kiểm soát dài nhất từ $\omega$ đối với $g(x) = 2x$ và $n = 3$. Với $n = 0$, dãy dài nhất là dãy nào?
2. Trong bảng, các hàng của $\omega^2 \cdot 2$ và $\omega^3$ giống nhau cho đến $n = 4$. Hãy nêu lý do.
3. Tính $\hat{\eta}$ với $\eta = \omega^2 + 2$ và $k = 3$. Kiểm tra cận (b) cho mã này.
4. Chứng minh dùng việc $\alpha_{i + 1}$ có kiểm soát ở chỗ nào, và dùng việc nó nhỏ hơn $\alpha_i$ ở chỗ nào?
:::

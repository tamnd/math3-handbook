---
title: "Chỉ số phân nhánh và bậc thặng dư"
source: content/T5-local-fields/05-extensions/04-lext-ef.md
source_hash: "c757194f"
translator: agent
reviewed_by: ""
---

::: definition def:lext-ef (Chỉ số phân nhánh và bậc thặng dư)
Cho $L$ là một mở rộng của một trường $K$ có giá trị tuyệt đối phi Archimedes, với một giá trị tuyệt đối thác triển giá trị tuyệt đối của $K$. **Chỉ số phân nhánh của một mở rộng** $L/K$ là chỉ số $e = e(L/K)$ của nhóm $\lvert K^\times \rvert$ trong $\lvert L^\times \rvert$. **Bậc thặng dư của một mở rộng** $L/K$ là $f = f(L/K) = [\ell : k]$, tức là bậc của mở rộng các trường thặng dư.
:::

::: lean def:lext-ef
:::

Với $K$ đầy đủ và $L/K$ hữu hạn, giá trị tuyệt đối của $L$ là duy nhất, nên $e$ và $f$ chỉ phụ thuộc vào các trường. Nếu cả hai định giá đều rời rạc, với các phần tử đơn trị hóa $\pi$ và $\Pi$, thì $\pi\mathcal{O}_L = \Pi^e\mathcal{O}_L$ và $v_L(x) = e\,v_K(x)$ với $x \in K$. Vậy $e$ là chỉ số phân nhánh của iđêan nguyên tố $\mathfrak{m}_L$ trên $\mathfrak{m}_K$ như trong T2. Ta đã biết rằng $ef \leq n$ đối với một mở rộng hữu hạn bậc $n$ (@lem:lcmp-ef-bound).

::: theorem thm:lext-ef (Bậc bằng $ef$) {lean="none: chứng minh cần khai triển theo phần tử đơn trị hóa, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường đầy đủ với một định giá rời rạc, và cho $L$ là một mở rộng của $K$ có bậc hữu hạn $n$, với $e = e(L/K)$ và $f = f(L/K)$.

1. Định giá của $L$ là rời rạc, và $n = ef$.
2. Cho $\Pi$ là một phần tử đơn trị hóa của $L$, và cho các lớp của $w_1, \dots, w_f \in \mathcal{O}_L$ là một cơ sở của $\ell$ trên $k$. Khi đó các phần tử $w_i\Pi^j$ với $1 \leq i \leq f$ và $0 \leq j < e$ là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$, và là một cơ sở của $L$ trên $K$.
3. Với mọi $y \in L^\times$, ta có $v_K(N_{L/K}(y)) = f\,v_L(y)$.
:::

::: proof
Các số $e$ và $f$ hữu hạn, và định giá của $L$ là rời rạc (@cor:lcmp-discrete-extension). Ta áp dụng @prop:lcdv-larger-ring cho $B = \mathcal{O}_L$. Phần tử $\pi$ không phải là ước của không trong vành này, $\bigcap_n \pi^n\mathcal{O}_L = 0$, và $\Pi^e\mathcal{O}_L = \pi\mathcal{O}_L$. Vậy $ef$ phần tử $w_i\Pi^j$ là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$. Mỗi phần tử của $L$ là một phần tử của $\mathcal{O}_L$ chia cho một lũy thừa của $\pi$, nên chúng là một cơ sở của $L$ trên $K$. Do đó $n = ef$.

Với phần 3, ta viết @eq:lext-extension bằng các định giá: $\frac1n v_K(N_{L/K}(y))$ là giá trị tại $y$ của định giá thác triển $v_K$, và giá trị này là $\frac1e v_L(y)$. Vậy $v_K(N_{L/K}(y)) = \frac ne v_L(y) = f\,v_L(y)$.
:::

Trong A7, bao đóng nguyên của một vành định giá rời rạc trong một mở rộng hữu hạn là một môđun hữu hạn sinh nếu mở rộng đó tách được (@thm:intx-finite-closure). Ở đây ta không cần giả thiết này, vì $K$ đầy đủ.

::: corollary cor:lext-normalized (Các giá trị tuyệt đối chuẩn hóa) {lean="none: chứng minh cần công thức n bằng ef cho các trường đầy đủ, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương và $L$ là một mở rộng hữu hạn của $K$. Khi đó $L$ là một trường địa phương, và các giá trị tuyệt đối chuẩn hóa thỏa mãn
$$ \lvert y \rvert_L = \lvert N_{L/K}(y) \rvert_K \quad \text{với mọi } y \in L . $$ {#eq:lext-normalized}
Với $x \in K$, điều này cho $\lvert x \rvert_L = \lvert x \rvert_K^n$.
:::

::: proof
Trường $L$ đầy đủ với một định giá rời rạc, và $\ell$ có $q^f$ phần tử. Theo phần 3 của định lý, $\lvert y \rvert_L = q^{-fv_L(y)} = q^{-v_K(N_{L/K}(y))}$.
:::

Như vậy, một mở rộng hữu hạn $L$ của một trường địa phương $K$ có hai giá trị tuyệt đối tự nhiên. Một giá trị tuyệt đối giữ nguyên các giá trị trên $K$, còn giá trị tuyệt đối kia là hệ số mà phép nhân làm thay đổi độ đo Haar (@prop:lcmp-haar). Chúng chỉ khác nhau ở số mũ $n$.

::: proposition prop:lext-tower (Tháp mở rộng) {lean="none: Mathlib có quy tắc tháp cho iđêan của miền Dedekind, nhưng không có cho mở rộng của trường có giá trị tuyệt đối"}
Cho $K \subseteq L \subseteq M$ là các trường có giá trị tuyệt đối phi Archimedes, mỗi trường mang hạn chế của giá trị tuyệt đối của $M$. Nếu $e$ và $f$ hữu hạn đối với $M/K$ thì $e(M/K) = e(M/L)e(L/K)$ và $f(M/K) = f(M/L)f(L/K)$.
:::

::: proof
Quy tắc thứ nhất là quy tắc cho chỉ số của các nhóm con $\lvert K^\times \rvert \subseteq \lvert L^\times \rvert \subseteq \lvert M^\times \rvert$. Quy tắc thứ hai là quy tắc cho bậc trong tháp các trường thặng dư.
:::

::: example ex:lext-ef-six (Một trường bậc 6)
Xét $L = \mathbb{Q}_2(\sqrt[3]2, \zeta)$ với $\zeta^2 + \zeta + 1 = 0$. Nhóm giá trị của $L$ chứa $\frac13 = v(\sqrt[3]2)$, nên $3$ là ước của $e$. Lớp của $\zeta$ trong $\ell$ là một nghiệm của $x^2 + x + 1$, đa thức này bất khả quy trên $\mathbb{F}_2$. Vậy $2$ là ước của $f$. Bậc của $L$ không vượt quá $6$, do đó $e = 3$, $f = 2$ và bậc bằng $6$. Theo định lý,
$$ \mathcal{O}_L = \bigoplus_{j = 0}^{2} \bigl( \mathbb{Z}_2 \oplus \mathbb{Z}_2\zeta \bigr) \sqrt[3]2^{\,j} . $$
@fig:lext-ef trình bày cơ sở này dưới dạng một bảng. Ta đã tìm được vành các số nguyên mà không cần biệt thức.
:::

::: figure fig:lext-ef {fig=t5-lext-ef width=0.8}
Cơ sở $w_i\Pi^j$ của $\mathcal{O}_L$ với $L = \mathbb{Q}_2(\sqrt[3]2, \zeta)$, trong đó $w_1 = 1$, $w_2 = \zeta$ và $\Pi = \sqrt[3]2$. Có $e = 3$ hàng, đó là các mức $0$, $\frac13$, $\frac23$ của $v = v_K$. Có $f = 2$ cột, đó là một cơ sở của $\mathbb{F}_4$ trên $\mathbb{F}_2$. Hàng tiếp theo có mức $1$, và nó bằng $2$ lần hàng đầu tiên.
:::

::: example ex:lext-uniformizer (Hai phần tử ở cùng một mức)
Xét $L = \mathbb{Q}_2(\sqrt2, \sqrt3)$. Ta tìm $e$ và một phần tử đơn trị hóa. Các phần tử $\sqrt2$ và $1 + \sqrt3$ nằm ở mức $\frac12$ của $v = v_{\mathbb{Q}_2}$, vì chuẩn của chúng từ các trường bậc hai là $-2$. Không phần tử nào trong hai phần tử này cho một mức mới, nhưng thương của chúng là một phần tử khả nghịch
$$ u = \frac{1 + \sqrt3}{\sqrt2} , \qquad u^2 = 2 + \sqrt3 . $$
Trường thặng dư của $\mathbb{Q}_2(\sqrt3)$ là $\mathbb{F}_2$, vì $e = 2$ đối với trường này. Vậy $u^2 \equiv 1$ và do đó $u \equiv 1$. Ta xét $u - 1$. Ta có $(u - 1)(u + 1) = 1 + \sqrt3$, với định giá $\frac12$, và hai thừa số có hiệu bằng $2$, với định giá $1$. Nếu định giá của hai thừa số khác nhau thì định giá nhỏ hơn sẽ bằng $1$, và tổng sẽ lớn hơn $\frac12$. Vậy cả hai đều bằng $\frac14$.

Do đó $4 \mid e$, và $[L : \mathbb{Q}_2] \leq 4$. Vậy bậc bằng $4$, với $e = 4$, $f = 1$ và phần tử đơn trị hóa $\Pi = u - 1$. Theo @thm:lext-ef, các phần tử $1, \Pi, \Pi^2, \Pi^3$ là một cơ sở, và $\mathcal{O}_L = \mathbb{Z}_2[u]$. Vành $\mathbb{Z}_2[\sqrt2, \sqrt3]$ nhỏ hơn: mỗi phần tử của nó có dạng $a + b\sqrt2 + c\sqrt3 + d\sqrt6$ với $a, b, c, d \in \mathbb{Z}_2$, và $u = \frac12(\sqrt2 + \sqrt6)$ không có dạng này.

Phương pháp này dùng được trong trường hợp tổng quát. Nếu hai phần tử $x$ và $y$ ở cùng một mức thì $x/y$ là một phần tử khả nghịch. Ta trừ đi một đại diện của lớp của nó và được một phần tử của $\mathfrak{m}_L$. Mức của phần tử này có thể là một mức mới.
:::

## Khi $ef$ nhỏ hơn $n$

Đẳng thức $n = ef$ có thể không đúng vì hai lý do. Lý do thứ nhất là giá trị tuyệt đối của $K$ có nhiều cách thác triển lên $L$. Khi đó chúng chia nhau bậc của mở rộng, và @sec:lext-several đếm chúng. Lý do thứ hai sâu hơn.

::: definition def:lext-defect (Độ khuyết)
Cho $K$ là một trường có giá trị tuyệt đối phi Archimedes, và cho $L$ là một mở rộng có bậc hữu hạn $n$ sao cho giá trị tuyệt đối của $K$ có đúng một cách thác triển lên $L$. **Độ khuyết của một mở rộng** $L/K$ là số $\frac{n}{ef}$. Mở rộng không có độ khuyết nếu số này bằng $1$.
:::

::: lean def:lext-defect
:::

@thm:lext-ef nói rằng trên một trường đầy đủ với một định giá rời rạc thì không có độ khuyết. Ostrowski đã chứng minh một kết quả tổng quát, mà ta phát biểu không kèm chứng minh và không dùng tới. Độ khuyết luôn là một lũy thừa của đặc số của $k$, và nó bằng $1$ nếu $k$ có đặc số $0$ [@ostrowski1935]. Hai ví dụ tiếp theo cho thấy không thể bỏ giả thiết nào trong hai giả thiết "đầy đủ" và "rời rạc".

::: example ex:lext-defect (Một định giá rời rạc trên một trường không đầy đủ)
Cho $u \in \mathbb{F}_p[[t]]$ siêu việt trên $\mathbb{F}_p(t)$. Có một chuỗi như vậy: các phần tử đại số trên $\mathbb{F}_p(t)$ lập thành một tập đếm được, còn $\mathbb{F}_p[[t]]$ không đếm được. Đặt
$$ K = \mathbb{F}_p(t, u^p) \subset L = \mathbb{F}_p(t, u) \subset \mathbb{F}_p((t)) , $$
với định giá của $\mathbb{F}_p((t))$. Trường $L$ là một trường các hàm hữu tỉ theo $u$ trên $\mathbb{F}_p(t)$, nên $[L : K] = p$.

- Chỉ có một cách thác triển giá trị tuyệt đối từ $K$ lên $L$: với $y \in L$, ta có $y^p \in K$, nên $\lvert y \rvert = \lvert y^p \rvert^{1/p}$ được xác định.
- Ta có $e = 1$, vì $t \in K$ và mọi định giá đều là số nguyên.
- Ta có $f = 1$, vì cả hai trường thặng dư đều nằm giữa $\mathbb{F}_p$ và trường thặng dư $\mathbb{F}_p$ của $\mathbb{F}_p((t))$.

Vậy độ khuyết bằng $p$. @fig:lext-defect cho thấy định giá không nhận ra mở rộng này. Vành $\mathcal{O}_L$ nguyên trên $\mathcal{O}_K$, nhưng nó không phải là một môđun hữu hạn sinh. Thật vậy, một môđun hữu hạn sinh không có phần tử xoắn khác $0$ trên miền iđêan chính $\mathcal{O}_K$ là tự do. Hạng của nó sẽ bằng $p$, và $\mathcal{O}_L/t\mathcal{O}_L$ sẽ có $p^p$ phần tử. Nhưng thương này là $\mathbb{F}_p$.
:::

::: figure fig:lext-defect {fig=t5-lext-defect width=0.75}
Độ khuyết với $p = 3$. Các trường $K = \mathbb{F}_3(t, u^3)$ và $L = \mathbb{F}_3(t, u)$ có cùng các mức $v = -1, 0, 1, 2$ và cùng trường thặng dư gồm ba phần tử $0, 1, 2$. Bậc bằng $3$, còn $e = f = 1$.
:::

::: example ex:lext-defect-complete (Một trường đầy đủ có nhóm giá trị trù mật)
Gọi $K_0$ là hợp của các trường $\mathbb{F}_p((t^{1/p^m}))$ với $m \geq 0$, với $v(t) = 1$, và gọi $K$ là bổ sung đầy đủ của nó. Đặt $L = K(y)$ với $y^p - y = \frac1t$. Ta chứng tỏ rằng $L/K$ có bậc $p$ và độ khuyết $p$.

**Không có nghiệm trong $K$, và hơn thế nữa.** Cho $c \in K$. Ta khẳng định rằng $d = \frac1t - c^p + c$ không thuộc $\mathcal{O}_K$. Giả sử ngược lại rằng nó thuộc $\mathcal{O}_K$. Nếu ta cộng vào $c$ một phần tử của $\mathcal{O}_K$ thì $d$ vẫn thuộc $\mathcal{O}_K$, nên ta có thể giả sử $c \in \mathbb{F}_p((s))$ với $s = t^{1/p^m}$. Bây giờ $\frac1t = s^{-p^m}$. Các phần tử $s^{-p^i}$ và $s^{-p^{i - 1}}$ có hiệu bằng $c_i^p - c_i$ với $c_i = s^{-p^{i - 1}}$. Vậy $s^{-1} = b^p - b + d'$ với $b \in \mathbb{F}_p((s))$ và $d' \in \mathbb{F}_p[[s]]$. Nếu $b$ có một cực điểm cấp $j \geq 1$ thì $b^p - b$ có một cực điểm cấp $pj \neq 1$. Nếu $b$ không có cực điểm thì $b^p - b$ cũng không có. Đây là một mâu thuẫn.

**Bậc.** Nếu $y$ là một nghiệm thì các nghiệm là $y, y + 1, \dots, y + p - 1$. Nếu $x^p - x - \frac1t$ có một nhân tử trên $K$ có bậc $m$ với $0 < m < p$ thì tổng các nghiệm của nhân tử đó sẽ bằng $my$ cộng với một số nguyên, và khi đó $y \in K$. Vậy bậc bằng $p$.

**Chỉ số phân nhánh.** Mỗi phần tử của $K_0$ là một lũy thừa bậc $p$, nên $v(K^\times) = p \cdot v(K^\times)$. Với $x \in L^\times$, ta có $p\,v(x) = v(N_{L/K}(x)) \in v(K^\times)$, nên $v(x) \in v(K^\times)$. Do đó $e = 1$.

**Bậc thặng dư.** Trường thặng dư của $K$ là $\mathbb{F}_p$. Cho $\bar w$ là một phần tử sinh ra $\ell$ trên $\mathbb{F}_p$. Đa thức tối tiểu của nó có bậc $f$ và chỉ có nghiệm đơn, nên theo @prop:lhen-newton, một đa thức nâng của nó trong $\mathcal{O}_K[x]$ có một nghiệm $w \in \mathcal{O}_L$ trong lớp $\bar w$. Vậy $w$ có bậc $f$ trên $K$, và $f$ là ước của $p$. Giả sử $f = p$. Khi đó $1, w, \dots, w^{p - 1}$ là một cơ sở của $L$, và $\lvert \sum a_iw^i \rvert = \max \lvert a_i \rvert$, như trong chứng minh của @lem:lcmp-ef-bound. Viết $y = \sum a_iw^i$. Với mọi $c \in K$, ta có $\lvert y - a_0 \rvert = \max_{i \geq 1} \lvert a_i \rvert \leq \lvert y - c \rvert$. Lấy $c = \sum_{i = 1}^{m} t^{-1/p^i}$. Phần tử $z = y - c$ thỏa mãn $z^p - z = t^{-1/p^m}$, nên $v(z) = -p^{-m - 1}$. Cho $m \to \infty$, ta được $\lvert y - a_0 \rvert \leq 1$. Vậy $(y - a_0)^p - (y - a_0) = \frac1t - a_0^p + a_0$ thuộc $\mathcal{O}_K$, trái với bước đầu tiên. Do đó $f = 1$.
:::

::: check chk:lext-ef
1. Tìm $e$, $f$ và một cơ sở của $\mathcal{O}_L$ trên $\mathbb{Z}_3$ với $L = \mathbb{Q}_3(\sqrt3, i)$.
2. Cho $K$ là một trường địa phương và $L/K$ là một mở rộng có bậc nguyên tố. Những cặp $(e, f)$ nào có thể xảy ra?
3. Trong @ex:lext-defect, thay $K$ và $L$ bằng bổ sung đầy đủ của chúng. Bây giờ bậc bằng bao nhiêu?
:::

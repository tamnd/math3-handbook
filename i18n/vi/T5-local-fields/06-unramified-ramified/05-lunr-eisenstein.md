---
title: "Mở rộng phân nhánh hoàn toàn"
source: content/T5-local-fields/06-unramified-ramified/05-lunr-eisenstein.md
source_hash: "17dd78cd"
translator: agent
reviewed_by: ""
---

Theo @cor:lunr-inertia-field, bước thứ hai $L/L_0$ của một mở rộng có $f = 1$. Bây giờ ta nghiên cứu trường hợp này.

::: definition def:lunr-totally-ramified (Mở rộng phân nhánh hoàn toàn)
Một mở rộng hữu hạn $L/K$ của các trường đầy đủ với một định giá rời rạc là một **mở rộng phân nhánh hoàn toàn** nếu $f(L/K) = 1$. Khi đó $e(L/K) = [L : K]$.
:::

::: lean def:lunr-totally-ramified
:::

Trong mục mở đầu, mỗi trường trong sáu trường phân nhánh đến từ một đa thức có cùng một dạng.

::: definition def:lunr-eisenstein (Đa thức Eisenstein trên một trường có giá trị tuyệt đối)
Một **đa thức Eisenstein** trên $K$ là một đa thức có hệ số cao nhất 1
$$ g(x) = x^n + a_{n - 1}x^{n - 1} + \dots + a_1x + a_0 , \qquad v_K(a_i) \geq 1 \text{ với mọi } i , \quad v_K(a_0) = 1 . $$ {#eq:lunr-eisenstein}
:::

::: lean def:lunr-eisenstein
:::

Khi $K = \mathbb{Q}_p$ và các $a_i$ là số nguyên, đây là các đa thức có hệ số cao nhất 1 trong [[eisenstein-criterion|tiêu chuẩn Eisenstein]] (A4, @thm:irrt-eisenstein). Ở đó, chúng là một công cụ để chứng tỏ rằng một đa thức bất khả quy. Ở đây, chúng mô tả cả một lớp các mở rộng.

Đa giác Newton của một đa thức Eisenstein có đúng một cạnh, từ $(0, 1)$ đến $(n, 0)$, như trong @fig:lunr-eisenstein. Cạnh này không chứa điểm nào khác có tọa độ nguyên.

::: figure fig:lunr-eisenstein {fig=t5-lunr-eisenstein width=0.95}
Bên trái: đa giác Newton của đa thức Eisenstein $x^5 + 2x^3 + 4x + 2$ trên $\mathbb{Q}_2$. Mọi điểm trừ hai đầu mút đều nằm phía trên cạnh có hệ số góc $-\frac15$. Bên phải: định giá của các lũy thừa của một nghiệm $\Pi$. Các phần tử $1, \Pi, \dots, \Pi^4$ lấp đầy các mức giữa $1$ và $\pi$, nên chúng là một cơ sở của vành các số nguyên.
:::

::: theorem thm:lunr-eisenstein (Mở rộng phân nhánh hoàn toàn) {lean="none: thư viện này chỉ có tính bất khả quy của đa thức Eisenstein, không có mở rộng và vành các số nguyên của nó"}
Cho $K$ là một trường đầy đủ với một định giá rời rạc, và cho $n \geq 1$.

1. Cho $g(x)$ là một đa thức Eisenstein bậc $n$ trên $K$ với một nghiệm $\Pi \in \bar K$, và đặt $L = K(\Pi)$. Khi đó $g(x)$ bất khả quy, $L/K$ phân nhánh hoàn toàn bậc $n$, $\Pi$ là một phần tử đơn trị hóa của $L$, và $\mathcal{O}_L = \mathcal{O}_K[\Pi]$.
2. Cho $L/K$ là một mở rộng phân nhánh hoàn toàn bậc $n$, và cho $\Pi$ là một phần tử đơn trị hóa bất kỳ của $L$. Khi đó $L = K(\Pi)$ và $\mathcal{O}_L = \mathcal{O}_K[\Pi]$, và đa thức tối tiểu của $\Pi$ là một đa thức Eisenstein bậc $n$.
:::

::: proof
*Phần 1.* Đa giác Newton có đúng một cạnh, với hệ số góc $-\frac1n$, nên $v(\Pi) = \frac1n$ (@thm:lext-newton-polygon). Nhóm giá trị của $L$ chứa $\frac1n$. Do đó
$$ n \leq e(L/K) \leq [L : K] \leq \deg g = n . $$
Vậy $g(x)$ là đa thức tối tiểu của $\Pi$, và $e(L/K) = n$. Nhóm giá trị là $\frac1n\mathbb{Z}$, nên $\Pi$ là một phần tử đơn trị hóa. Theo @thm:lext-ef với $f = 1$ và $w_1 = 1$, các lũy thừa $1, \Pi, \dots, \Pi^{n - 1}$ là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$.

*Phần 2.* Ta có $e(L/K) = n$, nên $v(\Pi) = \frac1n$. Cũng theo @thm:lext-ef, các lũy thừa $1, \dots, \Pi^{n - 1}$ là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$ và của $L$ trên $K$. Do đó $\Pi$ có bậc $n$. Gọi $g(x)$ là đa thức tối tiểu của nó. Cả $n$ nghiệm đều là phần tử liên hợp của $\Pi$ và có định giá $\frac1n$. Hệ số $a_{n - i}$, sai khác dấu, là một tổng các tích của $i$ nghiệm. Do đó $v(a_{n - i}) \geq \frac in > 0$ với $i \geq 1$, và định giá này là một số nguyên hoặc $\infty$. Tích của mọi nghiệm là $\pm a_0$, nên $v(a_0) = 1$.
:::

Cùng với mục trước, định lý này mô tả mọi mở rộng hữu hạn có mở rộng thặng dư tách được.

::: corollary cor:lunr-structure (Hai bước) {lean="none: chứng minh cần trường con không phân nhánh lớn nhất, mà Mathlib không có"}
Cho $L/K$ là một mở rộng hữu hạn có mở rộng thặng dư tách được. Khi đó $L = K(a, \Pi)$, trong đó $a \in \mathcal{O}_L$ sinh ra $L_0 = K(a)$, lớp của $a$ sinh ra $\ell$ trên $k$, và $\Pi$ là một nghiệm của một đa thức Eisenstein trên $L_0$ có bậc $e(L/K)$. Ta có $\mathcal{O}_L = \mathcal{O}_K[a, \Pi]$.
:::

::: proof
Trường $L_0$ là trường trong @cor:lunr-inertia-field, và $a$ được chọn như trong @thm:lunr-unramified. Mở rộng $L/L_0$ phân nhánh hoàn toàn bậc $e(L/K)$, nên ta áp dụng được phần 2 của định lý. Cuối cùng, $\mathcal{O}_L = \mathcal{O}_{L_0}[\Pi]$ và $\mathcal{O}_{L_0} = \mathcal{O}_K[a]$.
:::

::: pitfall pit:lunr-eisenstein (Tính chất Eisenstein là của đa thức chứ không phải của trường)
Đa thức $x^2 - 3$ không phải là đa thức Eisenstein trên $\mathbb{Q}_2$, nhưng $\mathbb{Q}_2(\sqrt3)$ phân nhánh hoàn toàn. Nghiệm $\sqrt3$ là một phần tử khả nghịch chứ không phải là một phần tử đơn trị hóa. Phần tử đơn trị hóa $\sqrt3 - 1$ có đa thức tối tiểu là đa thức Eisenstein $x^2 + 2x - 2$. Phép tịnh tiến không phải lúc nào cũng đủ: một nghiệm của $x^2 - 12$ trên $\mathbb{Q}_2$ có định giá $1$, và ở đây ta chia cho $2$ trước rồi mới tịnh tiến.
:::

::: example ex:lunr-uniformizer (Cách tìm một phần tử đơn trị hóa)
Đặt $L = \mathbb{Q}_2(\sqrt2, \sqrt3)$. Các lớp bình phương của $2$, $3$ và $6$ khác lớp của $5$, nên $L$ không chứa mở rộng bậc hai không phân nhánh nào. Do đó $L$ phân nhánh hoàn toàn bậc $4$, và một phần tử đơn trị hóa có định giá $\frac14$. Ta biết hai phần tử có định giá $\frac12$: các số $\sqrt2$ và $\sqrt3 - 1$. Thương của chúng là một phần tử khả nghịch,
$$ w = \frac{\sqrt3 - 1}{\sqrt2} , \qquad w^2 = 2 - \sqrt3 , \qquad w^4 - 4w^2 + 1 = 0 . $$
Trường thặng dư là $\mathbb{F}_2$, nên $w \equiv 1$, và $\Pi = w - 1$ có định giá dương. Đa thức của nó là
$$ (x + 1)^4 - 4(x + 1)^2 + 1 = x^4 + 4x^3 + 2x^2 - 4x - 2 . $$
Đây là một đa thức Eisenstein. Do đó $v(\Pi) = \frac14$ và $\mathcal{O}_L = \mathbb{Z}_2[\Pi] = \mathbb{Z}_2[w]$. Phương pháp này là tổng quát: ta chia hai phần tử có cùng định giá, trừ đi một đại diện của lớp của thương, rồi lại xét định giá.
:::

::: example ex:lunr-splitting (Trường phân rã của $x^3 - 2$)
Đặt $\alpha = \sqrt[3]2$ và $\zeta = \zeta_3$. Ta tìm $e$ và $f$ của $M = \mathbb{Q}_p(\alpha, \zeta)$ với ba số nguyên tố.

*$p = 3$.* Ở đây $2$ là một phần tử khả nghịch, và $2^3 \equiv 2 \pmod 3$. Do đó ta lấy $\beta = \alpha - 2$. Đó là một nghiệm của
$$ (x + 2)^3 - 2 = x^3 + 6x^2 + 12x + 6 , $$
một đa thức Eisenstein. Do đó $v(\beta) = \frac13$, và $\mathbb{Q}_3(\alpha)$ phân nhánh hoàn toàn bậc $3$. Số $\zeta - 1$ là một nghiệm của $(x + 1)^2 + (x + 1) + 1 = x^2 + 3x + 3$, nên $v(\zeta - 1) = \frac12$. Khi đó $\frac{\zeta - 1}\beta$ có định giá $\frac16$. Do đó $e(M/\mathbb{Q}_3) \geq 6$, và $M$ phân nhánh hoàn toàn bậc $6$. Phần tử này là một phần tử đơn trị hóa, và đa thức tối tiểu của nó là một đa thức Eisenstein bậc $6$.

*$p = 5$.* Ta có $3^3 = 27 \equiv 2 \pmod 5$, và giá trị của đạo hàm $3x^2$ tại $3$ là một phần tử khả nghịch. Do đó $\mathbb{Q}_5$ chứa đúng một căn bậc ba của $2$. Cấp của $5$ modulo $3$ là $2$, nên $M = \mathbb{Q}_5(\zeta)$ không phân nhánh bậc $2$.

*$p = 7$.* Các lập phương modulo $7$ là $0, 1, -1$. Do đó $x^3 - 2$ bất khả quy modulo $7$, và $M = \mathbb{Q}_7(\alpha)$ không phân nhánh bậc $3$. Trường này chứa $\zeta$, vì $\mathbb{Q}_7$ chứa $\zeta$.

Với $p = 2$, ta đã có $e = 3$ và $f = 2$ trong @ex:lext-ef-six. Cả bốn cặp $(e, f)$ đều đến từ một đa thức trên $\mathbb{Q}$.
:::

::: check chk:lunr-eisenstein
1. Trong các đa thức $x^3 + 6x + 3$, $x^3 + 3x + 9$ và $x^3 - 3x + 1$, đa thức nào là đa thức Eisenstein trên $\mathbb{Q}_3$? Hãy chứng tỏ rằng đa thức thứ ba cũng cho một mở rộng phân nhánh hoàn toàn.
2. Cho $g(x)$ là một đa thức Eisenstein bậc $n$ trên $K$. Với những mở rộng hữu hạn $M/K$ nào thì $g(x)$ là một đa thức Eisenstein trên $M$?
3. Gọi $\Pi$ là một nghiệm của $x^3 - 2x + 2$ trên $\mathbb{Q}_2$. Hãy viết $\frac2\Pi$ theo cơ sở $1, \Pi, \Pi^2$.
:::

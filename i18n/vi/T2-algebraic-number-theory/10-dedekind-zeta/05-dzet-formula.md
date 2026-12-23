---
title: "Công thức số lớp"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/05-dzet-formula.md
source_hash: "9a22a39d"
translator: agent
reviewed_by: ""
---

Ta đưa các số $a_m$ các iđêan có chuẩn $m$ vào một chuỗi Dirichlet. Phép đếm của mục trước cho cực điểm của nó, và đây là cột mốc của tập này.

## Hàm zeta của một trường

::: definition def:dzet-zeta (Hàm zeta Dedekind)
Ta gọi **hàm zeta Dedekind** của một trường số $K$ là chuỗi Dirichlet
$$ \zeta_K(s) = \sum_{\mathfrak{a}} \frac{1}{(\operatorname{N}\mathfrak{a})^s} = \sum_{m=1}^{\infty} \frac{a_m}{m^s} , $$
trong đó $\mathfrak{a}$ chạy qua các iđêan khác không của $\mathcal{O}_K$ và $a_m$ là số các iđêan có chuẩn $m$.
:::

::: lean def:dzet-zeta
:::

Theo @thm:dzet-ideal-count, ta có $a_1 + \dots + a_m = I_K(m) \leq C'm$ với một hằng số $C'$ nào đó. Vậy chuỗi hội tụ với $\operatorname{Re} s > 1$, và nó hội tụ tuyệt đối, vì $a_m \geq 0$. Với $K = \mathbb{Q}$, nó là hàm zeta $\zeta(s)$.

::: proposition prop:dzet-euler (Tích Euler) {lean="none: Mathlib không có tích Euler trên các iđêan nguyên tố cho hàm zeta Dedekind, và chứng minh thì dài"}
Với $\operatorname{Re} s > 1$
$$ \zeta_K(s) = \prod_{\mathfrak{p}} \frac{1}{1 - (\operatorname{N}\mathfrak{p})^{-s}} , $$
trong đó $\mathfrak{p}$ chạy qua các iđêan nguyên tố khác không của $\mathcal{O}_K$. Tích hội tụ tuyệt đối, và $\zeta_K(s) \neq 0$.
:::

@exr:dzet-euler yêu cầu chứng minh. Như với $\zeta(s)$, tích này nói trong một dòng rằng mỗi iđêan là một tích các iđêan nguyên tố theo một cách. Ta gom các iđêan nguyên tố trên một số nguyên tố $p$. Nếu chúng có các bậc thặng dư $f_1, \dots, f_g$ thì cùng nhau chúng cho nhân tử
$$ \prod_{i=1}^{g} \frac{1}{1 - p^{-f_is}} . $$ {#eq:dzet-local-factor}
Vậy hàm $\zeta_K$ chứa các số $f_i$ cho mọi số nguyên tố cùng một lúc. Các số mũ $e_i$ không nhìn thấy được, nhưng $g$ và các $f_i$ thì thấy được.

## Cột mốc

::: theorem thm:dzet-class-number-formula (Công thức giải tích cho số lớp)
Cho $K$ là một trường số có bậc $n$ và ký số $(r_1, r_2)$. Hàm $\zeta_K$ thác triển thành một hàm phân hình trên nửa mặt phẳng $\operatorname{Re} s > 1 - \frac1n$. Cực điểm duy nhất của nó ở đó là một cực điểm đơn tại $s = 1$, và
$$ \lim_{s \to 1}\,(s - 1)\zeta_K(s) = \frac{2^{r_1}(2\pi)^{r_2}h_KR_K}{w_K\sqrt{\lvert d_K\rvert}} . $$ {#eq:dzet-class-number-formula}
Đây là **công thức giải tích cho số lớp**.
:::

::: proof
Tổng của $m$ hệ số đầu tiên của $\zeta_K$ là $I_K(m)$. Theo @thm:dzet-ideal-count, có một hằng số $C$ với
$$ \lvert I_K(m) - h_K\kappa_Km\rvert \leq C\,m^{1-1/n} \qquad \text{với mọi } m \geq 1 . $$
Ở đây $0 \leq 1 - \frac1n < 1$. Vậy @thm:dzet-tauberian-easy áp dụng được với $c = h_K\kappa_K$ và $b = 1 - \frac1n$. Số $h_K\kappa_K$ là dương, và nó là vế phải của @eq:dzet-class-number-formula.
:::

::: lean thm:dzet-class-number-formula
:::

@fig:dzet-parts cho thấy mỗi nhân tử đến từ đâu. Vế trái được dựng từ các iđêan nguyên tố. Vế phải chứa các bất biến của trường từ các Chương 1 đến 7.

::: figure fig:dzet-parts {fig=t2-dzet-parts width=0.95}
Các nhân tử của thặng dư của $\zeta_K$ tại $s = 1$, mỗi nhân tử với ý nghĩa của nó và với chương tìm ra nó.
:::

::: example ex:dzet-residues (Năm thặng dư)
1. Với $K = \mathbb{Q}$ ta có $r_1 = 1$, $r_2 = 0$, $w_K = 2$ và $h_K = R_K = d_K = 1$. Thặng dư là $2/2 = 1$, đúng như phải thế.
2. Với một trường bậc hai ảo có biệt thức $d$, thặng dư là $\dfrac{2\pi h}{w\sqrt{\lvert d\rvert}}$. Với một trường bậc hai thực có phần tử khả nghịch cơ bản $\varepsilon > 1$, nó là $\dfrac{4h\log\varepsilon}{2\sqrt d} = \dfrac{2h\log\varepsilon}{\sqrt d}$.
3. Với $\mathbb{Q}(\sqrt5)$ ta có $\varepsilon = (1 + \sqrt5)/2$ và $h = 1$. Thặng dư là $2\log\varepsilon/\sqrt5 = 0.4304\ldots$ (@fig:dzet-pole).
4. Với $\mathbb{Q}(\sqrt{-23})$ ta có $h = 3$, và thặng dư là $3\pi/\sqrt{23} = 1.965\ldots$.
5. Với $\mathbb{Q}(\sqrt[3]7)$ ta có $h = 3$ (@ex:fcls-cbrt-7), $R_K = 2.441\ldots$ (@ex:unth-pure-cubics) và $d_K = -1323$. Thặng dư là $2\pi \cdot 3 \cdot 2.441\ldots/\sqrt{1323} = 1.265\ldots$. Với $\mathbb{Q}(\sqrt[3]2)$, nó là $0.8146\ldots$.
:::

::: figure fig:dzet-pole {fig=t2-dzet-pole width=0.8}
Hàm $\zeta_K(s)$ của $K = \mathbb{Q}(\sqrt5)$ với $s > 1$ thực, và đường cong $0.4304/(s - 1)$ (nét đứt). Hiệu của chúng vẫn bị chặn khi $s$ đến gần $1$.
:::

## Công thức làm được gì

Công thức gắn số lớp và số điều chỉnh với nhau. Tích $h_KR_K$ là một giới hạn không cần tới lớp iđêan nào và phần tử khả nghịch nào:
$$ h_KR_K = \frac{w_K\sqrt{\lvert d_K\rvert}}{2^{r_1}(2\pi)^{r_2}}\,\lim_{X \to \infty}\frac{I_K(X)}{X} . $$ {#eq:dzet-hr}
Điều này suy ra từ @thm:dzet-ideal-count. Nếu biết các phần tử khả nghịch của $K$ thì ta tìm được $h_K$ từ sự phân rã của các số nguyên tố.

::: example ex:dzet-cbrt7-class (Số lớp của $\mathbb{Q}(\sqrt[3]7)$ từ một phép đếm)
Giả sử ta biết $R_K = 2.441\ldots$ mà không biết $h_K$. Phép sàng cho $I_K(10^5) = 126490$ với $K = \mathbb{Q}(\sqrt[3]7)$. Vậy thặng dư vào khoảng $1.2649$, và @eq:dzet-hr cho $h_K \approx \frac{\sqrt{1323}}{2\pi R_K} \cdot 1.2649 = 2.9997$. Số lớp là một số nguyên, nên nó hẳn là $3$, và điều này khớp với Chương 6. Phép tính không phải là một chứng minh chừng nào ta chưa có một cận cho sai số tại $X = 10^5$. Cận trong chứng minh của ta quá yếu cho việc đó.
:::

::: pitfall pit:dzet-one-number (Một phương trình cho hai ẩn)
Thặng dư cho tích $h_KR_K$ chứ không cho hai nhân tử. Với một trường bậc hai ảo, $R_K = 1$, và công thức tìm ra $h_K$. Với một trường bậc hai thực, cùng một tích có thể đến từ một số lớp lớn với một phần tử khả nghịch nhỏ, hoặc từ số lớp $1$ với một phần tử khả nghịch lớn. Để tách hai số, ta cần các phần tử khả nghịch của Chương 7, hoặc ít nhất là một bội của $R_K$.
:::

Công thức cũng có ích theo chiều kia. Thặng dư là dương, bất kể trường là gì. Trong mục tiếp theo, điều này cho vô hạn số nguyên tố trong mọi cấp số cộng mà ở đó chúng có thể có.

::: check chk:dzet-formula
1. Tính thặng dư của $\zeta_K$ với $K = \mathbb{Q}(i)$ và với $K = \mathbb{Q}(\sqrt2)$.
2. Viết nhân tử @eq:dzet-local-factor với $K = \mathbb{Q}(i)$ và $p = 2, 3, 5$.
3. Cho $K$ là trường với $a^3 + a^2 - 2a - 1 = 0$. Ở đây $d_K = 49$, $R_K = 0.525\ldots$ và $h_K = 1$. Tìm thặng dư. Vì sao nó không chứa $\pi$?
:::

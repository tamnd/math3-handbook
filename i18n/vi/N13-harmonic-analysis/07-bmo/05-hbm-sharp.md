---
title: "Hàm cực đại sharp"
source: content/N13-harmonic-analysis/07-bmo/05-hbm-sharp.md
source_hash: "1f8bf248"
translator: agent
reviewed_by: ""
---

::: definition def:hbm-sharp (Hàm cực đại sharp) {lean="none: Mathlib has no sharp maximal function"}
Với $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ **hàm cực đại sharp** là
$$ f^\#(x) = \sup_{Q \ni x} \frac{1}{|Q|} \int_Q |f - f_Q| \, dy , $$ {#eq:hbm-sharp}
ở đó $Q$ chạy qua mọi hình lập phương chứa $x$.
:::

Dao động trung bình là một hàm liên tục của hình lập phương, nên các hình lập phương mở cho cùng cận trên đúng. Do đó các tập $\{f^\# > \alpha\}$ mở, và $f^\#$ đo được. Theo định nghĩa $\lVert f^\# \rVert_\infty = \lVert f \rVert_{\mathrm{BMO}}$, và $(f + g)^\# \le f^\# + g^\#$. Trung bình của $|f - f_Q|$ không quá hai lần trung bình của $|f|$. Một hình lập phương chứa điểm $x$ nằm trong một hình cầu có tâm $x$ và bán kính $\sqrt n \, \ell(Q)$. Vậy
$$ f^\#(x) \le C_n \, Mf(x) , \qquad \lVert f^\# \rVert_p \le C_{n, p} \lVert f \rVert_p \quad (1 < p \le \infty) $$ {#eq:hbm-sharp-upper}
theo @prop:ldiff-maximal-lp.

Với $p = 1$ không có cận nào như vậy. Cho $f = 1_{[0, 1]}$ trên đường thẳng. Với $x > 2$ dao động trung bình trên $[0, x]$ cho $f^\#(x) \ge \frac2x (1 - \frac1x)$, nên $f^\# \notin L^1$.

Ta muốn có chiều đảo của @eq:hbm-sharp-upper, tức là một cận của $f$ theo $f^\#$. Nó không thể đúng với mọi $f$, vì với $f = 1$ ta có $f^\# = 0$ và $M_d f = 1$. Vậy $f$ phải nhỏ ở vô cực theo một nghĩa nào đó, và chỉ cần $f \in L^{p_0}$ với một $p_0$ hữu hạn.

## Bất đẳng thức lambda tốt

::: lemma lem:hbm-good-lambda (Bất đẳng thức lambda tốt) {lean="none: new; Mathlib has neither function"}
Cho $1 \le p_0 < \infty$ và $f \in L^{p_0}(\mathbb{R}^n)$. Với mọi $\alpha > 0$ và $\gamma > 0$
$$ |\{ M_d f > 2 \alpha , \ f^\# \le \gamma \alpha \}| \le 2^n \gamma \, |\{ M_d f > \alpha \}| . $$ {#eq:hbm-good-lambda}
:::

Đây là một **bất đẳng thức lambda tốt**, theo tên chữ $\lambda$ thường được dùng cho độ cao. Nó nói rằng $M_d f$ hiếm khi tăng gấp đôi ở nơi $f^\#$ nhỏ.

::: proof
Theo bất đẳng thức Hölder trung bình của $|f|$ trên $Q$ không quá $|Q|^{-1/p_0} \lVert f \rVert_{p_0}$, và số này dần tới $0$ với các hình lập phương lớn. Vậy mỗi hình lập phương nhị phân mà trên đó trung bình của $|f|$ lớn hơn $\alpha$ nằm trong một hình tối đại. Gọi $Q_1, Q_2, \dots$ là các hình tối đại đó. Chúng rời nhau, và hợp của chúng là $\{M_d f > \alpha\}$. Cha $Q_j'$ của $Q_j$ không được chọn, nên trung bình của $|f|$ trên nó không quá $\alpha$. Do đó $|f_{Q_j'}| \le \alpha$.

Gọi $E_j$ là phần của $Q_j$ mà trên đó $M_d f > 2\alpha$ và $f^\# \le \gamma \alpha$. Nếu $E_j$ rỗng, không có gì phải chứng minh với $Q_j$. Cho $x \in E_j$. Có một hình lập phương nhị phân $R$ với $x \in R$ mà trên đó trung bình của $|f|$ lớn hơn $2 \alpha$. Nó nằm trong một hình tối đại, nên $R \subseteq Q_j$. Vì vậy trung bình của $|f - f_{Q_j'}|$ trên $R$ lớn hơn $\alpha$. Vậy $M_d g_j > \alpha$ trên $E_j$, ở đó $g_j = (f - f_{Q_j'}) 1_{Q_j}$. Cùng với @eq:hmx-dyadic-weak
$$ |E_j| \le \frac1\alpha \int_{Q_j} |f - f_{Q_j'}| \, dy \le \frac{2^n |Q_j|}{\alpha} \cdot \frac{1}{|Q_j'|} \int_{Q_j'} |f - f_{Q_j'}| \, dy \le \frac{2^n |Q_j|}{\alpha} \, f^\#(x) \le 2^n \gamma \, |Q_j| . $$
Vì $\{M_d f > 2 \alpha\} \subseteq \bigcup_j Q_j$, tổng theo $j$ cho khẳng định.
:::

::: theorem thm:hbm-fefferman-stein (Bất đẳng thức Fefferman-Stein) {lean="none: new; Mathlib has no sharp maximal function"}
Cho $1 < p < \infty$, và cho $f \in L^{p_0}(\mathbb{R}^n)$ với một $p_0$ nào đó mà $1 \le p_0 \le p$. Khi đó
$$ \lVert f \rVert_p \le \lVert M_d f \rVert_p \le 2^{p + n + 3} \, \lVert f^\# \rVert_p . $$ {#eq:hbm-fefferman-stein}
Nói riêng, $f \in L^p$ nếu vế phải hữu hạn.
:::

::: proof
Bất đẳng thức thứ nhất đúng vì $|f| \le M_d f$ hầu khắp nơi (@prop:ldiff-nicely). Với $N > 0$ cho $I_N = \int_0^N p \alpha^{p-1} \, |\{ M_d f > \alpha \}| \, d\alpha$. Số này hữu hạn. Với $p_0 = p$ nó không quá $\lVert M_d f \rVert_p^p$, và ta áp dụng được @eq:hmx-dyadic-lp ở đây. Với $p_0 < p$ hai phần của @thm:hmx-dyadic cho $|\{M_d f > \alpha\}| \le C \alpha^{-p_0} \lVert f \rVert_{p_0}^{p_0}$, và $\alpha^{p - 1 - p_0}$ khả tích gần $0$.

Theo @lem:hbm-good-lambda $|\{ M_d f > 2\alpha \}| \le 2^n \gamma \, |\{ M_d f > \alpha \}| + |\{ f^\# > \gamma \alpha \}|$. Ta nhân với $p \alpha^{p-1}$ và lấy tích phân trên $(0, N)$. Ở vế trái ta đặt $\beta = 2 \alpha$. Vậy
$$ 2^{-p} I_{2N} \le 2^n \gamma \, I_N + \gamma^{-p} \lVert f^\# \rVert_p^p \le 2^n \gamma \, I_{2N} + \gamma^{-p} \lVert f^\# \rVert_p^p . $$
Lấy $\gamma = 2^{-p-n-1}$. Khi đó số hạng thứ nhất ở vế phải là $\frac12 2^{-p} I_{2N}$. Nó hữu hạn, nên ta có thể trừ nó, và $I_{2N} \le 2 \cdot 2^p \gamma^{-p} \lVert f^\# \rVert_p^p$. Cho $N \to \infty$ ta được $\lVert M_d f \rVert_p \le 2^{1/p} \cdot 2 \cdot 2^{p+n+1} \lVert f^\# \rVert_p$, và $2^{1/p} \le 2$.
:::

Phép trừ là chỗ duy nhất cần $I_{2N} < \infty$. Với $f = 1$ mọi $I_N$ đều bằng vô hạn. Cả hai chứng minh chỉ dùng dao động trung bình trên các hình lập phương nhị phân. Vậy @eq:hbm-fefferman-stein cũng đúng với hàm nhỏ hơn, trong đó $Q$ chạy qua các hình lập phương nhị phân chứa $x$.

## Nội suy giữa $L^2$ và BMO

::: theorem thm:hbm-interpolation (Nội suy với BMO) {lean="none: new; Mathlib has no BMO"}
Cho $T$ là một toán tử tuyến tính trên $L^2(\mathbb{R}^n)$ và cho $A_2$, $A_\infty > 0$ với
$$ \lVert Tf \rVert_2 \le A_2 \lVert f \rVert_2 \quad (f \in L^2) , \qquad \lVert Tf \rVert_{\mathrm{BMO}} \le A_\infty \lVert f \rVert_\infty \quad (f \in L^2 \cap L^\infty) . $$
Cho $2 < p < \infty$. Có $C$ chỉ phụ thuộc vào $n$ và $p$ sao cho
$$ \lVert Tf \rVert_p \le C A_2^{2/p} A_\infty^{1 - 2/p} \, \lVert f \rVert_p \qquad (f \in L^2 \cap L^p) . $$ {#eq:hbm-interpolation}
Vậy $T$ có đúng một thác triển liên tục từ $L^2 \cap L^p$ lên $L^p(\mathbb{R}^n)$, với cùng cận đó.
:::

Ánh xạ $f \mapsto (Tf)^\#$ không tuyến tính, mà chỉ dưới tuyến tính. Ta lặp lại chứng minh định lý Marcinkiewicz cho nó, vì $T$ không xác định trên toàn bộ $L^\infty$.

::: proof
Cho $f \in L^2 \cap L^p$ và $\alpha > 0$. Đặt $\beta = \frac{\alpha}{2 A_\infty}$, cho $g = f$ ở nơi $|f| > \beta$ và $g = 0$ ở nơi khác, và đặt $h = f - g$. Cả hai thuộc $L^2$, và $|h| \le \beta$. Vậy $(Th)^\# \le \lVert Th \rVert_{\mathrm{BMO}} \le A_\infty \beta = \frac\alpha2$. Vì $(Tf)^\# \le (Tg)^\# + (Th)^\#$, @eq:hbm-sharp-upper với $p = 2$ cho
$$ |\{ (Tf)^\# > \alpha \}| \le |\{ (Tg)^\# > \tfrac\alpha2 \}| \le \frac{4}{\alpha^2} \, C_{n,2}^2 A_2^2 \int_{\{ 2 A_\infty |f| > \alpha \}} |f|^2 \, dx . $$
Ta nhân với $p \alpha^{p-1}$, lấy tích phân và dùng định lý Tonelli. Vì $p > 2$,
$$ \lVert (Tf)^\# \rVert_p^p \le 4p \, C_{n,2}^2 A_2^2 \int |f|^2 \int_0^{2 A_\infty |f|} \alpha^{p-3} \, d\alpha \, dx = \frac{4p}{p - 2} \, C_{n,2}^2 A_2^2 (2 A_\infty)^{p-2} \lVert f \rVert_p^p . $$
Hàm $Tf$ thuộc $L^2$, và $2 \le p$. Vậy @thm:hbm-fefferman-stein với $p_0 = 2$ áp dụng được cho $Tf$ và cho @eq:hbm-interpolation. Không gian $L^2 \cap L^p$ trù mật trong $L^p$, và @thm:cmpl-extension cho thác triển.
:::

Với một toán tử Calderón-Zygmund $T$ cận trên $L^2$ là một phần của định nghĩa, và @thm:hbm-singular cho cận thứ hai. Theo phần 2 của định lý đó, nó nói về cùng hàm $Tf$. Vậy $T$ bị chặn trên $L^p$ với $2 < p < \infty$, và theo @eq:hcz-transpose cả với $1 < p < 2$. Chứng minh này không dùng kiểu yếu $(1, 1)$.

::: check chk:hbm-sharp
1. Cho $f = \log |x|$ trên đường thẳng. Chứng minh rằng $f^\#(rx) = f^\#(x)$ với $r \ne 0$, và tìm $f^\#(x)$ với $x \ne 0$ theo $\lVert f \rVert_{\mathrm{BMO}}$. Vì sao điều này không mâu thuẫn với @eq:hbm-fefferman-stein?
2. Chứng minh của @lem:hbm-good-lambda dùng cha $Q_j'$, chứ không dùng $Q_j$, ở đâu?
3. Với toán tử đồng nhất $T = I$, @thm:hbm-interpolation cho cận nào?
:::

---
title: "Phép ngoại suy"
source: content/T8-diophantine-approximation/06-linear-forms-in-logarithms/04-dbak-extrapolation.md
source_hash: "7ddb6273"
translator: agent
reviewed_by: ""
---

Hiện giờ $\varphi_m(l) = 0$ với $N$ điểm $l$ và mọi $\lvert m\rvert \leq N^2$, vì $\Phi$ được lập ra để có điều đó. Ta có thể trả bằng một số đạo hàm để được thêm điểm không? Có thể: ta mất một nửa số đạo hàm, và số điểm tăng theo một lũy thừa của $N$.

Với các số nguyên $J \geq 0$, đặt
$$ S_J = N^{1 + J/(8n)}, \qquad T_J = \frac{N^2}{2^J} . $$ {#eq:dbak-steps}

::: proposition prop:dbak-extrapolation (Phép ngoại suy) {lean="none: a step of the proof on paper"}
Cho $J_1 \geq 0$ là một số nguyên, cho $N$ lớn, lần này còn phụ thuộc vào $J_1$, và lấy các hàm của @prop:dbak-auxiliary. Khi đó, với $0 \leq J \leq J_1$,
$$ \varphi_m(l) = 0 \qquad\text{với } \lvert m\rvert \leq T_J \text{ và mọi số nguyên } l \text{ với } 1 \leq l \leq S_J . $$ {#eq:dbak-extrapolation}
:::

Qua mỗi bước, cấp $T_J$ giảm và số điểm $S_J$ tăng, như trong @fig:dbak-extrapolation.

::: figure fig:dbak-extrapolation {fig=t8-dbak-extrapolation width=0.85}
Các bước với $n = 2$. Trục hoành là số mũ $\log S_J/\log N$, và trục tung là $T_J/N^2$. Mỗi bước giảm cấp đi một nửa và nhân số điểm với $N^{1/16}$. Đường nét đứt là đích $S_J = N^6$.
:::

Chứng minh bằng quy nạp theo $J$. Với $J = 0$, khẳng định là @prop:dbak-auxiliary. Vậy cho $J < J_1$, giả sử @eq:dbak-extrapolation đúng với $J$, và cho $\lvert m\rvert \leq T_{J+1}$, $S_J < l \leq S_{J+1}$ và $f = \varphi_m$. Ta phải chứng tỏ rằng $f(l) = 0$. Ta viết $S = \lfloor S_J\rfloor$ và $T = \lfloor T_{J+1}\rfloor + 1$.

*Các không điểm cấp cao.* Theo @eq:dbak-phi-prime, dùng $j$ lần, đạo hàm $f^{(j)}$ là một tổ hợp tuyến tính của các hàm $\varphi_{m + m'}$ với $\lvert m'\rvert = j$. Với $j \leq T_{J+1}$, ta có $\lvert m + m'\rvert \leq 2T_{J+1} = T_J$. Vậy theo giả thiết, $f^{(j)}(k) = 0$ với $0 \leq j \leq T - 1$ và $k = 1, \dots, S$. Do đó $f$ có một không điểm cấp ít nhất $T$ tại mỗi $k$ này, và $g = f/E$ với $E(z) = \prod_{k=1}^S(z - k)^T$ là một hàm nguyên.

*Đường tròn.* Cho $\rho = N^{1 + (J+2)/(8n)}$. Khi đó $\rho = N^{1/(8n)}S_{J+1}$, và với $N$ lớn, số này ít nhất bằng $2S_{J+1}$. Các điểm và đường tròn ở trong @fig:dbak-circles. Với $\lvert z\rvert = \rho$, ta có $\lvert z - k\rvert \geq \rho - S_J \geq \frac\rho2$, và $\lvert l - k\rvert < l \leq S_{J+1}$. Vậy
$$ \Bigl\lvert\frac{E(l)}{E(z)}\Bigr\rvert \leq \Bigl(\frac{2S_{J+1}}{\rho}\Bigr)^{ST} = \bigl(2N^{-1/(8n)}\bigr)^{ST} . $$ {#eq:dbak-ratio}
Điểm $l$ nằm bên trong đường tròn. Theo nguyên lý môđun cực đại cho $g$ (@thm:cif-maximum-modulus), $\lvert g(l)\rvert$ không quá giá trị lớn nhất của $\lvert g\rvert$ trên đường tròn. Do đó
$$ \lvert f(l)\rvert \leq \bigl(2N^{-1/(8n)}\bigr)^{ST}\max_{\lvert z\rvert = \rho}\lvert f(z)\rvert . $$ {#eq:dbak-max-principle}

::: figure fig:dbak-circles {fig=t8-dbak-circles width=0.7}
Một bước. Các điểm đặc là các không điểm cấp cao $1, \dots, S$. Các điểm rỗng là những số nguyên mới đến $S_{J+1}$. Đường tròn có bán kính $\rho$, lớn hơn $N^{1/(8n)}$ lần.
:::

*Hai cận.* Cho $X = N^{3 + J/(8n)}$. Vì $S \geq \frac12S_J$ và $T \geq T_{J+1}$, ta có
$$ ST \geq \frac12N^{1 + J/(8n)} \cdot \frac{N^2}{2^{J+1}} = \frac{X}{2^{J+2}} . $$ {#eq:dbak-gain}
Bây giờ $L \leq N^{2 - 2/(8n)}$ cho $L\rho \leq N^{3 + J/(8n)} = X$. Vậy phần 1 của @lem:dbak-values chặn $\lvert f\rvert$ trên đường tròn bởi $\exp(c(N^3 + X)) \leq \exp(2cX)$. Cùng với @eq:dbak-max-principle, ta được
$$ \log\lvert f(l)\rvert \leq X\Bigl(2c - \frac{1}{2^{J+2}}\log\frac{N^{1/(8n)}}{2}\Bigr) . $$ {#eq:dbak-upper}
Mặt khác, $Ll \leq LS_{J+1} \leq N^{3 + (J-1)/(8n)} \leq X$. Nếu $f(l) \neq 0$, thì phần 3 của @lem:dbak-values cho
$$ \log\lvert f(l)\rvert \geq -c(N^3 + Ll) \geq -2cX . $$ {#eq:dbak-lower}
Số $J$ nhỏ hơn số cố định $J_1$. Vậy với $N$ lớn, lôgarit trong @eq:dbak-upper lớn hơn $2^{J_1 + 2} \cdot 4c$ với các hằng số $c$ của hai bất đẳng thức. Khi đó @eq:dbak-upper mâu thuẫn với @eq:dbak-lower. Do đó $f(l) = 0$. Điều này chứng minh @prop:dbak-extrapolation.

Sự cân bằng rất sít sao. Hai cận có cùng lũy thừa $X$, và cái lợi chỉ là một thừa số $\log N$. Thừa số này thắng được các hằng số vì số bước được cố định trước khi chọn $N$.

::: example ex:dbak-parameters (Các số mũ cho hai và ba lôgarit)
Bảng này ghi các số mũ của $N$. Cột “cái lợi” là số mũ của $ST$.

| $n$ | $J$ | $L$ | $S_J$ | $\rho$ | cái lợi | $L\rho$ | $LS_{J+1}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $2$ | $0$ | $15/8$ | $1$ | $9/8$ | $3$ | $3$ | $47/16$ |
| $2$ | $79$ | $15/8$ | $95/16$ | $97/16$ | $127/16$ | $127/16$ | $63/8$ |
| $3$ | $0$ | $23/12$ | $1$ | $13/12$ | $3$ | $3$ | $71/24$ |
| $3$ | $167$ | $23/12$ | $191/24$ | $193/24$ | $239/24$ | $239/24$ | $119/12$ |

Trong mỗi hàng, cái lợi bằng $L\rho$, và $LS_{J+1}$ nhỏ hơn. Mục tiếp theo dùng $J_1 = 16n^2 + 8n$ bước. Số này là $80$ với $n = 2$ và $168$ với $n = 3$, và khi đó $S_{J_1} = N^{2n+2}$. Với $n = 2$, cấp cuối cùng $T_{80} = N^2/2^{80}$ ít nhất bằng $N^{15/8}$ chỉ khi $N \geq 2^{640}$. Điều này không gây hại gì, vì $N$ không xuất hiện trong kết quả.
:::

::: pitfall pit:dbak-order (Số bước trước, độ lớn sau)
Ta không thể thực hiện vô hạn bước với một $N$. Sau $J > 2\log N/\log2$ bước, cấp $N^2/2^J$ nhỏ hơn $1$. Thứ tự chọn là: $n$ và các số $\alpha_i$, $\beta_r$; rồi $J_1$; rồi $N$; rồi các hệ số $p(\lambda)$.
:::

::: check chk:dbak-extrapolation
1. Với $n = 2$ và $J = 16$, số mũ của $S_J$ và thừa số $T_J/N^2$ là bao nhiêu?
2. Trong mục này, vì sao điểm $l$ phải là số nguyên?
3. Giả sử $L$ là $N^{2 - 1/(8n)}$. So sánh các số mũ của $L\rho$ và $ST$. Bước này có còn dùng được không?
:::

---
title: "Toán tử chính quy hóa"
source: content/N24-integral-equations/07-singular-equations/03-siec-regularizer.md
source_hash: "1e48277c"
translator: agent
reviewed_by: ""
---

Bây giờ $a$ và $b$ là các hàm. Ta cũng viết $a$ cho toán tử $\varphi \mapsto a\varphi$. Chứng minh của @thm:siec-constant nhân $aI + bS$ với $aI - bS$. Trong tích có $Sa$, và toán tử này không phải là $aS$. Hiệu của chúng là *hoán tử*
$$ [a, S] = aS - Sa , \qquad \big( [a, S]\varphi \big)(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{a(t) - a(\tau)}{\tau - t} \, \varphi(\tau) \, d\tau . $$ {#eq:siec-commutator}
Tử số bằng 0 tại đúng điểm mà mẫu số bằng 0. Vì thế hoán tử là một toán tử tốt hơn nhiều so với $S$ (@fig:siec-commutator).

::: lemma lem:siec-commutator (Hoán tử là compact) {lean="none: dựa trên toán tử S, mà thư viện không có"}
Cho $a$ là một hàm liên tục trên $\Gamma$. Khi đó $[a, S]$ là một toán tử compact trên $L^2(\Gamma)$. Nếu $a$ là một hàm Lipschitz, thì
$$ \big( [a, S]\varphi \big)(t) = \int_\Gamma \frac{a(t) - a(\tau)}{\pi i \, (\tau - t)} \, \varphi(\tau) \, d\tau $$ {#eq:siec-commutator-kernel}
với một nhân bị chặn.
:::

::: proof
Ta bắt đầu từ các hàm Lipschitz, khi nhân bị chặn, rồi xấp xỉ các hàm khác.

*Các hàm Lipschitz.* Cho $|a(t) - a(\tau)| \le L|t - \tau|$. Nhân $c(t, \tau)$ trong @eq:siec-commutator-kernel liên tục với $t \ne \tau$, và $|c| \le \frac L\pi$. Với độ dài cung $|d\tau|$, ta có $d\tau = \theta(\tau) |d\tau|$, trong đó $\theta$ là vectơ tiếp tuyến đơn vị, một hàm liên tục. Vậy $c(t, \tau) \, \theta(\tau)$ là một nhân kỳ dị yếu trên $\Gamma$ theo nghĩa của @def:fdet-weak, với $d = 1$ và số mũ 0. Theo @thm:fdet-weak-compact, nhân này cho một toán tử compact $C_a$ trên $L^2(\Gamma)$. Với $\varphi \in C^{1/2}(\Gamma)$, ta cũng có $a\varphi \in C^{1/2}(\Gamma)$. Cả hai giá trị chính trong $aS\varphi - S(a\varphi)$ đều tồn tại (@prop:plem-principal-value), và hiệu của chúng là @eq:siec-commutator, với hàm dưới dấu tích phân bị chặn. Vậy $[a, S]\varphi = C_a\varphi$ trên một không gian con trù mật của $L^2(\Gamma)$. Cả hai toán tử đều bị chặn trên $L^2(\Gamma)$, nên chúng bằng nhau.

*Các hàm liên tục.* Hàm $s \mapsto a(\gamma(s))$ liên tục và có chu kỳ $2\pi$. Theo định lý Fejér (@thm:fejr-fejer), có các đa thức lượng giác $p_n$ hội tụ đều đến hàm này. Đặt $a_n(\gamma(s)) = p_n(s)$. Theo @lem:plem-chord-arc, đây là các hàm Lipschitz trên $\Gamma$. Phép nhân với $a - a_n$ có chuẩn không vượt quá $\sup|a - a_n|$ trên $L^2(\Gamma)$. Vậy
$$ \lVert [a, S] - [a_n, S] \rVert = \lVert (a - a_n)S - S(a - a_n) \rVert \le 2 \lVert S \rVert \sup_\Gamma |a - a_n| \to 0 . $$ {#eq:siec-commutator-limit}
Các toán tử $[a_n, S]$ là compact, và giới hạn theo chuẩn của các toán tử compact là compact (@prop:fred-ideal).
:::

::: figure fig:siec-commutator {fig=n24-siec-commutator width=0.95}
Độ lớn của hai nhân trên đường tròn đơn vị, theo $s$ và $\sigma$ thuộc $[-\pi, \pi]$. Bên trái: nhân của $S$, không bị chặn tại đường chéo $\sigma = s$. Hai góc cũng tối, vì $s$ và $s + 2\pi$ là cùng một điểm của đường tròn. Bên phải: nhân của $aS - Sa$ với hàm $a(e^{is}) = \frac{|s|}{\pi}$, có môđun không vượt quá $\frac{1}{2\pi}$. Màu tối nghĩa là lớn, và cả hai hình dùng cùng một thang.
:::

## Phép chia sai khác một toán tử compact

::: definition def:siec-regularizer (Toán tử chính quy hóa) {lean="none: thư viện có tính chất Fredholm qua một tựa nghịch đảo, nhưng không có tên cho toán tử B"}
Cho $A$ là một toán tử bị chặn trên một không gian Banach $X$. Khái niệm **toán tử chính quy hóa của một toán tử** (regularizer) được định nghĩa như sau: một toán tử bị chặn $B$ trên $X$ là một toán tử chính quy hóa của $A$ nếu $BA - I$ và $AB - I$ là compact.
:::

Một toán tử có toán tử chính quy hóa là một toán tử Fredholm. Thật vậy, cho $BA = I + K_1$ và $AB = I + K_2$. Hạt nhân của $A$ là tập con của hạt nhân của $I + K_1$, và hạt nhân này hữu hạn chiều theo @thm:fred-riesz. Ảnh của $A$ chứa ảnh của $I + K_2$, và ảnh này có đối chiều hữu hạn theo @prop:fred-solvability. Ngược lại, mỗi toán tử Fredholm có một toán tử chính quy hóa, như ta đã thấy sau @thm:fred-index-stable. Vậy toán tử chính quy hóa thay cho nghịch đảo, và hai toán tử sai khác nhau một toán tử compact thì có cùng các toán tử chính quy hóa.

Với phương trình @eq:siec-equation, gọi $K$ là toán tử $(K\varphi)(t) = \int_\Gamma k(t, \tau) \varphi(\tau) \, d\tau$, trong đó $k$ là một nhân kỳ dị yếu (@def:fdet-weak với $d = 1$). Như trong chứng minh vừa rồi, $k(t, \tau) \, \theta(\tau)$ cũng là một nhân như thế, nên $K$ là compact trên $L^2(\Gamma)$ theo @thm:fdet-weak-compact.

Chỉ số của một toán tử Fredholm là số chiều của hạt nhân trừ đi đối chiều của ảnh (@def:fred-index).

::: theorem thm:siec-fredholm (Toán tử chính quy hóa của một phương trình kỳ dị) {lean="none: dựa trên toán tử S, mà thư viện không có"}
Cho $a$ và $b$ là các hàm liên tục trên $\Gamma$ sao cho $a(t)^2 \ne b(t)^2$ với mọi $t \in \Gamma$, và cho $k$ là một nhân kỳ dị yếu. Khi đó toán tử
$$ A = aI + bS + K $$ {#eq:siec-operator}
trên $L^2(\Gamma)$ có toán tử chính quy hóa
$$ B = \frac{1}{a^2 - b^2} \, (aI - bS) . $$ {#eq:siec-regularizer}
Vậy $A$ là một toán tử Fredholm. Hạt nhân của $A$ hữu hạn chiều, còn ảnh của $A$ đóng và có đối chiều hữu hạn. Chỉ số của $A$ không phụ thuộc vào $K$.
:::

::: proof
Kế hoạch là khai triển tích, và chuyển mỗi hàm sang bên trái của $S$. Mỗi bước như vậy sinh ra một hoán tử. Hàm $e = \frac{1}{a^2 - b^2}$ liên tục, vì $a^2 - b^2$ liên tục và không có không điểm. Ta dùng $Sa = aS - [a, S]$, $Sb = bS - [b, S]$ và $S^2 = I$.

*Tích $BA$.*
$$ \begin{aligned} (aI - bS)(aI + bS) &= a^2 I + abS - bSa - bSbS \\ &= a^2 I + abS - abS + b[a, S] - b^2 S^2 + b[b, S]S \\ &= (a^2 - b^2) I + b \big( [a, S] + [b, S]S \big) . \end{aligned} $$
Sau khi nhân với $e$ và thêm $K$, ta được
$$ BA - I = eb \big( [a, S] + [b, S]S \big) + BK . $$ {#eq:siec-ba}

*Tích $AB$.* Cũng phép tính ấy với $-b$ thay cho $b$ cho
$$ (aI + bS)(aI - bS) = (a^2 - b^2)I + b \big( -[a, S] + [b, S]S \big) . $$
Ở đây hàm $e$ đứng giữa hai nhân tử. Ta có $(aI + bS)e = e(aI + bS) - b[e, S]$. Vậy
$$ AB - I = eb \big( -[a, S] + [b, S]S \big) - b[e, S](aI - bS) + KB . $$ {#eq:siec-ab}

Theo @lem:siec-commutator và @prop:fred-ideal, mọi số hạng ở vế phải của @eq:siec-ba và @eq:siec-ab đều là compact. Vậy $B$ là một toán tử chính quy hóa, và $A$ là một toán tử Fredholm. Một ảnh có đối chiều hữu hạn thì đóng (@lem:fred-closed-range). Toán tử $K$ là compact, nên $aI + bS$ và $A$ có cùng chỉ số theo @thm:fred-index-stable.
:::

Với các hằng số $a$ và $b$, mọi hoán tử đều bằng 0, và với $K = 0$, ta được lại $BA = AB = I$. Trong trường hợp tổng quát, vẫn còn lại một phần compact (@fig:siec-regularizer).

::: figure fig:siec-regularizer {fig=n24-siec-regularizer width=0.72}
Toán tử $A$ và toán tử chính quy hóa $B$ của nó. Đi rồi quay về không cho toán tử đồng nhất: vẫn còn lại một phần compact $K_1$.
:::

Bây giờ phương trình $A\varphi = f$ cho một phương trình loại hai với một toán tử compact,
$$ \varphi + K_1\varphi = Bf , \qquad K_1 = BA - I . $$ {#eq:siec-second-kind}
Đây là công dụng chính của phương pháp: mỗi nghiệm của phương trình kỳ dị là nghiệm của một phương trình kiểu Fredholm.

::: example ex:siec-regularizer (Hệ số bậc nhất trên đường tròn)
Cho $\Gamma$ là đường tròn đơn vị, $a(t) = 1 + t$ và $b(t) = 1 - t$. Khi đó $a + b = 2$ và $a - b = 2t$, nên $a^2 - b^2 = 4t$ không có không điểm trên $\Gamma$. Ta tính hoán tử với $t$ trên các lũy thừa $\tau^n$ theo @eq:plem-circle. Với $n \ge 0$ và với $n \le -2$, các hàm $\tau^n$ và $\tau^{n+1}$ ứng với cùng một dấu, và $[t, S]\tau^n = 0$. Với $n = -1$, ta được $t \cdot \big( -\frac1t \big) - S1 = -2$. Vậy
$$ [t, S]\varphi = -2\varphi_{-1} , $$ {#eq:siec-commutator-t}
trong đó $\varphi_n$ là hệ số của $t^n$ trong chuỗi Fourier $\varphi = \sum_n \varphi_n t^n$. Hoán tử này có hạng 1. Ở đây $[a, S]\varphi = -2\varphi_{-1}$ và $[b, S]\varphi = 2\varphi_{-1}$. Vì $(S\varphi)_{-1} = -\varphi_{-1}$, công thức @eq:siec-ba cho
$$ BA\varphi = \varphi + \frac{1 - t}{4t} \, (-2\varphi_{-1} - 2\varphi_{-1}) = \varphi + \varphi_{-1} \Big( 1 - \frac1t \Big) . $$ {#eq:siec-ba-example}
Vậy $A\varphi = 0$ chỉ có thể xảy ra với các bội của $1 - \frac1t$. Trong mục tiếp theo, ta thấy rằng $1 - \frac1t$ là một nghiệm.
:::

::: pitfall pit:siec-back (Chiều ngược lại)
Mỗi nghiệm của $A\varphi = f$ là nghiệm của @eq:siec-second-kind, nhưng điều ngược lại có thể sai. Trong ví dụ, lấy $b(t) = t - 1$ thay cho $1 - t$, tức là $A = (1 + t)I - (1 - t)S$. Cũng phép tính ấy cho $BA\varphi = \varphi$ với mọi $\varphi$. Vậy với $f = 1$, phương trình $BA\varphi = Bf$ có nghiệm duy nhất
$$ \varphi = Bf = \frac{1}{4t} \big( (1 + t) + (1 - t)S \big) 1 = \frac{1}{2t} . $$
Nhưng $A \big( \frac{1}{2t} \big) = \frac{1 + t}{2t} + \frac{1 - t}{2t} = \frac1t \ne 1$. Phương trình $A\varphi = 1$ không có nghiệm. Toán tử chính quy hóa $B$ có hạt nhân khác $0$, và phép nhân với $B$ đã làm mất một phần của phương trình.
:::

Định lý không cho biết số chiều của hạt nhân hay của không gian thương theo ảnh. Định lý chỉ nói rằng cả hai đều hữu hạn. Mục tiếp theo cho thấy $f$ phải thỏa mãn những điều kiện nào.

::: check chk:siec-regularizer
1. Tìm $[a, S]$ nếu $a$ là một hằng số.
2. Cho $a = 0$ và $b(t) = t$ trên đường tròn đơn vị. @thm:siec-fredholm cho $B$ nào với $A = bS$, và $BA$ là gì?
3. Ở chỗ nào trong chứng minh của @thm:siec-fredholm, ta dùng việc $a^2 - b^2$ không có không điểm?
:::

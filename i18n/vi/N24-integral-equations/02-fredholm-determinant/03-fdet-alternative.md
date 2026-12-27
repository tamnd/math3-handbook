---
title: "Nhân kỳ dị yếu và định lý luân phiên"
source: content/N24-integral-equations/02-fredholm-determinant/03-fdet-alternative.md
source_hash: "d2801ca9"
translator: agent
reviewed_by: ""
---

Các nhân của lý thuyết thế vị không liên tục. Trên một đường cong ta gặp $\log|x - y|$, và trên một mặt ta gặp $\frac{1}{|x - y|}$. Ta chưa có định thức cho phương trình, nhưng một định lý đếm được các nghiệm của nó. Ta chứng minh định lý này cùng lúc cho các đoạn, các đường cong và các mặt.

Trong suốt mục này, $X$ là một không gian mêtric compact với một độ đo Borel hữu hạn sao cho mỗi tập mở khác rỗng có độ đo dương. Ta viết $|x - y|$ cho khoảng cách và $dy$ cho độ đo. Ta cũng giả sử rằng có các số $c, d > 0$ với
$$ \text{độ đo của } \{ y : |x - y| < \rho \} \le c \, \rho^d \qquad \text{với mọi } x \in X , \; \rho > 0 . $$ {#eq:fdet-balls}
Với một đoạn, $d = 1$. Với một đường cong kín trơn và độ dài cung của nó, $d = 1$, còn với một mặt kín trơn và diện tích của nó, $d = 2$. Theo @eq:fdet-balls, mỗi điểm có độ đo 0.

::: definition def:fdet-weak (Nhân kỳ dị yếu)
Một hàm $k(x, y)$, xác định và liên tục với $x \ne y$ trong $X$, là một **nhân kỳ dị yếu** nếu có các số $M$ và $0 \le \alpha < d$ với $|k(x, y)| \le \dfrac{M}{|x - y|^\alpha}$ khi $x \ne y$. Ta gọi $\alpha$ là một số mũ của $k$. **Nhân chuyển vị** là $k^{\mathsf T}(x, y) = k(y, x)$. Các toán tử là
$$ (Ku)(x) = \int_X k(x, y) \, u(y) \, dy , \qquad (K^{\mathsf T}u)(x) = \int_X k(y, x) \, u(y) \, dy . $$
:::

Một nhân liên tục có số mũ $0$, và $k^{\mathsf T}$ có cùng các số mũ với $k$. Lôgarit $\log|x - y|$ nhận mỗi số $\alpha > 0$ làm số mũ. Với các phương trình Volterra, @def:volt-weak có cùng ý tưởng, với số mũ $\alpha = 1 - \beta$ trên một đoạn.

Một ước lượng làm phần lớn công việc. Với $0 \le \alpha < d$, có một hằng số $C$ với
$$ \int_{|x - y| < r} \frac{dy}{|x - y|^\alpha} \le C \, r^{d - \alpha} \qquad \text{với mọi } x \in X , \; r > 0 . $$ {#eq:fdet-ball-integral}
Để chứng minh, ta chia hình cầu thành các lớp vỏ $2^{-j-1} r \le |x - y| < 2^{-j} r$, $j \ge 0$. Theo @eq:fdet-balls, lớp vỏ thứ $j$ cho nhiều nhất $(2^{-j-1}r)^{-\alpha} \, c \, (2^{-j} r)^d = 2^\alpha c \, r^{d - \alpha} \, 2^{-j(d - \alpha)}$. Tổng theo $j$ là một chuỗi hình học, và chuỗi này hội tụ vì $\alpha < d$.

::: theorem thm:fdet-weak-compact (Nhân kỳ dị yếu cho toán tử compact) {lean="none: Mathlib không có lý thuyết về toán tử tích phân với nhân kỳ dị yếu"}
Cho $k$ là một nhân kỳ dị yếu trên $X$. Khi đó $K$ là một toán tử compact trên $C(X)$ và trên $L^2(X)$.
:::

::: proof
Đặt $\varphi(t) = 0$ với $t \le 1$, $\varphi(t) = t - 1$ với $1 \le t \le 2$, và $\varphi(t) = 1$ với $t \ge 2$. Đặt $k_n(x, y) = \varphi(n|x - y|) \, k(x, y)$ với $x \ne y$ và $k_n(x, x) = 0$. Khi đó $k_n$ liên tục trên $X \times X$, vì $k_n$ bằng 0 ở gần đường chéo. Theo @eq:fdet-ball-integral,
$$ \int_X |k - k_n|(x, y) \, dy \le \int_{|x - y| < 2/n} \frac{M \, dy}{|x - y|^\alpha} \le \varepsilon_n := MC \Big( \frac 2n \Big)^{d - \alpha} \to 0 , $$ {#eq:fdet-cutoff}
với mọi $x$, và cùng cận này đúng khi đổi chỗ $x$ và $y$.

*Toán tử $K_n$.* Hàm $k_n$ liên tục đều trên không gian compact $X \times X$. Gọi $V$ là độ đo của $X$. Với $u \in L^2(X)$, bất đẳng thức Cauchy-Schwarz cho
$$ |K_n u(x)| \le \max |k_n| \, V^{1/2} \lVert u \rVert_2 , \qquad |K_n u(x) - K_n u(x')| \le \max_y |k_n(x, y) - k_n(x', y)| \, V^{1/2} \lVert u \rVert_2 . $$
Vậy $K_n$ biến hình cầu đơn vị của $L^2(X)$ thành một tập bị chặn và đồng liên tục trong $C(X)$. Theo @thm:asc-arzela-ascoli, $K_n : L^2(X) \to C(X)$ là compact. Phép nhúng $C(X) \to L^2(X)$ bị chặn, nên $K_n$ compact trên $C(X)$ và trên $L^2(X)$.

*Giới hạn.* Trên $C(X)$ ta có $\sup_x |Ku - K_n u| \le \varepsilon_n \sup |u|$ theo @eq:fdet-cutoff. Vậy $Ku$ là một giới hạn đều của các hàm liên tục, và $K_n \to K$ theo chuẩn của các toán tử trên $C(X)$. Trên $L^2(X)$, phép thử Schur (@prop:bop-schur, với cả hai trọng số bằng 1) cho $\lVert K - K_n \rVert \le \varepsilon_n$. Theo @prop:fred-ideal, một giới hạn theo chuẩn của các toán tử compact là compact.
:::

## Lũy thừa của toán tử

Bổ đề tiếp theo nói rằng bình phương của một toán tử có một nhân tốt hơn, và rằng một lũy thừa nào đó có một nhân bị chặn.

::: lemma lem:fdet-composition (Hợp thành) {lean="none: Mathlib không có lý thuyết về toán tử tích phân với nhân kỳ dị yếu"}
Cho $h$ và $k$ là các nhân kỳ dị yếu với các số mũ $\alpha$ và $\beta$. Khi đó $HK$ có nhân $l(x, y) = \int_X h(x, z) \, k(z, y) \, dz$. Đây là một nhân kỳ dị yếu, và nhân này có số mũ
$$ \gamma = \alpha + \beta - d \ \text{ nếu } \alpha + \beta > d , \qquad \gamma = 0 \ \text{ nếu } \alpha + \beta < d , \qquad \text{mỗi } \gamma \in (0, d) \ \text{ nếu } \alpha + \beta = d . $$
:::

::: proof
*Cận.* Cho $x \ne y$, $r = |x - y|$, và gọi $R$ là đường kính của $X$. Nếu $\alpha + \beta = d$, hãy tăng $\beta$ thêm một $\varepsilon$ nhỏ. Ta được phép làm như vậy, vì $|z - y|^{-\beta} \le R^\varepsilon |z - y|^{-\beta - \varepsilon}$, và cách này đưa về trường hợp thứ nhất với $\gamma = \varepsilon$. Vậy ta giả sử $\alpha + \beta \ne d$. Ta cần một cận cho $\int |x - z|^{-\alpha} |z - y|^{-\beta} dz$.

- Ở những chỗ có $|x - z| < \frac r2$, ta có $|z - y| > \frac r2$. Theo @eq:fdet-ball-integral, phần này không vượt quá $(\frac r2)^{-\beta} \, C (\frac r2)^{d - \alpha} = C (\frac r2)^{d - \alpha - \beta}$. Phần có $|z - y| < \frac r2$ có một cận cùng dạng.
- Ở những chỗ mà cả hai khoảng cách ít nhất là $\frac r2$, ta có $|x - z| \le r + |z - y| \le 3|z - y|$. Vậy hàm dưới dấu tích phân không vượt quá $3^\beta |x - z|^{-\alpha - \beta}$. Với $\alpha + \beta < d$, tích phân của hàm này trên $X$ bị chặn theo @eq:fdet-ball-integral. Với $\alpha + \beta > d$, ta dùng các lớp vỏ $2^j \frac r2 \le |x - z| < 2^{j+1} \frac r2$, $j \ge 0$. Chúng cho nhiều nhất $\sum_j (2^j \frac r2)^{-\alpha - \beta} \, c \, (2^{j+1} \frac r2)^d = C' \, r^{d - \alpha - \beta}$, một chuỗi hình học với công bội $2^{d - \alpha - \beta} < 1$.

Với $\alpha + \beta < d$, mọi phần đều bị chặn, vì $r \le R$. Đó là cận với $\gamma$.

*Tính liên tục.* Đặt $l_n(x, y) = \int h_n(x, z) \, k_n(z, y) \, dz$ với các nhân $h_n, k_n$ được cắt cụt như trong chứng minh trước. Các nhân này liên tục đều, nên $l_n$ liên tục. Cho $|x - y| \ge \delta$ và $\frac 2n < \frac \delta2$. Hàm $hk - h_n k_n$ bằng 0, trừ ở những chỗ có $|x - z| < \frac2n$ hoặc $|z - y| < \frac2n$. Trên tập thứ nhất, $|z - y| > \frac \delta2$, nên theo @eq:fdet-cutoff, tích phân của hàm này không vượt quá một hằng số nhân với $(\frac\delta2)^{-\beta} (\frac2n)^{d - \alpha}$. Tập thứ hai cũng tương tự. Vậy $l_n \to l$ đều với $|x - y| \ge \delta$, và $l$ liên tục ở ngoài đường chéo.

*Toán tử.* Cho $u \in L^2(X)$. Các nhân $|h|, |k|$ cho các toán tử bị chặn trên $L^2(X)$, nên $\iint |h(x, z)| |k(z, y)| |u(y)| \, dy \, dz < \infty$ với hầu khắp $x$. Định lý Fubini cho $HKu(x) = \int l(x, y) u(y) \, dy$ với các $x$ này.
:::

::: example ex:fdet-half-power (Các số mũ có tổng bằng $d$)
Trên $[0, 1]$, cho $k(x, y) = |x - y|^{-1/2}$. Ở đây $\alpha + \beta = 1 = d$. Với $x < y$ và $\delta = y - x$, phần của $l$ trên $x < z < y$ là $\int_0^\delta \frac{ds}{\sqrt{s(\delta - s)}} = \pi$. Phần trên $z < x$ là $\int_0^x \frac{ds}{\sqrt{s(s + \delta)}} = 2 \operatorname{arsinh} \sqrt{x/\delta}$, và phần trên $z > y$ cũng tương tự. Vậy
$$ l(x, y) = \pi + 2 \operatorname{arsinh} \sqrt{\frac{x}{y - x}} + 2 \operatorname{arsinh} \sqrt{\frac{1 - y}{y - x}} \qquad (x < y) . $$
Nhân này không bị chặn, nhưng chỉ tăng như một lôgarit (@fig:fdet-weak). Nhân của $K^3$ bị chặn.
:::

::: figure fig:fdet-weak {fig=n24-fdet-weak width=0.8}
Nhân $|x - y|^{-1/2}$ trên $[0, 1]$ (nét đứt) và nhân $l(x, y)$ của bình phương của toán tử tương ứng (nét liền), với $x = 0.4$. Cả hai đều bằng vô cùng tại $y = x$. Nhân thứ nhất tăng như một lũy thừa, còn nhân thứ hai tăng như $2 \log \frac{1}{|x - y|}$.
:::

::: lemma lem:fdet-regularity (Nghiệm trong $L^2$ là liên tục) {lean="none: Mathlib không có lý thuyết về toán tử tích phân với nhân kỳ dị yếu"}
Cho $k$ là một nhân kỳ dị yếu trên $X$.

1. Có một số $m \geq 1$ sao cho $K^m$ có một nhân bị chặn, và $K^m$ ánh xạ $L^2(X)$ vào $C(X)$.
2. Nếu $u \in L^2(X)$, $g \in C(X)$ và $u - Ku = g$ hầu khắp nơi, thì hầu khắp nơi $u$ bằng một hàm liên tục.
:::

::: proof
Cho $\alpha$ là một số mũ của $k$. Theo @lem:fdet-composition, chừng nào số mũ $\alpha_j$ của $K^j$ còn lớn hơn $d - \alpha$, toán tử $K^{j+1}$ có số mũ $\alpha_{j+1} = \alpha_j - (d - \alpha)$. Mỗi lần, số mũ giảm đi cùng một lượng dương. Vậy sau một số bước, số mũ nhỏ hơn hoặc bằng $d - \alpha$. Dấu bằng chỉ xảy ra nếu $\alpha = \frac{jd}{j + 1}$ với một số nguyên $j \ge 1$ nào đó. Các số này tăng dần tới $d$, và với mỗi số nhỏ hơn $d$, chỉ có hữu hạn số trong chúng nhỏ hơn số ấy. Vậy một $\alpha < d$ lớn hơn một chút sẽ tránh được tất cả các số này. Số ấy lại là một số mũ của $k$, như trong chứng minh trước. Khi đó lũy thừa tiếp theo có số mũ 0, và nhân của nó bị chặn.

Gọi $l$ là nhân bị chặn này của $K^m$, với $|l| \le M'$, và gọi $l_n$ là nhân có được khi cắt cụt $l$. Với $u \in L^2(X)$,
$$ \Big| \int (l - l_n)(x, y) \, u(y) \, dy \Big| \le M' \int_{|x - y| < 2/n} |u| \, dy \le M' \, c^{1/2} \Big( \frac2n \Big)^{d/2} \lVert u \rVert_2 , $$
theo bất đẳng thức Cauchy-Schwarz và @eq:fdet-balls. Vậy $K^m u$ là một giới hạn đều của các hàm liên tục, và phần 1 được chứng minh. Với phần 2, thay $u = g + Ku$ vào chính nó $m - 1$ lần. Ta được $u = g + Kg + \dots + K^{m-1}g + K^m u$. Mọi số hạng ở vế phải đều liên tục, theo @thm:fdet-weak-compact và phần 1.
:::

## Định lý luân phiên

Một ma trận $A$ và ma trận chuyển vị của nó có cùng hạng, và $Ax = b$ giải được khi và chỉ khi $b^{\mathsf T} v = 0$ với mọi $v$ thỏa mãn $A^{\mathsf T}v = 0$. Điều tương tự đúng với các phương trình tích phân. Phép ghép cặp là $\int uv$, không có liên hợp phức, và theo định lý Fubini,
$$ \int_X (Ku) \, v \, dx = \int_X u \, (K^{\mathsf T}v) \, dx \qquad \text{với } u, v \in L^2(X) . $$ {#eq:fdet-transpose}

::: theorem thm:fdet-alternative (Định lý luân phiên Fredholm với nhân chuyển vị) {lean="none: Mathlib có định lý luân phiên cho toán tử compact nhưng không có toán tử tích phân và nhân chuyển vị của chúng"}
Cho $k$ là một nhân kỳ dị yếu trên $X$.

1. Các nghiệm $u \in C(X)$ của $u = Ku$ và các nghiệm $v \in C(X)$ của $v = K^{\mathsf T}v$ tạo thành hai không gian có cùng một số chiều hữu hạn.
2. Với $g \in C(X)$, phương trình $u - Ku = g$ có một nghiệm $u \in C(X)$ khi và chỉ khi $\int_X g v \, dx = 0$ với mỗi $v \in C(X)$ thỏa mãn $v = K^{\mathsf T}v$.
3. Nếu $u = Ku$ chỉ có nghiệm $0$ trong $C(X)$, thì $u - Ku = g$ có đúng một nghiệm với mỗi $g \in C(X)$, và $(I - K)^{-1}$ là một toán tử bị chặn trên $C(X)$.

Ba khẳng định này cũng đúng khi thay $C(X)$ bằng $L^2(X)$, và hai không gian của phần 1 không thay đổi.
:::

::: proof
*Trong $L^2(X)$.* Với $v \in L^2(X)$, đặt $f_v(u) = \int uv$. Theo @thm:hilb-riesz-frechet, áp dụng với $\bar v$, ánh xạ tuyến tính $v \mapsto f_v$ là một song ánh từ $L^2(X)$ lên không gian đối ngẫu của nó. Toán tử đối ngẫu $K'$ được định nghĩa bởi $(K'f)(u) = f(Ku)$, và @eq:fdet-transpose nói rằng $K' f_v = f_{K^{\mathsf T}v}$. Vậy $f_v = K' f_v$ khi và chỉ khi $v = K^{\mathsf T}v$. Toán tử $K$ compact theo @thm:fdet-weak-compact. Vậy @thm:fred-alternative với $z = 1$ cho hai số chiều bằng nhau và cho phần 3, còn @prop:fred-solvability cho phần 2.

*Từ $L^2(X)$ sang $C(X)$.* Cả hai nhân $k$ và $k^{\mathsf T}$ đều kỳ dị yếu. Theo @lem:fdet-regularity với $g = 0$, mỗi nghiệm của $u = Ku$ hoặc $v = K^{\mathsf T}v$ trong $L^2(X)$ có một đại diện liên tục. Đại diện này là duy nhất, vì hai hàm liên tục khác nhau tại một điểm thì khác nhau trên một tập mở khác rỗng, và tập này có độ đo dương. Vì cùng lý do ấy, một hàm liên tục $u$ với $u = Ku$ hầu khắp nơi thỏa mãn đẳng thức này tại mọi điểm. Vậy các không gian trong $L^2(X)$ và trong $C(X)$ là một, và ta được phần 1.

Cho $g \in C(X)$. Nếu $u - Ku = g$ có một nghiệm trong $L^2(X)$, thì nghiệm này liên tục theo @lem:fdet-regularity. Vậy phần 2 cho $C(X)$ suy ra từ phần 2 cho $L^2(X)$. Phần 3 là @thm:fred-alternative cho toán tử compact $K$ trên $C(X)$.
:::

Với $\lambda k$ thay cho $k$, ta được định lý cho $u - \lambda K u = g$. Khi đó phương trình chuyển vị là $v = \lambda K^{\mathsf T}v$ với cùng số $\lambda$, kể cả khi $\lambda$ không là số thực.

::: pitfall pit:fdet-transpose-adjoint (Chuyển vị không phải là liên hợp)
Trong N7, điều kiện để có nghiệm trong một không gian Hilbert dùng $T^*$ và $\langle h, y \rangle = 0$. Toán tử liên hợp của $K$ có nhân $\overline{k(y, x)}$, và tích trong cũng có một liên hợp phức. Hai liên hợp phức này triệt tiêu nhau. Với các nhân phức, trộn lẫn hai dạng là sai, chẳng hạn khi dùng nhân $\overline{k(y, x)}$ với phép ghép cặp $\int gv$.
:::

::: example ex:fdet-alternative (Một điều kiện)
Trên $[0, 1]$, cho $k(x, y) = 2x$. Phương trình $v = K^{\mathsf T}v$ là $v(x) = \int_0^1 2y \, v(y) \, dy$, nên $v$ là một hằng số, và mỗi hằng số là một nghiệm. Theo @thm:fdet-alternative, phương trình $u(x) - 2x \int_0^1 u(y) \, dy = g(x)$ giải được khi và chỉ khi $\int_0^1 g = 0$. Các nghiệm của $u = Ku$ là các bội của $x$, nên với các hàm $g$ như vậy, các nghiệm là $g(x) + Cx$ với hằng số $C$ tùy ý. Hai không gian có cùng số chiều 1, nhưng không gồm cùng các hàm.
:::

::: check chk:fdet-alternative
1. Cho $X$ là mặt cầu đơn vị trong $\mathbb{R}^3$ với diện tích của nó. Một chỏm cầu $\{ y : |x - y| < \rho \}$ có diện tích $\pi \rho^2$ với $\rho \le 2$. Với những $\alpha$ nào thì $|x - y|^{-\alpha}$ là một nhân kỳ dị yếu? Tính $\int_X \frac{dy}{|x - y|}$.
2. Một nhân trên một mặt ($d = 2$) có số mũ $\alpha = 1.5$. Theo @lem:fdet-composition, các toán tử $K^2, K^3, K^4$ có những số mũ nào?
3. Cho $k$ là nhân thực với $k(x, y) = k(y, x)$. Phát biểu điều kiện để $u - Ku = g$ giải được mà không dùng từ “chuyển vị”.
:::

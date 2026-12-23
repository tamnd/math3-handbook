---
title: "Một hàm liên tục không có đạo hàm"
source: content/N8-fourier-analysis/04-series-at-work/07-fwrk-nowhere.md
source_hash: "423ee51e"
translator: agent
reviewed_by: ""
---

N3 đã định nghĩa hàm Weierstrass $W(x) = \sum_{k \ge 0} a^k \cos(b^k \pi x)$, với $0 < a < 1$ và $b > 1$ (@def:baire-weierstrass-function). Theo cách của Weierstrass, N3 đã chứng minh rằng $W$ không có đạo hàm tại điểm nào khi $b$ là một số nguyên lẻ và $ab > 1 + \frac{3\pi}{2}$ (@prop:baire-weierstrass-function). N3 cũng chứng minh bằng định lý Baire rằng hầu hết các hàm liên tục đều không có đạo hàm (@thm:baire-nowhere-differentiable). Mục này chứng minh kết quả với mọi số nguyên $b \ge 2$ và mọi $ab > 1$, bằng cách đọc các hệ số Fourier của $W$ theo từng khối một.

## Các trung bình trễ

Các trung bình Fejér làm giảm mọi hệ số trừ $\hat f(0)$. Một trung bình trễ giữ nguyên chính xác các hệ số thấp.

::: definition def:fwrk-vallee-poussin (Nhân de la Vallée Poussin)
Với $N \ge 0$, ta gọi $T_N = 2 F_{2N+1} - F_N$ là **nhân de la Vallée Poussin**, trong đó $F_N$ là nhân Fejér.
:::

::: lean def:fwrk-vallee-poussin
:::

Theo phần 2 của @prop:fejr-fejer-formula, các hệ số của $T_N$ là
$$ \hat T_N(n) = \begin{cases} 1 & |n| \le N + 1 , \\ 2 - \frac{|n|}{N + 1} & N + 1 \le |n| \le 2N + 2 , \\ 0 & |n| \ge 2N + 2 . \end{cases} $$ {#eq:fwrk-vallee-poussin}
Vậy $T_N * f = 2 \sigma_{2N+1} f - \sigma_N f$, chính là trung bình của các tổng riêng $S_k f$ với $N + 1 \le k \le 2N + 1$. Trung bình này bắt đầu muộn, do đó có tên là trung bình trễ. @exr:fejr-vallee-poussin đã chỉ ra rằng $(T_N)$ là một dãy nhân tốt với cận $A = 3$, mặc dù $T_N$ nhận giá trị âm. @fig:fwrk-vallee-poussin so sánh $T_5$ với $F_5$ và với nhân Dirichlet $D_5$.

::: figure fig:fwrk-vallee-poussin {fig=n8-fwrk-vallee-poussin panels=2 width=1.0}
(a)~Các nhân $T_5$ (nét liền), $F_5$ (nét đứt) và $D_5$ (nét chấm) trên $[-\pi, \pi]$, với các đỉnh $T_5(0) = 18$, $F_5(0) = 6$ và $D_5(0) = 11$. (b)~Các hệ số của chúng theo $n$. Các hệ số của $T_5$ bằng $1$ khi $|n| \le 6$ và giảm tuyến tính về $0$ tại $|n| = 12$.
:::

Ước lượng tiếp theo nói rằng các trung bình trễ nhìn thấy đạo hàm của $f$ tại một điểm, sai khác một thừa số $\log N$.

::: proposition prop:fwrk-vallee-poussin (Các trung bình trễ tại một điểm khả vi) {lean="none: Mathlib has no de la Vallée Poussin kernel"}
Cho $f$ liên tục trên $\mathbb{T}$ và khả vi tại $\theta_0$. Tồn tại một hằng số $C$ sao cho với mọi $N \ge 0$
$$ |(T_N * f)(\theta_0) - f(\theta_0)| \le C \, \frac{\log(N + 2)}{N + 1} , \qquad |(T_N * f)'(\theta_0)| \le C \log(N + 2) . $$
:::

::: proof
Các tỉ sai phân $(f(\theta_0 - t) - f(\theta_0))/t$ có giới hạn khi $t \to 0$, nên chúng bị chặn khi $0 < |t| \le \delta$, với một $\delta > 0$ nào đó. Khi $\delta \le |t| \le \pi$, chúng không vượt quá $2 \max |f| / \delta$. Vậy tồn tại $K$ với $|f(\theta_0 - t) - f(\theta_0)| \le K |t|$ khi $|t| \le \pi$.

Cận thứ nhất. Theo tính chất 1 của @def:fejr-good-kernel cho $T_N$,
$$ (T_N * f)(\theta_0) - f(\theta_0) = \frac{1}{2\pi} \int_{-\pi}^{\pi} T_N(t) \big( f(\theta_0 - t) - f(\theta_0) \big) \, dt , $$
nên giá trị tuyệt đối của nó không vượt quá $K$ nhân với $\frac{1}{2\pi} \int |t| \, |T_N(t)| \, dt \le 2 m_{2N+1} + m_N$, trong đó $m_M = \frac{1}{2\pi} \int_{-\pi}^{\pi} |t| F_M(t) \, dt$. Tách tại $|t| = \frac{1}{M + 1}$ và dùng phần 4 của @prop:fejr-fejer-formula, $F_M \le M + 1$ và $F_M(t) \le \pi^2/((M + 1) t^2)$:
$$ m_M \le \frac{1}{\pi} \Big( \int_0^{1/(M+1)} (M + 1) t \, dt + \int_{1/(M+1)}^{\pi} \frac{\pi^2}{(M + 1) t} \, dt \Big) = \frac{1}{\pi (M + 1)} \Big( \frac12 + \pi^2 \log\big( \pi (M + 1) \big) \Big) . $$
Với $M = N$ và $M = 2N + 1$, điều này cho cận thứ nhất.

Cận thứ hai. Nhân $T_N$ là một đa thức lượng giác, nên ta có thể lấy đạo hàm $(T_N * f)(\theta) = \frac{1}{2\pi} \int T_N(\theta - \varphi) f(\varphi) \, d\varphi$ dưới dấu tích phân. Vì $T_N'$ có chu kỳ $2\pi$, tích phân của nó bằng $0$, và
$$ (T_N * f)'(\theta_0) = \frac{1}{2\pi} \int_{-\pi}^{\pi} T_N'(t) \big( f(\theta_0 - t) - f(\theta_0) \big) \, dt . $$
Vậy $|(T_N * f)'(\theta_0)| \le K (2 p_{2N+1} + p_N)$, trong đó $p_M = \frac{1}{2\pi} \int_{-\pi}^{\pi} |t| \, |F_M'(t)| \, dt$. Theo phần 2 của @prop:fejr-fejer-formula, $|F_M'| \le \sum_{|n| \le M} |n| = M (M + 1)$. Lấy đạo hàm phần 3 của @prop:fejr-fejer-formula, với $s = \sin\frac t2$ và $S = \sin\frac{(M + 1) t}{2}$,
$$ F_M'(t) = \frac{S \cos\frac{(M+1)t}{2}}{s^2} - \frac{S^2 \cos\frac t2}{(M + 1) s^3} , \qquad |F_M'(t)| \le \frac{1}{s^2} + \frac{1}{(M + 1) |s|^3} . $$
Khi $|t| \le \pi$ ta có $|s| \ge |t|/\pi$, và khi $|t| \ge \frac{1}{M + 1}$ ta còn có $\frac{1}{(M + 1)|t|} \le 1$. Vậy ở đó $|F_M'(t)| \le (\pi^2 + \pi^3)/t^2 \le 2\pi^3/t^2$. Tách tại $|t| = \frac{1}{M+1}$ như trước,
$$ p_M \le \frac{1}{\pi} \Big( \int_0^{1/(M+1)} M (M + 1) t \, dt + \int_{1/(M+1)}^{\pi} \frac{2\pi^3}{t} \, dt \Big) \le \frac{1}{2\pi} + 2\pi^2 \log\big( \pi (M + 1) \big) . $$
Với $M = N$ và $M = 2N + 1$, điều này cho cận thứ hai.
:::

## Định lý

Đặt $g(\theta) = W(\theta/\pi) = \sum_{k \ge 0} a^k \cos(b^k \theta)$. Khi $b$ là số nguyên, $g$ có chu kỳ $2\pi$, và $W$ có đạo hàm tại $x$ đúng khi $g$ có đạo hàm tại $\pi x$.

::: theorem thm:fwrk-nowhere (Các hàm không đâu khả vi) {lean="none: Mathlib has no Weierstrass function and no proof that it is nowhere differentiable"}
Cho $0 < a < 1$, cho $b \ge 2$ là một số nguyên, và giả sử $ab > 1$. Khi đó hàm Weierstrass $W$ không có đạo hàm hữu hạn tại điểm nào.
:::

::: proof
Giả sử $g$ có đạo hàm tại $\theta_0$. Gọi $s_n = \sum_{k=0}^{n} a^k \cos(b^k \theta)$ là các tổng riêng của chuỗi của $g$. Với $n \ge 0$, lấy $N = b^n - 1$. Theo @eq:fwrk-vallee-poussin, $\hat T_N(m) = 1$ khi $|m| \le b^n$ và $\hat T_N(m) = 0$ khi $|m| \ge 2b^n$. Vì $T_N * e^{im\theta} = \hat T_N(m) e^{im\theta}$ và $\hat T_N$ chẵn, $T_N * \cos(m \theta) = \hat T_N(m) \cos(m\theta)$. Chuỗi của $g$ hội tụ đều, nên ta có thể tích chập từng số hạng. Khi $k \le n$, tần số $b^k$ không vượt quá $b^n$, và khi $k \ge n + 1$ nó ít nhất là $b^{n+1} \ge 2 b^n$. Do đó
$$ T_{b^n - 1} * g = s_n . $$
Bây giờ @prop:fwrk-vallee-poussin với $N + 1 = b^n$ cho một hằng số $C$ với
$$ |s_n(\theta_0) - g(\theta_0)| \le C \, \frac{\log(b^n + 1)}{b^n} , \qquad |s_n'(\theta_0)| \le C \log(b^n + 1) . $$
Vì $\log(b^n + 1) \le n \log(2b)$ khi $n \ge 1$, tồn tại một hằng số $C_1$ với $|s_n(\theta_0) - g(\theta_0)| \le C_1 n b^{-n}$ và $|s_n'(\theta_0)| \le C_1 n$ với mọi $n \ge 1$. Hiệu của hai tổng riêng liên tiếp là một số hạng duy nhất:
$$ a^n \cos(b^n \theta_0) = s_n(\theta_0) - s_{n-1}(\theta_0) , \qquad -(ab)^n \sin(b^n \theta_0) = s_n'(\theta_0) - s_{n-1}'(\theta_0) . $$
Khi $n \ge 2$, đẳng thức thứ nhất cho $a^n |\cos(b^n \theta_0)| \le C_1 (n + b(n - 1)) b^{-n}$, nên $|\cos(b^n \theta_0)| \le C_1 (1 + b) n (ab)^{-n}$. Đẳng thức thứ hai cho $|\sin(b^n \theta_0)| \le 2 C_1 n (ab)^{-n}$. Vì $ab > 1$, cả hai tiến về $0$ khi $n \to \infty$, mâu thuẫn với $\cos^2 + \sin^2 = 1$.
:::

Chứng minh chỉ dùng hình dạng của các hệ số: chúng nằm trên các tần số thưa $b^k$, và $T_{b^n - 1}$ cắt chuỗi giữa hai tần số như vậy. Phương pháp này theo Stein và Shakarchi [@steinshakarchi2003a, Chapter 4]. Ví dụ $\sum 2^{-k} \cos(3^k \pi x)$ của N3, với $ab = \frac32$, nằm trong phạm vi định lý. @fig:fwrk-weierstrass vẽ nó cùng hai lần phóng to.

::: figure fig:fwrk-weierstrass {fig=n8-fwrk-weierstrass panels=3 width=1.0}
Hàm Weierstrass $W(x) = \sum_{k \ge 0} 2^{-k} \cos(3^k \pi x)$, lấy tổng đến $k = 14$. (a)~Trên $[-1, 1]$. (b)~Trên hộp có bề rộng $\frac29$ quanh $x = 0.3$ được đánh dấu trong (a). (c)~Trên hộp có bề rộng $\frac{2}{81}$ được đánh dấu trong (b). Chiều cao của ba khung nhìn là $4.00$, $1.52$ và $0.43$. Mỗi lần phóng to theo hệ số $9$ làm chiều cao giảm ít hơn $4$ lần, và đồ thị vẫn gồ ghề như trước.
:::

Khi $ab = 1$, cận $n (ab)^{-n} = n$ không còn tiến về $0$, và thừa số $\log N$ của @prop:fwrk-vallee-poussin làm định lý mất hiệu lực. Năm 1916, Hardy đã chứng minh bằng một lập luận tinh tế hơn rằng $W$ không có đạo hàm hữu hạn tại điểm nào với mọi số thực $b > 1$ thỏa $ab \ge 1$ [@hardy1916].

::: check chk:fwrk-nowhere
1. Tính $\hat T_2(n)$ với mọi $n$, và kiểm tra $T_2(0) = 2 F_5(0) - F_2(0)$.
2. Trong chứng minh của @thm:fwrk-nowhere, $T_{b^n - 1}$ nhân những hệ số nào với một số nằm ngặt giữa $0$ và $1$, và vì sao điều đó không quan trọng?
3. Khi $ab < 1$, chứng minh của @thm:fwrk-nowhere thất bại ở đâu, và N3 nói gì về điều xảy ra khi đó?
:::

---
title: "Nhân có kỳ dị"
source: content/N24-integral-equations/12-numerical-methods/06-nyst-logarithm.md
source_hash: "4f430aca"
translator: agent
reviewed_by: ""
---

Nếu $k(x, y)$ bằng vô cùng khi $x = y$, thì ma trận của @eq:nyst-system không có đường chéo. Lôgarit của thế vị lớp đơn, các nhân $(t - s)^{-\alpha}$ của Volterra và Abel, và điểm gãy của một đường cong đều cần một ý mới. Trong hai trường hợp đầu, ý đó là như nhau. Ta tách nhân thành một thừa số kỳ dị đã biết và một thừa số trơn. Sau đó ta chỉ thay thừa số trơn bằng một hàm đơn giản, và tính đúng tích phân của tích giữa hàm này và thừa số kỳ dị. Đó là **cầu phương theo tích**. Với một ẩn hàm không trơn tại một chỗ đã biết, ta dời các nút về phía chỗ đó.

## Các trọng số cho lôgarit

Lấy $2n$ nút $t_j = \frac{\pi j}{n}$, $0 \le j < 2n$. Số chẵn $2n$ thay cho $N$ của mục trước. Cho $\mathcal{T}_n$ là không gian sinh bởi $2n$ hàm 1, $\cos ms$, $\sin ms$ với $1 \le m < n$, và $\cos ns$. Hàm $\sin ns$ bằng 0 tại mọi nút, nên không có trong danh sách này.

::: proposition prop:nyst-log-weights (Cầu phương cho nhân lôgarit) {lean="none: thư viện không có chuỗi Fourier của lôgarit"}
Đặt
$$ R_j(t) = -\frac{2\pi}{n} \sum_{m=1}^{n-1} \frac{\cos m(t - t_j)}{m} - \frac{\pi}{n^2} \cos n(t - t_j) , \qquad 0 \le j < 2n . $$ {#eq:nyst-log-weights}

1. Với $f \in \mathcal{T}_n$ và mọi $t$,
$$ \int_0^{2\pi} \log \Big( 4 \sin^2 \frac{t - s}{2} \Big) f(s) \, ds = \sum_{j=0}^{2n-1} R_j(t) \, f(t_j) . $$ {#eq:nyst-log-rule}
Chỉ các hàm $R_j$ có tính chất này.
2. Với mọi $t$ và $n$, ta có $\sum_j |R_j(t)| \le \frac{2\pi^2}{\sqrt3} < 11.4$.
3. Tồn tại một hàm $\omega$ với $\omega(\delta) \to 0$ khi $\delta \to 0$ và $\sum_j |R_j(t) - R_j(t')| \le \omega(|t - t'|)$ với mọi $t$, $t'$ và $n$.
:::

::: proof
1. Hàm $L(s) = \frac{1}{2n} \big( 1 + 2 \sum_{m=1}^{n-1} \cos ms + \cos ns \big)$ thuộc $\mathcal{T}_n$. Tại một nút, $\cos nt_l = e^{int_l}$, nên $L(t_l)$ bằng $\frac{1}{2n}$ nhân với tổng của $2n$ số $e^{imt_l}$ với $-n < m \le n$. Giá trị này bằng 1 với $l = 0$ và bằng 0 tại các nút khác. Hàm $L(s - t_j)$ cũng thuộc $\mathcal{T}_n$, vì $\cos n(s - t_j) = (-1)^j \cos ns$. Vậy $f(s) = \sum_j f(t_j) L(s - t_j)$ với $f \in \mathcal{T}_n$, vì hai vế có cùng giá trị tại $2n$ nút và số chiều là $2n$. Theo @eq:siec-log-series và $\log(4 \sin^2 \frac u2) = 2 \log |2 \sin \frac u2|$, ta có
$$ \int_0^{2\pi} \log \Big( 4 \sin^2 \frac{t - s}{2} \Big) \, e^{ims} \, ds = -\frac{2\pi}{|m|} \, e^{imt} \quad (m \ne 0) , \qquad \int_0^{2\pi} \log \Big( 4 \sin^2 \frac{t - s}{2} \Big) \, ds = 0 . $$ {#eq:nyst-log-modes}
Ta áp dụng điều này cho $L(s - t_j)$. Kết quả đúng bằng $R_j(t)$, và từ đó ta có @eq:nyst-log-rule. Công thức với $f(s) = L(s - t_j)$ cũng cho thấy rằng không có các hàm nào khác thỏa mãn điều này.

2. Xét như một hàm của $j$, số $R_j(t)$ là một tổng các bội của $2n$ vectơ $e^{-imt_j}$ với $-n < m \le n$. Hệ số là $-\frac{\pi}{n|m|} e^{imt}$ với $0 < |m| < n$, bằng 0 với $m = 0$, và với $m = n$ là $-\frac{\pi}{n^2} \cos nt$. Các vectơ này trực giao, và bình phương chuẩn của chúng là $2n$. Vậy
$$ \sum_j |R_j(t)|^2 = 2n \Big( \sum_{0 < |m| < n} \frac{\pi^2}{n^2 m^2} + \frac{\pi^2}{n^4} \cos^2 nt \Big) \le \frac{2\pi^2}{n} \cdot 2 \sum_{m=1}^\infty \frac{1}{m^2} = \frac{2\pi^4}{3n} . $$
Theo bất đẳng thức Cauchy-Schwarz, $\big( \sum_j |R_j(t)| \big)^2 \le 2n \cdot \frac{2\pi^4}{3n} = \frac{4\pi^4}{3}$.

3. Tương tự, bình phương của $\sum_j |R_j(t) - R_j(t')|$ không vượt quá $8\pi^2 \sum_{m \ge 1} \frac{1}{m^2} \max_{\pm} |e^{\pm imt} - e^{\pm imt'}|^2 \le 8 \pi^2 \sum_{m \ge 1} \frac{\min(4, m^2 \delta^2)}{m^2}$ với $\delta = |t - t'|$. Chuỗi này hội tụ đều theo $\delta$, và mỗi số hạng tiến đến 0 khi $\delta \to 0$.
:::

Đây là **cầu phương cho nhân lôgarit**. Các trọng số này bắt nguồn từ E. Martensen và R. Kussmaul [@martensen1963; @kussmaul1969]. Chúng chỉ phụ thuộc vào $t - t_j$. Với $n = 2$ và $t = t_0$, chúng là $-\frac{5\pi}{4}$, $\frac\pi4$, $\frac{3\pi}{4}$ và $\frac\pi4$ (@exr:nyst-weights-four). Trong một chương trình, chỉ cần một vòng lặp để tính chúng:

```go file=examples/N24/nystrom/logarithm.go region=weight
sum := 0.0
for m := 1; m < n; m++ {
    sum += math.Cos(float64(m)*d) / float64(m)
}
N := float64(n)
return -2*math.Pi/N*sum - math.Pi/(N*N)*math.Cos(N*d)
```

Bây giờ cho một nhân có dạng
$$ k(t, s) = k_1(t, s) \, \log \Big( 4 \sin^2 \frac{t - s}{2} \Big) + k_2(t, s) $$ {#eq:nyst-log-kernel}
với các hàm $k_1$ và $k_2$ liên tục và có chu kỳ $2\pi$ theo cả hai biến. Ta dùng các trọng số mới cho số hạng thứ nhất và các trọng số bằng nhau cho số hạng thứ hai:
$$ (K_n u)(t) = \sum_{j=0}^{2n-1} \Big( R_j(t) \, k_1(t, t_j) + \frac\pi n \, k_2(t, t_j) \Big) \, u(t_j) . $$ {#eq:nyst-log-operator}

## Phương trình Symm

Toán tử $S_0$ của phương trình Symm có nhân $-\frac{1}{2\pi} \log |x - y|$. Như trong @sec:siec-logarithm, đặt $g(s) = \psi(\gamma(s)) |\gamma'(s)|$ và $F = f \circ \gamma$. Với hàm $q$ của @eq:siec-quotient, ta có $|\gamma(t) - \gamma(s)|^2 = 4 \sin^2 \frac{t - s}{2} \, |q(t, s)|^2$. Vậy $S_0 \psi = f$ là phương trình $\Lambda g + Bg = F$ với
$$ (\Lambda g)(t) = -\frac{1}{4\pi} \int_0^{2\pi} \log \Big( 4 \sin^2 \frac{t - s}{2} \Big) g(s) \, ds , \qquad (Bg)(t) = -\frac{1}{2\pi} \int_0^{2\pi} \log |q(t, s)| \, g(s) \, ds . $$ {#eq:nyst-symm-split}
@fig:nyst-log vẽ hai nhân này. Hàm $|q|$ không bao giờ bằng 0, và $|q(t, t)| = |\gamma'(t)|$. Nhân thứ hai trơn như $\gamma'$.

::: figure fig:nyst-log {fig=n24-nyst-log width=0.72}
Nhân $-\frac{1}{2\pi} \log |\gamma(1) - \gamma(s)|$ của phương trình Symm trên elip có các bán trục 2 và 1, theo $s$ (đường liền). Nhân này là tổng của $-\frac{1}{4\pi} \log(4 \sin^2 \frac{1 - s}{2})$ (đường nét đứt) và một hàm trơn (đường chấm). Phần thứ nhất có các trọng số riêng, và phần thứ hai có các trọng số bằng nhau.
:::

::: algorithm alg:nyst-symm (Phương trình Symm trên một đường cong kín)
Đầu vào: một đường cong trơn `c` có dung lượng khác 1, một số $n$ và một hàm $f$. Đầu ra: các số $g_j \approx \psi(\gamma(t_j)) |\gamma'(t_j)|$ tại $2n$ nút.

1. Lập ma trận với các phần tử $a_{ij} = -\frac{1}{4\pi} R_j(t_i) - \frac{1}{2n} \log |q(t_i, t_j)|$.
2. Giải $\sum_j a_{ij} g_j = f(\gamma(t_i))$.

Khi đó thế vị tại một điểm $x$ cách xa đường cong là $-\frac{1}{2n} \sum_j \log|x - \gamma(t_j)| \, g_j$.

```go file=examples/N24/nystrom/logarithm.go region=symm
q := c.Nodes(2 * n)
r := logWeights(n)
a := make([][]float64, 2*n)
for i := range a {
    a[i] = make([]float64, 2*n)
    for j := range a[i] {
        smooth := q.Speed[i]
        if i != j {
            s := math.Sin(math.Pi * float64(i-j) / float64(2*n))
            smooth = math.Hypot(q.X[i]-q.X[j], q.Y[i]-q.Y[j]) / math.Abs(2*s)
        }
        l := (i - j + 2*n) % (2 * n)
        a[i][j] = -r[l]/(4*math.Pi) - math.Log(smooth)/float64(2*n)
    }
}
```
:::

::: example ex:nyst-symm (Phương trình Symm trên elip)
Cho $\gamma(t) = (2 \cos t, \sin t)$ và $f = e^{x_1} \cos x_2$. Dung lượng là $\frac32$ (@ex:layr-capacity-ellipse). Ở đây ta biết nghiệm đúng. Với $\rho = \frac13$, ta có $|q(t, s)| = \frac32 |1 - \rho e^{i(t+s)}|$, và @eq:nyst-symm-split cho
$$ \cos mt \mapsto \frac{1 + \rho^m}{2m} \cos mt , \qquad \sin mt \mapsto \frac{1 - \rho^m}{2m} \sin mt , \qquad 1 \mapsto -\log \tfrac32 . $$ {#eq:nyst-symm-ellipse}
Vậy mỗi hệ số Fourier của $F$ được chia cho một số. Bảng cho sai số lớn nhất của $g$ tại các nút, trong đó $\max |g| = 12.4$, và sai số của thế vị tại $(.5, .3)$. Hai cột cuối cho các số điều kiện theo chuẩn cực đại. Ma trận loại hai là ma trận của $K - \frac12$ trên cùng các nút.

| $N = 2n$ | sai số của $g$ | sai số tại $(.5, .3)$ | số điều kiện, Symm | số điều kiện, loại hai |
| --- | --- | --- | --- | --- |
| 8 | $5.5 \cdot 10^{-1}$ | $8.4 \cdot 10^{-2}$ | 10.0 | 3.35 |
| 16 | $6.4 \cdot 10^{-4}$ | $2.6 \cdot 10^{-4}$ | 18.2 | 3.33 |
| 32 | $1.4 \cdot 10^{-11}$ | $2.6 \cdot 10^{-6}$ | 34.4 | 3.33 |
| 48 | $1.6 \cdot 10^{-13}$ | $5.4 \cdot 10^{-10}$ | 50.4 | 3.33 |

Số điều kiện của phương trình Symm vào khoảng $N + 2$.
:::

Vì sao phương pháp này hội tụ? Phương trình $\Lambda g + Bg = F$ thuộc loại một, còn @thm:nyst-anselone cần một phương trình loại hai. Chứng minh tách riêng toán tử $\Lambda$, một toán tử có dạng đường chéo đối với chuỗi Fourier. Toán tử ngược của $\Lambda$ nhân hệ số thứ $m$ với $2|m|$, và điều này tương ứng với một đạo hàm. Một nhân trơn có thể mất một đạo hàm mà vẫn trơn.

::: theorem thm:nyst-log-convergence (Sự hội tụ đối với các nhân lôgarit) {lean="none: thư viện không có công thức cầu phương cho phương trình tích phân"}
1. Cho $k_1$ và $k_2$ liên tục và có chu kỳ $2\pi$, cho $K$ có nhân @eq:nyst-log-kernel, và giả sử $u = Ku$ chỉ có nghiệm 0. Khi đó các toán tử $K_n$ của @eq:nyst-log-operator là compact chung trên không gian các hàm liên tục tuần hoàn, và $K_n u \to Ku$ với mỗi $u$. Vậy nghiệm của $u_n = g + K_n u_n$ hội tụ đến nghiệm của $u = g + Ku$ theo chuẩn cực đại.
2. Nếu $k_1$, $k_2$ và $g$ có đạo hàm mọi cấp, thì với mỗi $p$ tồn tại một số $C_p$ sao cho $\lVert u_n - u \rVert \le C_p \, n^{-p}$ với mọi $n$ đủ lớn.
3. Cho $\gamma$ và $f \circ \gamma$ có đạo hàm mọi cấp, và cho dung lượng của $\Gamma$ khác 1. Khi đó với mọi $n$ đủ lớn, hệ của @alg:nyst-symm có đúng một nghiệm, và với mỗi $p$ tồn tại một số $C_p$ sao cho $\max_j |g_j - \psi(\gamma(t_j)) |\gamma'(t_j)|| \le C_p \, n^{-p}$.
:::

::: proof
*Phần 1.* Đặt $c_0 = \int_0^{2\pi} |\log(4 \sin^2 \frac s2)| \, ds$. Với một hàm liên tục tuần hoàn $f$, gọi $E_n f(t)$ là hiệu hai vế của @eq:nyst-log-rule. Với một đa thức lượng giác, hiệu này bằng 0 khi $n$ đủ lớn. Theo phần 2 của @prop:nyst-log-weights, $|E_n f(t)| \le (c_0 + \frac{2\pi^2}{\sqrt3}) \lVert f - p \rVert$ với mỗi đa thức $p$ thỏa mãn $E_n p = 0$. Theo định lý Fejér (@thm:fejr-fejer), $p$ có thể gần $f$ tùy ý. Vậy $E_n f(t) \to 0$. Ta áp dụng điều này cho $f = k_1(t, \cdot) u$ và được $(K_n u)(t) \to (Ku)(t)$ với mỗi $t$. Các phần 2 và 3 của @prop:nyst-log-weights và tính liên tục đều của $k_1$ và $k_2$ cho thấy rằng các hàm $K_n u$ với $\lVert u \rVert \le 1$ bị chặn và đồng liên tục. Phần còn lại như trong chứng minh của @prop:nyst-collective, và sau đó ta áp dụng @thm:nyst-anselone.

*Phần 2, tính trơn.* Với $r \ge 0$, cho $H^r$ là không gian mọi hàm $v$ với $\sum_m (1 + m^2)^r |\hat v_m|^2 < \infty$. Ta chỉ ra rằng $K$ ánh xạ $H^r$ vào $H^{r+1}$. Khi đó $u = g + Ku$ thuộc $H^0 = L^2$, do đó thuộc $H^1$, thuộc $H^2$ và cứ thế tiếp tục, nên $u$ có đạo hàm mọi cấp. Với nhân trơn $k_2$, điều này đơn giản. Với số hạng kia, ta viết $k_1(t, s) = \sum_{l,m} \kappa_{lm} e^{ilt} e^{ims}$, trong đó các $\kappa_{lm}$ giảm nhanh hơn mọi lũy thừa của $|l| + |m|$. Toán tử với lôgarit là $-4\pi\Lambda$ với $\Lambda$ của @eq:nyst-symm-split, và ánh xạ $H^r$ vào $H^{r+1}$ theo @eq:nyst-log-modes. Phép nhân với $e^{ims}$ bị chặn trên $H^r$ với chuẩn không vượt quá $(2 (1 + m^2))^{r/2}$, vì $1 + (j + m)^2 \le 2 (1 + j^2)(1 + m^2)$. Vậy tổng theo $l$ và $m$ của các toán tử $-4\pi \kappa_{lm} e^{ilt} \, \Lambda \, e^{ims}$ hội tụ theo chuẩn của các toán tử từ $H^r$ vào $H^{r+1}$.

*Phần 2, tốc độ.* Các hàm $f_t = k_1(t, \cdot) u$ có các hệ số Fourier với $|\hat f_t(m)| \le C |m|^{-p-1}$, và $C$ không phụ thuộc vào $t$. Công thức tính đúng tích phân của phần chuỗi Fourier với $|m| < n$. Vậy $|E_n f_t(t)| \le (c_0 + \frac{2\pi^2}{\sqrt3}) \sum_{|m| \ge n} |\hat f_t(m)| \le C' n^{-p}$. Số hạng với $k_2$ có một cận như vậy theo phần 1 của @thm:nyst-periodic. Vậy $\lVert K_n u - Ku \rVert \le C'' n^{-p}$, và @thm:nyst-anselone cho khẳng định.

*Phần 3.* Kế hoạch gồm bốn bước.

1. Ta viết phương trình dưới dạng loại hai, $g = G + Hg$, với một toán tử tích phân $H$ có nhân trơn $h$.
2. Hệ tuyến tính tương đương với một phương trình $g^* = G_n + H_n g^*$ trong $\mathcal{T}_n$, trong đó $H_n$ dùng các bước bằng nhau và một nhân $h_n$.
3. Nhân $h_n$ gần $h$, và $G_n$ gần $G$.
4. Các bước bằng nhau với nhân $h$ cho sự hội tụ theo @thm:nyst-anselone, và một thay đổi nhỏ của các toán tử không ảnh hưởng gì.

*Bước 1.* Cho $J$ là toán tử với nhân $\frac{1}{2\pi}$, vậy $Jg$ là giá trị trung bình của $g$. Đặt $\Lambda_1 = \Lambda + J$. Toán tử này nhân hệ số thứ 0 với 1 và nhân hệ số thứ $m$ với $\frac{1}{2|m|}$. Toán tử ngược của nó nhân với 1 và với $2|m|$. Gọi
$$ b(t, s) = \frac{1}{2\pi} + \frac{1}{2\pi} \log |q(t, s)| $$
là nhân của $J - B$. Hàm này có đạo hàm mọi cấp, và hàm $h(t, s)$ mà ta được khi áp dụng $\Lambda_1^{-1}$ cho $b(t, s)$ xét như một hàm của $t$ cũng vậy. Phương trình $\Lambda g + Bg = F$ là $\Lambda_1 g = F + (J - B) g$, nên có dạng
$$ g = G + Hg , \qquad G = \Lambda_1^{-1} F , \qquad (Hg)(t) = \int_0^{2\pi} h(t, s) \, g(s) \, ds . $$
Nếu $g = Hg$ với một hàm $g$ liên tục, thì $\Lambda g + Bg = 0$, nên $S_0 \psi = 0$, và $\psi = 0$ theo @thm:siec-symm-curve. Vậy $I - H$ là đơn ánh. Nghiệm $g = G + Hg$ có đạo hàm mọi cấp.

*Bước 2.* Với một hàm $v$ liên tục, cho $P_n v \in \mathcal{T}_n$ là hàm có cùng giá trị tại $2n$ nút. Đặt $g^* = \sum_j g_j L(\cdot - t_j) \in \mathcal{T}_n$ với các ẩn $g_j$. Theo @eq:nyst-log-rule, phần thứ nhất của ma trận cho các giá trị của $\Lambda g^*$ tại các nút, không có sai số. Với các hàm trong $\mathcal{T}_n$, giá trị trung bình là $\frac{1}{2n} \sum_j g_j$. Vậy hệ nói rằng $\Lambda_1 g^*$ và
$$ F(t) + \frac\pi n \sum_{j=0}^{2n-1} b(t, t_j) \, g^*(t_j) $$
có cùng giá trị tại các nút. Hàm thứ nhất thuộc $\mathcal{T}_n$, vì $\Lambda_1$ có dạng đường chéo. Vậy hàm này là $P_n$ của hàm thứ hai. Áp dụng $\Lambda_1^{-1}$, ta được
$$ g^* = G_n + H_n g^* , \qquad G_n = \Lambda_1^{-1} P_n F , \qquad (H_n v)(t) = \frac\pi n \sum_{j=0}^{2n-1} h_n(t, t_j) \, v(t_j) , $$ {#eq:nyst-symm-second}
trong đó $h_n(t, s)$ là $\Lambda_1^{-1} P_n$ áp dụng cho $b(t, s)$ xét như một hàm của $t$. Ngược lại, mỗi nghiệm liên tục của @eq:nyst-symm-second thuộc $\mathcal{T}_n$, và các giá trị của nghiệm này tại các nút thỏa mãn hệ.

*Bước 3.* Cho $v$ có đạo hàm mọi cấp. Với $|m| < n$, ta có $P_n e^{ims} = e^{ims}$. Với $|m| \ge n$, hàm $P_n e^{ims}$ là $\cos ns$ hoặc $e^{im's}$ với $|m'| < n$, vì tại các nút chỉ có $m$ modulo $2n$ là quan trọng. Vậy môđun của $\Lambda_1^{-1} P_n e^{ims}$ không vượt quá $2n$, và môđun của $\Lambda_1^{-1} e^{ims}$ không vượt quá $2|m|$. Ta cộng lại theo chuỗi Fourier của $v$:
$$ \lVert \Lambda_1^{-1} (P_n v - v) \rVert \le \sum_{|m| \ge n} (2n + 2|m|) \, |\hat v_m| \le 4 \sum_{|m| \ge n} |m| \, |\hat v_m| \le C_p \, n^{-p} . $$ {#eq:nyst-interpolation-error}
Với $v = F$, đây là một cận của $\lVert G_n - G \rVert$. Với $v = b(\cdot, s)$, đây là một cận của $|h_n - h|$, và $C_p$ không phụ thuộc vào $s$.

*Bước 4.* Cho $\tilde H_n$ là toán tử với các bước bằng nhau và nhân $h$. Theo @thm:nyst-anselone, các toán tử $(I - \tilde H_n)^{-1}$ tồn tại với $n$ đủ lớn và bị chặn bởi một số $C$. Chuẩn của $H_n - \tilde H_n$ không vượt quá $2\pi \max |h_n - h|$, và tiến đến 0. Theo chuỗi Neumann, $(I - H_n)^{-1}$ tồn tại với $n$ đủ lớn và bị chặn bởi $2C$. Vậy hệ có đúng một nghiệm. Từ $g = G + Hg$, ta được
$$ (I - H_n)(g^* - g) = (G_n - G) + (H_n - \tilde H_n) g + (\tilde H_n g - Hg) . $$
Hai số hạng đầu là $O(n^{-p})$ theo Bước 3. Số hạng cuối là sai số của các bước bằng nhau đối với các hàm $h(t, \cdot) g$, và là $O(n^{-p})$ theo phần 1 của @thm:nyst-periodic. Vậy $\lVert g^* - g \rVert \le C'_p n^{-p}$, và $g^*(t_j) = g_j$.
:::

Cuốn sách của R. Kress xét lôgarit với các trọng số này [@kress2014]. Các công thức khác chỉ thay đổi một vài nút hoặc trọng số ở gần điểm kỳ dị và giữ nguyên các bước bằng nhau ở những chỗ khác [@kapurrokhlin1997; @alpert1999]. Chúng chỉ cần các giá trị của nhân, và không cần hàm $q$. Vì vậy, ta có thể dùng chúng cùng với phương pháp nhanh của @sec:nyst-multipole.

*Các số điều kiện.* Với một phương trình loại hai, các số điều kiện bị chặn, theo phần 4 của @prop:nyst-system và theo @thm:nyst-anselone. Với phương trình Symm, chúng tăng. Lấy vectơ $z_j = (-1)^j$. Vectơ này gồm các giá trị của $\cos ns$ tại các nút, nên $\Lambda$ biến nó thành $\frac{1}{2n} (-1)^j$. Phần trơn biến nó thành một hệ số có chỉ số cao của một hàm trơn, sai kém một sai số của công thức cầu phương, và hệ số này còn nhỏ hơn. Vậy ma trận nghịch đảo có chuẩn ít nhất vào khoảng $2n = N$, trong khi bản thân ma trận không tiến đến 0. Hãy so sánh với một đường cong không phải là elip, gồm các điểm $(1 + .3 \cos 5t)(\cos t, \sin t)$:

| $N$ | 40 | 80 | 160 | 320 |
| --- | --- | --- | --- | --- |
| số điều kiện, Symm | 35 | 63 | 116 | 222 |
| số điều kiện, loại hai | 10.5 | 10.5 | 10.5 | 10.6 |

Một số điều kiện tỉ lệ với $N$ không gây nguy hiểm cho phép khử. Với $N = 1000$, ta mất khoảng ba trong số mười sáu chữ số. Nhưng nó làm tăng chi phí của các phương pháp lặp trong @sec:nyst-projection.

## Các nhân kiểu Abel

Bây giờ cho $0 < \alpha < 1$, cho $h$ liên tục trên $[0, T]^2$, và
$$ (Ku)(t) = \int_0^t \frac{h(t, s)}{(t - s)^\alpha} \, u(s) \, ds , \qquad 0 \le t \le T . $$ {#eq:nyst-abel-kernel}
Trên một lưới $0 = t_0 < t_1 < \dots < t_m = T$, cho $\Pi_m v$ là hàm có các giá trị $v(t_i)$ và tuyến tính giữa hai điểm kề nhau. Ta thay tích $h(t, \cdot) u$ bằng $\Pi_m \big( h(t, \cdot) u \big)$ và giữ nguyên thừa số $(t - s)^{-\alpha}$:
$$ (K_m u)(t) = \int_0^t (t - s)^{-\alpha} \, \Pi_m \big( h(t, \cdot) \, u \big)(s) \, ds . $$ {#eq:nyst-product-operator}

::: proposition prop:nyst-product-integration (Cầu phương theo tích cho một kỳ dị yếu) {lean="none: thư viện không có phương trình Volterra"}
Lấy một dãy lưới có bước dài nhất tiến đến 0. Các toán tử $K_m$ là compact chung trên $C[0, T]$, và $K_m u \to Ku$ với mỗi $u$. Cho $u = g + Ku$ với $g \in C[0, T]$. Với $m$ đủ lớn, phương trình $u_m = g + K_m u_m$ có đúng một nghiệm, và
$$ \lVert u_m - u \rVert \le C \max_{0 \le t \le T} \big\lVert \Pi_m \big( h(t, \cdot) u \big) - h(t, \cdot) u \big\rVert $$
với một số $C$ không phụ thuộc vào $m$ và cũng không phụ thuộc vào $g$.
:::

::: proof
Đặt $M = \max |h|$ và $c = \frac{T^{1 - \alpha}}{1 - \alpha}$, giá trị lớn nhất của $\int_0^t (t - s)^{-\alpha} \, ds$. Vì $\lVert \Pi_m v \rVert \le \lVert v \rVert$, ta có $\lVert K_m u \rVert \le cM \lVert u \rVert$. Với $t' < t$, xét các nhân $(t - s)^{-\alpha}$ và $(t' - s)^{-\alpha}$, lần lượt bằng 0 với $s > t$ và với $s > t'$. Hiệu của chúng có chuẩn $L^1$ không vượt quá
$$ \int_0^{t'} \big( (t' - s)^{-\alpha} - (t - s)^{-\alpha} \big) \, ds + \int_{t'}^t (t - s)^{-\alpha} \, ds \le \frac{2 (t - t')^{1 - \alpha}}{1 - \alpha} . $$
Vậy $|(K_m u)(t) - (K_m u)(t')| \le \lVert u \rVert \big( \frac{2M (t - t')^{1-\alpha}}{1 - \alpha} + c \max_s |h(t, s) - h(t', s)| \big)$. Các hàm $K_m u$ với $\lVert u \rVert \le 1$ bị chặn và đồng liên tục, và theo @thm:asc-arzela-ascoli, các toán tử này là compact chung. Ta cũng có
$$ \lVert K_m u - Ku \rVert \le c \, \max_t \big\lVert \Pi_m \big( h(t, \cdot) u \big) - h(t, \cdot) u \big\rVert . $$
Các hàm $h(t, \cdot) u$ đồng liên tục, nên vế phải tiến đến 0 khi các bước tiến đến 0. Còn phải chỉ ra rằng $u = Ku$ chỉ có nghiệm 0. Ta biết điều này từ @sec:volt-weak, và cũng có một chứng minh trực tiếp. Với $\mu > 0$, đặt $\lVert u \rVert_\mu = \max_t e^{-\mu t} |u(t)|$. Nếu $u = Ku$, thì
$$ e^{-\mu t} |u(t)| \le M \int_0^t (t - s)^{-\alpha} e^{-\mu(t - s)} e^{-\mu s} |u(s)| \, ds \le \frac{M \, \Gamma(1 - \alpha)}{\mu^{1 - \alpha}} \, \lVert u \rVert_\mu . $$
Với $\mu$ đủ lớn, hệ số này nhỏ hơn 1, nên $u = 0$. Bây giờ @thm:nyst-anselone cho khẳng định.
:::

Tại các điểm $t = t_i$, phương trình là một hệ tuyến tính tam giác, và chương trình tìm $u_i$ từ các giá trị đứng trước. Các tích phân của $(t - s)^{-\alpha}$ nhân với một hàm tuyến tính là các hàm sơ cấp. Dưới đây là hàm `Volterra`, còn hàm `Pair` cho hai tích phân ứng với một bước:

```go file=examples/N24/nystrom/product.go region=volterra
u := make([]float64, len(t))
u[0] = g(0)
for i := 1; i < len(t); i++ {
    sum, own := g(t[i]), 0.0
    for j := 1; j <= i; j++ {
        left, right := Pair(t[i], t[j-1], t[j], a)
        sum += left * h(t[i], t[j-1]) * u[j-1]
        if j < i {
            sum += right * h(t[i], t[j]) * u[j]
        } else {
            own = right * h(t[i], t[i])
        }
    }
    u[i] = sum / (1 - own)
}
return u
```

Nếu $u$ và $h$ có hai đạo hàm liên tục theo $s$, thì sai số là $O(d^2)$ với bước dài nhất $d$. Nhưng nghiệm của các phương trình như vậy nói chung không trơn tại 0. Hàm $u = e^t \operatorname{erfc} \sqrt t$ của @ex:volt-erfc ở gần đó giống như $1 - \frac{2}{\sqrt\pi} \sqrt t$. Một hàm tuyến tính trên bước đầu tiên không thể bám theo hàm này. Một **lưới phân bậc** có các bước ngắn ở chỗ nghiệm không trơn:
$$ t_i = T \Big( \frac im \Big)^r , \qquad 0 \le i \le m , \quad r \ge 1 . $$ {#eq:nyst-graded}
Giả sử $|u(t) - u(0)| \le C t^\beta$ và $|u''(t)| \le C t^{\beta - 2}$ với $0 < \beta < 1$. Nếu $r \ge \frac2\beta$, thì sai số của phép nội suy tuyến tính là $O(m^{-2})$, như thể $u$ là hàm trơn (@exr:nyst-graded). Với $h$ trơn, điều này cũng đúng cho tích $h(t, \cdot) u$, tức là hàm mà phương pháp nội suy. Với $\beta = \frac12$, ta có $r = 4$.

::: example ex:nyst-graded (Các bước bằng nhau và các bước phân bậc)
Phương trình $u(t) = 1 - \int_0^t \frac{u(s)}{\sqrt{\pi (t - s)}} \, ds$ trên $[0, 1]$ có $\alpha = \frac12$ và $h = -\pi^{-1/2}$. Bảng cho sai số lớn nhất tại các điểm của lưới.

| $m$ | 10 | 20 | 40 | 80 | 160 | 320 |
| --- | --- | --- | --- | --- | --- | --- |
| $r = 1$ | $1.2 \cdot 10^{-2}$ | $6.4 \cdot 10^{-3}$ | $3.4 \cdot 10^{-3}$ | $1.7 \cdot 10^{-3}$ | $8.9 \cdot 10^{-4}$ | $4.5 \cdot 10^{-4}$ |
| $r = 2$ | $1.4 \cdot 10^{-3}$ | $3.6 \cdot 10^{-4}$ | $9.3 \cdot 10^{-5}$ | $2.3 \cdot 10^{-5}$ | $5.9 \cdot 10^{-6}$ | $1.5 \cdot 10^{-6}$ |
| $r = 4$ | $1.2 \cdot 10^{-3}$ | $3.0 \cdot 10^{-4}$ | $7.6 \cdot 10^{-5}$ | $1.9 \cdot 10^{-5}$ | $4.9 \cdot 10^{-6}$ | $1.2 \cdot 10^{-6}$ |

Với $r = 4$, khi số bước tăng gấp đôi thì sai số được chia cho 4. Đây là điều mà mệnh đề và bài tập chứng minh. Với $r = 1$, sai số được chia cho 2. Tại các điểm của lưới, phương pháp tốt hơn những gì chứng minh bảo đảm: ở đây số mũ $r = 2$ là đủ, dù khi đó sai số nội suy chỉ là $O(m^{-1})$.
:::

Phương trình Abel loại một có thể dùng cùng các trọng số này. Lấy $\int_0^t (t - s)^{-1/2} u(s) \, ds = f(t)$ trên $[0, 1]$ với $u = e^t$, vậy $f(t) = \sqrt\pi \, e^t \operatorname{erf} \sqrt t$. Với các hàm bậc thang (@alg:abeq-invert), các sai số tại trung điểm của các bước là $1.9 \cdot 10^{-2}$, $8.7 \cdot 10^{-3}$, $4.3 \cdot 10^{-3}$ và $2.1 \cdot 10^{-3}$ với 10, 20, 40 và 80 bước bằng nhau. Với các hàm tuyến tính và giá trị đã biết $u(0) = 1$, các sai số tại các điểm của lưới là $2.1 \cdot 10^{-3}$, $5.4 \cdot 10^{-4}$, $1.4 \cdot 10^{-4}$ và $3.4 \cdot 10^{-5}$. Đây là kết quả của một chương trình. Chứng minh ở trên dành cho các phương trình loại hai.

## Các điểm gãy

Tại một điểm gãy của đường cong, nhân của thế vị lớp kép không bị chặn, và mật độ không trơn (@sec:layr-surfaces). Đường cong vẫn là hợp của các cung trơn, và một lưới phân bậc trên mỗi cung đưa các nút về phía các điểm gãy. Với cạnh $0 \le v \le 1$ của một đa giác, lấy $m$ bước bằng nhau theo một biến mới $s$ và
$$ v(s) = \frac{s^p}{s^p + (1 - s)^p} , \qquad s_j = \frac{j + \frac12}{m} , \quad w_j = \frac{v'(s_j)}{m} . $$ {#eq:nyst-corner-mesh}
Ở đây $v$ đi từ 0 đến 1. Để được tích phân trên cạnh, ta nhân $w_j$ với độ dài của cạnh. Với $p = 1$, các bước bằng nhau. Với $p > 1$, đạo hàm $v'$ bằng 0 ở hai đầu, và các nút nằm sát nhau ở gần các điểm gãy.

::: example ex:nyst-square (Bài toán Dirichlet trong hình vuông)
Cho $\Omega$ là hình vuông với các đỉnh $(\pm1, \pm1)$ và $f = e^{x_1} \cos x_2$. Bảng cho sai số của $D\varphi$ tại $(.5, .3)$ với $m$ nút trên mỗi cạnh.

| $m$ | $p = 1$ | $p = 2$ | $p = 3$ | $p = 4$ |
| --- | --- | --- | --- | --- |
| 8 | $4.7 \cdot 10^{-3}$ | $1.1 \cdot 10^{-2}$ | $3.0 \cdot 10^{-2}$ | $5.4 \cdot 10^{-2}$ |
| 16 | $1.2 \cdot 10^{-3}$ | $2.5 \cdot 10^{-5}$ | $9.9 \cdot 10^{-4}$ | $1.2 \cdot 10^{-2}$ |
| 32 | $3.0 \cdot 10^{-4}$ | $1.4 \cdot 10^{-7}$ | $1.0 \cdot 10^{-7}$ | $2.3 \cdot 10^{-5}$ |
| 64 | $7.6 \cdot 10^{-5}$ | $8.6 \cdot 10^{-9}$ | $5.5 \cdot 10^{-14}$ | $8.7 \cdot 10^{-11}$ |

Với các bước bằng nhau, sai số giảm như $m^{-2}$. Với $p = 3$ và 256 nút trên cả đường cong, kết quả có 13 chữ số đúng.
:::

Bảng này là kết quả đo. Các định lý của ta không áp dụng được cho nó, vì toán tử không compact trên một đường cong có điểm gãy. R. Kress đã chứng minh sự hội tụ cho một phép đổi biến thuộc loại này vào năm 1990 [@kress1990].

::: check chk:nyst-logarithm
1. Với những $m$ nào thì @eq:nyst-log-rule đúng với $f(s) = \cos ms$ và $n = 8$? Công thức cho giá trị nào với $f(s) = \sin 8s$ tại một nút?
2. Điều gì không ổn trong @alg:nyst-symm nếu dung lượng của đường cong bằng 1?
3. Trong @eq:nyst-graded, cho $m = 10$, $T = 1$ và $r = 4$. Bước đầu tiên và bước cuối cùng dài bao nhiêu?
:::

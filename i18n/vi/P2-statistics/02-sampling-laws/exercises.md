---
title: Bài tập
source: content/P2-statistics/02-sampling-laws/exercises.md
source_hash: "807fa079"
translator: agent
reviewed_by: ""
---

::: exercise exr:sdist-die-sample {level=1}
Ana gieo một con xúc xắc cân đối $n = 4$ lần. Cho $\overline{X}$ là trung bình và $S^2$ là phương sai mẫu của bốn kết quả.

1. Hãy cho biết $\mathbb{E}[\overline{X}]$, $\operatorname{Var}(\overline{X})$ và $\mathbb{E}[S^2]$.
2. Giá trị lớn nhất có thể của $S^2$ là bao nhiêu, và đạt được với những kết quả nào?
3. $\overline{X}$ có phân phối chuẩn không? $\frac{3S^2}{\sigma^2}$ có phải là một biến $\chi^2(3)$ không? Hãy giải thích.
:::

::: exercise exr:sdist-t-table {level=1}
Cho $T \sim t(10)$. Bảng cho $t_{10,0.05} = 1.812$, $t_{10,0.025} = 2.228$ và $t_{10,0.01} = 2.764$. Tìm

1. $\mathbb{P}(T > 2.228)$ và $\mathbb{P}(|T| \le 1.812)$;
2. $\mathbb{P}(T < -2.764)$ và $\mathbb{P}(-1.812 < T < 2.764)$;
3. số $c$ với $\mathbb{P}(|T| > c) = 0.05$.
:::

::: exercise exr:sdist-f-from-t {level=1}
Dùng $t_{15,0.025} = 2.131$ và $t_{15,0.005} = 2.947$ để tìm $F_{1,15,0.05}$ và $F_{1,15,0.01}$. Sau đó tìm điểm dưới $c$ với $\mathbb{P}(F < c) = 0.05$ cho $F \sim F(15, 1)$.
:::

::: exercise exr:sdist-chi-squared-mgf {level=2}
Cho $Z$ có phân phối chuẩn tắc.

1. Tính trực tiếp $\mathbb{E}[e^{tZ^2}]$ với $t < \frac12$ từ mật độ chuẩn.
2. Suy ra hàm sinh mômen của $Z_1^2 + \cdots + Z_k^2$, và kiểm tra rằng nó khớp với @prop:sdist-chi-squared-mgf.
3. Từ hàm sinh mômen, tìm $\mathbb{E}[V^3]$ với $V \sim \chi^2(k)$.
:::

::: exercise exr:sdist-pairs-variance {level=2}
Cho $X_1, \ldots, X_n$ là i.i.d. với phương sai $\sigma^2$.

1. Chứng minh rằng $\sum_{i<j} (X_i - X_j)^2 = n \sum_i (X_i - \overline{X})^2$, nên $S^2 = \frac{1}{n(n - 1)} \sum_{i<j} (X_i - X_j)^2$.
2. Dùng phần 1 để đưa ra một chứng minh thứ hai cho $\mathbb{E}[S^2] = \sigma^2$, không dùng đến $\mu$.
:::

::: exercise exr:sdist-t1-cauchy {level=2}
Cho $Z$ và $Z'$ độc lập và có phân phối chuẩn tắc.

1. Chứng minh rằng $T = \frac{Z}{|Z'|}$ có phân phối $t(1)$.
2. Viết $(Z', Z) = (R\cos\Theta, R\sin\Theta)$ trong tọa độ cực. Dùng kết quả của P1 rằng $\Theta$ có phân phối đều và độc lập với $R$ để chứng minh rằng $\frac{Z}{Z'} = \tan\Theta$ có phân phối Cauchy (@prop:cl-cauchy-tangent).
3. Giải thích vì sao $\frac{Z}{|Z'|}$ và $\frac{Z}{Z'}$ có cùng phân phối.
:::

::: exercise exr:sdist-t-squared-density {level=2}
Cho $T \sim t(k)$ với mật độ $f_k$ của @eq:sdist-t-density. Chứng minh rằng $T^2$ có mật độ $\frac{f_k(\sqrt y)}{\sqrt y}$ với $y > 0$, và rằng đây là $f_{1,k}(y)$ của @eq:sdist-f-density. Điều này kiểm tra phần 1 của @prop:sdist-t-squared-f qua các mật độ.
:::

::: exercise exr:sdist-helmert-three {level=2}
1. Viết ma trận Helmert $H$ cấp 3, và kiểm tra rằng $HH^{\mathsf T} = I$.
2. Dữ liệu của Lan là $\mathbf{x} = (4, 7, 10)^{\mathsf T}$. Tính $\mathbf{y} = H\mathbf{x}$ và kiểm tra rằng $y_2^2 + y_3^2 = \sum_i (x_i - \overline{x})^2$.
3. Với $\mathbf{X} \sim \mathcal{N}_3(\mu\mathbf{1}, \sigma^2 I)$, hãy cho biết phân phối đồng thời của $(Y_1, Y_2, Y_3)$.
:::

::: exercise exr:sdist-delta-log {level=2}
1. Cho $X_1, X_2, \ldots$ là i.i.d. có phân phối mũ với kỳ vọng $\mu$. Chứng minh rằng $\sqrt n(\ln\overline{X} - \ln\mu) \xrightarrow{d} \mathcal{N}(0, 1)$, một giới hạn không phụ thuộc vào $\mu$.
2. Làm tương tự với các biến Poisson i.i.d. có kỳ vọng $\mu$. Hàm $g$ nào cho một phương sai giới hạn không phụ thuộc vào $\mu$?
:::

::: exercise exr:sdist-normal-sample-helmert {level=3}
Chứng minh @thm:sdist-normal-sample bằng ma trận Helmert $H$ của @def:sdist-helmert-matrix thay cho phép chiếu $P$. Dùng $\mathbf{Y} = H\mathbf{X}$, @prop:sdist-orthogonal-invariance và @eq:sdist-helmert-split. Tọa độ nào của $\mathbf{Y}$ mang $\overline{X}$?
:::

::: exercise exr:sdist-slutsky-quotient {level=3}
1. Cho $Y_n \xrightarrow{\mathbb{P}} c$ và cho $h$ là một hàm liên tục tại $c$. Chứng minh rằng $h(Y_n) \xrightarrow{\mathbb{P}} h(c)$.
2. Suy ra phần 3 của @thm:sdist-slutsky từ phần 2.
3. Cho $X_n \xrightarrow{d} X$ và $Y_n \xrightarrow{d} c$ với một hằng số $c$. Chứng minh rằng $Y_n \xrightarrow{\mathbb{P}} c$, nên định lý Slutsky đúng với điều kiện này.
:::

::: exercise exr:sdist-t-density-conditional {level=3}
Hãy dẫn ra mật độ của $t(k)$ theo một cách thứ hai. Khi biết $V = v$, biến $T = \frac{Z}{\sqrt{V/k}}$ có phân phối $\mathcal{N}(0, \frac kv)$. Vậy $f_k(t) = \int_0^\infty \sqrt{\frac{v}{2\pi k}} e^{-t^2v/(2k)} g_k(v) \, dv$, với $g_k$ là mật độ $\chi^2(k)$. Hãy tính tích phân, và giải thích vì sao đây là cùng một phép tính như trong chứng minh của @prop:sdist-t-density.
:::

::: exercise exr:sdist-var-s2 {level=3}
Cho $X_1, \ldots, X_n$ là i.i.d. với kỳ vọng $\mu$, phương sai $\sigma^2$ và các mômen trung tâm $\mu_3 = \mathbb{E}[(X - \mu)^3]$ và $\mu_4 = \mathbb{E}[(X - \mu)^4]$, tất cả đều hữu hạn.

1. Với một mẫu chuẩn, chứng minh $\operatorname{Var}(S^2) = \frac{2\sigma^4}{n - 1}$ từ @thm:sdist-normal-sample.
2. Trong trường hợp tổng quát, chứng minh $\operatorname{Cov}(\overline{X}, S^2) = \frac{\mu_3}{n}$.
3. Trong trường hợp tổng quát, chứng minh $\operatorname{Var}(S^2) = \frac{\mu_4}{n} - \frac{(n - 3)\sigma^4}{n(n - 1)}$, và viết nó qua độ nhọn vượt chuẩn như trong @pit:sdist-variance-not-robust.
:::

::: exercise exr:sdist-median {level=3}
Dùng @prop:sdist-quantile-asymptotic để so sánh trung bình mẫu và trung vị mẫu với vai trò ước lượng của tâm $m$ của một phân phối đối xứng. Với mỗi phân phối, hãy cho biết các phương sai tiệm cận của $\sqrt n(\overline{X} - m)$ và của $\sqrt n(\hat\xi_{1/2} - m)$, hoặc nói rằng một trong hai không tồn tại.

1. Phân phối chuẩn $\mathcal{N}(m, \sigma^2)$.
2. Phân phối Laplace với mật độ $\frac12 e^{-|x - m|}$.
3. Phân phối Cauchy với mật độ $\frac{1}{\pi(1 + (x - m)^2)}$.
4. Phân phối $t(3)$ tịnh tiến đi $m$, với mật độ $f_3(x - m)$.
:::

::: exercise exr:sdist-student-z {level=4 source=student1908}
Gosset làm việc với $z = \frac{\overline{x} - \mu}{s}$, trong đó $s^2 = \frac1n\sum_i (x_i - \overline{x})^2$ có số chia $n$ [@student1908; @hanley2008].

1. Chứng minh rằng $z = \frac{t}{\sqrt{n - 1}}$ với trung bình chuẩn hóa Student $t$ của @eq:sdist-studentized, và rằng $z$ có mật độ tỉ lệ với $(1 + z^2)^{-n/2}$, như Gosset đã tìm ra.
2. Gosset tính bốn mômen đầu tiên của $s^2$ cho các mẫu chuẩn và khớp chúng với một đường cong loại III của Pearson. Hãy tính $\mathbb{E}[(\frac{ns^2}{\sigma^2})^j]$ với $j = 1, 2, 3, 4$ từ phân phối $\chi^2(n - 1)$, và kiểm tra rằng chúng là các mômen của một phân phối gamma, nên sự khớp là chính xác.
3. Gosset mô phỏng 750 mẫu cỡ 4 và so sánh biểu đồ tần số ghép nhóm của $z$ với đường cong của ông. Hãy lặp lại thí nghiệm với các mẫu chuẩn bằng Go, và so sánh tỉ lệ các mẫu có $|z| > 1$ với giá trị chính xác từ `TSF`.
:::

::: exercise exr:sdist-fisher-geometry {level=4 source=fisher1915}
Chứng minh của Fisher cho phân phối $t$ dùng hình học của không gian mẫu [@fisher1915]. Cho $\mathbf{X} \sim \mathcal{N}_n(\mu\mathbf{1}, \sigma^2 I)$ và $\mathbf{D} = \mathbf{X} - \mu\mathbf{1}$.

1. Cho $\theta$ là góc giữa $\mathbf{D}$ và $\mathbf{1}$. Chứng minh rằng trung bình chuẩn hóa Student bằng $\sqrt{n - 1}\cot\theta$.
2. Phân phối của $\frac{\mathbf{D}}{\lVert \mathbf{D} \rVert}$ là đều trên mặt cầu đơn vị của $\mathbb{R}^n$, vì phân phối của $\mathbf{D}$ chỉ phụ thuộc vào $\lVert \mathbf{D} \rVert$. Hãy chấp nhận rằng diện tích phần mặt cầu nơi góc với $\mathbf{1}$ nằm trong $[\theta, \theta + d\theta]$ tỉ lệ với $\sin^{n-2}\theta \, d\theta$. Tìm mật độ của $\theta$ trên $(0, \pi)$.
3. Đổi biến thành $t = \sqrt{n - 1}\cot\theta$ và nhận được mật độ của $t(n - 1)$, sai khác một hằng số.
:::

::: exercise exr:sdist-tables-compute {level=2 compute=true}
Dùng gói `examples/P2/dist` trong Go.

1. In một bảng $t_{k,\alpha}$ với $k = 1, \ldots, 10, 20, 30, 60, 120$ và $\alpha = 0.05, 0.025, 0.005$, với ba chữ số thập phân. Kiểm tra $t_{10,0.025} = 2.228$.
2. In $\chi^2_{k,0.05}$ và $\chi^2_{k,0.95}$ với $k = 1, \ldots, 10$. Kiểm tra $\chi^2_{1,0.05} = 3.841$ và so sánh $\chi^2_{2,\alpha}$ với $-2\ln\alpha$.
3. In $F_{m,n,0.05}$ với $m = 1, 2, 3, 5, 10$ và $n = 5, 10, 20$. Kiểm tra $F_{3,20,0.05} = 3.098$ và $F_{1,n,0.05} = t_{n,0.025}^2$.
4. $k$ phải lớn bao nhiêu để $t_{k,0.025}$ làm tròn thành $1.96$?
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao trung bình và độ phân tán của một mẫu chuẩn là độc lập, bằng hình vẽ của @fig:sdist-helmert và không dùng công thức. Vì sao hình vẽ không còn đúng với dữ liệu mũ?
- Một đồng nghiệp nói: “kiểm định $F$ cho hai phương sai và kiểm định $t$ cho hai trung bình cần cùng các giả thiết, nên chúng an toàn như nhau.” Hãy dùng @pit:sdist-variance-not-robust và @fig:sdist-slutsky để trả lời.
- Hãy giải thích cụm từ “bậc tự do” cho một người chỉ biết công thức của $S^2$. Hãy dùng sự kiện rằng tổng các độ lệch bằng 0.

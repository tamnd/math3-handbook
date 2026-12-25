---
title: "Bài tập"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/exercises.md
source_hash: "37c94628"
translator: agent
reviewed_by: ""
---

::: exercise exr:hip-diagram {level=1}
Cho $g \in L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$ và $Tf = f * g$. Vẽ miền của biểu đồ kiểu mà @cor:hip-young cho ta.
:::

::: exercise exr:hip-identity {level=1}
Tìm chuẩn của toán tử đồng nhất từ $\ell^p$ đến $\ell^q$ trên $\mathbb{C}^n$ với mọi $1 \le p, q \le \infty$.
:::

::: exercise exr:hip-three-values {level=1}
Cho $f = 2 \cdot 1_{[0, 3)} + 5 \cdot 1_{[3, 4)} + 1_{[4, 6)}$ trên đường thẳng. Tìm $d_f$, $f^*$, $\lVert f \rVert_1$ và $\lVert f \rVert_{1,\infty}$.
:::

::: exercise exr:hip-hls-exponent {level=1}
Cho $n = 3$, $a = 2$ và $p = \frac65$. Tìm $q$ trong @thm:hip-hls. Chứng minh rằng $\iint \frac{|f(x)| |f(y)|}{|x - y|} \, dx \, dy \le C \lVert f \rVert_{6/5}^2$.
:::

::: exercise exr:hip-log-convex {level=2}
Chứng minh @eq:hip-log-convex từ bất đẳng thức Hölder. Chứng minh lại nó với $p_0 < p_1 < \infty$ từ @thm:hip-three-lines.
:::

::: exercise exr:hip-schur {level=2}
Chứng minh @prop:hip-schur.
:::

::: exercise exr:hip-hardy {level=2}
Dùng @prop:hip-schur để chứng minh rằng toán tử Hardy có chuẩn không quá $p'$ trên $L^p(0, \infty)$, $1 < p < \infty$. Chứng minh rằng không có hằng số nhỏ hơn nào thỏa mãn.
:::

::: exercise exr:hip-maximal {level=2}
Lặp lại chứng minh của @thm:hip-marcinkiewicz cho hàm cực đại với phép cắt tại $|f| > \lambda \alpha$, $0 < \lambda < 1$. Chọn $\lambda$ tốt nhất, và chứng minh rằng $\lVert Mf \rVert_p \le p' (3^n p)^{1/p} \lVert f \rVert_p$. So sánh dáng điệu khi $p \to 1$ và khi $p \to \infty$ với @ex:hip-maximal.
:::

::: exercise exr:hip-finite {level=3}
Cho $1 < p < 2$, và cho $\hat f$ là biến đổi trên $\mathbb{Z}/N\mathbb{Z}$ của @eq:uncp-dft. Với các chuẩn $\ell^p$ đối với độ đo đếm, chứng minh rằng $\lVert \hat f \rVert_{p'} \le N^{-1/p} \lVert f \rVert_p$. Chứng minh rằng với $f \ne 0$, dấu bằng xảy ra khi và chỉ khi $f = c \, e^{2\pi i jm/N} 1_{a + H}$ với một nhóm con $H$.
:::

::: exercise exr:hip-hls-ends {level=3}
1. Cho $f \ge 0$ bị chặn, có giá compact và khác $0$. Chứng minh rằng $T_a f$ không thuộc $L^{n/(n-a)}$.
2. Cho $f(x) = |x|^{-a} (\log \frac{1}{|x|})^{-1}$ với $|x| < \frac12$ và $f = 0$ ở nơi khác. Chứng minh rằng $f \in L^{n/a}$ và $T_a f$ không bị chặn ở gần $0$.
:::

::: exercise exr:hip-paley {level=3}
Chứng minh bất đẳng thức Paley: với $1 < p \le 2$ có một hằng số $C$ với
$$ \int_{\mathbb{R}^n} |\hat f(\xi)|^p \, |\xi|^{n(p-2)} \, d\xi \le C \int_{\mathbb{R}^n} |f|^p \, dx . $$
:::

::: exercise exr:hip-dual {level=3}
Cho $\mu$ là $\sigma$-hữu hạn và $1 < p < \infty$. Chứng minh rằng $\int |fg| \, d\mu \le \lVert f \rVert_{p,1} \lVert g \rVert_{p',\infty}$. Chứng minh rằng mỗi phiếm hàm tuyến tính $\ell$ trên $L^{p,1}$ với $|\ell(f)| \le K \lVert f \rVert_{p,1}$ có dạng $\ell(f) = \int fg \, d\mu$ với $\lVert g \rVert_{p',\infty} \le p K$.
:::

::: exercise exr:hip-fourier-lorentz {level=3}
Cho $1 < p < 2$. Chứng minh rằng $\lVert \hat f \rVert_{p',p} \le C \lVert f \rVert_p$ trên $\mathbb{R}^n$. Với mỗi $t > 0$ hãy cắt $f$ ở độ cao $f^*(\frac1t)$. Vì sao kết quả này tốt hơn cận cho $\lVert \hat f \rVert_{p'}$?
:::

::: exercise exr:hip-lorentz-holder {level=3}
Cho $\frac1p = \frac{1}{p_1} + \frac{1}{p_2} \le 1$ và $\frac1q = \frac{1}{q_1} + \frac{1}{q_2} \le 1$ với $p_1, p_2 < \infty$. Chứng minh rằng $\lVert fg \rVert_{p,q} \le 2^{1/p} \lVert f \rVert_{p_1,q_1} \lVert g \rVert_{p_2,q_2}$.
:::

::: exercise exr:hip-beckner {level=4 source=beckner1975}
Gọi $A_p(n)$ là chuẩn của $\mathcal{F}$ từ $L^p(\mathbb{R}^n)$ đến $L^{p'}(\mathbb{R}^n)$, $1 < p < 2$. Chứng minh rằng $A_p(m + n) = A_p(m) A_p(n)$. Định lý Beckner cho giá trị nào của $A_p(1)$, và vì sao nó cho $A_p(n)$ với mọi $n$?
:::

::: exercise exr:hip-zygmund {level=4 source=zygmund1956}
Chứng minh một cận tại đầu mút $1$. Cho $\mu$ là $\sigma$-hữu hạn và $\nu(Y) < \infty$. Cho $T$ dưới tuyến tính trên $L^1(\mu) + L^r(\mu)$, $1 < r < \infty$, có kiểu yếu $(1, 1)$ với hằng số $M_0$ và kiểu yếu $(r, r)$ với hằng số $M_1$. Chứng minh rằng
$$ \int_Y |Tf| \, d\nu \le 2 \nu(Y) + 2 M_0 \int_X |f| \log^+ |f| \, d\mu + \frac{2 M_1^r}{r - 1} \int_X |f| \, d\mu . $$
:::

::: exercise exr:hip-hilbert-compute {level=3 compute=true}
1. Chứng minh phần 3 của @prop:hip-power.
2. Dùng `Power` để tính chuẩn trên $\ell^p$ của ma trận có các phần tử $\frac{1}{i + j - 1}$, $1 \le i, j \le N$, với $p = 2, 3$ và $N = 10, 100, 300$.
3. Chứng minh rằng các chuẩn tăng tới $\frac{\pi}{\sin(\pi/p)}$ khi $N \to \infty$.
:::

::: exercise exr:hip-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean rằng $a^{1-\theta} b^\theta \le (1 - \theta) a + \theta b$ với các số thực $a, b \ge 0$ và $0 \le \theta \le 1$. Chương này dùng bất đẳng thức đó ở đâu?
:::

::: lean exr:hip-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao biểu đồ kiểu có các tọa độ $\frac1p$ và $\frac1q$.
- Thảo luận trong nhóm: bạn dùng định lý nào trong hai định lý cho một toán tử tuyến tính, và định lý nào cho một cận trên đúng?
- Dự án: tính chuẩn của một số ma trận cỡ $3$ từ $\ell^p$ đến $\ell^{p'}$ trên một lưới các giá trị $p$. Tìm những chỗ gãy của đồ thị.

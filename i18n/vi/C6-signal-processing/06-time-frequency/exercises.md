---
title: "Bài tập"
source: content/C6-signal-processing/06-time-frequency/exercises.md
source_hash: "3488d238"
translator: agent
reviewed_by: ""
---

::: exercise exr:tfrq-count {level=1}
Một bản ghi dài một giây có $8000$ mẫu. Có bao nhiêu đoạn có độ dài $N = 256$ với bước dịch $H = 64$ nằm trọn trong nó? Các tần số của một đoạn cách nhau bao nhiêu héc?
:::

::: exercise exr:tfrq-tone-window {level=1}
Hai âm thuần có các tần số $440$ và $450$ Hz. Những cửa sổ Gauss nào cho thấy hai đường gờ? Tìm hộp của cửa sổ ở giới hạn.
:::

::: exercise exr:tfrq-mercedes {level=1}
Chứng tỏ rằng ba vectơ @eq:tfrq-mercedes là một khung chặt của $\mathbb{R}^2$ với $A = \frac32$. Viết $f = (2, 1)$ thành một tổ hợp của chúng theo @eq:tfrq-tight.
:::

::: exercise exr:tfrq-overlap-add {level=2}
Chứng minh @prop:tfrq-overlap-add. Giả thiết $H \le N$ được dùng ở đâu?
:::

::: exercise exr:tfrq-hann-third {level=2}
Cho $3 \mid N$, và cho $w$ là cửa sổ Hann với bước dịch $H = \frac N3$. Chứng tỏ rằng tổng của các cửa sổ đã dời là $\frac32$ và tổng các bình phương của chúng là $\frac98$. Điều gì không còn đúng với $H = \frac N2$?
:::

::: exercise exr:tfrq-three-vectors {level=2}
Tìm các cận tốt nhất và khung đối ngẫu của khung $(1, 0)$, $(1, 1)$, $(1, -1)$ trong $\mathbb{R}^2$.
:::

::: exercise exr:tfrq-triangle-window {level=2}
Cho $g(t) = \max(0, 1 - |t|)$, $a = 1$ và $b = \frac12$. Tìm $G$, các cận tốt nhất của khung, và cửa sổ đối ngẫu của @thm:tfrq-painless.
:::

::: exercise exr:tfrq-density {level=2}
Cho $g$ như trong @thm:tfrq-painless, và cho hệ Gabor của nó là một khung với các cận $A$, $B$. Chứng tỏ rằng $abA \le \lVert g \rVert^2 \le abB$. Ta suy ra điều gì về $ab$ nếu hệ là một cơ sở trực chuẩn?
:::

::: exercise exr:tfrq-envelope {level=2}
Cho $u \in L^2(\mathbb{R})$ là thực, cho $\hat u(\xi) = 0$ với $|\xi| \ge \nu$, và cho $f(t) = u(t) \cos 2\pi\nu t$. Chứng tỏ rằng $f_+(t) = u(t) \, e^{2\pi i \nu t}$, và tìm tần số tức thời.
:::

::: exercise exr:tfrq-sine-window {level=2}
Chứng tỏ rằng cửa sổ sin $w[n] = \sin \frac{\pi (n + 1/2)}{2N}$ thỏa mãn @eq:tfrq-pb. Sau đó cho $\beta[0], \dots, \beta[N - 1]$ là các số thực với $\beta[n] + \beta[N - 1 - n] = \frac\pi2$ với mọi $n$. Từ các số này, tìm một cửa sổ thỏa mãn @eq:tfrq-pb.
:::

::: exercise exr:tfrq-frame-algorithm {level=3}
Chứng minh @prop:tfrq-frame-algorithm. Với những khung nào thì một bước cho nghiệm chính xác?
:::

::: exercise exr:tfrq-chirp {level=3}
Chứng minh phần 2 của @prop:tfrq-chirp bằng @exr:tdis-chirp. Sau đó tìm độ lệch chuẩn theo $x$ của đường gờ tại một $\xi$ cố định, và cửa sổ làm cho nó nhỏ nhất.
:::

::: exercise exr:tfrq-marginals {level=3}
Chứng minh phần 1 của @prop:tfrq-wigner. Suy ra rằng $\iint W_f \, dx \, d\xi = \lVert f \rVert^2$.
:::

::: exercise exr:tfrq-unit-tight {level=3}
Cho $\varphi_1, \dots, \varphi_n$ là một khung chặt của $\mathbb{C}^d$ với $\lVert \varphi_j \rVert = 1$ với mọi $j$. Chứng tỏ rằng $A = \frac nd$, và $\sum_{i, j} |\langle \varphi_i, \varphi_j \rangle|^2 = \frac{n^2}{d}$. Chứng tỏ rằng với mọi vectơ đơn vị, dù là khung chặt hay không, vế trái ít nhất là $\frac{n^2}{d}$.
:::

::: exercise exr:tfrq-painless-report {level=4 source=daubechiesgrossmannmeyer1986}
Đọc bài báo và viết một báo cáo dài một trang. Chứng minh một trong các cách dựng của bài báo: cho $a < \frac1b \le 2a$, cho $\lambda = \frac1b - a$, và cho $\nu$ là một hàm trơn với $\nu(x) = 0$ khi $x \le 0$ và $\nu(x) = 1$ khi $x \ge 1$. Từ $\nu$, tìm một cửa sổ trơn có giá trong $[0, \frac1b]$, bằng $1$ trên $[\lambda, a]$, mà hệ Gabor của nó là một khung chặt. Điều gì xảy ra khi $ab$ dần tới $1$?
:::

::: exercise exr:tfrq-hudson {level=4 source=hudson1974}
Chứng minh định lý Hudson theo một chiều: cho $f \in L^2(\mathbb{R})$, $f \ne 0$, với $W_f \ge 0$ khắp nơi. Chứng tỏ rằng $f(t) = e^{-\alpha t^2 + \beta t + \gamma}$ với $\operatorname{Re} \alpha > 0$.

1. Dùng @eq:tfrq-smoothing để chứng tỏ rằng $V_g f$ không có không điểm nào với cửa sổ $g(t) = e^{-\pi t^2}$.
2. Chứng tỏ rằng $F(z) = \int_{\mathbb{R}} f(t) \, e^{-\pi t^2 + 2\pi t z} \, dt$ là một hàm nguyên không có không điểm và có cấp không quá $2$.
3. Kết luận bằng @thm:ent-hadamard.
:::

::: exercise exr:tfrq-compute {level=2 compute=true}
Chạy @alg:tfrq-griffin-lim cho các môđun của $x[n] = \cos \frac{\pi n^2}{64}$ (chu kỳ $64$, cửa sổ Hann, $N = 16$, $H = 4$) từ mười bản ghi đầu tiên ngẫu nhiên, mỗi lần $200$ bước. In ra các sai số tương đối $d(x_{200})/\lVert A \rVert$. Có bao nhiêu lần chạy tìm được $\pm x$?
:::

::: exercise exr:tfrq-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean 4 với Mathlib rằng các bình phương của ba tích trong của $(x, y)$ với các vectơ @eq:tfrq-mercedes cộng lại bằng $\frac32 (x^2 + y^2)$. Bổ đề `Real.sq_sqrt` có ích ở đây.
:::

::: lean exr:tfrq-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một bản nhạc là một bức tranh của thời gian và tần số, và vì sao nó không vi phạm cận Heisenberg.
- Thảo luận với nhóm của bạn: phổ đồ làm mất các pha, nhưng hiếm khi làm mất tín hiệu. Những số nào trong nó mang thông tin về các pha?
- Giảng lại ý tưởng của chứng minh của @thm:tfrq-balian-low trong năm câu.
- Dự án: ghi âm một con chim hoặc một tiếng còi báo động, tìm tần số tức thời của nó từ đường gờ, và chọn cửa sổ theo @eq:tfrq-best-window.

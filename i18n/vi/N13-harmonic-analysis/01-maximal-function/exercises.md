---
title: "Bài tập"
source: content/N13-harmonic-analysis/01-maximal-function/exercises.md
source_hash: "73ee3dc4"
translator: agent
reviewed_by: ""
---

::: exercise exr:hmx-two-blocks {level=1}
Cho $f$ là hàm chỉ thị của $[0, 1] \cup [2, 3]$ trên đường thẳng. Chứng minh rằng $Mf(\frac74) = \frac35$ và $\widetilde{M}f(\frac74) = \frac45$.
:::

::: exercise exr:hmx-root {level=1}
Cho $f(x) = |x|^{-1/2}$ trên $\mathbb{R}$. Tìm $d_f$ và $\lVert f \rVert_{2,\infty}$. Với những $p$ nào thì $f \in L^p(\mathbb{R})$?
:::

::: exercise exr:hmx-dyadic-block {level=1}
Cho $f = 1_{[0, 1/8)}$ trên đường thẳng. Tìm $M_d f$, tập $\{M_d f > \frac14\}$ và các hình lập phương dừng ở độ cao $\frac14$. So sánh độ dài của tập này với cận yếu.
:::

::: exercise exr:hmx-half-line {level=1}
Cho $f \in L^1(\mathbb{R})$ bằng $0$ trên $(-\infty, 0)$. Chứng minh rằng $M_d f = 0$ trên $(-\infty, 0)$. Những hình lập phương nhị phân nào của $\mathbb{R}^n$ chứa một điểm $x$ cho trước và gặp tập mà trên đó mọi tọa độ đều $\ge 0$?
:::

::: exercise exr:hmx-holder {level=2}
Cho $0 < \gamma \le 1$, và cho $f$ là một hàm bị chặn trên $\mathbb{R}^n$ sao cho $|f(x) - f(y)| \le L |x - y|^\gamma$ với mọi $x, y$. Chứng minh rằng $Mf$ thỏa mãn cùng bất đẳng thức với cùng $L$.
:::

::: exercise exr:hmx-kolmogorov {level=2}
Chứng minh bất đẳng thức Kolmogorov, @prop:hmx-kolmogorov.
:::

::: exercise exr:hmx-weak-complete {level=2}
Cho $1 < p < \infty$ và cho $\mu$ là σ-hữu hạn. Với $f \in L^{p,\infty}(\mu)$ cho $N(f)$ là cận trên đúng của $\mu(E)^{-1/p'} \int_E |f| \, d\mu$ trên mọi tập đo được $E$ với $0 < \mu(E) < \infty$. Chứng minh rằng $\lVert f \rVert_{p,\infty} \le N(f) \le p' \lVert f \rVert_{p,\infty}$, rằng $N$ là một chuẩn, và rằng $L^{p,\infty}(\mu)$ đầy đủ đối với $N$.
:::

::: exercise exr:hmx-log {level=2}
Cho $f(x) = \log |x|$ trên $\mathbb{R}$, và cho $g = f \, 1_{[-1, 1]}$. Chứng minh rằng $Mf(x) = \infty$ với mỗi $x$. Chứng minh rằng $Mg(x) < \infty$ với mỗi $x \ne 0$, và $Mg(0) = \infty$.
:::

::: exercise exr:hmx-two-shifts {level=2}
Cho $n = 1$, và cho $\mathcal{D}^{1/3}$ là lưới dịch chuyển của Mục 1.4, với hàm cực đại $M^{1/3}$.

1. Chứng minh rằng $\widetilde{M}f \le 6 \max(M_d f, M^{1/3} f)$ tại mỗi điểm, với $f \in L^1_{\mathrm{loc}}(\mathbb{R})$.
2. Chứng minh rằng một lưới là không đủ. Với $\mathcal{D}$ không có hằng số $C$ nào sao cho mỗi khoảng bị chặn $I$ nằm trong một khoảng của lưới có độ dài không quá $C|I|$. Điều tương tự đúng với $\mathcal{D}^{1/3}$.
:::

::: exercise exr:hmx-dyadic-constant {level=3}
Cho $f = 1_{[0, 1)}$ trên đường thẳng và $1 < p \le 2$. Tính $\lVert M_d f \rVert_p^p$. Suy ra rằng hằng số tốt nhất $C$ trong $\lVert M_d f \rVert_p \le C \lVert f \rVert_p$ thỏa mãn $C \ge \frac{1}{3(p - 1)}$.
:::

::: exercise exr:hmx-rising-sun {level=3}
Chứng minh bổ đề mặt trời mọc, @lem:hmx-rising-sun.
:::

::: exercise exr:hmx-line-constant {level=3}
1. Cho $I_1, \dots, I_m$ là các khoảng mở bị chặn. Chứng minh rằng một số trong chúng có cùng hợp, và không điểm nào nằm trong ba khoảng trong số đó.
2. Suy ra rằng $\mu\{\widetilde{M}_\mu f > \alpha\} \le \frac2\alpha \lVert f \rVert_{L^1(\mu)}$ với mỗi độ đo Radon $\mu$ trên đường thẳng. Ở đây $\widetilde{M}_\mu f(x)$ là cận trên đúng của các trung bình của $|f|$ đối với $\mu$ trên các khoảng mở bị chặn $I \ni x$ với $\mu(I) > 0$.
:::

::: exercise exr:hmx-plane-measure {level=3}
Tìm một độ đo hữu hạn $\mu$ trên mặt phẳng mà với nó hàm cực đại không tâm trên các hình tròn không có cận yếu. Nói cách khác, không có hằng số $C$ nào sao cho $\mu\{\widetilde{M}_\mu f > \alpha\} \le \frac{C}{\alpha} \lVert f \rVert_{L^1(\mu)}$ với mọi $f$ và $\alpha$. Sau đó tìm một hàm $f \in L^1(\mu)$ với $\sup_\alpha \alpha \, \mu\{\widetilde{M}_\mu f > \alpha\} = \infty$.
:::

::: exercise exr:hmx-llogl-converse {level=3}
1. Chứng minh bất đẳng thức ngược @eq:hmx-reverse bằng các hình lập phương dừng của $f$ ở độ cao $\alpha$.
2. Cho $Q$ là một hình lập phương nhị phân với $|Q| = 1$, và cho $f$ bằng $0$ ngoài $Q$ với $\lVert f \rVert_1 \le 1$. Chứng minh rằng $\int_Q |f| \log^+ |f| \, dx \le 2^n \int_Q M_d f \, dx$.
:::

::: exercise exr:hmx-melas {level=4 source=melas2003}
Cho $C$ là hằng số tốt nhất trong $|\{Mf > \alpha\}| \le \frac{C}{\alpha} \lVert f \rVert_1$ với hàm cực đại có tâm trên đường thẳng. Chứng minh rằng $\frac32 \le C \le 2$. Melas đã chứng minh rằng $C = \frac{11 + \sqrt{61}}{12} = 1.5675$ tới bốn chữ số thập phân.
:::

::: exercise exr:hmx-dimension {level=4 source=stein1982}
Cho $1 < p \le \infty$. Chứng minh rằng có một hằng số $C$ phụ thuộc vào $p$ mà không phụ thuộc vào $n$, sao cho $\lVert Mf \rVert_p \le C \lVert f \rVert_p$ với mỗi $n$ và mỗi $f \in L^p(\mathbb{R}^n)$. Dùng định lý của Stein về hàm cực đại cầu mà không chứng minh. Định lý này nói rằng, với $m \ge 3$ và $p > \frac{m}{m-1}$, cận trên đúng theo $s > 0$ của các trung bình của $|f|$ trên các mặt cầu $\{y : |y - x| = s\}$ xác định một toán tử bị chặn trên $L^p(\mathbb{R}^m)$.
:::

::: exercise exr:hmx-compute {level=2 compute=true}
Với một hàm bậc thang $f$ trên đường thẳng cho $c(f) = \sup_\alpha \alpha \, |\{Mf > \alpha\}| / \lVert f \rVert_1$, và cho $\tilde{c}(f)$ là số tương tự với $\widetilde{M}f$. Chứng minh rằng $c(f) \ge 1$ và $\tilde{c}(f) = 2$ với mỗi $f \ne 0$ có giá bị chặn. Tính $c(f)$ cho các bảng ngẫu nhiên, và cho các bảng có giá trị $1$ trong $m$ ô cách nhau $100$, $m = 2, 5, 10, 20, 40$. Bạn đến gần hằng số của @exr:hmx-melas tới mức nào?
:::

::: exercise exr:hmx-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean rằng hai khoảng nhị phân $[k 2^{-i}, (k+1) 2^{-i})$ và $[l 2^{-j}, (l+1) 2^{-j})$ với các số nguyên $i, j, k, l$ thì lồng nhau hoặc rời nhau.
:::

::: lean exr:hmx-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao trung bình lớn nhất của một khối chỉ giảm như $\frac1x$, và vì sao điều này làm cho tích phân của $Mf$ vô hạn.
- Thảo luận trong nhóm: những chứng minh nào của chương này dùng việc một hình lập phương có $2^n$ con với độ đo bằng nhau? Những chứng minh nào dùng được cho mọi độ đo?
- Dạy bổ đề mặt trời mọc bằng một hình vẽ. Để những người khác tìm các bóng, rồi đo chúng.
- Dự án: viết một chương trình tính hàm cực đại mạnh của một bảng có $64$ nhân $64$ ô, theo @eq:hmx-iterate và theo định nghĩa. Thương của hai kết quả lớn đến đâu?

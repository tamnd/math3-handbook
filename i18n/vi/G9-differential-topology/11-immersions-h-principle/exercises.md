---
title: "Bài tập"
source: content/G9-differential-topology/11-immersions-h-principle/exercises.md
source_hash: "094640a3"
translator: agent
reviewed_by: ""
---

::: exercise exr:hpri-limacon {level=1}
Cho $c(t) = (\cos t + 2 \cos 2t, \ \sin t + 2 \sin 2t)$, một đường cong có chu kỳ $2\pi$. Hãy chứng tỏ rằng $c$ chính quy, tìm chỉ số quay của nó, và tìm điểm mà nó đi qua hai lần.
:::

::: exercise exr:hpri-one-double-point {level=1}
Một đường cong đóng chính quy trong mặt phẳng đi qua một điểm hai lần, với hai tiếp tuyến khác nhau, và đi qua mỗi điểm khác nhiều nhất một lần. Hãy chứng tỏ rằng chỉ số quay của nó là $0$, $2$ hoặc $-2$, và cả ba số này đều xuất hiện. Hãy dùng định lý của G3 về các đường cong đóng đơn: tiếp tuyến quay tổng cộng một góc $2\pi$ hoặc $-2\pi$, trong đó mỗi góc của đường cong được tính bằng góc ngoài của nó, nằm giữa $-\pi$ và $\pi$.
:::

::: exercise exr:hpri-det-ample {level=1}
Cho $M$ và $N$ là các mặt.

1. Hãy mô tả các lát cắt của quan hệ $\det L \neq 0$ trong các tọa độ. Quan hệ này có dồi dào không?
2. Quan hệ $L \neq 0$ có dồi dào không?
3. Với các ánh xạ từ một mặt đóng đến $\mathbb{R}^2$, @thm:hpri-ample nói gì về phần 2? Hãy cho một nghiệm với mặt cầu $S^2$.
:::

::: exercise exr:hpri-half-circle {level=1}
Cho $B = \{e^{i\theta} : |\theta| \leq \pi/2\}$ là một nửa đường tròn.

1. Một vòng chạy dọc theo $B$ từ $-i$ đến $i$ rồi quay trở lại, với tốc độ không đổi. Hãy tìm trung bình của vòng này.
2. Hãy tìm mọi điểm là trung bình của các vòng trong $B$.
:::

::: exercise exr:hpri-eight-disc {level=2}
Cho $\overline{D} \subset \mathbb{R}^2$ là đĩa đơn vị đóng, và cho $f \colon \overline{D} \to \mathbb{R}^2$ là hạn chế của một phép dìm của một lân cận của $\overline{D}$. Đặt $c(s) = f(e^{2\pi i s})$.

1. Hãy chứng tỏ rằng $c$ chính quy và $\operatorname{tn}(c) = 1$ hoặc $\operatorname{tn}(c) = -1$. Vậy hình số tám không phải là biên của một đĩa được dìm.
2. Cho $p$ là một điểm không nằm trên $c$. Hãy chứng tỏ rằng số vòng quấn của $c$ quanh $p$ bằng số điểm của $f^{-1}(p)$, hoặc bằng số đối của số này, với cùng một dấu cho mọi $p$.
3. Hãy chứng tỏ rằng $c(\theta) = (\cos \theta, \sin 3\theta)$ có chỉ số quay $1$, và nó không phải là biên của một đĩa được dìm.
:::

::: exercise exr:hpri-rank-ample {level=2}
1. Cho $S \subset \mathbb{R}^n$ là hợp của hữu hạn không gian con affine có đối chiều ít nhất là $2$. Hãy chứng tỏ rằng $\mathbb{R}^n \setminus S$ liên thông và bao lồi của nó là $\mathbb{R}^n$.
2. Cho $1 \leq r \leq \min(m, n)$. Hãy chứng tỏ rằng quan hệ $\operatorname{rank} L \geq r$ cho các ánh xạ từ $M$ đến $N$ là mở, và nó dồi dào khi và chỉ khi $r < n$.
:::

::: exercise exr:hpri-genus-two {level=2}
1. Cho $\Sigma$ là một mặt đóng, có định hướng và có giống $2$, và cho $q \in \Sigma$. Từ phép dìm của @ex:hpri-torus-point, hãy dựng một phép dìm từ $\Sigma \setminus \{q\}$ vào mặt phẳng.
2. Hãy chứng tỏ rằng dải Möbius mở không có phép dìm nào vào mặt phẳng. Giả thiết nào ở phía hình thức không được thỏa mãn?
:::

::: exercise exr:hpri-loop-plane {level=2}
Cho $\Omega \subseteq \mathbb{R}^2$ mở và liên thông, $b \in \Omega$ và $g \in \operatorname{conv} \Omega$. Hãy chứng minh @lem:hpri-loop trong trường hợp này, cho một vòng và không thay đổi tốc độ, theo cách sau. Một đường gấp khúc đóng trong $\Omega$ xuất phát từ $b$ đi qua hữu hạn điểm $q_1, \dots, q_r$. Vòng chạy dọc theo đường gấp khúc trong một thời gian ngắn $\varepsilon$, và nó *đợi* tại mỗi $q_i$ trong một thời gian $\tau_i$.

1. Hãy chọn các điểm $q_i$, và tính trung bình từ các số $\tau_i$ và $\varepsilon$.
2. Hãy chứng tỏ rằng có thể chọn $\varepsilon$ và các $\tau_i$ sao cho trung bình là $g$.
3. Hãy làm cho vòng trơn mà không thay đổi trung bình của nó.
4. Chứng minh dùng ở đâu tính liên thông của $\Omega$, và dùng ở đâu tính mở?
:::

::: exercise exr:hpri-torus-curves {level=2}
Cho $T = \mathbb{R}^2 / \mathbb{Z}^2$. Nhờ các tọa độ của $\mathbb{R}^2$, phân thớ $TT$ là tầm thường.

1. Hãy chứng tỏ rằng các lớp đồng luân của các phép dìm hình thức $S^1 \to T$ ứng với các phần tử của $\mathbb{Z}^2 \times \mathbb{Z}$.
2. Từ đó hãy suy ra các lớp phép dìm $S^1 \to T$ sai khác đồng luân chính quy.
3. Hãy cho hai phép dìm đồng luân với nhau như các vòng trong $T$ nhưng không đồng luân chính quy với nhau. Hãy tìm một phép dìm cho lớp $(a, b, k)$ với $k \neq 0$ và $(a, b) = (0, 0)$, và một phép dìm khi $k = 0$ và $(a, b) \neq (0, 0)$.
:::

::: exercise exr:hpri-diffeo-turning {level=2}
Cho $\psi \colon \mathbb{R}^2 \to \mathbb{R}^2$ là một vi phôi, và cho $c$ là một đường cong đóng chính quy. Hãy chứng tỏ rằng $\operatorname{tn}(\psi \circ c) = \operatorname{tn}(c)$ nếu $\det d\psi > 0$, và $\operatorname{tn}(\psi \circ c) = -\operatorname{tn}(c)$ nếu $\det d\psi < 0$.

*Gợi ý.* Trước hết hãy chứng tỏ rằng $\psi_t(x) = \bigl( \psi(tx) - \psi(\mathbf{0}) \bigr)/t$ mở rộng trơn được đến $t = 0$.
:::

::: exercise exr:hpri-frames {level=2 compute=true}
Các ánh xạ $F_{t,1}$ của @prop:hpri-explicit với $|t| \leq 3/2$ là phần giữa của phép lộn mặt cầu. Một *điểm bội ba* của $F_{t,1}$ là một điểm của không gian là ảnh của ít nhất ba điểm của mặt cầu.

1. Cho $F_{t,1} = E \circ C \circ G_{t,1}$. Hãy chứng tỏ rằng các điểm bội ba của $F_{t,1}$, trừ ảnh của hai cực, ứng với các điểm bội ba của $G_{t,1}$. Hãy chứng tỏ rằng số điểm bội ba với $-t$ bằng số điểm bội ba với $t$.
2. Hãy chứng tỏ rằng với $t = 0$, gốc của không gian $(w, z)$ là ảnh của bốn điểm của hình trụ.
3. Hãy viết một chương trình tìm các điểm bội ba của $G_{t,1}$ bằng phương pháp Newton từ nhiều điểm xuất phát. Hãy chạy nó với $100$ giá trị $t = 0.015 \, i$, trong đó $i = 1, \dots, 100$, và với $t = 0$. Bạn tìm thấy bao nhiêu điểm? Chương trình chứng minh được gì, và không chứng minh được gì?
:::

::: exercise exr:hpri-lean-loop {level=2 lean=true}
Cho $g \in \mathbb{R}^3$. Hãy chứng minh trong Lean rằng có một vòng trơn có trung bình $g$ trong phần bù của trục thứ ba. (Đây là @ex:hpri-line-complement không có điều kiện về điểm xuất phát.)

```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv

open Real

example (g : ℝ × ℝ × ℝ) : ∃ γ : ℝ → ℝ × ℝ × ℝ,
    ContDiff ℝ ⊤ γ ∧ (∀ s, γ (s + 1) = γ s) ∧
    (∀ s, (γ s).1 ≠ 0 ∨ (γ s).2.1 ≠ 0) ∧
    ∫ s in (0 : ℝ)..1, (γ s).1 = g.1 ∧
    ∫ s in (0 : ℝ)..1, (γ s).2.1 = g.2.1 ∧
    ∫ s in (0 : ℝ)..1, (γ s).2.2 = g.2.2 := by
  sorry
```
:::

::: exercise exr:hpri-space-classes {level=3}
1. Dùng @thm:hpri-smale-hirsch, hãy chứng tỏ rằng với mỗi $n \geq 3$, mọi phép dìm $S^1 \to \mathbb{R}^n$ đồng luân chính quy với nhau.
2. Cho $N$ là một đa tạp khả song có số chiều $n \geq 3$. Hãy chứng tỏ rằng hai phép dìm $S^1 \to N$ đồng luân chính quy với nhau khi và chỉ khi chúng đồng luân với nhau như các vòng, trong đó điểm gốc được phép di chuyển. Hãy chứng tỏ rằng mỗi vòng trong $N$ đồng luân với một phép dìm.
3. Có bao nhiêu lớp phép dìm từ $S^1$ vào $S^3$, vào $SO(3)$ và vào $S^1 \times \mathbb{R}^2$?
:::

::: exercise exr:hpri-sphere-two-classes {level=3}
Hai đường cong đóng chính quy trên $S^2$ đồng luân chính quy với nhau khi và chỉ khi chúng có cùng dấu $\varepsilon$ của @ex:hpri-sphere-curves. Hãy chứng minh điều này theo các bước sau. Cho $\psi(z) = \bigl( 2z, |z|^2 - 1 \bigr) / (|z|^2 + 1)$ là ánh xạ ngược của phép chiếu nổi từ cực bắc.

1. Hãy chứng tỏ rằng $\psi(1/z)$ là ảnh của $\psi(z)$ qua một phép quay của mặt cầu. Hãy kết luận rằng với một đường cong đóng chính quy $c$ trong $\mathbb{C} \setminus \{0\}$, các đường cong $\psi \circ c$ và $\psi \circ (1/c)$ đồng luân chính quy với nhau trên mặt cầu.
2. Hãy chứng tỏ rằng $\operatorname{tn}(1/c) = \operatorname{tn}(c) - 2w$, trong đó $w$ là số vòng quấn của $c$ quanh $0$.
3. Cho $|k| \geq 2$. Hãy tìm một đường cong có chỉ số quay $k$ và số vòng quấn $1$ quanh $0$, và một đường cong có chỉ số quay $k$ và số vòng quấn $-1$.
4. Hãy hoàn thành chứng minh. Ta xử lý các đường cong đi qua cực bắc như thế nào?
:::

::: exercise exr:hpri-twice-dimension {level=3}
Cho $M$ là một đa tạp có số chiều $m \geq 1$ không có biên, compact hoặc không. Cho $f \colon M \to \mathbb{R}^{2m}$ là một ánh xạ trơn và cho $\delta \colon M \to (0, \infty)$ là một hàm liên tục.

1. Cho $M$ compact. Kết quả nào của Chương 2 cho các phép dìm ở gần $f$, và gần theo khoảng cách nào?
2. Hãy chứng tỏ rằng $M$ có một phép dìm $g_0$ nào đó vào $\mathbb{R}^{2m}$. Hãy lấy $M \subseteq \mathbb{R}^K$ và hạn chế các ánh xạ tuyến tính $\mathbb{R}^K \to \mathbb{R}^{2m}$ lên $M$.
3. Từ @thm:hpri-ample, hãy suy ra rằng có một phép dìm $g$ với $|g - f| < \delta$.
4. Cho $f \colon S^1 \to \mathbb{C}$ là một ánh xạ trơn, $k$ là một số nguyên và $\varepsilon > 0$. Hãy chứng tỏ rằng có một đường cong đóng chính quy $c$ với $|c - f| < \varepsilon$ và $\operatorname{tn}(c) = k$. Tại sao điều này không mâu thuẫn với phần 1, khi $f$ chính quy và có một chỉ số quay khác?
:::

::: exercise exr:hpri-corrugation-constant {level=3}
Trong tình huống của @prop:hpri-corrugation, cho $\chi = 1$, và giả sử $|\gamma_q(s)| \leq \ell$ với mọi $q \in K$ và mọi $s$.

1. Hãy chứng tỏ rằng $|\Gamma(q, u)| \leq \frac{1}{2} \int_0^1 |\gamma_q(s) - \partial_jf(q)| \, ds$ với mọi $u$.
2. Từ đó hãy suy ra rằng $|f_N(q) - f(q)| \leq \frac{1}{2N} \sqrt{\ell^2 - |\partial_jf(q)|^2}$.
3. Bằng một dãy các vòng trơn trong $\mathbb{R}$, hãy chứng tỏ rằng không thể thay số $\frac{1}{2}$ trong phần 2 bằng một số nhỏ hơn.
4. Hãy áp dụng phần 2 cho đường tròn với $\ell = 6\pi$ trong @ex:hpri-long-curve và so sánh với bảng. Với những $N$ nào thì đường cong $c_N$ chắc chắn cách đường tròn không quá $0.01$?
:::

::: exercise exr:hpri-stable-range {level=3}
Cho $M$ là một đa tạp có số chiều $m \geq 1$ không có biên, và cho $n \geq 2m + 1$. Không dùng định lý Smale-Hirsch, hãy chứng tỏ rằng hai phép dìm bất kỳ $f_0, f_1 \colon M \to \mathbb{R}^n$ đồng luân chính quy với nhau. Nói riêng, điều này đúng với $M = S^m$, và với $m = 1$, $n = 3$ nó cho một chứng minh thứ hai của @prop:hpri-space-curves.

*Gợi ý.* Hãy lấy $M \subseteq \mathbb{R}^K$ và xét $f_t(x) = (1 - t)f_0(x) + tf_1(x) + t(1 - t)Bx$ với các ánh xạ tuyến tính $B \colon \mathbb{R}^K \to \mathbb{R}^n$. Sau đó, với $m = 1$, hãy chứng tỏ rằng không thể thay $2m + 1$ bằng $2m$.
:::

::: exercise exr:hpri-boy {level=4 source=francismorin1980}
Năm 1903, Boy tìm ra một phép dìm của mặt phẳng xạ ảnh $\mathbb{RP}^2 = S^2/\{\pm 1\}$ vào $\mathbb{R}^3$ [@boy1903].

1. Với $x \in S^2$ và $v \in T_xS^2$, đặt $A_x(v) = x \times v$. Hãy chứng tỏ rằng $A$ cho một phép dìm hình thức từ $\mathbb{RP}^2$ vào $\mathbb{R}^3$. Hãy kết luận rằng $\mathbb{RP}^2$ có một phép dìm $b$ vào $\mathbb{R}^3$.
2. Cho $g \colon S^2 \to \mathbb{R}^3$ là hợp thành của phép chiếu $S^2 \to \mathbb{RP}^2$ với $b$. Cho $H_t$ là một đồng luân chính quy từ phép bao hàm $\iota$ đến $g$. Từ $H_t$, hãy tạo ra một phép lộn mặt cầu có $g$ ở giữa.
3. Cho $\nu$ là vectơ pháp tuyến đơn vị của $g$ trong @eq:hpri-normal. Hãy chứng tỏ rằng $\nu(-x) = -\nu(x)$. Hãy chứng tỏ rằng với $|\varepsilon|$ nhỏ, ánh xạ $g_\varepsilon = g + \varepsilon \nu$ là một phép dìm với $g_\varepsilon(-x) = g_{-\varepsilon}(x)$. Hãy mô tả hai tờ của $g_\varepsilon$ làm gì khi $\varepsilon$ đi từ một số dương đến một số âm.
4. Phép lộn mặt cầu của @prop:hpri-explicit cũng có một giai đoạn giữa đối xứng. Hãy so sánh tính đối xứng của giai đoạn này với tính đối xứng trong phần 2.
:::

## Cùng trao đổi

- Một người bạn nói: “Không thể lộn mặt trong của đường tròn trong mặt phẳng ra ngoài. Nếu cắt mặt cầu bằng một mặt phẳng, ta thấy một đường tròn, nên cũng không thể lộn mặt cầu trong không gian.” Lập luận này sai ở đâu? Một mặt cầu được dìm trông như thế nào khi một mặt phẳng cắt nó?
- Hãy lấy một sợi dây mảnh được nối kín thành một vòng và đặt trên bàn. Những cách di chuyển nào của sợi dây là đồng luân chính quy, và ma sát hoặc một chỗ uốn gắt thêm gì vào các quy tắc? Hãy thử biến hình số tám thành một đường tròn trên mặt bàn, rồi thử lại khi được nhấc một phần của dây lên khỏi bàn.
- Trong lĩnh vực của bạn, những điều kiện nào có các nghiệm hình thức mà ai cũng thấy được, còn các nghiệm thực sự lại khó tìm? Với những điều kiện ấy, một sóng nhỏ có giúp được gì không?

*Dự án.* Hãy làm một bộ phim về phép lộn mặt cầu của @sec:hpri-computing: vẽ $100$ khung hình của @exr:hpri-frames, hoặc in ra một số giai đoạn. Hãy tìm một quy tắc tô màu làm cho các điểm bội ba và điểm bội bốn hiện rõ. Sau đó hãy so sánh bộ phim của bạn với nửa đầu của một phép lộn từ một nguồn khác, và liệt kê các khung hình tại đó số đường cong kép thay đổi.

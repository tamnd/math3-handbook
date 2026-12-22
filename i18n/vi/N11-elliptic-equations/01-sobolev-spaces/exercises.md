---
title: "Bài tập"
source: content/N11-elliptic-equations/01-sobolev-spaces/exercises.md
source_hash: "085b22b9"
translator: agent
reviewed_by: ""
---

Nếu không nói gì khác, $U$ là một tập con mở khác rỗng của $\mathbb{R}^n$, và $1 \le p < \infty$.

::: exercise exr:esb-positive-part {level=1}
Hãy tìm đạo hàm yếu của $\max(x, 0)$ trên $\mathbb{R}$ từ định nghĩa. Hãy chứng tỏ rằng hàm bậc thang $\mathbf{1}_{(0, \infty)}$ không có đạo hàm yếu.
:::

::: exercise exr:esb-power-line {level=1}
Với những số thực $a$ nào thì $|x|^a$ thuộc $H^1(-1, 1)$?
:::

::: exercise exr:esb-hat {level=1}
Cho $u(x) = \max(1 - \frac{|x|}{h}, 0)$ trên $\mathbb{R}$, với $h > 0$. Hãy tính $\int u^2 \, dx$ và $\int u'^2 \, dx$. Hai phần của chuẩn $H^1$ xử sự thế nào khi $h \to 0$?
:::

::: exercise exr:esb-direction {level=1}
Cho $n \ge 2$ và $v(x) = \frac{x}{|x|}$ trên $B_1$. Hãy chứng tỏ rằng $|\nabla v|^2 = \frac{n - 1}{|x|^2}$ khi $x \ne 0$, trong đó $|\nabla v|^2$ là tổng của mọi $(\partial_i v_j)^2$. Hãy chứng tỏ rằng các thành phần của $v$ thuộc $W^{1,p}(B_1)$ khi và chỉ khi $p < n$.
:::

::: exercise exr:esb-constant {level=2}
Hãy hoàn tất chứng minh của @prop:esb-constant. Hãy chứng tỏ rằng một hàm bằng hằng số hầu khắp nơi trên mỗi hình cầu $B \Subset U$ thì bằng hằng số hầu khắp nơi trên $U$, nếu $U$ liên thông.
:::

::: exercise exr:esb-product {level=2}
1. Hãy chứng minh $\lVert u \rVert_{L^\infty(\mathbb{R})} \le \lVert u \rVert_{H^1(\mathbb{R})}$ với $u \in H^1(\mathbb{R})$. Từ đó suy ra rằng tích của hai hàm trong $H^1(\mathbb{R})$ thuộc $H^1(\mathbb{R})$.
2. Trong mặt phẳng, cho $u = \eta \, \big( \log \frac{e}{|x|} \big)^{1/3}$ với một hàm cắt $\eta$ cho $\bar B_{1/2}$ có giá trong $B_1$. Hãy chứng tỏ rằng $u \in H^1(\mathbb{R}^2)$ và $u^2 \notin H^1(\mathbb{R}^2)$.
:::

::: exercise exr:esb-interval {level=2}
Cho $u \in W^{1,p}(a, b)$ trên một khoảng bị chặn. Hãy chứng tỏ rằng $u$ bằng hầu khắp nơi một hàm $\tilde u$ liên tục trên $[a, b]$, rằng $\tilde u$ liên tục tuyệt đối, và rằng $|\tilde u(x) - \tilde u(y)| \le |x - y|^{1 - 1/p} \, \lVert u' \rVert_{L^p(a, b)}$. Ngược lại, cho $w$ liên tục tuyệt đối trên $[a, b]$ với $w' \in L^p(a, b)$. Hãy chứng tỏ rằng $w \in W^{1,p}(a, b)$.
:::

::: exercise exr:esb-indicator {level=2}
Hãy chứng tỏ rằng $\mathbf{1}_{B_1}$ không thuộc $W^{1,1}(B_2)$. Nó có thuộc $W^{1,p}(U)$ với $U = B_2 \setminus \partial B_1$ không?
:::

::: exercise exr:esb-one {level=2}
Cho $U$ bị chặn. Hãy chứng tỏ rằng hàm hằng $1$ không thuộc $W_0^{1,p}(U)$. Hãy thác triển nó bằng $0$.
:::

::: exercise exr:esb-lines {level=3}
Cho $u \in L^p(U)$. Hãy chứng tỏ rằng $u \in W^{1,p}(U)$ khi và chỉ khi $u$ bằng hầu khắp nơi một hàm $\tilde u$ có hai tính chất sau. Trên hầu hết mọi đường thẳng song song với mỗi trục, $\tilde u$ liên tục tuyệt đối trên mọi khoảng compact trong $U$, và các đạo hàm riêng cổ điển của nó thuộc $L^p(U)$. Dùng các hàm trơn $u_j$ với $\lVert u_{j+1} - u_j \rVert_{W^{1,p}(U)} \le 2^{-j}$.
:::

::: exercise exr:esb-max {level=3}
1. Cho $u, v \in W^{1,p}(U)$. Hãy chứng tỏ rằng $\max(u, v)$ và $\min(u, v)$ thuộc $W^{1,p}(U)$, và tìm gradient của chúng.
2. Cho $U$ là một miền Lipschitz. Hãy chứng tỏ rằng $T(u_+) = (Tu)_+$. Từ đó suy ra rằng $(u - v)_+ \in W_0^{1,p}(U)$ khi và chỉ khi $Tu \le Tv$ hầu khắp nơi trên $\partial U$.
:::

::: exercise exr:esb-second-reflection {level=3}
Cho $\mathbb{R}^n_+ = \{ x_n > 0 \}$. Với một hàm $u$ trên $\mathbb{R}^n_+$, đặt $Eu = u$ trên $\mathbb{R}^n_+$ và
$$ Eu(x', x_n) = 3 \, u(x', -x_n) - 2 \, u(x', -2x_n) \qquad \text{khi } x_n < 0 . $$
Hãy chứng tỏ rằng $E$ là một ánh xạ bị chặn từ $W^{2,p}(\mathbb{R}^n_+)$ vào $W^{2,p}(\mathbb{R}^n)$. Vì sao $Eu(x', x_n) = u(x', -x_n)$ không dùng được?
:::

::: exercise exr:esb-point-capacity {level=3}
Cho $n \ge 2$ và $0 \in U$. Hãy chứng tỏ rằng các hàm thử trên $U$ bằng $0$ gần điểm $0$ trù mật trong $H_0^1(U)$, nên $H_0^1(U \setminus \{0\}) = H_0^1(U)$. Dùng các hàm $\min \big( (f - k)_+, 1 \big)$ với $f(x) = \log \log \frac{e}{|x|}$. Điều gì xảy ra khi $n = 1$?
:::

::: exercise exr:esb-half-cutoff {level=3}
Cho $\chi$ là một hàm thực lớp $C^1$ trên $[0, \infty)$ với $\chi(0) = 1$, sao cho $A = \int_0^\infty \chi^2 \, ds$ và $B = \int_0^\infty \chi'^2 \, ds$ hữu hạn. Trong phần 2 của @prop:esb-half-trace, lấy $\hat u(\xi, t) = \hat g(\xi) \, \chi(t \, m(\xi))$.

1. Hãy chứng tỏ rằng $\lVert u \rVert_{H^1(\mathbb{R}^n_+)}^2 \le (4\pi^2 A + B) \, \lVert g \rVert_{H^{1/2}(\mathbb{R}^{n-1})}^2$. Giả sử $\hat g$ bị chặn và có giá compact.
2. Hãy chứng tỏ rằng $4\pi^2 A + B \ge 2\pi$ với mỗi $\chi$, và tìm một $\chi$ để dấu bằng xảy ra.
:::

::: exercise exr:esb-gagliardo {level=4 source=gagliardo1957}
Ở đây $\mathbb{R}^2_+$ là nửa mặt phẳng $\{ (x, t) : t > 0 \}$.

1. Cho $1 < p < \infty$, và cho $u \in C_c^\infty(\mathbb{R}^2)$ và $g(x) = u(x, 0)$. Hãy chứng minh, với một hằng số $C$ chỉ phụ thuộc vào $p$, rằng
$$ \int_{\mathbb{R}} \int_{\mathbb{R}} \frac{|g(x) - g(y)|^p}{|x - y|^p} \, dx \, dy \le C \int_{\mathbb{R}^2_+} |\nabla u|^p \, dx \, dt . $$
Hãy đi từ $(x, 0)$ lên $(x, h)$, rồi tới $(x + h, h)$, và xuống $(x + h, 0)$.
2. Hãy chứng tỏ rằng mỗi $g \in L^1(\mathbb{R})$ là vết của một hàm trong $W^{1,1}(\mathbb{R}^2_+)$. Viết $g = \sum_j g_j$ với $g_j \in C_c^\infty(\mathbb{R})$, và dùng các hàm $g_j(x) \, (1 - t/h_j)_+$ với $h_j$ nhỏ.

Gagliardo chứng minh cả hai kết quả trong mọi số chiều. Ông cũng chứng minh chiều ngược lại của phần 1: một hàm trong $L^p$ mà với nó tích phân kép hữu hạn thì là một vết.
:::

::: exercise exr:esb-h-equals-w {level=4 source=meyersserrin1964}
Cho $u \in W^{k,p}(U)$, và cho $v$ là hàm trơn trong chứng minh của @thm:esb-meyers-serrin.

1. Hãy chứng tỏ rằng $v - u \in W_0^{k,p}(U)$.
2. Giả sử thêm rằng $u$ liên tục trong $U$. Hãy chứng tỏ rằng có thể chọn $v$ sao cho $|v(x) - u(x)| \to 0$ khi $x \to \partial U$, và khi $|x| \to \infty$ nếu $U$ không bị chặn.
3. Từ đó suy ra với $U$ bị chặn: nếu $u \in W^{1,p}(U)$ liên tục trên $\bar U$ thì có một $v \in W^{1,p}(U)$ trơn trong $U$, liên tục trên $\bar U$, và bằng $u$ trên $\partial U$.
:::

::: exercise exr:esb-compute-powers {level=2 compute=true}
Hãy tính năng lượng của $|x|^{-a}$ trong hình cầu đơn vị của $\mathbb{R}^3$ ngoài $B_\varepsilon$ với $a = 0.4$, $0.5$, $0.6$ và $\varepsilon = 10^{-2}$, $10^{-4}$, $10^{-6}$. Trong mỗi trường hợp, nó tăng thế nào? Với $a = 0.4$, $\varepsilon$ phải nhỏ tới mức nào nếu cho phép thiếu $1$ phần trăm năng lượng?
:::

::: exercise exr:esb-lean-abs {level=2 lean=true}
Trong Lean với Mathlib, cho `φ : ℝ → ℝ` có đạo hàm liên tục, với `φ (-1) = 0` và `φ 1 = 0`. Hãy chứng minh rằng tích phân của `|x| * deriv φ x` trên `(-1, 1)` là số đối của tích phân của `SignType.sign x * φ x`. Hãy tách khoảng tại `0` và dùng `intervalIntegral.integral_mul_deriv_eq_deriv_mul`.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao một hàm khả vi hầu khắp nơi vẫn có thể giấu một bước nhảy.
- Một vết cần một gradient trong $L^p$. Bạn sẽ nói gì với một người muốn có giá trị biên cho mọi hàm trong $L^2$?
- Mỗi định lý của chương này cần tính chất nào của biên? Những định lý nào không cần tính chất nào của biên?
- Dự án: cắt một đĩa từ một tấm cao su, và kéo mép của nó thành hình một góc và thành hình một bậc dốc đứng. Tấm cao su rách ở đâu, và năng lượng nói gì?

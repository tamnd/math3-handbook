---
title: "Bài tập"
source: content/N20-geometric-measure-theory/03-area-coarea/exercises.md
source_hash: "20cd9c90"
translator: agent
reviewed_by: ""
---

Độ đo $\mathcal{H}^s$ có hằng số của @def:hcov-hausdorff, và $f$ và $u$ là Lipschitz nếu không nói gì khác.

::: exercise exr:arco-three-jacobians {level=1}
Tìm Jacobi của mỗi ma trận, từ một tích của ma trận với chuyển vị của nó và từ các định thức con:
$$ \begin{pmatrix} 3 & 4 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 2 \\ 2 & 1 \\ 2 & -2 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix} . $$
:::

::: exercise exr:arco-helix {level=1}
Tìm độ dài của đường đinh ốc $\gamma(t) = (a \cos t, a \sin t, bt)$, $0 \le t \le 4\pi$, trong đó $a > 0$. Với những $b$ nào thì nó bằng $\mathcal{H}^1$ của ảnh?
:::

::: exercise exr:arco-cone {level=1}
Tìm diện tích của mặt nón $\{ (x, \frac{h}{r} |x|) : x \in \mathbb{R}^2 , |x| \le r \}$ với $r, h > 0$. Vì sao đỉnh nhọn của nó không gây trở ngại gì?
:::

::: exercise exr:arco-cylinder {level=1}
Tìm bóng trung bình của một hình trụ đặc có bán kính $r$ và chiều cao $h$ từ @thm:arco-cauchy. Sau đó dùng @eq:arco-shadow để tìm bóng theo một hướng tạo góc $\varphi$ với trục, và kiểm tra giá trị trung bình.
:::

::: exercise exr:arco-revolution {level=2}
Cho $\rho \colon [a, b] \to [0, \infty)$ Lipschitz. Chứng minh rằng mặt $\{ (\rho(z) \cos \theta, \rho(z) \sin \theta, z) \}$ có diện tích $2\pi \int_a^b \rho \sqrt{1 + \rho'^2} \, dz$. Diện tích đó là bao nhiêu với $\rho(z) = |z|$ trên $[-1, 1]$?
:::

::: exercise exr:arco-constant {level=2}
1. Cho $f \colon \mathbb{R}^m \to \mathbb{R}^N$, $1 \le m \le N$, là hằng trên một tập đo được $E$. Từ công thức diện tích, suy ra rằng $Jf = 0$ hầu khắp nơi trên $E$.
2. Cho $u(x)$ là khoảng cách từ $x$ đến $[0, 1]$ trên đường thẳng. Tính cả hai vế của công thức diện tích với $A = [-1, 2]$.
:::

::: exercise exr:arco-ball {level=2}
Đặt $s_n = \mathcal{H}^{n-1}(S^{n-1})$. Suy ra $\omega_n = \frac{s_n}{n}$ từ công thức đối diện tích với $f(x) = |x|$. Với $f(x) = x_1$ và $n \ge 2$, chứng minh $\omega_n = \omega_{n-1} \int_{-1}^1 (1 - t^2)^{(n-1)/2} \, dt$. Tìm $\omega_3$ và $s_3$ từ $\omega_2 = \pi$.
:::

::: exercise exr:arco-riesz {level=2}
Cho $B$ là hình cầu đơn vị của $\mathbb{R}^m$, $u \colon B \to \mathbb{R}$ Lipschitz với $u(0) = 0$, và $M$ là đồ thị của $u$. Với những $s \ge 0$ nào thì $\int_M |z|^{-s} \, d\mathcal{H}^m(z)$ hữu hạn? Tính nó với $m = 2$ và $u(x) = |x|$.
:::

::: exercise exr:arco-critical {level=2}
Cho $u \colon \mathbb{R}^2 \to \mathbb{R}$, và gọi $Z$ là tập các điểm mà tại đó $u$ khả vi với $Du = 0$.

1. Chứng minh $\mathcal{H}^1(Z \cap \{u = t\}) = 0$ với hầu hết mọi $t$.
2. Tập $u(Z)$ không nhất thiết có độ đo $0$. Gọi $C$ là tập các số $\sum_{k \ge 1} a_k 3^{-k}$ với $a_k \in \{0, 1\}$, và đặt $v = \sum_k (2a_k + b_k) 4^{-k}$ tại điểm $\sum_k (a_k, b_k) 3^{-k}$ của $C \times C$. Mở rộng $v$ bằng @thm:lipf-whitney.
:::

::: exercise exr:arco-crofton {level=2}
Cho $\Gamma$ là một hợp hữu hạn của các đoạn thẳng trong mặt phẳng. Hai đoạn bất kỳ trong số đó gặp nhau tại không quá một điểm. Gọi $\ell$ là tổng độ dài. Chứng minh
$$ \int_{S^1} \int_{e^\perp} \mathcal{H}^0 \big( \Gamma \cap \pi_e^{-1}(q) \big) \, d\mathcal{H}^1(q) \, d\sigma(e) = 4 \ell . $$
Bắt đầu với một đoạn thẳng. So sánh với @thm:arco-cauchy cho một đa giác lồi. Crofton đã nghiên cứu các giá trị trung bình như vậy cho các đường thẳng vẽ ngẫu nhiên [@crofton1868].
:::

::: exercise exr:arco-pappus {level=2}
Cho $H = \{ (\rho, z) : \rho > 0 \}$ quay quanh trục $z$ của $\mathbb{R}^3$. Cho $A \subset H$ đo được với $0 < |A| < \infty$, và cho $\gamma \colon [a, b] \to H$ đơn ánh và Lipschitz, có độ dài $\ell > 0$. Chứng minh rằng $A$ cho một vật thể có thể tích $2\pi \bar\rho_A |A|$ và $\gamma$ cho một mặt có diện tích $2\pi \bar\rho_\gamma \ell$, trong đó $\bar\rho_A$ và $\bar\rho_\gamma$ là các khoảng cách trung bình đến trục. Kiểm tra với mặt xuyến.
:::

::: exercise exr:arco-graph-two {level=2}
Cho $U \subset \mathbb{R}^2$ mở và $u = (v, w) \colon U \to \mathbb{R}^2$ thuộc lớp $C^1$. Biểu diễn diện tích của đồ thị $\{ (x, u(x)) \} \subset \mathbb{R}^4$ qua $|Dv|$, $|Dw|$ và $\det Du$. Tính nó với $u(z) = z^2$ trên hình tròn đơn vị.
:::

::: exercise exr:arco-quartic {level=2 compute=true}
Cho $u(x, y) = (x^2 - 1)^2 + y^2$. Tìm độ dài của các đường $u = t$ với $t = \frac14, 1, 2, 4$ bằng @alg:arco-level-area. Sau đó tính chúng từ tham số hóa $x^2 = 1 + \sqrt{t} \cos s$, $y = \sqrt{t} \sin s$. Chứng minh $|Du| \le 4 \sqrt{t (1 + \sqrt{t})}$ trên đường mức, và dùng nó để chọn $\delta$. Ở mức nào thì lưới cho kết quả kém hơn nhiều, và vì sao?
:::

::: exercise exr:arco-eilenberg-ball {level=2}
Cho $1 \le k < n$, và đặt $f(x) = (x_1, \dots, x_k)$. Tìm thương của vế trái và vế phải của @eq:arco-eilenberg cho hình cầu đơn vị của $\mathbb{R}^n$ và $s = n$. Tính giá trị của nó với $(n, k) = (2, 1)$ và $(3, 1)$. Chứng minh rằng nó nhỏ hơn $1$, và rằng mọi tập đo được $A$ với $0 < |A| < \infty$ có cùng thương đó.
:::

::: exercise exr:arco-tube-boundary {level=3}
Cho $F \subset \mathbb{R}^n$ compact và khác rỗng, và đặt $d(x) = d(x, F)$ và $V(r) = |\{d \le r\}|$.

1. Chứng minh $V'(r) = \mathcal{H}^{n-1}(\partial \{d \le r\})$ với hầu hết mọi $r > 0$.
2. Cho $F$ hữu hạn và đặt $P(r) = \mathcal{H}^{n-1}(\{d = r\})$. Chứng minh rằng $r^{1-n} P(r)$ không tăng với $r > 0$.
:::

::: exercise exr:arco-superlevel {level=3}
Cho $u \colon \mathbb{R}^n \to [0, \infty)$ sao cho $V(t) = |\{u > t\}|$ hữu hạn với mọi $t > 0$, và giả sử $Du \ne 0$ hầu khắp nơi trên $\{u > 0\}$. Chứng minh rằng $V$ liên tục tuyệt đối trên mỗi đoạn $[a, b]$ với $0 < a < b$, và
$$ -V'(t) = \int_{\{u = t\}} \frac{1}{|Du|} \, d\mathcal{H}^{n-1} \qquad \text{với hầu hết mọi } t > 0 . $$ {#eq:arco-superlevel}
Kiểm tra điều này với $u(x) = \max(0, 1 - |x|^2)$ trong $\mathbb{R}^3$. Điều gì xảy ra với $V$ nếu $Du = 0$ trên một tập mức có độ đo dương?
:::

::: exercise exr:arco-lean {level=3 lean=true}
Cho $f$ đưa một tập đo được $S \subset \mathbb{R}^n$ vào $\mathbb{R}^n$, đơn ánh và có đạo hàm $f'(x)$ đơn ánh tại mỗi điểm của $S$. Chứng minh trong Lean với Mathlib rằng $\int_{f(S)} g = \int_S |\det f'(x)| \, g(f(x)) \, dx$ với $g \ge 0$, và rằng $S$ có độ đo $0$ nếu $f(S)$ có độ đo $0$.
:::

::: exercise exr:arco-weyl {level=4 source=weyl1939b}
Cho $M \subset \mathbb{R}^3$ là một mặt nhúng compact lớp $C^\infty$ với một trường pháp tuyến đơn vị trơn $N$. Gọi $K(p)$ là định thức của $dN_p \colon T_pM \to T_pM$, và cho $\varepsilon$ là một số như trong @thm:vbd-tubular. Chứng minh rằng với $0 < r < \varepsilon$, ta có
$$ |\{ x : d(x, M) \le r \}| = 2r \, \mathcal{H}^2(M) + \frac{2 r^3}{3} \int_M K \, d\mathcal{H}^2 . $$ {#eq:arco-weyl}
Kiểm tra với mặt cầu bán kính $a$. Mặt xuyến cho bạn biết gì về $\int K$?
:::

## Cùng trao đổi

1. Vì sao công thức diện tích đếm các điểm, và bạn sẽ mất gì nếu nó không làm thế?
2. Bề mặt của một ổ bánh mì có một diện tích nào đó. Bạn làm gì để đo nó bằng các bóng, và nếu ổ bánh có một lỗ thì sao?
3. Theo nghĩa nào thì công thức đối diện tích là định lý Fubini?

Dự án: chụp ảnh một hòn đá lồi từ xa theo $20$ hướng ngẫu nhiên. Ước lượng diện tích của nó bằng @thm:arco-cauchy, và nghĩ ra một phương pháp thứ hai để kiểm tra kết quả.

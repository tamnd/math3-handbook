---
title: "Bài tập"
source: content/C8-classical-mechanics/11-perturbation-kam/exercises.md
source_hash: "3ae0faa6"
translator: agent
reviewed_by: ""
---

::: exercise exr:kam-mean-sin {level=1}
Tính trung bình của $\sin^2t$ trên một chu kỳ. Lấy trung bình phương trình $x' = -\varepsilon x\sin^2t$, $x(0) = 1$, và so sánh trung bình với nghiệm chính xác.
:::

::: exercise exr:kam-rotor-area {level=1}
Tính định thức Jacobi của ánh xạ @eq:kam-rotor. Sau đó viết ánh xạ thành hợp của hai phép trượt, và tìm nghịch đảo của nó.
:::

::: exercise exr:kam-fixed-points {level=1}
Tìm mọi điểm bất động của @eq:kam-rotor trên mặt trụ với $K > 0$. Tìm các trị riêng của đạo hàm, và quyết định ở đâu một điểm bất động là một điểm yên ngựa và ở đâu nó là eliptic.
:::

::: exercise exr:kam-accelerator {level=1}
Cho $K = 2\pi$. Theo dõi quỹ đạo của @eq:kam-rotor từ $(q, p) = (\pi/2, 0)$. Kết luận rằng với $K = 2\pi$ không đường tròn bất biến nào đi vòng quanh mặt trụ.
:::

::: exercise exr:kam-kapitza {level=2}
Chứng minh @prop:kam-kapitza.
:::

::: exercise exr:kam-section-area {level=2}
Chứng minh @prop:kam-section-area.
:::

::: exercise exr:kam-homological {level=2}
Cho $\nu = (1, \sqrt2)$. Giải @eq:kam-homological với $h = \cos\varphi_1\cos\varphi_2 + \sin(3\varphi_1 - 2\varphi_2)$. Số hạng nào của nghiệm là lớn nhất, và vì sao? Với những $\nu$ nào không có nghiệm cho $h$ này?
:::

::: exercise exr:kam-golden {level=2}
Cho $\alpha = (\sqrt5 - 1)/2$. Chứng minh rằng $\lvert z_1 + z_2\alpha\rvert \ge \gamma/\lvert z\rvert$ với mọi $z \in \mathbb{Z}^2$, $z \ne 0$, với $\gamma = (3 - \sqrt5)/2$. Gợi ý: nhân với $z_1 + z_2\alpha'$, trong đó $\alpha'$ là nghiệm kia của $x^2 + x - 1$.
:::

::: exercise exr:kam-duffing {level=2}
Chứng minh @prop:kam-lindstedt-duffing. Với các cận, dùng phép thế $x = A\sin u$ trong tích phân chu kỳ.
:::

::: exercise exr:kam-rope {level=2}
Rút ra các quy luật @eq:kam-rope-laws từ tác dụng của các dao động nhỏ. Độ dời theo phương ngang $\ell q_{\max}$ thay đổi thế nào theo $\ell$? Cho một thời gian mà với nó các quy luật là tốt, nếu $g = 9.81$ m/s$^2$ và sợi dây dài ra từ $1$ m đến $2$ m.
:::

::: exercise exr:kam-averaging {level=3}
Chứng minh @thm:kam-averaging.
:::

::: exercise exr:kam-adiabatic {level=3}
Chứng minh @prop:kam-adiabatic.
:::

::: exercise exr:kam-diophantine-measure {level=3}
Chứng minh @prop:kam-diophantine-measure.
:::

::: exercise exr:kam-resonance-pendulum {level=3}
Chứng minh @prop:kam-resonance-pendulum.
:::

::: exercise exr:kam-kolmogorov {level=4 source=kolmogorov1954}
Đây là một bước trong phép lặp của Kolmogorov. Cho $\nu$ thỏa mãn @eq:kam-diophantine, và cho
$$ H = \langle\nu, I\rangle + \tfrac12\langle Q(\varphi)I, I\rangle + \varepsilon\bigl( A(\varphi) + \langle B(\varphi), I\rangle \bigr) , $$ {#eq:kam-exr-kolmogorov}
trong đó ma trận đối xứng $Q$, hàm $A$ và vectơ $B$ trơn trên $T^n$. Để đơn giản $H$ không có số hạng bậc ba hoặc bậc cao hơn theo $I$. Cho trung bình $\bar Q$ của $Q$ khả nghịch. Tìm một hàm sinh $\langle\varphi, I'\rangle + \varepsilon(X(\varphi) + \langle\xi, \varphi\rangle + \langle Y(\varphi), I'\rangle)$ với $\xi \in \mathbb{R}^n$. Chứng tỏ rằng có thể chọn $X$, $\xi$ và $Y$ sao cho trong các biến mới
$$ H = E' + \langle\nu, I'\rangle + \tfrac12\langle Q'(\varphi')I', I'\rangle + O(\varepsilon^2) $$ {#eq:kam-exr-step}
với một hằng số $E'$ và $Q' = Q + O(\varepsilon)$, với $I'$ bị chặn. Bạn dùng việc $\bar Q$ khả nghịch ở đâu?
:::

::: exercise exr:kam-poincare {level=4 source=poincare1892}
Cho $n = 2$, cho $D$ mở và liên thông, và cho $H_0$ thỏa mãn @eq:kam-nondegenerate. Cho $F = F_0 + \varepsilon F_1 + \cdots$ có các hệ số trơn trên $T^2 \times D$, và cho $\{F, H_0 + \varepsilon H_1\} = 0$ ở mỗi bậc của $\varepsilon$. (a) Chứng tỏ rằng $F_0$ chỉ phụ thuộc vào $I$. (b) Cho $f_z(I)$ và $h_z(I)$ là các hệ số Fourier của $F_1$ và $H_1$. Chứng tỏ rằng $\langle z, \nu\rangle f_z = \langle z, \partial F_0/\partial I\rangle h_z$. (c) Cho $h_z(I) \ne 0$ với mọi $z \ne 0$ và mọi $I$. Chứng tỏ rằng $dF_0$ và $dH_0$ phụ thuộc tuyến tính tại mỗi điểm. (d) Cho một $H_1$ giải tích thỏa mãn giả thiết của (c).
:::

::: exercise exr:kam-compute-rotor {level=2 compute=true}
Lập trình @alg:kam-rotor. Vẽ $40$ quỹ đạo gồm $1000$ điểm với $K = 0.5$ và với $K = 2$. Theo dõi quỹ đạo từ $(0.1, 0)$ trong $100\,000$ cú kích, và cho biết $\lvert p\rvert$ lớn nhất. Sau đó thay đổi điểm xuất phát một lượng $10^{-9}$. Điều gì thay đổi với mỗi $K$?
:::

::: exercise exr:kam-lean {level=2 lean=true}
Với $\nu = (1, x)$ chứng minh bằng nguyên lý chuồng bồ câu của @prop:kam-dirichlet có thể cho một $z$ với $0 < z_2 \le N$. Chứng minh điều này trong Lean. Hãy tìm `Real.exists_int_int_abs_mul_sub_le` trong Mathlib.

```lean
example (x : ℝ) (N : ℕ) (hN : 0 < N) :
    ∃ a b : ℤ, 0 < b ∧ b ≤ N ∧ |a + b * x| ≤ 1 / (N + 1) := by
  sorry
```
:::

::: lean exr:kam-lean
:::

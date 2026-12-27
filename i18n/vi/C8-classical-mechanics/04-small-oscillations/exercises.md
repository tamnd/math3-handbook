---
title: "Bài tập"
source: content/C8-classical-mechanics/04-small-oscillations/exercises.md
source_hash: "dbf17fdb"
translator: agent
reviewed_by: ""
---

::: exercise exr:sosc-two-masses {level=1}
Hai khối lượng $m$ bằng nhau nằm giữa hai bức tường và được nối bằng ba lò xo như nhau có độ cứng $k$. Tìm các tần số chuẩn và các hình dạng của các dao động chuẩn cho các chuyển động dọc theo đường thẳng.
:::

::: exercise exr:sosc-free-chain {level=1}
Ba khối lượng $m$ bằng nhau trên một đường thẳng được nối bằng hai lò xo có độ cứng $k$, và không gì khác giữ chúng. Tìm ba nghiệm $\lambda$ và các hình dạng của chúng. Nghiệm nào ứng với một dao động không?
:::

::: exercise exr:sosc-peak {level=1}
Với $y'' + 0.1y' + y = \cos\Omega t$, tìm biên độ của nghiệm tuần hoàn tại $\Omega = 0.9$, $1$, $1.1$ và $2$. Biên độ lớn nhất ở đâu, và nó lớn bao nhiêu?
:::

::: exercise exr:sosc-well {level=1}
Tìm vị trí cân bằng của $L = \frac12v^2 - \frac12q^2 - \frac1q$ trên $q > 0$. Nó có ổn định không? Tìm tần số của các dao động nhỏ.
:::

::: exercise exr:sosc-equilibria {level=2}
Chứng minh @prop:sosc-equilibria.
:::

::: exercise exr:sosc-double {level=2}
Bắt đầu từ hai phương trình @eq:lagm-double-equations. Tuyến tính hóa chúng tại $\theta_1 = \theta_2 = 0$ và tìm $\nu^2 = 2 \mp \sqrt2$. Rồi làm như vậy tại $\theta_1 = 0$, $\theta_2 = \pi$, và mô tả các chuyển động của hệ tuyến tính hóa ở đó.
:::

::: exercise exr:sosc-beat-period {level=2}
Trong @ex:sosc-beats cả hai biên độ trong @eq:sosc-beats có thừa số chậm với tần số $\frac12(\nu_2 - \nu_1)$. Giải thích vì sao chu kỳ của phách là $2\pi/(\nu_2 - \nu_1)$ mà không phải gấp đôi thời gian này. Chứng tỏ rằng với một lò xo yếu nó gần với $2\pi\sqrt{g/\ell}/\eta$.
:::

::: exercise exr:sosc-co2-modes {level=2}
Suy ra các nghiệm và các hình dạng của @ex:sosc-co2 với tỉ số $r > 0$ bất kỳ. Điều gì xảy ra với ba dao động khi $r \to \infty$?
:::

::: exercise exr:sosc-stiffer {level=2}
Chứng minh @prop:sosc-stiffer. Cho một ví dụ với $n = 1$ trong đó phần 2 sai khi không có điều kiện của nó về $U_0$.
:::

::: exercise exr:sosc-two-forms {level=2}
Chứng tỏ rằng không cơ sở nào của $\mathbb{R}^2$ làm cho cả $\frac12(x^2 - y^2)$ và $xy$ thành dạng chéo.
:::

::: exercise exr:sosc-normal-modes {level=3}
Chứng minh @thm:sosc-normal-modes bằng ma trận $A$ của @eq:sosc-reduced.
:::

::: exercise exr:sosc-lagrange-dirichlet {level=3}
Chứng minh @thm:sosc-lagrange-dirichlet. Nói bạn dùng tính ngặt của cực tiểu ở đâu, và vì sao một lân cận là đủ.
:::

::: exercise exr:sosc-chain {level=3}
Chứng minh @prop:sosc-chain. Chứng tỏ thêm rằng $n$ hình dạng trực giao với nhau.
:::

::: exercise exr:sosc-interlace {level=3}
Chứng minh @prop:sosc-interlace. Rồi chứng tỏ rằng $\lambda_k < \lambda_k' < \lambda_{k+1}$ với mọi $k$ khi các $\lambda_k$ đều khác nhau và không hình dạng $s_k$ nào nằm trong $H$.
:::

::: exercise exr:sosc-rayleigh1877 {level=4 source=rayleigh1877}
Trong cuốn The Theory of Sound, Rayleigh tìm tần số thấp nhất của một sợi dây đàn từ một phỏng đoán về hình dạng của nó. Một dây có độ dài $l$, mật độ $\rho$ và lực căng $F$ có các năng lượng $\frac12\rho\int y_t^2\,dx$ và $\frac12F\int y_x^2\,dx$. Hai đầu $x = \pm l/2$ của nó cố định. Lấy hình dạng $y = 1 - \lvert 2x/l\rvert^n$ với $n \ge 1$.

1. Chứng tỏ rằng thương của các năng lượng cho $\nu^2 = \frac{2(n + 1)(2n + 1)}{2n - 1}\,\frac{F}{\rho l^2}$.
2. Tìm $n$ tốt nhất và giá trị của thừa số ở đó. So sánh với các thừa số khi $n = 1$ và $n = 2$, và với thừa số đúng $\pi^2$.
3. Chứng minh rằng mọi hình dạng với $y(\pm l/2) = 0$ cho một thừa số ít nhất bằng $\pi^2$. Đặt $y = \cos(\pi x/l)\,w$.
:::

::: exercise exr:sosc-kapitza1951 {level=4 source=kapitza1951}
Kapitza đã trình diễn con lắc đứng ngược ổn định với một thanh dài từ $15$ đến $30$ cm, chạy bằng động cơ của một máy khâu. Động cơ quay từ $2000$ đến $7000$ vòng mỗi phút, và biên độ là vài milimét. Ông giải thích nó bằng cách tách góc thành một phần chậm và một phần nhanh. Theo cách làm của ông cho $q'' = -\frac1\ell(g - d\,\Omega^2\cos\Omega t)\sin q$.

1. Cho $q = \bar{q} + \xi$ với $\xi$ nhỏ và nhanh. Chỉ giữ các số hạng nhanh lớn nhất, $\xi'' = \frac{d\,\Omega^2}{\ell}\cos\Omega t\sin\bar{q}$ với $\bar{q}$ cố định, và tìm $\xi$.
2. Khai triển $\sin q$ đến bậc nhất theo $\xi$ và lấy trung bình trên một chu kỳ. Chứng tỏ rằng $\bar{q}'' = -\frac{g}{\ell}\sin\bar{q} - \frac{d^2\Omega^2}{2\ell^2}\sin\bar{q}\cos\bar{q}$.
3. Viết điều này thành $\bar{q}'' = -V'(\bar{q})$. Tìm mọi vị trí cân bằng và tính ổn định của chúng. Khi nào vị trí thẳng đứng hướng lên ổn định, và thanh có thể nghiêng bao xa trước khi nó đổ?
4. Những bước nào chưa được chứng minh?
:::

::: exercise exr:sosc-compute {level=2 compute=true}
Dùng `Inverted` để tính vết của con lắc ngược với $d/\ell = 0.1$ và $g/\ell = 1$ cho $\Omega = 10, 10.5, \dots, 20$. Tốc độ đầu tiên trong số này có $\lvert\operatorname{tr}M\rvert < 2$ là bao nhiêu? So sánh các giá trị với $2 - 4\pi^2(\frac12\alpha^2 - 1/\Omega^2)$.
:::

::: exercise exr:sosc-lean {level=2 lean=true}
Chứng minh trong Lean rằng một ma trận xác định dương có các trị riêng dương, và rằng mọi $\lambda$ với $U_0x = \lambda T_0x$, $x \ne 0$, đều dương khi $T_0$ và $U_0$ xác định dương. Các sự kiện hữu ích là `Matrix.PosDef.eigenvalues_pos` và `Matrix.PosDef.dotProduct_mulVec_pos`.

```lean
import Mathlib.Analysis.Matrix.PosDef

open Matrix

example {n : Type*} [Fintype n] [DecidableEq n] (A : Matrix n n ℝ) (hA : A.PosDef) (i : n) :
    0 < hA.isHermitian.eigenvalues i := by
  sorry

example {n : Type*} [Fintype n] (T U : Matrix n n ℝ) (hT : T.PosDef) (hU : U.PosDef)
    (x : n → ℝ) (hx : x ≠ 0) (c : ℝ) (h : U *ᵥ x = c • (T *ᵥ x)) : 0 < c := by
  sorry
```
:::

::: lean exr:sosc-lean
:::

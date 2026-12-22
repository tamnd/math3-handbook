---
title: "Bài tập"
source: content/G8-riemannian-geometry/05-jacobi-fields/exercises.md
source_hash: "b2c22979"
translator: agent
reviewed_by: ""
---

::: exercise exr:jac-euclidean {level=1}
Tìm mọi trường Jacobi dọc theo một đường thẳng của $\mathbb{R}^n$, và một họ đường thẳng cho mỗi trường.
:::

::: exercise exr:jac-equator {level=1}
Tìm điểm liên hợp đầu tiên dọc theo xích đạo của ellipsoid tròn xoay với các bán trục $1, 1, 2$. Với những $c$ nào thì nó đến sau nửa vòng trên ellipsoid tròn xoay $1, 1, c$?
:::

::: exercise exr:jac-tangential {level=1}
Chứng minh rằng $f(t)\gamma'(t)$ là một trường Jacobi khi và chỉ khi $f$ là hàm afin. Những trường nào trong số này triệt tiêu tại hai điểm?
:::

::: exercise exr:jac-product-conjugate {level=1}
Tìm mọi điểm liên hợp dọc theo các đường trắc địa có tốc độ đơn vị của $S^2 \times \mathbb{R}$, cùng với các bội.
:::

::: exercise exr:jac-wronskian {level=2}
Chứng minh @lem:jac-wronskian. Bổ đề này nói gì nếu $J$ và $V$ triệt tiêu tại cùng một điểm?
:::

::: exercise exr:jac-two-zeros {level=2}
Chứng minh rằng một trường Jacobi triệt tiêu tại hai điểm của $\gamma$ thì vuông góc với $\gamma'$ tại mỗi điểm.
:::

::: exercise exr:jac-sphere-determinant {level=2}
Tính định thức của $d(\exp_p)_v$ trên $S^n$ trong các cơ sở trực chuẩn. Nó bằng $0$ ở đâu?
:::

::: exercise exr:jac-conjugate-symmetric {level=2}
Cho $q$ liên hợp với $p$ dọc theo $\gamma$. Chứng minh rằng $p$ liên hợp với $q$ dọc theo đường trắc địa đi ngược lại, với cùng bội.
:::

::: exercise exr:jac-revolution {level=2}
Cho $\gamma$ là một đường trắc địa có tốc độ đơn vị của mêtric $dr^2 + f(r)^2 d\theta^2$, với góc $\psi$ từ $\partial_r$ đến $\gamma'$.

1. Tách trường Jacobi $\partial_\theta$ dọc theo $\gamma$ thành phần dọc theo $\gamma'$ và phần vuông góc với nó.
2. Cho $r'(t_1) = r'(t_2) = 0$ với $t_1 < t_2$, và giả sử $\gamma$ không phải là một đường tròn $r = \text{hằng số}$. Chứng minh rằng $\gamma(t_1)$ và $\gamma(t_2)$ liên hợp với nhau.
:::

::: exercise exr:jac-boundary-values {level=3}
Cho $\gamma \colon [0, b] \to M$ là một đường trắc địa có hai đầu mút không liên hợp với nhau. Chứng minh rằng với $u \in T_{\gamma(0)}M$ và $w \in T_{\gamma(b)}M$, có đúng một trường Jacobi với $J(0) = u$ và $J(b) = w$. Điều gì không còn đúng trên một đường tròn lớn với $b = \pi$?
:::

::: exercise exr:jac-cpn-ball {level=3}
Chứng minh rằng một hình cầu bán kính $r \le \frac{\pi}{2}$ trong $\mathbb{C}P^n$ có thể tích $\frac{\pi^n}{n!} \sin^{2n} r$. So sánh với @ex:rmet-cpn-volume khi $r = \frac{\pi}{2}$.
:::

::: exercise exr:jac-linear-growth {level=3}
Tìm một mặt với $K \le 0$ không phẳng gần bất kỳ điểm nào của một đường trắc địa $\gamma$, nhưng trên đó mọi trường Jacobi dọc theo $\gamma$ với $J(0) = 0$ có $|J(t)| = t \, |J'(0)|$. (Hãy thử $dx^2 + f(x)^2 dy^2$.)
:::

::: exercise exr:jac-biinvariant {level=3}
Cho $G$ là một nhóm Lie compact với một mêtric song bất biến, và cho $\gamma(t) = \exp(tX)$ với một trường bất biến trái $X$ có độ dài $1$.

1. Chứng minh rằng $R_\gamma = -\frac{1}{4} (\operatorname{ad} X)^2$ trong một khung bất biến trái, và ma trận này cũng là hằng trong một khung song song.
2. Tìm các điểm liên hợp của $e$ dọc theo $\gamma$ từ các trị riêng của $\operatorname{ad} X$. Những bội nào có thể xuất hiện?
3. Kiểm tra kết quả trên $S^3$.
:::

::: exercise exr:jac-hypersurface-focal {level=3}
Cho $S \subset \mathbb{R}^n$ là một siêu mặt với vectơ pháp tuyến đơn vị $\nu$ tại $p$, và gọi $\kappa$ là trị riêng lớn nhất của $S_\nu$.

1. Chứng minh rằng tiêu điểm đầu tiên trên $p + t\nu$, $t > 0$, ở $t = \frac{1}{\kappa}$ nếu $\kappa > 0$, và không có tiêu điểm nào nếu $\kappa \le 0$.
2. Cho $\kappa > 0$ và $q = p + t\nu$ với $t > 0$. Chứng minh rằng $p$ là một cực tiểu địa phương ngặt của khoảng cách từ $q$ trên $S$ với $t < \frac{1}{\kappa}$, và không phải là cực tiểu địa phương với $t > \frac{1}{\kappa}$.
:::

::: exercise exr:jac-four-cusps {level=4 source=itohkiyohara2004}
Cho $E$ là một ellipsoid có ba bán trục khác nhau và $p \in E$ là một điểm không phải là điểm rốn. Khi đó quỹ tích liên hợp của $p$ có đúng bốn điểm lùi [@itohkiyohara2004]. Ở đây $\rho(\alpha)$ là độ dài trong @eq:jac-envelope.

1. Cho $p$ là đầu mút của một trục. Dùng các phép phản xạ của $E$ để tìm bốn hướng với $\rho' = 0$.
2. Đếm các điểm lùi bằng chương trình, với ba trục và với năm điểm khác của các ellipsoid.
3. Điều gì xảy ra với $\rho$ khi $p$ tiến về một điểm rốn?
:::

::: exercise exr:jac-analytic {level=4 source=ambrose1956}
Cho $M$ và $M'$ là các đa tạp Riemann giải tích thực, liên thông, có cùng số chiều, trên đó mọi đường trắc địa chạy với mọi thời gian. Cho $\varphi$ là một phép đẳng cự từ một tập mở liên thông $U \subseteq M$ đến một tập mở của $M'$. Bạn được dùng khẳng định rằng $\exp$ của một mêtric giải tích là giải tích.

1. Cho $M$ đơn liên. Chứng minh rằng $\varphi$ mở rộng được thành một phép đẳng cự địa phương $\Phi \colon M \to M'$. (Mở rộng dần dọc theo một đường cong, với các ánh xạ của @eq:jac-cartan-map trên các hình cầu có bán kính cố định.)
2. Cho $M'$ cũng đơn liên. Chứng minh rằng $\Phi$ là một phép đẳng cự. Điều này có đúng khi không có điều kiện trên $M'$ không?
3. Chứng minh rằng phần 1 sai với các mêtric trơn. Ambrose giả sử điều gì thay cho tính giải tích [@ambrose1956]?
:::

::: exercise exr:jac-hundred {level=2 compute=true}
Trên ellipsoid với các bán trục $1$, $1.2$ và $1.5$, chọn $100$ điểm và một hướng tại mỗi điểm. Tính độ dài đến điểm liên hợp đầu tiên bằng `First`. Cho biết độ dài nhỏ nhất, lớn nhất và trung bình, rồi so sánh chúng với $\pi/\sqrt{K}$ ứng với các giá trị nhỏ nhất và lớn nhất của $K$.
:::

::: exercise exr:jac-lean {level=2 lean=true}
Chứng minh trong Lean rằng đạo hàm của $f'g - fg'$ bằng $0$ nếu $f'' = -kf$ và $g'' = -kg$. Đây là @lem:jac-wronskian trên một mặt.

```lean
example (k f g f' g' : ℝ → ℝ) (hf : ∀ t, HasDerivAt f (f' t) t)
    (hf' : ∀ t, HasDerivAt f' (-k t * f t) t) (hg : ∀ t, HasDerivAt g (g' t) t)
    (hg' : ∀ t, HasDerivAt g' (-k t * g t) t) (t : ℝ) :
    HasDerivAt (fun s => f' s * g s - f s * g' s) 0 t := by
  sorry
```
:::

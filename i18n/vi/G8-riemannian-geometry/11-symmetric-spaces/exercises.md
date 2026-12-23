---
title: "Bài tập"
source: content/G8-riemannian-geometry/11-symmetric-spaces/exercises.md
source_hash: "5ffbabf1"
translator: agent
reviewed_by: ""
---

::: exercise exr:rsym-cylinder {level=1}
Tìm phép đối xứng của $S^1 \times \mathbb{R}$ tại điểm $(e^{ia}, b)$, và mọi điểm bất động của nó.
:::

::: exercise exr:rsym-diagonal {level=1}
Tính $d(\operatorname{diag}(1, 2, 4), \operatorname{diag}(2, 2, 1))$ trong $\mathcal{P}_3$, và trung điểm của đường trắc địa giữa hai ma trận này.
:::

::: exercise exr:rsym-rank-products {level=1}
Tìm hạng của $S^2 \times S^2$ và của $T^2$. Nêu một không gian con phẳng tối đại trong mỗi không gian.
:::

::: exercise exr:rsym-h2-brackets {level=1}
Cho $E_1 = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, $E_2 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $U = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. Tính ba móc, và kiểm tra @eq:rsym-brackets với cặp của $\mathbb{H}^2$.
:::

::: exercise exr:rsym-product {level=2}
Cho $M$ và $N$ là các đa tạp Riemann liên thông. Chứng minh rằng $M \times N$ là một không gian đối xứng khi và chỉ khi $M$ và $N$ đều là không gian đối xứng.
:::

::: exercise exr:rsym-transport {level=2}
Cho $M$ là một không gian đối xứng, và $c$ là một đường trắc địa gấp khúc từ $p$ đến $q$. Chứng minh rằng phép vận chuyển song song dọc theo $c$ là đạo hàm tại $p$ của một phép đẳng cự của $M$. Vậy với $q = p$, nó là đạo hàm của một phép đẳng cự cố định $p$. Đó là phép đẳng cự nào trên $S^2$, với một tam giác có ba góc vuông?
:::

::: exercise exr:rsym-invariance {level=2}
Chứng minh rằng $d(A, B) = d(A^{-1}, B^{-1}) = d(CAC^{\mathsf{T}}, CBC^{\mathsf{T}})$ với $A, B \in \mathcal{P}_n$ và $C \in \mathrm{GL}(n, \mathbb{R})$. Tìm một phép đẳng cự của $\mathcal{P}_n$ hoán đổi $A$ và $B$.
:::

::: exercise exr:rsym-closed-geodesics {level=2}
Cho $M$ là một không gian đối xứng compact có hạng $1$. Chứng minh rằng mọi đường trắc địa của nó đều đóng, và với tốc độ đơn vị, chúng đều có cùng một chu kỳ nhỏ nhất. Hãy xét bao đóng của $\{\exp(tX)\}$ trong $G$.
:::

::: exercise exr:rsym-determinant {level=2}
Cho $\gamma$ là đường trắc địa của $\mathcal{P}_n$ từ $A$ đến $B$. Chứng minh rằng $\det \gamma(t) = (\det A)^{1 - t}(\det B)^t$. Chứng minh rằng $\det((1 - t)A + tB)$ ít nhất cũng lớn bằng số đó với $0 \le t \le 1$. Khi nào hai số này bằng nhau?
:::

::: exercise exr:rsym-abelian {level=3}
Chứng minh rằng nhóm cơ bản của một không gian đối xứng là abel. Trước hết, hãy tìm xem phép đối xứng tại $p$ làm gì với một vòng kín trắc địa tại $p$.
:::

::: exercise exr:rsym-cpn-dual {level=3}
Cho $n \ge 2$, và cho $\mathfrak{p}$ là không gian các ma trận $X_v = \begin{pmatrix} 0 & -v^* \\ v & 0 \end{pmatrix}$ với $v \in \mathbb{C}^n$ và $|X_v| = |v|$, ứng với cặp $(\mathrm{SU}(n + 1), \mathrm{S}(\mathrm{U}(1) \times \mathrm{U}(n)))$.

1. Tính $K(X_v, X_w)$ bằng các móc với $v, w$ trực chuẩn, và so sánh nó với @eq:rcur-cpn.
2. Không gian đối ngẫu có những độ cong nào? Những mặt hoàn toàn trắc địa nào có các độ cong lớn nhất và nhỏ nhất?
:::

::: exercise exr:rsym-conjugate {level=3}
Cho $X \in \mathfrak{p}$ là một vectơ đơn vị, và $\gamma(t) = \exp(tX)o$. Chứng minh rằng $(\operatorname{ad} X)^2$ là một ánh xạ đối xứng của $\mathfrak{p}$. Chứng minh rằng các điểm liên hợp của $o$ dọc theo $\gamma$ là các $\gamma(\frac{\pi m}{\lambda})$ với $m = 1, 2, \dots$, ứng với các trị riêng $-\lambda^2 < 0$ của ánh xạ này. Chúng có bội nào? Kiểm tra với $S^n$, $\mathbb{C}P^n$ và kiểu không compact.
:::

::: exercise exr:rsym-polar {level=3}
Cho $g \in \mathrm{GL}(n, \mathbb{R})$. Dùng đường trắc địa của $\mathcal{P}_n$ từ $1$ đến $gg^{\mathsf{T}}$ để chứng minh rằng $g = pk$ với đúng một $p \in \mathcal{P}_n$ và đúng một $k \in \mathrm{O}(n)$. Chứng minh rằng $(p, k) \mapsto pk$ là một vi phôi từ $\mathcal{P}_n \times \mathrm{O}(n)$ lên $\mathrm{GL}(n, \mathbb{R})$.
:::

::: exercise exr:rsym-sl3 {level=3}
Cho $V, W$ là các vectơ tiếp xúc trực chuẩn của $\mathcal{P}_3^1$ tại $1$. Chứng minh rằng $-\frac{1}{2} \le K(V, W) \le 0$. Với những mặt phẳng nào thì $K = 0$? Có bao nhiêu không gian con phẳng tối đại chứa đường trắc địa $e^{tV}$?
:::

::: exercise exr:rsym-tori {level=4 source=hunt1956b}
Cho $U$ là một nhóm ma trận compact liên thông, với đại số Lie $\mathfrak{u}$ và một mêtric song bất biến.

1. Cho $\mathfrak{t} \subseteq \mathfrak{u}$ là một không gian con abel tối đại. Chứng minh rằng có một $H \in \mathfrak{t}$ chỉ giao hoán với các phần tử của $\mathfrak{t}$.
2. Chứng minh rằng với mỗi $X \in \mathfrak{u}$, có một $u \in U$ với $\mathrm{Ad}(u)X \in \mathfrak{t}$.
3. Chứng minh rằng mọi xuyến tối đại của $U$ đều liên hợp với nhau, và mỗi phần tử của $U$ nằm trong một xuyến như vậy.
:::

::: exercise exr:rsym-negative {level=4 source=helgason2001}
Cho $M$ compact và đối xứng địa phương với $K < 0$ và $\dim M \ge 2$. Chứng minh rằng phủ phổ dụng $\tilde{M}$ của nó là một không gian đối xứng có kiểu không compact và có hạng $1$. Chứng minh rằng các phép đẳng cự của $\tilde{M}$ tác động bắc cầu trên các vectơ tiếp xúc đơn vị. Sau đó, tìm danh sách các không gian này trong tài liệu nguồn.
:::

::: exercise exr:rsym-newton {level=2 compute=true}
Lấy mười ma trận $3 \times 3$ xác định dương ngẫu nhiên, và tính khối tâm của chúng bằng các bước Newton. Cho $\mu_a, \mu_b$ là các trị riêng của $L = \log(X^{-1/2}AX^{-1/2})$. Dạng Hesse của $\frac{1}{2}d(\cdot, A)^2$ tại $X$ nhân phần tử $(a, b)$ của $S$ trong một cơ sở riêng của $L$ với $\kappa\coth\kappa$, trong đó $\kappa = \frac{1}{2}|\mu_a - \mu_b|$ (thừa số này là $1$ khi $\kappa = 0$). So sánh số bước với @alg:rsym-mean, và kiểm tra tính bất biến dưới $A \mapsto CAC^{\mathsf{T}}$.
:::

::: exercise exr:rsym-lean {level=2 lean=true}
Chứng minh quy tắc thứ ba của @eq:rsym-brackets trong Lean.

```lean
example {L : Type*} [LieRing L] [LieAlgebra ℝ L] (θ : L →ₗ⁅ℝ⁆ L) {X Y : L}
    (hX : θ X = -X) (hY : θ Y = -Y) : θ ⁅X, Y⁆ = ⁅X, Y⁆ := by
  sorry
```
:::

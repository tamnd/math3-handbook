---
title: Lời giải
source: content/A6-modules/06-hom-adjunction/solutions.md
source_hash: "218feaf2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hadj-hom
1. $\gcd(6, 9) = 3$, nên nhóm là $\mathbb{Z}/3$. Các ánh xạ của nó là $x \mapsto 3cx$ với $c = 0, 1, 2$, tức là $0$, $x \mapsto 3x$ và $x \mapsto 6x$.
2. Theo phần 1 của @prop:hadj-sums-products và @ex:hadj-cyclic, nó là $\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Q}/\mathbb{Z}) \times \operatorname{Hom}(\mathbb{Z}, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/4 \oplus \mathbb{Q}/\mathbb{Z}$.
3. Mỗi phần tử $y$ của $\mathbb{Q}/\mathbb{Z}$ có $ny = 0$ với một $n \geq 1$ nào đó. Khi đó $nf(y) = 0$ trong $\mathbb{Z}$, nên $f(y) = 0$.
4. Theo @eq:hadj-hom-groups, các ƯCLN là $3, 3, 3, 9$, nên cấp là $3 \cdot 3 \cdot 3 \cdot 9 = 243$.
:::

::: answer chk:hadj-left-exact
1. $\operatorname{Hom}(\mathbb{Z}/3, \mathbb{Z}) = 0$ và $\operatorname{Hom}(\mathbb{Z}/3, \mathbb{Z}/3) \cong \mathbb{Z}/3$. Kết quả là $0 \to 0 \to 0 \to \mathbb{Z}/3 \to 0$. Tính khớp không còn tại $\mathbb{Z}/3$, vì ánh xạ $0 \to \mathbb{Z}/3$ không toàn ánh.
2. $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}) = 0$ và $\operatorname{Hom}(\mathbb{Z}, \mathbb{Q}) \cong \mathbb{Q}$. Kết quả là $0 \to 0 \to \mathbb{Q} \xrightarrow{2} \mathbb{Q}$, và phép nhân với $2$ vừa đơn ánh vừa toàn ánh. Vậy dãy là khớp, kể cả khi thêm $\to 0$ ở cuối. Chương 7 giải thích điều này: $\mathbb{Q}$ là nội xạ.
3. $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0$, nhưng $x \mapsto 2x$ là một ánh xạ khác không $\mathbb{Z}/2 \to \mathbb{Z}/4$.
:::

::: answer chk:hadj-dual
1. Hạng là $2$ theo @ex:hadj-duals, và hạt nhân là phần xoắn $\mathbb{Z}/5$ theo phần 3 của @prop:hadj-double-dual.
2. $\varphi = 2e_1^* + 3e_2^*$, vì $\varphi(e_1) = 2$ và $\varphi(e_2) = 3$.
3. Theo phần 1 của @prop:hadj-cyclic-hom với $I = (2)$, $(\mathbb{Z}/2)^*$ là tập các phần tử của $\mathbb{Z}/4$ bị triệt tiêu bởi $2$, tức là $\{0, 2\} \cong \mathbb{Z}/2$.
4. Ma trận gửi $(x, y)$ đến $(x + 2y)e_1$. Vậy nó là $\theta\bigl((e_1^* + 2e_2^*) \otimes e_1\bigr)$.
:::

::: answer chk:hadj-adjunction
1. $\gcd(6, 10, 4) = 2$, nên nhóm là $\mathbb{Z}/2$.
2. $\Phi(\beta)(e_1)$ là $x \mapsto -x_2$, và $\Phi(\beta)(e_2)$ là $x \mapsto x_1$. Vậy $\Phi(\beta)(e_1) = -e_2^*$ và $\Phi(\beta)(e_2) = e_1^*$, và ma trận là $\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$. Đây là $B$ với $\beta(x, y) = x^{\mathsf T} B y$.
3. Theo @thm:hadj-adjunction với $R = S = \mathbb{Z}$, nhóm là $\operatorname{Hom}(N, \operatorname{Hom}(\mathbb{Z}/n, P))$. Theo phần 1 của @prop:hadj-cyclic-hom, $\operatorname{Hom}(\mathbb{Z}/n, P) \cong P[n]$.
:::

::: answer chk:hadj-scalars
1. Theo @thm:hadj-scalars, nó là $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}^2 \oplus \mathbb{Z}/3, \mathbb{Q}) \cong \mathbb{Q}^2 \oplus 0$, có số chiều $2$.
2. Các đại diện là $e$ và $g$, nên $x_0 = e \otimes 1$ và $x_1 = g \otimes 1$ là một cơ sở. Khi đó $gx_0 = x_1$ và $gx_1 = g^2 \otimes 1 = e \otimes g^2 \cdot 1 = x_0$. Vậy $g$ hoán đổi hai vectơ cơ sở.
3. Nó là $\dim \operatorname{Hom}_{k[H]}(k, k^3)$, số chiều của không gian các vectơ được giữ cố định bởi $(1\,2)$. Đó là các vectơ $(a, a, c)$, nên số chiều là $2$.
:::

::: answer chk:hadj-commuting
1. Các nhân tử bất biến là $x - 3$, $(x - 2)(x - 3)$ và $(x - 2)(x - 3)$, nên @eq:hadj-commutant cho $5 \cdot 1 + 3 \cdot 2 + 1 \cdot 2 = 13$. Tính trực tiếp, $X$ giao hoán với ma trận khi và chỉ khi nó giữ hai không gian riêng, nên $X$ chéo khối với các khối cỡ $2$ và $3$: $4 + 9 = 13$.
2. Các ma trận $\begin{bmatrix} a & b \\ 0 & a \end{bmatrix} = aI + bN$.
3. Các nhân tử bất biến là $x^2$ và $x - \lambda$, có ƯCLN bằng $1$ khi và chỉ khi $\lambda \neq 0$.
:::

::: answer chk:hadj-functors
1. Áp dụng phần 4 của @prop:hadj-left-adjoint cho $(S, R)$-song môđun $M = S$.
2. Chứng minh dùng việc $u^*$ là toàn ánh với $P = X$, để tìm $v$, và việc $u^*$ là đơn ánh với $P = Y$.
3. Dãy $\mathbb{Z}/4 \xrightarrow{6} \mathbb{Z}/4 \to \mathbb{Z}/4 \otimes \mathbb{Z}/6 \to 0$ là khớp, với $\mathbb{Z}/4 \otimes \mathbb{Z} \cong \mathbb{Z}/4$. Ảnh của phép nhân với $6$ là $\{0, 2\}$, nên $\mathbb{Z}/4 \otimes \mathbb{Z}/6 \cong \mathbb{Z}/2$.
:::

## Bài tập

::: solution exr:hadj-z6-z4
1. $\gcd(6, 4) = 2$, và các ánh xạ là $x \mapsto 2cx$: ánh xạ không và $x \mapsto 2x$.
2. Cấp là $\gcd(12, 18) = 6$, và $x \mapsto 3x$ sinh ra nhóm.
3. Ánh xạ với $1 \mapsto \tfrac16$ (@ex:hadj-cyclic).
:::

::: solution exr:hadj-q-q
1. Với $n \geq 1$, $nf(\tfrac mn) = f(m) = mf(1)$, nên $f(\tfrac mn) = \tfrac mn f(1)$. Tổng của hai ánh xạ $x \mapsto qx$ và $x \mapsto q'x$ là $x \mapsto (q + q')x$, và hợp thành của chúng là $x \mapsto qq'x$.
2. Nếu $f: \mathbb{Z}/n \to \mathbb{Q}$, thì $nf(y) = f(ny) = 0$, nên $f(y) = 0$. Ánh xạ thương $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ khác $0$.
:::

::: solution exr:hadj-dual-z3
1. Các dạng $(x, y, t) \mapsto x$ và $(x, y, t) \mapsto y$ là một cơ sở của $A^* \cong \mathbb{Z}^2$ (@ex:hadj-duals). Theo @prop:hadj-sums-products và @ex:hadj-cyclic, $\operatorname{Hom}(A, \mathbb{Q}/\mathbb{Z}) \cong (\mathbb{Q}/\mathbb{Z})^2 \oplus \mathbb{Z}/3$. Chỉ nhóm thứ hai này nhìn thấy $\mathbb{Z}/3$.
2. Theo @prop:hadj-sums-products, $\operatorname{Hom}(A, \mathbb{Z}/3) \cong (\mathbb{Z}/3)^2 \oplus \mathbb{Z}/3$ có cấp $27$, và $\operatorname{Hom}(A, \mathbb{Z}/2) \cong (\mathbb{Z}/2)^2 \oplus 0$ có cấp $4$.
:::

::: solution exr:hadj-end-zn
1. Theo phần 3 của @prop:hadj-sums-products, một tự đồng cấu là một ma trận $2 \times 2$ các ánh xạ $\mathbb{Z}/n \to \mathbb{Z}/n$, và phép hợp thành là tích ma trận. Mỗi ánh xạ như vậy là $x \mapsto cx$ với một $c \in \mathbb{Z}/n$ duy nhất, và hợp thành của $x \mapsto cx$ với $x \mapsto c'x$ cho $x \mapsto cc'x$.
2. Các tự đẳng cấu là các phần tử khả nghịch của $M_2(\mathbb{Z}/n)$. Có $6$ ma trận khả nghịch trên $\mathbb{F}_2$. Một ma trận trên $\mathbb{Z}/4$ khả nghịch khi và chỉ khi định thức của nó lẻ, tức là khi phép rút gọn modulo $2$ của nó khả nghịch. Mỗi ma trận trong $6$ ma trận trên $\mathbb{F}_2$ có $2^4$ phép nâng, nên có $96$ ma trận.
:::

::: solution exr:hadj-diag-112
1. $d_1 = x - 1$ và $d_2 = (x - 1)(x - 2)$, và @eq:hadj-commutant cho $3 \cdot 1 + 1 \cdot 2 = 5$.
2. $XA = AX$ khi và chỉ khi $X$ giữ các không gian riêng $\langle e_1, e_2 \rangle$ và $\langle e_3 \rangle$. Vậy $X$ chéo khối, với một khối $2 \times 2$ bất kỳ và một khối $1 \times 1$ bất kỳ: $4 + 1 = 5$.
3. $p(A) = \operatorname{diag}(p(1), p(1), p(2))$. Đó là các $X$ có khối $2 \times 2$ là một vô hướng, một không gian có số chiều $2 = \deg d_2$.
:::

::: solution exr:hadj-nilpotent
1. Các nhân tử bất biến là $x^{p_s} \mid \dots \mid x^{p_1}$, và $\gcd(x^a, x^b) = x^{\min(a, b)}$. Áp dụng @thm:hadj-commuting-dimension.
2. $\min(p_i, p_j)$ là số các $l \geq 1$ với $l \leq p_i$ và $l \leq p_j$. Lấy tổng theo $i$ và $j$ trước sẽ cho $\sum_l q_l^2$.
3. Bảng các $\min(p_i, p_j)$ có các hàng $3, 2, 1$; $2, 2, 1$; $1, 1, 1$, với tổng $14$. Ngoài ra $q = (3, 2, 1)$ và $9 + 4 + 1 = 14$.
:::

::: solution exr:hadj-compute
1. Đa thức tối tiểu nhận mọi nghiệm của $\chi_A$ làm nghiệm (@cor:canf-char-min). Với $6$ nghiệm phân biệt, nó có bậc $6$, nên $s = 1$ và @eq:hadj-commutant cho $6$. Trên các ma trận nguyên ngẫu nhiên, hai hàm cho cùng kết quả, và phép thử `TestExercises` tìm được $6$ cho mỗi ma trận có $\chi_A$ không có nghiệm bội.
2. Mỗi $P$ cho $10$, vì $X \mapsto PXP^{-1}$ đưa tâm hóa tử của $J$ lên tâm hóa tử của $A$. Với mỗi trị riêng, các khối là $(2, 1)$, với $5$ như trong @fig:hadj-commuting.
3. $d_1 = (x - 1)(x - 2)$, $d_2 = (x - 1)^2(x - 2)^2$, và $e_1 = e_2 = e_3 = (x - 1)(x - 2)$. Mỗi ƯCLN trong $6$ ƯCLN có bậc $2$, nên số chiều là $12$.
:::

::: solution exr:hadj-lean
Mệnh đề thứ nhất là `TensorProduct.lift.equiv` với $\sigma$ là ánh xạ đồng nhất của $R$. Mệnh đề thứ hai là `TensorProduct.lift.equiv_apply`, và nó cũng đúng bằng `rfl`.

```lean
open scoped TensorProduct

example (R M N P : Type*) [CommRing R] [AddCommGroup M] [AddCommGroup N] [AddCommGroup P]
    [Module R M] [Module R N] [Module R P] :
    (M →ₗ[R] N →ₗ[R] P) ≃ₗ[R] (M ⊗[R] N →ₗ[R] P) :=
  TensorProduct.lift.equiv (RingHom.id R) M N P

example (R M N P : Type*) [CommRing R] [AddCommGroup M] [AddCommGroup N] [AddCommGroup P]
    [Module R M] [Module R N] [Module R P] (f : M →ₗ[R] N →ₗ[R] P) (m : M) (n : N) :
    TensorProduct.lift.equiv (RingHom.id R) M N P f (m ⊗ₜ n) = f m n :=
  TensorProduct.lift.equiv_apply (RingHom.id R) M N P f m n
```
:::

::: solution exr:hadj-finite-rank
1. Viết $t \in V^* \otimes W$ dưới dạng $\sum_i \varphi_i \otimes w_i$. Biểu diễn mỗi $w_i$ theo một cơ sở của bao tuyến tính của các $w_i$ và gom các số hạng. Khi đó $t = \sum_{i=1}^r \varphi_i \otimes w_i$ với $w_1, \dots, w_r$ độc lập tuyến tính. Nếu $\theta(t) = 0$, thì $\sum_i \varphi_i(v) w_i = 0$ với mỗi $v$, nên mỗi $\varphi_i = 0$ và $t = 0$. Ảnh của $\theta(t)$ nằm trong bao tuyến tính của các $w_i$, nên $\theta(t)$ có hạng hữu hạn. Ngược lại, cho $f$ có ảnh với cơ sở $w_1, \dots, w_r$. Viết $f(v) = \sum_i \varphi_i(v) w_i$. Các tọa độ $\varphi_i$ là tuyến tính, nên $f = \theta\bigl(\sum_i \varphi_i \otimes w_i\bigr)$.
2. Nếu $V$ hoặc $W$ có số chiều hữu hạn, mọi ánh xạ $V \to W$ có hạng hữu hạn. Nếu cả hai có số chiều vô hạn, lấy vô hạn vectơ $v_1, v_2, \dots$ của một cơ sở của $V$ và các vectơ độc lập tuyến tính $w_1, w_2, \dots$ trong $W$. Ánh xạ với $v_i \mapsto w_i$ và bằng $0$ trên các vectơ cơ sở còn lại có hạng vô hạn.
:::

::: solution exr:hadj-right-adjunction
1. $gr$ là $S$-tuyến tính, vì $(gr)(ns) = g(rns) = g(rn)s$. Ngoài ra $((gr)r')(n) = (gr)(r'n) = g(rr'n) = (g(rr'))(n)$. Các quy tắc cho tổng được kiểm tra theo cùng cách.
2. Như trong chứng minh của @thm:hadj-adjunction, với hai phía đổi chỗ cho nhau. Ánh xạ $n \mapsto f(m \otimes n)$ là $S$-tuyến tính, và $f(mr \otimes n) = f(m \otimes rn)$ nói rằng $m \mapsto f(m \otimes -)$ là $R$-tuyến tính. Ngược lại, với $g$, ánh xạ $\beta(m, n) = g(m)(n)$ là cân bằng, vì $g(mr)(n) = (g(m)r)(n) = g(m)(rn)$. Vậy @thm:tnsm-universal cho một ánh xạ cộng tính, và nó là $S$-tuyến tính vì $g(m)(ns) = g(m)(n)s$. Hai ánh xạ là nghịch đảo của nhau.
3. Với $u: M' \to M$ và $v: P \to P'$, đẳng cấu của phần 2 biến $v f (u \otimes 1)$ thành $v_* \Phi(f) u$, như trong phần 3 của @thm:hadj-adjunction. Bây giờ lặp lại các chứng minh của phần 3 và phần 4 của @prop:hadj-left-adjoint, với các môđun phải.
:::

::: solution exr:hadj-pontryagin
1. Viết $A \cong \bigoplus_i \mathbb{Z}/n_i$ (@cor:snf-abelian-groups). Theo @prop:hadj-sums-products và @ex:hadj-cyclic, $\widehat{A} \cong \bigoplus_i \operatorname{Hom}(\mathbb{Z}/n_i, \mathbb{Q}/\mathbb{Z}) \cong \bigoplus_i \mathbb{Z}/n_i$.
2. Trong dạng này $a = (a_i)$ với một $a_j \neq 0$ nào đó, chẳng hạn $0 < a_j < n_j$. Cho $\chi(x) = x_j/n_j$. Khi đó $\chi(a) = a_j/n_j \neq 0$ trong $\mathbb{Q}/\mathbb{Z}$.
3. $\mathrm{ev}$ cộng tính. Nếu $\mathrm{ev}(a) = 0$, thì $\chi(a) = 0$ với mỗi $\chi$, nên $a = 0$ theo phần 2. Áp dụng phần 1 hai lần, $\widehat{\widehat{A}}$ có cùng cấp với $A$, nên $\mathrm{ev}$ là toàn ánh. Cuối cùng, $\mathrm{ev}_A(a)(\widehat{f}(\chi)) = \chi(f(a)) = \mathrm{ev}_B(f(a))(\chi)$.
:::

::: solution exr:hadj-frobenius1910
1. Theo @eq:hadj-commutant, số chiều là $n + \sum_i 2(s - i) \deg d_i$. Mỗi $d_i$ có bậc ít nhất $1$, nên tổng bằng $0$ khi và chỉ khi $s = 1$.
2. Theo @thm:canf-jordan, $A$ đồng dạng với tổng trực tiếp của các khối $J_{p_i(\lambda)}(\lambda)$, và các ma trận đồng dạng có tâm hóa tử cùng số chiều. Một khối $J_e(\lambda)$ có một nhân tử bất biến duy nhất $(x - \lambda)^e$, nên $V_A \cong \bigoplus_{\lambda, i} k[x]/\bigl((x - \lambda)^{p_i(\lambda)}\bigr)$. Theo @prop:hadj-sums-products và @prop:hadj-cyclic-hom, số chiều là tổng của $\deg \gcd\bigl((x - \lambda)^a, (x - \mu)^b\bigr)$ trên các cặp hạng tử. Giá trị này bằng $0$ khi $\lambda \neq \mu$ và bằng $\min(a, b)$ khi $\lambda = \mu$.
3. Theo @thm:canf-rational, $V_A = \bigoplus_i k[x]v_i$ với $v_i$ có linh hóa tử $(d_i)$. Vì $A$ giao hoán với $A$, $Y$ giao hoán với $A$, nên $Y$ là $k[x]$-tuyến tính. Phép chiếu lên hạng tử $k[x]v_i$ giao hoán với $A$, nên $Y$ đưa mỗi hạng tử vào chính nó. Do đó $Yv_s = pv_s$ với một đa thức $p$. Vì $d_i \mid d_s$, có một ánh xạ $k[x]$-tuyến tính $\psi_i$ với $\psi_i(qv_s) = qv_i$ và $\psi_i = 0$ trên các hạng tử còn lại. Nó giao hoán với $A$, nên $Yv_i = Y\psi_i(v_s) = \psi_i(pv_s) = pv_i$. Vậy các ánh xạ $k[x]$-tuyến tính $Y$ và $p(A)$ bằng nhau trên các phần tử sinh $v_i$, và $Y = p(A)$.
:::

::: solution exr:hadj-kan1958
1. Áp dụng quy tắc cho $v = f: X \to P$ và cho $1_X$: $\beta_P(f) = \beta_P(f 1_X) = f\beta_X(1_X) = fu$. Vậy $\beta_P = u^*$ vừa đơn ánh vừa toàn ánh với mỗi $P$, và $u$ là một đẳng cấu theo phần 2 của @prop:hadj-left-adjoint.
2. Đặt $\beta_P = \Phi^{-1}\alpha_P: \operatorname{Hom}_S(T, P) \to \operatorname{Hom}_S(M \otimes_R N, P)$. Theo phần 3 của @thm:hadj-adjunction với $u = 1$, $\Phi(vf) = v_*\Phi(f)$, nên $\Phi^{-1}(v_*g) = v\Phi^{-1}(g)$. Khi đó $\beta_{P'}(vf) = \Phi^{-1}(v_*\alpha_P(f)) = v\beta_P(f)$, và phần 1 cho một đẳng cấu $M \otimes_R N \to T$.
:::

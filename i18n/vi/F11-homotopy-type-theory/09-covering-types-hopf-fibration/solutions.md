---
title: "Lời giải"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/solutions.md
source_hash: "49d513e7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hfib-opening

1. Một lần.
2. Không. Các vòng tròn là các thớ của cùng một ánh xạ, và hai thớ khác nhau không có điểm chung.
3. Nhóm $\pi_1(S^1) \cong \mathbb{Z}$.
:::

::: answer chk:hfib-coverings

1. Vận chuyển dọc theo $p \bullet q$ là vận chuyển dọc theo $p$ trước rồi dọc theo $q$ sau, nên phép vận chuyển cho một tác động từ bên phải. Vận chuyển dọc theo $p^{-1}$ biến nó thành một tác động từ bên trái, như trong @def:act-action.
2. Lớp $u(x) \equiv [(x, \lvert \mathrm{refl} \rvert_0)]$ của bước 4.
3. Ở bước 5. Phần tử của $\mathrm{biinv}(\tau_{a_0})$ cho một phần tử của $\mathrm{biinv}(\tau_a)$ với mỗi $a$, nhờ quy nạp dọc theo ánh xạ $(-1)$-liên thông $\hat a_0$.
:::

::: answer chk:hfib-universal

1. Đó là $\lVert \mathrm{base} = \mathrm{base} \rVert_0 \equiv \pi_1(S^1)$, và nhóm này đẳng cấu với $\mathbb{Z}$.
2. Phép vận chuyển trong $U$ dọc theo một vòng $r$ nhân vào bên phải với $\lvert r \rvert_0$. Tác động của @thm:hfib-coverings vận chuyển dọc theo vòng nghịch đảo, nên $g$ tác động bằng $k \mapsto k g^{-1}$, một tác động trái (@pit:act-right-multiplication).
3. Một. Theo @ex:hfib-transitive, tác động của $\mathbb{Z}$ lên $\mathrm{Fin}(3)$ phải là bắc cầu, và chỉ các $3$-chu trình cho một tác động bắc cầu. Chúng tạo thành một lớp liên hợp.
:::

::: answer chk:hfib-fibres

1. @prop:eqvt-fibre-projection, cho họ $P(x) := (f(x) = b_0)$.
2. Ta có $\alpha(\mathrm{refl}) \equiv ((e_0, f_0 \bullet \mathrm{refl}), \mathrm{refl})$, và $f_0 \bullet \mathrm{refl} \equiv f_0$ theo định nghĩa của phép nối. Điểm gốc là $((e_0, f_0), \mathrm{refl})$.
3. Ánh xạ $\Omega(E) \to \Omega(B)$. Trong phần 2 của @prop:hfib-fibre-of-fibre, nó là $\mathrm{inv} \circ \Omega(f)$, tức là $\Omega(f)$, tiếp theo là phép lấy vòng nghịch đảo.
:::

::: answer chk:hfib-long-exact

1. Không gian toàn phần $R$ co rút được, nên các nhóm của nó ở hai bên $\partial_1$ đều tầm thường. Ngoài ra, $\partial_1$ là một đồng cấu, nên hạt nhân tầm thường làm cho nó là đơn ánh.
2. Ánh xạ $\partial_0$ đi vào tập hợp có điểm gốc $\pi_0(\mathbb{Z})$ và không phải là một đồng cấu. Với một ánh xạ như thế, tính khớp và một hạt nhân tầm thường không chỉ ra được tính đơn ánh (@pit:hfib-degree-zero).
3. Ở các bậc $0$ và $1$. Ở bậc $2$, nó cho một toàn ánh.
:::

::: answer chk:hfib-h-spaces

1. Ánh xạ hằng với giá trị $0_{\mathbf{2}}$.
2. Phần 1 của @thm:trnc-connected-induction với $n = -1$ chỉ áp dụng được cho các họ $(-1)$-kiểu, tức là các họ mệnh đề.
3. Đó là $\mathrm{base}$, theo một phán đoán: $m(\mathrm{base}) \equiv \mathrm{id}_{S^1}$ theo quy tắc tính thứ nhất của đường tròn.
:::

::: answer chk:hfib-hopf-construction

1. Các phép tịnh tiến trái $\mu(a, -)$ cho các đường $\mathrm{ua}(e_a)$, nên chúng làm cho $H$ là một họ. Các phép tịnh tiến phải $\mu(-, u)$ làm cho $\mathrm{tot}(\rho)$, và do đó $\alpha$, là một tương đương.
2. Các đường $\mathrm{glue}(u, \mathrm{xor}(1, u))$, tức là $\mathrm{glue}(0, 1)$ và $\mathrm{glue}(1, 0)$.
3. Các ánh xạ được định nghĩa sao cho hai vế là cùng một hạng thức: $\beta(\tilde f(a, u))$ và $\mathrm{pr}_1(\alpha(a, u))$ đều tính ra $u$, và trong hình vuông kia, cả hai vế đều tính ra $\mu(a, u)$.
:::

::: answer chk:hfib-hopf

1. Tính khớp tại $\pi_1(\mathrm{fib}_p(\mathrm{N}))$: ảnh của $\partial_1$ là hạt nhân của ánh xạ tới nhóm tầm thường $\pi_1(E)$.
2. Chứng minh cần $\pi_k$ và $\pi_{k-1}$ của thớ $S^1$ tầm thường. Với $k = 2$, nhóm $\pi_1(S^1) \cong \mathbb{Z}$ không tầm thường.
3. Một đường chỉ tồn tại thuần túy thì chỉ cho một đẳng cấu tồn tại thuần túy, tức là một phần tử của $\lVert I \rVert_{-1}$. Kiểu co rút được $\lVert s = \mathrm{N} \rVert_0$ chỉ ra rằng mọi đường cho cùng một đẳng cấu, nên ta được một phần tử của $I$.
:::

::: answer chk:hfib-classical

1. Từ $|z|^2 - |w|^2 = -1$ và $|z|^2 + |w|^2 = 1$, ta được $z = 0$ và $|w| = 1$. Vậy thớ này là đường tròn gồm các điểm $(0, w)$ với $|w| = 1$. Nó chứa điểm $(0, i)$ của phép chiếu.
2. Đó là một tổng hữu hạn, tính bằng số học dấu phẩy động, xấp xỉ một tích phân. Nó cho thấy tích phân gần $1$, nhưng không cho một cận nào cho sai số, và nó không phải là một chứng minh trong tôpô hay trong lý thuyết kiểu.
3. Các điều kiện địa phương: liên thông đường địa phương và nửa địa phương đơn liên.
:::

## Bài tập

::: solution exr:hfib-constant-map
Theo định nghĩa, $\mathrm{fib}_c(b_0) \equiv \sum_{a : A} (c(a) = b_0) \equiv \sum_{a : A} (b_0 = b_0)$. Một kiểu $\Sigma$ trên một họ hằng là kiểu tích, nên kiểu này là $A \times \Omega(B, b_0)$, và ánh xạ đồng nhất là tương đương cần tìm.
:::

::: solution exr:hfib-point-fibre
Ở đây $\mathrm{fib}_{\hat a_0}(a_0) \equiv \sum_{t : \mathbf{1}} (a_0 = a_0)$. Các ánh xạ $(t, p) \mapsto p$ và $p \mapsto (\star, p)$ là nghịch đảo của nhau: một hợp thành là ánh xạ đồng nhất theo một phán đoán, và hợp thành kia đồng luân với ánh xạ đồng nhất nhờ quy nạp theo $t$.

Các nhóm của $\mathbf{1}$ đều tầm thường. Vậy với $k \ge 1$, tính khớp ở hai bên làm cho $\partial_k : \pi_{k+1}(A) \to \pi_k(\Omega A)$ là đơn ánh, vì nó là một đồng cấu có hạt nhân tầm thường, và là toàn ánh. Đây lại chính là phép dịch ở phần 2 của @prop:scir-groups. Ở bậc $0$, $\partial_0 : \pi_1(A) \to \pi_0(\Omega A)$ là toàn ánh và có hạt nhân tầm thường. Nó là một song ánh, vì cả hai vế đều là $\lVert \Omega(A, a_0) \rVert_0$, nhưng tính khớp không chỉ ra điều này.
:::

::: solution exr:hfib-circle-route
Cho $m$ là một tác động của $\mathbb{Z}$ lên một tập hợp $X$. Khi đó $e := m(1, -)$ là một tương đương với nghịch đảo $m(-1, -)$. Ngược lại, một tương đương $e$ cho tác động $m(n, x) := e^n(x)$, và các luật đúng nhờ quy nạp trên các số nguyên. Theo luật của phép nhân, $m(n, -) = m(1, -)^n$ với mỗi $n$, nên hai ánh xạ này là nghịch đảo của nhau. Vậy $\mathrm{Act}(\mathbb{Z}) \simeq \sum_{X : \mathcal{U}_0^{\leq 0}} (X \simeq X)$.

Đẳng cấu $\pi_1(S^1) \cong \mathbb{Z}$ của @cor:scir-circle-groups cho $\mathrm{Act}(\pi_1(S^1)) \simeq \mathrm{Act}(\mathbb{Z})$, và @thm:hfib-coverings cho $\mathrm{Cov}(S^1) \simeq \mathrm{Act}(\pi_1(S^1))$. Do đó một phủ ba lá, theo nghĩa tồn tại thuần túy, là một cặp $(\mathrm{Fin}(3), \sigma)$, và như trong @ex:hfib-circle-three, hai cặp như thế bằng nhau theo nghĩa tồn tại thuần túy khi và chỉ khi hai hoán vị liên hợp với nhau. Vậy có ba lớp.
:::

::: solution exr:hfib-loop-h-space
Đặt $e := \mathrm{refl}$ và $\mu(p, q) := p \bullet q$. Các luật grupoit cho $l(q) : \mathrm{refl} \bullet q = q$ và $r(p) : p \bullet \mathrm{refl} = p$. Mỗi phép tịnh tiến là một tương đương: $p \bullet -$ có nghịch đảo $p^{-1} \bullet -$, và $- \bullet q$ có nghịch đảo $- \bullet q^{-1}$, theo các luật grupoit. Điều này đúng cả khi $\Omega(A, a_0)$ không phải là $0$-liên thông.
:::

::: solution exr:hfib-and
Định nghĩa $0_{\mathbf{2}} \wedge y := 0_{\mathbf{2}}$ và $1_{\mathbf{2}} \wedge y := y$. Khi đó $l(y) := \mathrm{refl} : 1_{\mathbf{2}} \wedge y = y$. Với $r$, dùng quy nạp theo $x$: $0_{\mathbf{2}} \wedge 1_{\mathbf{2}} \equiv 0_{\mathbf{2}}$ và $1_{\mathbf{2}} \wedge 1_{\mathbf{2}} \equiv 1_{\mathbf{2}}$. Phép tịnh tiến $0_{\mathbf{2}} \wedge -$ là ánh xạ hằng với giá trị $0_{\mathbf{2}}$. Nếu nó có một nghịch đảo $g$ thì $1_{\mathbf{2}} = g(0_{\mathbf{2}} \wedge 1_{\mathbf{2}}) \equiv g(0_{\mathbf{2}} \wedge 0_{\mathbf{2}}) = 0_{\mathbf{2}}$, nhưng $0_{\mathbf{2}} \ne 1_{\mathbf{2}}$. Giả thiết không đúng là giả thiết $\mathbf{2}$ là $0$-liên thông: $\lVert \mathbf{2} \rVert_0 \simeq \mathbf{2}$ không co rút được.
:::

::: solution exr:hfib-xor-double
Theo phần 2 của @thm:hits-circle-universal, hai ánh xạ $S^1 \to \mathcal{U}_0$ bằng nhau khi chúng có cùng giá trị tại $\mathrm{base}$ và có các vòng bằng nhau. Trước hết, $H(\varphi(\mathrm{base})) \equiv H(\mathrm{N}) \equiv \mathbf{2}$. Với vòng, @prop:pths-ap-laws và các đường $\mathrm{ap}_H(\mathrm{merid}(a)) = \mathrm{ua}(e_a)$ của phép đệ quy cho
$$ \mathrm{ap}_{H \circ \varphi}(\mathrm{loop}) = \mathrm{ap}_H(\mathrm{merid}(0_{\mathbf{2}})) \bullet \mathrm{ap}_H(\mathrm{merid}(1_{\mathbf{2}}))^{-1} = \mathrm{ua}(e_0) \bullet \mathrm{ua}(e_1)^{-1} . $$
Ở đây $e_0 = \mathrm{id}$ và $e_1 = \mathrm{exch}$, theo tính ngoại diên của hàm và phép xét từng trường hợp. Với $\mathrm{ua}(\mathrm{id}) = \mathrm{refl}$, $\mathrm{ua}(e)^{-1} = \mathrm{ua}(e^{-1})$ và $\mathrm{exch}^{-1} = \mathrm{exch}$, vòng này là $\mathrm{ua}(\mathrm{exch})$. Vậy $H \circ \varphi = \mathrm{rec}_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch}))$.

Cách thứ nhất. Phần 1 của @prop:eqvt-type-formers cho $\sum_{z : S^1} H(\varphi(z)) \simeq \sum_{x : \Sigma \mathbf{2}} H(x)$. Vế trái là không gian toàn phần của @ex:scir-double, và nó là $S^1$ theo @exr:scir-double-circle; vế phải là $\mathbf{2} * \mathbf{2}$ theo @thm:hfib-hopf-construction. Cách thứ hai. @prop:hits-join-two cho $\mathbf{2} * \mathbf{2} \simeq \Sigma \mathbf{2}$, và @thm:hits-circle-suspension cho $\Sigma \mathbf{2} \simeq S^1$.
:::

::: solution exr:hfib-commutative
Với các đường $p : a = a'$ và $q : b = b'$, quy nạp theo $p$ và $q$ cho
$$ \mathrm{ap}_\mu(\mathrm{pair}^=(p, q)) = \mathrm{ap}_{\mu(-, b)}(p) \bullet \mathrm{ap}_{\mu(a', -)}(q) = \mathrm{ap}_{\mu(a, -)}(q) \bullet \mathrm{ap}_{\mu(-, b')}(p) . $$
Cho $p, q$ là các vòng tại $e$, và đặt $\rho := r(e)$ và $\lambda := l(e)$, hai đường $\mu(e, e) = e$. Quy nạp theo một đường $t : x = y$ cho $\mathrm{ap}_{\mu(-, e)}(t) = r(x) \bullet t \bullet r(y)^{-1}$ và $\mathrm{ap}_{\mu(e, -)}(t) = l(x) \bullet t \bullet l(y)^{-1}$. Tại $x \equiv y \equiv e$, ta được $\mathrm{ap}_{\mu(-, e)}(p) = \rho \bullet p \bullet \rho^{-1}$ và $\mathrm{ap}_{\mu(e, -)}(q) = \lambda \bullet q \bullet \lambda^{-1}$. Vậy
$$ (\rho \bullet p \bullet \rho^{-1}) \bullet (\lambda \bullet q \bullet \lambda^{-1}) = (\lambda \bullet q \bullet \lambda^{-1}) \bullet (\rho \bullet p \bullet \rho^{-1}) . $$
Nối với $\rho^{-1}$ ở bên trái và $\rho$ ở bên phải, và đặt $u := \rho^{-1} \bullet \lambda$, một vòng tại $e$. Khi đó $p \bullet (u \bullet q \bullet u^{-1}) = (u \bullet q \bullet u^{-1}) \bullet p$ với mọi vòng $p$ và $q$. Với một vòng $s$, lấy $q := u^{-1} \bullet s \bullet u$. Ta được $p \bullet s = s \bullet p$, và do đó $\lvert p \rvert_0 \lvert s \rvert_0 = \lvert s \rvert_0 \lvert p \rvert_0$. Quy nạp trên phép chặt cụt cho khẳng định với mọi phần tử của $\pi_1(A, e)$.
:::

::: solution exr:hfib-surjective
Xét $\pi_1(E) \to \pi_1(B) \to \pi_0(F)$. Thớ $F$ là $0$-liên thông, nên $\pi_0(F) \equiv \lVert F \rVert_0$ co rút được. Mỗi phần tử của $\pi_1(B)$ đi tới điểm gốc của nó. Theo tính khớp, mỗi phần tử đều thuộc ảnh của $\pi_1(f)$.
:::

::: solution exr:hfib-connecting
Thớ $\mathrm{fib}_p(\mathrm{N})$ tương đương với $S^1$ theo phần 1 của @thm:hfib-hopf, nên $\pi_0$ của nó co rút được. Các nhóm $\pi_1(E)$ và $\pi_2(E)$ tầm thường, theo phần 2 của @prop:scir-vanishing. Tính khớp tại $\pi_1(S^2)$: ảnh của $\pi_1(p)$ là hạt nhân của $\partial_0$, và hạt nhân này là toàn bộ $\pi_1(S^2)$, vì đích của $\partial_0$ co rút được. Ảnh của nhóm tầm thường $\pi_1(E)$ tầm thường, nên $\pi_1(S^2)$ tầm thường. Với $\partial_1$, xem chứng minh phần 3 của @thm:hfib-hopf: hạt nhân của nó là ảnh của $\pi_2(E)$, và ảnh của nó là hạt nhân của ánh xạ tới $\pi_1(E)$. Cả hai nhóm đều tầm thường và $\partial_1$ là một đồng cấu, nên nó là đơn ánh và toàn ánh.

Ánh xạ $\partial_0$ đi vào một tập hợp có một điểm. Mỗi ánh xạ như thế là ánh xạ hằng, và hạt nhân của nó là toàn bộ kiểu nguồn. Vậy $\partial_0$ không mang thông tin nào. Nó chỉ giúp ta suy ra, từ tính khớp tại $\pi_1(S^2)$, rằng $\pi_1(p)$ là toàn ánh.
:::

::: solution exr:hfib-truncated-product
Theo @exr:scir-product-groups, $\pi_n(S^3 \times \lVert S^2 \rVert_2) \cong \pi_n(S^3, \mathrm{N}) \times \pi_n(\lVert S^2 \rVert_2, \lvert \mathrm{N} \rvert_2)$. Cho $n \le 2$. Mặt cầu $S^3$ là $2$-liên thông (@cor:trnc-spheres), nên $\pi_n(S^3)$ tầm thường theo phần 2 của @prop:scir-vanishing. Ngoài ra, $\pi_n(\lVert S^2 \rVert_2) \cong \pi_n(S^2)$ theo @cor:trnc-homotopy-groups. Cho $n \ge 3$. Kiểu $\lVert S^2 \rVert_2$ là một $2$-kiểu, nên $\pi_n$ của nó tầm thường theo phần 1 của @prop:scir-vanishing. Ngoài ra, $\pi_n(S^3, \mathrm{N}) \cong \pi_n(S^2, \mathrm{N})$ theo phần 2 của @cor:hfib-sphere-groups. Trong cả hai trường hợp, một nhân tử tầm thường và nhân tử kia là $\pi_n(S^2)$.
:::

::: solution exr:hfib-torus
Theo @thm:pths-sigma-paths, $(t_0 = t_0) \simeq \Omega(S^1) \times \Omega(S^1)$, và @thm:scir-loops cho $\Omega(S^1) \simeq \mathbb{Z}$. Kiểu $\mathbb{Z} \times \mathbb{Z}$ là một tập hợp, nên $U(t_0) \equiv \lVert t_0 = t_0 \rVert_0 \simeq \mathbb{Z} \times \mathbb{Z}$.

Đặt $W := \sum_t U(t)$. Nó là $1$-liên thông theo phần 1 của @prop:hfib-universal. Đường tròn là một $1$-kiểu theo phần 1 của @cor:scir-circle-groups, nên $T$ là một $1$-kiểu, và $W$ là một $1$-kiểu theo @thm:ntyp-closure, vì các thớ của nó là tập hợp. Với một $1$-kiểu, ánh xạ $\lvert \cdot \rvert_1 : W \to \lVert W \rVert_1$ là một tương đương, theo @cor:trnc-of-ntype. Vậy $W \simeq \lVert W \rVert_1$, và kiểu này co rút được.
:::

::: solution exr:hfib-count
@thm:act-burnside đếm các quỹ đạo bằng trung bình cộng của số điểm cố định. Dưới phép liên hợp, $f$ giữ cố định $\sigma$ khi và chỉ khi $\sigma$ thuộc tâm hóa tử $C(f)$. Các tâm hóa tử có $6$ phần tử với hoán vị đồng nhất, $2$ phần tử với mỗi chuyển vị trong ba chuyển vị, và $3$ phần tử với mỗi $3$-chu trình trong hai $3$-chu trình. Vậy có $(6 + 3 \cdot 2 + 2 \cdot 3)/6 = 3$ lớp liên hợp. Trên các cặp, $f$ giữ cố định $(\sigma, \tau)$ khi và chỉ khi cả hai đều thuộc $C(f)$. Vậy có $(6^2 + 3 \cdot 2^2 + 2 \cdot 3^2)/6 = 66/6 = 11$ quỹ đạo.

Một cặp sinh ra một nhóm con không bắc cầu khi và chỉ khi nhóm con đó giữ cố định một điểm, tức là khi cả hai hoán vị thuộc $\{\mathrm{id}, \pi\}$ với một chuyển vị $\pi$. Mỗi chuyển vị trong ba chuyển vị cho $4$ cặp, và cặp $(\mathrm{id}, \mathrm{id})$ được đếm ba lần. Vậy có $12 - 2 = 10$ cặp không bắc cầu, và $36 - 10 = 26$ cặp bắc cầu. Bài kiểm thử `TestFigureEightThree` in ra $36$, $11$ và $26$.
:::

::: solution exr:hfib-hopf-identity
Vế trái là $4|z|^2|w|^2 + |z|^4 - 2|z|^2|w|^2 + |w|^4 = |z|^4 + 2|z|^2|w|^2 + |w|^4$, và đó là vế phải. Trên $(0, 1)$, ta cần $|z|^2 - |w|^2 = 1$ và $|z|^2 + |w|^2 = 1$. Vậy $w = 0$ và $|z| = 1$, và thớ là đường tròn gồm các điểm $(z, 0)$. Trên $(1, 0)$, ta cần $|z|^2 = |w|^2 = 1/2$ và $2 z \bar w = 1$. Khi đó $\bar w = 1/(2z) = \bar z$, nên thớ là đường tròn gồm các điểm $(z, z)$ với $|z|^2 = 1/2$. Bài kiểm thử `TestHopfIdentity` kiểm tra đẳng thức tại $1000$ điểm ngẫu nhiên với sai số tương đối dưới $10^{-9}$, và nó đạt trên máy kiểm thử của chúng tôi.
:::

::: solution exr:hfib-lean-identity
```lean
import Mathlib.Analysis.Complex.Basic

open Complex ComplexConjugate

theorem hopf_identity (z w : ℂ) :
    normSq (2 * z * conj w) + (normSq z - normSq w) ^ 2 =
      (normSq z + normSq w) ^ 2 := by
  simp only [map_mul, normSq_conj]
  have h2 : normSq (2 : ℂ) = 4 := by norm_num [normSq_apply]
  rw [h2]
  ring
```

Lời giải này đã được kiểm tra bằng Lean 4.36.0 và Mathlib trên máy kiểm thử của chúng tôi.

Hàm `normSq` là $|\cdot|^2$. Bước `simp` dùng các sự kiện rằng `normSq` có tính nhân và rằng $|\bar w| = |w|$. Khi đó đẳng thức là một đẳng thức đa thức theo $|z|^2$ và $|w|^2$, và `ring` chứng minh nó. Nếu $|z|^2 + |w|^2 = 1$ thì vế phải là $1$. Vậy điểm $h(z, w) = (c, t)$ có $|c|^2 + t^2 = 1$, và nó nằm trên $S^2$.
:::

::: solution exr:hfib-not-equivalent
Một tương đương đồng luân cho các đẳng cấu của mọi nhóm đồng điều, và $H_4(S^2) = 0$. Đặt $X := S^3 \times \mathbb{C}P^\infty$, với một điểm $s_0 \in S^3$. Các ánh xạ $i(y) := (s_0, y)$ và $\mathrm{pr}_2 : X \to \mathbb{C}P^\infty$ thỏa mãn $\mathrm{pr}_2 \circ i = \mathrm{id}$. Vậy $H_4(\mathrm{pr}_2) \circ H_4(i)$ là ánh xạ đồng nhất của $H_4(\mathbb{C}P^\infty)$, và $H_4(\mathbb{C}P^\infty)$ là một hạng tử trực tiếp của $H_4(X)$. Như trong phần 2 của @prop:cw-projective, $\mathbb{C}P^\infty$ có một ô ở mỗi số chiều chẵn và không có ô nào ở các số chiều lẻ. Vậy mọi ánh xạ biên tế bào đều bằng không, và $H_4(\mathbb{C}P^\infty) \cong \mathbb{Z}$. Do đó $H_4(X) \ne 0$, và $X$ không tương đương đồng luân với $S^2$.
:::

::: solution exr:hfib-two-torsors
Kiểu $B$ là $0$-liên thông. Phép chặt cụt của nó là một tập hợp, nên với $z : \lVert B \rVert_0$, khẳng định $z = \lvert b_0 \rvert_0$ là một mệnh đề, và ta có thể lấy $z \equiv \lvert (X, s) \rvert_0$. Theo @thm:trnc-paths, ta chỉ cần rằng tồn tại thuần túy một đường $(X, s) = b_0$. Theo @prop:ntyp-subtype-paths và tính đơn trị, chỉ cần tồn tại thuần túy một tương đương $X \simeq \mathbf{2}$, và $s$ cho điều đó.

Các vòng. Cũng hai bước đó cho $\Omega(B) \simeq (\mathbf{2} \simeq \mathbf{2})$. Một tương đương $e$ của $\mathbf{2}$ được xác định bởi $e(0_{\mathbf{2}})$, vì $e(1_{\mathbf{2}})$ phải là phần tử còn lại. Vậy $e \mapsto e(0_{\mathbf{2}})$ là một tương đương $(\mathbf{2} \simeq \mathbf{2}) \simeq \mathbf{2}$, với nghịch đảo đưa $0_{\mathbf{2}}$ tới $\mathrm{id}$ và đưa $1_{\mathbf{2}}$ tới $\mathrm{exch}$. Các đồng luân có được nhờ xét từng trường hợp, tính ngoại diên của hàm, và phần 2 của @thm:uafe-equivalence-property.

Không gian toàn phần. Các kiểu đường trong $B$ là tập hợp, nên $B$ là một $1$-kiểu, và phủ phổ dụng là $U(b) = \lVert b_0 = b \rVert_0 \simeq (b_0 = b) \simeq (\mathbf{2} \simeq X)$ với $b \equiv (X, s)$. Ánh xạ $e \mapsto e(0_{\mathbf{2}})$ đi từ $\mathbf{2} \simeq X$ tới $X$. Việc nó là một tương đương là một mệnh đề, $B$ là $0$-liên thông, và tại $b_0$ ánh xạ này là tương đương ở trên. Vậy nó là một tương đương tại mỗi $b$, theo lập luận của @prop:hfib-translations. Do đó họ $X$ là phủ phổ dụng của $B$, và không gian toàn phần của nó tương đương với $\sum_b (b_0 = b)$, một kiểu co rút được.
:::

::: solution exr:hfib-subgroups
Theo @thm:scir-bouquet, hình số tám $W_{\mathbf{2}}$ có $\pi_1$ là nhóm tự do $F_2$. Một nhóm con $K$ có chỉ số $3$ là nhóm con ổn định của một điểm trong một tác động bắc cầu lên $3$ lớp kề của $K$. Tác động có điểm gốc này là duy nhất, sai khác đẳng cấu. Theo @thm:hfib-coverings và @ex:hfib-transitive, chúng ứng với các phủ ba lá liên thông với một điểm đã chọn trên $\mathrm{pt}$. Vậy ta đếm các cặp $(\sigma, \tau)$ tác động bắc cầu lên $\mathrm{Fin}(3)$, sai khác phép liên hợp bởi các hoán vị $f$ với $f(0) = 0$. Một $f$ như thế giao hoán với một cặp bắc cầu thì giữ cố định mỗi điểm, nên $f = \mathrm{id}$. Vậy hai hoán vị giữ cố định $0$ tác động tự do lên $26$ cặp bắc cầu, và có $26/2 = 13$ lớp. @prop:covr-hall-count cho $s_3 = 3 \cdot 3! - (2! \, s_1 + 1! \, s_2) = 18 - 2 - 3 = 13$, và chương trình in ra $13$ với $n = 3$.
:::

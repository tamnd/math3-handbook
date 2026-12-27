---
title: "Lời giải"
source: content/F14-monoidal-categories/11-tannakian-categories/solutions.md
source_hash: "1d4ba8cc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tnag-opening
1. Ta có $\Delta(b) = a \otimes b + b \otimes d$, nên tổng là $S(a) b + S(b) d = db - bd = 0 = \varepsilon(b)$.
2. Có sáu phần tử: một ma trận trên $\mathbb{F}_2$ với định thức 1 là một ma trận khả nghịch, và có $3 \cdot 2$ ma trận như thế. Định thức của $1 + eN$ là $1 + e \operatorname{tr}(N)$, vì $e^2 = 0$. Vậy điều kiện là $\operatorname{tr}(N) = 0$.
3. Đó là $t = 1$ và $t = -1$. Họ ứng với $t = -1$ là $(-1)^n$ trên $V_n$.
:::

::: answer chk:tnag-group-schemes
1. Đó là $t \mapsto t^2$. Ảnh của ánh xạ đại số là $K[x^2, x^{-2}]$, và ảnh này không chứa $x$. Vậy đồng cấu này không phải là một phép nhúng đóng.
2. Gọi $\varphi \colon \mathcal{O}(G') \to \mathcal{O}(G)$ là ánh xạ của $f$. Một điểm $g$ thuộc hạt nhân khi và chỉ khi $g \circ \varphi = \eta \circ \varepsilon'$, tức là khi $g$ bằng $0$ trên $\varphi(\ker \varepsilon')$. Vậy hạt nhân được biểu diễn bởi thương của $\mathcal{O}(G)$ theo iđêan sinh bởi tập hợp này. Một hàm tử nhóm con được biểu diễn bởi một thương của $\mathcal{O}(G)$ là một nhóm con đóng.
3. Khi và chỉ khi $K$ chứa $n$ căn bậc $n$ khác nhau của 1. Khi đó $x^n - 1$ là một tích các nhân tử tuyến tính khác nhau, $\mathcal{O}(\mu_n) \cong K^n$, và $n$ điểm trên $K$ lập thành một nhóm cyclic. Ngược lại, nhóm hằng có $n$ điểm trên $K$.
:::

::: answer chk:tnag-representations
1. Câu trả lời là “có”. Các hệ số $x^2$ và $x^{-3}$ cùng các nghịch đảo của chúng sinh ra $x = (x^2)^2 x^{-3}$. Khi không có $e_2$, ta chỉ được $K[x^2, x^{-2}]$, và biểu diễn không trung thành.
2. Trên $\mathcal{O}(G)$. Đó là điểm $1_A$, tức là ánh xạ đồng nhất của $\mathcal{O}(G)$.
:::

::: answer chk:tnag-coalgebra
1. Với $P \subseteq K^2$, ánh xạ đồng nhất của $K^2$ thuộc $\omega(P) = P \otimes K^2$ chỉ khi $P = K^2$. Vậy $P_K = K^2$, và $A_K = M_2(K)$. Vì $\langle K \rangle$ là cả phạm trù nên $B$ là đối đại số có số chiều 4 đối ngẫu với $M_2(K)$, với $\Delta(c_{ij}) = \sum_k c_{ik} \otimes c_{kj}$.
2. Đó là đại số nhóm $K[\mathbb{Z}]$ xét như một đối đại số, với một phần tử cơ sở kiểu nhóm cho mỗi bậc.
:::

::: answer chk:tnag-main-theorem
1. Từ $d_i d_j = \binom{i + j}{i} d_{i + j}$, ta được $d_1^p = p! \, d_p = 0$. Nhưng $d_1 \neq 0$, trong khi $\mathcal{O}(\mathbb{G}_a) = K[x]$ không có phần tử lũy linh nào ngoài 0.
2. Chỉ có bước 4. Khi không có các vật đối ngẫu, một họ monoidal không nhất thiết khả nghịch, và $B$ là một song đại số giao hoán. Trước chứng minh, các vật đối ngẫu còn cho ta biết rằng các giá trị của $\omega$ hữu hạn chiều, và @thm:tnag-coalgebra cần điều đó.
:::

::: answer chk:tnag-dictionary
1. Ánh xạ $\varphi$ là $\varepsilon \colon \mathcal{O}(G) \to K$. Đó là một toàn ánh, nên $f$ là một phép nhúng đóng, và theo phần 2, mỗi không gian vectơ là một thương con của không gian của một biểu diễn. Ánh xạ này là đơn ánh chỉ khi $\mathcal{O}(G) = K$, tức là $G = 1$. Theo phần 3, với mọi $G$ khác, có một biểu diễn với một không gian con không phải là biểu diễn con.
2. Với các $n$ nguyên tố cùng nhau với 6. Hệ số là $x^n$, và $x^n$ cùng với $x^{-n}$ sinh ra $K[\mathbb{Z}/6]$ khi và chỉ khi $n$ sinh ra $\mathbb{Z}/6$.
:::

::: answer chk:tnag-examples
1. Ta có $T_s = 3$, $T_u = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ và $\log T_u = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$.
2. Trong $M_i = M^i / i!$ và trong các chuỗi của $\exp$ và $\log$, ở đó ta chia cho mọi số nguyên dương. Trong đặc số $p$, ta có $T^{p^k} = 1 + (T - 1)^{p^k}$, và vế phải bằng $1$ nếu $p^k \geq \dim V$.
3. Đó là nhóm $D(\mathbb{Z}/2) = \mu_2$. Nhóm này có một điểm trên mỗi trường có đặc số 2, và đại số của nó có số chiều 2.
:::

::: answer chk:tnag-tannakian
1. Trên $V^n$, các ánh xạ $i$ và $J$ thỏa mãn $i^2 = J^2 = -1$ và $iJ = -Ji$. Vậy $V^n$ là một không gian vectơ trên $\mathbb{H}$, số chiều thực của nó là một bội của 4, và số chiều phức của nó là chẵn.
2. Đó là $0$, vì hàm tử thớ trên $\mathbb{C}$ cho ta $\Lambda^3 \mathbb{C}^2 = 0$, và hàm tử này trung thành.
3. Ta có $\dim L = -1$, vì phép đối xứng trên $L \otimes L^*$ là $-1$. Một hàm tử thớ đưa $\dim L$ đến số chiều của một không gian, và số chiều ấy khác $-1$ trong đặc số 0.
:::

## Bài tập

::: solution exr:tnag-product
Đối với nhóm tích, $x$ là nguyên thủy và $y$ là kiểu nhóm: $\Delta(x) = x \otimes 1 + 1 \otimes x$, $\Delta(y) = y \otimes y$, $\varepsilon(x) = 0$, $\varepsilon(y) = 1$, $S(x) = -x$, $S(y) = y^{-1}$. Đối với luật thứ hai, $x(gh) = x(g) + y(g) x(h)$. Vậy $\Delta(x) = x \otimes 1 + y \otimes x$, còn $\Delta(y)$ và $\varepsilon$ vẫn như trước. Nghịch đảo của $(r, t)$ là $(-t^{-1} r, t^{-1})$, nên $S(x) = -y^{-1} x$ và $S(y) = y^{-1}$.
:::

::: solution exr:tnag-gm-gm
Theo @thm:tnag-hopf, một đồng cấu là một đồng cấu đại số Hopf $\varphi \colon K[x, x^{-1}] \to K[x, x^{-1}]$. Nó được xác định bởi $\varphi(x)$, và phần tử này là kiểu nhóm. Theo @prop:hpfm-grouplike, các phần tử kiểu nhóm của đại số nhóm $K[\mathbb{Z}]$ là các $x^n$. Mỗi phần tử này khả nghịch và cho ta một đồng cấu đại số Hopf. Vậy các đồng cấu là $t \mapsto t^n$, và các $n$ khác nhau cho ta các ánh xạ khác nhau. Ảnh của $\varphi$ là $K[x^n, x^{-n}]$. Ảnh này là cả đại số khi và chỉ khi $n = 1$ hoặc $n = -1$.
:::

::: solution exr:tnag-mu-real
Trên $\mathbb{R}$, các điểm là các số thực $r$ với $r^n = 1$: chỉ có $1$ khi $n$ lẻ, và có $1$ và $-1$ khi $n$ chẵn. Trên $\mathbb{R}[e]$, ta có $(a + be)^n = a^n + n a^{n - 1} b e$. Phần tử này bằng $1$ khi và chỉ khi $a^n = 1$ và $n a^{n - 1} b = 0$. Vì $a \neq 0$ nên $b = 0$. Vậy không có điểm mới nào, trái với $\mu_3$ trên $\mathbb{F}_3[e]$.
:::

::: solution exr:tnag-ga-gm
Một phần tử kiểu nhóm $f$ thỏa mãn $S(f) f = \varepsilon(f) = 1$, nên $f$ là một phần tử khả nghịch của $K[x]$. Các phần tử khả nghịch của $K[x]$ là các hằng số khác $0$, và $\varepsilon(f) = 1$ cho ta $f = 1$. Một đồng cấu $\mathbb{G}_a \to \mathbb{G}_m$ được cho bởi ảnh của $x \in K[x, x^{-1}]$, và ảnh này là kiểu nhóm. Vậy chỉ có đồng cấu tầm thường.
:::

::: solution exr:tnag-mu-reps
Ta có $\rho(v) = \sum_i E_i(v) \otimes x^i$ và $\Delta(x^i) = x^i \otimes x^i$. Luật $(\rho \otimes 1) \rho = (1 \otimes \Delta) \rho$ nói rằng $\sum_{i, j} E_j E_i (v) \otimes x^j \otimes x^i = \sum_i E_i(v) \otimes x^i \otimes x^i$. Vậy $E_i E_i = E_i$ và $E_j E_i = 0$ với $j \neq i$. Luật $(1 \otimes \varepsilon) \rho = 1$ nói rằng $\sum_i E_i = 1$. Vậy $V$ là tổng trực tiếp của các không gian $E_i(V)$. Cơ sở $x^i$ của $\mathcal{O}(\mu_n)$ tồn tại trên mỗi trường, và ta so sánh các hệ số trong cơ sở này. Một căn của đơn vị chỉ cần đến khi ta muốn tìm các $E_i$ từ tác động của các điểm trên $K$.
:::

::: solution exr:tnag-ga-ga
Một đồng cấu được cho bởi một phần tử nguyên thủy $f \in K[x]$, là ảnh của $x$. Vậy ta tìm các $f = \sum_n a_n x^n$ với $f(x + y) = f(x) + f(y)$. Hệ số của $x^i y^{n - i}$ với $0 < i < n$ cho ta $\binom{n}{i} a_n = 0$, và $x = y = 0$ cho ta $a_0 = 0$.

Trong đặc số 0, ta được $a_n = 0$ với mọi $n \geq 2$. Vậy các đồng cấu là $r \mapsto cr$ với $c \in K$. Trong đặc số $p$, viết $n = p^k m$ với $m$ nguyên tố cùng nhau với $p$. Nếu $m > 1$ thì $(x + y)^n = (x^{p^k} + y^{p^k})^m$ có số hạng $m \, x^{p^k} y^{n - p^k}$, với hệ số khác $0$. Vậy $a_n = 0$. Với $n = p^k$, phần tử $x^n$ là nguyên thủy. Vậy các đồng cấu là $r \mapsto \sum_k c_k r^{p^k}$ với hữu hạn $c_k \in K$.
:::

::: solution exr:tnag-alpha-reps
Viết $\rho(v) = \sum_{i = 0}^{p - 1} M_i(v) \otimes x^i$. Như đối với @eq:tnag-additive-comodule, ta được $M_0 = 1$, và ta so sánh các hệ số của $x^i \otimes x^j$ với $i, j < p$, trong đó $x^p = 0$. Vậy $M_i M_j = \binom{i + j}{i} M_{i + j}$ khi $i + j < p$ và $M_i M_j = 0$ khi $i + j \geq p$. Các số $i!$ với $i < p$ khả nghịch, nên $M_i = N^i / i!$ với $N = M_1$. Khi đó $N^p = (p - 1)! \, M_1 M_{p - 1} = 0$. Ngược lại, giả sử $N^p = 0$ và đặt $M_i = N^i / i!$. Các phương trình đầu đúng vì chúng là các đồng nhất thức của các hệ số nhị thức, và với $i + j \geq p$, tích chứa $N^p$. Trong đặc số 0, theo bước 1 trong chứng minh của @thm:tnag-integers, nhóm $\mathbb{G}_a$ cho ta các ánh xạ lũy linh.
:::

::: solution exr:tnag-filtered
Đặt $V = (K, 0)$ và $W = (K, K)$, và gọi $f \colon V \to W$ là ánh xạ đồng nhất của $K$. Đây là một cấu xạ. Nếu $f h = 0$ thì $h = 0$ như một ánh xạ tuyến tính, nên $f$ là một đơn cấu, và tương tự, $f$ là một toàn cấu. Nhưng $f$ không phải là một đẳng cấu, vì ánh xạ đồng nhất của $K$ không đưa $K$ vào $0$. Trong một phạm trù abel, mỗi cấu xạ vừa là đơn cấu vừa là toàn cấu đều là một đẳng cấu. Vậy phạm trù này không phải là phạm trù abel. Định lý đòi hỏi một phạm trù abel, nên ở đây định lý không nói gì.
:::

::: solution exr:tnag-finite-order
Giả sử $f^m = 1$. Đa thức $x^m - 1$ có $m$ nghiệm khác nhau trong $K$, nên $V$ là tổng trực tiếp của các không gian mà trên đó $f$ là một căn của đơn vị $\zeta$. Gọi $\Gamma \subset K^\times$ là nhóm mọi căn của đơn vị. Vậy $V$ là một không gian phân bậc theo $\Gamma$. Ngược lại, một không gian hữu hạn chiều phân bậc theo $\Gamma$ cho ta một $f$ có cấp hữu hạn. Các cấu xạ và các tích tensor khớp nhau, vì $f \otimes f'$ là $\zeta \zeta'$ trên $V_\zeta \otimes W_{\zeta'}$. Theo @prop:tnag-graded, nhóm cần tìm là $D(\Gamma)$. Nhóm này không phải là nhóm đại số, vì $\Gamma$ không hữu hạn sinh: hữu hạn căn của đơn vị sinh ra một nhóm hữu hạn, còn $\Gamma$ vô hạn.
:::

::: solution exr:tnag-gm-generators
Theo @prop:tnag-algebraic, điều đó xảy ra khi và chỉ khi các hệ số $x^{n_i}$ và các nghịch đảo của chúng sinh ra $K[x, x^{-1}]$. Các phần tử ấy sinh ra đại số nhóm của nhóm con của $\mathbb{Z}$ sinh bởi các $n_i$. Vậy điều kiện là nhóm con này bằng $\mathbb{Z}$, tức là ước chung lớn nhất của các $n_i$ bằng 1.
:::

::: solution exr:tnag-lean
Phép tương đương `liftMulEquiv` đi đến các đồng cấu vị nhóm $\mathbb{Z} \to R$, với $\mathbb{Z}$ được viết theo lối nhân. Một đồng cấu như thế có các giá trị khả nghịch và được cho bởi một phần tử khả nghịch.

```lean
import Mathlib.RingTheory.Bialgebra.MonoidAlgebra
import Mathlib.Algebra.Polynomial.Laurent

open LaurentPolynomial

noncomputable example {K R : Type*} [Field K] [CommRing R] [Algebra K R] :
    WithConv (K[T;T⁻¹] →ₐ[K] R) ≃* Rˣ :=
  (AddMonoidAlgebra.liftMulEquiv K R ℤ).symm.trans
    { toFun := fun f => (zpowersHom Rˣ).symm f.toHomUnits
      invFun := fun u => (Units.coeHom R).comp (zpowersHom Rˣ u)
      left_inv := fun f => by ext; simp
      right_inv := fun u => by ext; simp
      map_mul' := fun f g => by ext; simp }
```
:::

::: solution exr:tnag-dimension-two
Cho $H$ là một đại số như thế và gọi $x$ là một phần tử sinh ra không gian $\ker \varepsilon$, khi đó $1, x$ là một cơ sở. Vì $\ker \varepsilon$ là một iđêan nên $x^2 = ax$ với $a \in K$. Các luật đối đơn vị cho ta $\Delta(x) = x \otimes 1 + 1 \otimes x + b \, x \otimes x$ với $b \in K$. Phép đối nhân này có tính đối kết hợp: cả hai vế là $b^{-1} \bigl( (1 + bx) \otimes (1 + bx) \otimes (1 + bx) - 1 \bigr)$ nếu $b \neq 0$, và $x$ là nguyên thủy nếu $b = 0$.

*Điều kiện đối với $a$ và $b$.* Trong đặc số 2, bình phương của một tổng là tổng các bình phương. Vậy $\Delta(x)^2 = a (x \otimes 1 + 1 \otimes x) + a^2 b^2 \, x \otimes x$, và $\Delta(ax) = a (x \otimes 1 + 1 \otimes x) + ab \, x \otimes x$. Do đó $a^2 b^2 = ab$, và $ab$ là $0$ hoặc $1$. Ánh xạ đối cực có $S(x) = cx$, vì $\varepsilon \circ S = \varepsilon$. Luật $S * 1_H = \eta \circ \varepsilon$ tại $x$ nói rằng $cx + x + abc \, x = 0$, tức là $c (1 + ab) = 1$. Vậy trường hợp $ab = 1$ không thể xảy ra, và $ab = 0$. Ngược lại, khi $ab = 0$, ta lấy $c = 1$ và được một đại số Hopf.

*Ba trường hợp.* Phần tử $y = tx$ với $t \in K^\times$ thỏa mãn $y^2 = (ta) y$ và $\Delta(y) = y \otimes 1 + 1 \otimes y + (b / t) \, y \otimes y$. Vậy ta có thể đưa về một trong ba trường hợp.

- Trường hợp $a = 1$, $b = 0$: ta có $H = K[x]/(x^2 - x)$ với $x$ nguyên thủy. Các điểm trên $K$ là $0$ và $1$ với phép cộng, và $H \cong K \times K$. Đó là nhóm hằng $\mathbb{Z}/2$.
- Trường hợp $a = 0$, $b = 1$: với $g = 1 + x$, ta được $\Delta(g) = g \otimes g$ và $g^2 = 1 + x^2 = 1$. Đó là $\mu_2$.
- Trường hợp $a = b = 0$: đó là $\alpha_2$.

Ba đại số Hopf này đôi một không đẳng cấu. Đại số thứ nhất không có phần tử lũy linh nào ngoài 0, còn hai đại số kia có $x^2 = 0$. Đại số Hopf của $\mu_2$ có phần tử kiểu nhóm $g \neq 1$. Trong đại số Hopf của $\alpha_2$, một phần tử $1 + tx$ là kiểu nhóm chỉ khi $t^2 \, x \otimes x = 0$, nên $t = 0$.
:::

::: solution exr:tnag-integers-real
Gọi $\omega$ là hàm tử quên trên các biểu diễn thực của $\mathbb{Z}$, và $\omega_{\mathbb{C}}$ là hàm tử quên trên các biểu diễn phức $W$. Biểu diễn $W$ có một biểu diễn thực nền, và do đó $\theta \in G(\mathbb{R})$ cho ta một ánh xạ tuyến tính thực $\theta_W$. Phép nhân với $i$ là một cấu xạ của các biểu diễn thực. Vậy $\theta_W$ là tuyến tính phức. Họ $\theta_W$ là tự nhiên. Họ này tương thích với tích tensor trên $\mathbb{C}$, vì $W \otimes_{\mathbb{C}} W'$ là thương của $W \otimes_{\mathbb{R}} W'$ theo một biểu diễn con. Trên vật đơn vị $\mathbb{C} = \mathbb{R} \oplus \mathbb{R}$, họ này là ánh xạ đồng nhất. Theo @thm:tnag-integers trên $\mathbb{C}$, đó là tác động của một cặp $(r, \chi)$ với $r \in \mathbb{C}$ và $\chi \colon \mathbb{C}^\times \to \mathbb{C}^\times$.

*Điều kiện.* Gọi $\overline{W}$ là không gian $W$ với phép nhân $z * w = \bar{z} w$. Không gian này có cùng biểu diễn thực nền, nên $\theta_{\overline{W}} = \theta_W$. Với $W = \mathbb{C}$ và $T = \lambda$, giá trị riêng của $T$ trong $\overline{W}$ là $\bar{\lambda}$. Vậy $\theta_{\overline{W}}$ là phép nhân với $\chi(\bar{\lambda})$ trong $\overline{W}$, tức là phép nhân với $\overline{\chi(\bar{\lambda})}$ trong $W$. Do đó $\chi(\lambda) = \overline{\chi(\bar{\lambda})}$. Với $T = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ trên $W = \mathbb{C}^2$, ánh xạ $M = \log T$ trên $\overline{W}$ vẫn là ánh xạ ấy, và $\exp(rM) = \exp(\bar{r} M)$ cho ta $r = \bar{r}$.

*Chiều ngược lại.* Cho $r$ là một số thực và giả sử $\chi$ thỏa mãn điều kiện trên. Với một biểu diễn thực $V$, gọi $\theta$ là tác động của $(r, \chi)$ lên $W = V \otimes_{\mathbb{R}} \mathbb{C}$. Phép liên hợp phức $\kappa$ của $W$ giao hoán với $T$, nên $\kappa$ đưa $W_\lambda$ vào $W_{\bar{\lambda}}$ và giao hoán với $M$. Theo điều kiện trên, $\kappa$ giao hoán với $\theta$. Vậy $\theta$ đến từ một ánh xạ tuyến tính thực $\theta_V$ của $V$. Các ánh xạ này tự nhiên và tương thích với các tích tensor, vì điều đó đúng sau khi mở rộng đến $\mathbb{C}$. Vậy ta được một điểm của $G(\mathbb{R})$.

Hai phép dựng này là nghịch đảo của nhau. Một điểm $\theta$ của $G(\mathbb{R})$ tác động lên biểu diễn thực $V \otimes \mathbb{C} = V \oplus iV$ như $\theta_V \otimes 1$. Và nếu ta bắt đầu với $(r, \chi)$ thì họ trên một $W$ phức lại là tác động của $(r, \chi)$: ánh xạ $W \otimes_{\mathbb{R}} \mathbb{C} \to W$, $w \otimes z \mapsto zw$, là một cấu xạ của các biểu diễn phức. Cả hai phép dựng đều tương thích với các tích.
:::

::: solution exr:tnag-base-change
Cấu xạ $\iota$ là tuyến tính phức, tương thích với các bậc và giao hoán với $J$. Gọi $V'$ và $V''$ là các không gian con của $V$ mà trên đó $\iota$ lần lượt là $i$ và $-i$. Khi đó $V = V' \oplus V''$ như các không gian phân bậc. Với $v \in V'$, ta có $\iota(Jv) = J(\iota v) = J(iv) = -i \, Jv$. Vậy $J$ đưa $V'$ vào $V''$, và tương tự, đưa $V''$ vào $V'$. Vì $J$ là song ánh nên $J \colon V' \to V''$ là một song ánh.

*Hàm tử $V \mapsto V'$ là một tương đương.* Một cấu xạ $h$ giao hoán với $\iota$, nên $h$ là một cặp ánh xạ $h' \colon V' \to W'$ và $h'' \colon V'' \to W''$. Cấu xạ này giao hoán với $J$ khi và chỉ khi $h'' = J h' J^{-1}$. Công thức này của $h''$ cho ta một ánh xạ tuyến tính phức với mỗi $h'$. Từ đó suy ra phương trình $J h'' = h' J$ trên $V''$, vì $J^2 = (-1)^n$ ở cả hai vế. Vậy hàm tử này đầy đủ và trung thành. Với một không gian phân bậc $U$, gọi $\overline{U}$ là không gian $U$ với phép nhân $z * u = \bar{z} u$. Đặt $V = U \oplus \overline{U}$, với $\iota = i$ trên $U$ và $-i$ trên $\overline{U}$, và $J(u, u') = ((-1)^n u', u)$ ở bậc $n$. Ánh xạ $J$ này là nửa tuyến tính và $J^2 = (-1)^n$. Vậy $V$ là một vật với $V' = U$.

*Vật $X \oplus X$.* Một vectơ $(x, y)$ với $(-y, x) = (ix, iy)$ là $(x, -ix)$. Vậy $V'$ là một mặt phẳng phức ở bậc 1. Các tự đồng cấu của nó lập thành đại số ma trận $M_2(\mathbb{C})$. Đó là các tự đồng cấu của $X \oplus X$ giao hoán với $\iota$, tức là $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{C}$. Sau khi mở rộng đến $\mathbb{C}$, mặt phẳng này là một tổng của hai đường thẳng bậc 1, và lý do khiến không có hàm tử thớ đã mất đi.
:::

::: solution exr:tnag-unipotent
*Từ 2 suy ra 1.* Cho $V \neq 0$ hữu hạn chiều, và đặt $V_r = \{ v : \rho(v) \in V \otimes C_r \}$. Các $C_r$ tăng dần và có hợp là $A$, nên $V_r = V$ với $r$ đủ lớn. Gọi $r$ là số nhỏ nhất với $V_r \neq 0$. Giả sử $r \geq 1$, và lấy $v \in V_r$. Gọi $\pi \colon A \to A / C_{r - 1}$ là phép chiếu. Trong $\Delta(C_r) \subseteq \sum_i C_i \otimes C_{r - i}$, các số hạng với $i \geq 1$ được $1 \otimes \pi$ đưa đến $0$. Vậy
$$ (\rho \otimes \pi) \rho(v) = (1 \otimes 1 \otimes \pi)(1 \otimes \Delta) \rho(v) \in V \otimes C_0 \otimes A / C_{r - 1} . $$
Viết $(1 \otimes \pi) \rho(v) = \sum_k v_k \otimes a_k$ với các $a_k$ độc lập tuyến tính. Khi đó $\rho(v_k) \in V \otimes C_0$, nên $v_k \in V_0 = 0$. Do đó $(1 \otimes \pi) \rho(v) = 0$, và $v \in V_{r - 1} = 0$. Đây là một mâu thuẫn, nên $V_0 \neq 0$. Với $v \in V_0$, ta có $\rho(v) = w \otimes 1$, và đối đơn vị cho ta $w = v$.

*Từ 1 suy ra 2.* Không gian đối ngẫu $A^*$ là một đại số với $(fg)(a) = \sum f(a_1) g(a_2)$, và đại số này tác động lên mỗi đối môđun bởi $f v = \sum v_0 f(v_1)$. Vì $1 \in A$ là kiểu nhóm nên $f \mapsto f(1)$ là một đồng cấu đại số $A^* \to K$. Gọi $I$ là hạt nhân của đồng cấu này, đó là một iđêan, và $I^0 = A^*$. Đặt
$$ C_r = \{ a \in A : f(a) = 0 \text{ với mọi } f \in I^{r + 1} \} . $$
Khi đó $C_0 = K$ và $C_r \subseteq C_{r + 1}$.

Hợp của chúng là $A$. Cho $a \in A$, và lấy $U \subseteq A$ là một đối môđun con hữu hạn chiều chứa $a$. Áp dụng 1 cho $U$ và các thương của nó, ta được một dãy $0 = U_0 \subset U_1 \subset \dots \subset U_n = U$ các đối môđun con sao cho mỗi $U_k / U_{k - 1}$ là một đường thẳng với $\rho(v) = v \otimes 1$. Trên một đường thẳng như thế, $f$ tác động như $f(1)$. Vậy $I U_k \subseteq U_{k - 1}$ và $I^n U = 0$. Với $f \in I^n$, điều đó cho ta $\sum a_1 f(a_2) = 0$. Ta áp dụng $\varepsilon$ và được $f(a) = 0$. Vậy $a \in C_{n - 1}$.

Phép đối nhân. Cho $a \in C_r$. Theo @thm:rphf-finiteness, $a$ và $1$ thuộc một đối đại số con hữu hạn chiều $D$. Phép thu hẹp $A^* \to D^*$ là một đồng cấu đại số toàn ánh. Phép thu hẹp này đưa $I$ lên $I_D = \{ f \in D^* : f(1) = 0 \}$, vì một dạng trên $D$ mở rộng được thành một dạng trên $A$. Vậy phép thu hẹp đưa $I^k$ lên $I_D^k$, và $D_k = C_k \cap D$ là tập hợp các $d \in D$ mà trên đó $I_D^{k + 1}$ bằng $0$. Trong trường hợp hữu hạn chiều, điều đó có nghĩa là các dạng bằng $0$ trên $D_k$ chính là các phần tử của $I_D^{k + 1}$. Đặt $D_{-1} = 0$.

Chọn một cơ sở của $D$ chứa một cơ sở của mỗi $D_k$. Gọi mức của một vectơ cơ sở $b$ là số $k$ nhỏ nhất với $b \in D_k$, hoặc $\infty$. Vectơ $b^*$ của cơ sở đối ngẫu bằng $0$ trên $D_{k - 1}$ với mỗi $k$ không lớn hơn mức của $b$. Vậy $b^* \in I_D^k$ với các $k$ này. Bây giờ viết $\Delta(a) = \sum t_{bc} \, b \otimes c$. Nếu tổng các mức của $b$ và $c$ ít nhất là $r + 1$ thì có $k$ và $l$, không lớn hơn các mức tương ứng này, với $k + l = r + 1$. Khi đó $b^* c^* \in I_D^{r + 1}$, và $t_{bc} = (b^* c^*)(a) = 0$. Vậy $\Delta(a)$ là một tổng các số hạng $b \otimes c$ mà các mức có tổng không vượt quá $r$, và $\Delta(a)$ thuộc $\sum_i C_i \otimes C_{r - i}$.

*Nhóm cộng tính.* Trong đặc số 0, một dạng $f$ trên $K[x]$ là dãy các số $f_n = f(x^n) / n!$, và phép nhân là $(fg)_n = \sum_i f_i g_{n - i}$. Vậy $A^* = K[[t]]$ với $f = \sum_n f_n t^n$, và $I = (t)$. Do đó $C_r$ là không gian các đa thức có bậc không vượt quá $r$.
:::

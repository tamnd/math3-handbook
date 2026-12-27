---
title: "Lời giải"
source: content/F14-monoidal-categories/10-tannaka-finite-groups/solutions.md
source_hash: "d792849d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tnfg-opening
1. Trên $K$, phần tử này tác động bởi $3 + 5 = 8$, và trên $L$ bởi $3 - 5 = -2$. Vậy nó là cặp $(8, -2)$.
2. Với nhóm tầm thường, vì nhóm này không có biểu diễn bất khả quy không tầm thường nào, và với $\mathbb{Z}/2$, vì khi đó họ này là tác động của $g$. Với các nhóm khác, họ này không phải là phần tử nào của $G$. Nếu là một tự đẳng cấu tensor thì theo @thm:tnfg-tannaka, họ này là một phần tử $g$ của tâm với $g^2 = 1$, bằng $-1$ trên mọi $V$ bất khả quy không tầm thường. Khi đó $\chi(g) = -\chi(1)$ với các đặc trưng $\chi$ ấy, và $0 = \sum_\chi \chi(1) \chi(g) = 1 - (\lvert G \rvert - 1)$ đối với biểu diễn chính quy. Do đó $\lvert G \rvert = 2$.
:::

::: answer chk:tnfg-endomorphisms
1. Họ $\theta_V \otimes \theta_W$ ứng với $(g_1 + g_2) \otimes (g_1 + g_2)$, và họ $\theta_{V \otimes W}$ ứng với $g_1 \otimes g_1 + g_2 \otimes g_2$. Hai phần tử này khác nhau, nên @eq:tnfg-tensor không đúng.
2. Số chiều là $\dim K[S_3] = 6$. Trên $\mathbb{C}$, một họ tự nhiên là một cách chọn tùy ý một số cho $K$, một số cho $L$ và một ma trận $2 \times 2$ cho $V$, và $1 + 1 + 4 = 6$.
:::

::: answer chk:tnfg-theorem
1. Ta có $\Delta(a) = \sum_g a_g \, g \otimes g$ và $a \otimes a = \sum_{g, h} a_g a_h \, g \otimes h$. Vậy $a_g a_h = 0$ với $g \neq h$ và $a_g^2 = a_g$, và $\sum_g a_g = 1$. Mỗi $a_g$ là $0$ hoặc $1$, nhiều nhất một số trong chúng là $1$, và theo tổng thì có đúng một số là $1$.
2. Đó là tác động của $g$ lên $K^G$: hàm $f$ được đưa đến $x \mapsto f(xg)$.
:::

::: answer chk:tnfg-homomorphisms
1. Lấy $\eta_V(v) = gv$. Đây là một ánh xạ giữa các biểu diễn $V \to f^* V$, vì $g(xv) = (g x g^{-1})(gv)$. Họ này tự nhiên và monoidal vì nó là tác động của một phần tử.
2. Trên đường thẳng với $-1$, các phần tử tác động như ánh xạ đồng nhất là $0$ và $2$. Vậy $N = \{0, 2\}$.
:::

::: answer chk:tnfg-recognition
1. Ta có $\omega(V) = V \otimes K^2 = \operatorname{Hom}(K^2, V)$, sai khác một đẳng cấu. Theo bổ đề Yoneda, các tự đồng cấu tự nhiên là các ma trận $2 \times 2$, nên $\operatorname{End}(\omega) \cong M_2(K)$. Hàm tử này không thể là monoidal mạnh: không gian $\omega(K)$ có số chiều 2 và không đẳng cấu với vật đơn vị $K$.
2. Giả thiết đóng đại số: ở bước 4, chỗ mà thương của $eA$ là $K$. Đặc số 0: ở bước 1, qua @lem:tnfg-primitive.
:::

::: answer chk:tnfg-fibre-functors
1. Với $d > 0$, vì khi đó $d = c^2$ có nghiệm. Sai khác một đẳng cấu, có hai hàm tử thớ, $\omega_1$ và $\omega_{-1}$.
2. Để có tính giao hoán của $B$. Một đại số $B \neq 0$ không giao hoán không nhất thiết có một đồng cấu đến $K$, như đại số ma trận $M_2(K)$ cho thấy.
:::

::: answer chk:tnfg-link-compact
1. Họ $\theta$ là $t^n$ trên $L_n$ với $t^2 = 1$. Vậy $t = \pm 1$, và giá trị trên $L_3$ là $t^3 = t = \pm 1$.
2. Đó là nhóm các $t$ với $t^n = 1$, và nhóm này lại là $\mathbb{Z}/n$. Ở đây $L_n$ đẳng cấu với đường thẳng tầm thường $L_0$.
:::

## Bài tập

::: solution exr:tnfg-cyclic-three
Cho $g$ là phần tử sinh và $\zeta = e^{2 \pi i / 3}$. Mỗi biểu diễn là một tổng của các đường thẳng $L_0, L_1, L_2$, trên đó $g$ tác động bởi $1, \zeta, \zeta^2$. Một họ tự nhiên là một bộ ba số $(t_0, t_1, t_2)$, và phép hợp thành là phép nhân ở từng vị trí. Vậy $\operatorname{End}(\omega) \cong \mathbb{C}^3$. Bộ ba $(1, 0, 0)$ là phép chiếu lên các vectơ bất biến, tức là phần tử $\frac{1}{3}(1 + g + g^2)$. Theo $L_1 \otimes L_1 \cong L_2$ và $L_1 \otimes L_2 \cong L_0$, các tự đẳng cấu tensor là các bộ ba $(1, t, t^2)$ với $t^3 = 1$, tất cả có ba bộ.
:::

::: solution exr:tnfg-klein
Các biểu diễn bất khả quy là bốn đường thẳng $K, L, L', L \otimes L'$, theo dấu của hai phần tử sinh. Cho $\theta$ là $b$ trên $L$ và là $b'$ trên $L'$. Khi đó $\theta$ là $b b'$ trên $L \otimes L'$ và là $1$ trên $K$. Vì $L \otimes L \cong K$ và $L' \otimes L' \cong K$, ta được $b^2 = b'^2 = 1$. Các điều kiện này là đủ, vì điều kiện cho mỗi tích tensor của hai trong số các đường thẳng ấy suy ra từ chúng. Bốn nghiệm $(\pm 1, \pm 1)$ là tác động của bốn phần tử.
:::

::: solution exr:tnfg-trivial
Hàm tử $f^*$ đưa $V$ đến không gian $V$ với tác động tầm thường của $H$. Hàm tử này là đầy đủ khi và chỉ khi $f$ là toàn ánh, tức là khi và chỉ khi $G = 1$. Điều này không phụ thuộc vào $H$. Mỗi $W$ là một thương của một $f^* V$ nào đó khi và chỉ khi $H = 1$: một thương của một biểu diễn tầm thường là tầm thường, và $K[H]$ chỉ tầm thường khi $H = 1$.
:::

::: solution exr:tnfg-modular
1. Ta có $K[G] = K[g]/(g^p - 1)$ và $g^p - 1 = (g - 1)^p$ trong đặc số $p$. Với $g = 1 + x$, ta được $\Delta(x) = g \otimes g - 1 \otimes 1 = (1 + x) \otimes (1 + x) - 1 \otimes 1 = x \otimes 1 + 1 \otimes x + x \otimes x$.
2. Điều kiện $\varepsilon(a) = 1$ cho $\alpha = 1$, vì $\varepsilon(x) = 0$. Khi đó $\Delta(a) = 1 \otimes 1 + \beta (x \otimes 1 + 1 \otimes x + x \otimes x)$ và $a \otimes a = 1 \otimes 1 + \beta (x \otimes 1 + 1 \otimes x) + \beta^2 \, x \otimes x$. Vậy $\beta^2 = \beta$, và $\beta = 0$ hoặc $\beta = 1$. Các nghiệm là $a = 1$ và $a = 1 + x = g$.
:::

::: solution exr:tnfg-not-natural
Ta có $\theta_K = 1$, và $\theta_V \otimes \theta_W$ là số $\dim(V) \dim(W) = \dim(V \otimes W)$. Vậy @eq:tnfg-tensor đúng. Với ánh xạ $f \colon K \to K \oplus K$ có $f(1) = (1, 0)$, ánh xạ $\theta_{K \oplus K} \circ f$ là $2f$, còn $f \circ \theta_K$ là $f$. Vậy @eq:tnfg-natural không đúng.
:::

::: solution exr:tnfg-center
Một tự đồng cấu tự nhiên $\theta$ của hàm tử đồng nhất là một tự đồng cấu tự nhiên của $\omega$ mà mỗi $\theta_V$ là một ánh xạ giữa các biểu diễn. Theo @thm:tnfg-end, đó là tác động của một $a \in K[G]$ nào đó. Nếu $\theta_{K[G]}$ là một ánh xạ giữa các biểu diễn thì $ga = g \, \theta_{K[G]}(1) = \theta_{K[G]}(g) = ag$ với mọi $g$, nên $a$ thuộc tâm của $K[G]$. Ngược lại, tác động của một phần tử thuộc tâm giao hoán với $G$. Vậy các tự đồng cấu tự nhiên là tâm của $K[G]$. Các tự đồng cấu monoidal là các phần tử kiểu nhóm thuộc tâm theo @thm:tnfg-tannaka, và đó là các $g \in G$ giao hoán với $G$.
:::

::: solution exr:tnfg-minus-one
Theo phần 3 của @prop:tnfg-twisted, đại số ấy là $K[y]/(y^2 + 1)$. Với $K = \mathbb{Q}$, đây là trường $\mathbb{Q}(i)$. Với $K = \mathbb{C}$, đây là $\mathbb{C} \times \mathbb{C}$, qua $y \mapsto (i, -i)$. Trên $\mathbb{C}$, ta có $-1 = i^2$, nên $\omega_{-1} \cong \omega$ theo phần 2. Trên $\mathbb{Q}$, số $-1$ không phải là một bình phương, nên hai hàm tử không đẳng cấu.
:::

::: solution exr:tnfg-abelianization
Một đường thẳng là một đồng cấu $G \to \mathbb{C}^\times$, và $\otimes$ nhân các đồng cấu. Hai đường thẳng đẳng cấu khi và chỉ khi hai đồng cấu bằng nhau. Đường thẳng đối ngẫu là nghịch đảo. Vậy các lớp lập thành nhóm $\operatorname{Hom}(G, \mathbb{C}^\times)$, tức là $\operatorname{Hom}(A, \mathbb{C}^\times)$ với nhóm abel hữu hạn $A = G/[G, G]$. Với $A = \mathbb{Z}/n_1 \times \dots \times \mathbb{Z}/n_r$, một đồng cấu là một cách chọn một căn bậc $n_i$ của đơn vị cho mỗi $i$, nên nhóm này đẳng cấu với $A$. Với $S_3$, các đường thẳng là $K$ và $L$, và ta được $\mathbb{Z}/2$.
:::

::: solution exr:tnfg-count
Theo phần 2 của @thm:tnfg-homomorphisms, các hàm tử này là các đồng cấu $f \colon \mathbb{Z}/2 \to S_3$. Ảnh của phần tử sinh là một phần tử $s$ với $s^2 = 1$: phần tử trung hòa hoặc một trong ba chuyển vị. Vậy có 4 hàm tử. Theo phần 3, hai hàm tử trong số đó đẳng cấu khi và chỉ khi hai phần tử liên hợp với nhau. Ba chuyển vị liên hợp với nhau, nên có 2 hàm tử, sai khác một đẳng cấu.
:::

::: solution exr:tnfg-alpha-p
Cho $a$ là một phần tử kiểu nhóm. Vì $y^p = 0$ nên lũy thừa bậc $p$ của $\sum_i a_i y^i$ là $a_0^p$, và $a_0 = \varepsilon(a) = 1$. Vậy $a^p = 1$. Giả sử $a \neq 1$. Khi đó $1, a, \dots, a^{p - 1}$ là $p$ phần tử kiểu nhóm khác nhau, và chúng độc lập tuyến tính (@prop:hpfm-grouplike). Vậy chúng là một cơ sở, và $H = K[\mathbb{Z}/p]$ như các đại số Hopf. Bây giờ $y = \sum_i c_i a^i$ là nguyên thủy, nên $\sum_i c_i \, a^i \otimes a^i = \sum_i c_i (a^i \otimes 1 + 1 \otimes a^i)$. Với $i \neq 0$, hạng tử $a^i \otimes 1$ chỉ có ở vế phải, nên $c_i = 0$. Khi đó $c_0 = 2 c_0$, do đó $c_0 = 0$ và $y = 0$. Điều này sai, nên $a = 1$.
:::

::: solution exr:tnfg-infinite
Cho $f \colon V \to W$ là một ánh xạ giữa các biểu diễn. Nếu $(T - \lambda)^n v = 0$ thì $(T - \lambda)^n f(v) = 0$, nên $f(V_\lambda) \subseteq W_\lambda$ và $\theta$ là tự nhiên. Trên $V_\lambda \otimes W_\mu$, ta có
$$ T \otimes T - \lambda \mu = (T - \lambda) \otimes T + \lambda \otimes (T - \mu) . $$
Hai hạng tử này lũy linh và giao hoán với nhau, nên tổng của chúng là lũy linh. Do đó $V_\lambda \otimes W_\mu \subseteq (V \otimes W)_{\lambda \mu}$, và $\theta_{V \otimes W} = \theta_V \otimes \theta_W$. Ngoài ra, $\theta_K = 1$, và $\theta_V$ khả nghịch vì $\lambda \neq 0$.

Giả sử $\theta$ là tác động $T^n$ của số nguyên $n$. Trên các đường thẳng với $T = \lambda$, điều này nói rằng $\lambda^n = \lambda$ với mọi $\lambda \in K^\times$. Trường $K$ là vô hạn, nên $n = 1$. Nhưng với một khối Jordan $T$ cỡ 2, ta có $\theta_V = \lambda \neq T$.
:::

::: solution exr:tnfg-determines
Hàm tử $\omega_H \circ F$ là $K$-tuyến tính, khớp và monoidal mạnh, và nó tương thích với các phép đổi chỗ. Vậy nó là một hàm tử thớ đối xứng, và theo @thm:tnfg-unique, có một đẳng cấu monoidal $\omega_H \circ F \cong \omega_G$. Theo @thm:tnfg-homomorphisms, ta được $F \cong f^*$ với một đồng cấu $f \colon H \to G$. Vì $F$ là một tương đương nên $f^*$ là đầy đủ, và mỗi $W$ đẳng cấu với một $f^* V$ nào đó. Theo @prop:tnfg-injective-surjective, $f$ là toàn ánh và đơn ánh.
:::

::: solution exr:tnfg-lean
Định lý thứ nhất nói rằng các phần tử kiểu nhóm là ảnh của `MonoidAlgebra.of`. Chỗ trống thứ hai là hợp thành của ba đẳng cấu.

```lean
import Mathlib.RepresentationTheory.Tannaka
import Mathlib.RingTheory.Bialgebra.MonoidAlgebra

open CategoryTheory TannakaDuality
universe u

example {K G : Type*} [Field K] [Group G] (a : MonoidAlgebra K G)
    (h : IsGroupLikeElem K a) : ∃ g, MonoidAlgebra.of K G g = a :=
  MonoidAlgebra.isGroupLikeElem_iff_mem_range_of.1 h

noncomputable example {K G H : Type u} [Field K]
    [Group G] [Finite G] [Group H] [Finite H]
    (e : Aut (FiniteGroup.forget K G) ≃* Aut (FiniteGroup.forget K H)) :
    G ≃* H :=
  ((FiniteGroup.equiv K G).trans e).trans (FiniteGroup.equiv K H).symm
```
:::

::: solution exr:tnfg-subcategories
Một biểu diễn thuộc cả hai phạm trù khi và chỉ khi $N$ và $N'$ tác động như ánh xạ đồng nhất, tức là khi và chỉ khi nhóm con $N N'$ tác động như vậy. Do đó $\mathcal{D}_N \cap \mathcal{D}_{N'} = \mathcal{D}_{N N'}$.

Phạm trù nhỏ nhất chứa cả hai là $\mathcal{D}_M$ với một nhóm con chuẩn tắc $M$ nào đó. Vì $\mathcal{D}_N \subseteq \mathcal{D}_M$ nên nhóm $M$ tác động như ánh xạ đồng nhất trên $K[G/N]$, do đó $M \subseteq N$. Tương tự, $M \subseteq N'$. Vậy $M \subseteq N \cap N'$. Phạm trù $\mathcal{D}_{N \cap N'}$ chứa cả hai phạm trù, nên $\mathcal{D}_M \subseteq \mathcal{D}_{N \cap N'}$, và do đó $N \cap N' \subseteq M$. Vậy $M = N \cap N'$.
:::

::: solution exr:tnfg-faithful
Cho $\mathcal{D}$ là phạm trù con đầy đủ gồm các biểu diễn đẳng cấu với một biểu diễn con của một tổng trực tiếp hữu hạn của các lũy thừa $V^{\otimes n}$, $n \geq 0$. Phạm trù này chứa $V^{\otimes 0} = K$, và nó đóng với vật con và tổng trực tiếp hữu hạn. Nó đóng với tích tensor, vì một tích tensor của hai không gian con là một không gian con của tích tensor, và $V^{\otimes m} \otimes V^{\otimes n} = V^{\otimes (m + n)}$. Chỉ có $1$ tác động như ánh xạ đồng nhất trên $V$, nên $\mathcal{D} = \operatorname{Rep}_K(G)$ theo @prop:tnfg-normal.

Cho $W$ là bất khả quy, và cho $W \to \bigoplus_i V^{\otimes n_i}$ là một đơn ánh giữa các biểu diễn. Một trong các thành phần $W \to V^{\otimes n_i}$ của nó khác không. Hạt nhân của thành phần này là một biểu diễn con của $W$ và khác $W$, nên bằng $0$.
:::

::: solution exr:tnfg-g-sets
Đại số $K^X$ là một tích của các bản sao của $K$. Ngược lại, giả sử $B$ đẳng cấu với $K^n$ như các đại số. Cho $X$ là tập các đồng cấu đại số $B \to K$. Có $n$ đồng cấu như thế, và $b \mapsto (x(b))_{x \in X}$ là một đẳng cấu $B \to K^X$. Nhóm tác động lên $X$ bởi $(gx)(b) = x(g^{-1} b)$, và khi đó $b \mapsto (x(b))_x$ tương thích với tác động. Vậy sai khác một đẳng cấu, các đại số $K^X$ là các $B$ đẳng cấu với một $K^n$ nào đó như các đại số. Vì $K$ đóng đại số nên đó là các đại số giao hoán hữu hạn chiều không có phần tử lũy linh nào ngoài 0.

Một đồng cấu $K^Y \to K^X$ giữa các đại số trong $\operatorname{Rep}_K(G)$ đưa một điểm $x$ của $K^X$ đến một điểm của $K^Y$. Vậy nó là $f \mapsto f \circ u$ với đúng một ánh xạ $u \colon X \to Y$, và $u$ tương thích với tác động. Các $G$-tập hữu hạn lập thành phạm trù đối của phạm trù các đại số này.
:::

::: solution exr:tnfg-sweedler
Đại số $H$ có cơ sở $1, g, x, gx$ với $g^2 = 1$, $x^2 = 0$ và $gx = -xg$. Đặt $e_\pm = \frac{1}{2}(1 \pm g)$. Đây là các lũy đẳng với $e_+ + e_- = 1$, nên $H = H e_+ \oplus H e_-$. Vì $g e_\pm = \pm e_\pm$ nên môđun $P_\pm = H e_\pm$ có cơ sở $e_\pm$, $x e_\pm$. Phần tử $g$ tác động lên $e_\pm$ bởi $\pm 1$ và lên $x e_\pm$ bởi $\mp 1$. Cho $U \neq 0$ là một môđun con của $P_\pm$. Nếu $U$ chứa một vectơ có phần khác không theo $e_\pm$ thì tác động của $x$ cho $x e_\pm \in U$. Trong trường hợp còn lại, $U$ là đường thẳng của $x e_\pm$. Vậy $x e_\pm$ thuộc mỗi môđun con khác không, và $P_\pm$ không phân tích được.

Theo @cor:tnfg-end-algebra, một tự đồng cấu tự nhiên của $\omega$ là một phần tử $a \in H$, và nó là monoidal khi và chỉ khi $a$ có kiểu nhóm, như trong chứng minh của @thm:tnfg-tannaka. Viết $a = \alpha + \beta g + \gamma x + \delta gx$. Không gian sinh bởi $1, g$ và không gian sinh bởi $x, gx$ cho một phân bậc của $H$ tương thích với $\Delta$. Phần của $a \otimes a$ trong tích của không gian thứ hai với chính nó là $(\gamma x + \delta gx) \otimes (\gamma x + \delta gx)$, còn $\Delta(a)$ không có phần nào như thế, vì $\Delta(x)$ và $\Delta(gx)$ có bậc 1. Vậy $\gamma = \delta = 0$, và $a$ có kiểu nhóm trong $K[\mathbb{Z}/2]$. Do đó $a = 1$ hoặc $a = g$.

Một tương đương tương thích với các hàm tử quên cho một đẳng cấu giữa các đại số $\operatorname{End}(\omega)$, và đó là $H$ và $K[G]$. Nếu tương đương ấy là monoidal thì đẳng cấu này tương thích với các phép đối nhân theo @eq:tnfg-coproduct. Điều này không thể xảy ra, vì $K[G]$ là đối giao hoán còn $H$ thì không.
:::

::: solution exr:tnfg-all-fibre
Cho $\omega'$ là một hàm tử thớ với cấu trúc $\varphi'$, $\varphi'_0$, và đặt $w_0 = \varphi'_0(1)$. Cho $\mu \colon L \otimes L \to K$ là đẳng cấu với $1 \otimes 1 \mapsto 1$. Khi đó $\omega'(L) \otimes \omega'(L) \cong \omega'(K) \cong K$, nên $\omega'(L)$ là một đường thẳng. Cho $l \neq 0$ thuộc đường thẳng này. Khi đó $\omega'(\mu) \varphi'(l \otimes l) = d \, w_0$ với một $d \in K^\times$ nào đó. Một vectơ $v \in V_+$ cho một ánh xạ $c_v \colon K \to V$, $1 \mapsto v$, và một vectơ $v \in V_-$ cho $c_v \colon L \to V$, $1 \mapsto v$. Cho $\eta_V \colon V \to \omega'(V)$ là ánh xạ tuyến tính đưa $v$ đến $\omega'(c_v)(w_0)$ với $v \in V_+$ và đến $\omega'(c_v)(l)$ với $v \in V_-$. Ánh xạ này tự nhiên theo $V$. Nó là song ánh đối với $K$ và $L$, do đó đối với mọi $V$. Cho $v \in V_-$ và $w \in W_-$. Khi đó $c_v \otimes c_w = c_{v \otimes w} \circ \mu$, nên
$$ \varphi'(\eta(v) \otimes \eta(w)) = \omega'(c_v \otimes c_w) \varphi'(l \otimes l) = \omega'(c_{v \otimes w})(d \, w_0) = \eta(d \, v \otimes w) . $$
Nếu $v$ hoặc $w$ thuộc một phần cộng thì ta dùng $\lambda$ hoặc $\rho$ thay cho $\mu$, và @eq:mnct-lax-unit cho thừa số $1$. Vậy $\eta \colon \omega_d \Rightarrow \omega'$ là một đẳng cấu monoidal.
:::

::: solution exr:tnfg-quaternions
Thừa số $b(i, j; k, l) = (-1)^{jk}$ có tính nhân theo $(i, j)$ và theo $(k, l)$. Vậy cả hai vế của @eq:mnct-lax-assoc có thừa số $(-1)^{jk + jm + lm}$ đối với các vectơ có chỉ số $(i, j)$, $(k, l)$, $(m, n)$. Nếu một trong các vectơ có chỉ số $(0, 0)$ thì thừa số là $1$. Vậy $\omega'$ là monoidal mạnh. Nó là $K$-tuyến tính và khớp vì $\omega$ là như vậy.

Cho $x, y \in K^G$ là các đặc trưng có chỉ số $(1, 0)$ và $(0, 1)$. Bốn đặc trưng $1, x, y, xy$ là một cơ sở của $K^G$. Trong $\omega'(K^G)$, các tích là $x \cdot x = 1$, $y \cdot y = 1$, $x \cdot y = xy$ và $y \cdot x = -xy$. Các ma trận
$$ x \mapsto \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} , \qquad y \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} $$
thỏa mãn cùng các quy tắc ấy, và cùng với $1$ và $xy$, chúng là một cơ sở của $M_2(K)$. Vậy $\omega'(K^G) \cong M_2(K)$. Một đồng cấu $\chi$ từ đại số này đến $K$ sẽ đưa $xy = -yx$ đến $\chi(x) \chi(y) = -\chi(x) \chi(y)$. Vậy $\chi(x) \chi(y) = 0$, nhưng $\chi(x)^2 = \chi(y)^2 = 1$. Không có đồng cấu nào như thế, và $\omega' \not\cong \omega$ theo @prop:tnfg-points.
:::

::: solution exr:tnfg-cyclic-fibre
Cho $\zeta$ là căn của đơn vị ấy. Khi đó $n$ không chia hết cho đặc số, và mỗi biểu diễn $V$ là tổng của các phần $V_i$ mà trên đó phần tử sinh tác động bởi $\zeta^i$, với $i \in \{0, \dots, n - 1\}$. Cho $L$ là đường thẳng với $\zeta$. Công thức $1^{\otimes n} \mapsto 1$ cho một đẳng cấu $\mu \colon L^{\otimes n} \to K$. Dưới đây, $\varphi'$ cho nhiều nhân tử là một hợp thành của các ánh xạ $\varphi'$, và cách đặt dấu ngoặc không có vai trò gì theo @eq:mnct-lax-assoc.

*Từ $\omega'$ đến một lớp.* Cho $\omega'$ là một hàm tử thớ và $w_0 = \varphi'_0(1)$. Như trong @exr:tnfg-all-fibre, không gian $\omega'(L)$ là một đường thẳng. Với $l \neq 0$ thuộc đường thẳng này, ta có $\omega'(\mu) \varphi'(l \otimes \dots \otimes l) = d \, w_0$ với $d \in K^\times$. Một vectơ khác $cl$ cho $c^n d$. Vậy lớp của $d$ theo môđun $(K^\times)^n$ chỉ phụ thuộc vào $\omega'$. Một đẳng cấu monoidal $\omega' \cong \omega''$ đưa $l$ đến một vectơ của $\omega''(L)$ có cùng $d$. Vậy các hàm tử đẳng cấu có cùng một lớp.

*Mỗi lớp đều xuất hiện.* Với $d \in K^\times$, cho $\omega_d$ là hàm tử quên với $\varphi(v \otimes w) = v \otimes w$ khi $v \in V_i$, $w \in W_j$ và $i + j < n$, và với $\varphi(v \otimes w) = d \, v \otimes w$ khi $i + j \geq n$. Trong một tích của ba vectơ có chỉ số $i, j, k$, cả hai cách đặt dấu ngoặc cho $d^m$, trong đó $m$ là thương của phép chia có dư $i + j + k$ cho $n$. Vậy $\omega_d$ là một hàm tử thớ. Trong tích của $n$ nhân tử $l = 1 \in L$, chỉ bước cuối cùng có thừa số $d$. Vậy lớp của $\omega_d$ là lớp của $d$.

*Lớp quyết định hàm tử.* Giả sử $\omega'$ có lớp của $d$, và chọn $l$ có đúng $d$ này. Một vectơ $v \in V_i$ cho một ánh xạ $c_v \colon L^{\otimes i} \to V$ với $1 \mapsto v$. Đặt $\eta_V(v) = \omega'(c_v) \varphi'(l \otimes \dots \otimes l)$ với $i$ nhân tử, và $\omega'(c_v) w_0$ khi $i = 0$. Ánh xạ này tự nhiên theo $V$, và nó là một đẳng cấu đối với mỗi đường thẳng $L^{\otimes i}$, do đó đối với mọi $V$. Cho $v \in V_i$ và $w \in W_j$. Nếu $i + j < n$ thì $c_v \otimes c_w = c_{v \otimes w}$, và $\varphi'(\eta(v) \otimes \eta(w)) = \eta(v \otimes w)$. Nếu $i + j \geq n$ thì $c_v \otimes c_w = c_{v \otimes w} \circ (\mu \otimes 1)$, và ta được thừa số $d$. Vậy $\eta \colon \omega_d \Rightarrow \omega'$ là một đẳng cấu monoidal.

*Đại số.* Cho $y \in K^{\mathbb{Z}/n}$ là hàm $y(a) = \zeta^a$. Khi đó $1, y, \dots, y^{n - 1}$ là một cơ sở, và trong $\omega_d(K^{\mathbb{Z}/n})$, lũy thừa bậc $n$ của $y$ là $d$. Vậy đại số ấy là $K[y]/(y^n - d)$. Điều này phù hợp với Mục 3 của [@delignemilne1982], trong đó các hàm tử thớ ứng với các torsor.
:::

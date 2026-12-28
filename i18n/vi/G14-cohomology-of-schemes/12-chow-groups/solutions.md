---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/12-chow-groups/solutions.md
source_hash: "53ea3d29"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chgr-opening

1. Ta được $x^2 + x^4 = 1$, nên $x^4 + x^2 - 1 = 0$ và $x^2 = \frac{1}{2}(-1 \pm \sqrt{5})$. Một giá trị là dương và cho ta hai điểm thực. Giá trị kia là âm và cho ta hai điểm có tọa độ phức.
2. Dạng $G$ thu hẹp thành $s^2t^2 - s^4 = s^2(t - s)(t + s)$. Các điểm là $(0 : 0 : 1)$ hai lần, $(1 : 1 : 1)$ và $(1 : -1 : 1)$. Trong đặc số $2$, hai điểm cuối trùng nhau. Dạng $H$ thu hẹp thành $t^4$, nên ta được $(1 : 0 : 0)$ bốn lần. Hàm cần tìm là $G/H = (xz - x^2)/z^2$.
3. Đó là các tổng chỉ gồm một điểm hữu tỉ của $L$. Hai điểm trong số đó, là các không điểm của các dạng tuyến tính $g$ và $h$, sai khác nhau ước của $g/h$.
:::

::: answer chk:chgr-cycles

1. Chu trình là $2[x = 0] + [x = 1] + [y = 0]$.
2. Ta có $\ell(K[x, y]/(y, x^5)) = 5$ và $\ell(K[x, y]/(x, y^2)) = 2$. Vậy $\operatorname{ord}_o(y/x^2) = 5 - 4 = 1$. Với $t = y/x^2$, ta có $x = t^2$ và $y = t^5$. Phép chuẩn hóa là đường thẳng với tọa độ $t$, có một điểm hữu tỉ nằm trên $o$, và các cấp của $y$, $x$ và $y/x^2$ tại đó là $5$, $2$ và $1$.
3. Ta có $\ell(\mathbb{R}[x, y]/(x, y^2)) = 2$. Trong trường hàm, $i = y/x$ thỏa mãn $i^2 = -1$. Phép chuẩn hóa là $\operatorname{Spec}\mathbb{C}[x]$. Có một điểm nằm trên $o$, với trường thặng dư $\mathbb{C}$ có bậc $2$, và $x$ có cấp $1$ ở đó. Vậy @eq:chgr-normal-order cho ta $2 \cdot 1 = 2$.
:::

::: answer chk:chgr-functoriality

1. Ta có $f^\ast[a^2] = [a] + [-a]$. Nghịch ảnh của $0$ là $s^2 = 0$, nên $f^\ast[0] = 2[0]$ và $f_\ast f^\ast[0] = 2[0]$, hai lần điểm đó, vì $2$ là bậc của $f$.
2. Đường chéo được biến đẳng cấu lên $\mathbb{P}^1$, nên ảnh của nó là $[\mathbb{P}^1]$. Một thớ của $p$ được biến thành một điểm và cho ta $0$. Một thớ của phép chiếu kia cho ta $[\mathbb{P}^1]$.
3. Ta có $W(0) = \{0\}$ và $W(\infty) = \emptyset$, nên $[0] \sim 0$ trong $\mathbb{A}^1$. Trong $\mathbb{P}^1$, đồ thị còn chứa điểm $(\infty, \infty)$, và ta được $[0] \sim [\infty]$.
:::

::: answer chk:chgr-first-groups

1. Lược đồ thứ nhất là $\mathbb{A}^2$, và cả hai nhóm đều là $0$. Với hai đường thẳng, $A_1$ là $A_1(\mathbb{P}^2) = \mathbb{Z}$ modulo lớp $1$ của một đường thẳng, nên nó là $0$. Một điểm hữu tỉ trên một đường thẳng sinh ra $A_0(\mathbb{P}^2)$, nên $A_0 = 0$.
2. Các bậc là $3$ và $2$, nên các lớp là $3[L_1]$ và $2[L_1]$.
3. Có. Nhóm $A_0(\mathbb{A}^1) = 0$ được biến lên toàn bộ $A_0(\mathbb{A}^1 \setminus \{0\})$.
:::

::: answer chk:chgr-first-chern

1. Một dạng bậc ba không đồng nhất bằng $0$ trên $C$ có $3$ không điểm trên một đường thẳng và $6$ không điểm trên một đường conic, tính cả bội. Vì $C \cong \mathbb{P}^1$, lớp cần tìm là $3$ hoặc $6$ lần lớp của một điểm hữu tỉ.
2. Ta có $c_1(\mathcal{L}) \cap [X] = [F_1] + [F_2]$, chẳng hạn nhờ lát cắt bằng $0$ trên $F_1 \cup F_2$. Bó $\mathcal{L}$ thu hẹp thành $\mathcal{O}(1)$ trên mỗi $F_i \cong \mathbb{P}^1$. Vậy kết quả là $2$ lần lớp của một điểm hữu tỉ.
3. Lược đồ $D \cap D' = D$ đã là một ước Cartier. Vậy $W' = W$, $E = D$ và $C = C' = 0$. Khẳng định $D \cdot [D] = D \cdot [D]$ là tầm thường.
:::

## Bài tập

::: solution exr:chgr-monomial
Tại điểm tổng quát của $x = 0$, hàm $y$ là một phần tử khả nghịch, và tại điểm tổng quát của $y = 0$, hàm $x$ là một phần tử khả nghịch. Với $x^2y^3$, các độ dài là $2$ và $3$, nên chu trình là $2[x = 0] + 3[y = 0]$. Với iđêan $(x^2y^3, x^3y^2) = x^2y^2(x, y)$, ta được các iđêan $(x^2)$ và $(y^2)$. Vậy chu trình là $2[x = 0] + 2[y = 0]$. Chu trình không thấy điểm nhúng tại gốc tọa độ.
:::

::: solution exr:chgr-quadratic-quotient
Theo @eq:chgr-forms, ước là $[x = y] + [x = -y] - 2[z = 0]$. Trong đặc số $2$, ta có $x^2 - y^2 = (x - y)^2$, và ước là $2[x = y] - 2[z = 0]$. Phần dương có bậc $2$, cũng như phần âm.
:::

::: solution exr:chgr-punctured
Đặt $U = \mathbb{A}^n \setminus \{0\}$. Theo @prop:chgr-excision, $A_k(\mathbb{A}^n) \to A_k(U)$ là toàn ánh. Vậy $A_k(U) = 0$ với $k \neq n$ theo @ex:chgr-affine-space. Đa tạp $U$ có số chiều $n$, nên $A_n(U) = \mathbb{Z}$.
:::

::: solution exr:chgr-plane-complement
Trong dãy khớp $A_1(C) \to A_1(\mathbb{P}^2) \to A_1(\mathbb{P}^2 \setminus C) \to 0$, nhóm thứ nhất là $\mathbb{Z}[C]$, vì $\dim C = 1$. Theo @thm:chgr-projective-space, nhóm ở giữa là $\mathbb{Z}$, và trong đó $[C]$ là $d$. Vậy thương là $\mathbb{Z}/d$. Với một hợp của các đường cong $C_i$, nhóm thứ nhất là tự do trên các $[C_i]$. Ảnh được sinh bởi $d_1, \dots, d_m$, và thương là $\mathbb{Z}/\gcd(d_1, \dots, d_m)$.
:::

::: solution exr:chgr-genus-one
Ta lấy $O = Q$ trong @prop:rrcv-genus-one. Nếu $[P] \sim [Q]$ thì $P - Q$ là ước của một hàm trên $E$, nên $\mathcal{O}_E(P - Q) \cong \mathcal{O}_E$. Ánh xạ $P \mapsto \mathcal{O}_E(P - Q)$ là đơn ánh, và nó biến $Q$ thành $\mathcal{O}_E$. Vậy $P = Q$, mâu thuẫn.

Đối với phần thứ hai, ta dùng nhóm $E(K)$ với phần tử không $O$, và đặt $R = P + Q$ trong nhóm này. Song ánh của @prop:rrcv-genus-one là một đẳng cấu nhóm theo định nghĩa của tổng. Vậy $\mathcal{O}_E(P - O) \otimes \mathcal{O}_E(Q - O) \cong \mathcal{O}_E(R - O)$. Do đó $P + Q - R - O$ là ước của một hàm (@thm:lbd-factorial), và $[P] + [Q] \sim [R] + [O]$.
:::

::: solution exr:chgr-not-proper
Trên $\mathbb{A}^1$ với tọa độ $t$, ta có $[0] = \operatorname{div}(t) \sim 0$. Nhưng $f_\ast[0] = [\operatorname{Spec}K]$ khác $0$ trong $A_0(\operatorname{Spec}K) = \mathbb{Z}$. Trong $\mathbb{P}^1$, điểm $0$ có bậc $1$, và theo @eq:chgr-degree, một lớp bậc $1$ khác $0$. Vậy phép nhúng biến $[0] \sim 0$ thành một lớp khác $0$. Trong $\mathbb{P}^1$, ước của $t$ là $[0] - [\infty]$, và điểm $\infty$ bị thiếu trong $\mathbb{A}^1$.
:::

::: solution exr:chgr-blow-up
Vì $X$ là một đa tạp có số chiều $2$, ta có $A_2(X) = \mathbb{Z}$. Phần bù của $E$ là $\mathbb{P}^2 \setminus \{p\}$. Theo phép cắt bỏ cho $\{p\} \subset \mathbb{P}^2$, ta có $A_1(\mathbb{P}^2 \setminus \{p\}) = A_1(\mathbb{P}^2) = \mathbb{Z}$, sinh bởi một đường thẳng không đi qua $p$, và $A_0(\mathbb{P}^2 \setminus \{p\}) = 0$, vì $[p]$ sinh ra $A_0(\mathbb{P}^2)$.

Bây giờ phép cắt bỏ cho $E \subset X$ với $E \cong \mathbb{P}^1$ nói rằng: $A_1(X)$ được sinh bởi $[E]$ và $[H]$, còn $A_0(X)$ được sinh bởi một điểm hữu tỉ của $E$. Bậc cho ta $A_0(X) = \mathbb{Z}$.

Phép chiếu từ $p$ thác triển được thành một cấu xạ $q : X \to \mathbb{P}^1$, vì $X$ là một lược đồ con đóng của $\mathbb{P}^2 \times \mathbb{P}^1$. Nó biến $E$ đẳng cấu lên $\mathbb{P}^1$, và nó cũng biến đường thẳng $H$ đẳng cấu lên $\mathbb{P}^1$. Vậy $q_\ast[E] = q_\ast[H] = [\mathbb{P}^1]$, $b_\ast[E] = 0$ và $b_\ast[H] = [L_1]$. Nếu $m[E] + n[H] = 0$ thì $b_\ast$ cho ta $n = 0$ và $q_\ast$ cho ta $m = 0$. Vậy hai lớp này là một cơ sở.

Gọi $\widetilde{L}$ là biến đổi ngặt của một đường thẳng đi qua $p$. Khi đó $b_\ast[\widetilde{L}] = [L_1]$ và $q_\ast[\widetilde{L}] = 0$, vì $\widetilde{L}$ là một thớ của $q$. Với $[\widetilde{L}] = m[E] + n[H]$, ta được $n = 1$ và $m + n = 0$. Vậy $[\widetilde{L}] = [H] - [E]$.
:::

::: solution exr:chgr-nodal
Cho $\nu : \mathbb{P}^1 \to C$ là phép chuẩn hóa, với tọa độ $t = y/x$, và $o$ là điểm nút. Ngoài $o$, ánh xạ $\nu$ là một đẳng cấu. Theo @thm:chgr-push-forward, ta có $\operatorname{div}_C(r) = \nu_\ast\operatorname{div}_{\mathbb{P}^1}(r)$ với mỗi $r$ trong trường hàm chung.

1. Nằm trên $o$ là các điểm hữu tỉ $t = 1$ và $t = -1$ (@ex:chgr-node-cusp), và $\nu_\ast[1] = [o]$. Vậy $\nu_\ast : Z_0(\mathbb{P}^1) \to Z_0(C)$ là toàn ánh, và $\mathbb{Z} = A_0(\mathbb{P}^1) \to A_0(C)$ là toàn ánh. Bậc của một điểm không thay đổi qua $\nu_\ast$, và $\deg : A_0(C) \to \mathbb{Z}$ được xác định. Vậy $A_0(C) = \mathbb{Z}$.

2. Bây giờ $x = t^2 - 2$, và nằm trên $o$ là một điểm $P$ có trường thặng dư $\mathbb{Q}(\sqrt{2})$. Vậy $\nu_\ast[P] = 2[o]$. Ta xét đồng cấu $\theta : Z_0(C') \to \mathbb{Z} \oplus \mathbb{Z}/2$ biến $\alpha$ thành bậc của nó và hệ số của $[o]$ modulo $2$. Nó bằng $0$ trên các ước $\nu_\ast\operatorname{div}(r)$. Nó là toàn ánh, vì $\theta([\nu(\infty)]) = (1, 0)$ và $\theta([o]) = (1, 1)$. Cho $\theta(\alpha) = 0$. Hệ số của $[o]$ trong $\alpha$ là chẵn, nên $\alpha = \nu_\ast\beta$ với một $0$-chu trình $\beta$ bậc $0$ trên $\mathbb{P}^1$. Khi đó $\beta = \operatorname{div}(r)$, và $\alpha = \operatorname{div}_{C'}(r) \sim 0$. Vậy $\theta$ cho ta một đẳng cấu $A_0(C') \cong \mathbb{Z} \oplus \mathbb{Z}/2$.
:::

::: solution exr:chgr-normal-order
Đặt $t = y/x^m$. Khi đó $t^2 = 1 + x$, nên $x = t^2 - 1$ và $y = tx^m$. Vành $K[t]$ chuẩn tắc và hữu hạn trên vành của đường cong, nên nó là phép chuẩn hóa. Tại các điểm nằm trên $o$, ta có $x = 0$, tức là $t = 1$ hoặc $t = -1$. Đây là hai điểm hữu tỉ, vì $\operatorname{char}K \neq 2$. Các cấp của $x$ tại hai điểm là $1$ và $1$, và $t$ là một phần tử khả nghịch tại cả hai điểm. Theo @eq:chgr-normal-order, ta cộng các cấp tại hai điểm.

1. Với $m = 2$, ta có $\operatorname{ord}_o(x) = 2$ và $\operatorname{ord}_o(y) = 4$. Ta có $y - x^2 = x^2(t - 1)$ với các cấp $3$ và $2$, nên $\operatorname{ord}_o(y - x^2) = 5$. Tương tự, $\operatorname{ord}_o(y + x^2) = 5$. Điều này phù hợp với việc $(y - x^2)(y + x^2) = x^5$ có cấp $10$. Tính bằng độ dài, $\ell(K[x, y]/(x, y^2)) = 2$, và $K[x, y]/(y, x^4(1 + x))$ có độ dài $4$ tại $o$.

2. Hàm $t - 1 = (y - x^2)/x^2$ có cấp $5 - 4 = 1$. Một hàm chính quy tại $o$ có một giá trị tại $o$, nên nó có cùng một giá trị tại cả hai điểm. Nhưng $t - 1$ có các giá trị $0$ và $-2$. Vậy nó không chính quy tại $o$. Hàm $(t - 1)/(t + 1)$ có các cấp $1$ và $-1$ tại hai điểm, và tổng là $0$. Nó có một cực điểm tại $t = -1$, và nghịch đảo của nó có một cực điểm tại $t = 1$.

3. Chương trình cho ta các cấp $2, 4, 6, 8, 10$ với $y$ và $3, 5, 7, 9, 11$ với $y - x^m$. Quy tắc là $\operatorname{ord}_o(y) = 2m$ và $\operatorname{ord}_o(y - x^m) = 2m + 1$. Thật vậy, $y = tx^m$ có cấp $m$ tại mỗi điểm trong hai điểm, và $y - x^m = x^m(t - 1)$ có các cấp $m + 1$ và $m$.
:::

::: solution exr:chgr-affine-genus-one
Theo @prop:rrcv-genus-one, $E$ là một đường bậc ba phẳng, và $O$ là điểm duy nhất của nó trên đường thẳng $z = 0$. Vậy $U$ đóng trong $\mathbb{A}^2$, do đó là afin. Theo @ex:chgr-curves, $A_0(E) = \mathbb{Z}[O] \oplus E(\mathbb{C})$, trong đó một điểm $P$ của hạng tử thứ hai biểu thị lớp $[P] - [O]$. Phép cắt bỏ đối với $\{O\} \subset E$ cho ta $A_0(U) = A_0(E)/\mathbb{Z}[O] \cong E(\mathbb{C})$. Nhóm này khác $0$, vì $E$ có nhiều hơn một điểm.

Với $\mathbb{A}^1$, nhóm $A_0$ là $0$. Vậy một đường cong afin không nhất thiết có tính chất như đường thẳng afin. @prop:chgr-affine-bundle là một mệnh đề về các phân thớ có thớ là $\mathbb{A}^n$, chứ không phải về các lược đồ afin.
:::

::: solution exr:chgr-tame

1. Với một tích $aa'$, số mũ $v(aa')v(b)$ là $v(a)v(b) + v(a')v(b)$, và hai nhân tử kia cũng nhân tính. Điều tương tự đúng với $b$. Với $b = -a$ và $v = v(a)$, ta được $(-1)^{v^2}a^v(-a)^{-v} = (-1)^{v^2 - v} = 1$.

2. Cả $\operatorname{ord}_{A/\mathfrak{p}}$ và $\partial_{\mathfrak{p}}$ đều nhân tính. Vành $A$ là miền phân tích duy nhất, nên $L^\times$ được sinh bởi các phần tử khả nghịch và các phần tử nguyên tố của $A$, và mỗi $\mathfrak{p}$ có độ cao $1$ được sinh bởi một phần tử nguyên tố. Chỉ cần xét bốn trường hợp.

    *Hai phần tử khả nghịch.* Mọi định giá đều bằng $0$ và mọi ký hiệu đều bằng $1$.

    *Một phần tử khả nghịch $u$ và một phần tử nguyên tố $\pi$.* Chỉ $\mathfrak{p} = (\pi)$ là quan trọng, và $\partial_{\mathfrak{p}}(u, \pi) = u$ là một phần tử khả nghịch trong $A/\mathfrak{p}$. Cấp của nó là $0$. Với $(\pi, u)$, ta được $u^{-1}$.

    *Hai lần cùng một phần tử nguyên tố, sai khác một phần tử khả nghịch.* Theo trường hợp thứ hai, ta lấy hai phần tử bằng nhau. Theo phần 1, $\partial_{\mathfrak{p}}(\pi, \pi) = \partial_{\mathfrak{p}}(\pi, -\pi)\,\partial_{\mathfrak{p}}(\pi, -1)$. Nhân tử thứ nhất là $1$, và nhân tử thứ hai có cấp $0$ theo trường hợp thứ hai.

    *Hai phần tử nguyên tố $\pi$ và $\rho$ với $(\pi) \neq (\rho)$.* Tại $(\pi)$, ký hiệu $\partial(\pi, \rho)$ là $\rho^{-1}$, và tại $(\rho)$, nó là $\pi$. Tại mọi iđêan nguyên tố khác, nó là $1$. Vậy tổng là $-\ell(A/(\pi, \rho)) + \ell(A/(\rho, \pi)) = 0$.

3. Đặt $\mathcal{L} = \mathcal{O}_W(D)$. Với $T \subset W$ có đối chiều $1$, đặt $m_T = \operatorname{ord}_T(r)$. Mọi $\mathcal{O}_{W,T}$ đều là các vành định giá rời rạc, vì chúng là các địa phương hóa của các miền phân tích duy nhất hoặc là các miền phân tích duy nhất có số chiều $1$. Trên một tập mở cắt $T$, cho $f$ là một phương trình của $D$. Khi đó $e = f^{-1}$ là một phần tử sinh của $\mathcal{L}$. Ta đặt $\sigma_T = \partial_T(r, f)\,e^{-m_T}$, một lát cắt hữu tỉ của $\mathcal{L}^{-m_T}|_T$. Với một phương trình khác $uf$, trong đó $u$ là một phần tử khả nghịch, ký hiệu được nhân thêm $\partial_T(r, u) = u^{-m_T}$, và $e^{-m_T}$ được nhân thêm $u^{m_T}$. Vậy $\sigma_T$ không phụ thuộc vào $f$.

    Cho $V \subset W$ có số chiều $k - 1$, và chọn $f$ ở gần điểm tổng quát của $V$. Khi đó hệ số của $[V]$ trong $\sum_T\operatorname{div}(\sigma_T)$ là tổng của phần 2 với $A = \mathcal{O}_{W,V}$, $a = r$ và $b = f$. Nó bằng $0$. Vậy $\sum_T\operatorname{div}(\sigma_T) = 0$ như một chu trình. Tổng này hữu hạn, vì $\sigma_T = 1$ nếu $m_T = 0$ và $\operatorname{ord}_T(D) = 0$. Lớp của $\operatorname{div}(\sigma_T)$ là $c_1(\mathcal{L}^{-m_T}) \cap [T] = -m_T\,c_1(\mathcal{L}) \cap [T]$. Tổng theo $T$ cho ta $-c_1(\mathcal{L}) \cap \operatorname{div}_W(r) = 0$.
:::

::: solution exr:chgr-lean
Viết $a = p^mc$ và $b = p^nd$. Giả thiết nói rằng $p$ không chia hết $c$ và cũng không chia hết $d$. Nếu $p^{m+n+1}$ chia hết $ab$, ta giản ước $p^{m+n}$ và thấy rằng $p$ chia hết $cd$. Điều này không thể xảy ra với một phần tử nguyên tố.

```lean
import Mathlib.Algebra.Prime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

theorem order_mul {R : Type*} [CommRing R] [IsDomain R] {p a b : R} (hp : Prime p) {m n : ℕ}
    (ha : p ^ m ∣ a ∧ ¬ p ^ (m + 1) ∣ a) (hb : p ^ n ∣ b ∧ ¬ p ^ (n + 1) ∣ b) :
    p ^ (m + n) ∣ a * b ∧ ¬ p ^ (m + n + 1) ∣ a * b := by
  obtain ⟨⟨c, rfl⟩, ha⟩ := ha
  obtain ⟨⟨d, rfl⟩, hb⟩ := hb
  have hc : ¬ p ∣ c := fun ⟨e, he⟩ => ha ⟨e, by rw [he]; ring⟩
  have hd : ¬ p ∣ d := fun ⟨e, he⟩ => hb ⟨e, by rw [he]; ring⟩
  refine ⟨⟨c * d, by ring⟩, ?_⟩
  rintro ⟨e, he⟩
  have h : p ^ (m + n) * (c * d) = p ^ (m + n) * (p * e) := by linear_combination he
  have h2 : c * d = p * e := mul_left_cancel₀ (pow_ne_zero _ hp.ne_zero) h
  exact (hp.dvd_or_dvd ⟨e, h2⟩).elim hc hd
```
:::

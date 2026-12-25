---
title: "Lời giải"
source: content/T5-local-fields/09-witt-vectors/solutions.md
source_hash: "1c57c9b3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lwit-opening
1. Tổng là $\frac15(6^5 - 2 \cdot 3^5) = 6 \cdot 243$, nên $c = -1458 = 2$. Trong hình, giá trị tại $(3, 3)$ là $2$.
2. Khi $p$ lẻ, các hạng tử ứng với $i$ và $p - i$ khử nhau, vì $\beta = -\alpha$. Khi $p = 2$, ta có $-a = a$ và $c = a$: thật vậy, $[a] + [a] = 2[a]$.
3. Ta có $7 = 1 - 3 + 9$ và $10 = 1 + 9$, và $17 = -1 - 9 + 27$.
:::

::: answer chk:lwit-polynomials
1. Ta có $w_3 = X_0^8 + 2X_1^4 + 4X_2^2 + 8X_3$.
2. Theo định lý nhỏ Fermat, $x \equiv x^p$ modulo $p$. Ta được $x_0 = 3$, rồi $9 + 2x_1 = 3$ và $x_1 = -3$, rồi $81 + 18 + 4x_2 = 3$ và $x_2 = -24$.
3. Dãy thứ nhất thì không, vì $9 - 3 = 6$ không chia hết cho $4$. Dãy thứ hai thì có, theo @lem:lwit-congruence. Nó ứng với $x = (3, 0, 0, \ldots)$.
:::

::: answer chk:lwit-ring
1. Trên $\mathbb{F}_4$, tổng là $(0, 1)$ và tích là $(1, 0)$. Trên $\mathbb{Z}$, tổng là $(2, 1)$ và tích là $(1, 4)$.
2. Ta có $w_n(1) = 1^{p^n} + 0$. Vectơ cần tìm là $(0, 1, 0, 0, \ldots)$.
3. Vành này có đúng một phần tử, nên đó là vành không.
:::

::: answer chk:lwit-frobenius
1. Ta có $V(1) = (0, 1, 0, \ldots) = p$, và $V(1)^2 = pV(1) = (0, 0, 1, 0, \ldots) = p^2$.
2. Ta có $3 = (0, 1, 0, \ldots)$ và $9 = (0, 0, 1, 0, \ldots)$ trong $W(\mathbb{F}_3)$. Trong $W(\mathbb{Z})$, ta cần $27 + 3x_1 = 3$, nên $3 = (3, -8, \ldots)$.
3. Vectơ $Vx$ chứa mọi thành phần của $x$. Ánh xạ $F$ là đơn ánh khi và chỉ khi trong $A$ đẳng thức $a^p = 0$ kéo theo $a = 0$, tức là $A$ không có phần tử lũy linh khác không.
:::

::: answer chk:lwit-perfect
1. Đó là $\mathbb{F}_9$ và $\mathbb{F}_p \times \mathbb{F}_p$. Trong $\mathbb{F}_p[t]$, phần tử $t$ không có căn bậc $p$, và trong vành cuối cùng, $t^p = 0$.
2. Đó là $\mathbb{Z}_p \times \mathbb{Z}_p$, $p$-vành ngặt với vành thặng dư này.
3. Có hai, ứng với hai đồng cấu $\mathbb{F}_4 \to \mathbb{F}_{16}$.
:::

::: answer chk:lwit-mixed
1. Ta có $k = \mathbb{F}_4$, $e_K = 2$, $K_0 = \mathbb{Q}_2(\sqrt5)$, và $x^2 - 2$ với $\Pi = \sqrt2$.
2. Một đồng cấu như vậy sẽ biến $p \cdot 1 = 0$ thành $p \neq 0$.
3. Có đúng một. Ở đây $\mathcal{O}_K = W(k)$, và $W(h)$ là đồng cấu nâng duy nhất. Nó là song ánh với nghịch đảo $W(h^{-1})$.
:::

::: answer chk:lwit-computing
1. Tổng trọng số là $p^n$. Chứng minh của @prop:lwit-weight vẫn đúng với trọng số chỉ tính theo các $X_i$, không tính các $Y_i$.
2. Ta có $[2] = 8$ trong $\mathbb{Z}/9$, nên $s = 16 = 7$. Khi đó $a_0 = 1$, $s = (7 - 1)/3 = 2$ và $a_1 = 2$. Kết quả là $(1, 2^3) = (1, 2)$.
3. Kết quả là tổng trong $W_n(\mathbb{F}_q)$, và định nghĩa của tổng này không dùng $g$.
:::

::: answer chk:lwit-artin-schreier
1. Ta có $\wp(\mathbb{F}_p) = 0$, nên điều kiện là $a_0 \neq 0$. Trường này có $p^{p^n}$ phần tử.
2. Ta có $y_0 = 0$ và $y_1^2 + y_1 = t^{-1}$, nên $K(y) = K(y_1)$. Bậc là $2$.
3. Chỉ có $K(y_0)$, vì một nhóm cyclic cấp $4$ có đúng một nhóm con cấp $2$.
:::

::: answer chk:lwit-view
1. Giá trị này là $\lim 2^{p^j} = [2]$. Đó là một căn của đơn vị khi $p$ lẻ và là $0$ khi $p = 2$. Vậy nó khác $2$, và ánh xạ này không cộng tính.
2. Đó là dãy $(p^{1/p}, p^{1/p^2}, \ldots)$ với cùng các căn đã chọn.
3. Không. Vectơ $[p^\flat] - p$ có thành phần thứ nhất là $p^\flat \neq 0$.
:::

## Bài tập

::: solution exr:lwit-add-three
Ta có $S_0 = 2$ và $S_1 = 0 + 0 - 1 - 1 = 1$, nên tổng là $(2, 1)$. Đó là $1 + 1 = 2$ trong $\mathbb{Z}/9$. Kiểm tra: $(2, 1) = [2] + 3[1]$, và $[2] = 2^3 = 8$ cho $8 + 3 = 11 = 2$.
:::

::: solution exr:lwit-ghost-teichmuller
Ta có $w_n([a]) = a^{p^n}$. Các thành phần ma của $[a] + [-a]$ là $a^{p^n} + (-a)^{p^n}$. Giá trị này là $0$ khi $p$ lẻ. Khi $p = 2$, nó là $0$ với $n = 0$ và là $2a^{2^n}$ với $n \geq 1$. Với $a = 1$ và $p = 2$, ta cần $x_0 = 0$ và $x_0^2 + 2x_1 = 2$, nên hai thành phần đầu tiên là $(0, 1)$.
:::

::: solution exr:lwit-z-four
Quy tắc là $(a, b) + (a', b') = (a + a', b + b' + aa')$.

| $+$ | $(0,0)$ | $(1,0)$ | $(0,1)$ | $(1,1)$ |
| --- | --- | --- | --- | --- |
| $(0,0)$ | $(0,0)$ | $(1,0)$ | $(0,1)$ | $(1,1)$ |
| $(1,0)$ | $(1,0)$ | $(0,1)$ | $(1,1)$ | $(0,0)$ |
| $(0,1)$ | $(0,1)$ | $(1,1)$ | $(0,0)$ | $(1,0)$ |
| $(1,1)$ | $(1,1)$ | $(0,0)$ | $(1,0)$ | $(0,1)$ |

Các bội của $1 = (1, 0)$ là $(1, 0), (0, 1), (1, 1), (0, 0)$. Do đó $(a, b) \mapsto a + 2b$ với $a, b \in \{0, 1\}$ là một đẳng cấu đến $\mathbb{Z}/4$.
:::

::: solution exr:lwit-two
Ta có $2 = (0, 1, 0, \ldots)$. Ánh xạ $F$ là ánh xạ đồng nhất, nên $F(2) = 2$. Ta có $V(2) = (0, 0, 1, 0, \ldots) = 4$. Theo @eq:lwit-expansion, $1 + V(2) = [1] + V^2[1] = (1, 0, 1, 0, \ldots) = 5$.
:::

::: solution exr:lwit-product-one
Từ $X_0^pY_0^p + pP_1 = (X_0^p + pX_1)(Y_0^p + pY_1)$, ta được $P_1 = X_0^pY_1 + X_1Y_0^p + pX_1Y_1$. Khi $pA = 0$, ta cần $(a, b)(a', b') = (aa', a^pb' + a'^pb) = (1, 0)$. Do đó $a' = a^{-1}$ và $b' = -a^{-2p}b$.
:::

::: solution exr:lwit-s-two
Ta cần $4S_2 = X_0^4 + Y_0^4 + 2X_1^2 + 2Y_1^2 + 4X_2 + 4Y_2 - S_0^4 - 2S_1^2$. Ở đây
$$ X_0^4 + Y_0^4 - (X_0 + Y_0)^4 = - 4X_0^3Y_0 - 6X_0^2Y_0^2 - 4X_0Y_0^3 , $$
$$ 2X_1^2 + 2Y_1^2 - 2S_1^2 = - 4X_1Y_1 + 4X_0X_1Y_0 + 4X_0Y_0Y_1 - 2X_0^2Y_0^2 . $$
Cộng lại và chia cho $4$, ta được
$$ S_2 = X_2 + Y_2 - X_1Y_1 + X_0X_1Y_0 + X_0Y_0Y_1 - X_0^3Y_0 - 2X_0^2Y_0^2 - X_0Y_0^3 . $$
Khi $X_1 = X_2 = Y_1 = Y_2 = 0$, đây là @eq:lwit-s-two-short. Với $(1, 1, 1) + (1, 0, 0)$, ta được $S_0 = 0$, $S_1 = 1 + 0 - 1 = 0$ và $S_2 = 1 + 1 - 1 - 2 - 1 = -2 = 0$. Đây là đẳng thức $7 + 1 = 0$ trong $\mathbb{Z}/8$.
:::

::: solution exr:lwit-p-invertible
Cho trước các $u_n$, ta giải lần lượt các phương trình $u_n = w_n(x_0, \dots, x_n)$ theo $x_n$ bằng cách chia cho $p^n$. Do đó $w$ là song ánh, và nó là một đồng cấu. Ánh xạ $F$ ứng với $(u_0, u_1, \ldots) \mapsto (u_1, u_2, \ldots)$, và $V$ ứng với $(u_0, u_1, \ldots) \mapsto (0, pu_0, pu_1, \ldots)$. Vành $W(\mathbb{Q}) \cong \mathbb{Q}^{\mathbb{N}}$ không phải là miền nguyên, vì $(1, 0, 0, \ldots)$ và $(0, 1, 0, \ldots)$ trong $\mathbb{Q}^{\mathbb{N}}$ có tích bằng $0$.
:::

::: solution exr:lwit-torsion
Ta có $2[x] = (0, x^2, 0, \ldots) = 0$. Nói chung, $py = 0$ có nghĩa là $y_i^p = 0$ với mọi $i$. Nếu $A$ không có phần tử lũy linh khác không thì $y = 0$. Ngược lại, có $a \neq 0$ với $a^{p^r} = 0$, và ta lấy $r \geq 1$ nhỏ nhất. Với $b = a^{p^{r - 1}}$, ta có $b \neq 0$ và $b^p = 0$, nên $p[b] = 0$.
:::

::: solution exr:lwit-units
1. Do $V^i(x)z = V^i(x\,F^i(z))$ và $FV = VF$, tích $V^i(x)V^j(y)$ là $V^i(x\,V^jF^i(y))$, và $x\,V^jF^i(y) \in V^jW(A)$ vì đây là một iđêan.
2. Nếu $xy = 1$ thì $x_0y_0 = 1$. Ngược lại, cho $x_0$ khả nghịch. Thành phần thứ nhất của $x[x_0^{-1}]$ là $1$, nên vectơ này là $1 - z$ với $z \in VW(A)$. Theo phần 1, $z^j \in V^jW(A)$. Trong các tổng $1 + z + \dots + z^{j}$, các thành phần với chỉ số không vượt quá $j$ không thay đổi nữa, nên các tổng này xác định một vectơ $u$. Khi đó $(1 - z)u - 1$ nằm trong mọi $V^jW(A)$, nên nó bằng $0$.
3. Ta cần $x_0 \neq 0$, và các thành phần khác là tùy ý: có $(q - 1)q^{n - 1}$ phần tử khả nghịch.
:::

::: solution exr:lwit-v-additive
Theo @eq:lwit-ghost-v, các thành phần ma của $V(x + y)$ và của $V(x) + V(y)$ đều là $0$ và $p\,w_{n - 1}(x) + p\,w_{n - 1}(y)$. Lấy $x = (X_0, X_1, \ldots)$ và $y = (Y_0, Y_1, \ldots)$ trên $\mathbb{Z}[X_0, \ldots, Y_0, \ldots]$. Ở đó ánh xạ ma là đơn ánh. Do đó $V(x) + V(y) = V(x + y)$, và so sánh các thành phần với chỉ số $n$, ta được khẳng định cần chứng minh. Với tích, ta có $V(x)V(y) = pV(xy)$, và đó không phải là $V(xy)$. Vậy không có quy tắc như thế. Ngay với $n = 1$, ta có $P_1(0, X_0; 0, Y_0) = pX_0Y_0$, còn $P_0 = X_0Y_0$.
:::

::: solution exr:lwit-f-minus-one
Cho $a \in W(\bar{\mathbb{F}}_p)$. Như trong phần 1 của @thm:lwit-artin-schreier, phương trình $F(y) = y + a$ có các thành phần $y_i^p - y_i = a_i + Q_i$, trong đó $Q_i$ chỉ phụ thuộc vào các thành phần có chỉ số nhỏ hơn. Ta giải lần lượt các phương trình này trong trường đóng đại số $\bar{\mathbb{F}}_p$. Hạt nhân gồm các $y$ có $y_i^p = y_i$ với mọi $i$, và đó là $W(\mathbb{F}_p) = \mathbb{Z}_p$. Trên $W(\mathbb{F}_p)$, ánh xạ này bằng $0$.
:::

::: solution exr:lwit-domain
Cho $x, y \neq 0$. Ta viết $x = V^m(x')$ và $y = V^n(y')$ với $x'_0 \neq 0$ và $y'_0 \neq 0$. Do $V(u)z = V(uF(z))$ và $FV = VF$, ta có
$$ V^m(x')V^n(y') = V^m\big(x'\,V^nF^m(y')\big) = V^{m + n}\big(F^n(x')F^m(y')\big) . $$
Thành phần thứ nhất của $F^n(x')F^m(y')$ là $x_0'^{p^n}y_0'^{p^m} \neq 0$, và $V$ là đơn ánh. Do đó $xy \neq 0$. Với $x = 1$, ta có $p = V(1) \neq 0$. Từ đó suy ra đặc số là $0$: đặc số của một miền nguyên là $0$ hoặc một số nguyên tố $r$. Khi $r \neq p$, phần tử $r = r \cdot 1$ có thành phần thứ nhất $r \neq 0$ trong $A$.
:::

::: solution exr:lwit-section
1. Ta có $\varphi(x) \equiv x^p$ modulo $p$, và $p$ không phải là ước của không trong $\mathcal{O}$. Dãy $u_n = \varphi^n(x)$ thỏa mãn $u_n = \varphi(u_{n - 1})$. Do đó @lem:lwit-dwork cho đúng một vectơ $s(x)$. Ánh xạ ma là đơn ánh và $x \mapsto (\varphi^n(x))_n$ là một đồng cấu vành, nên $s$ là một đồng cấu vành. Vì $w_0(s(x)) = x$, nó là đơn ánh.
2. Ánh xạ hợp thành biến $x$ thành một vectơ có thành phần thứ nhất là $x$ modulo $p$. Ta hợp thành nó với đẳng cấu $W(k) \to \mathcal{O}$. Theo @thm:lwit-universal, đồng cấu duy nhất $W(k) \to \mathcal{O}$ nâng ánh xạ đồng nhất của $k$ là đẳng cấu này, nên tự đồng cấu duy nhất của $\mathcal{O} \cong W(k)$ nâng ánh xạ đồng nhất của $k$ là ánh xạ đồng nhất.
3. Ta có $x_0 = p$ và $p^p + px_1 = \varphi(p) = p$. Do đó $s(p) = (p, 1 - p^{p - 1}, \ldots)$.
:::

::: solution exr:lwit-not-noetherian
1. Ta có $V(x)V(y) = pV(xy) = V(pxy)$, và $V$ là cộng tính. Do đó các tổng của những tích như vậy là các phần tử của $V(pW(k))$.
2. Cho $n \geq 2$ và $y = V^n[b] \in V^nW(k)$. Nếu $M_{n + 1} = M_n$ thì $y = V^{n + 1}(z) + V(pz')$. Vì $V$ là đơn ánh, ta có $V^{n - 1}[b] - V^n(z) = pz'$. Theo @eq:lwit-expansion, thành phần với chỉ số $n - 1 \geq 1$ ở vế trái là $b$. Ở vế phải, mỗi thành phần với chỉ số dương là một lũy thừa bậc $p$. Đây là một mâu thuẫn.
3. Thương $\mathfrak{a}/\mathfrak{a}^2$ là một không gian vectơ trên $W(k)/\mathfrak{a} = k$, và các $M_n$ là các không gian con, vì các $V^nW(k)$ là các iđêan. Chúng lập thành một dãy vô hạn giảm ngặt. Do đó số chiều là vô hạn, nhưng nếu iđêan này hữu hạn sinh thì số chiều sẽ hữu hạn.
:::

::: solution exr:lwit-fixed-vectors
Đặt $k = \bar{\mathbb{F}}_p$ và $\bar M = M/pM$. Ánh xạ $\Phi$ cảm sinh một song ánh cộng tính từ $\bar M$ đến chính nó thỏa mãn $\Phi(cm) = c^p\Phi(m)$.

1. Cho $m \neq 0$ trong $\bar M$. Nếu $\Phi(m) = cm$ thì $c \neq 0$, và $um$ là vectơ cố định khi $u^{p - 1} = c^{-1}$. Nếu không thì $m, \Phi(m)$ là một cơ sở, và $\Phi^2(m) = \alpha m + \beta\Phi(m)$. Ở đây $\alpha \neq 0$: nếu không thì $\Phi(\Phi(m)) = \Phi(\beta^{1/p}m)$ và $\Phi(m) = \beta^{1/p}m$. Vectơ $um + v\Phi(m)$ là cố định khi và chỉ khi $u = \alpha v^p$ và $v = u^p + \beta v^p$, tức là $\alpha^pv^{p^2} + \beta v^p - v = 0$. Đa thức này có đạo hàm $-1$, nên nó có $p^2$ nghiệm khác nhau, và có ít nhất một nghiệm khác $0$. Do đó có một vectơ cố định $e_1 \neq 0$. Tương tự, $\bar M/ke_1$ có một vectơ cố định khác không. Gọi $e_2$ là một phần tử nâng của nó. Khi đó $\Phi(e_2) = e_2 + ce_1$, và $e_2 + ue_1$ với $u^p - u = -c$ là một vectơ cố định.
2. Các phần tử nâng $e_1, e_2 \in M$ là một cơ sở của $M$, vì định thức của ma trận biểu diễn chúng theo một cơ sở cho trước là khả nghịch modulo $p$. Giả sử $\Phi(e_i) = e_i + p^r\delta_i$ với $r \geq 1$. Với $e_i' = e_i + p^r\eta_i$, ta có $\Phi(e_i') - e_i' = p^r(\delta_i + \Phi(\eta_i) - \eta_i)$. Trong cơ sở gồm các vectơ cố định của $\bar M$, ánh xạ $\Phi - 1$ là $u \mapsto u^p - u$ trên cả hai tọa độ, nên nó là toàn ánh. Ta chọn $\eta_i$ sao cho biểu thức trong ngoặc nằm trong $pM$. Giới hạn khi $r \to \infty$ là một cơ sở gồm các vectơ cố định.
3. Với một cơ sở gồm các vectơ cố định, ta có $\Phi(x_1e_1 + x_2e_2) = F(x_1)e_1 + F(x_2)e_2$. Theo @exr:lwit-f-minus-one, vectơ này là cố định khi và chỉ khi $x_1, x_2 \in \mathbb{Z}_p$.
:::

::: solution exr:lwit-upper-breaks
Chứng minh của @exr:lrmg-artin-schreier chỉ dùng định giá của vế phải. Nó cho kết quả sau: nếu $E$ là một trường địa phương có đặc số $p$ và $z^p - z = c$ với $v_E(c) = -m$, $m \geq 1$ và $p \nmid m$ thì $E(z)/E$ phân nhánh hoàn toàn bậc $p$ với điểm nhảy $m$, và $v_{E(z)}(z) = -m$.

1. Do đó $K_1/K$ phân nhánh hoàn toàn bậc $p$ với điểm nhảy $m_0$. Theo @thm:lwit-artin-schreier, $K(y)/K$ là mở rộng cyclic bậc $p^2$. Gọi $G = \mathbb{Z}/p^2$ là nhóm Galois của nó và $H = p\mathbb{Z}/p^2$ là nhóm Galois của $K(y)/K_1$. Theo @thm:lrmg-upper, $G^vH = G$ khi và chỉ khi $v \leq m_0$, và $G^vH = G$ kéo theo $G^v = G$. Do đó điểm nhảy trên thứ nhất là $m_0$. Nói riêng, $G_0 = G$.
2. Cho $a_1 = 0$. Theo @eq:lwit-s-one,
$$ y_1^p - y_1 = - \sum_{i = 1}^{p - 1} \frac1p\binom pi\, y_0^ia_0^{p - i} . $$
Trong $K_1$, các định giá của $y_0$ và $a_0$ là $-m_0$ và $-pm_0$. Hạng tử với $i = 1$ có định giá nhỏ nhất, là $-l$ với $l = m_0(p^2 - p + 1)$, và $p \nmid l$. Do đó điểm nhảy của $H$ là $l > m_0$. Vì $H_u = G_u \cap H$, các điểm nhảy dưới của $G$ là $m_0$ và $l$, và $G_u = H$ với $m_0 < u \leq l$. Điểm nhảy trên thứ hai là
$$ \varphi_{K(y)/K}(l) = m_0 + \frac{l - m_0}p = p\,m_0 . $$
3. Gọi $E$ là trường hợp thành của các mở rộng ứng với $[a_0]$ và với $V[a_1]$, và đặt $\Gamma = \operatorname{Gal}(E/K)$. Gọi $\chi', \chi'': \Gamma \to \mathbb{Z}/p^2$ là các đồng cấu $\sigma \mapsto \sigma(z) - z$ với các nghiệm $z$ của hai phương trình. Vì $\wp$ là cộng tính, $\chi = \chi' + \chi''$ ứng với $a$, và $\chi(\Gamma^v) = G^v$ theo @thm:lrmg-upper. Theo phần 2, $\chi'(\Gamma^v) = 0$ khi và chỉ khi $v > pm_0$. Nếu $a_1 \neq 0$ thì mở rộng ứng với $V[a_1]$ được cho bởi $z_1^p - z_1 = a_1$, nên $\chi''(\Gamma^v) = 0$ khi và chỉ khi $v > m_1$. Nếu $a_1 = 0$ thì $\chi'' = 0$. Đặt $w = \max(pm_0, m_1)$. Với $v > w$, ta được $G^v = 0$. Vì $p \nmid m_1$ hoặc $m_1 = 0$, ta có $pm_0 \neq m_1$. Do đó khi $v = w$, có đúng một trong hai đồng cấu bằng không trên $\Gamma^w$, và $G^w \neq 0$. Vì vậy $w$ là điểm nhảy cuối cùng, và điểm nhảy thứ nhất là $m_0$ theo phần 1.
:::

::: solution exr:lwit-compute
@alg:lwit-polynomials cho bảng sau.

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| số hạng tử của $S_n$ | $2$ | $3$ | $8$ | $40$ | $454$ |
| giá trị tuyệt đối lớn nhất của hệ số | $1$ | $1$ | $2$ | $12$ | $992$ |
| số hạng tử trên $\mathbb{F}_2$ | $2$ | $3$ | $5$ | $9$ | $17$ |

Trong $W(\mathbb{F}_2) = \mathbb{Z}_2$, các thành phần là các chữ số nhị phân. Do đó trên $\mathbb{F}_2$, ta có $S_n = x_n + y_n + c_n$ với số nhớ nhị phân $c_0 = 0$, $c_{n + 1} = x_ny_n + c_nx_n + c_ny_n$. Nếu $c_n$ có $r$ hạng tử thì $c_{n + 1}$ có $2r + 1$ hạng tử. Do đó $c_n$ có $2^n - 1$ hạng tử, và $S_n$ có $2^n + 1$ hạng tử.
:::

::: solution exr:lwit-lean
```lean
import Mathlib.RingTheory.WittVector.Compare
import Mathlib.RingTheory.WittVector.Identities

open WittVector

variable (p : ℕ) [Fact p.Prime]

theorem witt_iso : Nonempty (WittVector p (ZMod p) ≃+* ℤ_[p]) :=
  ⟨WittVector.equiv p⟩

theorem equiv_verschiebung (x : WittVector p (ZMod p)) :
    WittVector.equiv p (verschiebung x) = p * WittVector.equiv p x := by
  have h : verschiebung x = x * p := by
    rw [← verschiebung_frobenius, frobenius_zmodp]
  rw [h, map_mul, map_natCast, mul_comm]
```
Quy tắc $VF = p$ đúng trong đặc số $p$, và $F$ là ánh xạ đồng nhất trên $W(\mathbb{F}_p)$. Do đó $V$ là phép nhân với $p$.
:::

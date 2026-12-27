---
title: "Các phép thử cho ánh xạ chính tắc"
source: content/C8-classical-mechanics/08-canonical-transformations/04-cano-tests.md
source_hash: "356b011e"
translator: agent
reviewed_by: ""
---

Bây giờ ta có ba ngôn ngữ cho một tính chất: các dạng, các móc và các ma trận. Mục này cho thấy chúng khớp nhau, rồi tìm ra hai họ lớn các ánh xạ chính tắc.

## Ba phép thử

::: theorem thm:cano-characterization (Các phép thử cho ánh xạ chính tắc) {lean="none: math3-lean chứng minh điều này cho các đa tạp symplectic là tập mở của không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $\Phi \colon N \to \bar{N}$ là một ánh xạ trơn giữa các đa tạp symplectic có cùng số chiều $2n$. Khi đó $\Phi$ là chính tắc khi và chỉ khi nó giữ nguyên mọi móc,
$$ \{f \circ \Phi, g \circ \Phi\} = \{f, g\} \circ \Phi \qquad \text{với mọi hàm trơn } f, g \text{ trên } \bar{N} . $$ {#eq:cano-keeps-brackets}
Cho $N$ và $\bar{N}$ được phủ bởi các tọa độ chính tắc, như các phân thớ đối tiếp xúc. Viết $D$ cho ma trận các đạo hàm riêng của $\Phi$ trong các tọa độ như vậy, và $(Q^1, \dots, Q^n, P_1, \dots, P_n)$ cho các thành phần của $\Phi$. Khi đó mỗi điều sau đây, tại mọi điểm và với các tọa độ của một phủ, cũng là tương đương:

1. $D^{\mathsf T}JD = J$;
2. $DJD^{\mathsf T} = J$;
3. $\{Q^i, Q^j\} = 0$, $\{P_i, P_j\} = 0$ và $\{Q^i, P_j\} = \delta^i_j$ với mọi $i, j$.
:::

Bạn chứng minh điều này trong @exr:cano-characterization. Phép thử thứ ba là phép thử để làm bằng tay. Với $n = 1$, nó là một phương trình duy nhất $\{Q, P\} = 1$. Chẳng hạn, $Q = \sqrt{2p}\,\sin q$ và $P = \sqrt{2p}\,\cos q$ trên $p > 0$ có
$$ \{Q, P\} = \sqrt{2p}\cos q \cdot \frac{\cos q}{\sqrt{2p}} + \frac{\sin q}{\sqrt{2p}} \cdot \sqrt{2p}\sin q = 1 . $$
Đây là ánh xạ của @ex:cano-polar với các chữ khác.

Định lý không nói rằng một ánh xạ như vậy là đơn ánh, và @ex:cano-polar lại là ví dụ. Nó nói rằng $D$ khả nghịch, nên nghịch đảo tồn tại gần mỗi điểm, và nghịch đảo này cũng chính tắc.

## Các dòng Hamilton

Theo @thm:dfm-hamiltonian-flow, dòng $\theta_t$ của $X_H$ thỏa mãn $\theta_t^*\omega = \omega$. Vậy mỗi $\theta_t$ là một vi phôi chính tắc từ tập mở gồm các điểm mà nghiệm của chúng sống đến thời điểm $t$ lên ảnh của tập đó. Nếu $X_H$ đầy đủ, thì tập này là toàn bộ $N$. Nếu không, nó có thể nhỏ hơn, hoặc rỗng với $t$ nào đó.

Vậy chính chuyển động là một họ ánh xạ chính tắc. Các ánh xạ của @ex:cano-shears là các dòng của $U(q)$ và $T(p)$, lấy tại thời điểm $a$. Dòng của $M_3$ là phép quay đồng thời $\mathbf{q}$ và $\mathbf{p}$ quanh trục thứ ba, vì theo @eq:cano-angular các tốc độ là $\{q^1, M_3\} = -q^2$, $\{q^2, M_3\} = q^1$, $\{q^3, M_3\} = 0$, và cũng như vậy với $\mathbf{p}$.

Không phải mọi ánh xạ chính tắc đều là một ánh xạ của dòng. Ánh xạ $z \mapsto Pz$ với $P = \operatorname{diag}(-2, -\frac12)$ là chính tắc. Giả sử nó là $\theta_1$ của dòng ứng với một $H$ nào đó trên mặt phẳng. Khi đó $\theta_1$ giao hoán với mọi $\theta_t$, nên $\theta_t(0)$ là một điểm bất động của $\theta_1$. Điểm bất động duy nhất là $0$, nên $0$ là một trạng thái nghỉ. Khi đó $P = e^B$ với $B$ là ma trận của trường được tuyến tính hóa, theo @thm:dep-differentiable. Vậy $P$ là bình phương của ma trận thực $e^{B/2}$, ma trận này giao hoán với $P$ và vì thế là ma trận chéo. Nhưng $-2$ không phải là bình phương của một số thực.

## Nâng các ánh xạ của không gian cấu hình

Một phép đổi các tọa độ $q$ cũng làm thay đổi các động lượng. Quy tắc đối vectơ @eq:tgt-covector-change cho biết thay đổi thế nào.

::: definition def:cano-cotangent-lift (Nâng đối tiếp xúc) {lean="none: math3-lean có định nghĩa này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Cho $h \colon Q \to \bar{Q}$ là một vi phôi. Khi đó **nâng đối tiếp xúc** của nó là ánh xạ $\hat{h} \colon T^*Q \to T^*\bar{Q}$ với
$$ \hat{h}(q, p) = \bigl( h(q), \; p \circ (dh_q)^{-1} \bigr) . $$ {#eq:cano-lift}
:::

Trong tọa độ, động lượng mới là $\bigl( Dh(q)^{-1} \bigr)^{\mathsf T}p$. Nghịch đảo là cần thiết, vì một đối vectơ tại $q$ phải tác động lên các vectơ tại $h(q)$. Vậy $h$ ít nhất phải là một vi phôi địa phương.

::: proposition prop:cano-cotangent-lift (Các nâng là chính tắc) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Nâng đối tiếp xúc $\hat{h}$ là một vi phôi. Nó giữ nguyên 1-dạng chính tắc, $\hat{h}^*\bar\lambda = \lambda$, và do đó nó là chính tắc. Hơn nữa $\widehat{h_1 \circ h_2} = \hat{h}_1 \circ \hat{h}_2$.
:::

::: proof
Công thức tọa độ cho thấy $\hat{h}$ là trơn. Quy tắc cho các hợp suy ra từ quy tắc dây chuyền, và nó cho thấy nâng của $h^{-1}$ là nghịch đảo của $\hat{h}$. Cho $\pi$ và $\bar\pi$ là các phép chiếu. Khi đó $\bar\pi \circ \hat{h} = h \circ \pi$. Với $\xi = (q, p) \in T^*Q$ và $v \in T_\xi(T^*Q)$, @def:dfm-tautological-form cho
$$ (\hat{h}^*\bar\lambda)_\xi(v) = \bar\lambda_{\hat{h}(\xi)}(d\hat{h}\,v) = p\bigl( (dh_q)^{-1}\,d\bar\pi\,d\hat{h}\,v \bigr) = p\bigl( (dh_q)^{-1}\,dh_q\,d\pi\,v \bigr) = p(d\pi\,v) = \lambda_\xi(v) . $$
Với $\omega = -d\lambda$ và @thm:dfm-pullback-d ta được $\hat{h}^*\bar\omega = \omega$.
:::

@fig:cano-cotangent-lift cho thấy nâng của ánh xạ đường tròn $h(q) = q + \frac12\sin q$, tức là $\hat{h}(q, p) = \bigl( h(q), p/(1 + \frac12\cos q) \bigr)$. Ở chỗ $h$ kéo giãn đường tròn, các động lượng nhỏ đi, còn các diện tích giữ nguyên.

::: figure fig:cano-cotangent-lift {fig=c8-cano-cotangent-lift width=1.0}
Một ánh xạ đường tròn và nâng của nó lên mặt trụ $T^*S^1$, được cắt ra tại $q = \pm\pi$. (a) Đồ thị của $h(q) = q + \frac12\sin q$. (b) Một dải $0 \le p \le 1$ với mười hai ô có cùng chiều rộng. (c) Ảnh của dải này. Nó thấp hơn ở chỗ $h$ kéo giãn và cao hơn ở chỗ $h$ ép các điểm lại gần nhau. Mỗi ô giữ nguyên diện tích $\pi/6$ của nó.
:::

Một cú đẩy $(q, p) \mapsto (q, p - U'(q))$ với $U'$ không đồng nhất bằng $0$ là chính tắc nhưng không phải là một nâng, vì một nâng trên ánh xạ đồng nhất là ánh xạ đồng nhất.

## Các đối xứng và các hàm của chúng

Cho một nhóm Lie $G$ tác động trơn từ bên trái lên $Q$, và cho $\mathfrak{g}$ là đại số Lie của nó. Với $\xi \in \mathfrak{g}$, cho $\xi_Q$ là phần tử sinh trên $Q$ từ @eq:lgp-generator. Các nâng của các ánh xạ $q \mapsto g \cdot q$ lập thành một tác động của $G$ lên $T^*Q$.

::: proposition prop:cano-momentum-map (Ánh xạ động lượng) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Với $\xi \in \mathfrak{g}$, đặt
$$ M_\xi(q, p) = \langle p, \xi_Q(q) \rangle . $$ {#eq:cano-momentum-map}
Khi đó:

1. phần tử sinh của tác động được nâng là trường Hamilton $X_{M_\xi}$;
2. $\{M_\xi, M_\eta\} = M_{[\xi, \eta]}$ với $\xi, \eta \in \mathfrak{g}$;
3. nếu một hàm $H$ trên $T^*Q$ bất biến dưới tác động được nâng, thì mỗi $M_\xi$ là một tích phân đầu của $X_H$.
:::

::: proof
1. Cho $Y$ là phần tử sinh của tác động được nâng ứng với $\xi$. Dòng của nó gồm các nâng, nên nó giữ nguyên $\lambda$, và $\mathcal{L}_Y\lambda = 0$. Theo @thm:dfm-cartan, $0 = d(\lambda(Y)) + i_Yd\lambda$, nên $i_Y\omega = d(\lambda(Y))$. Vì $d\pi(Y) = \xi_Q$, ta có $\lambda(Y) = \langle p, \xi_Q(q) \rangle = M_\xi$.

2. Với một trường $X$ trên $Q$, viết $\langle p, X \rangle = \sum p_iX^i(q)$. Theo @eq:cano-bracket-coordinates
$$ \{\langle p, X \rangle, \langle p, Y \rangle\} = \sum_{i, j}p_i\Bigl( \frac{\partial X^i}{\partial q^j}Y^j - \frac{\partial Y^i}{\partial q^j}X^j \Bigr) = -\langle p, [X, Y] \rangle . $$ {#eq:cano-linear-functions}
Với $q$ cố định, ánh xạ $g \mapsto g \cdot q$ mang trường bất biến phải của $\xi$ tới $\xi_Q$, vì $\exp(t\xi)g \cdot q = \exp(t\xi) \cdot (g \cdot q)$. Theo @exr:lgp-right-invariant và phần 4 của @thm:vff-bracket-jacobi, $[\xi_Q, \eta_Q] = -[\xi, \eta]_Q$. Hai dấu này triệt tiêu nhau.

3. $H$ không đổi dọc theo dòng của $X_{M_\xi}$. Vậy $\{H, M_\xi\} = 0$, và @prop:cano-first-integral áp dụng được.
:::

Các hàm $M_\xi$ cùng nhau là ánh xạ động lượng của @def:symn-momentum-map, bây giờ trên $T^*Q$: ở đó $p$ là $\partial L/\partial v$. Phần 3 là @thm:symn-noether trong ngôn ngữ của các móc. Với $G = SO(3)$ trên $\mathbb{R}^3$ và vectơ $\mathbf{a}$ của một phép quay, phần tử sinh là $\mathbf{a} \times \mathbf{q}$. Vậy $M_{\mathbf{a}} = \mathbf{p} \cdot (\mathbf{a} \times \mathbf{q}) = \mathbf{a} \cdot \mathbf{M}$, và phần 2 cùng với @prop:lgp-so3-cross trở thành
$$ \{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{M}\} = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{M} . $$ {#eq:cano-rotation-brackets}
Đây lại là @prop:cano-angular-brackets.

::: check chk:cano-tests
1. $(q, p) \mapsto (q + p^2, p)$ có chính tắc không? $(q, p) \mapsto (qp, p)$ có chính tắc trên $p > 0$ không?
2. Tìm nâng đối tiếp xúc của $h(q) = q^3$ trên $q > 0$. Vì sao không có nâng của $h$ trên toàn bộ $\mathbb{R}$?
3. Tìm $M_\xi$ cho các phép tịnh tiến $\mathbf{q} \mapsto \mathbf{q} + s\mathbf{a}$ của $\mathbb{R}^3$, và cho các phép co giãn $\mathbf{q} \mapsto e^s\mathbf{q}$.
:::

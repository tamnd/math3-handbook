---
title: "Tensor độ cong"
source: content/G8-riemannian-geometry/04-curvature/02-rcur-tensor.md
source_hash: "dfefcce9"
translator: agent
reviewed_by: ""
---

Cho $(M, g)$ là một đa tạp Riemann với liên thông Levi-Civita $\nabla$.

::: definition def:rcur-tensor (Tensor độ cong Riemann)
**Tensor độ cong Riemann** của $M$ là độ cong của $\nabla$,
$$ R(X, Y) Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z . $$ {#eq:rcur-tensor}
Ta dùng cùng chữ cái đó cho dạng $4$-tuyến tính $R(X, Y, Z, W) = \langle R(X, Y) Z, W \rangle$. Các thành phần của nó trong một bản đồ là $R_{ijkl} = \langle R(\partial_i, \partial_j) \partial_k, \partial_l \rangle$.
:::

Giá trị tại $p$ chỉ phụ thuộc vào các vectơ tại $p$ (@def:lcc-curvature). Một phép đẳng cự địa phương biến liên thông Levi-Civita của đa tạp này thành liên thông Levi-Civita của đa tạp kia, vì @thm:lcc-levi-civita nói rằng chỉ có một liên thông như vậy. Vậy nó biến tensor độ cong này thành tensor độ cong kia.

## Các thành phần trong một bản đồ

Đặt $\Gamma_{l,ij} = \langle \nabla_{\partial_i} \partial_j, \partial_l \rangle = \frac{1}{2} (\partial_i g_{jl} + \partial_j g_{il} - \partial_l g_{ij})$. Các trường $\partial_i$ giao hoán, nên móc Lie trong @eq:rcur-tensor triệt tiêu. Liên thông là liên thông mêtric, nên
$$ \langle \nabla_{\partial_i} \nabla_{\partial_j} \partial_k, \partial_l \rangle = \partial_i \Gamma_{l,jk} - \langle \nabla_{\partial_j} \partial_k, \nabla_{\partial_i} \partial_l \rangle = \partial_i \Gamma_{l,jk} - g^{mp} \, \Gamma_{m,jk} \Gamma_{p,il} . $$
Đổi chỗ $i$ và $j$ rồi trừ. Số hạng $\partial_i \partial_j g_{kl}$ triệt tiêu, và ta được
$$ R_{ijkl} = \tfrac{1}{2} \big( \partial_i \partial_k g_{jl} + \partial_j \partial_l g_{ik} - \partial_i \partial_l g_{jk} - \partial_j \partial_k g_{il} \big) + g^{mp} \big( \Gamma_{m,ik} \Gamma_{p,jl} - \Gamma_{m,jk} \Gamma_{p,il} \big) . $$ {#eq:rcur-chart}
Tại một điểm với $g_{ij} = \delta_{ij}$ và $\partial_k g_{ij} = 0$, thành phần $R_{1221}$ là vế phải của @eq:rcur-brioschi. Vậy với $n = 2$, số $R_{1221}$ là độ cong Gauss tại đó.

::: pitfall pit:rcur-sign (Hai dấu và hai thứ tự)
Một số sách dùng $-R(X, Y)Z$, và một số sách khác viết $R_{ijkl}$ cho cái mà ở đây là $R_{ijlk}$. Hãy thử mỗi công thức trên mặt cầu đơn vị. Ở đó $\langle R(X, Y)Y, X \rangle = +1$ với $X$, $Y$ trực chuẩn, theo quy ước của ta (@eq:lcc-sphere-curvature).
:::

## Các tính đối xứng

::: proposition prop:rcur-symmetries (Các tính đối xứng của tensor độ cong)
Với mọi vectơ $X, Y, Z, W$ tại một điểm:

1. ta có $R(X, Y, Z, W) = -R(Y, X, Z, W)$ và $R(X, Y, Z, W) = -R(X, Y, W, Z)$;
2. ta có $R(X, Y) Z + R(Y, Z) X + R(Z, X) Y = 0$;
3. ta có $R(X, Y, Z, W) = R(Z, W, X, Y)$.
:::

::: proof
Phần đầu của 1 rõ ràng từ @eq:rcur-tensor. Với phần thứ hai, hãy lấy một khung trực chuẩn. Liên thông là liên thông mêtric, nên ma trận $\omega$ của nó phản đối xứng theo @prop:lcc-metric. Ma trận độ cong là $\Omega = d\omega + \omega \wedge \omega$ (@thm:lcc-structure), và
$$ \Omega^j_i = d\omega^j_i + \omega^j_k \wedge \omega^k_i = -d\omega^i_j + \omega^k_j \wedge \omega^i_k = -\big( d\omega^i_j + \omega^i_k \wedge \omega^k_j \big) = -\Omega^i_j . $$

Với 2, chỉ cần lấy các trường tọa độ, vì cả hai vế đều là tensor. Tổng của ba số hạng là
$$ \nabla_i (\nabla_j \partial_k - \nabla_k \partial_j) + \nabla_j (\nabla_k \partial_i - \nabla_i \partial_k) + \nabla_k (\nabla_i \partial_j - \nabla_j \partial_i) , $$
trong đó $\nabla_i = \nabla_{\partial_i}$. Mỗi biểu thức trong ngoặc bằng $0$, vì $\nabla$ không có độ xoắn.

Với 3, hãy nhìn vào @eq:rcur-chart. Đổi chỗ $i$ với $k$ và $j$ với $l$. Hai đạo hàm cấp hai đầu tiên không đổi, hai đạo hàm cuối đổi chỗ cho nhau, và cả hai tích của các ký hiệu không đổi, vì $\Gamma_{m,ij} = \Gamma_{m,ji}$ và $g^{mp} = g^{pm}$.
:::

Phần 2 là đồng nhất thức thứ nhất trong hai **đồng nhất thức Bianchi**. Đồng nhất thức thứ hai là @thm:rcur-bianchi. Phần 3 cũng suy ra từ 1 và 2 bằng đại số (@exr:rcur-pair-symmetry). Bây giờ ta có thể so sánh với @eq:rcur-count. Cho $V$ là một không gian vectơ thực có số chiều $n$, và gọi $\mathcal{R}(V)$ là không gian các dạng $4$-tuyến tính trên $V$ có các tính chất 1, 2 và 3.

::: proposition prop:rcur-dimension (Số các thành phần)
Số chiều của $\mathcal{R}(V)$ là $\frac{1}{12} n^2(n^2 - 1)$.
:::

::: proof
Theo 1 và 3, một dạng như vậy là một dạng song tuyến tính đối xứng trên $\Lambda^2 V$, một không gian có số chiều $N = \frac{1}{2} n(n-1)$. Không gian $S$ của các dạng này có số chiều $\frac{1}{2} N(N+1)$. Với $T \in S$, đặt
$$ b(T)(x, y, z, w) = T(x, y, z, w) + T(y, z, x, w) + T(z, x, y, w) . $$
Dạng này phản đối xứng theo $x, y, z$. Nó cũng phản đối xứng theo $z, w$: với $z = w$, số hạng thứ nhất bằng $0$, và hai số hạng còn lại triệt tiêu nhau theo 3 và 1. Vậy $b$ ánh xạ $S$ vào $\Lambda^4 V^*$. Nếu $T$ thuộc $\Lambda^4 V^*$, thì $T \in S$ và $b(T) = 3T$, nên $b$ là toàn ánh. Hạt nhân của nó là $\mathcal{R}(V)$, và $\frac{1}{2} N(N+1) - \binom{n}{4} = \frac{1}{12} n^2(n^2-1)$.
:::

## Các mêtric phẳng

::: theorem thm:rcur-flat (Các mêtric phẳng)
Tensor độ cong của $M$ triệt tiêu khi và chỉ khi mỗi điểm của $M$ có một lân cận đẳng cự với một tập mở của $\mathbb{R}^n$.
:::

::: proof
Các đạo hàm của các hàm hằng $\delta_{ij}$ triệt tiêu, nên $\mathbb{R}^n$ có $R = 0$, và các phép đẳng cự địa phương bảo toàn $R$.

Cho $R = 0$ và $p \in M$. Theo @thm:lcc-flat, có một khung song song trên một lân cận của $p$. Nhờ một phép đổi khung hằng, ta có thể làm cho khung này trực chuẩn tại $p$. Các hàm $\langle e_i, e_j \rangle$ là hằng trên một lân cận liên thông, vì $\nabla$ là liên thông mêtric và $\nabla e_i = 0$. Vậy khung trực chuẩn trên lân cận đó. Các dạng liên thông của nó bằng $0$. Theo @eq:lcc-cartan-first, các dạng đối ngẫu có $d\theta^i = 0$. Trên một lân cận $U$ của $p$ mà một bản đồ biến thành một hình cầu, các $1$-dạng đóng là khớp (@thm:drc-poincare-lemma), nên $\theta^i = dx^i$ với các hàm $x^1, \dots, x^n$. Các vi phân $dx^i$ độc lập tại $p$. Vậy $x = (x^1, \dots, x^n)$ là một vi phôi từ một lân cận nhỏ hơn lên một tập mở của $\mathbb{R}^n$, và $g = \sum_i (\theta^i)^2 = \sum_i (dx^i)^2$.
:::

Định lý này có tính địa phương. Các xuyến phẳng của Mục 1.5 có $R = 0$, và chúng compact, nên chúng không đẳng cự với $\mathbb{R}^n$.

## Phép vận chuyển quanh một vòng nhỏ

Lấy một bản đồ quanh $p$, và đi quanh hình vuông với các cạnh $s \, \partial_1$ và $t \, \partial_2$, đi dọc theo $\partial_1$ trước. Theo @exr:lcc-small-square, phép vận chuyển quanh hình này là $P_{s,t} = 1 - st \, R(\partial_1, \partial_2) + {}$ các số hạng cấp $3$ theo $(s, t)$. Vậy $-R(\partial_1, \partial_2) w$ là giới hạn của $\frac{1}{st} (P_{s,t} w - w)$. @fig:rcur-loop cho thấy điều này trên mặt cầu đơn vị, với $s = t = h$ trong các tọa độ vĩ độ và kinh độ.

::: figure fig:rcur-loop {fig=g8-rcur-loop width=1.0}
Phép vận chuyển quanh một hình vuông nhỏ trên mặt cầu đơn vị. (a) Vectơ $w$ đi quanh hình vuông và trở về thành $P w$ (màu nhấn), đã quay một góc. (b) Độ dài của hiệu giữa $\frac{1}{h^2}(Pw - w)$ và $-R(\partial_1, \partial_2)w$ với các hình vuông có cạnh $h$ trong tọa độ. Độ dài này tiến về $0$ và tỉ lệ với $h$.
:::

::: check chk:rcur-tensor
1. Những thành phần nào trong $R_{1212}$, $R_{1221}$, $R_{1122}$, $R_{1123}$ bằng $0$ trên mọi đa tạp Riemann?
2. Cho $n = 3$. Hãy nêu sáu thành phần của $R$ xác định mọi thành phần khác.
3. Một mặt nón trong $\mathbb{R}^3$ bỏ đi đỉnh là phẳng. Nó có đẳng cự với một tập mở của mặt phẳng không?
:::

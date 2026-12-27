---
title: "Phương trình"
source: content/G16-symplectic-geometry/09-holomorphic-curves/04-jhol-equation.md
source_hash: "82519709"
translator: agent
reviewed_by: ""
---

Một hàm chỉnh hình $f$ trên một đa tạp hầu phức $M$ có số chiều $2n$ sẽ phải thỏa mãn $df \circ J = i\,df$. Đây là $2n$ phương trình thực cho hai ẩn thực, quá nhiều khi $n \ge 2$ và $J$ tổng quát. Với một ánh xạ từ một mặt vào $M$, các số này khớp nhau: có $2n$ phương trình cho $2n$ ẩn. Các ánh xạ như vậy thay thế cho parabol của @sec:jhol-opening.

## Đường cong chỉnh hình

Một ánh xạ giữa các tập mở của $\mathbb{C}$ là *chỉnh hình* nếu nó trơn và đạo hàm của nó tại mỗi điểm giao hoán với $i$. Một *mặt Riemann* $\Sigma$ là một mặt với một tập bản đồ gồm các bản đồ vào $\mathbb{C}$ mà các phép đổi bản đồ là chỉnh hình. Vậy nó là một đa tạp phức có số chiều thực $2$. Ta viết $j$ cho cấu trúc hầu phức của nó và $\zeta = s + it$ cho một bản đồ phức, nên $j\partial_s = \partial_t$. Các cơ sở $(v, jv)$ định hướng $\Sigma$. Mặt cầu $S^2 = \mathbb{C} \cup \{\infty\}$ là một mặt Riemann với các bản đồ $\zeta$ và $1/\zeta$. Một mặt Riemann có biên là một phần của một mặt Riemann được giới hạn bởi các đường cong trơn.

::: definition def:jhol-curve (Đường cong giả chỉnh hình) {lean="none: Mathlib has no almost complex structures on manifolds"}
Cho $(M, J)$ là một đa tạp hầu phức. Một **đường cong giả chỉnh hình** trong $M$ là một ánh xạ trơn $u \colon \Sigma \to M$ từ một mặt Riemann với
$$ du \circ j = J \circ du . $$ {#eq:jhol-curve}
Ta cũng nói *đường cong $J$-chỉnh hình*, và *$J$-mặt cầu* nếu $\Sigma = S^2$.
:::

Trong một bản đồ, phương trình nói rằng $u_t = J(u)\,u_s$, trong đó $u_s$ và $u_t$ là các đạo hàm riêng. Nửa còn lại, $u_s = -J(u)\,u_t$, suy ra từ đó. Với $M = \mathbb{C}^n$ và $J = J_0$, ta viết $u = f + ig$ với các vectơ thực $f$ và $g$, và nhận được
$$ f_s = g_t , \qquad f_t = -g_s , $$ {#eq:jhol-cauchy-riemann}
là các phương trình Cauchy-Riemann theo từng tọa độ. Vậy các đường cong $J_0$-chỉnh hình trong $\mathbb{C}^n$ là các vectơ gồm các hàm chỉnh hình một biến. Với một $J$ tổng quát, phương trình không tuyến tính, vì ma trận $J(u)$ phụ thuộc vào ẩn $u$.

Nếu $\varphi \colon \Sigma' \to \Sigma$ chỉnh hình thì $u \circ \varphi$ lại là một đường cong $J$-chỉnh hình. Với $\Sigma = S^2$ ta có thể lấy một *ánh xạ Möbius* $\varphi(\zeta) = (a\zeta + b)/(c\zeta + d)$ với $ad - bc \ne 0$. Vậy một mặt cầu trong $M$ có nhiều tham số hóa.

Với $J_0$ ta cần một vài sự kiện về các hàm một biến phức. Chúng suy ra từ định lý Stokes.

::: lemma lem:jhol-power-series (Chuỗi lũy thừa và dạng địa phương) {lean="none: Mathlib has the power series of a holomorphic function, but this volume gives no tie to it"}
Cho $f$ là một hàm chỉnh hình trên đĩa $|\zeta| < R$.

1. Ta có $f(\zeta) = \sum_{m \ge 0} c_m\zeta^m$, và chuỗi hội tụ tuyệt đối trên đĩa.
2. Nếu $f$ không là hằng thì có một $k \ge 1$ và một hàm chỉnh hình $\varphi$ ở gần $0$ với $\varphi(0) = 0$, $\varphi'(0) \ne 0$ và $f = f(0) + \varphi^k$.
:::

::: proof
*Phần 1.* Với một hàm chỉnh hình $h$, dạng $h \, d\zeta$ là đóng, vì $d(h \, d\zeta) = (h_t \, dt \wedge ds) + ih_s \, ds \wedge dt = (ih_s - h_t) \, ds \wedge dt = 0$. Cho $|\zeta_0| < \rho < R$. Ta áp dụng định lý Stokes cho $h(\zeta) = f(\zeta)/(\zeta - \zeta_0)$ trên đĩa $|\zeta| \le \rho$ bỏ đi một đĩa nhỏ bán kính $\delta$ quanh $\zeta_0$. Tích phân trên đường tròn nhỏ là $\int_0^{2\pi} if(\zeta_0 + \delta e^{i\theta}) \, d\theta$. Nó tiến tới $2\pi if(\zeta_0)$ khi $\delta \to 0$. Vậy
$$ f(\zeta_0) = \frac{1}{2\pi i}\int_{|\zeta| = \rho} \frac{f(\zeta)}{\zeta - \zeta_0} \, d\zeta , \qquad \frac{1}{\zeta - \zeta_0} = \sum_{m \ge 0} \frac{\zeta_0^m}{\zeta^{m + 1}} . $$ {#eq:jhol-cauchy}
Chuỗi hình học hội tụ đều trên đường tròn, và ta được phép lấy tích phân từng số hạng. Các hệ số $c_m$ là các đạo hàm của $f$ tại $0$ chia cho $m!$, nên chúng không phụ thuộc vào $\rho$.

*Phần 2.* Vì $f$ không là hằng, có một $c_m$ với $m \ge 1$ khác $0$. Cho $k$ là số $m$ nhỏ nhất như vậy. Khi đó $f - f(0) = \zeta^kh$ với một chuỗi lũy thừa $h$ và $h(0) = c_k \ne 0$. Ánh xạ $w \mapsto w^k$ có đạo hàm $kw^{k - 1} \ne 0$ tại một căn bậc $k$ của $c_k$. Theo định lý hàm ngược (@thm:tgt-inverse-function), nó có một ánh xạ ngược trơn ở gần $c_k$, và ánh xạ ngược là chỉnh hình, vì đạo hàm của nó là nghịch đảo của một phép nhân phức. Vậy $h = h_1^k$ ở gần $0$, và $\varphi = \zeta h_1$.
:::

Có hai hệ quả quan trọng. Cho $f$ là một hàm chỉnh hình khác hằng trên một $\Sigma$ liên thông. Tập các điểm có một lân cận mà trên đó $f$ là hằng là một tập mở, và theo phần 2 nó đóng. Vậy nó rỗng, và $f$ có dạng của phần 2 ở gần mỗi điểm. Do đó các điểm nơi $f$ nhận một giá trị cho trước là cô lập, và $f$ là một ánh xạ mở, vì $w \mapsto w^k$ là một ánh xạ mở.

## Năng lượng

Cho $J$ tương thích với $\omega$, và đo các vectơ trong $M$ bằng $g_J$. Với một ánh xạ trơn $u \colon \Sigma \to M$ của một mặt Riemann compact, có biên hoặc không có biên, *năng lượng* là
$$ E(u) = \frac12\int_\Sigma \big( |u_s|^2 + |u_t|^2 \big) \, ds \, dt . $$ {#eq:jhol-energy}
Trong một bản đồ phức mới, cặp $(u_s, u_t)$ được nhân với một ma trận quay và một thừa số $c$, còn $ds \, dt$ được nhân với $c^{-2}$. Vậy mật độ $\frac12(|u_s|^2 + |u_t|^2) \, ds \, dt$ là như nhau trong mọi bản đồ, và tích phân trên $\Sigma$ có nghĩa. Nó là $\frac12\int |du|^2$ với mỗi mêtric trên $\Sigma$ mà đối với nó $j$ là một phép quay, nhưng nó không phụ thuộc vào mêtric này.

Với mỗi 2-dạng đóng $\theta$ trên $M$ và một mặt đóng $\Sigma$, số $\int_\Sigma u^*\theta$ chỉ phụ thuộc vào lớp của $\theta$ trong $H^2(M)$, theo định lý Stokes. Ta gọi ánh xạ tuyến tính $[\theta] \mapsto \int_\Sigma u^*\theta$ là *lớp* $[u]$ của $u$. Theo định lý de Rham (@thm:drc-de-rham), nó là ảnh của $\Sigma$ trong đồng điều của $M$ với hệ số thực. Các ánh xạ đồng luân có cùng một lớp (@thm:drc-homotopy-invariance). Với $A = [u]$ ta viết $\omega(A) = \int_\Sigma u^*\omega$.

::: proposition prop:jhol-energy (Năng lượng và diện tích symplectic) {lean="none: Mathlib has no symplectic manifolds and no integration of forms on them"}
Cho $J$ tương thích với $\omega$, cho $\Sigma$ là một mặt Riemann compact, có biên hoặc không có biên, và cho $u \colon \Sigma \to M$ là trơn. Khi đó
$$ E(u) = \int_\Sigma u^*\omega + \frac12\int_\Sigma \big| u_s + Ju_t \big|^2 \, ds \, dt . $$ {#eq:jhol-energy-identity}
Vậy $E(u) \ge \int_\Sigma u^*\omega$, với dấu bằng khi và chỉ khi $u$ là $J$-chỉnh hình. Năng lượng của một đường cong $J$-chỉnh hình trên một $\Sigma$ đóng là $\omega([u])$ và chỉ phụ thuộc vào lớp của nó.
:::

::: proof
Vì $J$ giữ nguyên các độ dài, $|u_s + Ju_t|^2 = |u_s|^2 + |u_t|^2 + 2g_J(u_s, Ju_t)$. Số hạng cuối là $2\omega(u_s, J^2u_t) = -2\omega(u_s, u_t)$. Vậy $\frac12(|u_s|^2 + |u_t|^2) = \omega(u_s, u_t) + \frac12|u_s + Ju_t|^2$ tại mỗi điểm, và ta lấy tích phân. Tích phân thứ hai bằng $0$ khi và chỉ khi $u_s = -Ju_t$ ở mọi nơi, và đây là @eq:jhol-curve.
:::

Trong số mọi ánh xạ của một mặt Riemann đóng thuộc cùng một lớp, các ánh xạ chỉnh hình có năng lượng nhỏ nhất. Tất cả chúng có cùng năng lượng, với mỗi $J$ tương thích. Cận này của năng lượng là lý do cho sự thành công của lý thuyết: diện tích của cả một họ đường cong được biết trước khi ta tìm ra bất kỳ đường cong nào trong họ.

::: corollary cor:jhol-constant (Các đường cong không có diện tích) {lean="none: Mathlib has no symplectic manifolds"}
Cho $\omega$ thuần hóa $J$, cho $\Sigma$ là một mặt Riemann đóng liên thông, và cho $u \colon \Sigma \to M$ là $J$-chỉnh hình. Nếu $\int_\Sigma u^*\omega = 0$ thì $u$ là hằng. Nói riêng, nếu $\omega$ khớp thì mỗi $u$ như vậy là hằng.
:::

::: proof
Ta có $\omega(u_s, u_t) = \omega(u_s, Ju_s) \ge 0$, và nó chỉ bằng $0$ ở những nơi $u_s = 0$. Nếu tích phân bằng $0$ thì $u_s = 0$ và $u_t = Ju_s = 0$ ở mọi nơi. Vậy $u$ là hằng trên $\Sigma$ liên thông. Nếu $\omega = d\beta$ thì $\int_\Sigma u^*\omega = \int_\Sigma d(u^*\beta) = 0$.
:::

Vậy trong $\mathbb{R}^{2n}$ với một cấu trúc bị $\omega_0$ thuần hóa, không có đường cong chỉnh hình đóng nào không là hằng. Các đường cong đóng cần một đa tạp mà trong đó $\omega$ không khớp, chẳng hạn $\mathbb{C}P^n$.

::: example ex:jhol-rational (Các ánh xạ hữu tỉ của mặt cầu)
Cho $P$ và $Q$ là các đa thức không có không điểm chung, và cho $d \ge 1$ là số lớn hơn trong hai bậc của chúng. Ánh xạ $R = P/Q$ từ $S^2 = \mathbb{C}P^1$ vào chính nó là chỉnh hình, kể cả tại $\infty$ và tại các không điểm của $Q$. Dạng $\omega_{\mathrm{FS}}$ có diện tích $\pi$ trên $\mathbb{C}P^1$. Vậy năng lượng của $R$ là $\pi\deg R$ (@def:drc-degree).

Ta tính bậc bằng cách đếm (@prop:drc-degree-count). Cho $w$ là một giá trị chính quy của $R$, khác $\infty$ và $R(\infty)$. Các nghiệm của $R(\zeta) = w$ là các không điểm của $P - wQ$. Đa thức này có bậc $d$, vì một bậc thấp hơn sẽ có nghĩa là $R(\infty) = w$. Các không điểm của nó là đơn, vì $w$ là một giá trị chính quy, nên có $d$ không điểm. Tại mỗi không điểm đó, $dR$ là phép nhân với một số phức, và định thức của nó dương. Vậy $\deg R = d$, và
$$ E(R) = d\,\pi . $$ {#eq:jhol-rational-energy}
:::

Chương trình tính năng lượng này mà không dùng công thức. Một đường cong trong $\mathbb{C}P^n$ được cho bởi $u = [u_0 : \dots : u_n]$, và diện tích Fubini-Study của một hình vuông nhỏ là tổng của các $|u_iu_j' - u_ju_i'|^2$ với $j < i$, chia cho $|u|^4$. Với ba ánh xạ hữu tỉ có các bậc $3$, $2$ và $3$, phép kiểm tra tìm được $d\pi$ với sai số đến $10^{-6}$.

```go file=examples/G16/curves/curves.go region=energy
// Density is the Fubini-Study area of the curve [u] in the projective space, for a unit of area of the variable z.
func Density(u Curve, z complex128) float64 {
    f, df := u(z)
    sum := 0.0
    for i := range f {
        for j := 0; j < i; j++ {
            sum += norm2([]complex128{f[i]*df[j] - f[j]*df[i]})
        }
    }
    return sum / (norm2(f) * norm2(f))
}

// Energy integrates the density over the ring e^a < |z| < e^b, with the variable log|z| for the radius.
func Energy(u Curve, a, b float64) float64 {
    density := func(z complex128) float64 { return Density(u, z) }
    return simpson(a, b, steps, func(s float64) float64 {
        r := math.Exp(s)
        return r * r * circle(r, density)
    })
}
```

::: check chk:jhol-equation
1. Với những số $a$ và $b$ nào thì $u(\zeta) = a\zeta + b\bar\zeta$ là một đường cong $J_0$-chỉnh hình trong $\mathbb{C}$? Tính $E(u)$ và $\int u^*\omega_0$ trên đĩa đơn vị.
2. Cho $u$ là một đường cong $J$-chỉnh hình đóng với một $J$ tương thích. Năng lượng của $u \circ \varphi$ là bao nhiêu với một ánh xạ chỉnh hình $\varphi$ có bậc $d$ giữa các mặt Riemann đóng liên thông?
3. Có một $J$-mặt cầu khác hằng nào trong phân thớ đối tiếp xúc $T^*Q$ với một cấu trúc $J$ bị $\omega$ thuần hóa không?
:::

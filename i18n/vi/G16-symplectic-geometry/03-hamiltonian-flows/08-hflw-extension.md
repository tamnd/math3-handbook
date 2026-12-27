---
title: "Mở rộng các phép đẳng luân"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/08-hflw-extension.md
source_hash: "8db2178a"
translator: agent
reviewed_by: ""
---

Nhiều khi ta chỉ biết một chuyển động symplectic trên một mảnh nhỏ $K$ của $M$. Ta có thể dời cả đa tạp sao cho $K$ di chuyển như ta muốn không? Với các chuyển động của các đa tạp trơn không có dạng, câu trả lời là có, nhờ nhân trường với một hàm cắt. Một hàm cắt phá hỏng tính chất $i_X\omega$ đóng. Nhưng ta có thể nhân hàm cắt vào hàm Hamilton thay cho trường.

::: theorem thm:hflw-extension (Mở rộng một phép đẳng luân) {lean="none: Mathlib has no flows on manifolds with compact support and no symplectic manifolds"}
Cho $K$ là một tập con compact của một đa tạp symplectic $(M, \omega)$, và cho $U$ là một lân cận mở của $K$. Cho $\varphi \colon [0, 1] \times U \to M$ trơn, cho mỗi $\varphi_t$ là một phép nhúng symplectic, và cho $\varphi_0$ là phép bao hàm. Cho $X_t$ là trường trên $\varphi_t(U)$ với $\partial_t\varphi_t = X_t \circ \varphi_t$. Nếu $i_{X_t}\omega$ khớp trên $\varphi_t(U)$ với mỗi $t$, thì có một hàm Hamilton $H$ có giá compact trong $M$ và một lân cận mở $V \subseteq U$ của $K$ sao cho
$$ \varphi_H^t(x) = \varphi_t(x) \qquad (0 \le t \le 1,\; x \in V) . $$ {#eq:hflw-extension}
:::

::: proof
*Tập di động.* Cho $\Phi(t, x) = (t, \varphi_t(x))$. Ánh xạ này từ $[0, 1] \times U$ đến $[0, 1] \times M$ là đơn ánh, và vi phân của nó khả nghịch tại mỗi điểm. Vậy nó là một vi phôi lên một tập con mở $W$ của $[0, 1] \times M$. Tập $C = \Phi([0, 1] \times K)$ là compact.

*Hàm trên tập di động.* Các dạng $\alpha_t = \varphi_t^*(i_{X_t}\omega)$ trên $U$ là khớp và trơn theo $(t, x)$. Theo @lem:hflw-primitive có các hàm $G_t$ trên $U$ với $dG_t = \alpha_t$, trơn theo $(t, x)$. Cho $\tilde H(t, \varphi_t(x)) = G_t(x)$. Đây là một hàm trơn trên $W$, và $d\tilde H_t = i_{X_t}\omega$ trên $\varphi_t(U)$.

*Hàm cắt.* Chọn một tập mở $W' \subseteq W$ chứa $C$ và có bao đóng compact trong $W$. Có một tập mở $O$ trong $\mathbb{R} \times M$ với bao đóng compact, chứa bao đóng của $W'$ và cắt $[0, 1] \times M$ theo một tập có bao đóng nằm trong $W$. Theo @prop:pou-cutoff trên đa tạp $\mathbb{R} \times M$, có một hàm trơn với các giá trị trong $[0, 1]$ bằng $1$ trên bao đóng của $W'$ và có giá trong $O$. Cho $\chi$ là thu hẹp của nó trên $[0, 1] \times M$. Nó bằng $1$ trên $W'$ và có giá compact trong $W$. Cho $H = \chi\tilde H$ trên $W$ và $H = 0$ bên ngoài $W$. Hàm này trơn và có giá compact.

*Dòng.* Tập mở $\Phi^{-1}(W')$ chứa $[0, 1] \times K$. Khoảng này compact, nên có một tập mở $V \supseteq K$ trong $U$ với $[0, 1] \times V \subseteq \Phi^{-1}(W')$. Với $x \in V$, đường cong $t \mapsto \varphi_t(x)$ ở lại trong tập mà $\chi = 1$. Ở đó $X_{H_t} = X_t$, nên đường cong là nghiệm của phương trình $y' = X_{H_t}(y)$. Nghiệm với giá trị ban đầu $x$ là duy nhất, và đây là @eq:hflw-extension.
:::

Hàm cắt phải sống trên tập di động $W \subseteq [0, 1] \times M$, vì $\tilde H_t$ chỉ được xác định trên $\varphi_t(U)$. @fig:hflw-cutoff cho thấy một ví dụ trong đó một hàm cắt dùng được cho mọi thời điểm. Một đĩa trong mặt phẳng di chuyển theo các phép tịnh tiến $z \mapsto z + (3t, 0)$, với hàm $3p$. Các quỹ đạo của hàm có hàm cắt đi theo đĩa, quay đầu, rồi trở về ở bên ngoài. Vậy diện tích mà đĩa đẩy đi chảy vòng quanh nó.

::: figure fig:hflw-cutoff {fig=g16-hflw-cutoff width=0.95}
Mở rộng phép tịnh tiến của một đĩa $K$. Ba đĩa là $\varphi_t(K)$ tại $t = 0, \frac12, 1$. (a) Hàm $\chi$ bằng $1$ bên trong đường cong trong và bằng $0$ bên ngoài đường cong ngoài. (b) Các mức của $H = 3\chi p$ với các chiều của dòng. Bên trong đường cong trong, các mức là các đường thẳng nằm ngang.
:::

::: pitfall pit:hflw-exact (Cần có tính khớp)
Cho $M = \mathbb{R}/\mathbb{Z} \times \mathbb{R}$ với $\omega = dq \wedge dp$, và cho $K$ là đường tròn $p = 0$. Các ánh xạ $\varphi_t(q, p) = (q, p + t)$ là symplectic, và $i_{X_t}\omega = -dq$ đóng nhưng không khớp. Không hàm Hamilton $H$ nào có giá compact mà có $\varphi_H^1(K) = \{ p = 1 \}$. Thật vậy, tích phân của dạng $p\,dq$ trên $\varphi_H^t(K)$ có đạo hàm $-\int_K (\varphi_H^t)^*dH_t = 0$, nhưng nó là $0$ với $K$ và là $1$ với đường tròn $p = 1$.
:::

Nếu có thể chọn $U$ với $H^1(U) = 0$, chẳng hạn là một hình cầu, thì điều kiện luôn thỏa mãn. Điều này cho kết quả sau.

::: corollary cor:hflw-ball-isotopy (Các hình cầu nhúng trong ℝ^{2n}) {lean="none: Mathlib has no flows on manifolds with compact support and no symplectic manifolds"}
Cho $B \subset \mathbb{R}^{2n}$ là một hình cầu đóng có tâm $0$. Cho $\varphi$ và $\psi$ là các phép nhúng symplectic của một lân cận của $B$ vào $(\mathbb{R}^{2n}, \omega_0)$. Khi đó có một hàm Hamilton $H$ có giá compact sao cho $\varphi_H \circ \varphi = \psi$ trên một lân cận của $B$.
:::

::: proof
Chỉ cần tìm với mỗi $\varphi$ một hàm Hamilton $H$ có giá compact sao cho $\varphi_H = \varphi$ ở gần $B$. Vì khi đó $\varphi_F = \psi$ ở gần $B$ với một $F$ nào đó, và $\varphi_F \circ \varphi_H^{-1}$ là ánh xạ mà ta muốn, theo @prop:hflw-group-rules.

Cho $\varphi$ được xác định trên một hình cầu mở $U$ có tâm $0$ chứa $B$. Cho $a = \varphi(0)$ và $A = d\varphi_0 \in \operatorname{Sp}(2n)$, và cho $\kappa(z) = A^{-1}(\varphi(z) - a)$. Vậy $\kappa(0) = 0$ và $d\kappa_0 = I$. Với $0 \le t \le 1$ và $z \in U$ cho
$$ \kappa_t(z) = \int_0^1 d\kappa_{utz}(z)\,du . $$ {#eq:hflw-alexander}
Ánh xạ này trơn theo $(t, z)$. Với $t > 0$ nó là $\frac1t\kappa(tz)$, theo định lý cơ bản của giải tích, và $\kappa_0 = \mathrm{id}$. Với $t > 0$ ánh xạ $\kappa_t$ là đơn ánh, và vi phân của nó tại $z$ là $d\kappa_{tz} \in \operatorname{Sp}(2n)$. Vậy mỗi $\kappa_t$ là một phép nhúng symplectic.

Nhóm $\operatorname{Sp}(2n)$ là một đa tạp liên thông (@thm:slin-pi1), nên trong nó có một đường trơn $A_t$ từ $A_0 = I$ đến $A_1 = A$. Bây giờ cho
$$ \varphi_t(z) = ta + A_t\kappa_t(z) . $$
Đây là các phép nhúng symplectic của $U$, với $\varphi_0(z) = z$ và $\varphi_1 = \varphi$. Tập $\varphi_t(U)$ vi phôi với một hình cầu, nên dạng đóng $i_{X_t}\omega_0$ khớp trên nó (@thm:drc-poincare-lemma). Định lý cho $H$.
:::

Công thức $\frac1t\kappa(tz)$ nhìn $\kappa$ qua một thấu kính, vì ở gần $0$ một ánh xạ trơn trông như tuyến tính. Bước này thường được gọi là thủ thuật Alexander. @fig:hflw-alexander cho thấy nó với một ánh xạ của mặt phẳng.

::: figure fig:hflw-alexander {fig=g16-hflw-alexander width=0.98}
Các ánh xạ $\frac1t\varphi(tz)$ của $\varphi(q, p) = (q + \frac12P, P)$ với $P = p + \frac12q^2$, tại bốn giá trị của $t$. Mỗi hình cho thấy ảnh của đĩa đơn vị cùng với các đường tròn và các tia của nó. Cả bốn ảnh có diện tích $\pi$. Tại $t = 0$ ánh xạ là ánh xạ tuyến tính $d\varphi_0$.
:::

::: example ex:hflw-computed-extension (Một phép mở rộng bằng chương trình)
Với ánh xạ $\varphi$ của @fig:hflw-alexander có một đường ngắn hơn từ ánh xạ đồng nhất. Đó là $\varphi_t(q, p) = (q + \frac t2P, P)$ với $P = p + \frac t2q^2$. Đây là một tích của các dòng của $\frac14p^2$ và $-\frac16q^3$, nên @prop:hflw-group-rules cho hàm
$$ \tilde H_t(q, p) = \tfrac14p^2 - \tfrac16\bigl( q - \tfrac t2p \bigr)^3 . $$
Chương trình nhân nó với một hàm cắt bằng $1$ trên $\varphi_t(\{ |z| \le 1.2 \})$ và bằng $0$ bên ngoài $\varphi_t(\{ |z| \le 1.8 \})$.

```go file=examples/G16/flows/flows.go region=extension
// Extended is the function of the shears times a cutoff on the moving disc.
// The cutoff is 1 for |z| <= 1.2 and 0 for |z| >= 1.8, where phi_t(z) = w.
func Extended(t float64, w Point) float64 {
    q := w[0] - t*w[1]/2
    p := w[1] - t*q*q/2
    chi := Smooth((1.8 - math.Hypot(q, p)) / 0.6)
    return chi * (w[1]*w[1]/4 - q*q*q/6)
}
```

Ta đi theo trường của hàm này bằng tính toán số trong một đơn vị thời gian. Với các điểm có $|z| \le 1.15$ trong phép thử, kết quả là $\varphi(z)$ với sai số đến $10^{-8}$, và các điểm ở xa không di chuyển.
:::

Vậy trong $\mathbb{R}^{2n}$ mọi phép nhúng symplectic của một hình cầu đóng là như nhau, sai khác một dòng Hamilton có giá compact. Hệ quả không nói những tập nào chứa một hình cầu như vậy. Một hình cầu có bán kính $R$ không có phép nhúng symplectic nào vào hình trụ $\{ |z_1| < r \}$ nếu $r < R$, dù thể tích của hình trụ là vô hạn. Đây là định lý Gromov, và Chương 10 chứng minh nó.

::: check chk:hflw-extension
1. Cho $K$ là đĩa đơn vị đóng trong $\mathbb{R}^2$, và cho $\varphi_t$ là phép quay ngược chiều kim đồng hồ một góc $2\pi t$. Tìm $H$ như trong @thm:hflw-extension. $\varphi_H$ có là ánh xạ đồng nhất không?
2. Cho $K$ là một tập hữu hạn. Chứng tỏ rằng điều kiện trên $i_{X_t}\omega$ thỏa mãn nếu $U$ là một hợp của các hình cầu nhỏ rời nhau.
3. Trong tọa độ cực, cho $\psi$ gửi $(|z|^2, \theta)$ tới $(5 - |z|^2, -\theta)$ trên hình vành khăn $1 \le |z| \le 2$. Chứng tỏ rằng $\psi$ giữ nguyên diện tích, và không dòng Hamilton nào có giá compact mà có $\varphi_H = \psi$ trên hình vành khăn.
:::

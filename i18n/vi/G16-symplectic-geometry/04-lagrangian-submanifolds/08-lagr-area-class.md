---
title: "Diện tích của các đĩa"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/08-lagr-area-class.md
source_hash: "7fd4c602"
translator: agent
reviewed_by: ""
---

Nếu một đa tạp con Lagrange của $\mathbb{R}^{2n}$ không khớp, ta có thể đo xem nó cách tính khớp bao xa. Phép đo này cho một lớp trong $H^1(L)$. Các không gian tiếp xúc cho một lớp thứ hai. Hai lớp này cùng nhau phân biệt được một số mặt xuyến có các lân cận trông như nhau.

## Hai lớp

Cho $L$ là một đa tạp con Lagrange của $\mathbb{R}^{2n}$. Dạng $-\lambda$ đóng trên $L$. Lớp $[-\lambda|_L] \in H^1(L)$ của nó là *lớp diện tích* của $L$. Cái tên đến từ các đĩa. Cho $D$ là đĩa đơn vị đóng, và cho $u \colon D \to \mathbb{R}^{2n}$ là một ánh xạ trơn với $u(\partial D) \subset L$. Cho vòng biên $\gamma = u|_{\partial D}$ chiều ngược chiều kim đồng hồ. Khi đó
$$ \int_\gamma -\lambda = \int_D u^*(-d\lambda) = \int_D u^*\omega_0 . $$ {#eq:lagr-area-class}
Vậy lớp diện tích đưa vòng $\gamma$ đến diện tích symplectic của mỗi đĩa mà vòng đó bao. Mỗi vòng trơn trong $L$ bao một đĩa như vậy trong $\mathbb{R}^{2n}$. Đa tạp con $L$ là khớp khi và chỉ khi lớp diện tích của nó là $0$.

Với lớp thứ hai, ta đi theo không gian tiếp xúc dọc theo một vòng $\gamma \colon \mathbb{R}/\mathbb{Z} \to L$. Ánh xạ $t \mapsto T_{\gamma(t)}L$ là một vòng trong [[lagrangian-grassmannian|đa tạp Grassmann Lagrange]] $\Lambda(n)$. Theo @thm:slin-maslov nó có một chỉ số, là bậc của $\rho(T_{\gamma(t)}L)$, trong đó $\rho(u\mathbb{R}^n) = \det(u)^2$ với một ma trận unita $u$.

::: definition def:lagr-maslov-class (Lớp Maslov) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Cho $G \colon L \to S^1$ là ánh xạ $G(x) = \rho(T_xL)$, và cho $\theta$ là góc trên $S^1$. Lớp $\mu_L = [G^*(\frac{1}{2\pi}d\theta)] \in H^1(L)$ là **lớp Maslov** của $L$. Tích phân của nó trên một vòng $\gamma$ là số nguyên $\mu_L(\gamma)$, tức là chỉ số Maslov của vòng các không gian tiếp xúc.
:::

Số $\mu_L(\gamma)$ chỉ phụ thuộc vào lớp đồng luân của $\gamma$, vì chỉ số là một bậc. Với một $L$ đã định hướng nó là chẵn, vì khi đó $\det u$ là một hàm liên tục trên $L$ nếu ta dùng các cơ sở trực chuẩn dương. Arnold mô tả lớp này theo cách đó vào năm 1967 [@arnold1967].

::: example ex:lagr-torus-classes (Hai lớp của một xuyến tích)
Tại một điểm $z$ của $T(a_1, \dots, a_n)$, không gian tiếp xúc là tổng của các đường thẳng $iz_k\mathbb{R}$. Vậy ta có thể lấy ma trận đường chéo $u$ với các phần tử $iz_k/|z_k|$, và
$$ \rho(T_zL) = \prod_{k=1}^n \Bigl( \frac{iz_k}{|z_k|} \Bigr)^2 = (-1)^n \prod_{k=1}^n \frac{z_k^2}{|z_k|^2} . $$
Cho $e_j$ là vòng mà trên đó $z_j$ chạy quanh đường tròn của nó một lần ngược chiều kim đồng hồ, còn các tọa độ khác thì cố định. Nó bao một đĩa có diện tích $a_j$ trong mặt phẳng của $z_j$. Dọc theo $e_j$ một nhân tử $e^{4\pi it}$ thay đổi, nên chỉ số Maslov là $2$. Điều này phù hợp với quy tắc thứ ba trong @prop:slin-maslov-rules, vì vòng $e^{2\pi it}$ trong $\operatorname{Sp}(2)$ có chỉ số $1$. Trên $T(1, 1)$ các vòng $e_1$ và $e_2$ đều có diện tích $1$ và chỉ số $2$. Vòng $e_1 - e_2$ có diện tích $0$ và chỉ số $0$.
:::

@fig:lagr-torus-discs cho thấy các đĩa. Chương trình sau đây tính cả hai số cho một vòng trong mặt phẳng được cho bởi nhiều điểm. Diện tích là một tổng các tam giác từ $0$, và $\rho$ là bình phương của vectơ tiếp xúc đơn vị.

```go file=examples/G16/lagrangian/lagrangian.go region=loop
// AreaAndIndex takes the points of a closed curve in the plane. It returns
// the integral of -p dq and the Maslov index.
func AreaAndIndex(z []complex128) (area float64, index int) {
    n, turn := len(z), 0.0
    for k := range z {
        a, b, c := z[k], z[(k+1)%n], z[(k+2)%n]
        area += imag(cmplx.Conj(a)*b) / 2
        u, v := b-a, c-b
        turn += cmplx.Phase((v * v) / (u * u))
    }
    return area, int(math.Round(turn / (2 * math.Pi)))
}
```

::: figure fig:lagr-torus-discs {fig=g16-lagr-torus-discs width=0.95}
Xuyến $T(a, b)$ với $a = 1$ và $b = 2$, dưới dạng một đường tròn trong mỗi mặt phẳng của hai mặt phẳng tọa độ. (a) Vòng $e_1$ trong mặt phẳng của $z_1$ bao một đĩa có diện tích $1$. Tiếp tuyến được vẽ tại tám điểm. (b) Vòng $e_2$ trong mặt phẳng của $z_2$ bao một đĩa có diện tích $2$. Trong cả hai mặt phẳng, tiếp tuyến quay hai nửa vòng trong khi điểm chạy quanh một lần, và mỗi nửa vòng được tính là $1$ trong chỉ số Maslov.
:::

## Những xuyến nào tương đương với nhau?

::: proposition prop:lagr-product-tori (Các xuyến tích trong số chiều bốn) {lean="none: Mathlib has no symplectomorphisms"}
Cho $\varphi$ là một vi phôi symplectic của $\mathbb{R}^4$ biến $T(a, b)$ thành toàn bộ $T(a', b')$. Khi đó $|a - b| = |a' - b'|$, và với $d$ là số này, hiệu $a' - a$ là một bội nguyên của $d$. Nói riêng, $a = b$ kéo theo $a = b = a' = b'$.
:::

::: proof
*Ánh xạ $\varphi$ giữ nguyên cả hai số của một vòng.* Cho $\gamma$ là một vòng trong $L = T(a, b)$, và cho $L' = T(a', b')$. Dạng $\varphi^*\lambda - \lambda$ đóng trên $\mathbb{R}^4$, nên nó khớp theo @thm:drc-poincare-lemma. Do đó $\int_{\varphi \circ \gamma}\lambda = \int_\gamma\varphi^*\lambda = \int_\gamma\lambda$, và các diện tích bằng nhau. Với chỉ số, cho $P(t) = d\varphi_{\gamma(t)}$, một vòng trong $\operatorname{Sp}(4)$. Khi đó $T_{\varphi(\gamma(t))}L' = P(t)\,T_{\gamma(t)}L$. Vòng $\gamma$ co rút được trong $\mathbb{R}^4$, nên $P$ co rút được trong $\operatorname{Sp}(4)$ và $\mu(P) = 0$. Theo @prop:slin-maslov-rules, hai vòng các không gian tiếp xúc có cùng chỉ số.

*Ma trận trên các vòng.* Nhóm $\pi_1(L) \cong \mathbb{Z}^2$ có cơ sở $e_1, e_2$, và $\pi_1(L')$ có cơ sở $e_1', e_2'$. Ánh xạ $\varphi \colon L \to L'$ là một vi phôi. Vậy $\varphi_*e_1 = ke_1' + le_2'$ và $\varphi_*e_2 = re_1' + se_2'$ với $ks - lr = \pm1$. Mọi vòng cơ sở có chỉ số $2$. Vậy $2k + 2l = 2$ và $2r + 2s = 2$, tức là $l = 1 - k$ và $s = 1 - r$. Định thức trở thành $k(1 - r) - (1 - k)r = k - r$, nên $k - r = \pm1$.

*Các diện tích.* Ta có $a = ka' + (1 - k)b'$ và $b = ra' + (1 - r)b'$. Hiệu là $a - b = (k - r)(a' - b') = \pm(a' - b')$. Đây là khẳng định thứ nhất. Hơn nữa $a' - a = (1 - k)(a' - b')$ là một bội nguyên của $a' - b'$. Nếu $a = b$, thì $a' = b'$ và $a' = a$.
:::

Vậy $T(1, 1)$, $T(2, 2)$ và $T(1, 2)$ là ba xuyến khác nhau, mặc dù theo @thm:lagr-weinstein chúng có cùng các lân cận. Mệnh đề không nói liệu có một vi phôi symplectic biến $T(1, 2)$ thành $T(2, 3)$ hay không, vì hai lớp cho phép điều đó. Chekanov đưa ra câu trả lời đầy đủ trong mọi số chiều [@chekanov1996], và ta phát biểu nó. Với $a = (a_1, \dots, a_n)$ cho $m$ là số nhỏ nhất trong các $a_j$. Một vi phôi symplectic của $\mathbb{R}^{2n}$ biến $T(a)$ thành $T(a')$ khi và chỉ khi ba dữ kiện trùng nhau: số $m$, số lần nó xuất hiện trong các $a_j$, và nhóm con của $\mathbb{R}$ mà các hiệu $a_j - m$ sinh ra. Vậy $T(1, 2)$ và $T(2, 3)$ khác nhau. Nhưng $T(1, 2, 2)$ và $T(1, 2, 3)$ tương đương với nhau, mặc dù các diện tích của xuyến này không là một hoán vị của các diện tích của xuyến kia.

Số $2$ trong ví dụ không phải là ngẫu nhiên. Audin hỏi liệu mỗi xuyến Lagrange trong $\mathbb{C}^n$ có một vòng với chỉ số Maslov $2$ hay không. Cieliebak và Mohnke chứng minh rằng có [@cieliebakmohnke2018]. Ta chỉ phát biểu điều này.

## Một đường tròn lớn và một đường tròn nhỏ hơn

Trên mặt cầu $S^2$ với dạng diện tích $\sigma$ có tổng diện tích $4\pi$, diện tích của các đĩa quyết định những đường tròn nào có thể được dời khỏi chính nó. Một *xích đạo* là một đường tròn lớn, chẳng hạn $\{ h = 0 \}$ với độ cao $h$.

::: proposition prop:lagr-equator (Một xích đạo gặp các ảnh của nó) {lean="none: Mathlib has no area forms on manifolds"}
1. Cho $E \subset S^2$ là một xích đạo, và cho $\varphi$ là một vi phôi của $S^2$ với $\varphi^*\sigma = \sigma$ hoặc $\varphi^*\sigma = -\sigma$. Khi đó $\varphi(E) \cap E \ne \emptyset$.
2. Cho $C$ là đường tròn $\{ h = c \}$ với $0 < |c| < 1$. Có một $\varphi \in \operatorname{Ham}(S^2)$ với $\varphi(C) \cap C = \emptyset$.
:::

::: proof
1. Xích đạo chia mặt cầu thành hai nửa mặt cầu mở $B_1$ và $B_2$ có diện tích $2\pi$. Giả sử $\varphi(E) \cap E = \emptyset$. Vì $\varphi(E)$ liên thông, nó nằm trong một nửa mặt cầu, chẳng hạn trong $B_1$. Cho $D = B_2 \cup E$ là nửa mặt cầu đóng kia. Nó không gặp $\varphi(E)$, nên nó nằm trong hợp của hai tập mở rời nhau $\varphi(B_1)$ và $\varphi(B_2)$. Vì $D$ liên thông, $D \subseteq \varphi(B)$ với một trong hai nửa mặt cầu $B$. Tập $\varphi(B) \setminus D$ là mở, và diện tích của nó là $2\pi - 2\pi = 0$. Vậy nó rỗng, và $D = \varphi(B)$ vừa mở vừa đóng trong $S^2$. Điều này mâu thuẫn với tính liên thông của $S^2$.

2. Cho $\varphi$ là phép quay một góc $\pi$ quanh một trục nằm ngang. Nó biến $\{ h = c \}$ thành $\{ h = -c \}$. Theo @ex:hflw-sphere-height, áp dụng cho trục nằm ngang $e_1$, nó là ánh xạ $\varphi_H$ với hàm $H(u) = \pi u_1$.
:::

Chứng minh so sánh diện tích của các đĩa trọn vẹn. Đường tròn $\{ h = c \}$ bao các đĩa có diện tích $2\pi(1 - c)$ và $2\pi(1 + c)$, và đĩa nhỏ hơn có đủ chỗ trong đĩa lớn hơn. @fig:lagr-equator cho thấy một xích đạo và một ảnh. Mỗi đường cong đóng trơn chia đôi diện tích là một ảnh như vậy, điều mà ta phát biểu mà không chứng minh.

::: figure fig:lagr-equator {fig=g16-lagr-equator width=0.95}
Các đường tròn trên mặt cầu. (a) Một xích đạo $E$ và ảnh $\varphi(E)$ của nó dưới một ánh xạ giữ nguyên diện tích. Hai miền tô nền nằm giữa hai đường cong có cùng diện tích, một miền ở trên $E$ và một miền ở dưới. (b) Đường tròn ở độ cao $\frac12$ và ảnh của nó dưới phép quay một góc $\pi$ quanh một trục nằm ngang. Chúng không gặp nhau.
:::

Trong các số chiều cao hơn, một lập luận bằng diện tích là không đủ, và ta cần đồng điều Floer cho các đa tạp con Lagrange, vốn có trong G36.

::: check chk:lagr-area-class
1. Tính lớp diện tích và lớp Maslov của một đường tròn bán kính $r$ trong mặt phẳng trên một vòng chạy quanh ba lần theo chiều kim đồng hồ.
2. Tìm chỉ số Maslov của hình số tám trong @ex:lagr-figure-eight.
3. Một vi phôi symplectic của $\mathbb{R}^4$ có thể biến $T(1, 3)$ thành $T(2, 4)$ không? Bạn cần kết quả nào trong hai kết quả?
4. Chứng minh của phần thứ nhất trong @prop:lagr-equator thất bại ở đâu đối với đường tròn $\{ h = c \}$ với $c \ne 0$?
:::

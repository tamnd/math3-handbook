---
title: "Các ví dụ"
source: content/G16-symplectic-geometry/06-reduction/05-redu-examples.md
source_hash: "94f1371d"
translator: agent
reviewed_by: ""
---

Ta rút gọn các không gian ma trận, một phân thớ đối tiếp xúc và một tích của các mặt cầu. Trường hợp cuối cho không gian mọi đa giác trong không gian có các độ dài cạnh cho trước.

## Các đa tạp Grassmann

::: example ex:redu-grassmannian (Các mặt phẳng như một không gian rút gọn)
Cho $k \le n$. Nhóm $U(k)$ tác động lên không gian $\mathbb{C}^{n \times k}$ các ma trận cỡ $n \times k$ bởi $g \cdot Z = Zg^{-1}$, với ánh xạ mômen $\mu(Z) = -Z^*Z$ (@ex:momt-unitary). Tác động đối phụ hợp là phép liên hợp của các ma trận Hermite, nên $-I$ là một giá trị trung tâm. Mức của nó là $\{ Z : Z^*Z = I \}$, tập các ma trận có các cột trực chuẩn. Nếu $Zg^{-1} = Z$, thì phép nhân với $Z^*$ cho $g = I$. Vậy tác động lên mức là tự do. Hai ma trận như vậy có cùng không gian cột khi và chỉ khi chúng nằm trong cùng một quỹ đạo. Vậy không gian rút gọn là tập các $k$-mặt phẳng phức trong $\mathbb{C}^n$, tức là [[grassmannian|đa tạp Grassmann]] $\operatorname{Gr}(k, n)$. Số chiều của nó là $2nk - 2k^2 = 2k(n - k)$. Với $k = 1$ đây là $\mathbb{C}P^{n-1}$ với $\omega_{\mathrm{FS}}$, vì mức là mặt cầu đơn vị.
:::

## Các phân thớ đối tiếp xúc

Cho $G$ tác động lên một đa tạp $Q$. Tác động được nâng lên $T^*Q$ có ánh xạ mômen $\mu_\xi(q, p) = p(\xi_Q(q))$ (@eq:momt-lifted).

::: theorem thm:redu-cotangent (Phép rút gọn của một phân thớ đối tiếp xúc) {lean="none: Mathlib has no symplectic form on a cotangent bundle"}
Cho một nhóm Lie compact $G$ tác động tự do lên $Q$, và cho $\rho \colon Q \to Q/G$ là phép chiếu. Khi đó $T^*Q//G$ vi phôi symplectic với $T^*(Q/G)$ mang dạng chính tắc của nó. Nói chính xác hơn, một đối vectơ $p$ tại $q$ với $\mu(q, p) = 0$ là $p = \bar p \circ d\rho_q$ với đúng một đối vectơ $\bar p$ tại $\rho(q)$. Ánh xạ $\Psi(q, p) = (\rho(q), \bar p)$ từ $\mu^{-1}(0)$ lên $T^*(Q/G)$ cảm sinh vi phôi symplectic này, và nó thỏa mãn
$$ \Psi^*\bar\lambda = \iota^*\lambda $$ {#eq:redu-cotangent}
với các dạng chính tắc bậc một $\lambda$ của $Q$ và $\bar\lambda$ của $Q/G$.
:::

::: proof
Tác động được nâng di chuyển điểm $q$ của $(q, p)$ như $G$ làm trên $Q$, nên nó là tự do. Ta có $\mu(q, p) = 0$ khi và chỉ khi $p$ bằng $0$ trên mọi vectơ $\xi_Q(q)$, tức là trên hạt nhân của $d\rho_q$. Vậy $\bar p$ tồn tại và là duy nhất.

Theo @eq:redu-local-product, ta có thể giả sử $Q = G \times V$ và $\rho(g, v) = v$ ở gần một quỹ đạo. Một đối vectơ của $G \times V$ là một cặp gồm một đối vectơ của $G$ và một đối vectơ $\bar p$ của $V$. Mức $\mu = 0$ gồm các cặp có phần thứ nhất bằng $0$. Vậy nó là $G \times T^*V$, và $\Psi$ là phép chiếu đến $T^*V$. Đây là một phép ngập toàn ánh. Phép nâng của $(g, v) \mapsto (hg, v)$ tác động lên mức bởi $(g, v, \bar p) \mapsto (hg, v, \bar p)$. Vậy các thớ của $\Psi$ là các quỹ đạo của $G$. Cả $\Psi$ và $\pi$ đều là các phép ngập toàn ánh với cùng các thớ, nên theo @cor:sie-characteristic $\Psi$ cảm sinh một vi phôi từ $\mu^{-1}(0)/G$ đến $T^*(Q/G)$.

Cho $\tau$ và $\bar\tau$ là các phép chiếu của hai phân thớ đối tiếp xúc. Khi đó $\bar\tau \circ \Psi = \rho \circ \tau$. Với một vectơ tiếp xúc $a$ của mức tại $(q, p)$
$$ \bar\lambda(d\Psi\,a) = \bar p(d\bar\tau\,d\Psi\,a) = \bar p(d\rho\,d\tau\,a) = p(d\tau\,a) = \lambda(a) . $$
Đây là @eq:redu-cotangent. Ta áp dụng $-d$ cho nó. Dạng mà $-d\bar\lambda$ cho trên thương thỏa mãn @eq:redu-reduced-form, nên nó là dạng rút gọn.
:::

Hai vật của @sec:redu-opening giống như trường hợp $Q = \mathbb{R}^6$ với các phép tịnh tiến, và $Q/G = \mathbb{R}^3$ là không gian các vị trí tương đối. Nhóm này không compact, nhưng cùng chứng minh đó vẫn đúng. Nếu $G$ tác động lên chính nó bởi các phép tịnh tiến trái, thì thương là một điểm, nên $T^*G//G$ là một điểm.

## Các đa giác trong không gian

Cho $l_1, \dots, l_n > 0$, $n \ge 3$. Một đa giác khép kín trong $\mathbb{R}^3$ với các độ dài cạnh này, sai khác các phép tịnh tiến, là một danh sách các vectơ cạnh
$$ u = (u_1, \dots, u_n) , \qquad \lvert u_j\rvert = l_j , \qquad u_1 + \dots + u_n = 0 . $$ {#eq:redu-polygon}
Cho $S_j$ là mặt cầu bán kính $l_j$ quanh gốc tọa độ, với dạng của @ex:momt-so3. Nó là một quỹ đạo đối phụ hợp của $SO(3)$ có diện tích $4\pi l_j$, và ánh xạ mômen của nó là phép bao hàm $S_j \to \mathbb{R}^3$. Các phép quay tác động lên $M = S_1 \times \dots \times S_n$, và ánh xạ mômen là tổng $\mu(u) = u_1 + \dots + u_n$ (@exr:momt-products). Vậy các đa giác khép kín là mức $\mu = 0$. **Không gian các đa giác** là
$$ \operatorname{Pol}(l_1, \dots, l_n) = (S_1 \times \dots \times S_n)//SO(3) , $$ {#eq:redu-polygon-space}
tức là tập các đa giác khép kín với các độ dài cạnh $l_j$, sai khác các phép quay và các phép tịnh tiến.

::: proposition prop:redu-polygon (Các không gian đa giác) {lean="none: Mathlib has no moment maps and no quotient manifolds"}
1. Nhóm $SO(3)$ tác động tự do lên các đa giác khép kín khi và chỉ khi không có đa giác khép kín nào với các cạnh $l_j$ nằm trên một đường thẳng, tức là nếu $\pm l_1 \pm \dots \pm l_n \ne 0$ với mọi cách chọn các dấu. Khi đó $\operatorname{Pol}(l_1, \dots, l_n)$ là một đa tạp symplectic compact có số chiều $2n - 6$, hoặc nó là rỗng.
2. Cho $n = 4$, giả sử không có đa giác khép kín nào nằm trên một đường thẳng, và cho $\operatorname{Pol}$ khác rỗng. Độ dài $d = \lvert u_1 + u_2\rvert$ của đường chéo là một hàm trơn trên nó. Dòng của hàm này tuần hoàn với chu kỳ $2\pi$: nó quay các cạnh $u_1$ và $u_2$ quanh đường chéo với tốc độ $1$. Các giá trị của $d$ lấp đầy khoảng
$$ [a, b] , \quad a = \max(\lvert l_1 - l_2\rvert, \lvert l_3 - l_4\rvert) , \quad b = \min(l_1 + l_2, l_3 + l_4) . $$ {#eq:redu-diagonal-range}
Không gian này vi phôi symplectic với một mặt cầu tròn có diện tích $2\pi(b - a)$.
:::

::: proof
*Phần 1.* Một phép quay $R \ne I$ giữ nguyên mọi $u_j$ khi và chỉ khi mọi $u_j$ nằm trên trục của nó. Vậy một nhóm con ổn định không tầm thường khi và chỉ khi đa giác nằm trên một đường thẳng, và khi đó $\sum \pm l_j = 0$ với các dấu của các cạnh của nó. Ngược lại, các dấu như vậy cho một đa giác trên một đường thẳng. Phần còn lại là @thm:redu-mwm. Mức là một tập con đóng của một không gian compact.

*Phần 2, dòng.* Nếu $d = 0$, thì $u_2 = -u_1$ và $u_4 = -u_3$, nên $l_1 - l_2 + l_3 - l_4 = 0$, điều mà ta đã loại trừ. Vậy $d > 0$ trên mức, và $d$ trơn ở gần mức. Cho $m = u_1 + u_2$. Đây là ánh xạ mômen của các phép quay chỉ của hai nhân tử đầu tiên. Với $w = m/d$ ta có $dd = w \cdot dm$, và dạng này là $\omega(\xi_M, \cdot)$ với trường $\xi_M$ của phép quay $u_1$ và $u_2$ quanh trục cố định $w$. Vậy $X_d$ là
$$ u_1' = w \times u_1 , \quad u_2' = w \times u_2 , \quad u_3' = u_4' = 0 . $$ {#eq:redu-bending}
Dọc theo dòng này $m$ và $w$ không đổi, nên dòng là phép quay quanh $w$ với tốc độ $1$. Vì $d$ bất biến dưới $SO(3)$, dòng của nó đi xuống $\operatorname{Pol}$ theo @prop:redu-dynamics.

*Các giá trị.* Với một độ dài $d > 0$ của đường chéo, có một tam giác với các cạnh $l_1, l_2, d$ và một tam giác với các cạnh $l_3, l_4, d$ khi và chỉ khi $d$ nằm trong $[a, b]$. Ở đây $a > 0$, và $a < b$: nếu $a = b$, thì $l_1 + l_2 = \lvert l_3 - l_4\rvert$ hoặc $l_3 + l_4 = \lvert l_1 - l_2\rvert$, điều mà ta đã loại trừ. Sai khác một phép quay của không gian, mỗi tam giác được xác định bởi các cạnh của nó, và một cặp tam giác được xác định bởi $d$ và góc giữa các mặt phẳng của chúng. Nếu $a < d < b$, thì không tam giác nào dẹt. Vậy các đa giác phía trên $d$ là một quỹ đạo của dòng @eq:redu-bending. Một phép quay giữ nguyên $u_3$ và $u_4$ là $I$, nên chu kỳ trên quỹ đạo này là $2\pi$ chứ không nhỏ hơn. Nếu $d = a$ hoặc $d = b$, thì đúng một trong hai tam giác là dẹt, vì đa giác không nằm trên một đường thẳng. Khi đó việc quay nó không thay đổi gì, và có một điểm $x_a$ phía trên $a$ và một điểm $x_b$ phía trên $b$.

*Các tọa độ.* Vậy $\operatorname{Pol}$ là một mặt compact với một tác động của đường tròn $\mathbb{R}/2\pi\mathbb{Z}$, tự do ngoài các điểm bất động $x_a$ và $x_b$, mà hàm Hamilton của nó là $d$. Theo định lý Darboux đẳng biến của @sec:darb-tubular, có các tọa độ Darboux $z$ ở gần $x_a$ mà trong đó đường tròn tác động tuyến tính. Nó giữ nguyên một tích trong tương thích, nên sau một phép biến đổi symplectic tuyến tính nó tác động bởi các phép quay. Tác động là tự do với $z \ne 0$ và $d$ có cực tiểu tại $x_a$, nên $d = a + \frac12\lvert z\rvert^2$. Theo cùng cách đó $d = b - \frac12\lvert z\rvert^2$ ở gần $x_b$. Lấy một mêtric bất biến là mêtric thông thường trong các tọa độ $z$ ở gần cả hai điểm. Cho $Y$ là gradient của $d$, chia cho bình phương độ dài của nó. Vậy $dd(Y) = 1$, và ở gần hai điểm đó $Y$ hướng theo bán kính. Bắt đầu tại một điểm với $a < d < b$, đi theo dòng của $Y$, và quay một góc $\theta$ của đường tròn. Mỗi mức của $d$ là một quỹ đạo tự do, nên $(\theta, d)$ là các tọa độ trên $\operatorname{Pol}$ trừ $x_a$ và $x_b$. Trong các tọa độ này $\omega(\partial_\theta, Y) = dd(Y) = 1$, nên
$$ \omega = d\theta \wedge dd . $$ {#eq:redu-polygon-form}

*Mặt cầu.* Mặt cầu bán kính $R = \frac12(b - a)$ với dạng của @ex:momt-so3 có cùng mô tả đó. Hàm Hamilton của nó là độ cao cộng với $\frac12(a + b)$, và các kinh tuyến thế chỗ các đường cong của $Y$. Ta đưa điểm có các tọa độ $(\theta, d)$ đến điểm của mặt cầu có cùng các tọa độ đó. Phép này giữ nguyên các dạng. Ở gần một đầu, cả hai không gian đều có tọa độ $z$, giá trị tuyệt đối của nó chỉ phụ thuộc vào $d$, và góc của nó là $\theta$ sai khác một dấu và một hằng số. Vậy ở gần đầu đó ánh xạ là một phép quay $z \mapsto e^{i\gamma}z$, và ở đó nó cũng trơn. Diện tích là $4\pi R = 2\pi(b - a)$.
:::

Dòng của @eq:redu-bending là *dòng uốn* (bending flow). Nó xem đường chéo như một bản lề.

::: example ex:redu-quadrilateral (Một không gian các tứ giác)
Lấy các cạnh $1$, $2$, $2$ và $2.5$ theo thứ tự này. Không cách chọn dấu nào cho $0$, vì $1 \pm 2 \pm 2$ là một số nguyên còn $2.5$ thì không. Tam giác thứ nhất cho phép $1 \le d \le 3$, tam giác thứ hai cho phép $0.5 \le d \le 4.5$. Vậy $d$ lấp đầy $[1, 3]$, và không gian là một mặt cầu có diện tích $4\pi$. Tại $d = 1$ và $d = 3$ tam giác thứ nhất là dẹt. @fig:redu-quadrilateral cho thấy không gian này.

Đường chéo kia $\lvert u_2 + u_3\rvert$ có miền giá trị $[1.5, 3.5]$, từ các tam giác $2, 2, d$ và $2.5, 1, d$. Độ dài của miền giá trị lại là $2$.
:::

::: figure fig:redu-quadrilateral {fig=g16-redu-quadrilateral width=1.0}
(a) Các tứ giác trong không gian với các cạnh $1$, $2$, $2$, $2.5$ và đường chéo $d = 2$. Tam giác của các cạnh $u_1$ và $u_2$ được uốn quanh đường chéo nét đứt theo các góc $0$, $\frac{\pi}{2}$, $\pi$ và $\frac{3\pi}{2}$. (b) Mặt cầu của mọi hình dạng. Độ cao là $d$, và bốn hình dạng là bốn điểm của đường tròn $d = 2$. Tại hai cực, tam giác với các cạnh $1$ và $2$ là dẹt.
:::

Với năm cạnh, không gian có số chiều $4$. Các độ dài của hai đường chéo từ một đỉnh sinh ra các dòng giao hoán ở những chỗ chúng khác $0$. Với năm cạnh bằng nhau, một đường chéo có thể có độ dài $0$. Ta chỉ phát biểu những gì đã biết: không gian này vi phôi với $S^2 \times S^2$ được nổ tại ba điểm, và nó không có tác động symplectic nào của đường tròn [@hausmannknutson2000, Sections 1 to 3]. @sec:redu-cuts giải thích các phép nổ.

::: check chk:redu-examples
1. Không gian rút gọn tại mức $-I$ trong @ex:redu-grassmannian với $k = n$ là gì? Còn với $k > n$ thì sao?
2. Cho $G$ hữu hạn và tự do trên $Q$. @thm:redu-cotangent nói gì?
3. Tìm miền giá trị của $d = \lvert u_1 + u_2\rvert$ và diện tích với các cạnh $3$, $4$, $5$, $5.5$ theo thứ tự này.
:::

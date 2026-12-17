---
title: Định lý Hartman-Grobman cho ánh xạ
source: content/N10-dynamical-systems/02-hartman-grobman/03-hgr-theorem.md
source_hash: "d77d7f05"
translator: agent
reviewed_by: ""
---

Gần một điểm yên ngựa, các quỹ đạo của một ánh xạ cong đi so với các quỹ đạo của phần tuyến tính của nó, như trong @fig:hgr-opening, nhưng kiểu của chúng vẫn giữ nguyên. Mục này chứng minh rằng một phép đồng phôi mang kiểu này sang kiểu kia. Chứng minh theo lập luận ngắn của Pugh [@pugh1969]. Nó làm việc với các ánh xạ xác định trên toàn $\mathbb{R}^n$ khác một ánh xạ tuyến tính bởi một số hạng nhỏ bị chặn, và nó tìm phép liên hợp như điểm bất động của một ánh xạ co.

::: theorem thm:hgr-hartman-grobman (Định lý Hartman-Grobman cho ánh xạ)
Cho $f$ là một ánh xạ $C^1$ từ một tập mở của $\mathbb{R}^n$ vào $\mathbb{R}^n$ có một điểm bất động hyperbolic $p$, và cho $A = Df(p)$. Có các lân cận mở $U$ của $p$ và $V$ của $0$ và một phép đồng phôi $h \colon U \to V$ với $h(p) = 0$ và
$$ h(f(x)) = A \, h(x) \qquad \text{với mọi } x \in U \text{ có } f(x) \in U . $$ {#eq:hgr-conjugacy}
:::

Chứng minh có bốn bước. Thứ nhất, cắt $f$ để nó trở thành một nhiễu nhỏ của $A$ trên toàn $\mathbb{R}^n$. Thứ hai, viết $h = I + u$ và biến @eq:hgr-conjugacy thành một phương trình điểm bất động cho $u$ trong một không gian Banach. Thứ ba, giải nó bằng một ánh xạ co. Thứ tư, chỉ ra bằng tính duy nhất của nghiệm rằng $h$ là một phép đồng phôi.

## Bước 1: phép cắt

Ta dời $p$ về $0$ và viết $f(x) = Ax + F(x)$ với $F(0) = 0$ và $DF(0) = 0$. Cố định hàm $\chi$ trên $[0, \infty)$ với $\chi(s) = 1$ khi $s \le 1$, $\chi(s) = 0$ khi $s \ge 2$ và $\chi(s) = 1 - 3(s - 1)^2 + 2(s - 1)^3$ ở giữa. Hàm này thuộc lớp $C^1$, và $|\chi'| \le \frac32$.

::: proposition prop:hgr-cutoff (Phép cắt)
Với mọi $\delta > 0$ có một $r > 0$ có tính chất sau. Cho $\tilde F(x) = \chi(\lVert x \rVert_2 / r) F(x)$, mở rộng bằng $0$ bên ngoài quả cầu bán kính $2r$. Khi đó $\tilde F = F$ trên quả cầu bán kính $r$, $\tilde F(0) = 0$, và $\tilde F$ bị chặn với hằng số Lipschitz $\delta$ trên $\mathbb{R}^n$.
:::

::: proof
Ở đây ta dùng chuẩn Euclid $\lVert \cdot \rVert_2$. Cho $\eta(r) = \sup \{ \lVert DF(x) \rVert : \lVert x \rVert_2 \le 2r \}$; nó dần tới $0$ khi $r \to 0$ vì $DF$ liên tục và $DF(0) = 0$. Trên quả cầu bán kính $2r$, bất đẳng thức giá trị trung bình cho $\lVert F(x) \rVert_2 \le \eta(r) \lVert x \rVert_2 \le 2r \, \eta(r)$. Theo quy tắc đạo hàm của tích, với $0 < \lVert x \rVert_2 < 2r$,
$$ \lVert D\tilde F(x) \rVert \le \frac{|\chi'|}{r} \lVert F(x) \rVert_2 + \chi \, \lVert DF(x) \rVert \le \frac{3}{2r} \cdot 2r \, \eta(r) + \eta(r) = 4 \eta(r) , $$
và $D\tilde F = 0$ bên ngoài. Vậy $\tilde F$ thuộc lớp $C^1$ với $\lVert D\tilde F \rVert \le 4 \eta(r)$ ở mọi nơi, và bất đẳng thức giá trị trung bình cho hằng số Lipschitz $4 \eta(r)$. Chọn $r$ với $4 \eta(r) \le \delta$. Chặn $\lVert \tilde F \rVert_2 \le 2r \eta(r)$ đúng ở mọi nơi.
:::

Ánh xạ $\tilde f = A + \tilde F$ trùng với $f$ gần $0$ và với $A$ ở xa (@fig:hgr-cutoff). Một chuẩn khác làm thay đổi hằng số Lipschitz nhiều nhất là một hệ số cố định, nên ta có thể đòi hằng số Lipschitz $\delta$ theo chuẩn thích nghi của $A$.

::: figure fig:hgr-cutoff {fig=n10-hgr-cutoff panels=2 width=1.0}
(a) Hàm cắt $\chi$. (b) Tọa độ thứ hai của $f(x, 0) = (x/2, x^2)$ cho ánh xạ $f(x, y) = (x/2, 2y + x^2)$, và của phép cắt $\tilde f$ của nó với $r = 0.5$, trùng với $f$ khi $|x| \le 0.5$ và với phần tuyến tính khi $|x| \ge 1$.
:::

## Bước 2: phương trình cho phép liên hợp

Từ đây trở đi, $A$ là hyperbolic, $\lVert \cdot \rVert$ là một chuẩn thích nghi với hằng số $\lambda < 1$ của @thm:hgr-adapted-norm, và $x_s$ và $x_u$ là các phần của $x$ trong $E^s$ và $E^u$. Cho $C_b$ là không gian các ánh xạ liên tục bị chặn $u \colon \mathbb{R}^n \to \mathbb{R}^n$ với chuẩn $\lVert u \rVert_\infty = \sup_x \lVert u(x) \rVert$. Nó là một không gian Banach theo @thm:nsp-ck-banach, áp dụng cho từng tọa độ.

::: lemma lem:hgr-perturbation-homeomorphism (Nhiễu nhỏ là phép đồng phôi)
Cho $F \colon \mathbb{R}^n \to \mathbb{R}^n$ có hằng số Lipschitz $\delta$ với $\delta \lVert A^{-1} \rVert < 1$. Khi đó $f = A + F$ là một phép đồng phôi của $\mathbb{R}^n$.
:::

::: proof
Phương trình $f(x) = z$ nói rằng $x = A^{-1}(z - F(x))$. Vế phải là một ánh xạ co theo $x$ với hằng số $\lVert A^{-1} \rVert \delta < 1$, nên theo @thm:cmap-banach nó có đúng một nghiệm $x = f^{-1}(z)$. Nếu $x = f^{-1}(z)$ và $x' = f^{-1}(z')$ thì $\lVert x - x' \rVert \le \lVert A^{-1} \rVert (\lVert z - z' \rVert + \delta \lVert x - x' \rVert)$, nên $f^{-1}$ là Lipschitz với hằng số $\lVert A^{-1} \rVert / (1 - \lVert A^{-1} \rVert \delta)$.
:::

Cốt lõi của chứng minh là một phát biểu về hai nhiễu của $A$ cùng lúc.

::: lemma lem:hgr-unique (Liên hợp của các nhiễu)
Có một $\delta_0 > 0$ có tính chất sau. Cho $F$ và $G$ là các ánh xạ liên tục bị chặn của $\mathbb{R}^n$ với hằng số Lipschitz $\delta \le \delta_0$ theo chuẩn thích nghi, và cho $f = A + F$ và $g = A + G$. Khi đó có đúng một $u \in C_b$ sao cho $h = I + u$ thỏa
$$ h \circ f = g \circ h . $$ {#eq:hgr-two-maps}
:::

::: proof
Lấy $\delta_0 > 0$ với $\delta_0 \lVert A^{-1} \rVert < 1$ và $\lambda + \delta_0 < 1$. Theo @lem:hgr-perturbation-homeomorphism, $f$ là một phép đồng phôi. Với $h = I + u$, hai vế của @eq:hgr-two-maps là $Ax + F(x) + u(f(x))$ và $Ax + Au(x) + G(x + u(x))$, nên phương trình nói rằng
$$ A \, u(x) = u(f(x)) + F(x) - G(x + u(x)) . $$
Viết $\Phi(u)(x) = F(x) - G(x + u(x))$, một ánh xạ liên tục bị chặn, và tách phương trình thành các phần của nó trong $E^s$ và $E^u$. Trên $E^u$ ta áp dụng $A^{-1}$; trên $E^s$ ta thay $x$ bởi $f^{-1}(x)$. Phương trình trở thành $u = T(u)$ với
$$ T(u)_s = A \, u_s \circ f^{-1} - \Phi(u)_s \circ f^{-1}, \qquad T(u)_u = A^{-1} \big( u_u \circ f + \Phi(u)_u \big) . $$ {#eq:hgr-operator}
Cả hai phần đều bị chặn và liên tục, nên $T$ ánh xạ $C_b$ vào chính nó. Với $u, v \in C_b$, $\lVert \Phi(u)(x) - \Phi(v)(x) \rVert \le \delta \lVert u(x) - v(x) \rVert$, và các phép chiếu có chuẩn không quá $1$. Vậy @eq:hgr-adapted cho
$$ \lVert T(u)_s - T(v)_s \rVert_\infty \le (\lambda + \delta) \lVert u - v \rVert_\infty , \qquad \lVert T(u)_u - T(v)_u \rVert_\infty \le \lambda (1 + \delta) \lVert u - v \rVert_\infty . $$
Cả hai hằng số đều nhỏ hơn $1$. Vậy $T$ là một ánh xạ co của $C_b$, và @thm:cmap-banach cho đúng một điểm bất động.
:::

## Bước 3: phép liên hợp là một phép đồng phôi

::: proof (của @thm:hgr-hartman-grobman)
Cho $\delta \le \delta_0$, và cho $\tilde f = A + \tilde F$ là phép cắt của @prop:hgr-cutoff, với $\tilde f = f$ trên một quả cầu $W$ tâm $0$. Theo @lem:hgr-unique với $(F, G) = (\tilde F, 0)$, có một $h_1 = I + u_1$ với $h_1 \circ \tilde f = A \circ h_1$. Với $(F, G) = (0, \tilde F)$, có một $h_2 = I + u_2$ với $h_2 \circ A = \tilde f \circ h_2$. Khi đó
$$ (h_1 \circ h_2) \circ A = h_1 \circ \tilde f \circ h_2 = A \circ (h_1 \circ h_2) , $$
và $h_1 \circ h_2 = I + u_2 + u_1 \circ h_2$ là ánh xạ đồng nhất cộng một ánh xạ liên tục bị chặn. Ánh xạ đồng nhất cũng là nghiệm của phương trình này, nên tính duy nhất trong @lem:hgr-unique với $F = G = 0$ cho $h_1 \circ h_2 = I$. Tương tự, $h_2 \circ h_1 \circ \tilde f = h_2 \circ A \circ h_1 = \tilde f \circ h_2 \circ h_1$, và tính duy nhất với $F = G = \tilde F$ cho $h_2 \circ h_1 = I$. Vậy $h = h_1$ là một phép đồng phôi của $\mathbb{R}^n$ với nghịch đảo $h_2$.

Điểm $h(0)$ thỏa $A h(0) = h(\tilde f(0)) = h(0)$, và $A$ không có trị riêng $1$, nên $h(0) = 0$. Cho $U = W$ và $V = h(W)$. Với $x \in U$ ta có $f(x) = \tilde f(x)$, nên $h(f(x)) = A h(x)$.
:::

Định lý nói rằng gần một điểm bất động hyperbolic, ánh xạ là một bản sao của phần tuyến tính của nó, nhìn qua một phép đổi tọa độ liên tục. Vậy các quỹ đạo của $f$ gần $p$ làm điều mà @prop:hgr-splitting nói về các quỹ đạo của $A$. Các điểm có quỹ đạo ở lại gần $p$ và dần tới nó tạo thành ảnh $h^{-1}(E^s \cap V)$, một đa tạp tô pô có số chiều bằng số chiều của $E^s$. Chương 3 chỉ ra rằng nó trơn.

## Tính phép liên hợp

Với $G = 0$, phương trình là tuyến tính theo $u$: $\Phi(u) = F$ không phụ thuộc vào $u$. Các lần lặp $T^k(0)$ là các tổng riêng của hai chuỗi. Khai triển @eq:hgr-operator cho
$$ u_u(x) = \sum_{k \ge 0} A^{-(k+1)} F_u\big(f^k(x)\big), \qquad u_s(x) = -\sum_{k \ge 1} A^{k-1} F_s\big(f^{-k}(x)\big) . $$ {#eq:hgr-series}
Phần không ổn định của $h$ được tính dọc theo quỹ đạo thuận của $x$, và phần ổn định dọc theo quỹ đạo ngược của nó, mỗi phần với các trọng số hình học.

::: algorithm alg:hgr-conjugacy (Phép liên hợp của một điểm yên ngựa phẳng)
1. đầu vào: các nhân tử $|\lambda_s| < 1 < |\lambda_u|$, một ánh xạ bị chặn $F$ có hằng số Lipschitz nhỏ, sao cho $f(z) = (\lambda_s z_0, \lambda_u z_1) + F(z)$; một điểm $z$; một số $n$ các số hạng
2. $u_1 \leftarrow 0$, $w \leftarrow z$, $q \leftarrow 1/\lambda_u$; lặp $n$ lần: $u_1 \leftarrow u_1 + q F_1(w)$, $w \leftarrow f(w)$, $q \leftarrow q / \lambda_u$
3. $u_0 \leftarrow 0$, $w \leftarrow z$, $q \leftarrow 1$; lặp $n$ lần: $w \leftarrow f^{-1}(w)$, tìm bằng phép lặp $w \leftarrow A^{-1}(z' - F(w))$ của @lem:hgr-perturbation-homeomorphism; $u_0 \leftarrow u_0 - q F_0(w)$, $q \leftarrow q \lambda_s$
4. trả về $h(z) = (z_0 + u_0, z_1 + u_1)$, với sai số của $h(f(z)) = A h(z)$ để kiểm tra
:::

```go file=examples/N10/linearize/linearize.go region=conjugacy
var u0, u1 float64
w, q := z, 1/m.Lu
for k := 0; k < n; k++ { // forward orbit: unstable part
    u1 += m.F(w)[1] * q
    w, q = m.Map(w), q/m.Lu
}
w, p := z, 1.0
for k := 1; k <= n; k++ { // backward orbit: stable part
    w = m.Inverse(w)
    u0 -= p * m.F(w)[0]
    p *= m.Ls
}
return Vec{z[0] + u0, z[1] + u1}
```

Các sai số cắt cụt có cỡ $|\lambda_u|^{-n}$ và $|\lambda_s|^n$. Với ánh xạ $f(x, y) = (x/2, 2y + x^2)$, các chuỗi có thể được tính tổng bằng tay. Chỉ thành phần thứ hai của $F$ khác không, và $f^k(x, y)$ có thành phần thứ nhất $x/2^k$, nên
$$ u_u(x, y) = \sum_{k \ge 0} \frac{(x/2^k)^2}{2^{k+1}} = \frac{x^2}{2} \sum_{k \ge 0} 8^{-k} = \frac{4x^2}{7} , $$
và $h(x, y) = (x, y + \frac47 x^2)$. Thật vậy, $h(f(x, y)) = (x/2, 2y + x^2 + \frac17 x^2) = (x/2, 2(y + \frac47 x^2))$. Ở đây hàm $F$ không bị chặn, nhưng chuỗi vẫn hội tụ, và gói `linearize` kiểm tra trường hợp này tới $10^{-12}$. @fig:hgr-conjugacy-grid cho thấy phép liên hợp của một điểm yên ngựa với một nhiễu bị chặn.

::: figure fig:hgr-conjugacy-grid {fig=n10-hgr-conjugacy-grid panels=2 width=1.0}
Phép liên hợp của @alg:hgr-conjugacy cho $f(x, y) = (x/2, 3y) + 0.2 \, \chi(\lVert z \rVert_2) (y^2, x^2)$. (a) Một lưới ô vuông. (b) Ảnh của nó qua $h$. Một đường bị cong ở nơi các quỹ đạo của các điểm của nó đi qua hình tròn bán kính $2$ (nét đứt), bên ngoài hình tròn đó $f$ là tuyến tính. Sai số của $h(f(z)) = A h(z)$ trên lưới nhỏ hơn $10^{-12}$.
:::

::: check chk:hgr-theorem
1. Trong @lem:hgr-unique, vì sao $f$ phải là một phép đồng phôi để $T$ được xác định?
2. Với $f(x, y) = (x/2 + y^2, 2y)$, tính tổng các chuỗi @eq:hgr-series để tìm $h$.
3. Cho $A = \operatorname{diag}(\frac12, 2)$ và $F = 0$. Các nghiệm $h = I + u$ với $u \in C_b$ của $h \circ A = A \circ h$ là gì?
:::

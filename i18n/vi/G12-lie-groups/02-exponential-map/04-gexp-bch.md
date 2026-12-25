---
title: "Công thức Baker, Campbell và Hausdorff"
source: content/G12-lie-groups/02-exponential-map/04-gexp-bch.md
source_hash: "61026f32"
translator: agent
reviewed_by: ""
---

Ta tìm $Z$ với $\exp Z = \exp X \exp Y$. Kế hoạch là đi theo đường cong $\exp(sX) \exp(sY)$ từ $s = 0$ đến $s = 1$. Mục trước biến vận tốc của nó thành một phương trình vi phân cho $Z(s)$ chỉ chứa các móc.

## Một chuẩn hợp với móc

Chọn một chuẩn trên $\mathfrak{g}$ và một hằng số $C > 0$ với
$$ |[X, Y]| \le C \, |X| \, |Y| \qquad \text{với mọi } X, Y \in \mathfrak{g} . $$ {#eq:gexp-norm}
Mỗi chuẩn có một hằng số như vậy, vì móc là song tuyến tính và $\mathfrak{g}$ có số chiều hữu hạn. Chuẩn $C|\cdot|$ có hằng số $1$. Theo @eq:gexp-norm, toán tử $\operatorname{ad} X$ có chuẩn nhiều nhất là $C|X|$.

::: example ex:gexp-constants (Hai hằng số)
1. Trên $\mathfrak{so}(3) \cong \mathbb{R}^3$ với độ dài của các vectơ, $|\mathbf{a} \times \mathbf{b}| \le |\mathbf{a}| \, |\mathbf{b}|$, nên $C = 1$. Có đẳng thức với các vectơ vuông góc, nên không hằng số nào nhỏ hơn dùng được.
2. Cho $\mathfrak{g}$ là một đại số Lie các ma trận với một chuẩn thỏa mãn $|AB| \le |A| |B|$. Khi đó $|AB - BA| \le 2|A||B|$, nên $C = 2$ dùng được. Với chuẩn toán tử trên $M(2, \mathbb{R})$, không hằng số nào nhỏ hơn dùng được. Các ma trận $S = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $D = \operatorname{diag}(1, -1)$ có chuẩn $1$, và $SD - DS = 2\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ có chuẩn $2$.
:::

## Tích phân

Chuỗi
$$ \ell(w) = \frac{\log w}{w - 1} = \sum_{k \ge 0} \frac{(-1)^k (w - 1)^k}{k + 1} $$ {#eq:gexp-ell}
hội tụ với $|w - 1| < 1$. Với $|z| < \ln 2$, ta có $|e^z - 1| \le e^{|z|} - 1 < 1$ và $\log e^z = z$, nên
$$ \ell(e^z) \cdot \frac{e^z - 1}{z} = 1 . $$ {#eq:gexp-inverse-series}
Đó là một đồng nhất thức giữa các chuỗi lũy thừa hội tụ theo $z$, nên nó cũng đúng với một ánh xạ tuyến tính thay cho $z$ nếu chuẩn của ánh xạ nhỏ hơn $\ln 2$. Theo cùng cách, $\log(e^A) = A$ nếu $|A| < \ln 2$, và $e^{\log W} = W$ nếu $|W - 1| < 1$.

::: theorem thm:gexp-bch-integral (Tích dưới dạng một tích phân) {lean="none: phát biểu dùng tích địa phương X * Y của công thức Baker, Campbell và Hausdorff, mà thư viện này chưa định nghĩa"}
Cho $X, Y \in \mathfrak{g}$ với $C(|X| + |Y|) < \ln 2$, và cho $W(s) = e^{s \operatorname{ad} X} e^{s \operatorname{ad} Y}$. Khi đó $|W(s) - 1| < 1$ với $0 \le s \le 1$, và phần tử
$$ X * Y = \int_0^1 \ell\big( W(s) \big) \big( X + e^{s \operatorname{ad} X} Y \big) \, ds $$ {#eq:gexp-bch-integral}
của $\mathfrak{g}$ thỏa mãn $\exp(X * Y) = \exp X \exp Y$.
:::

::: proof
Cho $r = C(|X| + |Y|)$ và $R(s) = X + e^{s \operatorname{ad} X} Y$. Nếu $r = 0$ thì $X = Y = 0$ và mọi thứ bằng $0$. Vậy cho $r > 0$.

*Bước 1: các chuỗi lũy thừa.* Nếu ta khai triển $W(s) - 1$ theo các lũy thừa của $s$ và lấy chuẩn từng số hạng thì tổng nhiều nhất là $e^{r|s|} - 1$. Nó nhỏ hơn $1$ với $|s| < \rho = \frac{\ln 2}{r}$, và $\rho > 1$. Vậy $\ell(W(s))$, $\log W(s)$ và $R(s)$ được cho trên $(-\rho, \rho)$ bởi các chuỗi lũy thừa hội tụ theo $s$, và $Z(s) = \int_0^s \ell(W) R \, d\sigma$ cũng vậy. Ta phải chứng minh rằng $\exp Z(1) = \exp X \exp Y$.

*Bước 2: $s$ nhỏ.* Cho $g(s) = \exp(sX) \exp(sY)$. Theo @eq:gexp-ad, $\operatorname{Ad}(g(s)) = W(s)$. Vận tốc trái của $g$ là $e^{-s \operatorname{ad} Y} X + Y$ theo @lem:gexp-left-velocity, và
$$ W(s) \big( e^{-s \operatorname{ad} Y} X + Y \big) = e^{s \operatorname{ad} X} X + e^{s \operatorname{ad} X} e^{s \operatorname{ad} Y} Y = R(s) , $$ {#eq:gexp-velocity}
vì $[X, X] = [Y, Y] = 0$. Với $s$ nhỏ có một đường cong trơn $Z_1(s)$ trong $\mathfrak{g}$ với $Z_1(0) = 0$ và $\exp Z_1(s) = g(s)$. Khi đó $e^{\operatorname{ad} Z_1} = \operatorname{Ad}(g) = W$, và do đó $\operatorname{ad} Z_1 = \log W$ với $s$ nhỏ. Vận tốc trái của $\exp Z_1$ là $\beta(\operatorname{ad} Z_1) Z_1'$. Áp dụng $W = e^{\operatorname{ad} Z_1}$ vào nó và so sánh với @eq:gexp-velocity. Điều này cho $\frac{e^{\operatorname{ad} Z_1} - 1}{\operatorname{ad} Z_1} \, Z_1' = R$. Theo @eq:gexp-inverse-series, $Z_1' = \ell(W) R = Z'$. Vậy $Z = Z_1$ với $s$ nhỏ.

*Bước 3: mọi $s$.* Theo Bước 2, $\operatorname{ad} Z(s) = \log W(s)$ với $s$ nhỏ. Cả hai vế là các chuỗi lũy thừa theo $s$ hội tụ trên $(-\rho, \rho)$, nên chúng bằng nhau ở đó, và $e^{\operatorname{ad} Z(s)} = W(s)$. Theo định nghĩa của $Z$ và @eq:gexp-inverse-series,
$$ W \beta(\operatorname{ad} Z) Z' = \frac{e^{\operatorname{ad} Z} - 1}{\operatorname{ad} Z} \, \ell(W) R = R . $$
Ở đây $\ell(w) \cdot (w - 1)/\log w = 1$ được dùng như một đồng nhất thức giữa các chuỗi lũy thừa theo $w - 1$. Vậy $\exp Z(s)$ và $g(s)$ có cùng vận tốc trái $W^{-1} R$ trên $(-\rho, \rho)$, và cả hai là $e$ tại $s = 0$. Theo @lem:gexp-left-velocity, chúng bằng nhau. Đặt $s = 1$.
:::

Tích phân chứa $X$, $Y$ và $\operatorname{ad}$, và không chứa điều gì khác của nhóm. Điều kiện là đủ, không phải là cần. Với $\mathfrak{so}(3)$, nó nói rằng tổng của hai góc nhỏ hơn $\ln 2$, tức là $39.7^\circ$. Với các ma trận và chuẩn toán tử, nó là $|X| + |Y| < \frac{1}{2} \ln 2$ (@fig:gexp-domain).

::: figure fig:gexp-domain {fig=g12-gexp-domain width=0.8}
Các chuẩn $(|X|, |Y|)$ mà bài viết chứng minh sự hội tụ: dưới đường thẳng ngoài với một chuẩn có $C = 1$, và dưới đường thẳng trong với một chuẩn có $C = 2$. Đường nét đứt và đường chấm chấm là các cặp mà cận của @thm:gexp-dynkin cho sai số sau bậc $10$ là $0.1$ và $0.01$, với $C = 1$. Điểm được đánh dấu là cặp của @ex:gexp-small-turns.
:::

## Chuỗi Dynkin

Với một từ gồm các chữ cái $X$ và $Y$, cho móc của từ được lồng nhau về bên phải. Vậy $[XYX] = [X, [Y, X]]$, một từ có một chữ cái là móc của chính nó, và $[X^p Y^q]$ ứng với từ có $p$ chữ cái $X$ rồi $q$ chữ cái $Y$.

::: theorem thm:gexp-dynkin (Chuỗi Dynkin) {lean="none: phát biểu dùng tích địa phương X * Y của công thức Baker, Campbell và Hausdorff, mà thư viện này chưa định nghĩa"}
Cho $r = C(|X| + |Y|) < \ln 2$. Khi đó
$$ X * Y = \sum_{k \ge 1} \frac{(-1)^{k - 1}}{k} \sum \frac{[X^{p_1} Y^{q_1} X^{p_2} Y^{q_2} \cdots X^{p_k} Y^{q_k}]}{(p_1 + q_1 + \dots + p_k + q_k) \; p_1! \, q_1! \cdots p_k! \, q_k!} , $$ {#eq:gexp-dynkin}
ở đó tổng bên trong lấy theo các số nguyên $p_i, q_i \ge 0$ với $p_i + q_i \ge 1$. Chuỗi hội tụ tuyệt đối. Cho $Z_n$ là tổng các số hạng của nó có $n$ chữ cái. Khi đó
$$ C \, \Big| X * Y - \sum_{n \le N} Z_n \Big| \le \frac{\pi^2}{6} \Big( \frac{r}{\ln 2} \Big)^{N + 1} . $$ {#eq:gexp-remainder}
:::

::: proof
Khai triển hai thừa số trong @eq:gexp-bch-integral. Thứ nhất,
$$ W(s) - 1 = \sum_{p + q \ge 1} \frac{s^{p + q}}{p! \, q!} (\operatorname{ad} X)^p (\operatorname{ad} Y)^q , \qquad \ell(W) = \sum_{k \ge 1} \frac{(-1)^{k - 1}}{k} (W - 1)^{k - 1} . $$
Thứ hai, $X + e^{s \operatorname{ad} X} Y = \sum_{p + q \ge 1} \frac{s^{p + q - 1}}{p! \, q!} [X^p Y^q]$, vì $[X^p Y^q] = 0$ với $q \ge 2$, và với $q = 0$ và $p \ge 2$. Trong tích, một số hạng có $n$ chữ cái có thừa số $s^{n - 1}$, và $\int_0^1 s^{n - 1} ds = \frac{1}{n}$. Đó là @eq:gexp-dynkin.

Còn phải lấy tổng các chuẩn. Móc của một từ có $a$ chữ cái $X$ và $b$ chữ cái $Y$ có chuẩn nhiều nhất là $C^{a + b - 1} |X|^a |Y|^b$. Vậy $C$ nhân với tổng các chuẩn của các số hạng có $k$ cho trước nhiều nhất là $\frac{1}{k} \int_0^1 (e^{rs} - 1)^k \frac{ds}{s}$. Đặt $u = e^{rs} - 1$. Khi đó $\frac{ds}{s} = \frac{du}{(1 + u) \ln(1 + u)} \le \frac{du}{u}$, vì $(1 + u) \ln(1 + u) \ge u$. Vậy tổng nhiều nhất là $(e^r - 1)^k / k^2$, và $\sum_k \frac{1}{k^2} = \frac{\pi^2}{6}$. Điều này chứng minh sự hội tụ tuyệt đối, và cùng với nó, thứ tự của tổng và tích phân là tùy ý.

Tổng các chuẩn của các số hạng bậc $n$, nhân với $C$, nhiều nhất là $c_n r^n$ với các số $c_n \ge 0$ không phụ thuộc vào $X$, $Y$. Cận ở trên cho $\sum_n c_n x^n \le \frac{\pi^2}{6}$ với mỗi $x < \ln 2$, và do đó với $x = \ln 2$. Với $n \ge N + 1$, ta có $r^n \le (r/\ln 2)^{N + 1} (\ln 2)^n$, và suy ra @eq:gexp-remainder.
:::

Cả hai dạng được gọi là **công thức Baker-Campbell-Hausdorff**. Các phần thuần nhất có bậc thấp nhất là
$$ Z_1 = X + Y , \quad Z_2 = \tfrac{1}{2} [X, Y] , \quad Z_3 = \tfrac{1}{12} \big( [X, [X, Y]] + [Y, [Y, X]] \big) , \quad Z_4 = -\tfrac{1}{24} [Y, [X, [X, Y]]] . $$ {#eq:gexp-low}
@exr:gexp-degree-two và @exr:gexp-degree-four tìm chúng.

::: example ex:gexp-rotation-series (Trở lại hai phép xoay nhỏ)
Trong @ex:gexp-small-turns, các phần là $Z_1 = (0.3, 0.4, 0)$, $Z_2 = (0, 0, 0.06)$ và $Z_3 = (-0.004, -0.003, 0)$, và các tổng riêng có các sai số $0.0602$, $0.00503$ và $0.0000307$. Ở đây $C = 1$ và $|X| + |Y| = 0.7$, còn $\ln 2 = 0.6931$. Vậy điểm này nằm hơi ngoài miền của định lý (@fig:gexp-domain). Chuỗi vẫn hội tụ ở đó: lời giải của @exr:gexp-radius chứng minh điều này bằng một lập luận cho các phép quay. @fig:gexp-bch cho thấy các sai số đến bậc $12$.
:::

::: figure fig:gexp-bch {fig=g12-gexp-bch width=0.9}
Sai số của các tổng riêng của $X * Y$ theo bậc, trên thang lôgarit. Đường cong dưới: các phép xoay góc $0.3$ và $0.4$ radian của @ex:gexp-small-turns. Đường cong trên: hai phép xoay góc $90^\circ$.
:::

## Các chuỗi hữu hạn

Cận $\ln 2$ là không cần thiết nếu các móc dài bằng không. Chương 11 dùng trường hợp này.

::: proposition prop:gexp-nilpotent (Các đại số Lie lũy linh) {lean="none: phát biểu dùng tích địa phương X * Y của công thức Baker, Campbell và Hausdorff, mà thư viện này chưa định nghĩa"}
Cho $\mathfrak{g}$ là một [[nilpotent-lie-algebra|đại số Lie lũy linh]], và cho mọi móc $[X_1, [X_2, \dots, [X_c, X_{c + 1}] \dots ]]$ của $c + 1$ phần tử bằng $0$.

1. $Z_n = 0$ với $n > c$, nên $X * Y = Z_1 + \dots + Z_c$ là một ánh xạ đa thức, và $\exp(X * Y) = \exp X \exp Y$ với mọi $X, Y \in \mathfrak{g}$.
2. Với tích $*$, không gian vectơ $\mathfrak{g}$ là một nhóm Lie, và $\exp \colon (\mathfrak{g}, *) \to G$ là một đồng cấu và là một vi phôi địa phương tại mỗi điểm. Nó là toàn ánh nếu $G$ liên thông.
:::

::: proof
1. Một số hạng của @eq:gexp-dynkin có $n > c$ chữ cái bằng $0$. Cố định $X$ và $Y$, và cho $Z(s) = \sum_{n \le c} s^n Z_n$. Với $s$ nhỏ, định lý cho $\operatorname{ad} Z(s) = \log W(s)$ và $Z' = \ell(W) R$, như trong chứng minh của @thm:gexp-bch-integral. Mọi tích của $c$ ánh xạ $\operatorname{ad} X$ và $\operatorname{ad} Y$ bằng $0$. Vậy $(W - 1)^c = 0$, và $\log W$, $\ell(W)$ và $R$ là các đa thức theo $s$. Hai đa thức bằng nhau với $s$ nhỏ thì bằng nhau với mọi $s$. Vậy Bước 3 của chứng minh đó đúng với mọi $s \in \mathbb{R}$.
2. Các tích $(X * Y) * Z$ và $X * (Y * Z)$ là các đa thức. Với $X$, $Y$, $Z$ nhỏ, chúng nhỏ và có cùng ảnh qua $\exp$, nên chúng bằng nhau. Khi đó các đa thức bằng nhau. Phần tử $0$ là phần tử đơn vị, và $-X$ là nghịch đảo của $X$. Vậy $(\mathfrak{g}, *)$ là một nhóm Lie, và $\exp$ là một đồng cấu theo phần 1. Ánh xạ $\operatorname{ad} X$ lũy linh, và mọi trị riêng của nó bằng $0$. Vậy $\exp$ là một vi phôi địa phương theo @cor:gexp-regular. Ảnh của nó chứa một lân cận của $e$. Theo @lem:lgp-generated, ảnh là $G$ nếu $G$ liên thông.
:::

Với đại số Heisenberg (@eq:gliea-heisenberg), $c = 2$, và $X * Y = X + Y + \frac{1}{2} [X, Y]$ một cách chính xác.

## Đại số Lie xác định nhóm ở gần e

::: definition def:gexp-locally-isomorphic (Các nhóm đẳng cấu địa phương)
Hai nhóm Lie $G$ và $H$ là **các nhóm đẳng cấu địa phương** nếu có một vi phôi $f \colon U \to V$ giữa các lân cận của $e$ trong $G$ và trong $H$, sao cho $f(gh) = f(g) f(h)$ với mọi $g, h \in U$ có $gh \in U$.
:::

::: lean def:gexp-locally-isomorphic
:::

::: corollary cor:gexp-local-group (Đẳng cấu địa phương) {lean="none: chứng minh cần công thức Baker, Campbell và Hausdorff, mà Mathlib không có"}
Hai nhóm Lie đẳng cấu địa phương đúng khi các đại số Lie của chúng đẳng cấu.
:::

::: proof
Cho $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ là một đẳng cấu. Lấy một chuẩn trên $\mathfrak{g}$ và chuyển nó sang $\mathfrak{h}$ bằng $\varphi$, sao cho cả hai có cùng hằng số $C$. Chọn một quả cầu $B'$ quanh $0$ trong $\mathfrak{g}$ nhỏ đến mức các ánh xạ mũ của $G$ trên $B'$ và của $H$ trên $\varphi(B')$ là các vi phôi lên các tập mở. Rồi chọn một quả cầu nhỏ hơn $B$ với $C(|X| + |Y|) < \ln 2$ và $X * Y \in B'$ với $X, Y \in B$. Cho $U = \exp B$ và $f(\exp X) = \exp \varphi(X)$. Giả sử rằng $g = \exp X$, $h = \exp Y$ và $gh = \exp Z$ với $X, Y, Z \in B$. Khi đó $\exp(X * Y) = \exp Z$, và cả $X * Y$ và $Z$ nằm trong $B'$, nên $Z = X * Y$. Chuỗi chỉ có các móc, nên $\varphi(X * Y) = \varphi(X) * \varphi(Y)$, và $f(gh) = f(g) f(h)$.

Đảo lại, cho $f \colon U \to V$ như trong định nghĩa. Khi đó $f(e) = f(e)^2$, nên $f(e) = e$. Với $g \in U$, ta có $f \circ L_g = L_{f(g)} \circ f$ ở gần $e$. Vậy với $\varphi = df_e$, trường $X^L$ trên $U$ liên hệ $f$ với $\varphi(X)^L$. Theo mục 4 của @thm:vff-bracket-jacobi, $\varphi([X, Y]) = [\varphi(X), \varphi(Y)]$, và $\varphi$ là song ánh vì $f$ là một vi phôi.
:::

Vậy $SU(2)$ và $SO(3)$ đẳng cấu địa phương, và $T^n$ và $\mathbb{R}^n$ cũng vậy. Với $n \ge 1$, các nhóm của mỗi cặp không đẳng cấu. Chương 4 hỏi những nhóm nào ứng với một đại số Lie đã cho.

::: check chk:gexp-bch
1. Tính $X * Y$ đến bậc $2$ với $X = tE$ và $Y = tF$ trong $\mathfrak{sl}(2, \mathbb{R})$.
2. Vì sao $Z_4 = 0$ với hai phép quay quanh các trục vuông góc? Dùng @eq:gexp-low và tích có hướng.
3. Một đại số Lie có một chuẩn với $C = 3$. Với những $|X| + |Y|$ nào thì @thm:gexp-dynkin cho sự hội tụ?
:::

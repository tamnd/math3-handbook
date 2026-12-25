---
title: "Các toán tử có miền xác định"
source: content/N12-spectral-theory/01-unbounded-operators/02-ubd-domains.md
source_hash: "c3b2c864"
translator: agent
reviewed_by: ""
---

Đạo hàm $u \mapsto u'$ không xác định trên toàn bộ $L^2(0, 1)$, và có nhiều không gian con hợp lý để định nghĩa nó. Trên các hàm trơn có giá compact trong $(0, 1)$, nó là một toán tử; trên các hàm với $u(0) = 0$, nó là một toán tử khác; trên các hàm với $u(0) = u(1)$, nó là toán tử thứ ba. Mục 1.5 chỉ ra rằng phổ của chúng là toàn mặt phẳng, tập rỗng và $2\pi i \mathbb{Z}$. Vậy không gian con phải là một phần của định nghĩa.

::: definition def:ubd-operator (Toán tử có miền xác định)
Một **toán tử không bị chặn** $A$ trong $\mathcal{H}$ là một không gian con $D(A)$ của $\mathcal{H}$, gọi là miền xác định của nó, cùng với một ánh xạ tuyến tính $A \colon D(A) \to \mathcal{H}$. Hai toán tử bằng nhau khi chúng có cùng miền xác định và trùng nhau trên đó. Toán tử này là một **toán tử có miền xác định trù mật** nếu $D(A)$ trù mật trong $\mathcal{H}$.

Ảnh là $\operatorname{ran} A = \{ A x : x \in D(A) \}$, hạt nhân là $\ker A = \{ x \in D(A) : A x = 0 \}$, và đồ thị là
$$ \Gamma(A) = \{ (x, A x) : x \in D(A) \} \subseteq \mathcal{H} \oplus \mathcal{H} . $$
Một toán tử $B$ mở rộng $A$, viết là $A \subset B$, nếu $D(A) \subseteq D(B)$ và $B x = A x$ với $x \in D(A)$.
:::

Cụm từ “không bị chặn” ở đây có nghĩa là “không nhất thiết bị chặn”: một toán tử bị chặn trên toàn bộ $\mathcal{H}$ là một toán tử không bị chặn theo nghĩa này, với $D(A) = \mathcal{H}$. Từ nay “toán tử” có nghĩa là một toán tử có miền xác định, và một toán tử bị chặn trên toàn bộ $\mathcal{H}$ được viết là $T$, như trong N7. Đồ thị là đồ thị của @def:omap-closed-operator, viết là $\Gamma(A)$ thay cho $\Gamma_A$. Không gian $\mathcal{H} \oplus \mathcal{H}$ là một không gian Hilbert với $\langle (x, y), (x', y') \rangle = \langle x, x' \rangle + \langle y, y' \rangle$, và chuẩn của nó cho cùng các tập đóng như chuẩn của N7.

## Tổng, tích và nghịch đảo

Các toán tử kết hợp với nhau trên không gian con lớn nhất mà công thức có nghĩa:
$$ D(A + B) = D(A) \cap D(B) , \qquad D(AB) = \{ x \in D(B) : B x \in D(A) \} , $$ {#eq:ubd-sum-product}
với $(A + B) x = A x + B x$ và $(AB) x = A(B x)$. Với $z \in \mathbb{C}$, $z - A$ có miền xác định $D(A)$. Nếu $A$ là đơn ánh, nghịch đảo $A^{-1}$ của nó có miền xác định $\operatorname{ran} A$, và $\Gamma(A^{-1})$ là $\Gamma(A)$ với hai tọa độ đổi chỗ cho nhau.

Các quy tắc đại số quen thuộc chỉ đúng khi ta để ý tới các miền xác định, như Mục 1.7 cho thấy.

## Toán tử nhân

Cho $(X, \mu)$ là một không gian độ đo, và cho $g \colon X \to \mathbb{C}$ đo được. Toán tử nhân $M_g$ trong $L^2(X, \mu)$ là
$$ D(M_g) = \{ f \in L^2(X, \mu) : g f \in L^2(X, \mu) \} , \qquad M_g f = g f . $$ {#eq:ubd-multiplication}
Với $g(x) = x$ trên $\mathbb{R}$, đây là toán tử vị trí, bây giờ trên một miền xác định lớn hơn $\mathcal{S}(\mathbb{R})$. N7 đã xét $M_g$ với $g$ bị chặn, xác định trên toàn bộ $L^2$.

::: proposition prop:ubd-multiplication-dense (Toán tử nhân có miền xác định trù mật)
Cho $g \colon X \to \mathbb{C}$ đo được. Khi đó $D(M_g)$ trù mật trong $L^2(X, \mu)$.
:::

::: proof
Đặt $X_n = \{ x : |g(x)| \le n \}$. Với $f \in L^2$, đặt $f_n = f \mathbf{1}_{X_n}$. Khi đó $|g f_n| \le n |f|$, nên $f_n \in D(M_g)$. Các tập $X_n$ tăng tới $X$, vì $g$ nhận các giá trị hữu hạn. Vậy $|f - f_n|^2 = |f|^2 \mathbf{1}_{X \setminus X_n}$ dần tới $0$ tại mọi điểm và không quá $|f|^2$. Theo hội tụ bị trội (@thm:mct-dominated), $\lVert f - f_n \rVert_2 \to 0$.
:::

Với $g(x) = x$ trên $\mathbb{R}$, $D(M_x)$ chứa $\mathcal{S}(\mathbb{R})$ và cả các hàm như $(1 + x^2)^{-1}$, nhưng không chứa $(1 + x^2)^{-1/2}$.

## Đạo hàm trên bốn miền xác định

Ta cần một không gian các hàm trên $[0, 1]$ có đạo hàm trong $L^2$. Các hàm liên tục tuyệt đối (@def:ldiff-absolutely-continuous) là lớp hàm thích hợp. Một hàm phức là liên tục tuyệt đối khi phần thực và phần ảo của nó là như vậy.

::: example ex:ubd-sobolev-interval
Không gian Sobolev $H^1(0, 1)$ là tập các $u \in L^2(0, 1)$ bằng hầu khắp nơi một hàm liên tục tuyệt đối, vẫn gọi là $u$, có đạo hàm $u'$ nằm trong $L^2(0, 1)$. Đại diện liên tục là duy nhất, nên $u(0)$ và $u(1)$ có nghĩa. Theo @thm:ldiff-ftc,
$$ u(x) = u(0) + \int_0^x u'(t) \, dt \qquad (0 \le x \le 1) . $$ {#eq:ubd-ftc}
Đảo lại, với mọi $v \in L^2(0, 1)$ và $c \in \mathbb{C}$, hàm $c + \int_0^x v$ nằm trong $H^1(0, 1)$ với đạo hàm $v$.
:::

Trên $L^2(0, 1)$ ta định nghĩa bốn toán tử, tất cả với $A u = u'$:
$$ \begin{aligned} D(A_c) &= C_c^\infty(0, 1) , & D(A_0) &= \{ u \in H^1(0, 1) : u(0) = 0 \} , \\ D(A_{per}) &= \{ u \in H^1(0, 1) : u(0) = u(1) \} , & D(A_{max}) &= H^1(0, 1) . \end{aligned} $$ {#eq:ubd-four-domains}
Ở đây $C_c^\infty(0, 1)$ là không gian các hàm trơn có giá là một tập con compact của $(0, 1)$. Khi đó $A_c \subset A_0 \subset A_{max}$ và $A_c \subset A_{per} \subset A_{max}$, và không có bao hàm nào khác (@fig:ubd-domains).

::: figure fig:ubd-domains {fig=n12-ubd-domains width=0.85}
Bốn miền xác định của đạo hàm trong $L^2(0, 1)$. $H^1(0, 1)$ chứa hai không gian con cho bởi $u(0) = 0$ và bởi $u(0) = u(1)$, và cả hai chứa $C_c^\infty(0, 1)$, ở đó $u$ triệt tiêu gần cả hai đầu mút. Mỗi vùng cho thấy một hàm điển hình của miền xác định.
:::

::: example ex:ubd-dense-domains
Cả bốn toán tử có miền xác định trù mật, vì chúng chứa $A_c$ và $C_c^\infty(0, 1)$ trù mật trong $L^2(0, 1)$. Thật vậy, theo @thm:lsp-dense, các tổ hợp của các hàm chỉ thị của các khoảng $[a, b] \subset (0, 1)$ là trù mật. Mỗi hàm chỉ thị như vậy là giới hạn trong $L^2$ của các hàm thuộc $C_c^\infty(0, 1)$ tăng từ $0$ lên $1$ trên $[a - \frac1n, a]$ và giảm trở lại trên $[b, b + \frac1n]$.
:::

Bốn toán tử có cùng công thức và các tính chất khác nhau. $A_{max}$ có hạt nhân khác không, gồm các hằng số, và $A_{per}$ cũng vậy; $A_0$ và $A_c$ là đơn ánh, vì một hàm với $u' = 0$ và $u(0) = 0$ thì triệt tiêu. Ảnh của $A_0$ là toàn bộ $L^2(0, 1)$: cho $f$, hàm $u(x) = \int_0^x f$ nằm trong $D(A_0)$ và $u' = f$. Ảnh của $A_c$ thì không: theo @eq:ubd-ftc, mọi $u' \in \operatorname{ran} A_c$ có $\int_0^1 u' = u(1) - u(0) = 0$.

::: pitfall
“Toán tử $d/dx$” chưa phải là một toán tử khi chưa cho miền xác định. Một khẳng định như “$d/dx$ là đơn ánh” đúng với $A_0$ và sai với $A_{max}$.
:::

::: check chk:ubd-domains
1. Cho $A$ và $B$ là các toán tử. Chứng minh rằng $\Gamma(A) \subseteq \Gamma(B)$ khi và chỉ khi $A \subset B$.
2. Với những $s$ thực nào thì $(1 + x^2)^{-s}$ nằm trong $D(M_x)$ trên $L^2(\mathbb{R})$?
3. $u(x) = \sqrt{x}$ có nằm trong $H^1(0, 1)$ không? Còn $x^{3/4}$?
:::

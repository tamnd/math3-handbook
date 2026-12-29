---
title: "Tích thớ đồng luân"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/08-eqvt-pullbacks.md
source_hash: "eb8ffece"
translator: agent
reviewed_by: ""
---

Với các ánh xạ giữa các tập hợp $f : A \to C$ và $g : B \to C$, tích thớ là tập các cặp $(a, b)$ với $f(a) = g(b)$. Trong lý thuyết kiểu, đẳng thức trở thành một đường, và ta giữ đường đó như một phần của dữ liệu. Mục này định nghĩa kiểu thu được, cho biết khi nào một hình vuông gồm các kiểu là một tích thớ, và đưa ra hai tiêu chuẩn để kiểm tra điều đó.

## Tích thớ của hai ánh xạ

::: example ex:eqvt-fin-pullback (Một tích thớ của các tập hữu hạn)
Cho $f, g : \mathrm{Fin}(3) \to \mathrm{Fin}(2)$ có các giá trị $f = (0, 1, 1)$ và $g = (1, 1, 0)$. Một cặp $(a, b)$ với $f(a) = g(b)$ hoặc có giá trị chung $0$, với $a = 0$ và $b = 2$, hoặc có giá trị chung $1$, với $a \in \{1, 2\}$ và $b \in \{0, 1\}$. Vậy có $1 \cdot 1 + 2 \cdot 2 = 5$ cặp. Tổng quát, số cặp là $\sum_{c} |f^{-1}(c)| \cdot |g^{-1}(c)|$. @fig:eqvt-pullback vẽ năm cặp này thành các điểm của một lưới.
:::

::: definition def:eqvt-pullback (Tích thớ đồng luân) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f : A \to C$ và $g : B \to C$. **Tích thớ đồng luân của các kiểu**, ở đây là của $f$ và $g$, là kiểu
$$A \times_C B := \sum_{a : A} \sum_{b : B} \bigl(f(a) = g(b)\bigr),$$
cùng với các phép chiếu $\pi_1((a, b, \alpha)) := a$ và $\pi_2((a, b, \alpha)) := b$, và đồng luân $\pi((a, b, \alpha)) := \alpha$ từ $f \circ \pi_1$ tới $g \circ \pi_2$. Một *hình vuông* trên $f$ và $g$ là một kiểu $X$ cùng với các ánh xạ $p_1 : X \to A$, $p_2 : X \to B$ và một đồng luân $K : f \circ p_1 \sim g \circ p_2$. Ánh xạ so sánh của nó là
$$\mathrm{gap}_K : X \to A \times_C B, \qquad \mathrm{gap}_K(x) := \bigl(p_1(x), p_2(x), K(x)\bigr).$$
Hình vuông này là một *hình vuông tích thớ* nếu $\mathrm{gap}_K$ là một tương đương.
:::

Hình vuông $(A \times_C B, \pi_1, \pi_2, \pi)$ là một hình vuông tích thớ. Ánh xạ so sánh của nó đưa $w$ tới $(\mathrm{pr}_1 w, \mathrm{pr}_1(\mathrm{pr}_2 w), \mathrm{pr}_2(\mathrm{pr}_2 w))$, và bộ này là $w$ sai khác một đường, theo @prop:mltt-sigma-eta. Vậy ánh xạ so sánh đồng luân với ánh xạ đồng nhất, và theo @lem:eqvt-homotopic-equivalence nó là một tương đương. Chương 4 chứng minh rằng một hình vuông tích thớ có tính chất phổ dụng của F6 đối với các ánh xạ đi vào nó.

::: figure fig:eqvt-pullback {fig=f11-eqvt-pullback width=0.75}
Tích thớ của $f = (0, 1, 1)$ và $g = (1, 1, 0)$ từ $\mathrm{Fin}(3)$ tới $\mathrm{Fin}(2)$. Các điểm của $A$ nằm trên trục ngang, và các điểm của $B$ nằm trên trục dọc. Năm điểm tô đặc của lưới là các cặp $(a, b)$ với $f(a) = g(b)$. Thớ của $\pi_1$ trên $a = 1$ là cột được đánh dấu, có hai điểm, và nó khớp với thớ của $g$ trên $f(1) = 1$, tức hai điểm được đánh dấu $0$ và $1$ của $B$.
:::

## Tích thớ và thớ

Trong @fig:eqvt-pullback, cột các cặp phía trên $a$ là một bản sao của thớ của $g$ trên $f(a)$. Tiêu chuẩn thứ nhất nói rằng tính chất này đặc trưng cho các hình vuông tích thớ. Với một hình vuông $(X, p_1, p_2, K)$ và $a : A$, định nghĩa ánh xạ giữa các thớ
$$\varphi'_a : \mathrm{fib}_{p_1}(a) \to \mathrm{fib}_g(f(a)), \qquad \varphi'_a((x, \alpha)) := \bigl(p_2(x), K(x)^{-1} \bullet \mathrm{ap}_f(\alpha)\bigr).$$
Ánh xạ này có kiểu đúng: $\alpha : p_1(x) = a$, nên $\mathrm{ap}_f(\alpha) : f(p_1(x)) = f(a)$, và $K(x)^{-1} : g(p_2(x)) = f(p_1(x))$.

::: proposition prop:eqvt-pullback-fibres (Tích thớ có các thớ như nhau) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Một hình vuông $(X, p_1, p_2, K)$ trên $f : A \to C$ và $g : B \to C$ là một hình vuông tích thớ khi và chỉ khi, với mỗi $a : A$, $\varphi'_a$ là một tương đương. Nghĩa là, từ một phần tử của $\mathrm{biinv}(\mathrm{gap}_K)$ ta được một phần tử của $\mathrm{biinv}(\varphi'_a)$ với mỗi $a$, và ngược lại.
:::

::: proof
Kế hoạch: ta viết $\varphi'_a$ thành hợp thành của một ánh xạ $\varphi_a$ so sánh các thớ của $p_1$ và $\pi_1$ với một tương đương cố định $\rho_a$. Sau đó ta liên hệ $\varphi_a$ với $\mathrm{gap}_K$ nhờ @thm:eqvt-total. Viết $P := A \times_C B$.

Bước 1 (hình vuông chuẩn). Với mỗi $a$, cho $\rho_a : \mathrm{fib}_{\pi_1}(a) \to \mathrm{fib}_g(f(a))$ là ánh xạ $\varphi'_a$ của hình vuông $(P, \pi_1, \pi_2, \pi)$, nên $\rho_a(((a', b, \beta), \alpha)) \equiv (b, \beta^{-1} \bullet \mathrm{ap}_f(\alpha))$. Ta chỉ ra rằng $\rho_a$ là một tương đương. Đặt $E(a') := \sum_{b : B} (f(a') = g(b))$, sao cho $P \equiv \sum_{a' : A} E(a')$ và $\pi_1$ là phép chiếu thứ nhất. Theo @prop:eqvt-fibre-projection, ánh xạ $\theta_a(((a', w), \alpha)) := \mathrm{transport}^E(\alpha, w)$ là một tương đương $\mathrm{fib}_{\pi_1}(a) \simeq E(a)$. Ánh xạ $\nu_a((b, \beta)) := (b, \beta^{-1})$ từ $E(a)$ tới $\mathrm{fib}_g(f(a))$ có nghịch đảo là chính nó, với miền xác định và miền đích đổi chỗ cho nhau, và các đồng luân lấy từ luật $(\beta^{-1})^{-1} = \beta$. Bây giờ $\rho_a \sim \nu_a \circ \theta_a$: theo quy nạp đường theo $\alpha$, với $a$ và $a'$ tự do, ta lấy $\alpha \equiv \mathrm{refl}$, và cả hai vế được tính thành $(b, \beta^{-1})$. Theo phần 1 của @prop:eqvt-two-of-three và @lem:eqvt-homotopic-equivalence, $\rho_a$ là một tương đương.

Bước 2 (hợp thành). Cho $\varphi_a : \mathrm{fib}_{p_1}(a) \to \mathrm{fib}_{\pi_1}(a)$ là $\varphi_a((x, \alpha)) := (\mathrm{gap}_K(x), \alpha)$. Nó có kiểu đúng, vì $\pi_1(\mathrm{gap}_K(x)) \equiv p_1(x)$. Khi đó
$$\rho_a(\varphi_a((x, \alpha))) \equiv \bigl(p_2(x), K(x)^{-1} \bullet \mathrm{ap}_f(\alpha)\bigr) \equiv \varphi'_a((x, \alpha)).$$
Vì $\rho_a$ là một tương đương, các phần 1 và 2 của @prop:eqvt-two-of-three chỉ ra rằng $\varphi'_a$ là một tương đương khi và chỉ khi $\varphi_a$ là một tương đương.

Bước 3 (các không gian toàn phần). Đặt $e_X(x) := (p_1(x), (x, \mathrm{refl}))$ và $e_P(w) := (\pi_1(w), (w, \mathrm{refl}))$. Đây là các ánh xạ $\beta$ của @prop:eqvt-total-fibres, nên chúng là các tương đương $X \simeq \sum_{a} \mathrm{fib}_{p_1}(a)$ và $P \simeq \sum_{a} \mathrm{fib}_{\pi_1}(a)$. Với mỗi $x$,
$$e_P(\mathrm{gap}_K(x)) \equiv \bigl(p_1(x), (\mathrm{gap}_K(x), \mathrm{refl})\bigr) \equiv \mathrm{tot}(\varphi)(e_X(x)).$$
Bây giờ ta nối các bước lại. Ánh xạ $\mathrm{gap}_K$ là một tương đương khi và chỉ khi $e_P \circ \mathrm{gap}_K$ là một tương đương, theo các phần 1 và 2 của @prop:eqvt-two-of-three. Ánh xạ sau chính là $\mathrm{tot}(\varphi) \circ e_X$, và nó là một tương đương khi và chỉ khi $\mathrm{tot}(\varphi)$ là một tương đương, theo các phần 1 và 3. Theo @thm:eqvt-total, điều này xảy ra khi và chỉ khi mỗi $\varphi_a$ là một tương đương, và theo Bước 2, khi và chỉ khi mỗi $\varphi'_a$ là một tương đương.
:::

Hai hình vuông đặc biệt cho thấy cách dùng tiêu chuẩn này. Cho $f : A \to B$ và $b : B$, và cho $\hat b : \mathbf{1} \to B$ là ánh xạ có giá trị $b$. Thớ $\mathrm{fib}_f(b)$, cùng với các ánh xạ $\mathrm{pr}_1$ và $w \mapsto \star$ và đồng luân $K((x, p)) := p$, là một hình vuông tích thớ trên $f$ và $\hat b$. Ánh xạ so sánh của nó là $(x, p) \mapsto (x, \star, p)$, và nghịch đảo $(x, t, p) \mapsto (x, p)$ được định nghĩa bằng quy nạp theo $t : \mathbf{1}$. Sau phép quy nạp này, cả hai đồng luân là $\mathrm{refl}$. Vậy các thớ là các tích thớ. Tương tự, với $a : A$, cho $\hat a : \mathbf{1} \to A$ có giá trị $a$. Khi đó kiểu $\mathbf{1} \times_A \mathbf{1}$ của $\hat a$ và $\hat a$ tương đương với $a = a$, qua $(s, t, \alpha) \mapsto \alpha$ và quy nạp theo $s$ và $t$. Vậy không gian vòng $\Omega(A, a)$ của @def:pths-loops là một tích thớ của hai điểm.

## Ghép các hình vuông

Ta có thể đặt các hình vuông cạnh nhau. Xét hai hình vuông
$$\begin{aligned} X \xrightarrow{u} Y \xrightarrow{v} Z, &\qquad p : X \to A, \quad q : Y \to B, \quad r : Z \to C, \\ A \xrightarrow{i} B \xrightarrow{j} C, &\qquad K : i \circ p \sim q \circ u, \quad L : j \circ q \sim r \circ v. \end{aligned}$$
Hình vuông bên trái là $(X, p, u, K)$ trên $i$ và $q$, và hình vuông bên phải là $(Y, q, v, L)$ trên $j$ và $r$. Hình vuông ngoài là $(X, p, v \circ u, M)$ trên $j \circ i$ và $r$, với đồng luân
$$M(x) := \mathrm{ap}_j(K(x)) \bullet L(u(x)) : j(i(p(x))) = r(v(u(x))).$$

::: proposition prop:eqvt-pullback-paste (Ghép các tích thớ) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Trong tình huống trên, cho hình vuông bên phải là một hình vuông tích thớ. Khi đó hình vuông bên trái là một hình vuông tích thớ khi và chỉ khi hình vuông ngoài là một hình vuông tích thớ.
:::

::: proof
Ta viết $\varphi^L_a$, $\varphi^R_b$ và $\varphi^O_a$ cho các ánh xạ giữa các thớ của ba hình vuông:
$$\begin{aligned} \varphi^L_a((x, \alpha)) &:= \bigl(u(x), K(x)^{-1} \bullet \mathrm{ap}_i(\alpha)\bigr), \\ \varphi^R_b((y, \beta)) &:= \bigl(v(y), L(y)^{-1} \bullet \mathrm{ap}_j(\beta)\bigr), \\ \varphi^O_a((x, \alpha)) &:= \bigl(v(u(x)), M(x)^{-1} \bullet \mathrm{ap}_{j \circ i}(\alpha)\bigr). \end{aligned}$$
Ở đây $\varphi^L_a : \mathrm{fib}_p(a) \to \mathrm{fib}_q(i(a))$, $\varphi^R_b : \mathrm{fib}_q(b) \to \mathrm{fib}_r(j(b))$ và $\varphi^O_a : \mathrm{fib}_p(a) \to \mathrm{fib}_r(j(i(a)))$.

Trước hết ta đưa ra một đồng luân $\varphi^R_{i(a)} \circ \varphi^L_a \sim \varphi^O_a$. Cả hai vế có thành phần thứ nhất là $v(u(x))$. Các thành phần thứ hai là
$$L(u(x))^{-1} \bullet \mathrm{ap}_j\bigl(K(x)^{-1} \bullet \mathrm{ap}_i(\alpha)\bigr) \quad \text{và} \quad M(x)^{-1} \bullet \mathrm{ap}_{j \circ i}(\alpha).$$
Ta dùng quy nạp đường có gốc theo $\alpha : p(x) = a$, với $a$ tự do. Với $\alpha \equiv \mathrm{refl}$, thành phần bên trái được tính thành $L(u(x))^{-1} \bullet \mathrm{ap}_j(K(x)^{-1})$, và thành phần bên phải được tính thành $(\mathrm{ap}_j(K(x)) \bullet L(u(x)))^{-1}$. Theo @exr:pths-inverse-concat, thành phần bên phải bằng $L(u(x))^{-1} \bullet \mathrm{ap}_j(K(x))^{-1}$, và phần 2 của @prop:pths-ap-laws cho $\mathrm{ap}_j(K(x)^{-1}) = \mathrm{ap}_j(K(x))^{-1}$. Khi đó $\mathrm{ap}$ của $t \mapsto (v(u(x)), t)$ cho đường giữa các cặp.

Bây giờ ta nối các bước. Theo @prop:eqvt-pullback-fibres, mỗi $\varphi^R_b$ là một tương đương. Hình vuông bên trái là một hình vuông tích thớ khi và chỉ khi mỗi $\varphi^L_a$ là một tương đương. Theo các phần 1 và 2 của @prop:eqvt-two-of-three, điều này xảy ra khi và chỉ khi mỗi $\varphi^R_{i(a)} \circ \varphi^L_a$ là một tương đương. Theo @lem:eqvt-homotopic-equivalence, với đồng luân ở trên và nghịch đảo của nó, điều này xảy ra khi và chỉ khi mỗi $\varphi^O_a$ là một tương đương. Lại theo @prop:eqvt-pullback-fibres, điều này xảy ra khi và chỉ khi hình vuông ngoài là một hình vuông tích thớ.
:::

## Phần tiếp theo

Chương này chỉ dùng các quy tắc của Chương 1, không dùng tiên đề nào. Nó đã tìm được khái niệm tương đương đúng đắn, dưới ba dạng mà từ mỗi dạng ta được hai dạng kia. Nó không thể chứng minh rằng hai kiểu tương đương thì bằng nhau, hay rằng hai hàm đồng luân với nhau thì bằng nhau. Chương 4 thêm tiên đề đơn trị, biến một tương đương $A \simeq B$ thành một đường $A = B$ trong một vũ trụ. Từ tiên đề đó, Chương 4 suy ra tính ngoại diên của hàm, rồi chứng minh rằng mỗi loại trong ba loại dữ liệu của @sec:eqvt-adjoint có nhiều nhất một phần tử sai khác các đường.

::: check chk:eqvt-pullbacks

1. Hãy đếm số cặp trong tích thớ của $f = (0, 0, 1)$ và $g = (0, 1, 1)$ từ $\mathrm{Fin}(3)$ tới $\mathrm{Fin}(2)$.
2. Trong @def:eqvt-pullback, kiểu của $\pi_1$, $\pi_2$ và $\pi$ là gì?
3. Trong chứng minh của @prop:eqvt-pullback-paste, vì sao thành phần thứ nhất của đồng luân không cần đường nào?
:::

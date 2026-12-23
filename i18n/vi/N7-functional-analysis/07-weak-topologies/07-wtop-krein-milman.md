---
title: Điểm cực biên và định lý Krein-Milman
source: content/N7-functional-analysis/07-weak-topologies/07-wtop-krein-milman.md
source_hash: "d531205e"
translator: agent
reviewed_by: ""
---

Một đa giác lồi là bao lồi của các đỉnh của nó, và một hình tròn là bao lồi của đường tròn biên của nó. Trong cả hai trường hợp, tập đó là bao lồi của các điểm không nằm bên trong một đoạn thẳng nào của tập. Mục này mở rộng mô tả đó cho các tập lồi compact trong tôpô yếu và tôpô yếu-sao.

::: definition def:wtop-extreme (Điểm cực biên)
Cho $A$ là một tập con lồi của một không gian vectơ. **Các điểm cực biên của tập lồi** $A$ là các điểm $u \in A$ có tính chất sau: nếu $u = (1 - t) y + t z$ với $y, z \in A$ và $0 < t < 1$, thì $y = z = u$. Ta viết $\operatorname{ext} A$ cho tập các điểm cực biên của $A$.
:::

::: lean def:wtop-extreme
:::

Chỉ cần kiểm tra $t = \frac12$, như trong @sec:bsp-isomorphism. Nếu $u = (1 - t) y + t z$ với $y \ne z$ và $t \le \frac12$, thì $u$ là trung điểm của $y$ và $y + 2t (z - y)$, hai điểm nằm trên đoạn thẳng từ $y$ đến $z$. Trường hợp $t > \frac12$ cũng vậy, với $y$ và $z$ đổi chỗ cho nhau.

@fig:wtop-extreme minh họa ba tập. Các điểm cực biên của một đa giác lồi là các đỉnh của nó. Các điểm cực biên của một hình tròn đóng là các điểm của đường tròn biên của nó. Với nửa hình tròn đóng $\{ x^2 + y^2 \le 1, \ y \ge 0 \}$, đó là các điểm của nửa đường tròn trên, kể cả hai đầu mút $(\pm 1, 0)$. Các điểm khác của đường kính là trung điểm của hai điểm của đường kính.

::: figure fig:wtop-extreme {fig=n7-wtop-extreme width=0.95}
Một đa giác lồi, một hình tròn đóng và một nửa hình tròn đóng, với các điểm cực biên được vẽ đậm: năm đỉnh, toàn bộ đường tròn, và nửa đường tròn trên cùng hai đầu mút của nó.
:::

Thuật toán tiếp theo tìm các điểm cực biên của bao lồi của một tập hữu hạn trong mặt phẳng. Nó sắp xếp các điểm, và chỉ giữ lại một điểm tại nơi biên rẽ trái thực sự.

::: algorithm alg:wtop-extreme (Điểm cực biên của một tập hữu hạn trong mặt phẳng)
1. cho các điểm $p_1, \dots, p_n$ của $\mathbb{R}^2$, được sắp theo tọa độ thứ nhất rồi theo tọa độ thứ hai, đã bỏ các điểm lặp
2. với xích dưới, đi qua các điểm theo thứ tự. Trước khi thêm một điểm $q$ vào cuối xích, xóa điểm cuối $b$ của xích chừng nào $a, b, q$ không rẽ trái thực sự, tức là chừng nào $(b - a) \times (q - b) \le 0$; ở đây $a$ là điểm đứng trước $b$
3. dựng xích trên theo cùng cách, với các điểm theo thứ tự ngược lại
4. trả về hai xích nối với nhau, bỏ các điểm đầu mút lặp lại của chúng
:::

```go file=examples/N7/weak/weak.go region=hull
chain := func(pts []Point) []Point {
    c := make([]Point, 0, len(pts))
    for _, q := range pts {
        for len(c) >= 2 && cross(c[len(c)-2], c[len(c)-1], q) <= 0 {
            c = c[:len(c)-1]
        }
        c = append(c, q)
    }
    return c
}
lower := chain(pts)
slices.Reverse(pts)
upper := chain(pts)
hull := append(lower[:len(lower)-1], upper[:len(upper)-1]...)
```

Một điểm bị thuật toán xóa nằm trong tam giác tạo bởi ba điểm khác, hoặc trên một đoạn thẳng nối hai trong số chúng, nên nó không là điểm cực biên. Các điểm được giữ lại là các đỉnh của đa giác lồi $\operatorname{conv} \{ p_1, \dots, p_n \}$.

## Định lý Krein-Milman

**Định lý Krein-Milman** mô tả các tập lồi compact của tôpô yếu và tôpô yếu-sao qua các điểm cực biên của chúng, như các hình của @fig:wtop-extreme làm trong mặt phẳng.

::: theorem thm:wtop-krein-milman (Định lý Krein-Milman)
Cho $X$ là một không gian định chuẩn, và cho $A$ là một tập lồi khác rỗng, compact trong $X$ với tôpô yếu, hoặc trong $X^*$ với tôpô yếu-sao. Khi đó $A$ có một điểm cực biên, và $A$ là bao đóng của $\operatorname{conv}(\operatorname{ext} A)$ trong cùng tôpô đó.
:::

::: proof
Gọi $E$ là không gian với tôpô của định lý, và gọi $\Lambda$ là $X^*$ trong trường hợp thứ nhất và là tập các ánh xạ $f \mapsto f(x)$ với $x \in X$ trong trường hợp thứ hai. Ta dùng ba sự kiện.

- Mỗi $\psi \in \Lambda$ tuyến tính và liên tục trên $E$, và phép cộng cùng phép nhân với vô hướng liên tục trên $E$. Vậy bao đóng của một tập lồi là lồi, như trong Mục 7.3, với lưới thay cho dãy.
- Nếu $p \ne q$ trong $E$, thì có $\psi \in \Lambda$ với $\psi(p) \ne \psi(q)$ (Mục 7.2 và 7.4).
- Nếu $C \subseteq E$ lồi và đóng trong $E$, và $p \notin C$, thì có $\psi \in \Lambda$ với $\psi(p) > \sup_C \psi$. Trong trường hợp thứ hai, đây là @eq:wtop-separation. Trong trường hợp thứ nhất, $C$ đóng theo chuẩn, vì tôpô yếu thô hơn, và ta áp dụng được @cor:hahn-closed-convex. Hệ quả này dựa trên @thm:hahn-separation-strict.

Ta gọi một tập đóng khác rỗng $F \subseteq A$ là một mặt của $A$ nếu từ $y, z \in A$, $0 < t < 1$ và $(1 - t) y + t z \in F$ suy ra $y, z \in F$. Một mặt $\{ u \}$ chỉ có một điểm chính là một điểm cực biên $u$.

Bước 1. Cho $F$ là một mặt và $\psi \in \Lambda$. Tập con đóng $F$ của $A$ là compact, nên $\psi$ có giá trị lớn nhất $M$ trên $F$, và $F_\psi = \{ u \in F : \psi(u) = M \}$ khác rỗng và đóng. Nó là một mặt. Nếu $(1 - t) y + t z \in F_\psi$ với $y, z \in A$, thì $y, z \in F$, nên $\psi(y), \psi(z) \le M$, và từ $(1 - t) \psi(y) + t \psi(z) = M$ suy ra $\psi(y) = \psi(z) = M$.

Bước 2. Sắp thứ tự các mặt theo quan hệ bao hàm. Giao của một xích các mặt là khác rỗng, theo tính chất giao hữu hạn của các tập đóng trong không gian compact $A$ (@thm:tcpt-fip), và nó là một mặt. Theo bổ đề Zorn (@thm:cho-zorn), với thứ tự đảo ngược, có một mặt tối tiểu $F$. Nếu $F$ có hai điểm $p \ne q$, lấy $\psi \in \Lambda$ với $\psi(p) < \psi(q)$. Mặt $F_\psi$ của bước 1 nằm trong $F$ và không chứa $p$, trái với tính tối tiểu của $F$. Vậy $F = \{ u \}$, và $u$ là một điểm cực biên của $A$.

Bước 3. Gọi $A_0$ là bao đóng của $\operatorname{conv}(\operatorname{ext} A)$ trong $E$. Nó lồi, và $A_0 \subseteq A$, vì $A$ lồi và đóng trong không gian Hausdorff $E$ (@thm:tcpt-compact-closed). Giả sử $p \in A \setminus A_0$, và lấy $\psi \in \Lambda$ với $\psi(p) > \sup_{A_0} \psi$. Mặt $A_\psi$ của bước 1 là compact và lồi. Áp dụng bước 2 cho $A_\psi$ thay cho $A$, ta được một điểm cực biên $u$ của $A_\psi$. Nó là một điểm cực biên của $A$: nếu $u = (1 - t) y + t z$ với $y, z \in A$, thì $y, z \in A_\psi$, vì $A_\psi$ là một mặt của $A$, nên $y = z = u$. Do đó $u \in A_0$. Nhưng $\psi(u) = \max_A \psi \ge \psi(p) > \sup_{A_0} \psi$, điều này sai. Vậy $A_0 = A$.
:::

::: lean thm:wtop-krein-milman
:::

@fig:wtop-krein-milman minh họa các bước cho một tập trong mặt phẳng. Cùng với định lý Banach-Alaoglu, định lý này áp dụng được cho $\overline{B}_{X^*}$ với mọi không gian định chuẩn $X$. Trong một không gian phản xạ, nó áp dụng được cho $\overline{B}_X$ theo @thm:wtop-reflexive-ball.

::: figure fig:wtop-krein-milman {fig=n7-wtop-krein-milman width=0.95}
Trái: bao lồi $A$ của một hình tròn và một điểm nằm ngoài nó. Các điểm cực biên của nó là điểm đó và cung xa của đường tròn, được vẽ đậm, và $A$ là bao lồi của chúng. Phải: một phiếm hàm $\psi$, các đường mức của nó, và mặt $A_\psi$ nơi $\psi$ đạt giá trị lớn nhất trên $A$. Ở đây $A_\psi$ là một đoạn thẳng của biên, và hai đầu mút của nó là các điểm cực biên của $A$.
:::

## Điểm cực biên của một số hình cầu đơn vị

::: proposition prop:wtop-extreme-ck (Hình cầu đối ngẫu của $C(K)$)
Cho $K$ là một không gian Hausdorff compact. Các điểm cực biên của $\overline{B}_{C(K)^*}$ là các độ đo $\delta_t$ và $-\delta_t$ với $t \in K$.
:::

::: proof
Cho $\delta_t = \frac12 (\mu + \nu)$ với $|\mu|(K), |\nu|(K) \le 1$. Khi đó $1 = \frac12 (\mu(\{t\}) + \nu(\{t\}))$ với $|\mu(\{t\})|, |\nu(\{t\})| \le 1$, nên $\mu(\{t\}) = \nu(\{t\}) = 1$. Khi đó $|\mu|(K \setminus \{t\}) \le 1 - 1 = 0$, nên $\mu = \delta_t$, và tương tự $\nu = \delta_t$. Vậy $\delta_t$ là điểm cực biên, và $-\delta_t$ cũng vậy.

Ngược lại, cho $\mu$ là một điểm cực biên. Nếu $|\mu|(K) < 1$, thì $\mu$ là trung điểm của $\mu \pm \varepsilon \delta_s$ với mọi $s \in K$ và $\varepsilon = 1 - |\mu|(K)$. Vậy $|\mu|(K) = 1$. Cho $U$ là một tập mở, và giả sử $a = |\mu|(U)$ thỏa $0 < a < 1$. Đặt $\mu_U(D) = \mu(D \cap U)$ với các tập Borel $D$, và định nghĩa $\mu_{K \setminus U}$ theo cùng cách. Khi đó
$$ \mu = a \, \frac{\mu_U}{a} + (1 - a) \, \frac{\mu_{K \setminus U}}{1 - a} , $$
và hai độ đo ở vế phải có chuẩn $1$ và khác nhau. Vậy mọi tập mở thỏa $|\mu|(U) \in \{ 0, 1 \}$. Nếu mỗi điểm của $K$ có một lân cận mở $U$ với $|\mu|(U) = 0$, thì hữu hạn lân cận trong số đó phủ $K$, và $|\mu|(K) = 0$. Vậy có một $t$ sao cho $|\mu|(U) = 1$ với mọi tập mở $U \ni t$. Độ đo $|\mu|$ chính quy ngoài (@def:rmk-radon), nên $|\mu|(\{t\}) = 1$ và $|\mu|(K \setminus \{t\}) = 0$. Do đó $\mu = \mu(\{t\}) \, \delta_t$ với $|\mu(\{t\})| = 1$.
:::

::: lean prop:wtop-extreme-ck
:::

Với vô hướng phức, cùng chứng minh đó cho thấy các điểm cực biên là các độ đo $a \, \delta_t$ với $t \in K$, $a \in \mathbb{C}$ và $|a| = 1$. Trong phần thứ nhất, $1$ là một điểm cực biên của hình tròn đơn vị đóng của $\mathbb{C}$, nên ta lại có $\mu(\{t\}) = \nu(\{t\}) = 1$.

Theo @thm:wtop-alaoglu và @thm:wtop-krein-milman, $\overline{B}_{C(K)^*}$ là bao đóng yếu-sao của các tổ hợp $\sum_i b_i \delta_{t_i}$ với $\sum_i |b_i| \le 1$. Vậy mỗi độ đo có dấu có biến phân toàn phần không quá $1$ là giới hạn yếu-sao của một lưới các độ đo có hữu hạn nguyên tử, như các tổng Riemann của Mục 7.4 đối với độ đo Lebesgue.

::: proposition prop:wtop-c0-not-dual (Các không gian không là đối ngẫu)
1. Với mọi không gian định chuẩn $Y$, hình cầu $\overline{B}_{Y^*}$ có một điểm cực biên.
2. Các hình cầu đơn vị đóng của $c_0$ và của $L^1[0, 1]$ không có điểm cực biên.
3. Cả $c_0$ lẫn $L^1[0, 1]$ đều không đẳng cấu đẳng cự với đối ngẫu của một không gian định chuẩn.
:::

::: proof
Phần 1 suy ra từ @thm:wtop-alaoglu và @thm:wtop-krein-milman. Với $c_0$, phần 2 được chứng minh trong @sec:bsp-isomorphism, và @fig:wtop-ball-c0 nhắc lại lập luận. Trong $L^1[0, 1]$, cho $\lVert f \rVert_1 < 1$. Khi đó $f$ là trung điểm của các hàm $f + \varepsilon$ và $f - \varepsilon$, với hằng số $\varepsilon = 1 - \lVert f \rVert_1$. Cho $\lVert f \rVert_1 = 1$. Hàm $I(s) = \int_0^s |f|$ liên tục, với $I(0) = 0$ và $I(1) = 1$, nên $I(s) = \frac12$ với một $s$ nào đó. Đặt $f_1 = 2 f \mathbb{1}_{[0, s]}$ và $f_2 = 2 f \mathbb{1}_{(s, 1]}$, với các hàm chỉ thị của hai khoảng. Khi đó $\lVert f_1 \rVert_1 = \lVert f_2 \rVert_1 = 1$, $f_1 \ne f_2$, và $f = \frac12 (f_1 + f_2)$.

Với phần 3, một đẳng cấu đẳng cự $V$ từ $Z$ lên $Y^*$ ánh xạ $\overline{B}_Z$ lên $\overline{B}_{Y^*}$ và bảo toàn các tổ hợp lồi. Vậy nó ánh xạ điểm cực biên thành điểm cực biên, và các phần 1 và 2 cho thấy $Z$ không là $c_0$ cũng không là $L^1[0, 1]$.
:::

::: lean prop:wtop-c0-not-dual
:::

::: figure fig:wtop-ball-c0 {fig=n7-wtop-ball-c0 width=0.95}
Một điểm $x$ của hình cầu đơn vị của $c_0$, được vẽ qua mười hai tọa độ đầu của nó, các tọa độ này dần tới $0$. Tại một vị trí $N$ với $|x_N| < \frac12$, các điểm $x + \frac12 e_N$ và $x - \frac12 e_N$ chỉ khác $x$ ở tọa độ $N$, và vẫn nằm trong hình cầu. Vậy $x$ là trung điểm của một đoạn thẳng trong hình cầu.
:::

## Chứng minh của de Branges cho định lý Stone-Weierstrass

N3 đã chứng minh định lý Stone-Weierstrass bằng các xấp xỉ đa thức của hàm căn bậc hai (@thm:sw-stone-weierstrass). Năm 1959, de Branges tìm ra một chứng minh qua các độ đo triệt tiêu trên đại số đó [@debranges1959].

::: theorem thm:wtop-de-branges (Định lý Stone-Weierstrass qua điểm cực biên)
Cho $K$ là một không gian Hausdorff compact, và cho $\mathcal{A}$ là một đại số con của $C(K)$ chứa các hàm hằng và tách các điểm của $K$. Khi đó $\mathcal{A}$ trù mật trong $C(K)$.
:::

::: proof
Gọi $W$ là tập các $\mu \in \overline{B}_{C(K)^*}$ thỏa $\int g \, d\mu = 0$ với mọi $g \in \mathcal{A}$. Nó lồi và đóng yếu-sao, nên nó compact yếu-sao theo @thm:wtop-alaoglu. Giả sử $\mathcal{A}$ không trù mật, và cho $u \notin \overline{\mathcal{A}}$. Theo @cor:hahn-closed-convex, có một $f \in C(K)^*$ với $\sup_{\overline{\mathcal{A}}} f < f(u)$. Vì $\overline{\mathcal{A}}$ là một không gian con, $f = 0$ trên nó, nên $f / \lVert f \rVert$ là một điểm của $W$ khác $0$. Theo @thm:wtop-krein-milman, $W$ không là bao đóng của $\operatorname{conv} \{ 0 \}$, nên $W$ có một điểm cực biên $\mu \ne 0$. Khi đó $|\mu|(K) = 1$, vì nếu không thì $\mu$ nằm bên trong đoạn thẳng từ $0$ đến $\mu / |\mu|(K)$ trong $W$.

Cho $h \in \mathcal{A}$ với $\lVert h \rVert_\infty \le 1$, và đặt $g = \frac14 (h + 2)$, nên $g \in \mathcal{A}$ và $\frac14 \le g \le \frac34$. Đặt $a = \int g \, d|\mu|$, nên $\frac14 \le a \le \frac34$. Các độ đo $\mu_1 = g \mu / a$ và $\mu_2 = (1 - g) \mu / (1 - a)$ có chuẩn $1$, theo @prop:radn-density-parts. Chúng nằm trong $W$, vì $\int v g \, d\mu = 0$ với $v \in \mathcal{A}$, do $v g \in \mathcal{A}$. Và $\mu = a \mu_1 + (1 - a) \mu_2$. Vì $\mu$ là điểm cực biên, $\mu_1 = \mu$, nên $(g - a) \mu = 0$ và $\int |g - a| \, d|\mu| = 0$. Do đó $|\mu|$ bằng $0$ trên tập mở $\{ g \ne a \}$, nơi $h$ khác hằng số $4 a - 2$.

Với mỗi $h$ như vậy, đặt $r_h = 4 a - 2$, và gọi $P$ là tập các điểm $t$ thỏa $h(t) = r_h$ với mọi $h$ như vậy. Phần bù của $P$ là hợp của các tập mở có độ đo $|\mu|$ bằng $0$. Mỗi tập con compact của phần bù nằm trong hợp của hữu hạn tập trong số đó, nên nó có độ đo $0$, và $|\mu|(K \setminus P) = 0$ theo tính chính quy trong (@def:rmk-radon). Vậy $P$ khác rỗng. Mỗi $h$ là hằng trên $P$, và $\mathcal{A}$ tách điểm, nên $P = \{ t \}$ với một điểm $t$. Khi đó $|\mu| = \delta_t$, và $\mu = \pm \delta_t$. Nhưng $1 \in \mathcal{A}$ và $\int 1 \, d\mu = \pm 1 \ne 0$. Mâu thuẫn này cho thấy $\mathcal{A}$ trù mật.
:::

::: lean thm:wtop-de-branges
:::

Chứng minh này không tìm ra xấp xỉ nào. Nó chỉ ra rằng một phiếm hàm triệt tiêu trên $\mathcal{A}$ thì triệt tiêu trên $C(K)$, và các điểm cực biên làm cho độ đo đủ đơn giản để thấy điều này. N3 cần một không gian mêtric compact, còn chứng minh này áp dụng được trên mọi không gian Hausdorff compact.

::: check chk:wtop-krein-milman
1. Tìm các điểm cực biên của tam giác có các đỉnh $(0, 0)$, $(1, 0)$, $(0, 1)$, và của hình vuông $[0, 1]^2$.
2. Hình tròn mở trong $\mathbb{R}^2$ có là bao lồi của các điểm cực biên của nó không? Giả thiết nào của @thm:wtop-krein-milman không thỏa?
3. Cho $K = \{ 1, 2 \}$. Khi đó $C(K)^* = \mathbb{R}^2$ với chuẩn $|\nu_1| + |\nu_2|$. Hãy vẽ hình cầu đơn vị của nó và kiểm tra @prop:wtop-extreme-ck.
:::

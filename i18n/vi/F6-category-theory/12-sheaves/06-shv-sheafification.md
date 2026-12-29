---
title: Bó hóa
source: content/F6-category-theory/12-sheaves/06-shv-sheafification.md
source_hash: "8ba4b316"
translator: agent
reviewed_by: ""
---

Mục này biến mỗi tiền bó thành một bó theo cách tốt nhất có thể, bằng các lát cắt liên tục của không gian étalé của nó. Mục này tính kết quả trên các không gian hữu hạn, giới thiệu các bó chọc trời, và chỉ ra rằng các bó nhóm abel tạo thành một phạm trù abel.

## Bó của một tiền bó

::: definition def:shv-sheafification (Bó hóa)
Một **bó hóa** của một tiền bó $F$ trên $X$ là một bó $F^{\#}$ cùng với một cấu xạ $\eta \colon F \to F^{\#}$ sao cho mỗi cấu xạ $\varphi \colon F \to G$ đến một bó $G$ bằng $\psi \circ \eta$ với đúng một cấu xạ $\psi \colon F^{\#} \to G$.
:::

::: lean def:shv-sheafification
:::

Hai bó hóa của $F$ đẳng cấu với nhau qua đúng một đẳng cấu tương thích với $\eta$, như với mọi tính chất phổ dụng. Không gian étalé cho ta một bó hóa.

::: theorem thm:shv-sheafification (Bó hóa)
Cho $F$ là một tiền bó trên $X$, gọi $F^{\#}(U)$ là tập các lát cắt liên tục của $\pi \colon \operatorname{Et}(F) \to X$ trên $U$, và đặt $\eta_U(s) = \hat{s}$. Khi đó $(F^{\#}, \eta)$ là một bó hóa của $F$, và $\eta_x \colon F_x \to F^{\#}_x$ là một song ánh với mỗi $x \in X$. Vậy $\mathsf{Sh}(X)$ là một phạm trù con phản xạ của $\mathsf{PSh}(X)$ (@def:adj-reflective).
:::

::: proof
$F^{\#}$ là một bó theo @prop:shv-continuous. Một lát cắt liên tục $\sigma$ trùng với một $\hat{s}$ nào đó gần mỗi điểm $x$, theo chứng minh của @thm:shv-etale-equivalence, nên $\eta_x$ là toàn ánh. Nếu $\hat{s}$ và $\hat{t}$ có cùng mầm tại $x$, thì $[s]_x = \hat{s}(x) = \hat{t}(x) = [t]_x$, nên $\eta_x$ là đơn ánh.

Cho $\varphi \colon F \to G$ với $G$ là một bó. Các ánh xạ $\varphi_x$ tạo thành một ánh xạ $\operatorname{Et}(F) \to \operatorname{Et}(G)$ trên $X$, và ánh xạ này liên tục, vì nó gửi tập cơ sở của $s$ vào tập cơ sở của $\varphi_U(s)$. Hợp các lát cắt với nó cho $F^{\#} \to G^{\#}$, và $G^{\#} \cong G$ theo @thm:shv-etale-equivalence. Đây là một cấu xạ $\psi$ với $\psi \circ \eta = \varphi$. Nếu $\psi'$ là một cấu xạ khác như vậy, thì $\psi_x \circ \eta_x = \psi'_x \circ \eta_x$, nên $\psi_x = \psi'_x$ với mỗi $x$. Vậy $\psi_U(\sigma)$ và $\psi'_U(\sigma)$ có cùng các mầm, và chúng bằng nhau theo @prop:shv-germs-equal. Theo @thm:adj-universal-arrows, $F \mapsto F^{\#}$ là một liên hợp trái của phép nhúng.
:::

::: lean thm:shv-sheafification
:::

Đặc biệt, $\eta$ là một đẳng cấu khi và chỉ khi $F$ là một bó, và một tiền bó cùng với bó hóa của nó có cùng các thớ.

## Bó hóa trên các không gian hữu hạn

Trên một không gian hữu hạn, $F_x = F(U_x)$. Một lát cắt liên tục $\sigma$ trên $U$ bằng một $\hat{s}$ nào đó trên một tập mở quanh $x$, và tập này chứa $U_x$. Vậy $\sigma(y) = s|_{U_y}$ với $y \in U_x$, và các giá trị $g_x = \sigma(x)$ thỏa mãn $g_x|_{U_y} = g_y$. Ngược lại, một họ có tính chất này bằng $\hat{g}_x$ trên mỗi $U_x$, nên nó liên tục. Do đó
$$ F^{\#}(U) = \{ (g_x)_{x \in U} : g_x \in F(U_x), \ g_x|_{U_y} = g_y \text{ với mọi } x \in U, \ y \in U_x \} , \qquad \eta_U(s) = (s|_{U_x})_{x \in U} . $$ {#eq:shv-finite-sheafify}
Đây là bó của @prop:shv-finite với các giá trị $F(U_x)$. Hàm `Sheafify` liệt kê các họ này lần lượt từng điểm một, và cũng trả về ánh xạ $\eta$.

::: algorithm alg:shv-sheafify (Bó hóa trên một không gian hữu hạn) {lean="none: đặc tả của nó là mô tả các bó trên một không gian hữu hạn bằng các họ trên các tập mở nhỏ nhất, mà chưa có dạng Lean"}
1. với mỗi tập mở $U$
2. | duyệt các điểm $x$ của $X$ theo thứ tự, đặt $g_x = -1$ ngoài $U$, và thử từng $g_x \in F(U_x)$ trong $U$
3. | giữ $g_x$ khi $g_x|_{U_y} = g_y$ hoặc $g_y|_{U_x} = g_x$ đúng với mỗi điểm $y \in U$ đứng trước mà điều kiện áp dụng được
4. | các họ đầy đủ là các lát cắt $F^{\#}(U)$, và thu hẹp về $V$ đặt các phần tử ngoài $V$ bằng $-1$
5. cho $\eta_U$ gửi $s \in F(U)$ tới họ $(s|_{U_x})_{x \in U}$
:::

```go file=examples/F6/sheaf/sheaf.go region=sheafify
g := make([]int, s.N)
var walk func(x int)
walk = func(x int) {
    if x == s.N {
        where[i][key(g)] = len(sections[i])
        sections[i] = append(sections[i], append([]int(nil), g...))
        return
    }
    if u>>x&1 == 0 {
        g[x] = -1
        walk(x + 1)
        return
    }
    for t := 0; t < p.Stalk(x); t++ {
        g[x] = t
        if p.compatible(g, u, x) {
            walk(x + 1)
        }
    }
}
walk(0)
```

Các phép thử chạy hàm này trên ba tiền bó với mỗi tôpô trong $29$ tôpô trên $3$ điểm. Trong mọi trường hợp, kết quả vượt qua @alg:shv-check, các thớ không thay đổi, và $\eta$ là một song ánh trên mọi tập mở khi tiền bó là một bó.

::: example ex:shv-sheafify (Ba phép bó hóa)
1. *Không gian span.* Với tiền bó hằng $P$ có giá trị $\{0, 1\}$, @eq:shv-finite-sheafify cho các tập của @fig:shv-sheafification. Thay đổi duy nhất là trên $\{a, b\}$, nơi $2$ hằng trở thành cả $4$ cặp.
2. *Một không gian rời rạc.* Trên không gian rời rạc $\{p, q\}$, tiền bó hằng $P$ có giá trị $\{0, 1\}$ có $P^{\#}(\{p, q\}) = \{0, 1\}^2$, với $4$ phần tử, như @prop:shv-discrete đòi hỏi.
3. *Quá nhiều lát cắt.* Với tiền bó $F$ của @ex:shv-non-sheaves có $F(\{p, q\}) = \{0, 1\}$, mọi thớ đều là điểm. Vậy $F^{\#}$ là một điểm trên mỗi tập mở, và $\eta$ không phải là đơn ánh trên các lát cắt toàn cục.
:::

::: figure fig:shv-sheafification {fig=f6-shv-sheafification width=0.95}
Tiền bó hằng trên không gian span và bó hóa của nó. Bên trái: tiền bó hằng $P$ với $P(U) = \{0, 1\}$ khi $U \ne \varnothing$ và $P(\varnothing)$ là một điểm, với các ánh xạ đồng nhất làm các thu hẹp giữa các tập mở khác rỗng. Các tập có $1$, $2$, $2$, $2$ và $2$ phần tử, và việc dán thất bại với phủ của $\{a, b\}$ bởi $\{a\}$ và $\{b\}$. Bên phải: bó hóa $P^{\#}$ có $1$, $2$, $2$, $4$ và $2$ phần tử. Ở đây $P^{\#}(\{a, b\})$ là tập cả $4$ cặp, còn $P^{\#}(X) = \{0, 1\}$, vì $X$ là tập mở nhỏ nhất chứa $c$. Đơn vị $P \to P^{\#}$ là một song ánh trên mỗi tập mở trừ $\{a, b\}$.
:::

Hai thể hiện đầu là các trường hợp của một sự kiện đúng trên mọi không gian.

::: proposition prop:shv-constant (Bó của tiền bó hằng) {lean="none: việc đồng nhất bó hóa của tiền bó hằng với bó các ánh xạ hằng địa phương cần tính chất phổ dụng của bó hóa cho cặp này, một việc dài"}
Với mỗi tập $A$, bó hóa của tiền bó hằng $P_A$ là bó hằng $\underline{A}$. Nếu $U$ có $n$ thành phần liên thông và mỗi thành phần đều mở, thì $\underline{A}(U) \cong A^n$.
:::

::: proof
Theo @sec:shv-etale, $\operatorname{Et}(P_A) = X \times A$ với $A$ rời rạc. Các lát cắt liên tục của nó trên $U$ là các ánh xạ liên tục $U \to A$, tức là các hàm hằng địa phương. Một hàm như vậy là hằng trên mỗi tập liên thông, và các thành phần liên thông đều mở, nên hàm đó là một cách chọn một giá trị trên mỗi thành phần.
:::

Trên cả $29$ tôpô trên $3$ điểm, chương trình tìm được $|\underline{\{0, 1\}}(U)| = 2^k$ với một tập mở $U$ có $k$ thành phần liên thông.

## Bó chọc trời

::: definition def:shv-skyscraper (Bó chọc trời)
Cho $x \in X$ và cho $A$ là một tập. **Bó chọc trời** $x_\ast A$ có $x_\ast A(U) = A$ khi $x \in U$ và là một tập một điểm khi $x \notin U$. Các ánh xạ thu hẹp của nó là ánh xạ đồng nhất của $A$ và các ánh xạ đến một điểm.
:::

::: lean def:shv-skyscraper
:::

Đây là một bó: một phủ của một tập mở $U$ với $x \in U$ có một thành viên $U_i$ chứa $x$. Thu hẹp về $U_i$ là ánh xạ đồng nhất của $A$, nên tính địa phương đúng, và một họ tương thích dán được thành phần tử của nó tại đó. Thớ của nó tại $y$ là $A$ khi mọi tập mở quanh $y$ đều chứa $x$, tức là khi $y$ nằm trong bao đóng của $\{x\}$, và là một điểm trong trường hợp ngược lại. @fig:shv-skyscraper cho thấy hai thể hiện, và trên không gian Sierpiński, nơi $\{1\}$ là tập mở, $1_\ast A$ có thớ $A$ tại cả hai điểm.

::: figure fig:shv-skyscraper {fig=f6-shv-skyscraper width=0.95}
Các bó chọc trời. Bên trái: bó chọc trời tại $0$ trên $\mathbb{R}$ với giá trị $A$: $F(U) = A$ khi $0 \in U$, và $F(U)$ là một điểm khi $0 \notin U$. Thớ của nó là $A$ tại $0$ và là một điểm tại mỗi $x \ne 0$. Bên phải: bó chọc trời tại $a$ trên không gian span, với $|A| = 3$. Các tập $F(\varnothing)$, $F(\{a\})$, $F(\{b\})$, $F(\{a, b\})$, $F(X)$ có $1$, $3$, $1$, $3$ và $3$ phần tử. Các thớ là $A$ tại $a$ và tại $c$, và là một điểm tại $b$, vì bao đóng của $\{a\}$ là $\{a, c\}$.
:::

## Bó nhóm abel

Các bó nhóm abel cùng với các cấu xạ của tiền bó nhóm tạo thành một phạm trù $\mathsf{Sh}(X, \mathsf{Ab})$. Cách dựng $F^{\#}$ bảo toàn cấu trúc nhóm, vì các thớ là các nhóm abel và các mầm cộng theo từng điểm.

::: theorem thm:shv-abelian (Các bó nhóm abel tạo thành một phạm trù abel)
Phạm trù $\mathsf{Sh}(X, \mathsf{Ab})$ là phạm trù abel (@def:abc-abelian). Hạt nhân của $\varphi \colon F \to G$ là $U \mapsto \ker \varphi_U$, và đối hạt nhân của nó là bó hóa của tiền bó $U \mapsto G(U) / \varphi_U(F(U))$. Hạt nhân, đối hạt nhân và ảnh giao hoán với việc lấy thớ, và một dãy là khớp khi và chỉ khi nó khớp trên mỗi thớ.
:::

::: proof
Tổng của các cấu xạ được lấy theo từng lát cắt, và $U \mapsto F(U) \times G(U)$ là một bó, chính là tổng trực tiếp. Nếu $\varphi(s)$ bằng $0$ trên mỗi tập của một phủ, thì nó bằng $0$ theo tính địa phương, nên các hạt nhân $\ker \varphi_U$ tạo thành một bó, và đó là hạt nhân trong $\mathsf{Sh}(X, \mathsf{Ab})$. Tiền bó thương $Q$ là một đối hạt nhân trong các tiền bó. Bó hóa là một liên hợp trái, nên nó bảo toàn các đối giới hạn (@thm:adj-preserves-limits), và $Q^{\#}$ là đối hạt nhân trong các bó. Một thớ là một đối giới hạn lọc. Các đối giới hạn lọc và các giới hạn hữu hạn của nhóm abel được tính trên các tập nền, nên chúng giao hoán với nhau theo @thm:lim-filtered-commute, và các đối giới hạn giao hoán với các đối giới hạn. Với $Q_x \cong Q^{\#}_x$, hạt nhân và đối hạt nhân của $\varphi$ có các thớ $\ker \varphi_x$ và $G_x / \varphi_x(F_x)$.

Cho $\varphi$ là một đơn cấu, sao cho hạt nhân của nó bằng $0$. Cấu xạ chính tắc từ $F$ đến hạt nhân của $G \to \operatorname{coker} \varphi$ là một song ánh trên mỗi thớ, vì điều này đúng với nhóm abel. Vậy nó là một đẳng cấu theo @thm:shv-stalks-iso. Một cách đối ngẫu, một toàn cấu là đối hạt nhân của hạt nhân của nó. Tính khớp so sánh một ảnh với một hạt nhân, và cả hai đều giao hoán với việc lấy thớ, nên @thm:shv-stalks-iso quyết định tính khớp trên các thớ.
:::

::: lean thm:shv-abelian
:::

::: example ex:shv-abelian (Hạt nhân và đối hạt nhân của bó)
1. *Một hạt nhân.* Cho $S$ là bó các hàm trơn trên các tập mở của $\mathbb{R}$, và $\partial \colon S \to S$ là phép lấy đạo hàm, một cấu xạ của các bó nhóm abel. Một hàm trơn có đạo hàm $0$ là hằng trên mỗi thành phần liên thông, nên $\ker \partial = \underline{\mathbb{R}}$.
2. *Một đối hạt nhân không cần bó hóa.* Một tập mở của $\mathbb{R}$ là một hợp rời của các khoảng mở, và trên mỗi khoảng, một hàm trơn có một nguyên hàm trơn. Vậy mỗi $\partial_U$ là toàn ánh, đối hạt nhân tiền bó bằng $0$, và $0 \to \underline{\mathbb{R}} \to S \to S \to 0$ khớp trên mọi tập mở.
3. *Một đối hạt nhân cần bó hóa.* Trong @prop:shv-exponential, đối hạt nhân tiền bó của $\exp$ bằng $0$ trên mỗi đĩa nhỏ và khác $0$ trên $\mathbb{C} \setminus \{0\}$. Đối hạt nhân trong $\mathsf{Sh}(X, \mathsf{Ab})$ là bó hóa của nó, và bó hóa này bằng $0$.
:::

Đối hạt nhân cần đến bó hóa: tiền bó thương không nhất thiết là một bó, ngay cả khi mọi ánh xạ trên thớ đều là toàn ánh.

::: proposition prop:shv-exponential (Hàm mũ chỉ là toàn ánh một cách địa phương) {lean="none: các lôgarit địa phương cho tính khớp trên các thớ, nhưng chứng minh rằng ánh xạ đồng nhất của mặt phẳng phức bỏ gốc không có lôgarit liên tục cần một lập luận về số vòng quấn, một việc dài"}
Trên $X = \mathbb{C} \setminus \{0\}$, dãy các bó nhóm abel $0 \to \underline{2 \pi i \mathbb{Z}} \to C(-, \mathbb{C}) \to C(-, \mathbb{C}^\times) \to 0$, với phép nhúng và $f \mapsto \exp \circ f$, là khớp. Ánh xạ $C(X, \mathbb{C}) \to C(X, \mathbb{C}^\times)$ không phải là toàn ánh.
:::

::: proof
Ánh xạ này là một đồng cấu từ phép cộng sang phép nhân. Hạt nhân của nó gồm các hàm liên tục nhận giá trị trong $2 \pi i \mathbb{Z}$, tức là các hàm hằng địa phương. Trên các thớ nó là toàn ánh: với $g \in C(U, \mathbb{C}^\times)$ và $x \in U$, $g$ ánh xạ một đĩa nhỏ quanh $x$ vào đĩa tâm $g(x)$ bán kính $|g(x)|$. Chọn $c \in \mathbb{C}$ với $e^c = g(x)$. Trên đĩa đó, $\ell(w) = c + \operatorname{Log}(w / g(x))$ liên tục, với $\operatorname{Log}$ là lôgarit chính trên nửa mặt phẳng phải, và $\exp \circ \ell$ là ánh xạ đồng nhất. Vậy $\ell \circ g$ là một hàm lôgarit liên tục của $g$ gần $x$. Giả sử $\exp \circ f = z$ trên $X$. Khi đó $f(e^{it}) - it \in 2 \pi i \mathbb{Z}$ liên tục theo $t \in [0, 2 \pi]$, nên nó là hằng. Tại $t = 0$ và $t = 2 \pi$, điều này cho $f(1) = f(1) - 2 \pi i$, một mâu thuẫn.
:::

Vậy đối hạt nhân tiền bó bằng $0$ trên mỗi đĩa nhỏ và khác $0$ trên $X$. Bó hóa của nó bằng $0$, vì các thớ của nó bằng $0$, và dãy là khớp mặc dù $\exp$ không phải là toàn ánh trên các lát cắt toàn cục.

::: check chk:shv-sheafification
1. Bó hóa của tiền bó các hàm liên tục bị chặn trên $\mathbb{R}$ là gì?
2. Trên không gian span, $(a_\ast A)(\{b\})$ là gì, và thớ của $a_\ast A$ tại $c$ là gì?
3. Một cấu xạ giữa các bó nhóm abel là toàn ánh trên mỗi thớ có phải là một toàn cấu trong $\mathsf{Sh}(X, \mathsf{Ab})$ không?
:::

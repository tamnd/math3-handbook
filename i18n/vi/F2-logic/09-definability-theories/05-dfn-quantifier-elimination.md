---
title: Khử lượng từ
source: content/F2-logic/09-definability-theories/05-dfn-quantifier-elimination.md
source_hash: "9602e8bb"
translator: agent
reviewed_by: ""
---

Một công thức không có lượng từ thì dễ hiểu: chân trị của nó chỉ phụ thuộc vào các sự kiện nguyên tử về các biến tự do của nó. Một số lý thuyết có tính chất rằng mỗi công thức tương đương với một công thức không có lượng từ. Mục này chứng minh điều đó cho $\mathrm{DLO}$, bằng một thuật toán, và rút ra ba hệ quả.

## Định nghĩa

::: definition def:dfn-quantifier-elimination (Khử lượng từ)
Một lý thuyết $T$ trong $\mathcal{L}$ có tính chất **khử lượng từ** khi với mỗi công thức $\varphi(x_1, \dots, x_n)$ có một công thức $\psi(x_1, \dots, x_n)$ không có lượng từ sao cho
$$
T \models \forall x_1 \, \cdots \, \forall x_n \, (\varphi \leftrightarrow \psi) .
$$
:::

Với một câu $\varphi$, công thức $\psi$ là một câu không có lượng từ. Nếu $\mathcal{L}$ không có ký hiệu hằng, câu nguyên tử duy nhất của nó là $\bot$, nên $\psi$ tương đương với $\bot$ hoặc với $\neg \bot$. Bổ đề tiếp theo đưa việc khử lượng từ về việc khử từng lượng từ một. Một *literal* là một công thức nguyên tử hoặc phủ định của một công thức nguyên tử.

::: lemma lem:dfn-qe-one (Một lượng từ là đủ)
Cho $T$ là một lý thuyết. Cho $\exists y \, \psi$ là một công thức bất kỳ trong đó $\psi$ là một hội các literal. Giả sử luôn có một công thức $\chi$ không có lượng từ, với các biến tự do nằm trong số các biến tự do của $\exists y \, \psi$, sao cho $T \models \exists y \, \psi \leftrightarrow \chi$ với mọi giá trị của các biến tự do. Khi đó $T$ có tính chất khử lượng từ.
:::

::: proof
Quy nạp theo công thức $\varphi$. Một công thức nguyên tử không có lượng từ. Nếu $\varphi$ và $\varphi'$ tương đương với $\psi$ và $\psi'$ không có lượng từ, thì $\neg \varphi$ và $(\varphi \circ \varphi')$ tương đương với $\neg \psi$ và $(\psi \circ \psi')$. Công thức $\forall y \, \varphi$ tương đương với $\neg \exists y \, \neg \varphi$, nên còn phải xét $\exists y \, \varphi$. Theo giả thiết quy nạp, $\varphi$ tương đương với một công thức $\psi$ không có lượng từ. Đọc các công thức nguyên tử của $\psi$ như các biến mệnh đề. Theo @thm:bool-normal-form, $\psi$ tương đương với một tuyển $\delta_1 \vee \dots \vee \delta_r$ của các hội literal. Lượng từ $\exists y$ phân phối qua $\vee$, nên $\exists y \, \varphi$ tương đương với $\exists y \, \delta_1 \vee \dots \vee \exists y \, \delta_r$, và giả thiết áp dụng được cho mỗi $\exists y \, \delta_i$.
:::

## Thứ tự tuyến tính trù mật

::: theorem thm:dfn-dlo-qe (DLO có tính chất khử lượng từ)
Lý thuyết $\mathrm{DLO}$ có tính chất khử lượng từ.
:::

::: proof
Ta kiểm tra giả thiết của @lem:dfn-qe-one. Cho $\psi$ là một hội các literal theo các biến $y, x_1, \dots, x_n$. Trong một thứ tự tuyến tính, $\neg (u < v)$ tương đương với $(v < u \vee u = v)$, và $\neg (u = v)$ tương đương với $(u < v \vee v < u)$. Sau các phép thay này và luật phân phối, $\psi$ là một tuyển của các hội các công thức nguyên tử $u < v$ và $u = v$. Lại vì $\exists y$ phân phối qua $\vee$, ta có thể lấy $\psi$ là một hội các công thức nguyên tử. Các thành phần của hội không chứa $y$ có thể đưa ra khỏi phạm vi của $\exists y$. Khi đó:

- Nếu $y < y$ là một thành phần của hội, thì $\exists y \, \psi$ tương đương với $\bot$. Một thành phần $y = y$ có thể bỏ đi.
- Nếu $y = x_i$ hoặc $x_i = y$ là một thành phần của hội, thì $\exists y \, \psi$ tương đương với $\psi[x_i / y]$, công thức này không có lượng từ.
- Nếu không, $\psi$ là $\bigwedge_{i \in I} x_i < y \wedge \bigwedge_{j \in J} y < x_j$ với hai tập chỉ số $I, J$.

Trong trường hợp cuối, ta khẳng định rằng $\exists y \, \psi$ tương đương trong $\mathrm{DLO}$ với $\bigwedge_{i \in I, \, j \in J} x_i < x_j$, công thức này là $\neg \bot$ nếu $I$ hoặc $J$ rỗng. Nếu $y$ tồn tại, thì $x_i < y < x_j$ cho $x_i < x_j$ theo tính bắc cầu. Ngược lại, cho $x_i < x_j$ với mọi $i \in I$ và $j \in J$. Nếu $I$ và $J$ đều không rỗng, gọi $x_i$ là số lớn nhất trong các $x_i$ với $i \in I$ và $x_j$ là số nhỏ nhất với $j \in J$. Khi đó $x_i < x_j$, và tính trù mật cho một $y$ nằm giữa chúng. Nếu $J$ rỗng, có $y$ nằm trên $x_i$ lớn nhất, vì không có phần tử lớn nhất. Nếu $I$ rỗng, có $y$ nằm dưới $x_j$ nhỏ nhất, vì không có phần tử nhỏ nhất. Nếu cả hai đều rỗng, phần tử nào cũng được.
:::

@fig:dfn-qe-step cho thấy trường hợp cuối. Chứng minh là một thuật toán, vì mỗi bước là một phép viết lại hữu hạn một công thức.

::: figure fig:dfn-qe-step {fig=f2-dfn-qe-step width=0.95}
Khử một lượng từ trong một thứ tự trù mật: $\exists y \, (x_1 < y \wedge x_2 < y \wedge y < x_3 \wedge y < x_4)$. Các cận dưới $x_1, x_2$ phải đều nằm dưới các cận trên $x_3, x_4$, và khi đó tính trù mật đặt một điểm $y$ vào khe giữa cận dưới lớn nhất và cận trên nhỏ nhất. Vậy công thức tương đương với bốn điều kiện $x_i < x_j$ với $i \in \{1, 2\}$ và $j \in \{3, 4\}$.
:::

::: algorithm alg:dfn-dlo-qe (Khử lượng từ cho thứ tự trù mật)
Đầu vào: một công thức $\varphi$ của $\{<\}$. Đầu ra: một công thức không có lượng từ, với các biến tự do nằm trong số các biến tự do của $\varphi$, tương đương với $\varphi$ trong mỗi mô hình của $\mathrm{DLO}$.

1. nếu $\varphi$ là nguyên tử hoặc $\bot$, trả về $\varphi$; nếu $\varphi$ là $\neg \varphi_1$ hoặc $(\varphi_1 \circ \varphi_2)$, áp dụng thuật toán cho các phần
2. nếu $\varphi$ là $\forall y \, \varphi_1$, áp dụng bước 3 cho $\exists y \, \neg \varphi_1$ và trả về phủ định của kết quả
3. nếu $\varphi$ là $\exists y \, \varphi_1$, áp dụng thuật toán cho $\varphi_1$, và viết kết quả thành một tuyển của các hội các công thức nguyên tử $u < v$ và $u = v$
4. trong mỗi hội: nếu có $y < y$, bỏ hội đó; bỏ mỗi $y = y$; nếu có $y = x$ hoặc $x = y$ với $x \neq y$, đặt $x$ thay cho $y$ ở mọi chỗ. Nếu không, thay các thành phần chứa $y$ bằng $u < w$ với mỗi thành phần $u < y$ và mỗi thành phần $y < w$
5. trả về tuyển của các hội, hoặc $\bot$ nếu không còn hội nào
:::

Hàm `Eliminate` của examples/F2/efgame thực hiện thuật toán. Bước 4 của nó cho một hội như sau:

```go file=examples/F2/efgame/qe.go region=exists
var rest conj
var below, above []string // the y with y < x, and the z with x < z
for _, a := range c {
    switch {
    case a.U == x && a.V == x:
        if a.Less { // x < x is false
            return nil, false
        }
    case !a.Less && (a.U == x || a.V == x): // x = y: put y for x everywhere
        y := a.U
        if y == x {
            y = a.V
        }
        return substitute(c, x, y)
    case a.Less && a.V == x:
        below = append(below, a.U)
    case a.Less && a.U == x:
        above = append(above, a.V)
    default:
        rest = append(rest, a)
    }
}
// some x lies above each y and below each z exactly when each y lies below each z
for _, y := range below {
    for _, z := range above {
        rest = append(rest, atom{true, y, z})
    }
}
return clean(rest)
```

::: example ex:dfn-qe-run (Hai lần khử)
Với $\exists z \, (x < z \wedge z < y)$, hội có $x$ nằm dưới $z$ và $y$ nằm trên nó, nên bước 4 cho $x < y$. Trong một thứ tự trù mật, một điểm nằm giữa $x$ và $y$ tồn tại đúng khi $x < y$.

Với $\forall z \, (z < x \to z < y)$, bước 2 chuyển sang $\exists z \, \neg (z < x \to z < y)$, tức là $\exists z \, (z < x \wedge \neg (z < y))$. Công thức nguyên tử bị phủ định trở thành $y < z \vee y = z$, nên có hai hội. Hội thứ nhất, $z < x \wedge y < z$, cho $y < x$. Hội thứ hai, $z < x \wedge y = z$, cho $y < x$ bằng cách đặt $y$ thay cho $z$. Đầu ra là $\neg (y < x)$. Nói bằng lời: mỗi điểm dưới $x$ đều nằm dưới $y$ đúng khi $x \leq y$.
:::

Các phép thử kiểm tra đầu ra trên các câu và trên các công thức có tới ba biến tự do. Với một câu, đầu ra không có biến, và chân trị của nó là chân trị của câu đó trong $(\mathbb{Q}, <)$. Với một công thức, đầu ra và đầu vào cho cùng chân trị trong $(\mathbb{Q}, <)$ tại mỗi phép gán các giá trị $0, 1, 2, 3$ cho các biến tự do. Các phép gán này cho mọi thứ tự của các biến tự do, và theo @thm:dfn-automorphism, chân trị của một công thức trong $(\mathbb{Q}, <)$ chỉ phụ thuộc vào thứ tự đó.

## Ba hệ quả

Thứ nhất, khử lượng từ cho một chứng minh thứ hai của @prop:dfn-dlo-complete, kèm một thuật toán. Một câu $\sigma$ của $\{<\}$ tương đương trong $\mathrm{DLO}$ với một câu không có lượng từ, câu này được dựng từ $\bot$ bằng các phép nối. Vậy nó tương đương với $\bot$ hoặc với $\neg \bot$, và $\mathrm{DLO} \models \sigma$ hoặc $\mathrm{DLO} \models \neg \sigma$. @alg:dfn-dlo-qe tính ra trường hợp nào.

Thứ hai, ta tìm các tập con định nghĩa được của $\mathbb{Q}$. Một *khoảng* của $\mathbb{Q}$ là một tập $\{ x : c < x < d \}$ với $c, d \in \mathbb{Q} \cup \{-\infty, \infty\}$.

::: proposition prop:dfn-dlo-definable (Các tập con định nghĩa được của các số hữu tỉ)
Một tập con của $\mathbb{Q}$ định nghĩa được trong $(\mathbb{Q}, <)$ với tham số khi và chỉ khi nó là một hợp hữu hạn các điểm và các khoảng.
:::

::: proof
Một điểm $c$ được định nghĩa bởi $x = c$, và một khoảng bởi $c < x \wedge x < d$, bỏ đi thành phần ứng với một đầu vô hạn. Vậy các hợp hữu hạn các điểm và các khoảng là định nghĩa được. Ngược lại, cho $\varphi(x, y_1, \dots, y_m)$ và các tham số $b_1, \dots, b_m$ định nghĩa $X$. Theo @thm:dfn-dlo-qe và @prop:dfn-dlo-complete, $\varphi$ tương đương trong $(\mathbb{Q}, <)$ với một công thức $\psi$ không có lượng từ. Các công thức nguyên tử của nó so sánh $x$ với một $b_j$ nào đó, hoặc hai tham số, hoặc $x$ với chính nó. Các tham số, xếp theo thứ tự $c_1 < \dots < c_k$, cắt $\mathbb{Q}$ thành các điểm $c_i$ và $k + 1$ khoảng giữa chúng, như @fig:dfn-intervals cho thấy. Trên mỗi mảnh này, mỗi công thức nguyên tử của $\psi$ có chân trị không đổi, nên $\psi$ cũng vậy. Vậy $X$ là hợp của một số mảnh.
:::

::: figure fig:dfn-intervals {fig=f2-dfn-intervals width=0.95}
Các tham số $c_1 < c_2 < c_3$ cắt $\mathbb{Q}$ thành ba điểm và bốn khoảng. Một công thức không có lượng từ theo $x$ và các tham số này có chân trị không đổi trên mỗi mảnh. Tập vẽ đậm được định nghĩa bởi $((x < c_1 \vee x = c_2) \vee c_3 < x)$: hợp của khoảng đầu tiên, điểm $c_2$ và khoảng cuối cùng.
:::

Thứ ba, phương pháp này áp dụng được cho các lý thuyết khác. Đặt $\mathcal{L}_P = \{0, S, +, <\} \cup \{ \equiv_m : m \geq 2 \}$, trong đó $x \equiv_m y$ nghĩa là $m$ chia hết hiệu của $x$ và $y$. Gọi $\mathfrak{P}$ là $\mathbb{N}$ với các phép toán và quan hệ này, và gọi *số học Presburger* là $\operatorname{Th}(\mathfrak{P})$. M. Presburger đã chứng minh rằng nó có tính chất khử lượng từ [@presburger1929]. Ta phát biểu điều này mà không chứng minh. Các quan hệ đồng dư là cần thiết: thiếu chúng, $\exists y \, (x = y + y)$ không có công thức tương đương nào không có lượng từ.

Một tập $X \subseteq \mathbb{N}$ là *tuần hoàn từ một điểm nào đó trở đi* khi có $N$ và $p \geq 1$ sao cho với mỗi $x \geq N$, $x \in X$ khi và chỉ khi $x + p \in X$.

::: proposition prop:dfn-presburger-periodic (Các tập định nghĩa được của số học Presburger)
Một tập $X \subseteq \mathbb{N}$ định nghĩa được trong $(\mathbb{N}, +)$ với tham số khi và chỉ khi nó tuần hoàn từ một điểm nào đó trở đi.
:::

::: proof
Cấu trúc $(\mathbb{N}, +)$ định nghĩa $0$ bởi $x + x = x$, thứ tự bởi $\exists z \, (\neg (z = 0) \wedge x + z = y)$, số $1$ như phần tử nhỏ nhất nằm trên $0$, và $x \equiv_m y$ bởi $\exists z \, (x = y + m z \vee y = x + m z)$, trong đó $m z$ là một tổng của $m$ số hạng $z$. Vậy nó định nghĩa cùng các tập như $\mathfrak{P}$. Theo tính chất khử lượng từ của $\mathfrak{P}$, một tập $X$ được định nghĩa bởi $\varphi(x)$ với tham số thì được định nghĩa bởi một công thức không có lượng từ. Các công thức nguyên tử của nó so sánh hai hạng thức $k x + c$ và $k' x + c'$ với $k, k', c, c' \in \mathbb{N}$, bằng $=$, $<$ hoặc $\equiv_m$. Một phép so sánh bằng $=$ hoặc $<$ có chân trị không đổi khi $x$ lớn hơn $c + c'$, vì vế có hệ số của $x$ lớn hơn sẽ thắng. Một phép so sánh bằng $\equiv_m$ là tuần hoàn với chu kỳ $m$. Nếu hai tập tuần hoàn từ $N$ và $N'$ với các chu kỳ $p$ và $p'$, thì giao, hợp và các phần bù của chúng tuần hoàn từ $\max(N, N')$ với chu kỳ $p p'$. Vậy $X$ tuần hoàn từ một điểm nào đó trở đi.

Ngược lại, cho $X$ tuần hoàn từ $N$ với chu kỳ $p$. Khi đó $X$ là hợp của tập hữu hạn $X \cap \{0, \dots, N + p - 1\}$ và các tập $\{ x \geq N : x \equiv_p r \}$ với mỗi $r \in X$ có $N \leq r < N + p$. Mỗi mảnh đều định nghĩa được, vì mỗi số đều định nghĩa được.
:::

::: lean prop:dfn-presburger-periodic
:::

Vậy tập các số chính phương không định nghĩa được trong $(\mathbb{N}, +)$. Vượt qua mọi $N$, khoảng cách giữa hai số chính phương liên tiếp $n^2$ và $(n + 1)^2$ là $2n + 1$, tăng không bị chặn, nên không chu kỳ $p$ nào dùng được. Phép nhân không định nghĩa được từ phép cộng. Chương 10 và 11 cho thấy khi thêm phép nhân vào, các tập định nghĩa được trở nên phong phú hơn nhiều.

::: check chk:dfn-qe
1. Khử lượng từ khỏi $\exists y \, (y < x \wedge y < z)$ trong $\mathrm{DLO}$.
2. $\operatorname{Th}(\mathbb{Z}, <)$ có tính chất khử lượng từ trong $\{<\}$ không? Gợi ý: xét $\exists z \, (x < z \wedge z < y)$ tại các cặp $(0, 1)$ và $(0, 2)$.
3. Tập các số chẵn có định nghĩa được trong $(\mathbb{N}, +)$ không? Còn tập các lũy thừa của $2$ thì sao?
:::

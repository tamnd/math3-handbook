---
title: "Phủ nhãn"
source: content/D14-computational-complexity/12-hardness-of-approximation/05-inap-label-cover.md
source_hash: "1ad9ea4a"
translator: agent
reviewed_by: ""
---

Để có những khoảng cách rộng của bài toán phủ tập hợp, ta cần một bài toán xuất phát tốt hơn MAX-3SAT. Bài toán đó phải có một khoảng cách lớn tùy ý. Trong bài toán này, hai bên chứng minh không thể nói chuyện với nhau, như trong @sec:ipsp-many-provers, và mỗi bên nhận một câu hỏi.

## Một trò chơi với hai phía

::: definition def:inap-label-cover (Phủ nhãn) {lean="none: chỉ dùng cho các phép quy dẫn không có trong thư viện này"}
Một thể hiện $\Gamma$ của [[label-cover-problem|**bài toán phủ nhãn**]] (label cover) gồm

- một đồ thị hữu hạn với phía trái $U$, phía phải $V$ và ít nhất một cạnh. Mỗi cạnh nối một đỉnh của $U$ với một đỉnh của $V$, và cho phép có cạnh song song,
- hai bảng chữ cái hữu hạn không rỗng $\Sigma_U$ và $\Sigma_V$,
- với mỗi cạnh $e = (u, v)$, một hàm $\pi_e : \Sigma_U \to \Sigma_V$.

Một *cách gán nhãn* $\ell$ cho mỗi $u \in U$ một chữ cái của $\Sigma_U$ và mỗi $v \in V$ một chữ cái của $\Sigma_V$. Cách gán nhãn thỏa mãn cạnh $e = (u, v)$ nếu $\pi_e(\ell(u)) = \ell(v)$. Giá trị $\mathrm{val}(\Gamma)$ là tỉ lệ lớn nhất các cạnh mà một cách gán nhãn thỏa mãn.
:::

Hãy đọc $\Gamma$ như một trò chơi. Một trọng tài chọn một cạnh ngẫu nhiên $(u, v)$, hỏi một người chơi về nhãn của $u$ và người chơi kia về nhãn của $v$, rồi so sánh. Xác suất thắng tốt nhất của hai người chơi là $\mathrm{val}(\Gamma)$. Nhãn của $u$ xác định nhãn tốt duy nhất của $v$.

::: example ex:inap-label-cover (Hai cạnh và bốn cạnh)
Cho $U = \{u_1, u_2\}$, $V = \{v\}$, $\Sigma_U = \{0\}$ và $\Sigma_V = \{0, 1\}$. Cạnh $u_1 v$ đòi hỏi nhãn $0$ tại $v$, và cạnh $u_2 v$ đòi hỏi nhãn $1$. Vậy giá trị là $\frac12$.

Một trò chơi thứ hai có $U = \{u_1, u_2\}$, $V = \{v_1, v_2\}$ và cả hai bảng chữ cái đều gồm hai bit. Ba cạnh đòi hỏi hai bit bằng nhau, và cạnh $u_2 v_2$ đòi hỏi hai bit khác nhau (@fig:inap-label-cover). Hãy đi một vòng qua bốn cạnh. Bit sẽ phải thay đổi đúng một lần, nên nhiều nhất ba cạnh được thỏa mãn. Có thể đạt được ba cạnh, và giá trị là $\frac34$.
:::

::: figure fig:inap-label-cover {fig=d14-inap-label-cover width=0.95}
Hai trò chơi của @ex:inap-label-cover. Các đường trong đồ thị của một trò chơi là các cạnh. Các mũi tên nhỏ cho thấy các hàm $\pi_e$ từ các nhãn bên trái tới các nhãn bên phải.
:::

Hàm `Best` tìm giá trị của một trò chơi nhỏ. Kiểu `Game` có các số đỉnh `Left` và `Right`, các kích thước `A` và `B` của hai bảng chữ cái, và danh sách `Edges`. Một cạnh có hai đầu mút `U` và `V` và danh sách `Map` gồm các giá trị của $\pi_e$. Hàm này thử tất cả $|\Sigma_V|^{|V|}$ cách gán nhãn cho phía phải. Với mỗi cách gán nhãn đó, nhãn tốt nhất tại một đỉnh bên trái không phụ thuộc vào các đỉnh bên trái khác.

```go file=examples/D14/approx/labelcover.go region=labels
// Best returns the largest number of satisfied edges and labels that reach it. It tries all labels
// of the right side. For fixed labels there, each left vertex takes its own best label.
func (g Game) Best() (most int, left, right []int) {
    most = -1
    r := make([]int, g.Right)
    for {
        votes := make([]int, g.Left*g.A) // the satisfied edges at u for the label a
        for _, e := range g.Edges {
            for a, b := range e.Map {
                if r[e.V] == b {
                    votes[e.U*g.A+a]++
                }
            }
        }
        sum, l := 0, make([]int, g.Left)
        for u := range l {
            for a := range g.A {
                if votes[u*g.A+a] > votes[u*g.A+l[u]] {
                    l[u] = a
                }
            }
            sum += votes[u*g.A+l[u]]
        }
        if sum > most {
            most, left, right = sum, l, append([]int(nil), r...)
        }
        v := 0 // the next word of labels, counted like a number in base B
        for ; v < g.Right && r[v] == g.B-1; v++ {
            r[v] = 0
        }
        if v == g.Right {
            return most, left, right
        }
        r[v]++
    }
}
```

::: proposition prop:inap-label-gap (Mệnh đề tuyển đối với biến) {lean="none: dựa trên định lý PCP, chưa có trong Mathlib"}
Với mỗi $A \in \mathrm{NP}$ có một hàm, tính được trong thời gian đa thức, đưa $x$ tới một thể hiện $\Gamma_x$ của bài toán phủ nhãn với $|\Sigma_U| = 7$ và $|\Sigma_V| = 2$. Nếu $x \in A$, thì $\mathrm{val}(\Gamma_x) = 1$. Nếu $x \notin A$, thì $\mathrm{val}(\Gamma_x) \leq 1 - \varepsilon_0/3$, với $\varepsilon_0$ của @thm:inap-max-three-sat.
:::

::: proof
Lấy $\varphi_x$ của @cor:pcpg-max-three-sat với $m$ mệnh đề tuyển. Các đỉnh bên trái là các mệnh đề tuyển, và các đỉnh bên phải là các biến. Mỗi mệnh đề tuyển có ba cạnh, mỗi cạnh tới một biến của mệnh đề tuyển đó. Các nhãn của một mệnh đề tuyển là bảy phép gán thỏa mãn mệnh đề tuyển đó, theo một thứ tự cố định. Các nhãn của một biến là hai giá trị của biến. Hàm $\pi_e$ đọc giá trị của biến từ phép gán của mệnh đề tuyển.

Nếu $y$ thỏa mãn $\varphi_x$, hãy gán cho mỗi biến nhãn là giá trị của biến đó trong $y$, và gán cho mỗi mệnh đề tuyển nhãn là hạn chế của $y$. Khi đó mọi cạnh được thỏa mãn. Bây giờ cho $x \notin A$, và cho $\ell$ là một cách gán nhãn. Các nhãn của các biến là một phép gán, và phép gán này vi phạm ít nhất $\varepsilon_0 m$ mệnh đề tuyển. Nhãn của một mệnh đề tuyển như vậy thỏa mãn mệnh đề tuyển đó, nên nhãn khác với phép gán ở ít nhất một trong ba biến. Do đó có ít nhất $\varepsilon_0 m$ trong số $3m$ cạnh bị vi phạm.
:::

## Nhiều câu hỏi cùng một lúc

Để khoảng cách lớn hơn, hãy hỏi $k$ câu hỏi cùng một lúc. Trò chơi $\Gamma^k$ có các đỉnh bên trái $U^k$, các đỉnh bên phải $V^k$ và các bảng chữ cái $\Sigma_U^k$ và $\Sigma_V^k$. Với mỗi danh sách $(e_1, \dots, e_k)$ gồm các cạnh của $\Gamma$, trò chơi có một cạnh từ danh sách các đầu mút bên trái tới danh sách các đầu mút bên phải. Hàm của cạnh này là $(a_1, \dots, a_k) \mapsto (\pi_{e_1}(a_1), \dots, \pi_{e_k}(a_k))$. Vậy hai người chơi thắng một vòng chỉ khi họ thắng cả $k$ câu hỏi.

Nếu $\mathrm{val}(\Gamma) = 1$, thì $\mathrm{val}(\Gamma^k) = 1$. Mỗi người chơi có thể dùng cách gán nhãn tốt nhất ở từng vị trí, nên $\mathrm{val}(\Gamma^k) \geq \mathrm{val}(\Gamma)^k$. Nhưng giá trị có thể lớn hơn.

::: pitfall pit:inap-repetition (Giá trị không được nhân lên)
Một người chơi thấy cả $k$ câu hỏi trước câu trả lời đầu tiên. Vì vậy câu trả lời cho một câu hỏi có thể phụ thuộc vào các câu hỏi khác. Với trò chơi có bốn cạnh trong @ex:inap-label-cover, phương thức `Best` của `Game` tìm được $\mathrm{val}(\Gamma^2) = \frac{10}{16}$, trong khi $\mathrm{val}(\Gamma)^2 = \frac{9}{16}$.
:::

::: theorem thm:inap-raz (Raz, lặp song song) {lean="none: một định lý của Raz, được phát biểu mà không chứng minh"}
Với mọi $\varepsilon > 0$ và mọi kích thước $p$ và $q$ của các bảng chữ cái, có một hằng số $c < 1$ với tính chất sau. Với mỗi thể hiện $\Gamma$ của bài toán phủ nhãn có $|\Sigma_U| = p$, $|\Sigma_V| = q$ và $\mathrm{val}(\Gamma) \leq 1 - \varepsilon$, và với mỗi $k \geq 1$, ta có $\mathrm{val}(\Gamma^k) \leq c^k$.
:::

Đây là [[parallel-repetition-theorem|**định lý lặp song song**]] [@raz1998]. Định lý gốc dành cho mọi trò chơi hai người chơi với một vòng. Ta phát biểu định lý mà không chứng minh. Hằng số $c$ chỉ phụ thuộc vào $\varepsilon$, $p$ và $q$, không phụ thuộc vào kích thước của đồ thị.

::: corollary cor:inap-label-cover (Phủ nhãn với khoảng cách tùy ý) {lean="none: dựa trên một định lý của Raz, được phát biểu mà không chứng minh"}
Theo định lý Raz, khẳng định sau đúng với mỗi $\eta$ sao cho $0 < \eta < 1$. Có các bảng chữ cái hữu hạn $\Sigma_U$, $\Sigma_V$ sao cho việc phân biệt các thể hiện của bài toán phủ nhãn có $\mathrm{val}(\Gamma) = 1$ với các thể hiện có $\mathrm{val}(\Gamma) \leq \eta$ là $\mathrm{NP}$-khó.
:::

::: proof
Gọi $c < 1$ là hằng số ứng với $\varepsilon = \varepsilon_0/3$, $p = 7$ và $q = 2$, và chọn $k$ sao cho $c^k \leq \eta$. Đưa $x$ tới $\Gamma_x^k$, với thể hiện $\Gamma_x$ của @prop:inap-label-gap. Các bảng chữ cái có $7^k$ và $2^k$ chữ cái. Số cạnh là $(3m)^k$. Đây là một đa thức theo $m$, vì $k$ là một hằng số.
:::

Thứ tự của các lựa chọn là quan trọng: trước hết là $\eta$, rồi đến $k$, rồi đến các đầu vào. Nếu $k$ tăng theo đầu vào, thì kích thước $(3m)^k$ không phải là một đa thức. Dinur và Steurer đưa ra một chứng minh ngắn của hệ quả này trực tiếp từ định lý PCP, với một cách phân tích khác cho việc lặp [@dinursteurer2014].

::: check chk:inap-label-cover
1. Trong @prop:inap-label-gap, cách gán nhãn nào cho các đỉnh mệnh đề tuyển là tốt nhất nếu các nhãn của các biến là cố định? Cách gán đó thỏa mãn bao nhiêu trong ba cạnh tại một mệnh đề tuyển bị vi phạm?
2. Trong một thể hiện của bài toán phủ nhãn, mỗi $\pi_e$ là một hàm hằng. Giá trị lớn đến mức nào đối với hai cạnh tại cùng một đỉnh bên phải có hai hằng số khác nhau?
3. Vì sao $\mathrm{val}(\Gamma^k) \leq \mathrm{val}(\Gamma)$ với mỗi $k \geq 1$?
:::

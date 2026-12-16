---
title: Trò chơi Ehrenfeucht-Fraïssé
source: content/F2-logic/09-definability-theories/04-dfn-ef-games.md
source_hash: "2ed960f3"
translator: agent
reviewed_by: ""
---

Tương đương sơ cấp hỏi liệu hai cấu trúc có thỏa cùng các câu hay không. Có vô hạn câu, nên ta không thể kiểm tra từng câu một. Mục này thay các câu bằng một trò chơi giữa hai người chơi, và đếm các lượng từ của một câu bằng số vòng của trò chơi. Trong mục này ngôn ngữ $\mathcal{L}$ chỉ có ký hiệu quan hệ, để các hạng thức của nó đều là biến.

## Hạng lượng từ

::: definition def:dfn-quantifier-rank (Hạng lượng từ)
**Hạng lượng từ** của một công thức $\varphi$ là độ sâu lượng từ $\operatorname{qd}(\varphi)$ của nó ở Chương 5: số lớn nhất các lượng từ lồng nhau. Ta viết $\mathfrak{A} \equiv_n \mathfrak{B}$ khi $\mathfrak{A}$ và $\mathfrak{B}$ thỏa cùng các câu có hạng lượng từ nhiều nhất $n$.
:::

Vậy $\mathfrak{A} \equiv \mathfrak{B}$ đúng khi $\mathfrak{A} \equiv_n \mathfrak{B}$ với mỗi $n$. Câu $\forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y))$ có hạng $3$. Câu $(\exists x \, P(x) \wedge \exists y \, \neg P(y))$ có hạng $1$, vì các lượng từ của nó đứng cạnh nhau, không lồng nhau.

::: lemma lem:dfn-finitely-many (Hữu hạn công thức ở mỗi hạng)
Cho $\mathcal{L}$ hữu hạn và chỉ có quan hệ, và cho $k, n \geq 0$. Sai khác tương đương logic, chỉ có hữu hạn công thức có hạng nhiều nhất $n$ với các biến tự do nằm trong số $x_1, \dots, x_k$.
:::

::: proof
Quy nạp theo $n$. Với $n = 0$, có hữu hạn công thức nguyên tử theo $x_1, \dots, x_k$, vì $\mathcal{L}$ hữu hạn và mỗi hạng thức là một biến. Giả sử có $m$ công thức như vậy. Một công thức không có lượng từ là một tổ hợp mệnh đề của chúng, và chân trị của nó chỉ phụ thuộc vào chân trị của $m$ công thức nguyên tử đó. Vậy có nhiều nhất $2^{2^m}$ công thức như vậy sai khác tương đương, theo lập luận của @thm:bool-normal-form.

Với $n + 1$, một công thức có hạng nhiều nhất $n + 1$ là một tổ hợp mệnh đề của các công thức nguyên tử và các công thức $\exists y \, \psi$ và $\forall y \, \psi$ với $\psi$ có hạng nhiều nhất $n$. Theo @prop:fol-renaming, ta có thể lấy $y = x_{k + 1}$. Theo giả thiết quy nạp, sai khác tương đương chỉ có hữu hạn $\psi$ như vậy theo $x_1, \dots, x_{k + 1}$, nên có hữu hạn công thức $\exists x_{k + 1} \, \psi$ và $\forall x_{k + 1} \, \psi$. Các tổ hợp mệnh đề của chúng, sai khác tương đương, cũng chỉ có hữu hạn.
:::

## Trò chơi

Cho $\mathfrak{A}$ và $\mathfrak{B}$ là các $\mathcal{L}$-cấu trúc và $n \geq 0$. Trò chơi $n$ vòng có hai người chơi, *Spoiler* (người phá) và *Duplicator* (người nhân bản). Ở mỗi vòng, Spoiler chọn một trong hai cấu trúc và một phần tử của nó, và Duplicator đáp lại bằng một phần tử của cấu trúc kia. Sau $n$ vòng có các phần tử $a_1, \dots, a_n \in A$ và $b_1, \dots, b_n \in B$, trong đó $a_i$ và $b_i$ được chọn ở vòng $i$. Spoiler cố chỉ ra một chỗ khác nhau giữa hai cấu trúc, còn Duplicator cố che giấu nó.

Một ánh xạ $p$ từ một tập hữu hạn $\{a_1, \dots, a_k\} \subseteq A$ vào $B$ với $p(a_i) = b_i$ là một *đẳng cấu bộ phận* khi hai điều kiện được thỏa. Thứ nhất, $a_i = a_j$ đúng khi $b_i = b_j$. Thứ hai, $\mathfrak{A} \models R[a_{i_1}, \dots, a_{i_r}]$ đúng khi $\mathfrak{B} \models R[b_{i_1}, \dots, b_{i_r}]$, với mỗi ký hiệu quan hệ $R$ có số ngôi $r$ và mọi chỉ số. Nói cách khác, $a_1, \dots, a_k$ và $b_1, \dots, b_k$ thỏa cùng các công thức nguyên tử theo $x_1, \dots, x_k$.

::: definition def:dfn-ef-game (Trò chơi Ehrenfeucht-Fraïssé)
Trong **trò chơi Ehrenfeucht-Fraïssé** $n$ vòng trên $\mathfrak{A}$ và $\mathfrak{B}$, Duplicator thắng một ván khi $a_i \mapsto b_i$ là một đẳng cấu bộ phận ở cuối ván. Với $a \in A^k$ và $b \in B^k$, Duplicator *thắng từ* $(a, b)$ *khi còn* $n$ *vòng* khi:

1. ánh xạ $a_i \mapsto b_i$ là một đẳng cấu bộ phận; và
2. nếu $n > 0$, thì với mỗi $a' \in A$ có $b' \in B$, và với mỗi $b' \in B$ có $a' \in A$, sao cho Duplicator thắng từ $(a a', b b')$ khi còn $n - 1$ vòng.

Ở đây $a a'$ là bộ $a$ có thêm $a'$ ở cuối. Duplicator *thắng trò chơi* $n$ vòng khi Duplicator thắng từ vị trí rỗng khi còn $n$ vòng, và ta viết $\mathfrak{A} \sim_n \mathfrak{B}$.
:::

Mệnh đề thứ hai nói một chiến lược thắng của Duplicator là gì: một cách đáp lại mỗi nước đi của Spoiler mà vẫn giữ được một vị trí thắng. Thu hẹp của một đẳng cấu bộ phận là một đẳng cấu bộ phận, nên việc kiểm tra mệnh đề 1 ở mỗi vòng không thêm gì so với việc kiểm tra ở cuối ván.

::: theorem thm:dfn-ef (Định lý Ehrenfeucht-Fraïssé)
Cho $\mathfrak{A}$ và $\mathfrak{B}$ là các cấu trúc của một ngôn ngữ chỉ có quan hệ, $a \in A^k$, $b \in B^k$ và $n \geq 0$.

1. Nếu Duplicator thắng từ $(a, b)$ khi còn $n$ vòng, thì $\mathfrak{A} \models \varphi[a]$ khi và chỉ khi $\mathfrak{B} \models \varphi[b]$, với mỗi công thức $\varphi(x_1, \dots, x_k)$ có hạng nhiều nhất $n$.
2. Nếu $\mathcal{L}$ hữu hạn, chiều ngược lại cũng đúng.

Đặc biệt, $\mathfrak{A} \sim_n \mathfrak{B}$ kéo theo $\mathfrak{A} \equiv_n \mathfrak{B}$, và với một ngôn ngữ hữu hạn chỉ có quan hệ thì hai điều này tương đương.
:::

::: proof
Cả hai phần đều chứng minh bằng quy nạp theo $n$. Với $n = 0$, các công thức hạng $0$ là các tổ hợp mệnh đề của các công thức nguyên tử, và điều kiện của một đẳng cấu bộ phận nói rằng $a$ và $b$ thỏa cùng các công thức nguyên tử.

Phần 1, bước tới $n + 1$. Cho Duplicator thắng từ $(a, b)$ khi còn $n + 1$ vòng. Các công thức $\varphi$ mà $a$ và $b$ cho cùng chân trị đóng với các phép nối. Vậy chỉ cần xét các công thức nguyên tử, mà mệnh đề 1 xử lý, và các công thức $\exists y \, \psi$ và $\forall y \, \psi$ với $\psi$ có hạng nhiều nhất $n$. Theo @prop:fol-renaming, ta có thể lấy $y = x_{k + 1}$. Cho $\mathfrak{A} \models \exists x_{k + 1} \, \psi [a]$, với một nhân chứng $a'$. Cho Spoiler đi $a'$, và gọi $b'$ là nước đáp thắng. Theo giả thiết quy nạp, $\mathfrak{B} \models \psi[b b']$, nên $\mathfrak{B} \models \exists x_{k + 1} \, \psi [b]$. Chiều từ $\mathfrak{B}$ sang $\mathfrak{A}$ cũng vậy khi đổi vai trò hai cấu trúc, và $\forall x_{k + 1} \, \psi$ tương đương với $\neg \exists x_{k + 1} \, \neg \psi$.

Phần 2, bước tới $n + 1$. Cho $a$ và $b$ thỏa cùng các công thức có hạng nhiều nhất $n + 1$. Mệnh đề 1 đúng theo trường hợp hạng $0$. Cho Spoiler đi $a' \in A$. Theo @lem:dfn-finitely-many, chọn hữu hạn công thức $\varphi_1, \dots, \varphi_r$ có hạng nhiều nhất $n$ theo $x_1, \dots, x_{k + 1}$ sao cho mỗi công thức như vậy tương đương với một trong số chúng. Gọi $\theta$ là hội của các $\varphi_i$ với $\mathfrak{A} \models \varphi_i[a a']$ và các $\neg \varphi_i$ với $\mathfrak{A} \not\models \varphi_i[a a']$. Khi đó $\theta$ có hạng nhiều nhất $n$ và $\mathfrak{A} \models \exists x_{k + 1} \, \theta [a]$. Công thức này có hạng nhiều nhất $n + 1$, nên $\mathfrak{B} \models \exists x_{k + 1} \, \theta [b]$, với một nhân chứng $b'$. Khi đó $a a'$ và $b b'$ thỏa cùng các $\varphi_i$, nên chúng thỏa cùng các công thức có hạng nhiều nhất $n$. Theo giả thiết quy nạp, Duplicator thắng từ $(a a', b b')$ khi còn $n$ vòng. Một nước đi của Spoiler trong $\mathfrak{B}$ được xử lý theo cùng cách.
:::

Phần 1 không cần tính hữu hạn, nên nó áp dụng được cho các ngôn ngữ vô hạn và các cấu trúc vô hạn. Để chỉ ra rằng hai cấu trúc tương đương sơ cấp, chỉ cần cho Duplicator một chiến lược thắng với mỗi $n$.

## Thứ tự tuyến tính hữu hạn

Với $m \geq 1$, gọi $L_m$ là thứ tự tuyến tính $(\{1, \dots, m\}, <)$. Kết quả tiếp theo nói rằng các câu có hạng nhỏ không phân biệt được các thứ tự hữu hạn lớn.

::: proposition prop:dfn-linear-orders-rank (Các thứ tự hữu hạn lớn trông giống nhau)
Cho $n \geq 0$, và cho $m, k \geq 2^n - 1$. Khi đó $L_m \equiv_n L_k$.
:::

::: proof
Theo @thm:dfn-ef, chỉ cần cho Duplicator một chiến lược thắng $n$ vòng. Thêm vào $L_m$ hai điểm phụ $0$ và $m + 1$, và vào $L_k$ các điểm $0$ và $k + 1$, và coi chúng như đã được chọn trước trò chơi, với $0$ ghép với $0$ và $m + 1$ ghép với $k + 1$. Đặt $d(u, v) = |u - v|$. Duplicator giữ tính chất sau sau vòng $i$, với hai điểm đã chọn bất kỳ $u, v$ của $L_m$ có các điểm tương ứng $u', v'$:
$$
u < v \iff u' < v' , \qquad \text{và} \qquad d(u, v) = d(u', v') \ \text{ hoặc cả hai đều ít nhất là } 2^{n - i} .
$$
Trước vòng $1$ nó đúng, vì $d(0, m + 1) = m + 1 \geq 2^n$ và $d(0, k + 1) \geq 2^n$.

Cho tính chất đúng sau vòng $i$, và cho Spoiler chọn $x$ trong $L_m$ ở vòng $i + 1$. Trường hợp $L_k$ là đối xứng. Đặt $e = 2^{n - i - 1}$. Nếu $x$ đã được chọn trước đó, Duplicator đáp lại bằng điểm tương ứng của nó. Nếu không, gọi $u < x < v$ là các điểm đã chọn gần $x$ nhất ở mỗi phía, với các điểm tương ứng $u' < v'$.

- Nếu $d(u, v) = d(u', v')$, đáp $x' = u' + (x - u)$.
- Nếu không, cả hai đều ít nhất là $2e$. Nếu $d(u, x) < e$, đáp $x' = u' + d(u, x)$. Nếu $d(x, v) < e$, đáp $x' = v' - d(x, v)$. Nếu cả hai đều ít nhất là $e$, đáp $x' = u' + e$.

Trong mỗi trường hợp $u' < x' < v'$, và các khoảng cách từ $x'$ tới $u'$ và $v'$ bằng các khoảng cách từ $x$ tới $u$ và $v$ hoặc ít nhất là $e$. Chẳng hạn, trong trường hợp thứ hai $d(x', v') = d(u', v') - d(u, x) \geq 2e - e$. Điểm $x'$ nằm giữa các điểm tương ứng của các láng giềng gần nhất của $x$, nên nó có cùng vị trí như $x$ so với mọi điểm đã chọn. Với một điểm đã chọn $w > v$ có điểm tương ứng $w'$, $d(x, w) = d(x, v) + d(v, w)$ và $d(x', w') = d(x', v') + d(v', w')$. Trong mỗi cặp số hạng, hai số bằng nhau hoặc cả hai đều ít nhất là $e$, nên các tổng bằng nhau hoặc cả hai đều ít nhất là $e$. Các điểm dưới $u$ được xử lý theo cùng cách. Vậy tính chất đúng sau vòng $i + 1$. Sau vòng $n$, cận là $2^0 = 1$. Hai điểm cách nhau ít nhất $1$ thì khác nhau, nên các điểm đã chọn bằng nhau đúng khi các điểm tương ứng của chúng bằng nhau, và thứ tự được giữ. Vậy ánh xạ là một đẳng cấu bộ phận.
:::

Cận $2^n - 1$ là chặt. Nếu $m < 2^n - 1$ và $m \neq k$, Spoiler thắng trò chơi $n$ vòng trên $L_m$ và $L_k$, bằng cách chia đôi các khe (@exr:dfn-linear-orders-sharp). @fig:dfn-ef-game cho thấy một ván ba vòng trên $L_8$ và $L_9$.

::: figure fig:dfn-ef-game {fig=f2-dfn-ef-game width=0.95}
Một ván ba vòng trên $L_8$ (trên) và $L_9$ (dưới), với Duplicator chơi theo chiến lược của @prop:dfn-linear-orders-rank. Các điểm đầu mút $0$ và $m + 1$ được vẽ rỗng. Vòng 1: Spoiler đi $4$ trong $L_8$, và Duplicator đáp $4$. Vòng 2: Spoiler đi $7$ trong $L_9$, cách cả hai láng giềng ít nhất $2$, và Duplicator đáp $4 + 2 = 6$. Vòng 3: Spoiler đi $5$ trong $L_8$, và Duplicator đáp $5$. Các cặp đã ghép có cùng thứ tự, nên Duplicator thắng.
:::

::: proposition prop:dfn-even-not-definable (Tính chẵn không phải là bậc nhất)
Không có câu $\sigma$ nào của $\{<\}$ sao cho, với mỗi $m \geq 1$, $L_m \models \sigma$ khi và chỉ khi $m$ chẵn.
:::

::: proof
Cho $\sigma$ có hạng $n$. Theo @prop:dfn-linear-orders-rank, $L_{2^n}$ và $L_{2^n + 1}$ thỏa cùng các câu có hạng nhiều nhất $n$, nên $\sigma$ hoặc đúng trong cả hai hoặc không đúng trong cái nào. Một trong hai cỡ là chẵn và cỡ kia là lẻ.
:::

Tính compact không chứng minh được điều này, vì tự nó không nói gì về lớp các cấu trúc hữu hạn. Trò chơi cho đúng số vòng mà mỗi cặp thứ tự cần.

## Quyết định trò chơi bằng tìm kiếm

Với các cấu trúc hữu hạn, định nghĩa của một vị trí thắng là một phép đệ quy, và một chương trình có thể đi theo nó. Số vị trí tăng nhanh theo $n$, nhưng nhiều vị trí được gặp nhiều lần, nên chương trình lưu mỗi câu trả lời vào một bảng.

::: algorithm alg:dfn-ef-game (Người thắng của trò chơi)
Đầu vào: các cấu trúc hữu hạn $\mathfrak{A}$ và $\mathfrak{B}$ của một ngôn ngữ hữu hạn chỉ có quan hệ, các bộ $a \in A^k$ và $b \in B^k$, và $n \geq 0$. Đầu ra: liệu Duplicator có thắng từ $(a, b)$ khi còn $n$ vòng hay không.

1. nếu $a_i \mapsto b_i$ không phải là một đẳng cấu bộ phận, trả về không
2. nếu $n = 0$, trả về có
3. nếu bảng đã có câu trả lời cho $(a, b, n)$, trả về nó
4. với mỗi $a' \in A$: nếu không $b' \in B$ nào cho có với $(a a', b b', n - 1)$, lưu và trả về không
5. với mỗi $b' \in B$: nếu không $a' \in A$ nào cho có với $(a a', b b', n - 1)$, lưu và trả về không
6. lưu và trả về có
:::

Phương thức `Duplicator` của examples/F2/efgame thực hiện thuật toán:

```go file=examples/F2/efgame/efgame.go region=search
if !Partial(g.Lang, g.A, g.B, a, b) {
    return false
}
if n == 0 {
    return true
}
key := fmt.Sprint(a, b, n)
if w, ok := g.memo[key]; ok {
    return w
}
win := true
// Spoiler chooses x in A, and Duplicator needs an answer y in B; then the same with the sides exchanged.
for x := 0; x < g.A.N && win; x++ {
    win = slices.ContainsFunc(seq(g.B.N), func(y int) bool {
        return g.Duplicator(append(slices.Clone(a), x), append(slices.Clone(b), y), n-1)
    })
}
for y := 0; y < g.B.N && win; y++ {
    win = slices.ContainsFunc(seq(g.A.N), func(x int) bool {
        return g.Duplicator(append(slices.Clone(a), x), append(slices.Clone(b), y), n-1)
    })
}
g.memo[key] = win
return win
```

Các phép thử chạy chương trình trên $L_m$ và $L_k$ với $n \leq 3$ và $1 \leq m, k \leq 9$. Chúng xác nhận @prop:dfn-linear-orders-rank, và xác nhận rằng Spoiler thắng trong mỗi trường hợp với $m \neq k$ và $\min(m, k) < 2^n - 1$, nên cận là chặt trong phạm vi này.

::: check chk:dfn-ef-games
1. Hạng lượng từ của $\forall x \, (\exists y \, (x < y) \wedge \exists y \, \exists z \, (y < z \wedge z < x))$ là bao nhiêu?
2. Ai thắng trò chơi $2$ vòng trên $L_2$ và $L_3$? Mô tả một chiến lược thắng.
3. Chứng minh rằng Duplicator thắng trò chơi $1$ vòng trên hai thứ tự tuyến tính bất kỳ.
:::

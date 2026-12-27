---
title: "Những cây có hướng"
source: content/C7-combinatorial-optimization/03-paths-trees/07-spst-arborescences.md
source_hash: "9aab250b"
translator: agent
reviewed_by: ""
---

Một nguồn $r$ gửi một tin đến mọi đỉnh khác của một đồ thị có hướng. Mỗi đỉnh phải nhận tin đúng một lần, qua một cung, rồi chuyển tiếp. Những cung nào có tổng chi phí nhỏ nhất? Thuật toán Kruskal không giúp được, vì ở đây hướng có vai trò. Ta hãy thử với đồ thị có hướng ở bên trái của @fig:spst-contraction. Nó có gốc $r$, các đỉnh 1, 2, 3, 4 và các cung sau.

| cung | $r \to 1$ | $r \to 2$ | $r \to 4$ | $1 \to 2$ | $2 \to 3$ | $3 \to 1$ | $3 \to 4$ | $4 \to 2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chi phí | 8 | 6 | 6 | 2 | 1 | 3 | 4 | 8 |

Mỗi đỉnh từ 1 đến 4 cần một cung đi vào. Các cung rẻ nhất là $3 \to 1$, $1 \to 2$, $2 \to 3$ và $3 \to 4$, với các chi phí 3, 2, 1 và 4. Vậy mỗi nghiệm tốn ít nhất 10. Nhưng các cung $1 \to 2$, $2 \to 3$, $3 \to 1$ tạo thành một chu trình, và tin không bao giờ vào được đó.

Vậy phải có một cung từ ngoài đi vào nhóm $\{1, 2, 3\}$. Nếu nó đi vào tại 1, thì không cần cung $3 \to 1$ nữa, nên chi phí thêm là $8 - 3 = 5$ cho $r \to 1$. Với $r \to 2$, số này là $6 - 2 = 4$, và với $4 \to 2$ là $8 - 2 = 6$. Lối vào tốt nhất tốn thêm 4. Ta được các cung $r \to 2$, $2 \to 3$, $3 \to 1$, $3 \to 4$ với chi phí $6 + 1 + 3 + 4 = 14$.

::: figure fig:spst-contraction {fig=c7-spst-contraction width=0.95}
Một phép co. Bên trái: cung rẻ nhất đi vào mỗi đỉnh được vẽ đậm, và ba trong các cung này tạo thành một chu trình. Ở giữa: chu trình được co thành đỉnh $w$, và mỗi cung mang chi phí của nó trừ đi chi phí của cung rẻ nhất đi vào cùng đỉnh với nó. Bên phải: cung tốt nhất vào $w$ đi vào chu trình tại 2, nên cung từ 1 đến 2 bị bỏ. Các cung đậm tốn 14.
:::

## Phép co

Cho $r$ là một đỉnh của một đồ thị có hướng $D$. Trong chương này, một *cây có hướng từ gốc* $r$ là một tập cung $F$ có ba tính chất. Không cung nào của $F$ đi vào $r$, có đúng một cung của $F$ đi vào mỗi đỉnh khác, và mỗi đỉnh tới được từ $r$ bằng các cung của $F$. Vậy các cung dẫn ra xa $r$. Trong @def:gmx-arborescence, các cung dẫn về gốc. Đảo chiều mọi cung thì hai khái niệm đổi chỗ cho nhau. Một **cây có hướng từ gốc có chi phí nhỏ nhất** là một cây như vậy có tổng chi phí nhỏ nhất.

Có thể thay điều kiện thứ ba. Cho $F$ là một tập có đúng một cung đi vào mỗi đỉnh $v \ne r$ và không có cung nào đi vào $r$. *Khi đó $F$ là một cây có hướng từ gốc khi và chỉ khi $F$ không chứa chu trình.* Thật vậy, hãy đi ngược từ $v$ theo các cung của $F$. Nếu không có chu trình, thì không đỉnh nào xuất hiện hai lần, nên hành trình phải kết thúc, và nó chỉ có thể kết thúc ở $r$. Nếu có một chu trình, thì đi ngược từ một đỉnh trên chu trình không bao giờ rời khỏi nó, và $r$ không nằm trên chu trình đó.

::: algorithm alg:spst-edmonds-arborescence (Cây có hướng từ gốc rẻ nhất bằng phép co) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: một đồ thị có hướng $D$ với các chi phí thực $c$ và một gốc $r$ mà từ đó tới được mỗi đỉnh.
1. Xóa mọi khuyên và mọi cung đi vào $r$. Với mỗi đỉnh $v \ne r$, chọn một cung rẻ nhất $a_v$ đi vào $v$, và cho $m(v)$ là chi phí của nó.
2. Nếu các cung đã chọn không chứa chu trình, trả về các cung này.
3. Nếu không, cho $W$ là tập các đỉnh trên một chu trình gồm các cung đã chọn. Cho mỗi cung $a = (u, v)$ chi phí $c'(a) = c(a) - m(v)$. Xóa các cung có cả hai đầu trong $W$, và co $W$ thành một đỉnh $w$.
4. Tìm một cây có hướng từ gốc rẻ nhất $F'$ của đồ thị có hướng nhỏ hơn bằng chính thuật toán này.
5. Đúng một cung của $F'$ đi vào $w$. Trong $D$, nó đi vào một đỉnh $v \in W$. Trả về các cung của $F'$ và các cung $a_u$ với $u \in W \setminus \{v\}$.
:::

Bước 5 là phần sau đây của chương trình. Danh sách `pos` dẫn từ các cung của đồ thị có hướng nhỏ hơn trở về các cung của đồ thị lớn hơn.

```go file=examples/C7/paths/arborescence.go region=expand
var out []int
entry := -1 // the vertex of the cycle that the arborescence of the contracted digraph enters
for _, j := range sub {
    out = append(out, pos[j])
    if v := arcs[pos[j]].To; cycle[v] {
        entry = v
    }
}
for v := range n {
    if cycle[v] && v != entry {
        out = append(out, in[v])
    }
}
```

::: theorem thm:spst-arborescence (Cây có hướng từ gốc rẻ nhất) {lean="none: Mathlib không có cây có hướng từ gốc với trọng số; được các phép thử Go kiểm tra"}
Cho $D$ là một đồ thị có hướng có $n$ đỉnh, $m$ cung và các chi phí thực $c$, và cho mỗi đỉnh đều tới được từ $r$.

1. @alg:spst-edmonds-arborescence trả về một cây có hướng từ gốc $r$ rẻ nhất, trong $O(nm)$ bước.
2. Nếu các chi phí là số nguyên không âm, thì chi phí nhỏ nhất của một cây có hướng từ gốc là số lớn nhất các tập khác rỗng $U \subseteq V \setminus \{r\}$, được phép lặp lại, sao cho mỗi cung $a$ đi vào nhiều nhất $c(a)$ tập trong số đó.
:::

::: proof
Cho $F$ là tập được trả về. Ta chứng minh bằng quy nạp theo $n$ rằng $F$ là một cây có hướng từ gốc, và có những số $y_U$ cho các tập khác rỗng $U \subseteq V \setminus \{r\}$ với các tính chất sau.

- (a) $y_U \ge 0$ nếu $\lvert U \rvert \ge 2$. Nếu $c \ge 0$, thì mọi $y_U \ge 0$. Nếu các chi phí là số nguyên, thì các $y_U$ cũng vậy.
- (b) Với mỗi cung $a$ không phải là khuyên và không đi vào $r$, các số $y_U$ của những tập mà $a$ đi vào có tổng nhiều nhất bằng $c(a)$. Với $a \in F$, tổng này bằng $c(a)$.
- (c) Nếu $y_U \ne 0$, thì đúng một cung của $F$ đi vào $U$.

*Vì sao như vậy là đủ.* Cho $F''$ là một cây có hướng từ gốc bất kỳ. Ít nhất một cung của nó đi vào $U$, vì $U$ tới được từ $r$, và đúng một cung nếu $U$ có một đỉnh. Theo (b) và (a),
$$ c(F'') \ge \sum_{a \in F''} \ \sum_{U : \, a \in \delta^-(U)} y_U = \sum_U y_U \lvert F'' \cap \delta^-(U) \rvert \ge \sum_U y_U . $$ {#eq:spst-arborescence-bound}
Với $F$, cả hai bất đẳng thức là đẳng thức theo (b) và (c). Vậy $F$ là một cây có hướng từ gốc rẻ nhất.

*Không có chu trình.* Nếu các cung đã chọn không chứa chu trình, thì $F$ là một cây có hướng từ gốc, như ta đã thấy. Đặt $y_{\{v\}} = m(v)$ và $y_U = 0$ cho các tập lớn hơn. Trong các tập một đỉnh, một cung đi vào $v$ chỉ đi vào $\{v\}$, và nó tốn ít nhất $m(v)$. Vậy (a), (b) và (c) đúng.

*Có chu trình.* Mỗi đỉnh của đồ thị có hướng nhỏ hơn $D'$ tới được từ $r$. Theo giả thiết quy nạp, $F'$ là một cây có hướng từ gốc của $D'$, với các số $y'$ cho các chi phí $c' \ge 0$. Theo (a), mọi $y'$ đều không âm. Mỗi đỉnh $u \in W$ có đúng một cung đi vào trong $F$: tại $v$ đó là cung lấy từ $F'$, và tại các đỉnh khác đó là $a_u$. Hãy đi theo một đường đi của $F'$ từ $r$. Khi nó đi vào $w$, thì trong $D$, chính cung ấy đi vào $W$ tại $v$, và từ $v$ các cung đã chọn dẫn vòng theo chu trình đến phần còn lại của $W$. Vậy mỗi đỉnh tới được bằng các cung của $F$, và $F$ là một cây có hướng từ gốc. Một tập đỉnh $U'$ của $D'$ ứng với một tập đỉnh $U$ của $D$, trong đó $w$ được thay bằng $W$. Đặt $y_U = y'_{U'}$ cho các tập này và 0 cho các tập khác. Sau đó cộng $m(v)$ vào $y_{\{v\}}$ với mỗi $v \ne r$.

Chỉ các số của những tập một đỉnh có thể trở nên âm, và chỉ khi có $m(v) < 0$. Vậy (a) đúng. Với (b), cho $a = (u, v)$. Nếu cả hai đầu ở trong $W$, thì $a$ đi vào $\{v\}$ và không đi vào tập nào khác có mang số, và tổng là $m(v) \le c(a)$. Tổng bằng $c(a)$ nếu $a$ được chọn. Nếu không phải cả hai đầu ở trong $W$, thì $a$ là một cung của $D'$, và tổng của nó ở đó nhiều nhất bằng $c'(a)$. Trong $D$, ta cộng thêm $m(v)$, nên tổng nhiều nhất bằng $c'(a) + m(v) = c(a)$, với đẳng thức khi $a \in F'$. Với (c), các tập một đỉnh thì rõ. Các cung của $F$ không thuộc $F'$ có cả hai đầu trong $W$, nên chúng không đi vào tập $U$ nào ứng với một $U'$. Vậy các cung của $F$ đi vào $U$ là các cung của $F'$ đi vào $U'$, và có đúng một cung như vậy nếu $y'_{U'} \ne 0$.

*Thời gian.* Mỗi vòng, không kể lời gọi đệ quy, cần $O(m)$ bước, vì $n - 1 \le m$. Mỗi phép co bỏ đi ít nhất một đỉnh, nên có nhiều nhất $n$ vòng.

*Phần 2.* Ta đếm như trong chứng minh của @thm:spst-cut-packing. Nếu cho $k$ tập và mỗi cung đi vào nhiều nhất $c(a)$ tập trong số đó, thì mỗi cây có hướng từ gốc có một cung đi vào mỗi tập, và phép đếm cho chi phí ít nhất bằng $k$. Ngược lại, lấy $y_U$ bản sao của mỗi tập $U$. Theo (b), mỗi cung đi vào nhiều nhất $c(a)$ bản. Một khuyên và một cung đi vào $r$ không đi vào bản nào. Số các bản sao là $\sum_U y_U = c(F)$.
:::

Trong ví dụ, các số là $y_{\{1\}} = 3$, $y_{\{2\}} = 2$, $y_{\{3\}} = 1$, $y_{\{4\}} = 4$ và $y_{\{1, 2, 3\}} = 4$. Cung $r \to 2$ đi vào $\{2\}$ và $\{1, 2, 3\}$, và $2 + 4 = 6$ là chi phí của nó. Cung $r \to 1$ có tổng $3 + 4 = 7 < 8$. Cung $4 \to 2$ có tổng $2 + 4 = 6 < 8$, và $r \to 4$ có tổng $4 < 6$. Cộng tất cả các số được 14.

Phần 2 là một định lý của Fulkerson [@fulkerson1974]. Nó nói rằng với $c \ge 0$, bài toán
$$ \min cx \quad \text{với ràng buộc} \quad x \ge 0, \quad x(\delta^-(U)) \ge 1 \ \ (\emptyset \ne U \subseteq V \setminus \{r\}) $$ {#eq:spst-directed-cuts}
có một nghiệm tối ưu là một cây có hướng từ gốc, và các số $y_U$ là một nghiệm đối ngẫu (@prop:pldy-duality). Hãy so sánh nó với @sec:spst-cut-relaxation, nơi một lát cắt cần một đơn vị từ các cạnh và giá trị có thể chỉ hơn một nửa giá trị thật một chút. Thay mỗi cạnh của một đồ thị bằng hai cung có chi phí của cạnh đó, và chọn một gốc $r$ bất kỳ. Khi đó cây có hướng từ gốc rẻ nhất có cùng chi phí với cây khung rẻ nhất, và bài toán nới lỏng @eq:spst-directed-cuts cho đúng giá trị. *Hướng của các cung khép lại khe này.*

::: pitfall pit:spst-prim (Lấy cung kế tiếp rẻ nhất là sai)
Với đồ thị, ta có thể bắt đầu từ $r$ và luôn thêm cạnh rẻ nhất đi ra khỏi cây hiện có. Với đồ thị có hướng, cách này thất bại. Lấy các cung $r \to a$ với chi phí 2, $r \to b$ với chi phí 3 và $b \to a$ với chi phí 0. Quy tắc này lấy $r \to a$ trước và trả 5. Các cung $r \to b$ và $b \to a$ tốn 3.
:::

Một cây có hướng từ gốc gồm các đường đi ngắn nhất từ $r$ lại là một chuyện khác nữa. Nó làm cho từng đường đi ngắn, còn một cây có hướng từ gốc rẻ nhất làm cho tổng các cung của nó nhỏ. Trong ví dụ, đường đi từ $r$ đến 4 tốn $6 + 1 + 4 = 11$ trong cây có hướng từ gốc rẻ nhất, còn cung $r \to 4$ tốn 6.

::: check chk:spst-arborescences
1. Cung $4 \to 2$ của ví dụ có chi phí 5 thay cho 8. Tìm một cây có hướng từ gốc rẻ nhất và các số $y_U$.
2. Mọi cung đi vào một đỉnh $v \ne r$ đều đắt thêm 1. Chi phí nhỏ nhất thay đổi ra sao? Các cây có hướng từ gốc rẻ nhất có thay đổi không?
3. Chứng minh dùng việc các số của những tập có từ hai đỉnh trở lên không âm ở chỗ nào?
:::

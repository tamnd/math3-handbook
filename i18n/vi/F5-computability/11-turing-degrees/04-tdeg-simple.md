---
title: "Các tập đơn"
source: content/F5-computability/11-turing-degrees/04-tdeg-simple.md
source_hash: "d1c16e02"
translator: agent
reviewed_by: ""
---

Mọi tập sáng tạo đều là một bản sao của $K$. Post đi tìm một tập c.e. không quyết định được mà không sáng tạo. Phần bù của nó phải vô hạn nhưng quá thưa để chứa một tập c.e. vô hạn.

::: definition def:tdeg-simple (Tập đơn)
Một tập c.e. $S$ là **đơn** nếu $\overline{S}$ vô hạn và $\overline{S}$ không chứa tập c.e. vô hạn nào. Một cách tương đương, $\overline{S}$ vô hạn và $S$ giao với mọi $W_e$ vô hạn.
:::

::: lean def:tdeg-simple
:::

Một tập đơn không quyết định được: nếu nó quyết định được, thì $\overline{S}$ sẽ là một tập c.e. vô hạn nằm trong $\overline{S}$. Cho $W_{e, s}$ là tập các $x < s$ sao cho $P_e$ dừng trên $x$ trong vòng $s$ bước. Với mỗi $x$, “$x \in W_{e, s}$” quyết định được theo $e$, $x$ và $s$. Ngoài ra $W_{e, s} \subseteq W_{e, s + 1}$, và $W_e$ là hợp của các $W_{e, s}$.

::: algorithm alg:tdeg-simple (Tập đơn của Post)
Đầu vào: số giai đoạn cần chạy. Lúc bắt đầu $S = \emptyset$, và chưa có $e$ nào hành động.

1. Ở giai đoạn $s = 1, 2, \dots$, với mỗi $e < s$ chưa hành động: nếu có $x$ nào với $2e < x$ nằm trong $W_{e, s}$, đưa $x$ nhỏ nhất như vậy vào $S$. Khi đó $e$ đã hành động.
:::

```go file=examples/F5/priority/simple.go region=pick
for x := 2*e + 1; x < s; x++ {
    if InW(progs[e], x, s) {
        picks = append(picks, Pick{E: e, X: x, Stage: s})
        done[e] = true
        break
    }
}
```

::: theorem thm:tdeg-post-simple (Post) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Tập $S$ dựng bởi @alg:tdeg-simple, khi chạy qua mọi giai đoạn, là đơn.
:::

::: proof
$S$ là c.e.: các giai đoạn tạo thành một phép tính, và $S$ là tập các số mà chúng đưa vào (@thm:cenum-equivalent-forms). Mỗi $e$ đưa nhiều nhất một số vào $S$, và số đó lớn hơn $2e$. Vậy các số trong $S \cap \{ 0, \dots, 2e \}$ đến từ các $e' < e$, và có nhiều nhất $e$ số như vậy. Do đó ít nhất $e + 1$ trong $2e + 1$ số $0, \dots, 2e$ nằm trong $\overline{S}$, với mọi $e$, và $\overline{S}$ vô hạn. Cho $W_e$ vô hạn. Nó có một phần tử $x > 2e$, và $x \in W_{e, s}$ với một $s$ nào đó. Vậy $e$ hành động ở giai đoạn $s$ hoặc trước đó, và đưa một phần tử của $W_e$ vào $S$. Như thế $S$ giao với $W_e$.
:::

@fig:tdeg-simple cho thấy một lần chạy `Simple` qua $40$ giai đoạn, với năm chương trình của `PostList` thay cho $P_0, \dots, P_4$. $W_0 = \mathbb{N}$ nhả ra $1$ ở giai đoạn $2$. $W_2$, tập các số chẵn, nhả ra $6$ ở giai đoạn $10$, vì `HaltsIfEven` dừng trên $6$ sau $10$ bước. $W_4$, tập các số lẻ, nhả ra $9$ ở giai đoạn $14$. $W_1 = \emptyset$ và $W_3 = \{ 0, 1, 2, 3 \}$ không có phần tử nào lớn hơn $2e$, và chúng không nhả ra gì.

::: figure fig:tdeg-simple {fig=f5-tdeg-simple width=1.0}
Một lần chạy `Simple` qua $40$ giai đoạn. Hàng $e$ đánh dấu các phần tử của $W_e$ nhỏ hơn $16$, và vạch đánh dấu $2e$. Số được khoanh tròn là phần tử mà $e$ đưa vào $S$, kèm theo giai đoạn. Ở đây $S = \{ 1, 6, 9 \}$.
:::

::: proposition prop:tdeg-simple-not-creative (Các tập đơn không sáng tạo) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Một tập sản sinh có một tập con c.e. vô hạn. Vậy một tập đơn không sáng tạo, và theo @thm:tdeg-myhill-creative nó không đầy đủ m: $K \not\le_m S$.
:::

::: proof
Cho $p$ là hàm sản sinh của $Y$, lấy $g$ với $W_{g(e)} = W_e \cup \{ p(e) \}$ như trước @lem:tdeg-injective, và cho $e_0$ là một chỉ số của tập rỗng. Khi đó $W_{e_0} \subseteq Y$, nên các giá trị $p(g^k(e_0))$ với $k \in \mathbb{N}$ đôi một khác nhau và nằm trong $Y$. Chúng tạo thành một tập c.e. vô hạn (@thm:cenum-equivalent-forms). Nếu $S$ là đơn, thì $\overline{S}$ không có tập con nào như vậy, nên $\overline{S}$ không sản sinh.
:::

Vậy một tập đơn $S$ không quyết định được và $\deg_m(S) < \deg_m(K)$. Điều này để ngỏ câu hỏi của Post về các phép quy Turing.

::: remark rem:tdeg-post-problem (Bài toán Post)
Có tồn tại một tập c.e. $A$ với $\emptyset <_T A <_T K$ không? Tính đơn không quyết định được câu hỏi này: mọi tập c.e. không quyết định được đều có bậc Turing của một tập đơn nào đó [@soare1987], và do đó $K \equiv_T S$ với một tập đơn $S$ nào đó. Post đã định nghĩa những loại phần bù thưa hơn cho cùng mục đích [@post1944]. Câu trả lời đến vào năm 1956 và 1957, bằng một phương pháp mới (@sec:tdeg-friedberg-muchnik).
:::

::: check chk:tdeg-simple
1. Một tập đối hữu hạn có đơn không?
2. Trong @fig:tdeg-simple, vì sao $W_2$ không nhả ra $2$ hay $4$?
3. Hợp của một tập đơn và một tập hữu hạn có đơn không?
:::

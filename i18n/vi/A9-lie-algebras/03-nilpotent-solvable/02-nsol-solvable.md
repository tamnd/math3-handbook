---
title: "Đại số Lie giải được"
source: content/A9-lie-algebras/03-nilpotent-solvable/02-nsol-solvable.md
source_hash: "1ee979e2"
translator: agent
reviewed_by: ""
---

Với các không gian con $A$ và $B$ của một đại số Lie $L$, $[A, B]$ là không gian sinh bởi các móc $[a, b]$ với $a \in A$ và $b \in B$. Vậy $[L, L]$ là đại số dẫn xuất của Chương 1. Nếu $I$ và $J$ là các iđêan của $L$, thì $[I, J]$ là một iđêan. Thật vậy, với $x \in L$, $a \in I$ và $b \in J$ đồng nhất thức Jacobi cho $[x, [a, b]] = [[x, a], b] + [a, [x, b]]$, và cả hai số hạng đều nằm trong $[I, J]$.

::: definition def:nsol-derived-series (Dãy dẫn xuất của đại số Lie)
Cho $L$ là một đại số Lie. Đặt $L^{(0)} = L$ và $L^{(i+1)} = [L^{(i)}, L^{(i)}]$ với $i \ge 0$. Dãy $L = L^{(0)} \supseteq L^{(1)} \supseteq L^{(2)} \supseteq \dots$ là **dãy dẫn xuất của đại số Lie** $L$.
:::

::: lean def:nsol-derived-series
:::

Theo nhận xét trên và quy nạp theo $i$, mỗi $L^{(i)}$ là một iđêan của $L$. Dãy này giảm, vì $L^{(1)} \subseteq L$, và nếu $L^{(i)} \subseteq L^{(i-1)}$ thì $L^{(i+1)} = [L^{(i)}, L^{(i)}] \subseteq [L^{(i-1)}, L^{(i-1)}] = L^{(i)}$. Ngoài ra $(L^{(i)})^{(j)} = L^{(i + j)}$ với mọi $i$ và $j$, bằng quy nạp theo $j$. Nó chép lại dãy dẫn xuất của một nhóm trong A3 (@def:solv-derived-series). @fig:nsol-derived-b3 vẽ dãy của $\mathfrak{b}_3$ từ @ex:nsol-b3-derived, cùng các móc tạo ra mỗi số hạng.

::: figure fig:nsol-derived-b3 {fig=a9-nsol-derived-b3 width=0.9}
Dãy dẫn xuất của $\mathfrak{b}_3$, với các số chiều $6$, $3$, $1$ và $0$. Mỗi hàng liệt kê một cơ sở của một số hạng, mỗi ô cho một vectơ. Các mũi tên ghi các móc cho cơ sở của số hạng kế tiếp: $[E_{11}, E_{12}] = E_{12}$, $[E_{22}, E_{23}] = E_{23}$ và $[E_{12}, E_{23}] = E_{13}$.
:::

::: definition def:nsol-solvable (Đại số Lie giải được)
Một đại số Lie $L$ là một **đại số Lie giải được** khi $L^{(n)} = 0$ với một $n \ge 0$ nào đó.
:::

::: lean def:nsol-solvable
:::

Trong A3 một nhóm là giải được khi nó có một dãy á chuẩn tắc với các nhân tử abel (@def:solv-solvable), và @prop:solv-derived-criterion nối điều này với dãy dẫn xuất. Ở đây cũng vậy: $L$ giải được khi và chỉ khi nó có một dãy đại số con $L = L_0 \supseteq \dots \supseteq L_n = 0$, mỗi đại số là một iđêan của đại số đứng trước, với $[L_i, L_i] \subseteq L_{i+1}$. Thật vậy $L^{(i)} \subseteq L_i$ bằng quy nạp, và dãy dẫn xuất là một dãy như thế.

::: example ex:nsol-solvable-examples (Giải được và không giải được)
1. Một đại số Lie abel có $L^{(1)} = 0$, nên nó giải được.
2. Trong $\mathfrak{b}_n$, đường chéo triệt tiêu trong mọi móc, như @sec:nsol-opening đã chỉ ra, nên $L^{(1)} \subseteq N_1$. Theo quy tắc về mức, nếu $L^{(i)} \subseteq N_a$ thì $L^{(i+1)} \subseteq N_{2a}$. Vậy $L^{(i)} \subseteq N_{2^{i-1}}$ với $i \ge 1$, và $N_a = 0$ ngay khi $a \ge n$. Vậy $\mathfrak{b}_n$ giải được, và đại số con $\mathfrak{n}_n$ của nó cũng vậy.
3. Chương 1 đã tìm ra đại số Lie có số chiều $2$ với cơ sở $x, y$ và $[x, y] = y$. Ở đây $L^{(1)} = k y$ và $L^{(2)} = [ky, ky] = 0$, nên $L$ giải được.
4. Cho $k$ có đặc số khác $2$. Trong $\mathfrak{sl}_2$, $[h, e] = 2e$, $[h, f] = -2f$ và $[e, f] = h$, nên $[\mathfrak{sl}_2, \mathfrak{sl}_2]$ chứa $e$, $f$ và $h$. Do đó $L^{(i)} = \mathfrak{sl}_2$ với mọi $i$, và $\mathfrak{sl}_2$ không giải được.
5. Theo Chương 1, $[\mathfrak{gl}_2, \mathfrak{gl}_2] = \mathfrak{sl}_2$. Vậy dãy dẫn xuất của $\mathfrak{gl}_2$ là $\mathfrak{gl}_2, \mathfrak{sl}_2, \mathfrak{sl}_2, \dots$, và $\mathfrak{gl}_2$ không giải được khi đặc số khác $2$.
:::

Móc là song tuyến tính, nên $[A, A]$ được sinh bởi các móc của các vectơ cơ sở của $A$.

::: algorithm alg:nsol-derived-series (Dãy dẫn xuất của một đại số Lie các ma trận)
Đầu vào: các ma trận $x_1, \dots, x_m$ trong $\mathfrak{gl}_n(\mathbb{Q})$ mà không gian sinh $L$ của chúng là một đại số Lie. Đầu ra: các số chiều của $L^{(0)}, L^{(1)}, \dots$, đến số hạng đầu tiên bằng $0$ hoặc bằng số hạng đứng trước.

1. rút gọn theo hàng các $x_j$, đọc như các vectơ có độ dài $n^2$, và giữ lại một cơ sở $B$ của $L$.
2. lập các móc $[b, b']$ với mọi cặp $b, b'$ trong $B$, và rút gọn theo hàng chúng thành một cơ sở $B'$ của $[L^{(i)}, L^{(i)}]$, trong đó $B$ là một cơ sở của $L^{(i)}$.
3. ghi lại $|B'|$. Nếu $B'$ rỗng hoặc $|B'| = |B|$, dừng lại. Nếu không, thay $B$ bằng $B'$ và trở lại bước 2.
:::

Các số chiều bằng nhau ở bước 3 có nghĩa là các số hạng bằng nhau, vì $L^{(i+1)} \subseteq L^{(i)}$. Khi đó dãy đứng yên ở một số hạng khác không, và $L$ không giải được.

```go file=examples/A9/series/series.go region=derived-series
cur := Basis(ls)
dims := []int{len(cur)}
for len(cur) > 0 {
    next := BracketSpace(cur, cur) // L^(i+1) = [L^(i), L^(i)]
    dims = append(dims, len(next))
    if len(next) == len(cur) {
        break // L^(i+1) = L^(i)
    }
    cur = next
}
```

Các bài kiểm tra chạy nó trên $\mathfrak{b}_n$ với $n = 2, \dots, 6$ và trên $\mathfrak{sl}_2$.

Kết quả tiếp theo theo sát A3, @thm:solv-closure.

::: proposition prop:nsol-solvable-closed (Đại số con, thương và mở rộng)
Cho $L$ là một đại số Lie.

1. Nếu $L$ giải được, thì mọi đại số con của $L$ giải được.
2. Nếu $L$ giải được và $\varphi \colon L \to M$ là một đồng cấu đại số Lie, thì $\varphi(L)$ giải được. Nói riêng mọi thương $L/I$ giải được.
3. Nếu $I$ là một iđêan của $L$ và cả $I$ lẫn $L/I$ đều giải được, thì $L$ giải được.
4. Nếu $I$ và $J$ là các iđêan giải được của $L$, thì $I + J$ là một iđêan giải được của $L$.
:::

::: proof
1. Cho $K$ là một đại số con. Khi đó $K^{(0)} \subseteq L^{(0)}$, và nếu $K^{(i)} \subseteq L^{(i)}$ thì $K^{(i+1)} \subseteq [L^{(i)}, L^{(i)}] = L^{(i+1)}$. Vậy $K^{(n)} \subseteq L^{(n)} = 0$.
2. Vì $\varphi[a, b] = [\varphi a, \varphi b]$ và $\varphi$ tuyến tính, $\varphi([A, B]) = [\varphi A, \varphi B]$ với các không gian con $A$ và $B$. Bằng quy nạp $\varphi(L)^{(i)} = \varphi(L^{(i)})$, và nó bằng $0$ khi $i = n$. Thương $L/I$ là ảnh của ánh xạ $x \mapsto x + I$.
3. Cho $\pi \colon L \to L/I$ là ánh xạ thương, và cho $(L/I)^{(n)} = 0$ và $I^{(m)} = 0$. Theo phần 2, $\pi(L^{(n)}) = (L/I)^{(n)} = 0$, nên $L^{(n)} \subseteq I$. Theo phần 1 cho đại số con $L^{(n)}$ của $I$, $L^{(n + m)} = (L^{(n)})^{(m)} \subseteq I^{(m)} = 0$.
4. Tổng $I + J$ là một iđêan, vì $[x, a + b] = [x, a] + [x, b]$. Theo các định lý đẳng cấu của Chương 1, $(I + J)/J$ đẳng cấu với $I/(I \cap J)$, đại số này giải được theo phần 2. Ngoài ra $J$ là một iđêan giải được của $I + J$. Vậy $I + J$ giải được theo phần 3.
:::

::: lean prop:nsol-solvable-closed
:::

::: pitfall
Phần 4 cần các iđêan. Trong $\mathfrak{sl}_2$ các đường thẳng $k e$ và $k f$ là các đại số con abel, nên cả hai đều giải được. Nhưng một đại số con chứa $e$ và $f$ thì chứa $h = [e, f]$, nên đại số con nhỏ nhất chứa cả hai đường thẳng là $\mathfrak{sl}_2$, không giải được.
:::

::: proposition prop:nsol-radical (Căn)
Cho $L$ là một đại số Lie hữu hạn chiều. Khi đó $L$ có một iđêan giải được chứa mọi iđêan giải được của $L$, và chỉ có một iđêan như thế.
:::

::: proof
Iđêan $0$ giải được, nên có các iđêan giải được. Vì $L$ hữu hạn chiều, ta chọn được một iđêan giải được $R$ có số chiều lớn nhất. Cho $S$ là một iđêan giải được bất kỳ. Theo @prop:nsol-solvable-closed, phần 4, $R + S$ là một iđêan giải được. Nó chứa $R$ và có số chiều nhiều nhất $\dim R$, nên $R + S = R$ và $S \subseteq R$. Nếu $R'$ có cùng tính chất, thì $R \subseteq R'$ và $R' \subseteq R$.
:::

::: lean prop:nsol-radical
:::

::: definition def:nsol-radical (Căn của đại số Lie)
Iđêan của @prop:nsol-radical là **căn của đại số Lie** $L$, ký hiệu $\operatorname{Rad} L$.
:::

::: lean def:nsol-radical
:::

Nếu $L$ giải được, thì $\operatorname{Rad} L = L$, như với $\mathfrak{b}_n$. Cho $k$ có đặc số khác $2$. Chương 1 chỉ ra rằng các iđêan duy nhất của $\mathfrak{sl}_2$ là $0$ và $\mathfrak{sl}_2$. Iđêan thứ hai không giải được, nên $\operatorname{Rad} \mathfrak{sl}_2 = 0$.

::: check chk:nsol-solvable
1. Trong đại số Lie với cơ sở $x, y$ và $[x, y] = y$, đường thẳng $k x$ có phải là một iđêan không? Còn $k y$?
2. Cho $L$ giải được và $I$ là một iđêan. Phần nào của @prop:nsol-solvable-closed chỉ ra rằng $I$ giải được?
3. Tìm $\operatorname{Rad} \mathfrak{b}_2$ và $\operatorname{Rad} \mathfrak{n}_3$.
:::

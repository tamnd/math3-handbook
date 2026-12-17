---
title: Tô màu cạnh
source: content/D1-discrete-mathematics/13-colorings-planar/08-edge-colorings.md
source_hash: "8d3ce4f2"
translator: agent
reviewed_by: ""
---

Tám đội thi đấu một giải trong đó mỗi đội gặp mỗi đội khác một lần. Trong mỗi vòng mỗi đội đấu một trận. Cần bao nhiêu vòng? Cho các đội là các đỉnh của $K_8$ và các trận đấu là các cạnh của nó. Một vòng là một tập các trận đấu trong đó không đội nào đấu hai lần, tức là một cặp ghép (@def:matching). Một lịch thi đấu chia 28 cạnh của $K_8$ thành các cặp ghép, và mỗi cặp ghép là một vòng. Mỗi đội đấu 7 trận, mỗi vòng một trận, nên cần ít nhất 7 vòng. Ta chứng minh rằng 7 vòng là đủ.

## Tô màu các cạnh

::: definition def:edge-coloring (Tô màu cạnh)
Cho $G$ là một đồ thị và $k \ge 1$. Một **cách tô màu cạnh** của $G$ bằng $k$ màu là một hàm từ tập cạnh của $G$ vào $\{1, \dots, k\}$ sao cho hai cạnh có chung một đầu mút có màu khác nhau. **Chỉ số sắc** $\chi'(G)$ là số $k$ nhỏ nhất sao cho $G$ có một cách tô màu cạnh bằng $k$ màu.
:::

Mỗi lớp màu của một cách tô màu cạnh là một cặp ghép, và một cách tô màu cạnh bằng $k$ màu là một phân hoạch tập cạnh thành $k$ cặp ghép. Tại một đỉnh bậc $d$, $d$ cạnh cần $d$ màu khác nhau. Vậy
$$ \chi'(G) \ge \Delta(G) . $$ {#eq:col-index-lower}
Một phương pháp tham lam tô mỗi cạnh bằng màu nhỏ nhất chưa được dùng tại hai đầu mút của nó. Một cạnh có chung đầu mút với nhiều nhất $2\Delta(G) - 2$ cạnh khác, nên phương pháp này dùng nhiều nhất $2\Delta(G) - 1$ màu. Giá trị thật gần cận dưới hơn nhiều, như V. G. Vizing đã chứng minh năm 1964.

::: theorem thm:col-vizing (Định lý Vizing)
Mỗi đồ thị $G$ có $\Delta(G) \le \chi'(G) \le \Delta(G) + 1$.
:::

::: lean thm:col-vizing
:::

Ta không chứng minh định lý này; xem [@west2001, Section 7.1]. Cả hai giá trị đều xảy ra. Một chu trình chẵn có $\chi' = 2 = \Delta$. Một chu trình lẻ $C_n$ có $\chi' = 3 = \Delta + 1$, vì mỗi lớp màu là một cặp ghép có nhiều nhất $(n - 1)/2$ trong số $n$ cạnh, nên hai lớp không thể chứa hết các cạnh.

## Thi đấu vòng tròn

::: proposition prop:col-round-robin (Tô màu cạnh của đồ thị đầy đủ)
Cho $n \ge 2$. Khi đó $\chi'(K_n) = n - 1$ khi $n$ chẵn, và $\chi'(K_n) = n$ khi $n$ lẻ.
:::

::: proof
Cho $n$ chẵn và $m = n - 1$, là một số lẻ. Đặt tên các đỉnh là $0, 1, \dots, m - 1$ và $\infty$. Với mỗi vòng $r \in \{0, \dots, m - 1\}$, cho $M_r$ gồm các cạnh $\{i, j\}$ với $i \ne j$, $i, j < m$ và $i + j \equiv 2r \pmod{m}$, cùng với cạnh $\{r, \infty\}$.

Ta chứng minh rằng $M_r$ là một cặp ghép hoàn hảo. Vì $m$ lẻ, 2 có nghịch đảo modulo $m$. Lấy một đỉnh $i < m$. Bạn ghép của nó trong $M_r$ phải là số $j$ với $j \equiv 2r - i \pmod m$, và số $j$ này là duy nhất. Nó bằng $i$ khi và chỉ khi $2i \equiv 2r$, tức là khi $i = r$. Vậy mỗi $i \ne r$ có đúng một bạn ghép $j \ne i$ nhỏ hơn $m$, và $r$ không có bạn ghép nào ở đó; $r$ được ghép với $\infty$. Mỗi cạnh nằm trong đúng một $M_r$, vì $r$ được xác định bởi $2r \equiv i + j$, hoặc bởi $r = i$ với cạnh $\{i, \infty\}$. Vậy $m$ vòng cho một cách tô màu cạnh bằng $m = n - 1$ màu. Theo @eq:col-index-lower, $\chi'(K_n) \ge \Delta = n - 1$.

Cho $n$ lẻ. Một cặp ghép trong $K_n$ có nhiều nhất $(n - 1)/2$ cạnh, nên $k$ cặp ghép chứa nhiều nhất $k(n - 1)/2$ cạnh. Cả $n(n - 1)/2$ cạnh đều phải được phủ, nên $k \ge n$. Với cận trên, thêm một đỉnh để được $K_{n+1}$, tô các cạnh của nó bằng $n$ màu, rồi lại bỏ đỉnh mới đi.
:::

Hàm Go dưới đây dựng lịch thi đấu. Nó dùng sự kiện $(m + 1)/2$ là nghịch đảo của 2 modulo $m$, vì $2 \cdot (m + 1)/2 = m + 1 \equiv 1$.

```go file=examples/D1/coloring/coloring.go region=roundrobin
m := n - 1 // the number of rounds; n is even
col := make([][]int, n)
for i := range col {
    col[i] = make([]int, n)
}
for i := 0; i < m; i++ {
    for j := i + 1; j < m; j++ {
        r := (i + j) * (m + 1) / 2 % m // the r with 2r = i + j mod m
        col[i][j], col[j][i] = r, r
    }
    col[i][m], col[m][i] = i, i // i meets m in round i, the one round without a partner
}
return col
```

Với tám đội ở phần mở đầu, $m = 7$, và đội 7 đóng vai trò của $\infty$. Trong vòng 0, đội 0 đấu với đội 7, và các trận khác là $\{1, 6\}$, $\{2, 5\}$ và $\{3, 4\}$, các cặp có tổng bằng 7, tức là bằng 0 modulo 7.

::: example ex:col-index-examples (Chỉ số sắc)
1. Một hình sao có $d$ lá có $\chi' = d$: mọi cạnh có chung tâm, và $d$ màu là đủ.
2. Đồ thị hai phía đầy đủ $K_{3,3}$ có $\chi' = 3$. Đặt tên hai phía là $\{u_0, u_1, u_2\}$ và $\{w_0, w_1, w_2\}$, và cho cạnh $u_i w_j$ màu $i + j \bmod 3$.
:::

Ví dụ thứ hai là một trường hợp của một định lý của D. Kőnig năm 1916: mỗi đồ thị hai phía có $\chi'(G) = \Delta(G)$. Nó liên quan tới các cặp ghép của Chương 12, và @exr:col-konig-edge yêu cầu bạn chứng minh nó cho các đồ thị hai phía chính quy.

::: pitfall pit:col-index-not-chromatic (Chỉ số sắc không phải là sắc số)
Các ký hiệu $\chi(G)$ và $\chi'(G)$ trông giống nhau, nhưng chúng đo những thứ khác nhau. Hình sao có $d$ lá có $\chi = 2$ và $\chi' = d$. Đồ thị đầy đủ $K_4$ có $\chi = 4$ và $\chi' = 3$. Các cận cho một trong hai số không chuyển sang được số kia.
:::

::: check chk:col-edge
1. $\chi'(K_6)$ bằng bao nhiêu? Hãy viết ra vòng 0 của lịch thi đấu trong chứng minh.
2. Tìm $\chi'(C_7)$ và $\chi'(K_7)$.
3. Một đồ thị có một đỉnh bậc 5. Bạn có thể nói gì về chỉ số sắc của nó?
:::

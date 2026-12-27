---
title: "Bài toán nới lỏng theo lộ trình con"
source: content/C7-combinatorial-optimization/12-travelling-salesman/04-trsp-subtour.md
source_hash: "f7f78c76"
translator: agent
reviewed_by: ""
---

## Hai lộ trình ngắn

Một lộ trình dùng đúng hai cạnh ở mỗi đỉnh. Điều này dễ viết bằng các con số. Đặt $x_e = 1$ với các cạnh của lộ trình và $x_e = 0$ với các cạnh khác. Khi đó $x(\delta(v)) = 2$ với mỗi đỉnh $v$, trong đó $x(F)$ là tổng các $x_e$ với $e \in F$. Bây giờ hãy cho phép mọi số thực $x_e \ge 0$ và tìm chi phí $cx$ nhỏ nhất. Bài toán quy hoạch tuyến tính này làm gì với bản đồ?

Nó trả về chi phí 36 với $x_e = 2$ cho bốn cặp AH, BE, CF và DG, và $x_e = 0$ cho các cặp còn lại. Người lái xe đi từ A đến H rồi quay lại, từ B đến E rồi quay lại, và cứ như thế. Mọi phương trình đều đúng, nhưng đây không phải là một lộ trình. Có những nghiệm nguyên khác cũng không phải là lộ trình. Hai chuyến đi vòng A, B, E, H và C, D, G, F trong @fig:trsp-subtours cũng thỏa mãn từng phương trình.

::: figure fig:trsp-subtours {fig=c7-trsp-subtours width=0.9}
Hai chuyến đi vòng, A, B, E, H dài 18 km và C, D, G, F dài 20 km. Mỗi thị trấn có hai cạnh. Đường cong nét đứt là lát cắt của tập $\{A, B, E, H\}$. Các con đường AC, BC, DE, DH và mọi cặp khác giữa hai phía không được dùng, nên lát cắt có giá trị 0. Một lộ trình vượt qua nó ít nhất hai lần.
:::

Hai chuyến này sai ở đâu? Không ai ra khỏi tập $U = \{A, B, E, H\}$. Một lộ trình phải ra khỏi tập này và phải trở về, nên nó dùng ít nhất hai cạnh của lát cắt $\delta(U)$. Đây là thêm một bất đẳng thức tuyến tính, và có một bất đẳng thức như vậy cho mỗi tập thị trấn.

::: definition def:trsp-subtour-lp (Bài toán nới lỏng theo lộ trình con) {lean="none: Mathlib không có bài toán quy hoạch tuyến tính trên đồ thị"}
Cho $V$ là một tập $n \ge 3$ đỉnh, cho $E$ là tập mọi cặp của $V$, và cho $c \in \mathbb{R}^E$. **Bài toán nới lỏng theo lộ trình con** là bài toán quy hoạch tuyến tính
$$ \min cx \quad \text{với điều kiện} \quad x(\delta(v)) = 2 \ (v \in V), \qquad x(\delta(U)) \ge 2 \ (\emptyset \neq U \subsetneq V), \qquad x \ge 0 . $$ {#eq:trsp-subtour}
Giá trị của nó là $\operatorname{sub}$, và tập các nghiệm chấp nhận được của nó là *đa diện lộ trình con*.
:::

Một tập $U$ và phần bù của nó cho cùng một bất đẳng thức. Với $\lvert U \rvert = 1$, bất đẳng thức suy ra từ phương trình. Vậy còn lại $2^{n-1} - 1 - n$ bất đẳng thức. Với tám thị trấn, đó là 119 bất đẳng thức.

Vectơ liên thuộc của một lộ trình là một nghiệm, vì một lộ trình vượt qua mỗi lát cắt ít nhất hai lần. Vậy bài toán quy hoạch này là một bài toán nới lỏng (@def:gopt-relaxation), và $\operatorname{sub} \le \operatorname{opt}$. Đa diện này bị chặn, vì các bất đẳng thức cũng cho $x_e \le 1$ (@exr:trsp-upper-bound). Vậy giá trị nhỏ nhất đạt được.

*Các nghiệm nguyên chính là các lộ trình.* Nếu $x$ có các tọa độ nguyên, thì mỗi tọa độ là 0 hoặc 1, và mỗi đỉnh có hai cạnh với $x_e = 1$. Vậy các cạnh này lập thành các chu trình rời nhau. Nếu có hai chu trình trở lên, thì các đỉnh của một chu trình là một tập $U$ với $x(\delta(U)) = 0$, điều này không được phép. Vậy có một chu trình, và nó là một lộ trình.

## Giá trị cho bản đồ

Cho mỗi đỉnh một giá $p_v$ có dấu tùy ý, và cho mỗi lát cắt với $2 \le \lvert U \rvert \le n - 2$ một số $y_U \ge 0$. Bài toán đối ngẫu là
$$ \max \ 2 \sum_{v} p_v + 2 \sum_{U} y_U \quad \text{với điều kiện} \quad p_u + p_v + \sum_{U \,:\, uv \in \delta(U)} y_U \le c(uv) \ \text{ với mỗi cặp } uv . $$ {#eq:trsp-dual}
Ở đây, từ mỗi cặp tập bù nhau ta lấy một tập. Bây giờ hãy đọc lại Mục 12.1. Các bán kính của các hình tròn là các giá, bề rộng của hào là $y_{\{C, F\}} = 1$, và điều kiện mà ta đã kiểm tra cho 28 cặp chính là ràng buộc của @eq:trsp-dual. Giá trị là $2 \cdot 18 + 2 \cdot 1 = 38$.

::: example ex:trsp-map-value (Bài toán nới lỏng tìm được lộ trình tốt nhất)
Lộ trình ABCFGDEH là một nghiệm của @eq:trsp-subtour với $cx = 38$, và các hình tròn cùng cái hào là một nghiệm đối ngẫu có giá trị 38. Theo phần đối ngẫu yếu của @prop:pldy-duality, cả hai đều tối ưu, và $\operatorname{sub} = 38 = \operatorname{opt}$.

Khi không có các bất đẳng thức của các lát cắt, giá trị là 36. Các hình tròn không có hào là một nghiệm đối ngẫu của bài toán quy hoạch nhỏ hơn này với giá trị 36, nên 36 đúng là giá trị của nó. Một bất đẳng thức là đủ để đi từ 36 lên 38. Nghiệm tốt nhất không duy nhất: cả ba lộ trình tốt nhất và mọi tổ hợp lồi của chúng có giá trị 38.
:::

Theo điều kiện bù (@prop:pldy-slackness), mỗi nghiệm tốt nhất chỉ dùng các cặp có dấu bằng trong @eq:trsp-dual, và đó là 12 con đường. Nó cũng có $x(\delta(\{C, F\})) = 2$. Vậy một nghiệm đối ngẫu giúp ta tìm mọi lộ trình tốt nhất.

Nói chung các giá có thể âm, và khi đó bức tranh với các hình tròn không còn dùng được. Một thị trấn nằm trên đường đi giữa nhiều thị trấn khác có thể có giá âm. Và giá trị có thể nhỏ hơn $\operatorname{opt}$. Mục 12.7 có các ví dụ.

## Tìm bất đẳng thức bị vi phạm

Với 40 thị trấn có hơn $5 \cdot 10^{11}$ bất đẳng thức lát cắt. Không máy tính nào viết hết chúng ra. Nhưng cũng không cần làm vậy. Lấy một vectơ $x \ge 0$ thỏa mãn mọi phương trình bậc. Hãy coi $x_e$ là khả năng thông qua của cạnh $e$. Khi đó các bất đẳng thức của các lát cắt nói một điều: *lát cắt nhỏ nhất của đồ thị với các khả năng thông qua $x$ có giá trị ít nhất là 2.* Chương 4 tìm một lát cắt nhỏ nhất rất nhanh.

::: proposition prop:trsp-separation (Bài toán tách cho bài toán nới lỏng theo lộ trình con) {lean="none: dựa vào một định lý được phát biểu kèm nguồn"}
Cho $n \ge 3$ và $x \in \mathbb{Q}^E$.

1. Một thuật toán với $O(n^3)$ bước cho biết rằng $x$ nằm trong đa diện lộ trình con, hoặc trả về một ràng buộc của @eq:trsp-subtour mà $x$ vi phạm.
2. Với các chi phí hữu tỉ, một nghiệm tốt nhất của bài toán nới lỏng theo lộ trình con và giá trị của nó tìm được trong thời gian đa thức.
:::

::: proof
*Phần 1.* Xét mọi tọa độ của $x$ và mọi tổng $x(\delta(v))$. Việc này cần $O(n^2)$ bước. Nếu có một $x_e < 0$ hoặc một $x(\delta(v)) \neq 2$, hãy trả về ràng buộc này. Nếu không, mọi khả năng thông qua ít nhất là 0, và thuật toán Stoer-Wagner tìm một tập $U$ với $\emptyset \neq U \subsetneq V$ và giá trị $x(\delta(U))$ nhỏ nhất trong $O(n^3)$ bước (@thm:fcut-stoer-wagner). Nếu giá trị này nhỏ hơn 2, thì bất đẳng thức của $U$ bị vi phạm. Nếu nó ít nhất là 2, thì mọi bất đẳng thức đều đúng.

*Phần 2.* Mọi ràng buộc có các hệ số 0 và 1 và các vế phải 0 và 2. Vậy mỗi ràng buộc có kích thước $O(n^2)$ bit, và lớp mọi đa diện lộ trình con thỏa mãn các giả thiết của @thm:pldy-gls. Phần 1 giải bài toán tách trong thời gian đa thức. Vậy định lý này cho một nghiệm tốt nhất trong thời gian đa thức. Đa diện không rỗng, vì nó chứa các lộ trình, và nó bị chặn.
:::

Mục 2.8 phát biểu @thm:pldy-gls kèm nguồn và không chứng minh nó. Vậy cụm từ “trong thời gian đa thức” trong phần 2 dựa vào định lý này. Không chứng minh nào khác của chương này dùng phần 2.

Trong thực tế, người ta dùng vòng lặp của Mục 2.9. Bắt đầu với các phương trình bậc, giải bài toán quy hoạch, và hỏi một lát cắt nhỏ nhất. Nếu giá trị của nó dưới 2, hãy thêm bất đẳng thức của nó và giải lại. Theo @prop:pldy-loop-correct, vòng lặp dừng với giá trị đúng, vì có hữu hạn bất đẳng thức. Không ai có một cận đa thức cho số vòng của nó, nhưng trên các bản đồ thật thì số đó nhỏ.

```go file=examples/C7/tour/relax.go region=separation
q := big.NewInt(1) // a common denominator
for _, v := range x {
    q.Mul(q, new(big.Int).Div(v.Denom(), new(big.Int).GCD(nil, nil, q, v.Denom())))
}
var edges []flows.Edge
for i, v := range x {
    if v.Sign() > 0 {
        c := new(big.Int).Mul(v.Num(), new(big.Int).Div(q, v.Denom()))
        edges = append(edges, flows.Edge{U: p.Pairs[i][0], V: p.Pairs[i][1], Cap: int(c.Int64())})
    }
}
value, side, _ := flows.StoerWagner(p.N, edges)
if int64(value) >= 2*q.Int64() {
    return polyhedra.Row{}, false
}
p.Sets = append(p.Sets, side)
return p.cutRow(side), true
```

Các khả năng thông qua là các phân số. Chương trình nhân chúng với một mẫu số chung $q$, nên lát cắt nhỏ nhất được tính bằng số nguyên và không có sai số. Các dòng tiếp theo bắt đầu vòng lặp. Vòng lặp tìm giá trị lớn nhất, nên các chi phí mang dấu trừ.

```go file=examples/C7/tour/relax.go region=relax
p := &Program{N: len(d), Pairs: pairs}
c := make([]*big.Rat, len(pairs)) // the loop maximizes, so the costs get a minus sign
for i, e := range pairs {
    c[i] = big.NewRat(int64(-d[e[0]][e[1]]), 1)
}
rounds, t, err := polyhedra.CuttingLoop(c, p.Degrees(), p.Violated)
```

Trên bản đồ, vòng lặp cần một nhát cắt. Nghiệm đầu tiên có $x_e = 2$ trên AH, BE, CF và DG. Thủ tục trả về tập $U = \{D, G\}$ với $x(\delta(U)) = 0$. Với bất đẳng thức này, nghiệm tiếp theo là lộ trình ACFGDEBH, và không lát cắt nào bị vi phạm. Nghiệm đối ngẫu của chương trình không phải là nghiệm của ta. Nó có các giá 3, 2, 3, 1, 2, 2, 3, 2 cho A đến H và bề rộng 1 cho $\{D, G\}$, và giá trị của nó cũng là $2 \cdot 18 + 2 = 38$.

Đây là phương pháp của Dantzig, Fulkerson và Johnson từ năm 1954. Họ chứng minh bằng tay rằng một lộ trình qua 49 thành phố của Hoa Kỳ là lộ trình ngắn nhất [@dantzigfulkersonjohnson1954]. Họ không viết hết mọi bất đẳng thức. Họ chỉ thêm những bất đẳng thức mà họ cần.

::: check chk:trsp-subtour
1. Với bốn đỉnh, cho $x_e = \frac23$ với cả sáu cặp. $x$ có nằm trong đa diện lộ trình con không?
2. Viết vectơ $x$ của câu 1 thành một tổ hợp lồi của các lộ trình.
3. Một bài toán quy hoạch cho bản đồ chỉ chứa các phương trình bậc. Vectơ $x$ với $x_e = 1$ trên các cạnh của hai lộ trình ngắn có phải là một nghiệm ở góc với chi phí nhỏ nhất không?
4. Kiểm tra nghiệm đối ngẫu của chương trình với các giá 3, 2, 3, 1, 2, 2, 3, 2 và tập $\{D, G\}$ cho các cặp AC, DE, CD và FG.
:::

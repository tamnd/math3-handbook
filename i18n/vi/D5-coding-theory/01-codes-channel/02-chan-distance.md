---
title: "Khoảng cách và trọng số"
source: content/D5-coding-theory/01-codes-channel/02-chan-distance.md
source_hash: "a8d8942b"
translator: agent
reviewed_by: ""
---

Khoảng cách Hamming $d(x, y)$ của hai từ $x = x_1 \cdots x_n$ và $y = y_1 \cdots y_n$ có cùng độ dài trên một bảng chữ cái $A$ là số vị trí mà ở đó $x$ và $y$ khác nhau:
$$ d(x, y) = \bigl\lvert \{ i : x_i \ne y_i \} \bigr\rvert . $$ {#eq:chan-distance}
Chẳng hạn $d(10110, 00101) = 3$, vì hai từ khác nhau ở các vị trí 1, 4 và 5. Khoảng cách này đếm số ký hiệu mà một kênh phải thay đổi để biến $x$ thành $y$.

::: proposition prop:chan-metric (Khoảng cách Hamming là một mêtric)
Với mọi từ $x, y, z \in A^n$:

1. $d(x, y) \ge 0$, và $d(x, y) = 0$ khi và chỉ khi $x = y$;
2. $d(x, y) = d(y, x)$;
3. $d(x, z) \le d(x, y) + d(y, z)$.
:::

::: proof
Đặt $D(x, y) = \{ i : x_i \ne y_i \}$, sao cho $d(x, y) = |D(x, y)|$. Số này bằng 0 khi và chỉ khi $x_i = y_i$ với mọi $i$, và đó là phần 1. Phần 2 đúng vì $D(x, y) = D(y, x)$.

Với phần 3, cho $i \in D(x, z)$. Nếu $x_i = y_i$ và $y_i = z_i$ thì $x_i = z_i$, điều này sai. Vậy $i$ thuộc $D(x, y) \cup D(y, z)$. Do đó $D(x, z) \subseteq D(x, y) \cup D(y, z)$, và
$$ d(x, z) \le |D(x, y) \cup D(y, z)| \le |D(x, y)| + |D(y, z)| = d(x, y) + d(y, z) . $$
:::

::: lean prop:chan-metric
:::

Một khoảng cách có ba tính chất này được gọi là một mêtric, và một tập cùng với một mêtric được gọi là một không gian mêtric. Vậy $A^n$ với khoảng cách Hamming là một không gian mêtric có $q^n$ điểm. Phần 3 là bất đẳng thức tam giác. N3 (Giải tích thực) dùng cùng mêtric này làm một ví dụ.

[[hypercube-graph|Siêu lập phương]] $Q_n$ của D1 có các đỉnh là các từ nhị phân độ dài $n$, với một cạnh giữa hai từ khác nhau ở một vị trí.

::: example ex:chan-cube (Khoảng cách trong khối lập phương)
[[graph-distance|Khoảng cách]] của hai đỉnh $x$ và $y$ của $Q_n$ là $d(x, y)$. Lật lần lượt từng vị trí của $D(x, y)$ cho một đường đi gồm $d(x, y)$ cạnh từ $x$ đến $y$. Mỗi cạnh làm $d(\cdot, y)$ thay đổi 1 đơn vị, nên mọi đường đi từ $x$ đến $y$ có ít nhất $d(x, y)$ cạnh. Trong @fig:chan-cube, $000$ và $111$ là hai góc đối nhau ở khoảng cách 3.
:::

::: figure fig:chan-cube {fig=d5-chan-cube width=0.62}
Khối lập phương $Q_3$, với một cạnh giữa hai từ ở khoảng cách 1. Các từ $000$ và $111$ của mã lặp nằm ở hai góc đối nhau. Các quả cầu bán kính 1 của chúng (đậm và nhạt) không có từ chung và cùng nhau chứa cả 8 từ.
:::

## Trọng số của một vectơ

Trên một trường ta có thể trừ các từ, và khoảng cách trở thành cỡ của một vectơ.

::: definition def:chan-weight (Trọng số Hamming)
Cho $F$ là một trường. **Trọng số Hamming** $\operatorname{wt}(x)$ của một vectơ $x \in F^n$ là số tọa độ khác 0 của nó: $\operatorname{wt}(x) = |\{ i : x_i \ne 0 \}|$.
:::

::: lean def:chan-weight
:::

Vậy $\operatorname{wt}(0110011) = 4$, và $\operatorname{wt}(x) = d(x, 0)$.

::: proposition prop:chan-weight-distance (Khoảng cách là trọng số của hiệu)
Cho $F$ là một trường và $x, y \in F^n$. Khi đó $d(x, y) = \operatorname{wt}(x - y)$. Nói riêng, $d(x + z, y + z) = d(x, y)$ với mọi $z \in F^n$.
:::

::: proof
Tọa độ $x_i - y_i$ của $x - y$ bằng 0 khi và chỉ khi $x_i = y_i$. Với khẳng định thứ hai, $(x + z) - (y + z) = x - y$.
:::

::: lean prop:chan-weight-distance
:::

Trên $\mathbb{F}_2$, phép trừ là phép cộng, nên $d(x, y) = \operatorname{wt}(x + y)$. Chẳng hạn $10110 + 00101 = 10011$ có trọng số 3. Khẳng định thứ hai là bước cho phép phép tìm kiếm của @sec:chan-opening đặt $000000$ vào mã.

## Quả cầu Hamming

::: definition def:chan-ball (Quả cầu Hamming)
Cho $x \in A^n$ và cho $r \ge 0$ là một số nguyên. **Quả cầu Hamming** bán kính $r$ quanh $x$ là $B(x, r) = \{ y \in A^n : d(x, y) \le r \}$.
:::

::: lean def:chan-ball
:::

Quả cầu $B(000, 1)$ trong $\{0, 1\}^3$ là $\{000, 100, 010, 001\}$, góc đậm của @fig:chan-cube cùng với các đỉnh kề của nó. Kích thước của một quả cầu không phụ thuộc vào tâm.

::: theorem thm:chan-ball-volume (Thể tích của một quả cầu Hamming)
Cho $A$ là một bảng chữ cái có $q$ chữ cái, $x \in A^n$ và $0 \le r \le n$. Số từ ở khoảng cách đúng bằng $i$ tính từ $x$ là $\binom{n}{i} (q - 1)^i$, nên
$$ |B(x, r)| = V_q(n, r) = \sum_{i=0}^{r} \binom{n}{i} (q - 1)^i . $$ {#eq:chan-ball-volume}
:::

::: proof
Để chọn một từ $y$ ở khoảng cách $i$ tính từ $x$, trước hết chọn tập $D(x, y)$ gồm $i$ vị trí, theo $\binom{n}{i}$ cách ([[binomial-coefficient|hệ số nhị thức]]). Sau đó, ở mỗi vị trí $j$ của tập này, chọn một chữ cái khác $x_j$, tổng cộng theo $(q - 1)^i$ cách. Cộng trên $i = 0, \dots, r$.
:::

::: lean thm:chan-ball-volume
:::

Chẳng hạn $V_2(7, 1) = 8$, $V_3(4, 1) = 9$, và $V_2(23, 3) = 2^{11}$, nên $2^{12}$ quả cầu bán kính 3 có thể lấp đầy vừa khít $\{0, 1\}^{23}$. Chương 3 chỉ ra rằng mã Golay làm được điều đó.

Chương trình tính $V_q(n, r)$ bằng các số nguyên lớn, đi từ mỗi số hạng sang số hạng tiếp theo bằng một phép nhân và một phép chia hết.

::: algorithm alg:chan-ball (Thể tích của một quả cầu Hamming)
1. đặt $v = 0$ và $t = 1$
2. với $i = 0, 1, \dots, r$
3. | đặt $v \leftarrow v + t$
4. | đặt $t \leftarrow t \, (n - i)(q - 1)/(i + 1)$
5. trả về $v$
:::

::: lean alg:chan-ball
:::

```go file=examples/D5/channel/channel.go region=ball
v := new(big.Int)
term := big.NewInt(1) // C(n, i) (q-1)^i, starting at i = 0
for i := 0; i <= min(r, n); i++ {
    v.Add(v, term)
    // C(n, i+1) (q-1)^(i+1) = C(n, i) (q-1)^i (n-i)(q-1)/(i+1), and the division is exact
    term.Mul(term, big.NewInt(int64((n-i)*(q-1))))
    term.Quo(term, big.NewInt(int64(i+1)))
}
return v
```

::: check chk:chan-distance
1. Tính $d(1101001, 0101010)$ và $\operatorname{wt}(1101001 + 0101010)$ trong $\mathbb{F}_2^7$.
2. Liệt kê các từ của $B(00, 1)$ trong $\{0, 1, 2\}^2$, và kiểm tra số lượng bằng @eq:chan-ball-volume.
3. Trong chứng minh của @prop:chan-metric, cho một ví dụ mà $D(x, z)$ nhỏ hơn $D(x, y) \cup D(y, z)$.
:::

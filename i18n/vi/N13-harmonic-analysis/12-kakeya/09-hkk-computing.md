---
title: "Tính toán"
source: content/N13-harmonic-analysis/12-kakeya/09-hkk-computing.md
source_hash: "6a39e99e"
translator: agent
reviewed_by: ""
---

Hợp của $2^k$ tam giác có biên với nhiều góc. Nhưng diện tích của nó có một công thức đơn giản. Nếu ta đi quanh một miền sao cho miền luôn ở bên trái, thì $\frac12 \oint (x \, dy - y \, dx)$ là diện tích. Biên của hợp gồm những phần của các cạnh không nằm bên trong một tam giác khác, và mỗi cạnh gặp một tập lồi trong một khoảng.

::: algorithm alg:hkk-union-area (Diện tích của một hợp các tam giác)
Đầu vào: các tam giác với các đỉnh theo thứ tự ngược chiều kim đồng hồ.

1. Với mỗi cạnh từ $q$ đến $q'$ và mỗi tam giác khác, tìm khoảng gồm các $t \in [0, 1]$ mà $q + t(q' - q)$ thuộc tam giác này. Nếu hai tam giác có các phần cạnh nằm trên cùng một đường thẳng theo cùng một hướng, thì chỉ tam giác đứng trước được nhận phần chung.
2. Sắp xếp các khoảng của cạnh theo đầu trái, và duyệt qua chúng. Việc này cho các phần của $[0, 1]$ mà không khoảng nào phủ.
3. Với mỗi phần tự do có các đầu mút $a$ và $b$ trong mặt phẳng, cộng $\frac12 (a_1 b_2 - a_2 b_1)$ vào diện tích.
:::

```go file=examples/N13/kakeya/kakeya.go region=union
cuts = cuts[:0]
for j, other := range ts {
    if lo, hi := covered(p, d, other, j < i); j != i && lo < hi {
        cuts = append(cuts, [2]float64{lo, hi})
    }
}
sort.Slice(cuts, func(a, b int) bool { return cuts[a][0] < cuts[b][0] })
end := 0.0
for _, c := range append(cuts, [2]float64{1, 1}) {
    if c[0] > end { // the part from end to c[0] is on the boundary
        area += cross(along(p, d, end), along(p, d, c[0])) / 2
    }
    end = math.Max(end, c[1])
}
```

::: example ex:hkk-union (Hai tam giác tính bằng tay)
Cho $T_1$ có các đỉnh $(0, 0)$, $(2, 0)$, $(0, 2)$, và cho $T_2$ là $T_1$ dời sang trái một đoạn $1$. Phần chung có các đỉnh $(0, 0)$, $(1, 0)$, $(0, 1)$, nên diện tích của hợp là $2 + 2 - \frac12 = \frac72$. Bây giờ ta làm theo thuật toán.

Các cạnh trên đường thẳng $y = 0$ góp $0$, vì $a_1 b_2 - a_2 b_1 = 0$ với các điểm trên một đường thẳng qua $0$. Với cạnh của $T_1$ trên đường thẳng $x = 0$ cũng vậy. Cạnh của $T_1$ từ $(2, 0)$ đến $(0, 2)$ không gặp $T_2$, và nó góp $\frac12 (2 \cdot 2 - 0) = 2$. Cạnh của $T_2$ từ $(1, 0)$ đến $(-1, 2)$ nằm trong $T_1$ với $t \in [0, \frac12]$. Phần tự do của nó đi từ $(0, 1)$ đến $(-1, 2)$ và góp $\frac12 (0 \cdot 2 - 1 \cdot (-1)) = \frac12$. Cạnh của $T_2$ từ $(-1, 2)$ đến $(-1, 0)$ là tự do và góp $\frac12 (0 + 2) = 1$. Tổng là $2 + \frac12 + 1 = \frac72$.
:::

Kết quả là chính xác, không kể sai số làm tròn. Với $N$ tam giác chi phí là $O(N^2 \log N)$, và $k = 10$ với $1024$ tam giác mất vài giây. Việc dựng chính cây đó là một vòng lặp ngắn theo các bước của @thm:hkk-perron.

::: algorithm alg:hkk-tree (Cây Perron)
Đầu vào: một tam giác và các tỉ số $\alpha_1, \dots, \alpha_k$ thuộc $[\frac12, 1)$. Các độ dài là bội của đáy.

1. Cắt đáy thành $2^k$ phần. Mỗi tam giác mỏng là một nhóm có lõi với đáy $\beta = 2^{-k}$. Mọi độ dời là $0$.
2. Với $i = 1, \dots, k$: ghép các nhóm thành từng cặp. Tịnh tiến mỗi tam giác của nhóm bên phải sao cho đáy của lõi của nhóm này bắt đầu ở bên phải điểm đầu của lõi bên trái một đoạn $\beta - 2(1 - \alpha_i)\beta$. Sau đó thay $\beta$ bằng $2\alpha_i\beta$.
3. Trả về các tam giác mỏng cùng với các độ dời của chúng.
:::

Trong @fig:hkk-area ta so sánh các diện tích với các cận. Với các tỉ số đều bằng $\alpha_k$, diện tích nhỏ hơn một chút so với cận trong chứng minh, vì một số tai chồng lên nhau. Các tỉ số $\alpha_i = \frac{k + 2 - i}{k + 3 - i}$ của @exr:hkk-best-ratio làm chiều cao của lõi giảm cùng một độ dài $\frac{1}{k+2}$ ở mỗi bước. Với chúng diện tích tính được là $\frac{2}{k+2} |T|$, không kể sai số làm tròn, nên ở đây các tai không chồng lên nhau. Số $\frac{2}{k+2}$ là giá trị nhỏ nhất của cận, nhưng không phải của diện tích. Các tỉ số khác cho một diện tích nhỏ hơn một chút, vì một số tai chồng lên nhau. Với $k = 3$ và các tỉ số $\frac23$, $\frac78$, $\frac23$ nó là $\frac{1553}{3888} |T| = 0.3994 \, |T|$, nhỏ hơn $\frac25 |T|$ (@exr:hkk-search).

::: figure fig:hkk-area {fig=n13-hkk-area width=0.85}
Diện tích của cây tính theo bội của $|T|$ với $2 \le k \le 10$. Các vòng tròn là cận @eq:hkk-perron với $\alpha = \alpha_k$, và các điểm đậm là diện tích tính được với tỉ số này. Các điểm nhạt là diện tích tính được với các tỉ số của @exr:hkk-best-ratio. Chúng nằm trên đường cong $\frac{2}{k+2}$ (nét đứt).
:::

::: check chk:hkk-computing
1. Vì sao một cạnh của một tam giác nằm bên trong một tam giác khác không góp gì vào diện tích?
2. Cây với $k = 10$ có bao nhiêu cạnh, và bước 1 tính nhiều nhất bao nhiêu khoảng?
:::

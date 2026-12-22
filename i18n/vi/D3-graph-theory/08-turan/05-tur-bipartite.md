---
title: "Các đồ thị hai phía bị cấm"
source: content/D3-graph-theory/08-turan/05-tur-bipartite.md
source_hash: "56a0b87b"
translator: agent
reviewed_by: ""
---

Nếu $H$ là đồ thị hai phía, đồ thị Turán $T_2(n)$ chứa $H$ khi $n$ lớn, và các cận của những mục trước không nói lên điều gì. Mục này chỉ ra rằng khi đó $\operatorname{ex}(n, H)$ nhỏ hơn nhiều so với $n^2$. Với chu trình 4 đỉnh, nó tìm ra bậc chính xác, $n^{3/2}$, bằng một đồ thị lấy từ một hình học hữu hạn.

## Chặn Kővári-Sós-Turán

Mọi đồ thị hai phía $H$ là một đồ thị con của một $K_{s,t}$ nào đó, nên chỉ cần cấm $K_{s,t}$. Chứng minh đếm các hình sao $K_{1,s}$ của đồ thị theo hai cách, như trong @fig:tur-kst.

::: figure fig:tur-kst {fig=d3-tur-kst width=0.65}
Phép đếm hai cách với $s = 2$ và $t = 3$. (a) Một đỉnh bậc 4 là tâm của $\binom{4}{2} = 6$ hình sao $K_{1,2}$. (b) Một tập $\{x, y\}$ là tập lá của một hình sao ứng với mỗi láng giềng chung của $x$ và $y$. Khi không có $K_{2,3}$, có nhiều nhất hai láng giềng chung như vậy.
:::

::: theorem thm:tur-kst (Chặn Kővári-Sós-Turán) {lean="none: Mathlib defines the Zarankiewicz numbers but does not have the Kővári-Sós-Turán bound; the proof is long"}
Cho $1 \le s \le t$. Khi đó
$$ \operatorname{ex}(n, K_{s,t}) \le \frac{1}{2} (t - 1)^{1/s}\, n^{2 - 1/s} + \frac{(s - 1)\, n}{2} . $$
:::

::: proof
Cho $G$ có $n$ đỉnh, $m$ cạnh và không có $K_{s,t}$. Đếm các cặp $(v, S)$ trong đó $S$ là một tập gồm $s$ láng giềng của $v$. Một đỉnh $v$ nằm trong $\binom{\deg v}{s}$ cặp. Một tập $S$ gồm $s$ đỉnh nằm trong nhiều nhất $t - 1$ cặp, vì $t$ láng giềng chung của $S$ sẽ cho một $K_{s,t}$. Vậy
$$ \sum_v \binom{\deg v}{s} \le (t - 1) \binom{n}{s} \le \frac{(t - 1)\, n^s}{s!} . $$ {#eq:tur-kst-count}
Cho $y_v = \max(\deg v - s + 1, 0)$. Khi đó $\binom{\deg v}{s} \ge y_v^s / s!$, vì cả hai vế bằng 0 khi $\deg v < s$, và trong trường hợp còn lại mỗi thừa số trong $s$ thừa số của $\deg v (\deg v - 1) \cdots (\deg v - s + 1)$ đều ít nhất bằng $y_v$. Cho $\bar y$ là trung bình của các $y_v$. Nếu $\bar y = 0$, mọi bậc đều nhỏ hơn $s$, và cận đúng. Ngược lại, bất đẳng thức Bernoulli $(1 + h)^s \ge 1 + sh$ với $h \ge -1$ cho $y_v^s \ge \bar y^s + s \bar y^{s-1} (y_v - \bar y)$, và lấy tổng theo $v$ cho $\sum_v y_v^s \ge n \bar y^s$. Cùng với @eq:tur-kst-count,
$$ n \bar y^s \le (t - 1)\, n^s , \qquad \text{nên} \qquad \bar y \le (t - 1)^{1/s}\, n^{1 - 1/s} . $$
Mỗi $\deg v \le y_v + s - 1$, nên $2m/n \le \bar y + s - 1$, và ta suy ra cận.
:::

Vậy $\operatorname{ex}(n, K_{s,t}) = O(n^{2 - 1/s})$ với $s$ và $t$ cố định, và $\operatorname{ex}(n, H) = o(n^2)$ với mọi đồ thị hai phía $H$. Với $s = t = 2$, cận trở thành $\operatorname{ex}(n, C_4) \le \frac{1}{2} n^{3/2} + \frac{n}{2}$, vì $K_{2,2} = C_4$.

## Một hình học không có chu trình 4 đỉnh

Một cận dưới tốt cần một đồ thị trong đó hai đỉnh không bao giờ có hai láng giềng chung, nhưng phần lớn các cặp có một láng giềng chung. Hình học hữu hạn cho một đồ thị như vậy. Với một số nguyên tố $p$, các số nguyên modulo $p$ tạo thành một trường $\mathbb{F}_p$ (@def:field). Điểm duy nhất cần kiểm tra là phần tử nghịch đảo: nếu $a \not\equiv 0$, ánh xạ $x \mapsto ax$ là đơn ánh trên $p$ lớp, vì $p \mid a(x - y)$ buộc $p \mid x - y$, nên có một $x$ với $ax \equiv 1$.

[Mặt phẳng xạ ảnh]{.idx} trên $\mathbb{F}_p$ có các điểm là các đường thẳng qua 0 trong $\mathbb{F}_p^3$. Mỗi điểm là tập các bội khác không $\lambda x$ của một vectơ khác không $x$. Có $p^3 - 1$ vectơ khác không và mỗi điểm chứa $p - 1$ vectơ trong số đó, nên có $p^2 + p + 1$ điểm. Các vectơ $(1, y, z)$, $(0, 1, z)$ và $(0, 0, 1)$ đặt tên cho mỗi điểm đúng một lần. Điều kiện $x \cdot y = x_1 y_1 + x_2 y_2 + x_3 y_3 = 0$ không thay đổi nếu $x$ hoặc $y$ được nhân với một vô hướng khác không, nên nó là một quan hệ giữa các điểm.

::: definition def:tur-polarity-graph (Đồ thị cực)
Cho $p$ là một số nguyên tố. **Đồ thị cực** $\operatorname{ER}_p$ có các đỉnh là $p^2 + p + 1$ điểm của mặt phẳng xạ ảnh trên $\mathbb{F}_p$, và hai điểm khác nhau $x$ và $y$ kề nhau khi $x \cdot y = 0$.
:::

::: lean def:tur-polarity-graph
:::

Một điểm $x$ với $x \cdot x = 0$ sẽ kề với chính nó, và ta bỏ đi các khuyên này. Những điểm như vậy được gọi là các [điểm tuyệt đối]{.idx}. @fig:tur-polarity cho $\operatorname{ER}_3$.

::: figure fig:tur-polarity {fig=d3-tur-polarity width=0.48}
Đồ thị cực $\operatorname{ER}_3$, với mỗi điểm được đặt tên bằng tọa độ của nó. Nó có 13 đỉnh và 24 cạnh. Bốn đỉnh rỗng là các điểm tuyệt đối, có bậc 3; các đỉnh còn lại có bậc 4. Không có hai đỉnh nào có hai láng giềng chung.
:::

::: theorem thm:tur-polarity (Đồ thị cực) {lean="none: needs the projective plane over ZMod p and counts of its points; the proof is long"}
Cho $p$ là một số nguyên tố.

1. $\operatorname{ER}_p$ có $p + 1$ đỉnh bậc $p$ và $p^2$ đỉnh bậc $p + 1$, nên nó có $\frac{1}{2} p (p + 1)^2$ cạnh.
2. $\operatorname{ER}_p$ không có $C_4$.
:::

::: proof
Ta chứng minh phần 2; phần 1 là @exr:tur-polarity. Một chu trình 4 đỉnh có hai đỉnh đối diện với hai láng giềng chung. Cho $x$ và $y$ là hai điểm khác nhau. Một láng giềng chung $z$ thỏa mãn $x \cdot z = 0$ và $y \cdot z = 0$. Các vectơ $x$ và $y$ độc lập tuyến tính, nên hai phương trình tuyến tính này có không gian nghiệm số chiều $3 - 2 = 1$. Không gian này là một điểm duy nhất. Vậy $x$ và $y$ có nhiều nhất một láng giềng chung.
:::

Trong `examples/D3/extremal`, hàm `Polarity` dựng $\operatorname{ER}_p$ từ danh sách các điểm:

```go file=examples/D3/extremal/extremal.go region=polarity
for i, x := range pts {
    for j := i + 1; j < len(pts); j++ {
        y := pts[j]
        if (x[0]*y[0]+x[1]*y[1]+x[2]*y[2])%p == 0 {
            mustAdd(g, i, j)
        }
    }
}
```

Phép kiểm thử kiểm tra cả hai phần của @thm:tur-polarity với $p = 2, 3, 5, 7, 11, 13$, bằng cách đếm láng giềng chung trên mọi cặp đỉnh.

::: theorem thm:tur-c4 (Bậc của $\operatorname{ex}(n, C_4)$) {lean="none: an asymptotic result that needs the polarity graphs and primes in short intervals"}
Khi $n \to \infty$, $\operatorname{ex}(n, C_4) = \left(\frac{1}{2} + o(1)\right) n^{3/2}$.
:::

::: proof
Cận trên là @thm:tur-kst với $s = t = 2$. Với cận dưới, cho $p$ là số nguyên tố lớn nhất với $p^2 + p + 1 \le n$. Đồ thị $\operatorname{ER}_p$ thêm $n - p^2 - p - 1$ đỉnh cô lập không có $C_4$ và có $\frac{1}{2} p (p+1)^2 > \frac{1}{2} p^3$ cạnh. Ta dùng mà không chứng minh một sự kiện của lý thuyết số: với mọi $\varepsilon > 0$ và mọi $x$ đủ lớn, có một số nguyên tố nằm giữa $(1 - \varepsilon) x$ và $x$. Vậy $p \ge (1 - o(1)) \sqrt{n}$, và đồ thị có ít nhất $(\frac{1}{2} - o(1))\, n^{3/2}$ cạnh.
:::

Brown đã dựng các đồ thị không có $K_{3,3}$ với khoảng $\frac{1}{2} n^{5/3}$ cạnh từ các mặt cầu trong $\mathbb{F}_p^3$ [@brown1966], nên số mũ của @thm:tur-kst là đúng với $s = 2$ và $s = 3$. Với $K_{4,4}$ và với chu trình $C_8$, bậc của số cực trị vẫn chưa được biết.

::: check chk:tur-bipartite
1. @thm:tur-kst cho gì khi $s = 1$? Đối chiếu nó với các đồ thị không có $K_{1,t}$.
2. Liệt kê các điểm của mặt phẳng xạ ảnh trên $\mathbb{F}_2$ và vẽ $\operatorname{ER}_2$.
3. Giải thích vì sao các vectơ của hai điểm khác nhau là độc lập tuyến tính.
:::

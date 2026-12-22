---
title: "Cân bằng các tập"
source: content/D4-probabilistic-method/10-discrepancy/01-dsc-opening.md
source_hash: "ca363ecd"
translator: agent
reviewed_by: ""
---

Một hệ tập trên một tập hữu hạn $X$ là một danh sách $\mathcal{S} = (S_1, \dots, S_m)$ các tập con của $X$. Nó là một [[hypergraph|siêu đồ thị]] (@def:fmm-hypergraph) mà các cạnh có thể lặp lại hoặc rỗng. Ta gọi các phần tử của $X$ là các điểm. Thường thì $X = [n] = \{1, \dots, n\}$, và khi đó hệ là một ma trận $m \times n$ gồm các số không và một, như trong @fig:dsc-opening.

::: definition def:dsc-discrepancy (Độ lệch)
Cho $\mathcal{S} = (S_1, \dots, S_m)$ là một hệ tập trên một tập hữu hạn khác rỗng $X$, với $m \ge 1$. Một phép tô màu là một ánh xạ $\chi \colon X \to \{-1, 1\}$. Với một tập $S \subseteq X$, đặt
$$ \chi(S) = \sum_{j \in S} \chi(j) , $$ {#eq:dsc-set-sum}
với $\chi(\emptyset) = 0$. Ta gọi số sau là **độ lệch** của $\chi$ trên $\mathcal{S}$: $\operatorname{disc}(\mathcal{S}, \chi) = \max_i \lvert \chi(S_i) \rvert$, và độ lệch của $\mathcal{S}$ là
$$ \operatorname{disc}(\mathcal{S}) = \min_{\chi} \operatorname{disc}(\mathcal{S}, \chi) , $$
cực tiểu lấy trên mọi $2^{\lvert X \rvert}$ phép tô màu.
:::

::: lean def:dsc-discrepancy
:::

Tổng $\chi(S)$ là số điểm của $S$ có màu $+1$ trừ đi số điểm có màu $-1$. Vậy $\chi(S) \equiv \lvert S \rvert \pmod 2$, và một tập có kích thước lẻ có $\lvert \chi(S) \rvert \ge 1$ với mọi phép tô màu. Trong D1, ký hiệu $\chi(G)$ là sắc số của một đồ thị. Trong chương này $\chi$ luôn là một phép tô màu bằng dấu, và $\chi(S)$ là tổng @eq:dsc-set-sum.

::: example ex:dsc-intervals (Các khoảng)
Cho $n \ge 1$, và cho $\mathcal{S}$ là hệ gồm mọi khoảng $\{a, a + 1, \dots, b\}$ với $1 \le a \le b \le n$. Phép tô màu xen kẽ $\chi(j) = (-1)^{j+1}$ cho mỗi khoảng tổng 0 hoặc $\pm 1$, vì các dấu triệt tiêu theo từng cặp. Mỗi khoảng một điểm có tổng $\pm 1$. Vậy $\operatorname{disc}(\mathcal{S}) = 1$, mặc dù hệ có $n(n + 1)/2$ tập.
:::

Một tập $S$ có mọi điểm cùng một màu thì có $\lvert \chi(S) \rvert = \lvert S \rvert$. Điều này liên hệ độ lệch với [[property-b|tính chất B]] của Chương 1 (@def:fmm-property-b).

::: remark rem:dsc-property-b (Độ lệch nhỏ cho tính chất B)
Nếu $\operatorname{disc}(\mathcal{S}) < \lvert S_i \rvert$ với mỗi $i$, thì một phép tô màu tốt nhất không để tập nào chỉ có một màu, nên siêu đồ thị có tính chất B. Tính chất B đòi hỏi ít hơn nhiều. Với $S_1 = [n]$ và $S_2 = \{1, 2\}$ với $n \ge 2$, phép tô màu với $\chi(1) = 1$ và $\chi(j) = -1$ với $j \ge 2$ không để tập nào chỉ có một màu, nhưng $\chi(S_1) = 2 - n$.
:::

## Một phép tô màu ngẫu nhiên

Chọn mỗi $\chi(j)$ bằng $+1$ hoặc $-1$ với xác suất $1/2$, một cách độc lập. Với một tập $S$, tổng $\chi(S)$ có trung bình 0 và phương sai $\lvert S \rvert$. Bất đẳng thức Hoeffding chặn xác suất của một tổng lớn, và cận hợp xử lý mọi tập cùng một lúc.

::: theorem thm:dsc-random (Một phép tô màu ngẫu nhiên) {lean="none: Chernoff bounds for `±1` sums in counting form are not in Mathlib"}
Cho $\mathcal{S} = (S_1, \dots, S_m)$ là một hệ tập trên $[n]$, với $n, m \ge 1$, và đặt
$$ t = \sqrt{2 n \ln(2m)} . $$ {#eq:dsc-random-bound}
Một phép tô màu ngẫu nhiên đều $\chi$ có $\lvert \chi(S_i) \rvert \le t$ với mọi $i$ với xác suất dương. Vậy $\operatorname{disc}(\mathcal{S}) \le \sqrt{2 n \ln(2m)}$. Nói riêng, $n$ tập trên $n$ điểm có độ lệch không quá $\sqrt{2 n \ln(2n)}$.
:::

::: proof
Cố định một tập $S = S_i$. Nếu $S = \emptyset$ thì $\chi(S) = 0$. Ngược lại, $\chi(S)$ là tổng của $\lvert S \rvert$ số hạng độc lập nhận giá trị trong $[-1, 1]$ và có trung bình 0. Cho $s > 0$. Bất đẳng thức Hoeffding (@thm:hoeffding) với $b_j - a_j = 2$ cho
$$ \mathbb{P}(\chi(S) \ge s) \le \exp \left( - \frac{2 s^2}{4 \lvert S \rvert} \right) \le \exp \left( - \frac{s^2}{2n} \right) , $$
và cùng cận đó cho $\mathbb{P}(\chi(S) \le -s)$. Tổng $\chi(S)$ là một số nguyên. Vậy $\chi(S) > t$ nghĩa là $\chi(S) \ge s$ với $s = \lfloor t \rfloor + 1 > t$. Ở đây $t > 0$, vì $2m \ge 2$. Do đó
$$ \mathbb{P} \bigl( \lvert \chi(S) \rvert > t \bigr) \le 2 \exp \left( - \frac{s^2}{2n} \right) < 2 \exp \left( - \frac{t^2}{2n} \right) = 2 e^{-\ln(2m)} = \frac{1}{m} . $$
Theo cận hợp (@thm:union-bound), xác suất để một tập nào đó có $\lvert \chi(S_i) \rvert > t$ nhỏ hơn $m \cdot (1/m) = 1$. Vậy với xác suất dương không có tập nào như vậy. Với $m = n$, cận là $\sqrt{2 n \ln(2n)}$.
:::

::: pitfall pit:dsc-strict (Cận hợp cần một bất đẳng thức ngặt)
Không có bước lấy số nguyên, chứng minh cho $\mathbb{P}(\lvert \chi(S) \rvert > t) \le 1/m$, và cận hợp chỉ cho rằng xác suất có một tập xấu không vượt quá 1. Điều đó không chứng minh được gì. Bước $s = \lfloor t \rfloor + 1$ làm cho bất đẳng thức trở thành ngặt.
:::

@fig:dsc-random so sánh cận này với các phép tô màu ngẫu nhiên của các hệ ngẫu nhiên. Cận này xấp xỉ hai lần giá trị trung bình. Một tập ngẫu nhiên của một hệ ngẫu nhiên có khoảng $n/2$ điểm, nên tổng của nó có độ lệch chuẩn khoảng $\sqrt{n/2}$, còn chứng minh dùng $\sqrt{n}$.

::: figure fig:dsc-random {fig=d4-dsc-random width=1}
Các hệ ngẫu nhiên gồm $n$ tập trên $n$ điểm với $n = 10, 20, \dots, 200$, trong đó mỗi cặp gồm một tập và một điểm là một quan hệ liên thuộc với xác suất $1/2$ (hạt giống 1). Mỗi hệ nhận 20 phép tô màu ngẫu nhiên đều. Các chấm cho giá trị trung bình và giá trị nhỏ nhất trong 20 giá trị của $\operatorname{disc}(\mathcal{S}, \chi)$, và đường cong là cận $\sqrt{2 n \ln(2n)}$ của @thm:dsc-random. Tại $n = 200$, trung bình là $24.85$, giá trị nhỏ nhất là 17, và cận là $48.95$. Cả 400 giá trị đều nằm dưới đường cong.
:::

## Phép tô màu ngẫu nhiên dưới dạng chương trình

Chứng minh cho một thuật toán: rút các phép tô màu cho đến khi có một phép đạt cận.

::: algorithm alg:dsc-random (Tô màu ngẫu nhiên)
1. đặt $t = \sqrt{2 n \ln(2m)}$
2. rút một phép tô màu ngẫu nhiên đều $\chi$, và tính $\chi(S_i)$ với mỗi $i$
3. nếu $\lvert \chi(S_i) \rvert \le t$ với mọi $i$, trả về $\chi$; ngược lại quay lại bước 2
:::

Vòng lặp kết thúc với xác suất 1. Với $\sqrt{2 n \ln(4m)}$ thay cho $t$, mỗi lần rút thất bại với xác suất nhỏ hơn $1/2$, nên số lần rút trung bình nhỏ hơn 2. Hàm `ColorRandom` trong `examples/D4/discrepancy` dừng sau một số lần rút cho trước.

```go file=examples/D4/discrepancy/discrepancy.go region=random
for k := 0; k < tries; k++ {
    x = RandomColoring(s.N, rng)
    if float64(s.Disc(x)) <= bound {
        return x, true
    }
}
```

Phép kiểm thử kiểm tra rằng `ColorRandom` đạt cận $32.55$ trong vòng 100 lần rút trên 20 hệ ngẫu nhiên gồm 100 tập trên 100 điểm.

::: check chk:dsc-opening
1. Cho $n = 5$ và $S_1 = \{1, 2, 3\}$, $S_2 = \{3, 4, 5\}$, $S_3 = \{1, 5\}$. Tìm $\operatorname{disc}(\mathcal{S})$.
2. Với $n = m = 100$, tính cận của @thm:dsc-random. So sánh nó với $n$, tổng lớn nhất có thể.
3. Vì sao chứng minh của @thm:dsc-random dùng $\lvert S \rvert \le n$, và một cận tốt hơn cho $\lvert S \rvert$ sẽ giúp ích ở đâu?
:::

---
title: "Độ ảnh hưởng của một tọa độ"
source: content/D9-boolean-functions/02-influences/02-infl-influence.md
source_hash: "224640cc"
translator: agent
reviewed_by: ""
---

Mục này biến phép đếm ở phần mở đầu thành một định nghĩa cho mọi hàm Boole. Nhắc lại rằng $x^{\oplus i}$ là điểm $x$ với dấu của $x_i$ đã đổi.

::: definition def:infl-influence (Độ ảnh hưởng của một tọa độ) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ và $i \in [n]$. Tọa độ $i$ là một **tọa độ then chốt** (pivotal coordinate) đối với $f$ tại điểm $x$ nếu $f(x) \ne f(x^{\oplus i})$. Với tọa độ $i$, **độ ảnh hưởng của một tọa độ** lên $f$ là

$$ \operatorname{Inf}_i[f] = \Pr_x\big[ f(x) \ne f(x^{\oplus i}) \big] , $$

tức là xác suất để $i$ là tọa độ then chốt tại một điểm ngẫu nhiên $x$ có phân phối đều. Số $\mathbf{I}[f] = \sum_{i=1}^{n} \operatorname{Inf}_i[f]$ là **tổng độ ảnh hưởng** của $f$, và $\operatorname{MaxInf}[f] = \max_i \operatorname{Inf}_i[f]$ là độ ảnh hưởng lớn nhất.
:::

Tọa độ $i$ là tọa độ then chốt tại $x$ khi và chỉ khi nó là tọa độ then chốt tại $x^{\oplus i}$. Vậy các điểm đi thành cặp, và độ ảnh hưởng là tỉ lệ các cặp $\{x, x^{\oplus i}\}$ mà trên đó $f$ nhận hai giá trị. Các cặp này là các cạnh theo hướng $i$ của [[hypercube-graph|đồ thị siêu lập phương]] $Q_n$ (@def:graph-hypercube), khi ta viết mỗi điểm thành một từ nhị phân.

## Hai cách đọc tổng độ ảnh hưởng

Mỗi hướng trong $n$ hướng có $2^{n-1}$ cạnh, nên $Q_n$ có $n 2^{n-1}$ cạnh. Gọi $b_i$ là số cạnh theo hướng $i$ có hai đầu mang giá trị khác nhau. Một cạnh như vậy có hai đầu, và $i$ là tọa độ then chốt tại cả hai. Vậy $\operatorname{Inf}_i[f] = 2 b_i / 2^n = b_i / 2^{n-1}$, và

$$ \mathbf{I}[f] = \sum_{i=1}^n \frac{b_i}{2^{n-1}} = n \cdot \frac{b_1 + \dots + b_n}{n 2^{n-1}} . $$

Vậy tổng độ ảnh hưởng bằng $n$ lần tỉ lệ các cạnh của hình lập phương có hai giá trị khác nhau. Với cách đọc thứ hai, gọi $N(x)$ là số tọa độ then chốt đối với $f$ tại $x$. Khi đó $N(x) = \sum_i 1[f(x) \ne f(x^{\oplus i})]$, và tính tuyến tính của trung bình cho

$$ \mathbf{I}[f] = \mathbb{E}_x[N(x)] . $$

Tổng độ ảnh hưởng là số trung bình các tọa độ then chốt.

@fig:infl-edges cho thấy đa số của ba bit. Sáu trong mười hai cạnh có hai giá trị, hai cạnh theo mỗi hướng. Vậy $\operatorname{Inf}_i[\mathrm{Maj}_3] = \frac{2}{4} = \frac{1}{2}$ với mỗi $i$, và $\mathbf{I}[\mathrm{Maj}_3] = \frac{3}{2} = 3 \cdot \frac{6}{12}$.

::: example ex:infl-small (AND, một hàm chẵn lẻ và hàm chọn)
Với $\mathrm{AND}_n$, tọa độ $i$ là tọa độ then chốt tại $x$ khi và chỉ khi mọi tọa độ khác đều bằng $-1$. Khi đó một mình $x_i$ quyết định xem có phải mọi đầu vào đều là “đúng” không. Điều này có xác suất $2^{-(n-1)}$, nên $\operatorname{Inf}_i[\mathrm{AND}_n] = 2^{1-n}$ và $\mathbf{I}[\mathrm{AND}_n] = n 2^{1-n}$. Với $n = 3$, mỗi độ ảnh hưởng là $\frac{1}{4}$.

Với hàm chẵn lẻ $\chi_S$, khi đổi $x_i$ với $i \in S$, dấu của tích đổi tại mọi điểm. Vậy $\operatorname{Inf}_i[\chi_S] = 1$ với $i \in S$ và $0$ với $i \notin S$, và $\mathbf{I}[\chi_S] = |S|$.

Cho $f$ là hàm chọn trong @ex:wcub-selector: $f(x) = x_2$ nếu $x_1 = 1$ và $f(x) = x_3$ nếu $x_1 = -1$. Bit $x_1$ là tọa độ then chốt khi $x_2 \ne x_3$, với xác suất $\frac{1}{2}$. Bit $x_2$ là tọa độ then chốt khi $x_1 = 1$, và $x_3$ là tọa độ then chốt khi $x_1 = -1$. Vậy cả ba độ ảnh hưởng đều bằng $\frac{1}{2}$, và $\mathbf{I}[f] = \frac{3}{2}$.
:::

::: example ex:infl-address (Bit địa chỉ và bit dữ liệu)
Hàm địa chỉ trong @exr:wcub-address có hai bit địa chỉ $x_1, x_2$ và bốn bit dữ liệu. Nó trả về bit dữ liệu có chỉ số $(x_1, x_2)$. Một bit dữ liệu là tọa độ then chốt khi và chỉ khi địa chỉ trỏ đến nó, với xác suất $\frac{1}{4}$. Một bit địa chỉ là tọa độ then chốt khi việc đổi bit này chuyển địa chỉ sang một bit dữ liệu có giá trị khác. Hai bit dữ liệu đó độc lập, nên điều này có xác suất $\frac{1}{2}$. Tổng độ ảnh hưởng là $2 \cdot \frac{1}{2} + 4 \cdot \frac{1}{4} = 2$.
:::

::: example ex:infl-majority-five (Đa số của năm bit, bằng cách đếm cạnh)
Gọi $k(x)$ là số tọa độ bằng $-1$ của $x$. Khi đó $\mathrm{Maj}_5(x) = -1$ khi và chỉ khi $k(x) \ge 3$. Tại một điểm có $k = 2$, mỗi tọa độ trong ba tọa độ bằng $1$ là tọa độ then chốt, vì đổi nó thì $k = 3$. Tại một điểm có $k = 3$, mỗi tọa độ trong ba tọa độ bằng $-1$ là tọa độ then chốt. Tại mọi điểm khác, không có tọa độ then chốt nào. Có $\binom{5}{2} + \binom{5}{3} = 20$ điểm có $k = 2$ hoặc $k = 3$, nên

$$ \mathbf{I}[\mathrm{Maj}_5] = \mathbb{E}[N] = \frac{20 \cdot 3}{32} = \frac{15}{8} . $$

Theo tính đối xứng, mỗi độ ảnh hưởng là $\frac{3}{8}$. @sec:infl-derivative tìm ra cùng số này từ các hệ số.
:::

Chương trình trong examples/D9/influence đếm trực tiếp các cạnh có hai giá trị. Một điểm là một số có bit $j$ bằng $1$ khi $x_{j+1} = -1$, nên `x^(1<<i)` là điểm $x^{\oplus (i+1)}$. Độ ảnh hưởng là `c[i]` chia cho $2^n$.

```go file=examples/D9/influence/influence.go region=pivotal
for i := range n {
    for x := range v {
        if v[x] != v[x^(1<<i)] {
            c[i]++
        }
    }
}
```

Nó tìm được $\frac{70}{256}$ cho mỗi người bỏ phiếu của $\mathrm{Maj}_9$ và $\frac{1}{4}$ cho mỗi người bỏ phiếu theo quy tắc ủy ban trong @sec:infl-opening.

::: check chk:infl-influence

1. Tìm $\operatorname{Inf}_i[\mathrm{OR}_2]$ và $\mathbf{I}[\mathrm{OR}_2]$.
2. Có bao nhiêu cạnh của $Q_3$ có hai giá trị với hàm chẵn lẻ $x_1 x_2 x_3$?
3. Chỉ ra rằng $\operatorname{Inf}_i[-f] = \operatorname{Inf}_i[f]$ và $\operatorname{Inf}_i[g] = \operatorname{Inf}_i[f]$ với $g(x) = f(-x)$.
:::

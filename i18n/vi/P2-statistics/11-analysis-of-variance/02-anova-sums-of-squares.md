---
title: "Các tổng bình phương và kiểm định F"
source: content/P2-statistics/11-analysis-of-variance/02-anova-sums-of-squares.md
source_hash: "84913801"
translator: agent
reviewed_by: ""
---

Độ lệch của một đáp ứng so với trung bình chung có hai phần: độ lệch của trung bình nhóm của nó so với trung bình chung, và độ lệch của đáp ứng so với trung bình nhóm của nó. @fig:anova-opening đánh dấu hai phần này cho một thửa. Bình phương rồi cộng trên mọi đơn vị cho ba tổng bình phương, và chúng cộng lại khớp với nhau.

## Phép phân tích

::: definition def:anova-sums-of-squares (Các tổng bình phương)
Với dữ liệu của một bố trí một nhân tố, các tổng bình phương toàn phần, giữa các nhóm và trong nhóm là
$$ \operatorname{SST} = \sum_{i,j} (Y_{ij} - \overline{Y}_{\cdot\cdot})^2 , \qquad \operatorname{SSB} = \sum_i n_i (\overline{Y}_{i\cdot} - \overline{Y}_{\cdot\cdot})^2 , \qquad \operatorname{SSW} = \sum_{i,j} (Y_{ij} - \overline{Y}_{i\cdot})^2 . $$
:::

::: lean def:anova-sums-of-squares
:::

$\operatorname{SSB}$ là **tổng bình phương giữa các nhóm**: nó lớn khi các trung bình nhóm cách xa nhau. $\operatorname{SSW}$ là **tổng bình phương trong nhóm**: nó đo độ phân tán bên trong các nhóm, và $\frac{\operatorname{SSW}}{N - k}$ gộp $k$ phương sai mẫu, với các trọng số $n_i - 1$.

::: theorem thm:anova-decomposition (Phép phân tích các tổng bình phương)
Với mọi số $y_{ij}$, $\operatorname{SST} = \operatorname{SSB} + \operatorname{SSW}$.
:::

::: proof
Viết $y_{ij} - \overline{y}_{\cdot\cdot} = (\overline{y}_{i\cdot} - \overline{y}_{\cdot\cdot}) + (y_{ij} - \overline{y}_{i\cdot})$ rồi bình phương:
$$ \operatorname{SST} = \sum_{i,j}(\overline{y}_{i\cdot} - \overline{y}_{\cdot\cdot})^2 + \sum_{i,j}(y_{ij} - \overline{y}_{i\cdot})^2 + 2\sum_i (\overline{y}_{i\cdot} - \overline{y}_{\cdot\cdot}) \sum_j (y_{ij} - \overline{y}_{i\cdot}) . $$
Tổng thứ nhất là $\operatorname{SSB}$, vì số hạng của nó không phụ thuộc vào $j$. Tổng thứ hai là $\operatorname{SSW}$. Trong số hạng cuối, tổng bên trong bằng $n_i\overline{y}_{i\cdot} - n_i\overline{y}_{i\cdot} = 0$ với mỗi $i$.
:::

::: lean thm:anova-decomposition
:::

@fig:anova-decomposition cho thấy cách tách với từng thửa trong hai mươi thửa của Lan. Bình phương của các phần dưới cộng lại bằng $\operatorname{SSB} = 85$, và bình phương của các phần trên cộng lại bằng $\operatorname{SSW} = 48$.

::: figure fig:anova-decomposition {fig=p2-anova-decomposition width=1}
Độ lệch $y_{ij} - \overline{y}_{\cdot\cdot}$ của từng thửa trong hai mươi thửa của Lan, vẽ thành một thanh xuất phát từ trung bình chung. Thanh tách thành phần $\overline{y}_{i\cdot} - \overline{y}_{\cdot\cdot}$ giữa các nhóm (từ 0 đến dấu chấm) và phần $y_{ij} - \overline{y}_{i\cdot}$ trong nhóm (từ dấu chấm đến đầu thanh). Phần thứ nhất như nhau với năm thửa của một nhóm.
:::

Đẳng thức có một ý nghĩa hình học. Đặt $N$ đáp ứng vào một vectơ $\mathbf{y}$ của $\mathbb{R}^N$. Gọi $\mathbf{m}$ là vectơ lặp lại mỗi trung bình nhóm $\overline{y}_{i\cdot}$ tại các vị trí của nhóm $i$, và $\overline{y}_{\cdot\cdot}\mathbf{1}$ là vectơ của trung bình chung. Khi đó $\mathbf{y} - \overline{y}_{\cdot\cdot}\mathbf{1} = (\mathbf{m} - \overline{y}_{\cdot\cdot}\mathbf{1}) + (\mathbf{y} - \mathbf{m})$, hai phần trực giao với nhau, và định lý chính là định lý Pythagore (@fig:anova-geometry).

::: figure fig:anova-geometry {fig=p2-anova-geometry width=0.7}
Vectơ dữ liệu đã quy tâm $\mathbf{y} - \overline{y}_{\cdot\cdot}\mathbf{1}$, hình chiếu $\mathbf{m} - \overline{y}_{\cdot\cdot}\mathbf{1}$ của nó lên không gian xử lý, vẽ thành một mặt phẳng, và phần dư $\mathbf{y} - \mathbf{m}$, vuông góc. Bình phương các độ dài là $\operatorname{SST}$, $\operatorname{SSB}$ và $\operatorname{SSW}$.
:::

## Bảng ANOVA và kiểm định F

::: definition def:anova-mean-square (Các bình phương trung bình và thống kê F)
**Bình phương trung bình** giữa các nhóm là $\operatorname{MSB} = \frac{\operatorname{SSB}}{k - 1}$, và bình phương trung bình trong nhóm là $\operatorname{MSW} = \frac{\operatorname{SSW}}{N - k}$. Thống kê $F$ là $F = \frac{\operatorname{MSB}}{\operatorname{MSW}}$.
:::

::: lean def:anova-mean-square
:::

Mỗi bình phương trung bình là một tổng bình phương chia cho số bậc tự do của nó. Có $k$ trung bình nhóm, ràng buộc với trung bình chung bởi một hệ thức tuyến tính, nên $\operatorname{SSB}$ có $k - 1$ bậc tự do. Mỗi nhóm gồm $n_i$ độ lệch có tổng bằng 0, nên $\operatorname{SSW}$ có $\sum_i (n_i - 1) = N - k$ bậc tự do. Các bậc tự do cộng lại giống như các tổng: $(k - 1) + (N - k) = N - 1$. **Bảng ANOVA** liệt kê, với mỗi nguồn biến thiên, tổng bình phương, số bậc tự do, bình phương trung bình và thống kê $F$.

::: theorem thm:anova-f-null (Phân phối của thống kê F)
Giả sử có mô hình của @def:anova-one-way-model, với $1 < k < N$. Khi đó

1. $\frac{\operatorname{SSW}}{\sigma^2} \sim \chi^2(N - k)$, và $\operatorname{SSW}$ độc lập với các trung bình nhóm $\overline{Y}_{1\cdot}, \ldots, \overline{Y}_{k\cdot}$;
2. dưới $H_0$, $\frac{\operatorname{SSB}}{\sigma^2} \sim \chi^2(k - 1)$ và $F \sim F(k - 1, N - k)$.
:::

::: proof
Gọi $\mathbf{Y}$ là vectơ các đáp ứng, $\boldsymbol{\mu}$ là kỳ vọng của nó và $\mathbf{Z} = \frac{1}{\sigma}(\mathbf{Y} - \boldsymbol{\mu})$, một vectơ chuẩn tắc của $\mathbb{R}^N$. Gọi $V_T$ là không gian xử lý, sinh bởi các vectơ chỉ thị của $k$ nhóm, có số chiều $k$. Gọi $V_0$ là đường thẳng của $\mathbf{1}$, nằm trong $V_T$. Gọi $P_T$ và $P_0$ là các ma trận chiếu lên $V_T$ và $V_0$.

Hình chiếu của $\mathbf{y}$ lên $V_T$ là vectơ $\mathbf{m}$ của các trung bình nhóm, vì $\mathbf{y} - \mathbf{m}$ trực giao với mỗi vectơ chỉ thị: các thành phần của nó có tổng bằng 0 trong mỗi nhóm. Tương tự, $P_0\mathbf{y} = \overline{y}_{\cdot\cdot}\mathbf{1}$. Vậy $\operatorname{SSW} = \lVert (I - P_T)\mathbf{Y} \rVert^2$ và $\operatorname{SSB} = \lVert (P_T - P_0)\mathbf{Y} \rVert^2$. Ma trận $P_T - P_0$ là phép chiếu lên $L = V_T \cap V_0^\perp$, có số chiều $k - 1$.

1. Kỳ vọng $\boldsymbol{\mu}$ nằm trong $V_T$, nên $(I - P_T)\mathbf{Y} = \sigma(I - P_T)\mathbf{Z}$. Theo @thm:sdist-projection-chi-squared với $P = P_T$, $\frac{\operatorname{SSW}}{\sigma^2} = \lVert (I - P_T)\mathbf{Z} \rVert^2 \sim \chi^2(N - k)$, và nó độc lập với $P_T\mathbf{Z}$. Các trung bình nhóm là các thành phần của $P_T\mathbf{Y} = \boldsymbol{\mu} + \sigma P_T\mathbf{Z}$.
2. Dưới $H_0$, $\boldsymbol{\mu} = \mu\mathbf{1}$ nằm trong $V_0$, nên $(P_T - P_0)\mathbf{Y} = \sigma(P_T - P_0)\mathbf{Z}$. Cùng định lý đó với phép chiếu lên $L$ cho $\frac{\operatorname{SSB}}{\sigma^2} \sim \chi^2(k - 1)$. Nó là một hàm của các trung bình nhóm, nên độc lập với $\operatorname{SSW}$ theo phần 1. Khi đó $F = \frac{(\operatorname{SSB}/\sigma^2)/(k - 1)}{(\operatorname{SSW}/\sigma^2)/(N - k)}$ là tỉ số của @def:sdist-f, và $\sigma$ triệt tiêu.
:::

::: lean thm:anova-f-null
:::

**Kiểm định F** bác bỏ $H_0$ ở mức $\alpha$ khi $F > F_{k-1,N-k,\alpha}$, và giá trị p của nó là $\mathbb{P}(F' \ge F)$ với $F' \sim F(k - 1, N - k)$. Kiểm định là một phía: các khác biệt giữa các trung bình làm $\operatorname{SSB}$ lớn, và không có gì làm nó nhỏ. @fig:anova-f-null so sánh các giá trị mô phỏng của $F$ với hàm mật độ.

::: figure fig:anova-f-null {fig=p2-anova-f-null width=0.8}
Một biểu đồ tần số ghép nhóm của 20000 giá trị của $F$ với bốn nhóm gồm 5 giá trị chuẩn có trung bình bằng nhau, mô phỏng với một hạt giống cố định, và hàm mật độ của $F(3, 16)$. Phần đuôi tô đậm vượt quá $F_{3,16,0.05} = 3.239$ chứa 5.0 phần trăm số giá trị mô phỏng.
:::

::: example ex:anova-lan-table (Bảng ANOVA của Lan)
Với dữ liệu của Lan, $\operatorname{SSB} = 5\big((-2.5)^2 + 1.5^2 + (-1.5)^2 + 2.5^2\big) = 85$. Bốn nhóm có các tổng bình phương độ lệch 10, 10, 10 và 18, nên $\operatorname{SSW} = 48$, và $\operatorname{SST} = 133$.

| Nguồn | SS | df | MS | $F$ |
| --- | --- | --- | --- | --- |
| Giữa các nhóm | 85 | 3 | 28.33 | 9.44 |
| Trong nhóm | 48 | 16 | 3.00 | |
| Toàn phần | 133 | 19 | | |

$F = 9.44$ vượt xa $F_{3,16,0.05} = 3.239$, và giá trị p là 0.0008. Các loại phân bón khác nhau. Ước lượng của $\sigma$ là $s = \sqrt{\operatorname{MSW}} = 1.73$ kg.
:::

Bảng này là kết quả của một thuật toán ngắn. Hai lượt duyệt qua dữ liệu an toàn hơn công thức $\operatorname{SST} = \sum y_{ij}^2 - N\overline{y}_{\cdot\cdot}^2$, công thức này mất chữ số khi trung bình lớn so với độ phân tán.

::: example ex:anova-cancellation (Các chữ số bị mất)
Cộng $10^8$ vào mỗi giá trị trong hai mươi giá trị của Lan, như thể một bộ đếm ghi chúng từ một điểm xuất phát lớn. Các độ lệch không đổi, nên $\operatorname{SST} = 133$. Trong độ chính xác kép, với các giá trị được cộng theo thứ tự, công thức $\sum y_{ij}^2 - N\overline{y}_{\cdot\cdot}^2$ cho 128. Tổng các bình phương gần $2 \cdot 10^{17}$, nơi khoảng cách giữa hai số double là 32. Với $10^9$ thay cho $10^8$ nó cho 0. Hai lượt duyệt cho 133 trong cả hai trường hợp, vì chúng bình phương các độ lệch, vốn nhỏ.
:::

::: algorithm alg:anova-one-way (Phân tích phương sai một nhân tố)
Đầu vào: các nhóm $y_{i1}, \ldots, y_{in_i}$ với $i = 1, \ldots, k$, và một mức $\alpha$.

1. Tính $N$, các trung bình nhóm $\overline{y}_{i\cdot}$ và trung bình chung $\overline{y}_{\cdot\cdot}$.
2. Trong lượt duyệt thứ hai, cộng $n_i(\overline{y}_{i\cdot} - \overline{y}_{\cdot\cdot})^2$ vào $\operatorname{SSB}$ và mỗi $(y_{ij} - \overline{y}_{i\cdot})^2$ vào $\operatorname{SSW}$.
3. Tính $\operatorname{MSB}$, $\operatorname{MSW}$ và $F$.
4. Trả về bảng và giá trị p $\mathbb{P}(F' \ge F)$, với hàm phân phối của $F$ từ @alg:sdist-incomplete-beta.
:::

```go file=examples/P2/anova/anova.go region=oneway
// OneWay returns the one-way ANOVA table of k groups, which may differ in
// size: the rows "between", "within" and "total".
func OneWay(groups [][]float64) Table {
    k, n, sum := len(groups), 0, 0.0
    for _, g := range groups {
        n += len(g)
        for _, v := range g {
            sum += v
        }
    }
    grand := sum / float64(n)
    ssb, ssw, sst := 0.0, 0.0, 0.0
    for _, g := range groups {
        m := mean(g)
        ssb += float64(len(g)) * (m - grand) * (m - grand)
        for _, v := range g {
            ssw += (v - m) * (v - m)
            sst += (v - grand) * (v - grand)
        }
    }
    t := Table{{Source: "between", SS: ssb, DF: k - 1}, {Source: "within", SS: ssw, DF: n - k}}
    return finish(t, sst, n-1)
}
```

## Hai nhóm

Với hai nhóm, phân tích phương sai chính là kiểm định $t$ hai mẫu.

::: proposition prop:anova-f-two-groups (F là bình phương của t)
Với $k = 2$, $F = T^2$, trong đó $T$ là thống kê $t$ hai mẫu gộp của @prop:hyt-two-sample. Kiểm định $F$ và kiểm định $t$ hai phía cho cùng một giá trị p.
:::

::: proof
Với $k = 2$, $\overline{y}_{\cdot\cdot} = \frac{n_1\overline{y}_{1\cdot} + n_2\overline{y}_{2\cdot}}{n_1 + n_2}$, nên $\overline{y}_{1\cdot} - \overline{y}_{\cdot\cdot} = \frac{n_2}{N}(\overline{y}_{1\cdot} - \overline{y}_{2\cdot})$ và $\overline{y}_{2\cdot} - \overline{y}_{\cdot\cdot} = -\frac{n_1}{N}(\overline{y}_{1\cdot} - \overline{y}_{2\cdot})$. Khi đó
$$ \operatorname{SSB} = \frac{n_1n_2^2 + n_2n_1^2}{N^2}(\overline{y}_{1\cdot} - \overline{y}_{2\cdot})^2 = \frac{(\overline{y}_{1\cdot} - \overline{y}_{2\cdot})^2}{\frac{1}{n_1} + \frac{1}{n_2}} . $$
$\operatorname{MSB} = \operatorname{SSB}$, và $\operatorname{MSW}$ là phương sai gộp $s_p^2$ với $N - 2$ bậc tự do. Vậy $F = \frac{(\overline{y}_{1\cdot} - \overline{y}_{2\cdot})^2}{s_p^2(1/n_1 + 1/n_2)} = T^2$. Nếu $T \sim t(N - 2)$ thì $T^2 \sim F(1, N - 2)$, và $\mathbb{P}(T^2 \ge t^2) = \mathbb{P}(|T| \ge |t|)$.
:::

::: lean prop:anova-f-two-groups
:::

::: check chk:anova-sums-of-squares
1. Ba nhóm, mỗi nhóm 4 đơn vị, có các trung bình 5, 7 và 9 và các phương sai mẫu 2, 3 và 1. Tìm $\operatorname{SSB}$, $\operatorname{SSW}$ và $F$.
2. Một nghiên cứu có $k = 4$ nhóm và $N = 30$ đơn vị. Tìm số bậc tự do của ba dòng trong bảng ANOVA của nó.
3. Vì sao kiểm định $F$ chỉ bác bỏ với các giá trị lớn của $F$?
:::

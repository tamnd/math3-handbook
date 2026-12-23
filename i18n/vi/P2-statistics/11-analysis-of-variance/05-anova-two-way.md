---
title: "Hai nhân tố"
source: content/P2-statistics/11-analysis-of-variance/05-anova-two-way.md
source_hash: "da02a62b"
translator: agent
reviewed_by: ""
---

Minh thử hai phương án tưới và ba giống lúa trên mười hai thửa. Mỗi cặp trong sáu cặp phương án và giống được bố trí hai thửa. Anh muốn có ba câu trả lời: phương án tưới có ảnh hưởng không, giống lúa có ảnh hưởng không, và giống tốt nhất có phụ thuộc vào phương án tưới không?

## Mô hình

::: definition def:anova-two-way-model (Mô hình hai nhân tố)
Nhân tố $A$ có $a$ mức và nhân tố $B$ có $b$ mức. Ô $(i, j)$ chứa $n$ đơn vị, với các đáp ứng
$$ Y_{ijl} = \mu + \alpha_i + \beta_j + \gamma_{ij} + \varepsilon_{ijl} , \qquad l = 1, \ldots, n , $$
trong đó các $\varepsilon_{ijl}$ độc lập có phân phối $\mathcal{N}(0, \sigma^2)$ và $\sum_i \alpha_i = \sum_j \beta_j = 0$, $\sum_i \gamma_{ij} = 0$ với mỗi $j$, $\sum_j \gamma_{ij} = 0$ với mỗi $i$. Việc phân tích mô hình này là **phân tích phương sai hai nhân tố**. Một thiết kế có cùng số đơn vị trong mọi ô là **thiết kế cân bằng**.
:::

::: lean def:anova-two-way-model
:::

Các $\alpha_i$ và $\beta_j$ là các hiệu ứng chính. Trung bình ô là $\mu_{ij} = \mu + \alpha_i + \beta_j + \gamma_{ij}$.

::: definition def:anova-interaction (Tương tác)
**Hiệu ứng tương tác** của ô $(i, j)$ là $\gamma_{ij} = \mu_{ij} - \overline{\mu}_{i\cdot} - \overline{\mu}_{\cdot j} + \overline{\mu}_{\cdot\cdot}$, trong đó một dấu chấm là trung bình theo chỉ số đó. Hai nhân tố tương tác khi có một $\gamma_{ij} \ne 0$.
:::

::: lean def:anova-interaction
:::

Khi không có tương tác, hiệu ứng của việc đổi giống là như nhau dưới mỗi phương án, và các đường trung bình ô theo $j$ song song với nhau (@fig:anova-interaction).

::: figure fig:anova-interaction {fig=p2-anova-interaction width=1}
Các trung bình ô của một thiết kế hai nhân tố theo mức của $B$, mỗi mức của $A$ một đường. Bên trái: không có tương tác, các đường song song. Bên phải: có tương tác, khoảng cách giữa các đường thay đổi theo $B$.
:::

## Phép phân tích

Viết $\overline{Y}_{ij\cdot}$ cho một trung bình ô, $\overline{Y}_{i\cdot\cdot}$ và $\overline{Y}_{\cdot j\cdot}$ cho các trung bình hàng và cột, và $\overline{Y}$ cho trung bình chung. Định nghĩa
$$ \operatorname{SSA} = bn\sum_i (\overline{Y}_{i\cdot\cdot} - \overline{Y})^2 , \qquad \operatorname{SSB} = an\sum_j (\overline{Y}_{\cdot j\cdot} - \overline{Y})^2 , $$
$$ \operatorname{SSAB} = n\sum_{i,j} (\overline{Y}_{ij\cdot} - \overline{Y}_{i\cdot\cdot} - \overline{Y}_{\cdot j\cdot} + \overline{Y})^2 , \qquad \operatorname{SSE} = \sum_{i,j,l} (Y_{ijl} - \overline{Y}_{ij\cdot})^2 . $$

::: theorem thm:anova-two-way-decomposition (Phép phân tích hai nhân tố)
Trong một thiết kế cân bằng, $\operatorname{SST} = \operatorname{SSA} + \operatorname{SSB} + \operatorname{SSAB} + \operatorname{SSE}$. Nếu mọi $\alpha_i$ bằng 0 thì $\frac{\operatorname{SSA}/(a - 1)}{\operatorname{SSE}/(ab(n - 1))} \sim F(a - 1, ab(n - 1))$. Điều tương tự đúng cho $B$ với $b - 1$ bậc tự do và cho tương tác với $(a - 1)(b - 1)$ bậc tự do.
:::

::: proof
Viết $Y_{ijl} - \overline{Y} = r_i + c_j + g_{ij} + e_{ijl}$ với $r_i = \overline{Y}_{i\cdot\cdot} - \overline{Y}$, $c_j = \overline{Y}_{\cdot j\cdot} - \overline{Y}$, $g_{ij} = \overline{Y}_{ij\cdot} - \overline{Y}_{i\cdot\cdot} - \overline{Y}_{\cdot j\cdot} + \overline{Y}$ và $e_{ijl} = Y_{ijl} - \overline{Y}_{ij\cdot}$. Xem như các vectơ của $\mathbb{R}^{abn}$, bốn phần này trực giao với nhau. Chẳng hạn, $\sum_{i,j,l} r_ic_j = n(\sum_i r_i)(\sum_j c_j) = 0$, vì thiết kế cân bằng và $\sum_i r_i = 0$. Ngoài ra $\sum_{i,j,l} r_ig_{ij} = n\sum_i r_i\sum_j g_{ij} = 0$, vì mỗi hàng của $g$ có tổng bằng 0. Phần $e$ có tổng bằng 0 trong mỗi ô, và ba phần còn lại không đổi trên các ô. Bình phương các độ dài là bốn tổng bình phương, và định lý Pythagore cho tổng.

Bốn phần là các hình chiếu của $\mathbf{Y}$ lên bốn không gian con trực giao. Số chiều của chúng là $a - 1$, $b - 1$, $(a - 1)(b - 1)$ và $ab(n - 1)$, tính từ số giá trị tự do dưới các điều kiện về tổng. Nếu mọi $\alpha_i = 0$, vectơ kỳ vọng có hình chiếu bằng không lên không gian hàng. Khi đó @thm:sdist-projection-chi-squared, áp dụng cho $\frac{\mathbf{Y} - \mathbb{E}\mathbf{Y}}{\sigma}$, cho thấy $\frac{\operatorname{SSA}}{\sigma^2}$ và $\frac{\operatorname{SSE}}{\sigma^2}$ độc lập, có phân phối $\chi^2(a - 1)$ và $\chi^2(ab(n - 1))$. Tỉ số có phân phối của @def:sdist-f. Các trường hợp của $B$ và của tương tác cũng như vậy.
:::

::: lean thm:anova-two-way-decomposition
:::

::: algorithm alg:anova-two-way (Bảng hai nhân tố)
1. Tính các trung bình ô, hàng, cột và trung bình chung.
2. Tính $\operatorname{SSA}$, $\operatorname{SSB}$, $\operatorname{SSAB}$ và $\operatorname{SSE}$ như trên, và $\operatorname{SST}$ để kiểm tra.
3. Chia mỗi tổng cho số bậc tự do của nó để được các bình phương trung bình.
4. Chia các bình phương trung bình của $A$, $B$ và $AB$ cho $\operatorname{MSE}$ và tìm đuôi trên của phân phối $F$.
:::

```go file=examples/P2/anova/anova.go region=twoway
var ssa, ssb, ssab, sse, sst float64
for i := range y {
    ssa += float64(b*n) * (row[i] - grand) * (row[i] - grand)
    for j := range y[i] {
        g := cell[i][j] - row[i] - col[j] + grand
        ssab += float64(n) * g * g
        for _, v := range y[i][j] {
            sse += (v - cell[i][j]) * (v - cell[i][j])
            sst += (v - grand) * (v - grand)
        }
    }
}
for j := range col {
    ssb += float64(a*n) * (col[j] - grand) * (col[j] - grand)
}
```

::: example ex:anova-minh (Tưới và giống lúa)
Năng suất của Minh, tính bằng tấn trên hecta, là $(6, 8)$, $(9, 11)$, $(7, 9)$ dưới phương án 1 và $(10, 12)$, $(14, 12)$, $(15, 17)$ dưới phương án 2, với các giống 1, 2, 3. Các trung bình ô là $7, 10, 8$ và $11, 13, 16$. Các trung bình theo phương án là 8.33 và 13.33, các trung bình theo giống là 9, 11.5 và 12, và $\overline{Y} = 10.83$.

| nguồn | SS | df | MS | F | p |
|---|---|---|---|---|---|
| phương án | 75 | 1 | 75 | 37.5 | 0.0009 |
| giống | 20.67 | 2 | 10.33 | 5.17 | 0.050 |
| tương tác | 14 | 2 | 7 | 3.5 | 0.098 |
| sai số | 12 | 6 | 2 | | |
| toàn phần | 121.67 | 11 | | | |

Phương án 2 tốt hơn 5 tấn. Các ước lượng tương tác là $\pm 0.5$, $\pm 1$ và $\mp 1.5$: giống 3 tệ nhất dưới phương án 1 và tốt nhất dưới phương án 2. Với hai thửa mỗi ô, kiểm định $F$ cho tương tác có lực thấp, và $p = 0.098$ không chứng tỏ các đường song song.
:::

@fig:anova-two-way-table cho thấy một bảng lớn hơn, trong đó tương tác là phần của mỗi trung bình ô mà hàng và cột không giải thích được.

::: figure fig:anova-two-way-table {fig=p2-anova-two-way-table width=0.8}
Một bảng $3 \times 4$ các trung bình ô được tách thành trung bình chung, các hiệu ứng hàng, các hiệu ứng cột và các tương tác. Mỗi trung bình ô là tổng của bốn phần tại vị trí của nó. Các tương tác có tổng bằng 0 dọc theo mọi hàng và mọi cột.
:::

Nếu có tương tác, một hiệu ứng chính là trung bình theo các mức của nhân tố kia và có thể che giấu các hiệu ứng ngược chiều nhau. Khi đó hãy so sánh các trung bình ô, hoặc so sánh các mức của một nhân tố tại mỗi mức của nhân tố kia.

::: example ex:anova-minh-simple (Các phương án theo từng giống)
Với Minh, hãy so sánh hai phương án trong mỗi giống. Hiệu của hai trung bình ô có sai số chuẩn $\sqrt{2\operatorname{MSE}/n} = \sqrt{2 \cdot 2/2} = 1.41$ với 6 bậc tự do, và $t_{6,0.025} = 2.447$. Các hiệu, phương án 2 trừ phương án 1, là 4, 3 và 8 tấn, với $t = 2.83$, $2.12$ và $5.66$. Phương án 2 tốt hơn nhiều với giống 3, còn với giống 2 dữ liệu không cho thấy khác biệt ở mức 5 phần trăm. Hiệu ứng chính 5 tấn là trung bình của 4, 3 và 8 và che giấu độ phân tán của chúng. Ba kiểm định như vậy cùng lúc cần một phép hiệu chỉnh của @sec:anova-contrasts.
:::

::: pitfall pit:anova-unbalanced (Các thiết kế không cân bằng)
Chứng minh cần các ô có cỡ bằng nhau. Với các cỡ khác nhau, các phần $r$ và $c$ không trực giao, và $\operatorname{SSA}$ phụ thuộc vào việc $B$ có được khớp trước hay không. Khi đó phần mềm in ra các tổng bình phương tuần tự hoặc hiệu chỉnh, và chúng không cộng lại bằng $\operatorname{SST}$. Hãy dùng phép so sánh các mô hình lồng nhau của @sec:anova-regression.
:::

## Nhiều nhân tố hơn

Cùng cách làm đó áp dụng được cho ba nhân tố trở lên trong một thiết kế cân bằng. Lấy các nhân tố $A$, $B$ và $C$ với $a$, $b$ và $c$ mức, mỗi ô $n$ đơn vị. Tổng bình phương toàn phần tách thành bảy phần và phần sai số: ba hiệu ứng chính, ba tương tác của hai nhân tố, và một tương tác của cả ba. Số bậc tự do của mỗi phần là tích các $(\text{số mức} - 1)$ của các nhân tố của nó, chẳng hạn $(a - 1)(b - 1)(c - 1)$ với $ABC$. Mỗi phần là bình phương độ dài của một hình chiếu lên không gian con riêng của nó, như trong @thm:anova-two-way-decomposition, và mỗi $F$ chia bình phương trung bình của phần đó cho $\operatorname{MSE}$. Chẳng hạn, ba nhân tố với hai mức và $n = 2$ cho 16 đơn vị: bảy phần, mỗi phần một bậc tự do, và 8 bậc tự do cho sai số. Các tương tác của ba nhân tố trở lên thường khó giải thích, và một tương tác lớn gợi ý nên xem xét các trung bình ô.

::: check chk:anova-two-way
1. Một thiết kế $3 \times 4$ có $n = 2$ đơn vị mỗi ô. Cho biết số bậc tự do của bốn tổng bình phương.
2. Các trung bình ô của một bảng $2 \times 2$ là $\mu_{11} = 5$, $\mu_{12} = 7$, $\mu_{21} = 6$, $\mu_{22} = 8$. Tìm $\gamma_{11}$.
3. Vì sao không thể kiểm định tương tác khi $n = 1$?
:::

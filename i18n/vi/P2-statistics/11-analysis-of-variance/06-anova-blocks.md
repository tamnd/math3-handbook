---
title: "Các khối"
source: content/P2-statistics/11-analysis-of-variance/06-anova-blocks.md
source_hash: "0df0e31c"
translator: agent
reviewed_by: ""
---

Hai mươi thửa của Lan nằm trên năm dải của cánh đồng, và đất thay đổi từ dải này sang dải khác. Nếu bốn loại phân bón rơi không đều vào các dải, đất sẽ cộng thêm vào phương sai trong nhóm và có thể làm chệch phép so sánh. Cô có thể làm tốt hơn: đặt mỗi loại phân một lần trong mỗi dải, và phân chúng cho bốn thửa của một dải một cách ngẫu nhiên.

## Thiết kế

::: definition def:anova-block-design (Thiết kế khối ngẫu nhiên)
Trong một **thiết kế khối ngẫu nhiên**, các đơn vị được chia thành $b$ khối gồm $k$ đơn vị tương tự nhau. Mỗi cách xử lý trong $k$ cách xử lý được áp dụng cho một đơn vị của mỗi khối, theo một thứ tự ngẫu nhiên trong khối. Mô hình là
$$ Y_{ij} = \mu + \tau_i + \beta_j + \varepsilon_{ij} , \qquad \textstyle\sum_i \tau_i = \sum_j \beta_j = 0 , $$
với các $\varepsilon_{ij} \sim \mathcal{N}(0, \sigma^2)$ độc lập, cho cách xử lý $i$ trong khối $j$.
:::

::: lean def:anova-block-design
:::

Đây là mô hình hai nhân tố với $n = 1$ và không có tương tác. Các tổng bình phương của các cách xử lý và các khối là $\operatorname{SS}_{\text{tr}} = b\sum_i (\overline{Y}_{i\cdot} - \overline{Y})^2$ và $\operatorname{SS}_{\text{bl}} = k\sum_j (\overline{Y}_{\cdot j} - \overline{Y})^2$. Sai số là phần trước đây là tương tác:
$$ \operatorname{SSE} = \sum_{i,j} (Y_{ij} - \overline{Y}_{i\cdot} - \overline{Y}_{\cdot j} + \overline{Y})^2 , $$
với $(k - 1)(b - 1)$ bậc tự do. Chứng minh của @thm:anova-two-way-decomposition, với $n = 1$, cho $\operatorname{SST} = \operatorname{SS}_{\text{tr}} + \operatorname{SS}_{\text{bl}} + \operatorname{SSE}$. Trong mô hình này, vectơ kỳ vọng không có phần nào trong không gian tương tác, nên $\frac{\operatorname{SSE}}{\sigma^2} \sim \chi^2((k - 1)(b - 1))$. Nếu mọi $\tau_i = 0$ thì $F = \frac{\operatorname{SS}_{\text{tr}}/(k - 1)}{\operatorname{SSE}/((k - 1)(b - 1))} \sim F(k - 1, (k - 1)(b - 1))$.

```go file=examples/P2/anova/anova.go region=blocks
var sstr, ssbl, sse, sst float64
for i := range y {
    sstr += float64(b) * (tr[i] - grand) * (tr[i] - grand)
    for j, v := range y[i] {
        e := v - tr[i] - bl[j] + grand
        sse += e * e
        sst += (v - grand) * (v - grand)
    }
}
for j := range bl {
    ssbl += float64(k) * (bl[j] - grand) * (bl[j] - grand)
}
```

Các hiệu ứng khối rời khỏi sai số. Một phân tích một nhân tố trên cùng dữ liệu đặt $\operatorname{SS}_{\text{bl}} + \operatorname{SSE}$ vào tổng bình phương trong nhóm. Nếu các khối khác nhau, $\operatorname{MSE}$ nhỏ hơn thế nhiều, và kiểm định có lực lớn hơn. Cái giá là $b - 1$ bậc tự do của sai số.

::: example ex:anova-lan-strips (Cánh đồng chia dải của Lan)
Mùa sau Lan dùng thiết kế khối, với năm dải là các khối. Để so sánh hai cách phân tích, giả sử cô thu được cùng hai mươi sản lượng. Theo từng dải, phân A cho 21, 20, 23, 19, 22, B cho 26, 23, 27, 24, 25, C cho 24, 21, 23, 20, 22 và D cho 29, 27, 26, 24, 24. Các trung bình dải là 25, 22.75, 24.75, 21.75 và 23.25.

| nguồn | SS | df | MS | F | p |
|---|---|---|---|---|---|
| phân bón | 85 | 3 | 28.33 | 18.89 | 0.0001 |
| dải | 30 | 4 | 7.5 | 5.00 | 0.013 |
| sai số | 18 | 12 | 1.5 | | |
| toàn phần | 133 | 19 | | | |

Tổng bình phương của phân bón vẫn là 85 như trong @ex:anova-lan-table, vì nó chỉ phụ thuộc vào các trung bình nhóm. Tổng bình phương trong nhóm 48 của phân tích một nhân tố tách thành 30 cho các dải và 18 cho sai số. Bình phương trung bình sai số giảm từ 3 xuống 1.5, và $F$ tăng gấp đôi, từ 9.44 lên 18.89. Điểm 5 phần trăm tăng từ $F_{3,16,0.05} = 3.24$ lên $F_{3,12,0.05} = 3.49$, một cái giá nhỏ.
:::

## Các cặp là các khối cỡ hai

::: proposition prop:anova-paired-as-block (Kiểm định t ghép cặp là một phân tích khối)
Với $k = 2$ cách xử lý trong $b$ khối, đặt $d_j = Y_{1j} - Y_{2j}$, với trung bình $\overline{d}$ và phương sai $s_d^2$. Khi đó thống kê $F$ của phân tích khối là bình phương của thống kê $t$ ghép cặp của @prop:cint-paired:
$$ F = \Big(\frac{\overline{d}}{s_d/\sqrt b}\Big)^2 . $$
:::

::: proof
Với $k = 2$, $\overline{Y}_{1\cdot} - \overline{Y} = \frac{\overline{d}}{2}$ và $\overline{Y}_{2\cdot} - \overline{Y} = -\frac{\overline{d}}{2}$, nên $\operatorname{SS}_{\text{tr}} = 2b\frac{\overline{d}^2}{4} = \frac{b\overline{d}^2}{2}$. Phần dư của đơn vị $(1, j)$ là
$$ Y_{1j} - \tfrac12(Y_{1j} + Y_{2j}) - \overline{Y}_{1\cdot} + \overline{Y} = \tfrac12 d_j - \tfrac12\overline{d} , $$
và phần dư của $(2, j)$ là số đối của nó. Vậy $\operatorname{SSE} = \frac12\sum_j (d_j - \overline{d})^2 = \frac{(b - 1)s_d^2}{2}$ với $b - 1$ bậc tự do. Khi đó $F = \frac{b\overline{d}^2/2}{s_d^2/2} = \frac{b\overline{d}^2}{s_d^2}$.
:::

::: lean prop:anova-paired-as-block
:::

::: example ex:anova-sleep-blocks (Dữ liệu giấc ngủ của Student)
Mỗi bệnh nhân trong mười bệnh nhân của @ex:desc-sleep-pairs đã dùng hai loại thuốc. Mỗi bệnh nhân là một khối cỡ hai.

| nguồn | SS | df | MS | F | p |
|---|---|---|---|---|---|
| thuốc | 12.48 | 1 | 12.48 | 16.50 | 0.003 |
| bệnh nhân | 58.08 | 9 | 6.45 | 8.53 | |
| sai số | 6.81 | 9 | 0.76 | | |
| toàn phần | 77.37 | 19 | | | |

$F = 16.50 = 4.062^2$, bình phương của thống kê $t$ ghép cặp. Một phân tích một nhân tố bỏ qua các bệnh nhân có tổng bình phương trong nhóm $58.08 + 6.81 = 64.89$ với 18 bậc tự do, và cho $F = 3.46$ với $p = 0.079$. Các bệnh nhân khác nhau nhiều hơn hẳn so với các loại thuốc, và các khối loại bỏ sự biến thiên đó (@fig:anova-blocks).
:::

::: figure fig:anova-blocks {fig=p2-anova-blocks width=0.9}
Dữ liệu giấc ngủ của Student. Bên trái: số giờ ngủ thêm dưới hai loại thuốc, xem như hai nhóm; hai nhóm chồng lấn nhau. Bên phải: hai giá trị của mỗi bệnh nhân được nối bằng một đoạn thẳng; chín trong mười đoạn đi lên và một đoạn nằm ngang.
:::

## Ba nguyên tắc của Fisher

Fisher thiết kế các thí nghiệm đồng ruộng ở Rothamsted dựa trên ba nguyên tắc [@fisher1935; @krishnan1997]. Lặp lại đặt mỗi cách xử lý lên nhiều đơn vị, để có thể ước lượng $\sigma^2$. Ngẫu nhiên hóa phân các cách xử lý cho các đơn vị một cách ngẫu nhiên, để không có nguyên nhân ẩn nào đi theo một cách xử lý và mô hình sai số độc lập là một mô tả công bằng. Kiểm soát cục bộ, hay chia khối, gom các đơn vị tương tự nhau lại, để các khác biệt giữa chúng rời khỏi sai số. Một thiết kế khối ngẫu nhiên dùng cả ba nguyên tắc.

## Hai nguồn biến thiên

Một cánh đồng có thể thay đổi theo hai hướng, từ bắc xuống nam và từ đông sang tây. Một hình vuông Latin kiểm soát cả hai. Với $k$ cách xử lý, cánh đồng được cắt thành $k$ hàng và $k$ cột, và mỗi cách xử lý xuất hiện một lần trong mỗi hàng và một lần trong mỗi cột. Với bốn loại phân bón của Lan, một hình vuông là

| | cột 1 | cột 2 | cột 3 | cột 4 |
|---|---|---|---|---|
| hàng 1 | A | B | C | D |
| hàng 2 | B | C | D | A |
| hàng 3 | C | D | A | B |
| hàng 4 | D | A | B | C |

và phép ngẫu nhiên hóa chọn ngẫu nhiên một hình vuông trong tất cả các hình vuông Latin cấp 4, rồi gán các chữ cái cho các loại phân bón một cách ngẫu nhiên. Mô hình thêm một hiệu ứng hàng và một hiệu ứng cột vào hiệu ứng xử lý, không có tương tác. Bảng có các dòng cách xử lý, hàng, cột và sai số, với $k - 1$, $k - 1$, $k - 1$ và $(k - 1)(k - 2)$ bậc tự do. Với $k = 4$, 15 bậc tự do của toàn phần tách thành $3 + 3 + 3 + 6$. Mỗi tổng trong ba tổng bình phương được tính từ các trung bình riêng của nó, như trong @alg:anova-two-way, vì thiết kế cân bằng với mỗi cặp nhân tố.

::: check chk:anova-blocks
1. Một thiết kế có $k = 3$ cách xử lý trong $b = 6$ khối. Cho biết số bậc tự do của các cách xử lý, các khối và sai số.
2. Với dữ liệu giấc ngủ, tính $\frac{b\overline{d}^2}{s_d^2}$ với $b = 10$, $\overline{d} = 1.58$ và $s_d^2 = 1.513$.
3. Khi nào một thiết kế khối có thể mất lực so với một thiết kế một nhân tố cùng cỡ?
:::

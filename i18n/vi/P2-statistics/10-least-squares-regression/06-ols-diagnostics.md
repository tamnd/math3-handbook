---
title: Chẩn đoán
source: content/P2-statistics/10-least-squares-regression/06-ols-diagnostics.md
source_hash: "2a17feeb"
translator: agent
reviewed_by: ""
---

Các công thức của hai mục trước đúng khi mô hình đúng. Dữ liệu có thể cho biết khi nào mô hình sai, nhưng chỉ khi ta nhìn vào chúng. Mục này bắt đầu với bốn tập dữ liệu cho cùng các con số nhưng cho những hình ảnh khác nhau, rồi xây dựng các công cụ tìm ra những điểm mà một phép khớp phụ thuộc vào.

## Bốn tập dữ liệu với một đường thẳng

Anscombe dựng bốn tập dữ liệu, mỗi tập gồm mười một điểm [@anscombe1973]. Trong cả bốn tập, trung bình của $x$ là 9, trung bình của $y$ là $7.50$, hệ số tương quan là $0.816$, đường bình phương tối thiểu là $y = 3.00 + 0.500x$, và $R^2 = 0.67$, làm tròn đến hai chữ số thập phân. @fig:ols-anscombe cho thấy bốn tập này không có gì chung ngoài những con số đó.

::: figure fig:ols-anscombe {fig=p2-ols-anscombe width=1}
Bốn tập dữ liệu của Anscombe cùng đường bình phương tối thiểu chung $y = 3.00 + 0.500x$ của chúng. (a) Một đám mây quanh một đường thẳng. (b) Một đường cong trơn. (c) Một đường thẳng với một điểm nằm xa nó, được khoanh tròn. (d) Mười điểm tại cùng một giá trị của $x$ và một điểm ở xa về bên phải, được khoanh tròn.
:::

Tập 1 phù hợp với mô hình. Tập 2 cần một số hạng bình phương, như @ex:ols-anscombe-two đã chỉ ra. Trong tập 3, mười điểm nằm đúng trên một đường thẳng có hệ số góc nhỏ hơn, và một điểm kéo phép khớp lên. Trong tập 4, hệ số góc do một điểm quyết định: bỏ điểm đó đi, mười giá trị của $x$ bằng nhau, và không thể ước lượng hệ số góc nào. Hãy vẽ dữ liệu, và vẽ các phần dư theo các giá trị khớp, trước khi tính bất kỳ khoảng nào.

## Giá trị mũ

Giá trị khớp $\hat Y_i = \sum_j h_{ij}Y_j$ là một tổng có trọng số của các đáp ứng. Trọng số của $Y_i$ trong tổng đó đo mức điểm $i$ kéo phép khớp về phía nó.

::: definition def:ols-hat-value (Giá trị mũ)
**Giá trị mũ** của quan sát $i$ là phần tử đường chéo $h_{ii}$ của ma trận mũ $H$.
:::

::: lean def:ols-hat-value
:::

Nhiều sách và chương trình gọi $h_{ii}$ là đòn bẩy của điểm. Vì $h_{ii} = \frac{\partial \hat Y_i}{\partial Y_i}$, một thay đổi bằng 1 của $Y_i$ làm giá trị khớp dịch đi $h_{ii}$. Giá trị mũ chỉ phụ thuộc vào $X$, không phụ thuộc vào các đáp ứng.

::: proposition prop:ols-hat-value-bounds (Các cận của giá trị mũ)
Cho $X$ là một ma trận $n \times p$ có hạng $p$ với một cột hệ số chặn. Khi đó
$$ \frac1n \le h_{ii} \le 1 \quad \text{với mỗi } i , \qquad \sum_{i=1}^n h_{ii} = p . $$
:::

::: proof
Tổng là $\operatorname{tr} H = p$, theo @prop:ols-hat-properties. Vì $H$ đối xứng và lũy đẳng, $h_{ii} = (H^2)_{ii} = \sum_j h_{ij}^2 \ge h_{ii}^2$, nên $0 \le h_{ii} \le 1$. Cùng lập luận áp dụng cho ma trận đối xứng lũy đẳng $H - \frac1n\mathbf{1}\mathbf{1}^{\mathsf T}$ cho $h_{ii} \ge \frac1n$ (@exr:ols-line-hat-values).
:::

::: lean prop:ols-hat-value-bounds
:::

Trung bình của các giá trị mũ là $\frac pn$. Một quy tắc kinh nghiệm phổ biến đánh dấu một điểm có $h_{ii} > \frac{2p}{n}$. Với một đường thẳng, $h_{ii} = \frac1n + \frac{(x_i - \bar x)^2}{S_{xx}}$ theo @prop:ols-simple-formulas, nên một giá trị mũ lớn có nghĩa là một $x_i$ nằm xa các giá trị khác. Trong tập 4 của Anscombe, mười giá trị mũ bằng $0.1$ và điểm tại $x = 19$ có $h_{ii} = 1$: đường thẳng đi qua điểm đó, bất kể giá trị $y$ của nó.

Một giá trị mũ lớn là một lời cảnh báo, không phải một lỗi. @fig:ols-hat-value thêm vào tập thứ nhất của Anscombe một điểm có $h = 0.68$, ở hai độ cao. Nằm trên đường thẳng, điểm đó xác nhận phép khớp và làm hệ số góc chính xác hơn. Nằm ngoài đường thẳng, điểm đó xoay phép khớp về phía nó.

::: figure fig:ols-hat-value {fig=p2-ols-hat-value width=0.8}
Tập dữ liệu thứ nhất của Anscombe với một điểm thứ mười hai tại $x = 24$, có giá trị mũ $0.68$. Đường nét đứt là phép khớp không có điểm đó, đường nét liền là phép khớp có điểm đó. (a) Điểm nằm trên đường nét đứt, và hai phép khớp trùng nhau. (b) Điểm nằm dưới đường nét đứt, và phép khớp xoay thành $y = 6.26 + 0.109x$.
:::

## Phần dư chuẩn hóa

Theo @thm:ols-moments, $\operatorname{Var} e_i = \sigma^2(1 - h_{ii})$. Phần dư của các điểm có giá trị mũ lớn thì nhỏ, vì phép khớp đi theo những điểm đó. Để so sánh các phần dư trên cùng một thang đo, chia mỗi phần dư cho độ lệch chuẩn ước lượng của nó. **Phần dư chuẩn hóa** của quan sát $i$ là
$$ r_i = \frac{e_i}{s\sqrt{1 - h_{ii}}} . $$
Dưới mô hình, phần lớn các $r_i$ nằm giữa $-2$ và $2$. Trong tập 3 của Anscombe, điểm $(13, 12.74)$ có $h_{ii} = 0.236$ và $r_i = 3.00$.

## Khoảng cách Cook

Một điểm là quan trọng khi phép khớp thay đổi nhiều nếu bỏ nó đi. Gọi $\hat{\boldsymbol{\beta}}_{(i)}$ là ước lượng bình phương tối thiểu từ dữ liệu không có quan sát $i$.

::: definition def:ols-cooks-distance (Khoảng cách Cook)
**Khoảng cách Cook** của quan sát $i$ là
$$ D_i = \frac{\lVert X\hat{\boldsymbol{\beta}} - X\hat{\boldsymbol{\beta}}_{(i)} \rVert^2}{p s^2} . $$
:::

::: lean def:ols-cooks-distance
:::

Nó đo xem toàn bộ các giá trị khớp dịch đi bao xa khi xóa điểm đó, theo đơn vị $s^2$. R. Dennis Cook đề xuất nó năm 1977 như một thước đo phần đóng góp của mỗi điểm vào ước lượng [@cook1977]. Định nghĩa cần $n$ lần khớp. Bổ đề sau quy chúng về một lần.

::: lemma lem:ols-delete-one (Xóa một quan sát)
Giả sử $X$ khi bỏ hàng $i$ vẫn có hạng $p$. Khi đó $h_{ii} < 1$,
$$ \hat{\boldsymbol{\beta}} - \hat{\boldsymbol{\beta}}_{(i)} = \frac{(X^{\mathsf T}X)^{-1}\mathbf{x}_i e_i}{1 - h_{ii}} , \qquad Y_i - \mathbf{x}_i^{\mathsf T}\hat{\boldsymbol{\beta}}_{(i)} = \frac{e_i}{1 - h_{ii}} . $$
:::

::: proof
Đặt $\hat y_{(i)} = \mathbf{x}_i^{\mathsf T}\hat{\boldsymbol{\beta}}_{(i)}$, và gọi $\mathbf{y}^*$ là vectơ dữ liệu trong đó $Y_i$ được thay bằng $\hat y_{(i)}$. Tổng bình phương của $\mathbf{y}^*$ là $\sum_{j \ne i}(Y_j - \mathbf{x}_j^{\mathsf T}\mathbf{b})^2 + (\hat y_{(i)} - \mathbf{x}_i^{\mathsf T}\mathbf{b})^2$. Tại $\mathbf{b} = \hat{\boldsymbol{\beta}}_{(i)}$, tổng thứ nhất đạt cực tiểu và số hạng cuối bằng 0. Vậy $\hat{\boldsymbol{\beta}}_{(i)}$ là ước lượng bình phương tối thiểu cho $\mathbf{y}^*$, và
$$ \hat{\boldsymbol{\beta}} - \hat{\boldsymbol{\beta}}_{(i)} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}(\mathbf{Y} - \mathbf{y}^*) = (X^{\mathsf T}X)^{-1}\mathbf{x}_i(Y_i - \hat y_{(i)}) . $$
Nhân với $\mathbf{x}_i^{\mathsf T}$ ta được $\hat Y_i - \hat y_{(i)} = h_{ii}(Y_i - \hat y_{(i)})$. Khi đó $Y_i - \hat y_{(i)} = e_i + (\hat Y_i - \hat y_{(i)}) = e_i + h_{ii}(Y_i - \hat y_{(i)})$, nên $(1 - h_{ii})(Y_i - \hat y_{(i)}) = e_i$. Nếu $h_{ii} = 1$ thì $h_{ij} = 0$ với $j \ne i$ theo chứng minh của @prop:ols-hat-value-bounds, và $H\mathbf{u} = \mathbf{u}$ với vectơ đơn vị $\mathbf{u}$ của hàng $i$. Vậy $\mathbf{u} \in C(X)$, và các cột của $X$ khi bỏ hàng $i$ phụ thuộc tuyến tính, trái với giả thiết. Do đó $h_{ii} < 1$, và ta có thể chia.
:::

::: lean lem:ols-delete-one
:::

Thay công thức thứ nhất vào định nghĩa. Vì $\mathbf{x}_i^{\mathsf T}(X^{\mathsf T}X)^{-1}X^{\mathsf T}X(X^{\mathsf T}X)^{-1}\mathbf{x}_i = h_{ii}$,
$$ D_i = \frac{e_i^2 h_{ii}}{p s^2 (1 - h_{ii})^2} = \frac{r_i^2}{p} \cdot \frac{h_{ii}}{1 - h_{ii}} . $$ {#eq:ols-cook-formula}
Một điểm có khoảng cách lớn khi phần dư chuẩn hóa hoặc giá trị mũ của nó lớn. Một quy tắc kinh nghiệm phổ biến coi $D_i > 1$ là lớn.

::: example ex:ols-spring-diagnostics (Chẩn đoán cho lò xo)
Với lò xo, $s = 0.796$ và các giá trị mũ là $0.6, 0.3, 0.2, 0.3, 0.6$. Các phần dư chuẩn hóa là $-0.40, -0.15, 1.41, -1.35, 0.40$, và @eq:ols-cook-formula cho các khoảng cách Cook $0.12, 0.005, 0.25, 0.39, 0.12$. Điểm thứ ba có phần dư lớn nhất, nhưng điểm thứ tư có khoảng cách lớn hơn, vì giá trị mũ của nó lớn hơn. Không điểm nào nổi bật.
:::

@fig:ols-cooks so sánh tập 1 và tập 3 của Anscombe. Trong tập 1, khoảng cách lớn nhất là $0.49$. Trong tập 3, điểm $(13, 12.74)$ có $D = 1.39$, và mọi điểm khác đều dưới $0.31$. Trong tập 4, điểm tại $x = 19$ có $h_{ii} = 1$, và khoảng cách của nó không xác định: đường thẳng khi bỏ điểm đó không tồn tại.

::: figure fig:ols-cooks {fig=p2-ols-cooks width=0.8}
Các khoảng cách Cook của tập 1 và tập 3 của Anscombe, theo số thứ tự của điểm trong dữ liệu. (a) Không điểm nào nổi bật. (b) Điểm 3, tại $(13, 12.74)$, có $D = 1.39$.
:::

## Phân tích R bình phương

Đặt $\operatorname{TSS} = \sum_i (Y_i - \bar Y)^2$, tổng bình phương toàn phần, và $\operatorname{ESS} = \sum_i (\hat Y_i - \bar Y)^2$, tổng bình phương được giải thích bởi phép khớp.

::: proposition prop:ols-r2-decomposition (Phân tích các tổng bình phương)
Nếu $X$ có một cột hệ số chặn thì $\operatorname{TSS} = \operatorname{ESS} + \operatorname{RSS}$. Vậy
$$ R^2 = \frac{\operatorname{ESS}}{\operatorname{TSS}} = 1 - \frac{\operatorname{RSS}}{\operatorname{TSS}} $$
nằm trong $[0, 1]$. Với một đường thẳng, $R^2 = r^2$, bình phương hệ số tương quan của $x$ và $y$.
:::

::: proof
Viết $\mathbf{Y} - \bar Y\mathbf{1} = (\hat{\mathbf{Y}} - \bar Y\mathbf{1}) + \mathbf{e}$. Vectơ thứ nhất nằm trong $C(X)$, vì $\mathbf{1}$ nằm trong đó, và $\mathbf{e}$ trực giao với $C(X)$ theo @prop:ols-hat-properties. Định lý Pythagore cho đẳng thức. Với một đường thẳng, $\hat Y_i - \bar Y = \hat\beta_1(x_i - \bar x)$, nên $\operatorname{ESS} = \hat\beta_1^2 S_{xx} = \frac{S_{xy}^2}{S_{xx}}$, và $\frac{\operatorname{ESS}}{\operatorname{TSS}} = \frac{S_{xy}^2}{S_{xx}S_{yy}} = r^2$.
:::

::: lean prop:ols-r2-decomposition
:::

Với lò xo, $\operatorname{TSS} = 10$ và $\operatorname{RSS} = 1.9$, nên $R^2 = 0.81 = 0.9^2$: phép khớp giải thích 81% sự biến thiên của các độ giãn.

::: pitfall pit:ols-r-squared (Một R bình phương cao không chứng minh được gì về mô hình)
Cả bốn tập của Anscombe đều có $R^2 = 0.67$, và chỉ một tập phù hợp với mô hình. Một đường cong được khớp bằng một đường thẳng có thể có $R^2 = 0.99$ và các phần dư tạo thành một hình vòm rõ rệt. Hơn nữa, $R^2$ không bao giờ giảm khi thêm một cột (@exr:ols-add-column), nên theo thước đo này, một mô hình lớn hơn luôn trông tốt hơn. @sec:ols-model-choice đưa ra những cách tốt hơn để so sánh các mô hình.
:::

::: check chk:ols-diagnostics
1. Một thiết kế với $n = 30$ hàng và $p = 3$ cột có một giá trị mũ $0.45$. Theo quy tắc kinh nghiệm, giá trị đó có lớn không?
2. Một điểm có $r_i = 2$ và $h_{ii} = 0.5$ trong một mô hình với $p = 2$. Tìm $D_i$.
3. Vì sao $R^2$ như nhau với hồi quy của $y$ theo $x$ và với hồi quy của $x$ theo $y$?
:::

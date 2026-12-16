---
title: "Hai loại sai lầm"
source: content/S22-statistics/10-significance-tests/05-tst-errors.md
source_hash: "4bbfd1cc"
translator: agent
reviewed_by: ""
---

Một phép kiểm định kết thúc bằng một quyết định: bác bỏ $H_0$, hoặc không bác bỏ nó. Quyết định có thể sai theo hai cách. Jerzy Neyman và Egon Pearson đặt tên cho hai sai lầm này vào năm 1933.

## Loại I và loại II

::: definition def:tst-errors (Hai loại sai lầm)
**Sai lầm loại I** là bác bỏ $H_0$ khi $H_0$ đúng. **Sai lầm loại II** là giữ $H_0$ khi $H_0$ sai.
:::

Bốn trường hợp vừa vặn trong một bảng.

| | $H_0$ đúng | $H_0$ sai |
|---|---|---|
| ta bác bỏ $H_0$ | sai lầm loại I | đúng |
| ta giữ $H_0$ | đúng | sai lầm loại II |

Ở một phiên tòa, $H_0$ là “người bị xét xử vô tội”. Một sai lầm loại I đưa một người vô tội vào tù. Một sai lầm loại II để một người có tội được tự do. Tòa đòi hỏi chứng cứ vượt qua mọi nghi ngờ hợp lý vì tòa sợ sai lầm loại I hơn.

::: proposition prop:tst-type-one (Xác suất của sai lầm loại I)
Giả sử $H_0$ đúng, phép kiểm định bác bỏ $H_0$ khi giá trị p nhỏ hơn $\alpha$, và giá trị p đến từ đường cong chuẩn, như trong @prop:tst-two-sided. Khi đó xác suất của sai lầm loại I gần với $\alpha$ khi $n$ lớn.
:::

::: proof
Lấy kiểm định một phía với $H_a\colon p > p_0$; các trường hợp khác tương tự. Gọi $c$ là số có $\Phi(c) = 1 - \alpha$. Giá trị p $1 - \Phi(z)$ nhỏ hơn $\alpha$ khi và chỉ khi $\Phi(z) > \Phi(c)$, tức là khi $z > c$, vì $\Phi$ là hàm tăng. Theo @thm:tst-z-normal, xác suất để $z > c$ dưới $H_0$ gần với $1 - \Phi(c) = \alpha$.
:::

Vậy mức $\alpha$ là xác suất của sai lầm loại I, được cố định từ trước. Với $\alpha = 0.05$ và kiểm định một phía, $c = 1.645$; với kiểm định hai phía, ngưỡng cắt là $|z| > 1.96$.

## Lực của một phép kiểm định

Xác suất của sai lầm loại II không được cố định bởi $\alpha$. Nó phụ thuộc vào việc $H_0$ sai đến mức nào: một đồng xu với $p = 0.9$ thì dễ bắt, một đồng xu với $p = 0.51$ thì khó.

::: definition def:tst-power (Lực của kiểm định)
**Lực của kiểm định** tại một giá trị của tham số là xác suất để phép kiểm định bác bỏ $H_0$ khi tham số có giá trị đó. Tại một giá trị mà $H_0$ sai, lực bằng 1 trừ xác suất của sai lầm loại II.
:::

::: example ex:tst-power-coin (Lực với một đồng xu)
Hãy kiểm định $H_0\colon p = 0.5$ với $H_a\colon p > 0.5$ bằng 100 lần tung, ở $\alpha = 0.05$. Phép kiểm định bác bỏ khi $z > 1.645$, tức là khi
$$ \hat{p} > 0.5 + 1.645 \cdot 0.05 \approx 0.582 . $$
Giả sử đồng xu có $p = 0.6$. Khi đó $\hat{p}$ có tâm 0.6 và sai số chuẩn $\sqrt{0.6 \cdot 0.4/100} \approx 0.049$. Xác suất để $\hat{p} > 0.582$ xấp xỉ
$$ 1 - \Phi\left(\frac{0.582 - 0.6}{0.049}\right) = 1 - \Phi(-0.36) \approx 0.64 . $$
Vậy lực tại $p = 0.6$ xấp xỉ 0.64. Xác suất của sai lầm loại II xấp xỉ 0.36: trong hơn một lần thử trên ba, phép kiểm định bỏ sót một đồng xu ra mặt ngửa 60% số lần.
:::

@fig:tst-power cho thấy hai xác suất dưới dạng các diện tích. Ngưỡng cắt 0.582 được cố định bởi $H_0$ và $\alpha$. Lực là diện tích vượt quá ngưỡng cắt dưới đường cong ứng với $p = 0.6$.

::: figure fig:tst-power {fig=s22-tst-power width=1}
Các phân phối mẫu của $\hat{p}$ với 100 lần tung: ứng với $p = 0.5$ (màu đen) và ứng với $p = 0.6$ (có màu). Phép kiểm định bác bỏ ở bên phải 0.582. Dưới $p = 0.5$, diện tích màu xám vượt quá ngưỡng cắt là 0.05, xác suất của sai lầm loại I. Dưới $p = 0.6$, diện tích tô màu vượt quá ngưỡng cắt là 0.64, tức là lực.
:::

## Nhiều dữ liệu hơn, lực lớn hơn

Khi $n$ tăng, cả hai đường cong trong @fig:tst-power đều hẹp lại, theo @thm:sdi-proportion. Ngưỡng cắt dịch lại gần 0.5, và đường cong ứng với 0.6 dịch ra xa ngưỡng cắt. Vậy lực tăng lên. Với $n = 400$, ngưỡng cắt là $0.5 + 1.645 \cdot 0.025 \approx 0.541$, sai số chuẩn tại $p = 0.6$ là $\sqrt{0.24/400} \approx 0.0245$, và lực là
$$ 1 - \Phi\left(\frac{0.541 - 0.6}{0.0245}\right) \approx 1 - \Phi(-2.40) \approx 0.99 . $$
@fig:tst-power-n cho thấy lực như một hàm của $n$.

::: figure fig:tst-power-n {fig=s22-tst-power-n width=1}
Lực của kiểm định một phía cho $p = 0.5$ ở mức 0.05, khi xác suất ra mặt ngửa thật là 0.6, với $n$ từ 10 đến 400 lần tung. Lực là 0.64 với 100 lần tung, 0.89 với 200 lần và 0.99 với 400 lần.
:::

Trước một nghiên cứu, một người lập kế hoạch cẩn thận chọn hiệu ứng nhỏ nhất còn đáng quan tâm và tìm $n$ cho một lực cao với hiệu ứng đó, thường là 0.8 hay 0.9. Một nghiên cứu có lực thấp thường không tìm ra một hiệu ứng có thật. Khi đó câu “không có ý nghĩa” của nó nói lên rất ít.

::: pitfall
Đừng hạ $\alpha$ mà không suy nghĩ. Một $\alpha$ nhỏ hơn đẩy ngưỡng cắt ra xa hơn, nên nó hạ xác suất của sai lầm loại I nhưng làm tăng xác suất của sai lầm loại II. Với $n$ cố định, hai loại sai lầm đánh đổi lẫn nhau. Chỉ có thêm dữ liệu mới hạ được cả hai.
:::

::: check chk:tst-errors
1. Một loại thuốc mới được kiểm định với $H_0$: “thuốc không có tác dụng”. Hãy mô tả bằng lời một sai lầm loại I và một sai lầm loại II.
2. Trong @ex:tst-power-coin, hãy tìm lực tại $p = 0.65$.
3. Thay đổi nào làm tăng lực: một $n$ lớn hơn, một $\alpha$ nhỏ hơn, hay một $p$ thật gần 0.5 hơn?
:::

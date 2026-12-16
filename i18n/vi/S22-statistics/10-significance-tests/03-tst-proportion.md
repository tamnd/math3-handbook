---
title: "Kiểm định cho một tỉ lệ"
source: content/S22-statistics/10-significance-tests/03-tst-proportion.md
source_hash: "4af61608"
translator: agent
reviewed_by: ""
---

Trong phép thử trà, ta tìm giá trị p bằng phép đếm. Với 100 lần tung một đồng xu, việc đếm vẫn làm được nhưng dài. Chương 8 cho một cách ngắn hơn: tỉ lệ mẫu gần với phân phối chuẩn, nên một giá trị p là một diện tích dưới đường cong chuẩn.

## Trước hết là một mô phỏng

Đồng xu của @ex:tst-coin-claim ra mặt ngửa 61 lần trong 100 lần tung. Kết quả đó có vượt quá mức ngẫu nhiên không? Giá trị p là xác suất được 61 lần ngửa trở lên trong 100 lần tung một đồng xu cân đối. Ta có thể ước lượng nó bằng một máy tính tung một đồng xu cân đối 100 lần, đếm số lần ngửa, và lặp lại việc này 1000 lần. @fig:tst-coins cho thấy kết quả của một mô phỏng như vậy.

::: figure fig:tst-coins {fig=s22-tst-coins width=1}
1000 lượt mô phỏng, mỗi lượt 100 lần tung một đồng xu cân đối. Mỗi cột cho thấy phần các lượt có số lần ngửa đó. Các cột từ 61 lần ngửa trở lên được tô màu; chúng chứa 18 trong 1000 lượt.
:::

Trong 18 của 1000 lượt, đồng xu cân đối cho 61 lần ngửa trở lên. Vậy giá trị p xấp xỉ $\frac{18}{1000} = 0.018$. Tổng nhị thức chính xác $\sum_{k = 61}^{100} \binom{100}{k} 2^{-100}$ là 0.0176. Một đồng xu cân đối cho 61 lần ngửa trở lên trong ít hơn 2 lượt trên 100.

## Thống kê z

::: definition def:tst-z-proportion (Thống kê z cho một tỉ lệ)
Để kiểm định $H_0\colon p = p_0$ với một mẫu ngẫu nhiên cỡ $n$, hãy dùng
$$ z = \frac{\hat{p} - p_0}{\sqrt{p_0(1 - p_0)/n}} . $$
:::

Mẫu số là sai số chuẩn của $\hat{p}$ khi $H_0$ đúng, theo @thm:sdi-proportion. Lưu ý rằng nó dùng $p_0$, không phải $\hat{p}$: phép kiểm định hỏi điều gì xảy ra nếu $H_0$ đúng, nên nó dùng giá trị mà $H_0$ nêu ra. Thống kê $z$ cho biết $\hat{p}$ cách $p_0$ bao nhiêu sai số chuẩn.

::: theorem thm:tst-z-normal (Thống kê z dưới giả thuyết không)
Giả sử $H_0\colon p = p_0$ đúng và $n$ lớn. Khi đó xác suất để $z \ge c$ gần với $1 - \Phi(c)$, và xác suất để $z \le -c$ gần với $\Phi(-c)$, với mọi số $c$.
:::

::: proof
Khi $H_0$ đúng, $\hat{p}$ là trung bình của $n$ lần rút các số không và một với trung bình $p_0$ và độ lệch chuẩn $\sqrt{p_0(1 - p_0)}$. Theo [[central-limit-theorem-school|định lý giới hạn trung tâm]] (@rem:sdi-clt), xác suất $P(z \le c)$ gần với $\Phi(c)$ với mọi $c$. Vậy $P(z \ge c) = 1 - P(z < c)$ gần với $1 - \Phi(c)$; xác suất của riêng giá trị $z = c$ tiến về 0 khi $n$ tăng. Phát biểu thứ hai là phần thứ nhất với $-c$ thay cho $c$.
:::

## Một phía hay hai phía

Phép kiểm định đồng xu có $H_a\colon p > 0.5$, nên chỉ các giá trị lớn của $\hat{p}$ mới được tính là chống lại $H_0$. Các câu hỏi khác tìm một sự khác biệt theo hướng nào cũng được.

::: definition def:tst-sides (Kiểm định một phía và kiểm định hai phía)
Một **kiểm định một phía** có giả thuyết đối dạng $H_a\colon p > p_0$ hoặc $H_a\colon p < p_0$. Giá trị p của nó là diện tích vượt quá $z$ về một phía. Một **kiểm định hai phía** có giả thuyết đối $H_a\colon p \neq p_0$. Giá trị p của nó là diện tích vượt quá $|z|$ về cả hai phía.
:::

::: proposition prop:tst-two-sided (Các giá trị p từ đường cong chuẩn)
Với $n$ lớn, và giá trị quan sát $z$ của thống kê:

1. với $H_a\colon p > p_0$, giá trị p gần với $1 - \Phi(z)$;
2. với $H_a\colon p < p_0$, giá trị p gần với $\Phi(z)$;
3. với $H_a\colon p \neq p_0$, giá trị p gần với $2\bigl(1 - \Phi(|z|)\bigr)$.
:::

::: proof
Phần 1 và 2 là @thm:tst-z-normal với $c = z$ và $c = -z$. Với phần 3, các kết quả cực đoan là những kết quả có $|Z| \ge |z|$, trong đó $Z$ là thống kê của một mẫu mới dưới $H_0$. Đó là các kết quả có $Z \ge |z|$ hoặc $Z \le -|z|$, và hai biến cố này không chồng lên nhau khi $z \neq 0$. Theo @thm:tst-z-normal, xác suất của chúng gần với $1 - \Phi(|z|)$ và $\Phi(-|z|)$. Theo @prop:nor-rules, $\Phi(-|z|) = 1 - \Phi(|z|)$, nên tổng là $2\bigl(1 - \Phi(|z|)\bigr)$.
:::

::: example ex:tst-coin (Đồng xu qua đường cong chuẩn)
Với 61 lần ngửa trong 100 lần tung, $\hat{p} = 0.61$ và sai số chuẩn dưới $H_0$ là $\sqrt{0.5 \cdot 0.5/100} = 0.05$. Vậy
$$ z = \frac{0.61 - 0.5}{0.05} = 2.2 . $$
Với giả thuyết đối một phía $p > 0.5$, giá trị p là $1 - \Phi(2.2) \approx 0.014$. Với giả thuyết đối hai phía $p \neq 0.5$, nó xấp xỉ $2 \cdot 0.014 = 0.028$. Cả hai đều dưới 0.05. Với hiệu chỉnh liên tục của Chương 4, $z = \frac{60.5 - 50}{5} = 2.1$ và giá trị p một phía là 0.018, gần hơn với giá trị chính xác 0.0176.
:::

@fig:tst-tails cho thấy hai giá trị p của @ex:tst-coin dưới dạng các diện tích dưới đường cong chuẩn tắc.

::: figure fig:tst-tails {fig=s22-tst-tails width=1}
Giá trị p cho $z = 2.2$. (a) Một phía: diện tích bên phải 2.2, xấp xỉ 0.014. (b) Hai phía: các diện tích vượt quá $-2.2$ và $2.2$, cộng lại xấp xỉ 0.028.
:::

::: example ex:tst-school (Tỉ lệ đỗ)
Trong @ex:tst-school-claim, phóng viên lấy ngẫu nhiên 200 học sinh, và 148 em trong số đó đỗ. Vậy $\hat{p} = 0.74$. Dưới $H_0\colon p = 0.8$, sai số chuẩn là $\sqrt{0.8 \cdot 0.2/200} \approx 0.0283$, và
$$ z = \frac{0.74 - 0.80}{0.0283} \approx -2.12 . $$
Giả thuyết đối là $p < 0.8$, nên giá trị p là $\Phi(-2.12) \approx 0.017$. Kết quả có ý nghĩa ở mức 5% nhưng không có ý nghĩa ở mức 1%. Mẫu có kỳ vọng $200 \cdot 0.8 = 160$ em đỗ và 40 em trượt, nên đường cong chuẩn là một chỉ dẫn tốt.
:::

Hãy dùng đường cong chuẩn khi $np_0 \ge 10$ và $n(1 - p_0) \ge 10$, tức là quy tắc 10 lần thành công và 10 lần thất bại của Chương 8 với $p_0$ thay cho $p$.

::: pitfall
Hãy chọn một phía hay hai phía trước khi bạn thấy dữ liệu. Giả sử một đồng xu cho 39 lần ngửa và sau đó bạn mới chọn $H_a\colon p < 0.5$. Bạn đã giảm giá trị p đi một nửa sau khi thấy dữ liệu. Chỉ dùng kiểm định một phía khi một kết quả theo hướng kia hoàn toàn không làm bạn quan tâm.
:::

::: check chk:tst-proportion
1. Trong 400 lần tung, một đồng xu cho 224 lần ngửa. Hãy tính $z$ cho $H_0\colon p = 0.5$.
2. Hãy tìm giá trị p một phía cho $H_a\colon p > 0.5$ và giá trị p hai phía.
3. Vì sao sai số chuẩn trong phép kiểm định dùng $p_0$ chứ không dùng $\hat{p}$?
:::

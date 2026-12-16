---
title: "Kiểm định cho một trung bình, và các khoảng"
source: content/S22-statistics/10-significance-tests/04-tst-mean.md
source_hash: "cb4e4244"
translator: agent
reviewed_by: ""
---

Cùng một phương pháp kiểm định một khẳng định về một trung bình tổng thể. Thống kê lại đếm số sai số chuẩn giữa mẫu và khẳng định. Ở cuối mục này, ta chứng minh rằng các phép kiểm định và các khoảng tin cậy cho cùng những câu trả lời.

## Thống kê z cho một trung bình

::: definition def:tst-z-mean (Thống kê z cho một trung bình)
Để kiểm định $H_0\colon \mu = \mu_0$ với một mẫu ngẫu nhiên cỡ $n$, trung bình mẫu $\bar{x}$ và độ lệch chuẩn mẫu $s$, hãy dùng
$$ z = \frac{\bar{x} - \mu_0}{s/\sqrt{n}} . $$
:::

Với một mẫu lớn, $\frac{s}{\sqrt{n}}$ gần với sai số chuẩn $\frac{\sigma}{\sqrt{n}}$ của @thm:sdi-mean, và định lý giới hạn trung tâm làm cho $z$ gần với phân phối chuẩn tắc dưới $H_0$. Vậy các giá trị p của @prop:tst-two-sided vẫn đúng, với $\mu$ và $\mu_0$ thay cho $p$ và $p_0$. Quy tắc kinh nghiệm trong sách này là $n \ge 30$.

::: example ex:tst-bread (Khối lượng bánh mì)
Một tiệm bánh bán những ổ bánh mì ghi 500 g. Một thanh tra cân một mẫu ngẫu nhiên 64 ổ và thấy $\bar{x} = 498.6$ g và $s = 5.2$ g. Các ổ bánh có nặng trung bình 500 g không? Hãy kiểm định $H_0\colon \mu = 500$ với $H_a\colon \mu \neq 500$. Sai số chuẩn là $\frac{5.2}{8} = 0.65$, và
$$ z = \frac{498.6 - 500}{0.65} \approx -2.15 . $$
Giá trị p hai phía là $2\bigl(1 - \Phi(2.15)\bigr) \approx 0.031$. Kết quả có ý nghĩa ở mức 5%: khối lượng trung bình không phải là 500 g. Khoảng tin cậy 95% của Chương 9 là $498.6 \pm 1.96 \cdot 0.65$, từ 497.33 đến 499.87, và 500 không nằm trong đó.
:::

## Kiểm định và khoảng

Trong @ex:tst-bread, phép kiểm định bác bỏ 500, và khoảng không chứa 500. Đây không phải là may mắn. Định lý tiếp theo nói rằng hai phương pháp luôn khớp nhau.

::: theorem thm:tst-duality (Kiểm định và khoảng khớp nhau)
Lấy một mẫu ngẫu nhiên với trung bình $\bar{x}$ và sai số chuẩn $\operatorname{SE} = \frac{s}{\sqrt{n}}$. Dùng đường cong chuẩn cho các giá trị p, và lấy $z^{*} = 1.96$ với $\Phi(z^{*}) = 0.975$. Khi đó kiểm định hai phía của $H_0\colon \mu = \mu_0$ có ý nghĩa ở mức 0.05 khi và chỉ khi $\mu_0$ nằm ngoài khoảng $\bar{x} \pm 1.96\operatorname{SE}$.
:::

::: proof
Theo @prop:tst-two-sided, phép kiểm định có ý nghĩa khi và chỉ khi $2\bigl(1 - \Phi(|z|)\bigr) < 0.05$, tức là khi $\Phi(|z|) > 0.975$. Hàm $\Phi$ là hàm tăng, vì một $z$ lớn hơn thêm vào diện tích. Vậy $\Phi(|z|) > 0.975 = \Phi(1.96)$ đúng khi và chỉ khi $|z| > 1.96$. Theo định nghĩa của $z$, điều này là
$$ |\bar{x} - \mu_0| > 1.96\operatorname{SE} . $$
Theo @prop:cfi-turn với $x = \bar{x}$, $p = \mu_0$ và $m = 1.96\operatorname{SE}$, phát biểu ngược lại $|\bar{x} - \mu_0| \le 1.96\operatorname{SE}$ đúng khi và chỉ khi $\mu_0$ nằm trong khoảng từ $\bar{x} - 1.96\operatorname{SE}$ đến $\bar{x} + 1.96\operatorname{SE}$. Vậy phép kiểm định có ý nghĩa khi và chỉ khi $\mu_0$ nằm ngoài khoảng.
:::

Cùng chứng minh đó đúng với mọi mức: một kiểm định hai phía ở mức $1 - C$ bác bỏ đúng những giá trị nằm ngoài khoảng tin cậy ở mức $C$. Khi đó @thm:cfi-cover cho biết con số 5% có nghĩa là gì. Nếu $\mu_0$ là trung bình thật, khoảng trượt khỏi nó trong 5% tất cả các mẫu, nên phép kiểm định bác bỏ một $H_0$ đúng trong 5% tất cả các mẫu.

@fig:tst-duality minh họa định lý cho các ổ bánh của @ex:tst-bread. Khoảng liệt kê mọi giá trị của $\mu$ mà dữ liệu không bác bỏ ở mức 5%.

::: figure fig:tst-duality {fig=s22-tst-duality width=1}
Khoảng 95% cho khối lượng trung bình của các ổ bánh, từ 497.33 đến 499.87 g, và ba trung bình được khẳng định cùng các giá trị p hai phía của chúng. Các khẳng định 497.5 và 499 nằm trong khoảng và không bị bác bỏ. Khẳng định 500 nằm ngoài, và giá trị p 0.03 của nó nhỏ hơn 0.05.
:::

Vậy một khoảng cho nhiều thông tin hơn một phép kiểm định. Phép kiểm định của @ex:tst-bread chỉ nói rằng 500 g khó xảy ra. Khoảng còn cho biết tiệm bánh lệch bao nhiêu: tính trung bình, xấp xỉ từ 0.1 g đến 2.7 g.

::: pitfall
Với một tỉ lệ, sự khớp nhau chỉ là gần đúng, không chính xác. Phép kiểm định của Mục 3 dùng sai số chuẩn $\sqrt{p_0(1 - p_0)/n}$, còn khoảng của Chương 9 dùng $\sqrt{\hat{p}(1 - \hat{p})/n}$. Khi $\hat{p}$ gần $p_0$, hai sai số chuẩn gần như bằng nhau. Với một giá trị $p_0$ gần một đầu mút của khoảng, phép kiểm định và khoảng có thể không khớp nhau.
:::

## Các mẫu nhỏ

Với một mẫu nhỏ từ một tổng thể chuẩn, hãy thay đường cong chuẩn bằng đường cong $t$ của Chương 9 (@rem:cfi-t). Thống kê vẫn như cũ, giờ được gọi là $t$, và nó có $n - 1$ bậc tự do. Kiểm định hai phía ở mức 5% bác bỏ $\mu_0$ khi $|t| > t^{*}$. @thm:tst-duality vẫn đúng với $t^{*}$ thay cho 1.96, bằng cùng chứng minh đó.

::: example ex:tst-bread-small (Mười ổ bánh)
Trong @ex:cfi-bread, mười ổ bánh cho $\bar{x} = 500.0$ g và $s = 4.83$ g, nên $\operatorname{SE} \approx 1.53$. Hãy kiểm định $H_0\colon \mu = 503$. Khi đó
$$ t = \frac{500.0 - 503}{1.53} \approx -1.96 . $$
Với 9 bậc tự do, $t^{*} = 2.262$, và $|t| < 2.262$, nên phép kiểm định không có ý nghĩa ở mức 5%. Đường cong chuẩn sẽ cho $|z| = 1.96$, ngay sát ngưỡng có ý nghĩa. Khoảng $t$ 95% của Chương 9 là từ 496.5 đến 503.5, và nó chứa 503, đúng như @thm:tst-duality dự đoán.
:::

::: check chk:tst-mean
1. Một mẫu ngẫu nhiên 100 sinh viên ngủ $\bar{x} = 6.8$ giờ với $s = 1.0$. Hãy kiểm định $H_0\colon \mu = 7$ với $H_a\colon \mu \neq 7$.
2. Một khoảng 95% cho một trung bình là từ 12.1 đến 14.5. Trong các giá trị 12, 13 và 14.6, giá trị nào bị một kiểm định hai phía ở mức 5% bác bỏ?
3. Vì sao phép kiểm định phải là hai phía thì @thm:tst-duality mới đúng?
:::

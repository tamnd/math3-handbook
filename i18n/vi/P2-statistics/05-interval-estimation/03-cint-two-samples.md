---
title: Hai mẫu
source: content/P2-statistics/05-interval-estimation/03-cint-two-samples.md
source_hash: "8bc849d5"
translator: agent
reviewed_by: ""
---

Nhiều nghiên cứu so sánh hai nhóm: một cách điều trị mới và một cách cũ, hai cái máy, hai nhãn hiệu. Tham số cần quan tâm là một hiệu hai trung bình, $\mu_1 - \mu_2$, hoặc một tỉ số hai phương sai. Thiết kế nghiên cứu là quan trọng. Hai mẫu độc lập cần một khoảng, và dữ liệu ghép cặp cần một khoảng khác.

::: example ex:cint-batteries (Hai nhãn hiệu pin)
Ana dùng pin sạc của hai nhãn hiệu trong cùng một máy ảnh cho đến khi hết pin, và ghi lại số giờ. Các giá trị được mô phỏng từ các phân phối chuẩn với một hạt giống cố định. Nhãn hiệu A, với $m = 8$ viên pin:
$$ 18.4, \; 20.5, \; 16.2, \; 22.8, \; 21.3, \; 19.4, \; 19.4, \; 20.6 . $$
Nhãn hiệu B, với $n = 10$ viên pin:
$$ 16.7, \; 16.8, \; 19.7, \; 19.0, \; 17.3, \; 17.2, \; 18.0, \; 15.7, \; 16.3, \; 19.1 . $$
Các trung bình là $\bar x = 19.825$ và $\bar y = 17.580$, và các phương sai mẫu là $s_1^2 = 3.945$ và $s_2^2 = 1.753$. @fig:cint-two-sample vẽ hai mẫu.
:::

::: figure fig:cint-two-sample {fig=p2-cint-two-sample width=1}
Số giờ pin của Ana dưới dạng biểu đồ chấm, nhãn hiệu A ở trên và nhãn hiệu B ở dưới, với hai trung bình là các vạch đứng ngắn. Bên dưới là khoảng gộp 95 phần trăm $[0.59, 3.90]$ và khoảng Welch $[0.46, 4.03]$ cho $\mu_1 - \mu_2$, với giá trị ước lượng 2.245.
:::

## Phương sai bằng nhau

Cho $X_1, \ldots, X_m$ là một mẫu từ $\mathcal N(\mu_1, \sigma^2)$ và $Y_1, \ldots, Y_n$ là một mẫu độc lập từ $\mathcal N(\mu_2, \sigma^2)$, với cùng $\sigma$. Mỗi phương sai mẫu ước lượng $\sigma^2$, và **phương sai gộp** kết hợp chúng với các trọng số bằng số bậc tự do của chúng:
$$ S_p^2 = \frac{(m - 1) S_1^2 + (n - 1) S_2^2}{m + n - 2} . $$

::: theorem thm:cint-two-sample-t (Khoảng $t$ hai mẫu)
Dưới các giả thiết này, với $m, n \ge 2$,
$$ \bar X - \bar Y \pm t_{m+n-2, \alpha/2} \, S_p \sqrt{\frac1m + \frac1n} $$
là một khoảng tin cậy cho $\mu_1 - \mu_2$ với mức chính xác $1 - \alpha$.
:::

::: proof
Hai mẫu độc lập, nên $\bar X - \bar Y$ có phân phối chuẩn với trung bình $\mu_1 - \mu_2$ và phương sai $\sigma^2 (\frac1m + \frac1n)$. Gọi $Z$ là dạng chuẩn hóa của nó. Theo @thm:sdist-normal-sample, $\frac{(m-1)S_1^2}{\sigma^2} \sim \chi^2(m-1)$ độc lập với $\bar X$, và $\frac{(n-1)S_2^2}{\sigma^2} \sim \chi^2(n-1)$ độc lập với $\bar Y$. Hai mẫu độc lập, nên bốn biến $\bar X, S_1^2, \bar Y, S_2^2$ độc lập. Theo @prop:sdist-chi-squared-additive, $V = \frac{(m+n-2)S_p^2}{\sigma^2} \sim \chi^2(m + n - 2)$, và $V$ độc lập với $Z$. Theo @def:sdist-t,
$$ \frac{Z}{\sqrt{V/(m+n-2)}} = \frac{\bar X - \bar Y - (\mu_1 - \mu_2)}{S_p \sqrt{\frac1m + \frac1n}} \sim t(m + n - 2) , $$
với mọi giá trị của các tham số. Đây là một đại lượng trục, giảm theo $\mu_1 - \mu_2$, và @thm:cint-pivot-interval cho khoảng.
:::

::: lean thm:cint-two-sample-t
:::

Với dữ liệu của Ana, $s_p^2 = \frac{7 \cdot 3.945 + 9 \cdot 1.753}{16} = 2.712$, nên $s_p = 1.647$ và sai số chuẩn là $1.647 \sqrt{\frac18 + \frac1{10}} = 0.781$. Với $t_{16, 0.025} = 2.120$, khoảng là $2.245 \pm 1.656 = [0.59, 3.90]$ giờ. Nhãn hiệu A dùng lâu hơn, hơn từ nửa giờ đến bốn giờ.

## Phương sai không bằng nhau

Nếu $\sigma_1 \ne \sigma_2$, phương sai gộp trộn lẫn hai đại lượng khác nhau, và ta mất đại lượng trục chính xác. Đây là bài toán Behrens-Fisher, và không có khoảng chính xác đơn giản nào cho nó. Câu trả lời xấp xỉ tiêu chuẩn là của Welch.

::: proposition prop:cint-welch (Khoảng của Welch) {lean="none: phát biểu nói rằng một phân phối gần với một phân phối t và không cho cận nào của sai số, nên nó không có dạng chính xác"}
Cho hai mẫu có phân phối chuẩn với các phương sai $\sigma_1^2$ và $\sigma_2^2$. Đặt $W^2 = \frac{S_1^2}{m} + \frac{S_2^2}{n}$ và
$$ \nu = \frac{W^4}{\frac{(S_1^2/m)^2}{m - 1} + \frac{(S_2^2/n)^2}{n - 1}} . $$
Phân phối của $\frac{\bar X - \bar Y - (\mu_1 - \mu_2)}{W}$ gần với $t(\nu)$, và $\bar X - \bar Y \pm t_{\nu, \alpha/2} W$ có mức gần với $1 - \alpha$.
:::

Ta phát biểu điều này không chứng minh. Ý tưởng là khớp trung bình và phương sai của $W^2$ với trung bình và phương sai của một bội của một biến $\chi^2(\nu)$; phần ghi chú cho các nguồn. Số $\nu$ không nhất thiết là số nguyên, và nó nằm giữa $\min(m, n) - 1$ và $m + n - 2$. Đây là **khoảng Welch**. Với dữ liệu của Ana, $w = 0.818$ và $\nu = 11.7$, nên $t_{\nu, 0.025} = 2.185$ và khoảng là $[0.46, 4.03]$. Nó rộng hơn khoảng gộp một chút, vì nhãn hiệu A có phương sai lớn hơn và mẫu nhỏ hơn. Nhiều chương trình mặc định dùng khoảng của Welch. Nó mất ít khi các phương sai bằng nhau, và an toàn hơn khi chúng không bằng nhau.

## Tỉ số của hai phương sai

Để so sánh độ phân tán, ta dùng đại lượng trục $\frac{S_1^2 / \sigma_1^2}{S_2^2 / \sigma_2^2}$, có phân phối $F(m - 1, n - 1)$ theo @def:sdist-f. Nó cho khoảng
$$ \Bigl[ \frac{S_1^2}{S_2^2} \frac{1}{F_{m-1, n-1, \alpha/2}}, \; \frac{S_1^2}{S_2^2} F_{n-1, m-1, \alpha/2} \Bigr] $$
cho $\frac{\sigma_1^2}{\sigma_2^2}$, trong đó đầu mút phải dùng $\frac{1}{F_{m-1,n-1,1-\alpha/2}} = F_{n-1,m-1,\alpha/2}$ (@prop:sdist-t-squared-f). Với dữ liệu của Ana, tỉ số $\frac{3.945}{1.753} = 2.25$ cùng $F_{7,9,0.025} = 4.197$, $F_{9,7,0.025} = 4.823$ cho $[0.54, 10.85]$. Khoảng chứa 1, nên các mẫu nhỏ này không thể cho biết độ phân tán có khác nhau hay không. Giống như khoảng cho $\sigma^2$, khoảng này phụ thuộc mạnh vào tính chuẩn.

## Dữ liệu ghép cặp

Trong nghiên cứu về giấc ngủ, mỗi bệnh nhân dùng cả hai loại thuốc. Hai số của một bệnh nhân không độc lập: hệ số tương quan của chúng là 0.795 (@ex:desc-sleep-pairs). Mô hình đúng xem các hiệu số $D_i = Y_i - X_i$ là một mẫu.

::: proposition prop:cint-paired (Khoảng ghép cặp)
Cho $(X_1, Y_1), \ldots, (X_n, Y_n)$ là các cặp i.i.d. sao cho các hiệu số $D_i = Y_i - X_i$ có phân phối $\mathcal N(\delta, \sigma_D^2)$. Khi đó $\bar D \pm t_{n-1,\alpha/2} \frac{S_D}{\sqrt n}$ là một khoảng tin cậy cho $\delta = \mathbb{E}(Y_1 - X_1)$ với mức chính xác $1 - \alpha$, trong đó $S_D$ là độ lệch chuẩn mẫu của các hiệu số.
:::

::: proof
Các $D_i$ là một mẫu chuẩn i.i.d., và @thm:cint-t-interval áp dụng cho chúng.
:::

::: lean prop:cint-paired
:::

Với dữ liệu giấc ngủ, $\bar d = 1.58$, $s_D = 1.230$, và sai số chuẩn là 0.389. Khoảng 95 phần trăm là $1.58 \pm 2.262 \cdot 0.389 = [0.70, 2.46]$ giờ, khoảng ở phần mở đầu. @fig:cint-paired cho thấy vì sao ghép cặp có ích.

::: figure fig:cint-paired {fig=p2-cint-paired width=1}
Dữ liệu giấc ngủ của Student: với mỗi bệnh nhân trong mười bệnh nhân, một đoạn thẳng đi từ số giờ ngủ thêm với loại thuốc thứ nhất (trái) đến số giờ ngủ thêm với loại thuốc thứ hai (phải). Chín đoạn đi lên và một đoạn nằm ngang. Mức ngủ thay đổi mạnh giữa các bệnh nhân, nhưng các thay đổi thì giống nhau.
:::

::: pitfall pit:cint-paired-as-independent (Phân tích dữ liệu ghép cặp như hai mẫu)
Nếu ta quên việc ghép cặp và dùng @thm:cint-two-sample-t cho hai cột của dữ liệu giấc ngủ, thì $s_p^2 = \frac{3.201 + 4.009}{2} = 3.605$, sai số chuẩn là $\sqrt{3.605 \cdot \frac{2}{10}} = 0.849$, và với $t_{18, 0.025} = 2.101$ khoảng là $[-0.20, 3.36]$. Khoảng này chứa 0, và nó rộng gấp đôi khoảng ghép cặp. Khoảng gộp coi những khác biệt lớn giữa các bệnh nhân là nhiễu. Việc ghép cặp loại bỏ chúng, vì phương sai của một hiệu số là $3.201 + 4.009 - 2 \cdot 2.848 = 1.513$. Giả thiết độc lập của @thm:cint-two-sample-t ở đây sai, nên mức của nó cũng sai.
:::

::: check chk:cint-two-samples
1. Hai mẫu chuẩn độc lập cỡ 5 và 7 có các phương sai 4 và 6. Tìm $s_p^2$ và số bậc tự do của khoảng gộp.
2. Với cùng các phương sai đó, hãy tính $\nu$ của Welch.
3. Vì sao khoảng ghép cặp có thể ngắn hơn khoảng hai mẫu, dù nó chỉ dùng $n - 1$ bậc tự do thay vì $2n - 2$?
:::

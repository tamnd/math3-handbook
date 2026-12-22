---
title: Sai số chuẩn và độ chệch
source: content/P2-statistics/09-bootstrap/03-boot-standard-error.md
source_hash: "980731d4"
translator: agent
reviewed_by: ""
---

[[standard-error|Sai số chuẩn]] của một ước lượng là độ lệch chuẩn của phân phối mẫu của nó. Đó là con số đầu tiên người đọc muốn thấy bên cạnh một ước lượng. Mục này tính nó bằng bootstrap cho trung vị và cho một hệ số tương quan, những trường hợp mà các công thức của Chương 2 cần giả thiết hoặc các đại lượng chưa biết. Mục này cũng ước lượng độ chệch, và trả lời câu hỏi thực tế là nên rút bao nhiêu mẫu lấy lại.

## Sai số chuẩn bootstrap

::: definition def:boot-standard-error (Sai số chuẩn bootstrap và độ chệch)
**Sai số chuẩn bootstrap** lý tưởng của $\hat\theta$ là $\operatorname{se}_{\mathrm{boot}} = \big(\operatorname{Var}^* \hat\theta^*\big)^{1/2}$, độ lệch chuẩn của phân phối bootstrap. Ước lượng Monte Carlo của nó từ $B$ bản lặp là
$$ \widehat{\operatorname{se}}_{\mathrm{boot}} = \Big( \frac{1}{B - 1} \sum_{b=1}^B \big(\hat\theta_b^* - \bar\theta^*\big)^2 \Big)^{1/2} , \qquad \bar\theta^* = \frac1B \sum_{b=1}^B \hat\theta_b^* . $$
Ước lượng bootstrap của độ chệch của $\hat\theta$ là $E^* \hat\theta^* - \hat\theta$, được ước lượng bởi $\bar\theta^* - \hat\theta$.
:::

::: lean def:boot-standard-error
:::

Ước lượng độ chệch lại là nguyên lý thế vào. Độ chệch $E_F\, s(X) - T(F)$ là một phiếm hàm của $F$, và giá trị thế vào của nó là $E^* s(X^*) - T(F_n)$, với $T(F_n) = \hat\theta$ khi $\hat\theta$ là ước lượng thế vào. Với trung bình, @ex:boot-three-points cho $\operatorname{se}_{\mathrm{boot}} = \frac{\hat\sigma}{\sqrt n}$ và ước lượng độ chệch bằng 0. Với dữ liệu giấc ngủ, giá trị này là $\frac{1.167}{\sqrt{10}} = 0.369$, nhỏ hơn một chút so với giá trị thông thường $\frac{s}{\sqrt n} = 0.389$, vì $\hat\sigma^2 = \frac{n-1}{n} s^2$.

## Trung vị của dữ liệu giấc ngủ

Với mười giá trị, ta có thể liệt kê hết 92378 mẫu lấy lại phân biệt, cùng các xác suất của chúng từ @eq:boot-multinomial. Cộng xác suất của các mẫu lấy lại có cùng trung vị cho ta phân phối bootstrap chính xác của trung vị, ở @fig:boot-median. Nó chỉ tập trung trên 35 giá trị, vì trung vị của một mẫu lấy lại là một giá trị dữ liệu hoặc trung bình của hai giá trị dữ liệu.

::: figure fig:boot-median {fig=p2-boot-median width=0.68}
Phân phối bootstrap chính xác của trung vị của dữ liệu giấc ngủ, từ cả 92378 mẫu lấy lại phân biệt. Nguyên tử tại 1.3 có khối lượng 0.308, và các nguyên tử tại 1.25 và 1.35 mỗi nguyên tử có 0.133.
:::

::: example ex:boot-sleep-median (Sai số chuẩn của một trung vị)
Phân phối bootstrap ở @fig:boot-median có trung bình 1.3288 và độ lệch chuẩn 0.2286. Vậy sai số chuẩn bootstrap lý tưởng của trung vị là $\operatorname{se}_{\mathrm{boot}} = 0.229$, và ước lượng độ chệch là $1.329 - 1.3 = 0.029$. Với $B = 200$ mẫu lấy lại, một lần chạy với hạt giống cố định cho $\widehat{\operatorname{se}}_{\mathrm{boot}} = 0.220$, và với $B = 2000$ cho 0.239. Cả hai đều gần giá trị chính xác, và chênh lệch giữa chúng là sai số Monte Carlo.
:::

Một ước lượng độ chệch 0.029 bên cạnh sai số chuẩn 0.229 cho thấy độ chệch không quan trọng ở đây. Ước lượng đã hiệu chỉnh độ chệch $\hat\theta - (\bar\theta^* - \hat\theta) = 2\hat\theta - \bar\theta^*$ sẽ là $1.271$. Bản thân ước lượng $\bar\theta^*$ của nó mang sai số Monte Carlo, và phép hiệu chỉnh làm tăng phương sai. Theo @thm:pest-bias-variance, một phép hiệu chỉnh chỉ làm giảm sai số bình phương trung bình khi độ chệch lớn so với sai số chuẩn.

## Hệ số tương quan của 15 cặp

Bootstrap của một thống kê của các cặp thì lấy mẫu lại các cặp, để mỗi $x_i$ luôn đi cùng $y_i$ của nó. Lấy mẫu lại riêng các giá trị $x$ và các giá trị $y$ sẽ phá hủy sự phụ thuộc mà hệ số tương quan đo.

::: example ex:boot-correlation (Sai số chuẩn của một hệ số tương quan)
Mười lăm cặp được mô phỏng từ một phân phối chuẩn trên $\mathbb{R}^2$ với hệ số tương quan 0.6 (hạt giống 15). Hệ số tương quan mẫu của chúng là $r = 0.569$. Với $B = 2000$ mẫu lấy lại các cặp, $\widehat{\operatorname{se}}_{\mathrm{boot}} = 0.202$. Với các cặp chuẩn, phương pháp delta của Chương 2 (@prop:sdist-delta-method) cho xấp xỉ $\frac{1 - \rho^2}{\sqrt n}$, và giá trị thế vào của nó là $\frac{1 - 0.569^2}{\sqrt{15}} = 0.175$. Bootstrap không giả thiết các cặp là chuẩn. @fig:boot-correlation cho thấy các cặp và các bản lặp.
:::

::: figure fig:boot-correlation {fig=p2-boot-correlation width=0.82}
(a) Mười lăm cặp mô phỏng với hệ số tương quan mẫu $r = 0.569$. (b) Biểu đồ tần số ghép nhóm của $r^*$ cho 2000 mẫu bootstrap các cặp. Phân phối lệch trái: $r^*$ không thể vượt quá 1, và một vài mẫu lấy lại cho giá trị dưới 0.
:::

Biểu đồ tần số ghép nhóm ở @fig:boot-correlation khác xa phân phối chuẩn. Một độ lệch chuẩn không mô tả được hình dạng này. Mục 4 dùng toàn bộ phân phối bootstrap để xây dựng khoảng tin cậy.

## Bao nhiêu mẫu lấy lại

Theo @prop:boot-mc-error, sai số Monte Carlo giảm như $\frac{1}{\sqrt B}$. Với sai số chuẩn có một xấp xỉ đơn giản. Nếu phân phối bootstrap có độ lệch chuẩn $\sigma$ và mômen trung tâm bậc bốn $\mu_4$, thì với $B$ lớn, phương pháp delta cho
$$ \operatorname{sd}\big(\widehat{\operatorname{se}}_{\mathrm{boot}} \mid \text{dữ liệu}\big) \approx \frac{\sqrt{\mu_4 - \sigma^4}}{2\sigma\sqrt B} , $$ {#eq:boot-se-mc}
bằng $\frac{\sigma}{\sqrt{2B}}$ với một phân phối chuẩn (@exr:boot-mc-se). @fig:boot-b cho thấy ba lần chạy cho trung vị giấc ngủ.

::: figure fig:boot-b {fig=p2-boot-b width=0.68}
Sai số chuẩn bootstrap của trung vị của dữ liệu giấc ngủ theo số $B$ mẫu lấy lại, cho ba lần chạy, trên thang lôgarit. Đường nét đứt là giá trị chính xác 0.229. Các đường cong màu xám là 0.229 cộng hoặc trừ hai độ lệch chuẩn Monte Carlo từ @eq:boot-se-mc.
:::

Dải ở @fig:boot-b có nửa độ rộng 0.072 tại $B = 200$ và 0.023 tại $B = 2000$. Sai số thống kê lớn hơn nhiều: một sai số chuẩn từ mười quan sát tự nó đã không chắc chắn với một tỉ lệ lớn. Efron và Hastie khuyên rằng $B = 200$ thường là đủ cho một sai số chuẩn, và 1000 hoặc 2000 cho các khoảng tin cậy ở mục tiếp theo, vốn dùng đến các đuôi của phân phối [@efron2016, Section 10.2].

::: check chk:boot-standard-error
1. Các bản lặp 2, 4, 3, 5, 6 là các giá trị của $\hat\theta^*$ từ $B = 5$ mẫu lấy lại, và $\hat\theta = 3.5$. Tính $\widehat{\operatorname{se}}_{\mathrm{boot}}$ và ước lượng độ chệch.
2. Vì sao bootstrap của một hệ số tương quan phải lấy mẫu lại các cặp chứ không phải các giá trị đơn lẻ?
3. Với một phân phối bootstrap chuẩn có $\sigma = 0.2$, $B$ phải lớn bao nhiêu để độ lệch chuẩn Monte Carlo của $\widehat{\operatorname{se}}_{\mathrm{boot}}$ không vượt quá 0.005?
:::

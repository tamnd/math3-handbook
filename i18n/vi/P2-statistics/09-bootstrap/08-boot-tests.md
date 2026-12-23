---
title: Kiểm định bootstrap
source: content/P2-statistics/09-bootstrap/08-boot-tests.md
source_hash: "2388f9e3"
translator: agent
reviewed_by: ""
---

Giá trị p là một xác suất tính dưới giả thuyết $H_0$. Vì vậy một kiểm định bootstrap phải lấy mẫu lại từ một phân phối thỏa mãn $H_0$, không phải từ phân phối thực nghiệm của dữ liệu. Mục này áp dụng quy tắc đó cho hai mẫu, tìm mức của một kiểm định Monte Carlo, và so sánh kiểm định bootstrap với [[permutation-test|kiểm định hoán vị]] của Chương 8.

## Lấy mẫu lại dưới giả thuyết

::: example ex:boot-two-sample (Hai thời gian chờ)
Lan và Minh đo thời gian chờ ở hai trạm xe buýt, theo đơn vị 10 phút. Lan có $m = 12$ giá trị và Minh có $n = 15$, được mô phỏng từ các phân phối mũ (hạt giống 88):

- Lan: 0.29, 2.66, 0.59, 0.11, 0.49, 0.02, 0.60, 0.21, 0.42, 0.05, 0.88, 1.09;
- Minh: 1.45, 0.38, 0.81, 0.46, 3.20, 1.10, 0.66, 2.16, 0.01, 6.39, 1.14, 3.66, 1.21, 0.12, 0.75.

Các trung bình là $\bar x = 0.618$ và $\bar y = 1.567$, và các độ lệch chuẩn là $s_x = 0.722$ và $s_y = 1.699$. Thời gian chờ trung bình ở hai trạm có như nhau không? Thống kê
$$ T = \frac{\bar X - \bar Y}{\sqrt{s_X^2/m + s_Y^2/n}} $$
có giá trị $t = -1.954$. Với mẫu lớn, $T$ gần phân phối chuẩn tắc dưới $H_0$, điều này cho giá trị p hai phía $2(1 - \Phi(1.954)) = 0.051$. Nhưng các mẫu nhỏ và lệch.
:::

Để lấy mẫu lại dưới $H_0$, trước tiên ta dời hai mẫu về một trung bình chung. Cho $\bar z = 1.145$ là trung bình của cả 27 giá trị, và đặt $\tilde x_i = x_i - \bar x + \bar z$ và $\tilde y_j = y_j - \bar y + \bar z$. Các mẫu đã dời có trung bình bằng nhau và giữ nguyên hình dạng và độ phân tán. Rút một mẫu lấy lại cỡ $m$ từ các $\tilde x_i$ và, tách biệt với nó, một mẫu cỡ $n$ từ các $\tilde y_j$, rồi tính $T^*$. Lặp lại $B$ lần. Giá trị p bootstrap là
$$ \hat p = \frac{1 + \#\{b : |T_b^*| \ge |t|\}}{B + 1} . $$ {#eq:boot-p-value}

Với $B = 9999$ (hạt giống 89), 881 giá trị $|T_b^*|$ đạt tới 1.954, và $\hat p = 0.088$. Xấp xỉ chuẩn cho 0.051. Các mẫu lệch làm cho các giá trị lớn của $|T|$ phổ biến hơn so với phân phối chuẩn dự báo, và bootstrap nhận ra điều này.

::: pitfall pit:boot-null-resampling (Lấy mẫu lại dưới giả thuyết)
Lấy mẫu lại các mẫu chưa dời cho các bản lặp của $T$ có tâm gần giá trị quan sát $t$, không gần 0. Với dữ liệu xe buýt, cách làm sai này cho $\hat p = 0.568$, vì khoảng một nửa số $T^*$ cách 0 xa như $t$. Một kiểm định như vậy hầu như không bao giờ bác bỏ. Luôn xây dựng phân phối lấy mẫu lại sao cho $H_0$ đúng với nó.
:::

## Mức của một kiểm định Monte Carlo

Số $1$ ở tử số và mẫu số của @eq:boot-p-value không phải là một chi tiết nhỏ. Nó làm cho kiểm định chính xác khi các bản lặp và thống kê quan sát được là hoán đổi được: khi mọi cách sắp xếp lại $(T, T_1^*, \dots, T_B^*)$ đều có cùng phân phối.

::: proposition prop:boot-test-level (Mức của một kiểm định Monte Carlo)
Giả sử dưới $H_0$, các biến $T, T_1^*, \dots, T_B^*$ hoán đổi được và, với xác suất 1, phân biệt. Cho $\hat p = \frac{1 + \#\{b : T_b^* \ge T\}}{B + 1}$. Khi đó với mọi $\alpha \in (0, 1)$,
$$ P_{H_0}(\hat p \le \alpha) = \frac{\lfloor \alpha(B + 1) \rfloor}{B + 1} \le \alpha . $$
:::

::: proof
Cho $R$ là hạng của $T$ tính từ trên xuống trong $B + 1$ giá trị: $R = 1 + \#\{b : T_b^* > T\}$. Với các giá trị phân biệt, $\#\{b : T_b^* \ge T\} = R - 1$, nên $\hat p = \frac{R}{B+1}$. Theo tính hoán đổi được, mỗi giá trị trong $B + 1$ giá trị có khả năng như nhau để giữ bất kỳ hạng nào, nên $R$ có phân phối đều trên $\{1, \dots, B + 1\}$. Do đó $P(\hat p \le \alpha) = P(R \le \alpha(B + 1)) = \frac{\lfloor \alpha(B+1) \rfloor}{B + 1}$.
:::

::: lean prop:boot-test-level
:::

Với $B = 999$ và $\alpha = 0.05$, mức đúng bằng $\frac{50}{1000} = 0.05$. Khi nào điều kiện này đúng? Nó đúng khi $T_1^*, \dots, T_B^*$ được rút từ phân phối chính xác của $T$ dưới $H_0$, độc lập với nhau và với dữ liệu. Phân phối đó được biết khi $H_0$ xác định phân phối của $T$. Kiểm định tính mũ ở @ex:boot-exponential-test là một trường hợp như vậy: $\frac{S}{\bar X}$ có cùng phân phối dưới mọi phân phối mũ, nên rút từ phân phối mũ đã khớp cho các bản lặp chính xác. Với kiểm định hai mẫu, $H_0$ để ngỏ hình dạng của hai phân phối, phân phối lấy mẫu lại chỉ là một ước lượng của một phân phối dưới $H_0$, và mức chỉ là xấp xỉ. Sai số của nó biến mất khi $m$ và $n$ tăng, vì các lý do ở Mục 5.

## Kiểm định bootstrap và kiểm định hoán vị

Chương 8 kiểm định cùng dữ liệu bằng các hoán vị: gộp 27 giá trị, chia ngẫu nhiên chúng thành các nhóm 12 và 15, rồi tính lại $T$. Với dữ liệu xe buýt, 9999 cách chia ngẫu nhiên cho giá trị p 0.050. Kiểm định hoán vị (@def:perm-permutation-test) giả thiết, dưới $H_0$, rằng hai mẫu đến từ cùng một phân phối, và mức của nó là chính xác. Kiểm định bootstrap chỉ giả thiết các trung bình bằng nhau, và mức của nó là xấp xỉ. Các giá trị của Minh phân tán hơn các giá trị của Lan, nên với một câu hỏi về các trung bình, kiểm định bootstrap là kiểm định nên dùng.

::: check chk:boot-tests
1. Với $B = 99$, các giá trị có thể có của $\hat p$ là gì, và mức chính xác của kiểm định bác bỏ khi $\hat p \le 0.05$ là bao nhiêu?
2. Để kiểm định $H_0: \mu = 2$ với một mẫu bằng bootstrap, bạn nên dời dữ liệu như thế nào trước khi lấy mẫu lại?
3. Vì sao cách lấy mẫu lại không dời ở @pit:boot-null-resampling cho giá trị p gần $\frac12$?
:::

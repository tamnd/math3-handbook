---
title: Phương pháp Frobenius
source: content/N4-ordinary-differential-equations/06-series-solutions/05-frob-method.md
source_hash: "6f0580eb"
translator: agent
reviewed_by: ""
---

Mục trước đã tìm các số mũ và hệ thức truy hồi cho các hệ số. Mục này chứng minh rằng các chuỗi hội tụ, để chúng cho các nghiệm, và tìm dạng của nghiệm thứ hai trong những trường hợp hệ thức truy hồi thất bại.

## Sự hội tụ

Một nghiệm có dạng @eq:frob-ansatz, với các hệ số từ @eq:frob-frobenius-recurrence và một số mũ $r$ là nghiệm của phương trình chỉ số, là một **chuỗi Frobenius**. Phương pháp Frobenius là việc tính những nghiệm như vậy. Với $t > 0$, thừa số $t^r$ là $e^{r \ln t}$, nên các nghiệm xác định ở bên phải điểm kỳ dị. Ở bên trái, cùng phương pháp đó áp dụng được với $|t|^r$ thay cho $t^r$, vì $s = -t$ biến @eq:frob-regular thành một phương trình cùng dạng.

::: theorem thm:frob-frobenius (Định lý Frobenius)
Cho $0$ là một điểm kỳ dị chính quy của @eq:frob-regular, trong đó các chuỗi của $p$ và $q$ hội tụ khi $|t| < R$. Cho $r_1 \ge r_2$ là các nghiệm thực của phương trình chỉ số.

1. Với $a_0 = 1$ và các hệ số của @eq:frob-frobenius-recurrence cho $r = r_1$, chuỗi $h_1(t) = \sum_k a_k t^k$ hội tụ khi $|t| < R$, và $y_1 = t^{r_1} h_1(t)$ giải @eq:frob-regular trên $(0, R)$.
2. Nếu $r_1 - r_2$ không phải số nguyên thì điều tương tự đúng với $r_2$, và hai nghiệm $y_1 = t^{r_1} h_1(t)$ và $y_2 = t^{r_2} h_2(t)$ tạo thành một hệ nghiệm cơ bản trên $(0, R)$.
:::

::: proof
Vì $F(r) = (r - r_1)(r - r_2)$ nên $F(r_1 + k) = k (k + d)$ và $F(r_2 + k) = k (k - d)$ với $d = r_1 - r_2 \ge 0$. Biểu thức đầu không nhỏ hơn $k^2$ khi $k \ge 1$. Nếu $d$ không phải số nguyên thì biểu thức thứ hai không có không điểm nào với $k \ge 1$, và vì $(k - d)/k \to 1$ nên có một $\delta \in (0, 1]$ với $|k - d| \ge \delta k$ với mọi $k \ge 1$. Vậy với $r = r_1$, và với $r = r_2$ trong trường hợp thứ hai, @eq:frob-frobenius-recurrence xác định mọi $a_k$, và $|F(r + k)| \ge \delta k^2$ với $\delta = 1$ cho $r_1$.

Cố định $\rho$ với $0 < \rho < R$. Như trong chứng minh của @thm:frob-analytic, có một $M$ với $|p_m| \le M \rho^{-m}$ và $|q_m| \le M \rho^{-m}$ với mọi $m$. Với $j < k$,
$$ \big| (r + j) p_{k-j} + q_{k-j} \big| \le M (|r| + j + 1) \rho^{-(k-j)} \le M (|r| + 1) \, k \, \rho^{-(k-j)} . $$
Với $K = M(|r| + 1)/\delta$, hệ thức truy hồi cho
$$ |a_k| \le \frac{K}{k} \sum_{j=0}^{k-1} \rho^{-(k-j)} |a_j| , \qquad k \ge 1 . $$
Đặt $c_0 = 1$ và định nghĩa $c_k$ bởi hệ thức này với dấu bằng. Bằng quy nạp, $|a_k| \le c_k$. Hàm $C(t) = (1 - t/\rho)^{-K}$ thỏa
$$ t \, C'(t) = K \frac{t/\rho}{1 - t/\rho} \, C(t) = K \Big( \sum_{m \ge 1} \rho^{-m} t^m \Big) C(t) , $$
và so sánh các hệ số của $t^k$ cho thấy các hệ số Taylor của nó thỏa cùng hệ thức với các $c_k$, với cùng $c_0$. Vậy $\sum_k c_k t^k$ là chuỗi nhị thức của $(1 - t/\rho)^{-K}$, chuỗi này hội tụ khi $|t| < \rho$, và $\sum_k a_k t^k$ cũng hội tụ khi $|t| < \rho$. Vì $\rho < R$ là tùy ý, chuỗi hội tụ khi $|t| < R$.

Bên trong bán kính hội tụ, phép tính dẫn tới @eq:frob-frobenius-recurrence là hợp lệ: $t^r h(t)$ có thể được lấy đạo hàm từng số hạng, và các tích với $p$ và $q$ là tích Cauchy. Vậy hệ số của mỗi lũy thừa $t^{r+k}$ trong $t^2 y'' + t p y' + q y$ là vế trái của @eq:frob-frobenius-recurrence, tức là $0$. Trong trường hợp thứ hai, $y_1 / y_2 = t^{d} h_1(t) / h_2(t)$, trong đó $h_1(0) = h_2(0) = 1$. Gần $0$ thương này hành xử như $t^d$ với $d > 0$, nên nó không phải hằng, và hai nghiệm độc lập tuyến tính.
:::

Sự hội tụ đúng trên toàn bộ đĩa mà trên đó $p$ và $q$ hội tụ. Nói riêng, nếu $p$ và $q$ là đa thức thì các chuỗi Frobenius hội tụ với mọi $t$. Với các nghiệm phức $\alpha \pm i \beta$, cùng chứng minh đó áp dụng được với các hệ số phức, và phần thực và phần ảo của $t^{\alpha + i\beta} h(t)$ tạo thành một hệ nghiệm cơ bản.

## Trường hợp có logarit

Nếu $r_1 - r_2 = N$ là một số nguyên thì phần đầu của định lý vẫn cho $y_1$. Phương pháp hạ bậc cho nghiệm thứ hai và dạng của nó.

::: proposition prop:frob-log-case (Nghiệm thứ hai khi các nghiệm của phương trình chỉ số sai khác một số nguyên)
Trong @thm:frob-frobenius, cho $r_1 - r_2 = N$ với một số nguyên $N \ge 0$. Có một nghiệm thứ hai $y_2$, độc lập với $y_1$, có dạng sau.

1. Nếu $N = 0$ thì $y_2(t) = y_1(t) \ln t + t^{r_1} \sum_{k \ge 1} b_k t^k$.
2. Nếu $N \ge 1$ thì $y_2(t) = c \, y_1(t) \ln t + t^{r_2} \sum_{k \ge 0} b_k t^k$ với $b_0 = 1$ và một hằng số $c$, có thể bằng $0$.

Các chuỗi hội tụ khi $|t| < R$.
:::

::: proof
Ta chứng minh dạng này với $t > 0$ nhỏ. Viết $y_1 = t^{r_1} h_1(t)$ với $h_1(0) = 1$, và chọn $\rho > 0$ sao cho $h_1$ không có không điểm nào trên $[0, \rho)$. Sau khi chia cho $t^2$, @eq:frob-regular là $y'' + \frac{p(t)}{t} y' + \frac{q(t)}{t^2} y = 0$. Hàm $w$ của @prop:lvar-reduction, sai khác một thừa số hằng, là
$$ w(t) = \exp\Big( -\int \frac{p(s)}{s} \, ds \Big) = t^{-p_0} \, g(t) , \qquad g(t) = \exp\Big( -\int_0^t \frac{p(s) - p_0}{s} \, ds \Big) , $$
trong đó $(p(s) - p_0)/s$ là một chuỗi lũy thừa, nên $g$ giải tích với $g(0) = 1$. Tổng các nghiệm của phương trình chỉ số là $r_1 + r_2 = 1 - p_0$, nên $-p_0 - 2 r_1 = r_2 - r_1 - 1 = -N - 1$, và
$$ \frac{w}{y_1^2} = t^{-N-1} \, \frac{g(t)}{h_1(t)^2} = t^{-N-1} \sum_{k \ge 0} h_k t^k , \qquad h_0 = 1 , $$
với một chuỗi lũy thừa hội tụ khi $|t| < \rho$. Lấy tích phân từng số hạng. Số hạng $k = N$ cho $h_N \ln t$, và các số hạng khác cho $h_k t^{k-N}/(k - N)$. Theo @prop:lvar-reduction,
$$ y_2 = y_1 \int \frac{w}{y_1^2} = h_N \, y_1 \ln t + t^{r_1} h_1(t) \sum_{k \ne N} \frac{h_k}{k - N} \, t^{k - N} $$
là một nghiệm thứ hai, độc lập với $y_1$. Vì $t^{r_1 - N} = t^{r_2}$, số hạng cuối là $t^{r_2}$ nhân với một chuỗi lũy thừa. Với $N = 0$, thừa số của $\ln t$ là $h_0 = 1$ và chuỗi bắt đầu tại $k = 1$, đó là dạng thứ nhất. Với $N \ge 1$, chuỗi bắt đầu bằng $h_0/(0 - N) = -1/N$, và $-N y_2$ có dạng thứ hai với $c = -N h_N$.

Điều này chứng minh dạng trên $(0, \rho)$. Để đạt tới $R$, thế dạng này vào phương trình: nó cho một hệ thức truy hồi cho các $b_k$ với cùng các thừa số $F(r_2 + k)$ như trước, và chuỗi trội trong chứng minh của @thm:frob-frobenius áp dụng được. Ta bỏ qua các chi tiết.
:::

Trong thực hành, người ta không dùng tích phân. Người ta thế dạng của @prop:frob-log-case vào phương trình và giải tìm $c$ và các $b_k$. Với $N \ge 1$, hệ thức truy hồi từ $r_2$ chạy như trong @eq:frob-frobenius-recurrence cho tới $k = N - 1$. Tại $k = N$, thừa số $F(r_2 + N)$ bằng $0$. Nếu phần còn lại của phương trình ở bước này cũng bằng $0$ thì $b_N$ tự do, $c = 0$, và không có logarit. Ngược lại, $c \ne 0$ được xác định bởi bước này.

::: example ex:frob-log-needed (Một logarit khi $N = 1$)
Phương trình $t^2 y'' - t y = 0$ có $p = 0$ và $q = -t$, nên $F(r) = r(r - 1)$, với các nghiệm $r_1 = 1$ và $r_2 = 0$. Với $r_1$, hệ thức truy hồi @eq:frob-frobenius-recurrence là $(k + 1) k \, a_k = a_{k-1}$, nên
$$ y_1(t) = \sum_{k \ge 0} \frac{t^{k+1}}{k! \, (k + 1)!} = t + \frac{t^2}{2} + \frac{t^3}{12} + \cdots . $$
Với $r_2 = 0$, hệ thức truy hồi là $k(k - 1) b_k = b_{k-1}$, và tại $k = 1$ nó nói rằng $0 = b_0 = 1$. Vậy không có nghiệm nào không chứa logarit. Với $y_2 = c \, y_1 \ln t + \sum_k b_k t^k$, quy tắc tích cho
$$ t^2 (y_1 \ln t)'' - t (y_1 \ln t) = \ln t \, (t^2 y_1'' - t y_1) + 2t y_1' - y_1 = 2t y_1' - y_1 = t + \cdots , $$
và hệ số của $t$ trong phương trình cho $y_2$ là $c - b_0 = 0$. Vậy $c = 1$.
:::

## Đạo hàm theo số mũ của Frobenius

Với một nghiệm kép của phương trình chỉ số, có một cách thứ hai dẫn tới logarit, đó là cách của [@frobenius1873]. Xem $r$ là một biến. Giải @eq:frob-frobenius-recurrence với $k \ge 1$ và $a_0 = 1$; các $a_k(r)$ là các hàm hữu tỉ của $r$, xác định gần $r_1$. Với $Y(t, r) = t^r \sum_k a_k(r) t^k$, mọi hệ số trừ hệ số đầu tiên đều triệt tiêu, nên
$$ t^2 Y_{tt} + t p Y_t + q Y = F(r) \, t^r . $$
Tại một nghiệm kép, $F(r) = (r - r_1)^2$. Lấy đạo hàm theo $r$: vế phải trở thành $2(r - r_1) t^r + (r - r_1)^2 t^r \ln t$, biểu thức này bằng không tại $r = r_1$. Các đạo hàm theo $t$ và theo $r$ giao hoán, nên
$$ \frac{\partial Y}{\partial r}(t, r_1) = y_1(t) \ln t + t^{r_1} \sum_{k \ge 1} a_k'(r_1) \, t^k $$
là một nghiệm. Điều này cho trực tiếp các $b_k = a_k'(r_1)$ của @prop:frob-log-case. @exr:frob-frobenius-paper đi tiếp theo bài báo.

::: check chk:frob-method
1. Tìm ba số hạng đầu của cả hai chuỗi Frobenius của $2 t^2 y'' + t y' - (1 + t) y = 0$ tại $0$.
2. Trường hợp nào của @prop:frob-log-case áp dụng cho $t^2 y'' + t y' - (1 + t^2) y = 0$, và $N$ bằng bao nhiêu?
3. Tại sao chứng minh của @thm:frob-frobenius thất bại với $r_2$ khi $r_1 - r_2$ là một số nguyên dương?
:::

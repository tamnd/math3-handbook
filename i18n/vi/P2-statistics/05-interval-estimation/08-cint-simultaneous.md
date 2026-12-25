---
title: Nhiều khoảng cùng lúc
source: content/P2-statistics/05-interval-estimation/08-cint-simultaneous.md
source_hash: "44e68de3"
translator: agent
reviewed_by: ""
---

Một nghiên cứu hiếm khi chỉ báo cáo một khoảng. Ana có thể so sánh từng cặp trong ba nhãn hiệu pin, một cuộc khảo sát có thể đưa ra một tỉ lệ cho mỗi vùng trong hai mươi vùng, và một mô hình có thể có nhiều tham số. @ex:cint-hundred đã cho thấy trong nhiều khoảng 95 phần trăm, có những khoảng bỏ lỡ. Mục này đưa ra các khoảng cùng đúng với nhau.

Cho $\theta_1, \ldots, \theta_k$ là các tham số, và cho $C_1, \ldots, C_k$ là các tập tính từ cùng một dữ liệu. **Độ phủ đồng thời** của họ tập này là
$$ P_\theta(\theta_1 \in C_1, \ldots, \theta_k \in C_k) , $$
xác suất để mọi tập đều phủ tham số của nó. Họ tập có mức đồng thời $1 - \alpha$ khi xác suất này ít nhất là $1 - \alpha$ với mọi $\theta$. Nếu mỗi tập có mức 0.95 và các tập độc lập, thì độ phủ đồng thời là $0.95^k$: 0.86 với $k = 3$ và 0.36 với $k = 20$.

::: proposition prop:cint-bonferroni (Các khoảng Bonferroni)
Nếu mỗi $C_j$ là một tập tin cậy cho $\theta_j$ với mức $1 - \frac{\alpha}{k}$, thì họ tập có mức đồng thời $1 - \alpha$, bất kể sự phụ thuộc giữa các tập.
:::

::: proof
Họ tập thất bại khi ít nhất một tập bỏ lỡ. Theo cận hợp (@thm:union-bound),
$$ P_\theta\Bigl(\bigcup_{j=1}^k \{\theta_j \notin C_j\}\Bigr) \le \sum_{j=1}^k P_\theta(\theta_j \notin C_j) \le k \cdot \frac\alpha k = \alpha . $$
:::

::: lean prop:cint-bonferroni
:::

S22 đã gặp quy tắc này như một phép hiệu chỉnh cho nhiều kiểm định. Cái giá là độ rộng. Với $k = 3$ khoảng chuẩn, điểm $z_{\alpha/2}$ tăng từ 1.96 lên $z_{0.0083} = 2.39$, và với $k = 20$ lên $z_{0.00125} = 3.02$. Cận này gần chính xác khi các lần bỏ lỡ hiếm khi xảy ra cùng nhau. Khi các tập phụ thuộc mạnh, như trong dải dưới đây, có những họ tập tốt hơn.

## Một dải cho hàm phân phối

Một dải cho $F$ là một họ các khoảng, mỗi khoảng cho một $x$, và có vô hạn khoảng như vậy. Quy tắc Bonferroni không dùng được ở đây. Bất đẳng thức Dvoretzky, Kiefer và Wolfowitz (@thm:desc-dkw) cho ngay dải này: với $\varepsilon = \sqrt{\frac{\ln(2/\alpha)}{2n}}$,
$$ P\bigl( F_n(x) - \varepsilon \le F(x) \le F_n(x) + \varepsilon \text{ với mọi } x \bigr) \ge 1 - \alpha . $$
Vậy dải $F_n \pm \varepsilon$ có mức đồng thời $1 - \alpha$ cho toàn bộ hàm $F$. Với $n = 100$ và $\alpha = 0.05$, $\varepsilon = 0.136$. Một khoảng Wald theo từng điểm cho một giá trị $F(x)$ gần $\frac12$ có nửa độ rộng khoảng $1.96 \cdot 0.05 = 0.098$. Dải chỉ rộng hơn 40 phần trăm, và nó phủ mọi $x$ cùng lúc.

## Một miền cho hai tham số

Với một mẫu chuẩn, các khoảng cho $\mu$ và $\sigma$ dùng cùng một dữ liệu, nên hai phát biểu không độc lập. Một miền tin cậy đồng thời cho $(\mu, \sigma)$ có thể dùng tính độc lập của $\bar X_n$ và $S_n^2$ (@thm:sdist-normal-sample).

::: example ex:cint-region (Một miền cho dữ liệu giấc ngủ)
Đặt $c = \sqrt{0.95} = 0.9747$ và $a = 1 - c = 0.0253$. Xét tập $R$ gồm các $(\mu, \sigma)$ với
$$ \frac{(n-1) S_n^2}{\chi^2_{n-1, a/2}} \le \sigma^2 \le \frac{(n-1) S_n^2}{\chi^2_{n-1, 1-a/2}} \quad \text{và} \quad \lvert \bar X_n - \mu \rvert \le z_{a/2} \frac{\sigma}{\sqrt n} . $$
Điều kiện thứ nhất là một biến cố về $S_n^2$ với xác suất $c$. Điều kiện thứ hai là một biến cố về $\bar X_n$ với xác suất $c$, vì ở đó $\sigma$ là giá trị thật. Hai biến cố độc lập, nên $P(R \ni (\mu, \sigma)) = c^2 = 0.95$ một cách chính xác.

Với các hiệu số giấc ngủ, $z_{a/2} = 2.236$ và điều kiện thứ nhất cho $0.805 \le \sigma \le 2.472$. Với mỗi $\sigma$, điều kiện thứ hai cho $\mu \in 1.58 \pm 0.707\sigma$. Vậy $R$ là một hình thang: tại $\sigma = 0.805$, $\mu$ chạy từ 1.01 đến 2.15, và tại $\sigma = 2.472$ từ $-0.17$ đến 3.33 (@fig:cint-region).

Quy tắc Bonferroni cho một miền khác: khoảng $t$ 97.5 phần trăm $[0.54, 2.62]$ cho $\mu$ và khoảng 97.5 phần trăm $[0.805, 2.477]$ cho $\sigma$, một hình chữ nhật có mức đồng thời ít nhất 0.95.
:::

::: figure fig:cint-region {fig=p2-cint-region width=1}
Hai miền tin cậy 95 phần trăm cho $(\mu, \sigma)$ từ các hiệu số giấc ngủ. Hình thang (màu nhấn) là miền chính xác của @ex:cint-region: các giá trị nhỏ của $\sigma$ đi cùng một phạm vi hẹp của $\mu$. Hình chữ nhật (nét đứt) là tích của hai khoảng 97.5 phần trăm, có mức ít nhất 0.95 theo quy tắc Bonferroni. Điểm đánh dấu giá trị ước lượng $(1.58, 1.23)$.
:::

Hình thang cho thấy điều mà hình chữ nhật che giấu: dữ liệu chỉ cho phép một trung bình xa 1.58 khi đi cùng một $\sigma$ lớn. Chương 6 dựng những miền như vậy từ các kiểm định, và tính đối ngẫu giữa kiểm định và tập tin cậy làm cho bước chuyển từ cái này sang cái kia trở thành thường quy.

::: pitfall pit:cint-selected (Các khoảng được chọn sau khi nhìn dữ liệu)
Nếu một nghiên cứu tính hai mươi khoảng và chỉ báo cáo khoảng nằm xa số không nhất, thì mức được nêu của nó sai. Khoảng được báo cáo đã được chọn vì nó cực đoan, và độ phủ của nó thấp hơn 95 phần trăm nhiều. Quy tắc Bonferroni chỉ bảo vệ chống lại điều này khi $k$ đếm mọi khoảng đã được tính, không chỉ những khoảng có trong báo cáo.
:::

::: check chk:cint-simultaneous
1. Một báo cáo đưa ra các khoảng 95 phần trăm cho 12 tham số độc lập. Xác suất để tất cả chúng đều phủ là bao nhiêu?
2. Theo quy tắc Bonferroni, mỗi khoảng trong 12 khoảng phải có mức bao nhiêu để có mức đồng thời 0.95, và mỗi khoảng dùng điểm chuẩn nào?
3. Hãy đưa ra độ rộng $2\varepsilon$ của dải DKW 90 phần trăm với $n = 400$.
:::

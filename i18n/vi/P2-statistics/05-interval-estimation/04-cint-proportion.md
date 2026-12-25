---
title: Một tỉ lệ
source: content/P2-statistics/05-interval-estimation/04-cint-proportion.md
source_hash: "55fd265f"
translator: agent
reviewed_by: ""
---

Cho $X$ có phân phối nhị thức với $n$ phép thử và xác suất thành công $p$ (@def:binomial), và cho $\hat p = \frac Xn$. Dữ liệu rời rạc, nên không có khoảng nào cho $p$ có mức chính xác $1 - \alpha$ với mọi $p$. Mục này đưa ra ba khoảng và so sánh độ phủ của chúng.

## Khoảng Wald

Giá trị ước lượng $\hat p$ có phương sai $\frac{p(1-p)}{n}$. Ta đặt $\hat p$ vào chỗ của $p$ trong [[standard-error|sai số chuẩn]], và dùng xấp xỉ chuẩn của @thm:clt:
$$ \hat p \pm z_{\alpha/2} \sqrt{\frac{\hat p (1 - \hat p)}{n}} . $$
Đây là **khoảng Wald** cho $p$. Nó là khoảng của P1 và S22, và @sec:cint-wald cho cùng dạng này với mọi mô hình.

::: example ex:cint-seeds (Hạt giống của Minh)
Minh thấy 7 hạt nảy mầm trong 20 hạt (@ex:mle-seeds), nên $\hat p = 0.35$. Sai số chuẩn là $\sqrt{0.35 \cdot 0.65 / 20} = 0.107$, và khoảng Wald 95 phần trăm là $0.35 \pm 0.209 = [0.141, 0.559]$.
:::

Khoảng Wald có hai khuyết điểm. Nếu $X = 0$ hoặc $X = n$, sai số chuẩn bằng 0 và khoảng chỉ là một điểm $\hat p$. Và độ phủ của nó thường thấp hơn $1 - \alpha$ rất nhiều. @fig:cint-coverage tính chính xác độ phủ này với $n = 30$. Tại $p = 0.1$, khoảng 95 phần trăm phủ với xác suất 0.809, và tại $p = 0.01$ với xác suất 0.260. Brown, Cai và DasGupta đã chỉ ra rằng độ phủ kém vẫn còn khi $n$ lớn, theo một kiểu thất thường [@brown2001].

## Khoảng Wilson

Khuyết điểm nằm ở sai số chuẩn được ước lượng. Ta giữ sai số chuẩn thật, và gom các giá trị của $p$ mà dữ liệu không bác bỏ.

::: definition def:cint-wilson (Khoảng điểm Wilson)
**Khoảng điểm Wilson** với mức $1 - \alpha$ là tập
$$ \Bigl\{ p \in [0, 1] : \lvert \hat p - p \rvert \le z_{\alpha/2} \sqrt{\frac{p(1-p)}{n}} \Bigr\} . $$
:::

::: lean def:cint-wilson
:::

Tập này xấp xỉ là một khoảng $1 - \alpha$: với mỗi $p$ cố định, $\frac{\hat p - p}{\sqrt{p(1-p)/n}}$ hội tụ theo phân phối tới $\mathcal N(0, 1)$. Khác với đại lượng trục Wald, đại lượng trục này không cần giá trị ước lượng nào.

::: proposition prop:cint-wilson-solves (Các giới hạn Wilson)
Viết $z = z_{\alpha/2}$. Khoảng Wilson là khoảng có tâm và nửa độ rộng
$$ c = \frac{\hat p + \frac{z^2}{2n}}{1 + \frac{z^2}{n}}, \qquad h = \frac{z}{1 + \frac{z^2}{n}} \sqrt{\frac{\hat p (1 - \hat p)}{n} + \frac{z^2}{4n^2}} . $$
Nó nằm trong $[0, 1]$, và nó không bao giờ chỉ là một điểm.
:::

::: proof
Cả hai vế của bất đẳng thức đều không âm, nên nó tương đương với bình phương của nó, $(\hat p - p)^2 \le \frac{z^2}{n} p (1 - p)$. Khai triển ra, điều này là
$$ q(p) = \Bigl(1 + \frac{z^2}{n}\Bigr) p^2 - \Bigl(2\hat p + \frac{z^2}{n}\Bigr) p + \hat p^2 \le 0 . $$
Tam thức bậc hai $q$ có bề lõm hướng lên, nên tập là khoảng nằm giữa hai nghiệm của nó, và theo công thức nghiệm, hai nghiệm này là $c \pm h$. Một phép tính ngắn cho biệt thức $\frac{4z^2}{n}\bigl(\hat p(1 - \hat p) + \frac{z^2}{4n}\bigr) > 0$, nên hai nghiệm khác nhau. Cuối cùng, $q(0) = \hat p^2 \ge 0$ và $q(1) = (1 - \hat p)^2 \ge 0$, và đỉnh nằm tại $c \in (0, 1)$, nên cả hai nghiệm nằm trong $[0, 1]$.
:::

::: lean prop:cint-wilson-solves
:::

Tâm $c$ là $\hat p$ bị kéo về phía $\frac12$. Với hạt giống của Minh, $z^2 = 3.841$, nên $c = \frac{0.35 + 0.096}{1.192} = 0.374$, và khoảng là $[0.181, 0.567]$ (@fig:cint-wilson). Với $X = 0$ trong $n = 10$ phép thử, khoảng là $[0, 0.278]$, trong khi khoảng Wald là $\{0\}$.

::: figure fig:cint-wilson {fig=p2-cint-wilson width=1}
Tam thức bậc hai $q(p) = (\hat p - p)^2 - \frac{z^2}{n} p (1 - p)$ cho hạt giống của Minh, $\hat p = 0.35$, $n = 20$, $z = 1.96$. Nó âm giữa hai nghiệm 0.181 và 0.567, tức khoảng Wilson. Khoảng Wald $[0.141, 0.559]$ được đánh dấu bên dưới để so sánh.
:::

Agresti và Coull nhận thấy một quy tắc đơn giản hoạt động gần giống khoảng 95 phần trăm của Wilson: thêm hai lần thành công và hai lần thất bại, rồi dùng công thức Wald [@agresti1998]. Với hạt giống của Minh, quy tắc này cho $\tilde p = \frac{9}{24} = 0.375$ và $[0.181, 0.569]$.

## Khoảng Clopper-Pearson

Khoảng thứ ba chính xác theo nghĩa độ phủ của nó ít nhất là $1 - \alpha$ với mọi $p$. Nó dùng chính phân phối nhị thức thay cho xấp xỉ chuẩn.

::: definition def:cint-clopper-pearson (Khoảng Clopper-Pearson)
Cho $x$ là số đếm quan sát được. Giới hạn dưới $p_L(x)$ bằng 0 nếu $x = 0$, và trong trường hợp còn lại là nghiệm $p$ của $P_p(X \ge x) = \frac\alpha2$. Giới hạn trên $p_U(x)$ bằng 1 nếu $x = n$, và trong trường hợp còn lại là nghiệm của $P_p(X \le x) = \frac\alpha2$. **Khoảng Clopper-Pearson** là $[p_L(x), p_U(x)]$.
:::

::: lean def:cint-clopper-pearson
:::

Như vậy $p_L$ là $p$ nhỏ nhất mà dưới nó một số đếm lớn bằng $x$ vẫn chưa quá hiếm, và $p_U$ cũng vậy ở phía bên kia (@fig:cint-clopper). Các nghiệm tồn tại và duy nhất, theo phần 1 của chứng minh dưới đây. Để tính toán, @prop:desc-order-statistic-cdf với các biến đều cho $P_p(X \ge k) = P(U_{(k)} \le p)$, trong đó $U_{(k)}$ có phân phối beta với các tham số $k$ và $n - k + 1$. Vậy $p_L(x)$ là phân vị $\frac\alpha2$ của phân phối beta đó, và hàm beta không đầy đủ của Chương 2 tính được nó.

::: theorem thm:cint-clopper-pearson-coverage (Độ phủ Clopper-Pearson)
Với mọi $p \in [0, 1]$, $P_p\bigl(p_L(X) \le p \le p_U(X)\bigr) \ge 1 - \alpha$.
:::

::: proof
1. Cho $1 \le k \le n$ và $g_k(p) = P_p(X \ge k)$. Lấy các biến đều độc lập $U_1, \ldots, U_n$ trên $(0, 1)$. Khi đó $X_p = \#\{i : U_i \le p\}$ có phân phối nhị thức với các tham số $n$ và $p$, và $X_p \le X_{p'}$ khi $p < p'$. Vậy $g_k(p) \le g_k(p')$; bất đẳng thức là ngặt, vì $X_p < k \le X_{p'}$ khi $U_1, \ldots, U_k$ rơi vào $(p, p']$ và các biến còn lại lớn hơn $p'$. Ngoài ra $g_k$ là một đa thức, $g_k(0) = 0$ và $g_k(1) = 1$. Vậy $g_k(p) = \frac\alpha2$ có đúng một nghiệm.
2. Giới hạn $p_L(k)$ không giảm theo $k$. Thật vậy, $g_{k+1} \le g_k$, nên $g_{k+1}(p_L(k)) \le \frac\alpha2$, và vì $g_{k+1}$ tăng nên $p_L(k+1) \ge p_L(k)$.
3. Cố định $p$. Theo phần 2, tập các $k$ với $p_L(k) > p$ hoặc rỗng hoặc là $\{k^*, \ldots, n\}$ với một $k^* \ge 1$ nào đó. Trong trường hợp thứ hai, $g_{k^*}(p) < g_{k^*}(p_L(k^*)) = \frac\alpha2$, nên
$$ P_p\bigl(p_L(X) > p\bigr) = P_p(X \ge k^*) = g_{k^*}(p) < \frac\alpha2 . $$
Trong trường hợp thứ nhất, xác suất này bằng 0. Cùng lập luận đó với $P_p(X \le k)$, hàm giảm theo $p$, cho $P_p(p_U(X) < p) \le \frac\alpha2$. Theo cận hợp (@thm:union-bound), khoảng bỏ lỡ $p$ với xác suất nhiều nhất là $\alpha$.
:::

::: lean thm:cint-clopper-pearson-coverage
:::

Với hạt giống của Minh, khoảng là $[0.154, 0.592]$, rộng hơn hai khoảng kia. Với 0 trên 10, khoảng là $[0, 0.3085]$, vì $(1 - p)^{10} = 0.025$ tại $p = 0.3085$.

::: figure fig:cint-clopper {fig=p2-cint-clopper width=1}
Hai phân phối nhị thức xác định các giới hạn Clopper-Pearson cho 7 trên 20. Trái: dưới $p = 0.154$, xác suất được 7 hoặc nhiều hơn là 0.025 (phần tô đậm). Phải: dưới $p = 0.592$, xác suất được 7 hoặc ít hơn là 0.025.
:::

## Độ phủ chính xác

Với một $p$ cố định, độ phủ của bất kỳ khoảng nào trong các khoảng này là một tổng hữu hạn: khoảng chỉ phụ thuộc vào dữ liệu qua $X$.

::: algorithm alg:cint-coverage (Độ phủ chính xác của một khoảng cho một tỉ lệ)
Đầu vào: một phương pháp ánh xạ một số đếm $k$ thành một khoảng $C(k)$, số phép thử $n$, và $p \in (0, 1)$. Đầu ra: $\gamma(p) = P_p(p \in C(X))$.

1. Đặt $\gamma = 0$ và $\pi = (1 - p)^n$, xác suất của $X = 0$.
2. Với $k = 0, 1, \ldots, n$: nếu $p \in C(k)$, cộng $\pi$ vào $\gamma$. Sau đó nhân $\pi$ với $\frac{n - k}{k + 1} \cdot \frac{p}{1 - p}$, và ta được xác suất của $X = k + 1$.
3. Trả về $\gamma$.
:::

Hàm Go `Coverage` của `examples/P2/interval` thực hiện các bước này.

```go file=examples/P2/interval/interval.go region=coverage
c := 0.0
pk := math.Pow(1-p, float64(n)) // P(X = 0)
for k := 0; k <= n; k++ {
    if m(k, n, alpha).Contains(p) {
        c += pk
    }
    pk *= float64(n-k) / float64(k+1) * p / (1 - p)
}
```

::: figure fig:cint-coverage {fig=p2-cint-coverage width=1}
Độ phủ chính xác của ba khoảng 95 phần trăm cho $p$ với $n = 30$, tính bằng @alg:cint-coverage tại 981 giá trị của $p$. Khoảng Wald (màu nhấn) tụt xa dưới 0.95 ở gần hai đầu, xuống dưới đáy trục tại 0.7. Khoảng Wilson (màu đậm) ở gần 0.95. Khoảng Clopper-Pearson (màu nhạt) luôn trên 0.95, với giá trị nhỏ nhất 0.954.
:::

Các đường cong độ phủ nhảy, vì $p \in C(k)$ thay đổi với một $k$ nào đó khi $p$ vượt qua một giới hạn. Trên $p \in [0.01, 0.99]$, độ phủ trung bình là 0.889 với khoảng Wald, 0.953 với khoảng của Wilson và 0.973 với khoảng của Clopper-Pearson. Khoảng chính xác trả giá cho sự bảo đảm của nó bằng độ rộng thêm.

::: pitfall pit:cint-wald-proportion (Khoảng Wald cho một tỉ lệ)
Đừng dùng $\hat p \pm z_{\alpha/2} \sqrt{\hat p (1 - \hat p)/n}$ khi $n$ nhỏ hoặc khi $p$ gần 0 hay 1. Với 0 lần thành công, nó chỉ cho một điểm 0. Một quy tắc thông dụng đòi $n\hat p \ge 5$ và $n(1 - \hat p) \ge 5$, nhưng độ phủ có thể kém ngay cả khi đó: với $n = 30$ và $p = 0.35$, nó là 0.911. Khoảng Wilson chỉ tốn thêm một dòng.
:::

::: check chk:cint-proportion
1. Hãy đưa ra các khoảng Wald và Wilson 95 phần trăm cho 15 lần thành công trong 50 phép thử.
2. Chứng minh rằng tâm Wilson $c$ nằm giữa $\hat p$ và $\frac12$.
3. Viết phương trình cho giới hạn Clopper-Pearson trên khi $x = 0$, và giải nó với $n = 20$ và $\alpha = 0.05$.
:::

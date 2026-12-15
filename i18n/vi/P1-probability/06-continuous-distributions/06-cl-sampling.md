---
title: Lấy mẫu
source: content/P1-probability/06-continuous-distributions/06-cl-sampling.md
source_hash: "3606a9bb"
translator: agent
reviewed_by: ""
---

Một tổng đài hỗ trợ bị quá tải thường xuyên đến mức nào? Một chương trình có thể mô phỏng tổng đài nhiều lần. Để làm vậy, nó cần các mẫu từ các phân phối của chương này. Máy tính tạo ra những con số hành xử như các mẫu độc lập của $\operatorname{Unif}(0, 1)$, và Chương 13 nghiên cứu cách nó làm điều đó. Ở đây ta hỏi một câu đơn giản hơn: làm thế nào biến các số ngẫu nhiên đều thành các mẫu của một phân phối cho trước?

## Phương pháp nghịch đảo

Phép biến đổi phân vị của Chương 3 trả lời câu hỏi này cho mọi phân phối. Nếu $F$ là một hàm phân phối và $U \sim \operatorname{Unif}(0, 1)$ thì $F^{-1}(U)$ có hàm phân phối $F$ (@thm:quantile-transform). Khi $F$ liên tục và tăng ngặt trên một khoảng $(c, d)$, với $F = 0$ ở bên trái và $F = 1$ ở bên phải, hàm phân vị $F^{-1}$ trên $(0, 1)$ chính là [[inverse-function]] thông thường của $F$ trên $(c, d)$. Vậy một phân phối dễ lấy mẫu khi phương trình $F(x) = u$ có nghiệm cho bởi một công thức.

| phân phối | $F(x)$ | mẫu $F^{-1}(U)$ |
|---|---|---|
| $\operatorname{Unif}(a, b)$ | $(x - a)/(b - a)$ | $a + (b - a) U$ |
| $\operatorname{Exp}(\lambda)$ | $1 - e^{-\lambda x}$ | $-\ln(1 - U)/\lambda$ |
| $\operatorname{Cauchy}(x_0, \gamma)$ | $\frac12 + \frac1\pi \arctan\big( (x - x_0)/\gamma \big)$ | $x_0 + \gamma \tan\big( \pi (U - \frac12) \big)$ |
| $\operatorname{Beta}(\alpha, 1)$ | $x^\alpha$ | $U^{1/\alpha}$ |
| $\mathcal{N}(0, 1)$ | $\Phi(x)$ | $\Phi^{-1}(U)$, bằng một chương trình |

Mẫu của phân phối mũ cũng có thể viết là $-\ln(U)/\lambda$, vì $1 - U$ có cùng phân phối với $U$ (@prop:cl-uniform-facts). Đây là dạng trong @ex:rv-exponential-from-uniform. Mẫu Cauchy chính là ngọn hải đăng của @prop:cl-cauchy-tangent, với góc $\pi(U - \frac12)$.

::: example ex:cl-sample-exponential (Ví dụ mẫu: ba thời gian chờ)
Một chương trình rút được các số ngẫu nhiên đều $0.12$, $0.65$ và $0.97$. Biến chúng thành các mẫu của $\operatorname{Exp}(2)$ và của phân phối Cauchy tiêu chuẩn.

Với $-\ln(1 - u)/2$ ta được $-\ln(0.88)/2 \approx 0.064$, $-\ln(0.35)/2 \approx 0.525$ và $-\ln(0.03)/2 \approx 1.753$. Với $\tan(\pi(u - \frac12))$ ta được $\tan(-0.38\pi) \approx -2.53$, $\tan(0.15\pi) \approx 0.51$ và $\tan(0.47\pi) \approx 10.58$. Ánh xạ $F^{-1}$ tăng, nên thứ tự của các mẫu chính là thứ tự của các số ngẫu nhiên đều.
:::

## Phân phối chuẩn bằng phương pháp nghịch đảo

Với phân phối chuẩn, không có công thức cho $\Phi^{-1}$, nhưng một chương trình có thể giải $\Phi(x) = u$ bằng phương pháp số. Vì $\Phi$ liên tục và tăng ngặt nên phương pháp chia đôi dùng được. Bắt đầu với một khoảng $[\ell, r]$ có $\Phi(\ell) < u < \Phi(r)$. Xét trung điểm $m$, giữ lại nửa khoảng nơi xảy ra sự đổi dấu, và lặp lại. Hàm `Quantile` của gói `examples/P1/normalcdf` làm việc này với giá trị tham chiếu của @eq:cl-phi-erf.

```go file=examples/P1/normalcdf/normalcdf.go region=quantile
lo, hi := -40.0, 40.0 // PhiErf(lo) < p < PhiErf(hi)
for i := 0; i < 100; i++ {
    mid := (lo + hi) / 2
    if PhiErf(mid) < p {
        lo = mid
    } else {
        hi = mid
    }
}
return (lo + hi) / 2
```

Sau 100 lần chia đôi, khoảng có độ dài $80 / 2^{100}$, nhỏ hơn rất nhiều so với độ chính xác của một `float64`, nên kết quả chỉ bị giới hạn bởi độ chính xác của `PhiErf`. Chẳng hạn, `Quantile(0.975)` trả về $1.959963984540054$, con số $1.96$ quen thuộc của @sec:cl-normal. Hàm `Normal` của gói áp dụng `Quantile` cho một số ngẫu nhiên đều. Mọi phân phối chuẩn đều suy ra từ phân phối chuẩn tắc: $\mu + \sigma Z \sim \mathcal{N}(\mu, \sigma^2)$ theo @thm:normal-affine.

Phương pháp chia đôi chậm, vì mỗi mẫu cần 100 lần tính hàm sai số. Các thư viện thực tế dùng những phương pháp nhanh hơn. Năm 1958, George Box và Mervin Muller tìm ra một cách biến hai số ngẫu nhiên đều độc lập $U_1$ và $U_2$ thành hai số chuẩn tắc độc lập [@box1958]:
$$ Z_1 = \sqrt{-2 \ln U_1} \, \cos(2\pi U_2) , \qquad Z_2 = \sqrt{-2 \ln U_1} \, \sin(2\pi U_2) . $$
Ý tưởng là bài phi tiêu của @ex:cl-dart, đọc theo chiều ngược lại. Bình phương khoảng cách $R^2 = Z_1^2 + Z_2^2$ phải có phân phối $\operatorname{Exp}(\frac12)$, và $-2 \ln U_1$ là một mẫu của phân phối này. Góc của điểm phải có phân phối đều, và $2\pi U_2$ có phân phối đều. Chứng minh rằng $Z_1$ và $Z_2$ độc lập và có phân phối chuẩn cần phép đổi biến cho mật độ đồng thời của Chương 7. Chương 13 trình bày chứng minh đó.

## Tổng và các phép biến đổi khác

Một số phân phối dễ lấy mẫu nhờ mối liên hệ của chúng với các phân phối khác.

- $\operatorname{Gamma}(r, \lambda)$ với $r$ nguyên: tổng của $r$ mẫu $\operatorname{Exp}(\lambda)$ độc lập, tức là $-\ln(U_1 U_2 \cdots U_r)/\lambda$ (Chương 7 chứng minh phân phối của tổng).
- $\chi^2(k)$: tổng bình phương của $k$ mẫu chuẩn tắc độc lập, như trong @fig:cl-chi-squared.
- Phân phối lôga chuẩn: $e^{\mu + \sigma Z}$ với một mẫu chuẩn tắc $Z$.
- $\operatorname{Beta}(k, n + 1 - k)$: số nhỏ thứ $k$ trong $n$ mẫu đều độc lập (@exr:cl-beta-order-statistics).

Với các phân phối khác, một phương pháp gọi là phương pháp loại bỏ rút các điểm nằm dưới một mật độ đơn giản nằm trên mật độ cần lấy mẫu, và giữ lại các điểm nằm dưới mật độ cần lấy mẫu. Luc Devroye (1986) tập hợp các phương pháp như vậy cho hàng trăm phân phối [@devroye1986], và Chương 13 chứng minh rằng phương pháp loại bỏ là đúng.

Một phản ví dụ: một mật độ chỉ biết sai khác một hằng số thì khó lấy mẫu bằng các phương pháp này. Chương 13 xử lý các phân phối như vậy bằng xích Markov.

::: pitfall pit:cl-log-zero (Lôgarit của số không)
Nhiều bộ sinh trả về các số trong $[0, 1)$, nên $U = 0$ có thể xảy ra, với một xác suất nhỏ. Khi đó $-\ln(U)/\lambda$ bằng $+\infty$, và chương trình bị lỗi hoặc trả về một giá trị sai. Hãy dùng $-\ln(1 - U)/\lambda$, an toàn trên $[0, 1)$, hoặc rút lại khi $U = 0$, như hàm `Normal` làm.
:::

::: check chk:cl-sampling
1. Cho một công thức biến một số ngẫu nhiên đều $U$ thành một mẫu của $\operatorname{Unif}(-1, 3)$, và một công thức biến nó thành một mẫu của $\operatorname{Exp}(\frac12)$.
2. Mật độ $2x$ trên $[0, 1]$ là $\operatorname{Beta}(2, 1)$. Tìm một công thức lấy mẫu của nó, và mẫu ứng với $U = 0.25$.
3. Giải thích cách lấy mẫu $\mathcal{N}(10, 9)$ từ hàm `Normal`.
:::

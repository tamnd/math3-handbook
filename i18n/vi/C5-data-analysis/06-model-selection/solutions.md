---
title: "Lời giải"
source: content/C5-data-analysis/06-model-selection/solutions.md
source_hash: "a3a0172f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:msel-opening
1. Lớn hơn. Trung bình là phép khớp bậc 0, và các cột của nó nằm trong số các cột của đường thẳng, nên đường thẳng có sai số huấn luyện không vượt quá sai số huấn luyện của trung bình.
2. Phép khớp bình phương tối thiểu bậc 11 cũng là một đa thức bậc không quá 12. Phép khớp bậc 12 cực tiểu hóa RSS trên một tập chứa nó.
3. Không. Trên 332 xe kiểm tra có không quá 200 mã lực, bậc 2 có sai số kiểm tra 19.6 còn bậc 12 có 1786. Đường cong bậc 12 cũng dao động giữa các xe huấn luyện.
:::

::: answer chk:msel-bias-variance
1. Độ chệch là $-f(x_0)$ và phương sai là 0.
2. $\sigma^2 p / n$, vì phương sai tại $x_i$ là $\sigma^2 \lVert s(x_i) \rVert^2$. Ở đây $s(x_i)$ là hàng $i$ của ma trận mũ $H$, và $\sum_i \lVert s(x_i) \rVert^2 = \operatorname{tr}(H^{\mathsf T} H) = \operatorname{tr} H = p$.
3. Với $k = n$ tập $N_n(x_0)$ chứa mọi hàng, nên phép khớp bằng $\bar y$ tại mọi điểm, tức là bình phương tối thiểu trên cột hằng.
:::

::: answer chk:msel-optimism
1. Sai số huấn luyện bằng 0, $S = I$ có vết $n$, và độ lạc quan là $2\sigma^2$: sai số trong mẫu là $E(y^0_i - y_i)^2 = 2\sigma^2$.
2. Tập các hệ số khác không phụ thuộc vào $y$, nên lasso không phải là $Sy$ với một $S$ cố định. Do đó @prop:msel-smoother-optimism không áp dụng được. @exr:msel-stein chỉ ra rằng với $X = I$ phép đếm vẫn đúng theo trung bình.
3. Không chỉ vì lý do đó. Một đơn vị của $\operatorname{tr} S$ cộng thêm $2\hat\sigma^2/n = 0.00069$ vào $C_p$, và nhiễu của $C_p$ giữa hai mô hình tương tự lớn hơn 0.001.
:::

::: answer chk:msel-criteria
1. Với AIC, $-2\ell$ phải giảm nhiều hơn 2. Với BIC, nhiều hơn $\log 100 = 4.61$.
2. Mọi số hạng khác của @eq:msel-gauss-loglik đều như nhau với mọi mô hình trên cùng các hàng. Vậy một mô hình thắng nhờ RSS của nó chỉ qua $n \log \operatorname{RSS}$, và điều quan trọng là tỉ số của các giá trị RSS, chứ không phải hiệu của chúng.
3. Không. Các hàm mật độ của $\log \text{mpg}$ và của mpg khác nhau một thừa số Jacobi $1/\text{mpg}$, nên hai hàm log hợp lý nằm trên các thang khác nhau. Hãy cộng $2\sum_i \log y_i$ vào AIC của mô hình cho $\log \text{mpg}$ trước khi so sánh.
:::

::: answer chk:msel-cv
1. $9 \cdot 100 = 900$ hàng.
2. $\operatorname{tr}(H)/n = p/n$.
3. Các trung bình và thang đo dùng các phép đo của mọi hàng tham gia vào phép chuẩn hóa. Nếu các hàng để riêng tham gia, phép khớp của một phần phụ thuộc vào chúng, một dạng nhẹ của @pit:msel-select-outside.
:::

::: answer chk:msel-pitfalls
1. 120 mẫu rượu vang để riêng của phần thứ nhất.
2. Bên trong mỗi phần, các đặc trưng được chọn là nhiễu đối với các hàng để riêng, bất kể $m$ bằng bao nhiêu. Nhãn của các hàng để riêng độc lập với mọi thứ mà quy tắc đã thấy.
3. Mỗi phần ngoài chạy $10 \cdot 20 = 200$ phép khớp và một lần khớp lại, nên tổng cộng $5 \cdot 201 = 1005$ phép khớp. Việc chọn mô hình cuối cùng trên mọi hàng cần thêm 201 phép khớp nữa.
:::

::: answer chk:msel-bootstrap
1. Khoảng $50(1 - 0.364) = 31.8$ xe phân biệt.
2. Trong ước lượng đơn thuần, một hàng có trong mẫu là láng giềng gần nhất của chính nó, nên mất mát của nó bằng 0, và khoảng 63 phần trăm các hàng có điểm 0. Trong $\widehat{\operatorname{Err}}^{(1)}$ mỗi hàng được dự đoán từ các mẫu không chứa nó, nên nó không bao giờ tự dự đoán chính mình.
3. Không. Sai số huấn luyện bằng 0, nên $\widehat{\operatorname{Err}}^{(.632)} = 0.632\,\widehat{\operatorname{Err}}^{(1)}$, trong khi một ước lượng trung thực cho phép khớp này gần $\widehat{\operatorname{Err}}^{(1)}$ hoặc lớn hơn. Bộ ước lượng .632 quá nhỏ khi phép khớp quá khớp mạnh.
:::

## Bài tập

::: solution exr:msel-mean-model
Sai số huấn luyện là $\frac1n\sum_i (y_i - \bar y)^2 = \frac{n-1}{n} s^2$. Với một $Y^0$ mới độc lập với dữ liệu, $Y^0 - \bar y$ có trung bình 0 và phương sai $\tau^2 + \tau^2/n$. Vậy sai số kiểm tra kỳ vọng là $\tau^2(1 + 1/n)$, còn sai số huấn luyện kỳ vọng là $\tau^2 (n-1)/n$.
:::

::: solution exr:msel-df-ls
$\operatorname{tr} H = \operatorname{tr}\big((X^{\mathsf T} X)^{-1} X^{\mathsf T} X\big) = \operatorname{tr} I_p = p$, theo $\operatorname{tr}(AB) = \operatorname{tr}(BA)$. Độ lạc quan là $2 \cdot 20 \cdot 3 / 50 = 2.4$.
:::

::: solution exr:msel-left-out
Mỗi lần rút trong $n$ lần rút bỏ qua hàng đó với xác suất $1 - 1/n$, nên hàng bị bỏ ra với xác suất $(1 - 1/n)^n$. Với $n = 50$ xác suất này là 0.364, và một mẫu bỏ ra khoảng $50 \cdot 0.364 = 18.2$ xe.
:::

::: solution exr:msel-bias-variance-random
Lấy điều kiện theo $X^0 = x$. Khi đó @thm:msel-bias-variance áp dụng được với $x_0 = x$, vì $X^0$ độc lập với dữ liệu huấn luyện và với $\varepsilon^0$. Sai số có điều kiện là $\sigma^2 + b(x)^2 + v(x)$. Lấy trung bình theo $X^0$. Với $X^0$ phân phối đều trên 201 điểm, trung bình này là trung bình cộng trên các điểm.
:::

::: solution exr:msel-knn-weights
Phép khớp tuyến tính với $s_j = w_j$ trên $N_k(x_0)$, nên phương sai của nó là $\sigma^2 \sum_j w_j^2$ theo @eq:msel-smoother-bv. Theo bất đẳng thức Cauchy-Schwarz, $1 = (\sum_j w_j)^2 \le k \sum_j w_j^2$, với dấu bằng xảy ra khi và chỉ khi mọi $w_j$ bằng nhau. Vậy phương sai nhỏ nhất là $\sigma^2/k$.
:::

::: solution exr:msel-correlated
Bây giờ $\operatorname{Cov}(\hat y_i, y_i) = \sum_j S_{ij} \Sigma_{ji} = (S\Sigma)_{ii}$. Chứng minh của @thm:msel-optimism chỉ dùng $E\varepsilon_i = 0$ và tính độc lập của $y^0$ với $y$, và nó vẫn đúng với $\operatorname{Var}\varepsilon_i = \Sigma_{ii}$ thay cho $\sigma^2$. Vậy $\omega = 2\operatorname{tr}(S\Sigma)/n$. Nếu hai hàng có chung nhiễu, $\Sigma_{ij} = \sigma^2$ với cặp đó, và độ lạc quan tăng thêm $2\sigma^2 (S_{ij} + S_{ji})/n$. Một phép khớp dự đoán một hàng từ hàng song sinh của nó trông tốt hơn thực tế trên dữ liệu huấn luyện.
:::

::: solution exr:msel-distinct-once
1. Số lần rút lấy hàng đó có phân phối nhị thức với $n$ phép thử và xác suất $1/n$. Vậy nó bằng 1 với xác suất $n \cdot \frac1n (1 - 1/n)^{n-1} = (1 - 1/n)^{n-1}$. Giá trị này bằng $(1 - 1/n)^n / (1 - 1/n) \to e^{-1}$.
2. Trung bình nhân của $n + 1$ số đó là $(1 - 1/n)^{n/(n+1)}$, và trung bình cộng của chúng là $\frac{1 + n - 1}{n + 1} = \frac{n}{n+1} = 1 - \frac{1}{n+1}$. Vậy $(1 - 1/n)^{n/(n+1)} \le 1 - 1/(n+1)$, và nâng lên lũy thừa $n + 1$ ta được $(1 - 1/n)^n \le (1 - 1/(n+1))^{n+1}$.
:::

::: solution exr:msel-gcv-ls
Với bình phương tối thiểu $S = H$ và $\operatorname{tr} H = p$, nên $\operatorname{GCV} = \frac{\operatorname{RSS}/n}{(1 - p/n)^2}$. Khi $p/n$ nhỏ, $(1 - p/n)^{-2} \approx 1 + 2p/n$, và $\operatorname{GCV} \approx \frac{\operatorname{RSS}}{n} + \frac{2p}{n} \cdot \frac{\operatorname{RSS}}{n}$. Đây là $C_p$ với $\hat\sigma^2 = \operatorname{RSS}/n$.
:::

::: solution exr:msel-knn-shortcut
Hàng $x_i$ là một trong $k$ điểm của $N_k(x_i)$, với trọng số $1/k$, nên $S_{ii} = 1/k$. Khi đó $\hat y_i = y_i/k + \frac{k-1}{k} m_i$, và
$$ \frac{y_i - \hat y_i}{1 - 1/k} = \frac{\frac{k-1}{k}(y_i - m_i)}{\frac{k-1}{k}} = y_i - m_i . $$
Phép khớp bỏ một của $k$ láng giềng gần nhất tại $x_i$ dùng $k$ điểm khác gần nhất, nên nó khác.
:::

::: solution exr:msel-lean
Đồng nhất thức này là một đồng nhất thức đa thức theo ba biến thực, nên `ring` chứng minh được nó. Chứng minh đã được kiểm tra thành công với Mathlib của cuốn sổ tay.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

example (y c m : ℝ) :
    (y - c) ^ 2 = (y - m) ^ 2 + 2 * (y - m) * (m - c) + (m - c) ^ 2 := by
  ring
```
:::

::: solution exr:msel-ridge-cv
Phép kiểm thử `TestRidgeCV` tính ba đường cong. Kiểm định chéo 10 phần chọn $\lambda = 39.8$, với $\operatorname{df}(\lambda) = 10.12$ và sai số 0.4225. Phương pháp bỏ một chọn $\lambda = 44.7$, với $\operatorname{df}(\lambda) = 10.03$ và sai số 0.4215. GCV chọn $\lambda = 35.5$, với $\operatorname{df}(\lambda) = 10.20$ và sai số 0.4199, cùng trọng số với $C_p$ trong @sec:msel-optimism. Cả ba lựa chọn đều có sai số kiểm tra 0.433. Phương pháp bỏ một và GCV dùng phép co giãn của toàn bộ 1199 mẫu rượu vang, vốn chỉ dùng các phép đo, và lựa chọn của kiểm định chéo 10 phần là như nhau dưới cả hai cách co giãn. Với 1199 hàng, ba ước lượng gần nhau, và chúng chọn gần như cùng một phép khớp.
:::

::: solution exr:msel-cars-folds
Các hạt giống 1 đến 6 và 8 đến 10 chọn bậc 2. Hạt giống 7 chọn bậc 1. Với năm xe mỗi phần, một xe đơn lẻ có phần dư lớn có thể làm thay đổi sai số của một phần đủ để đổi lựa chọn giữa hai bậc gần nhau. Phép kiểm thử `TestCarsCV` kiểm tra mười lựa chọn này.
:::

::: solution exr:msel-stein
1. Viết $\varphi$ cho hàm mật độ chuẩn với phương sai $\sigma^2$. Với các tọa độ khác cố định, $\operatorname{Cov}(g_i, y_i) = E[g_i(y)(y_i - \mu_i)]$, và $(y_i - \mu_i)\varphi(y_i - \mu_i) = -\sigma^2 \varphi'(y_i - \mu_i)$. Tích phân từng phần theo $y_i$ chuyển đạo hàm sang $g_i$; các số hạng biên triệt tiêu vì $g_i$ tăng không nhanh hơn tuyến tính. Vậy $\operatorname{Cov}(g_i, y_i) = \sigma^2 E[\partial g_i/\partial y_i]$.
2. Theo @thm:msel-optimism, $\omega = \frac{2}{n}\sum_i \operatorname{Cov}(\hat y_i, y_i) = \frac{2\sigma^2}{n} E\sum_i \partial g_i/\partial y_i$. So sánh với $2\sigma^2 \operatorname{df}/n$.
3. Đạo hàm của $S_\lambda(t)$ bằng 1 khi $\lvert t \rvert > \lambda$ và bằng 0 khi $\lvert t \rvert < \lambda$. Vậy $\sum_i \partial g_i/\partial y_i$ là số hệ số khác không, trừ trên một tập có xác suất 0.
:::

::: solution exr:msel-cp-sigma
1. Nếu $\mathbf f = X\beta$, thì $y - Hy = (I - H)\varepsilon$, và $E\lVert (I - H)\varepsilon \rVert^2 = \sigma^2 \operatorname{tr}(I - H) = \sigma^2(n - p)$. Khi đó định lý áp dụng được cho mọi bộ làm trơn, vì nó chỉ cần $E\hat\sigma^2 = \sigma^2$.
2. Bây giờ $y - Hy = (I - H)\mathbf f + (I - H)\varepsilon$, và $E\operatorname{RSS} = \lVert (I - H)\mathbf f \rVert^2 + \sigma^2(n - p) > \sigma^2 (n-p)$. Vậy $E\hat\sigma^2 > \sigma^2$, và $C_p$ ước lượng quá cao sai số trong mẫu một lượng $2(E\hat\sigma^2 - \sigma^2)\operatorname{tr}(S)/n$. Phần dư ra này tăng theo $\operatorname{tr} S$, nên $C_p$ ưu tiên các mô hình nhỏ hơn.
:::

::: solution exr:msel-sherman-morrison
Đặt $h = S_{ii} = x_i^{\mathsf T} A^{-1} x_i$ và $u = A^{-1} x_i$. Công thức cho $A_{-i}^{-1} = A^{-1} + u u^{\mathsf T}/(1 - h)$. Vậy
$$ \hat b_{-i} = \Big(A^{-1} + \frac{u u^{\mathsf T}}{1 - h}\Big)(X^{\mathsf T} y - y_i x_i) = \hat b - y_i u + \frac{u\,(\hat y_i - h y_i)}{1 - h} , $$
nhờ $u^{\mathsf T} X^{\mathsf T} y = x_i^{\mathsf T} \hat b = \hat y_i$ và $u^{\mathsf T} x_i = h$. Khi đó $x_i^{\mathsf T} \hat b_{-i} = \hat y_i - h y_i + \frac{h(\hat y_i - h y_i)}{1 - h} = \frac{\hat y_i - h y_i}{1 - h}$. Do đó $y_i - x_i^{\mathsf T}\hat b_{-i} = \frac{y_i - h y_i - \hat y_i + h y_i}{1 - h} = \frac{y_i - \hat y_i}{1 - h}$.
:::

::: solution exr:msel-gcv-rotation
1. $\tilde S = W S W^{*} = F U^{\mathsf T} U D U^{\mathsf T} U F^{*} = F D F^{*}$. Phần tử $(j, l)$ của $F D F^{*}$ là $\frac1n \sum_k d_k e^{2\pi \mathrm{i} k(j - l)/n}$, chỉ phụ thuộc vào $j - l$ theo modulo $n$. Vậy $\tilde S$ là ma trận tuần hoàn, và các phần tử đường chéo của nó đều bằng $\frac1n \sum_k d_k = \operatorname{tr}(S)/n$.
2. $\tilde y - \tilde S\tilde y = W(y - Sy)$, và $W$ là ma trận unita.
3. Lối tắt với $\tilde S_{ii} = \operatorname{tr}(S)/n$ cho $\frac1n\sum_i \lvert \tilde y_i - (\tilde S\tilde y)_i \rvert^2 / (1 - \operatorname{tr}(S)/n)^2 = \frac{\lVert y - Sy \rVert^2/n}{(1 - \operatorname{tr}(S)/n)^2}$ theo phần 2. Đây là GCV. Phép quay trải đều ảnh hưởng của mỗi hàng, nên không hàng nào có $S_{ii}$ lớn bất thường.
:::

::: solution exr:msel-aic
1. Khai triển $\ell$ quanh $\hat\theta$, nơi $\nabla\ell(\hat\theta) = 0$: $\ell(\theta_0) \approx \ell(\hat\theta) - \frac12 (\hat\theta - \theta_0)^{\mathsf T} J_n (\hat\theta - \theta_0)$, với $J_n = -\nabla^2 \ell \approx nI$ theo luật số lớn.
2. $T(\theta) = -2n E\log f_\theta(Z)$ có gradient bằng 0 tại $\theta_0$, vì $\theta_0$ cực tiểu hóa $D(g \,\|\, f_\theta)$, và có ma trận Hessian $2nI$. Một khai triển bậc hai cho ra khẳng định.
3. Theo dạng nhiều tham số của @thm:mle-asymptotic-normal ở @sec:mle-asymptotic, $\sqrt n(\hat\theta - \theta_0)$ hội tụ theo phân phối tới $N(0, I^{-1})$, nên $n(\hat\theta - \theta_0)^{\mathsf T} I (\hat\theta - \theta_0)$ hội tụ tới $\chi^2_p$, với trung bình $p$. Theo các phần 1 và 2, các hiệu $2\ell(\hat\theta) - 2\ell(\theta_0)$ và $T(\hat\theta) - T(\theta_0)$ sai khác với dạng toàn phương này những số hạng hội tụ theo xác suất tới 0, nên chúng có cùng phân phối giới hạn. Theo giả thiết của @thm:msel-aic, các trung bình của chúng hội tụ tới $p$, nên $E[-2\ell(\hat\theta)] = T(\theta_0) - p + o(1)$ và $E\,T(\hat\theta) = T(\theta_0) + p + o(1)$. Lấy hiệu.
4. Bây giờ $\sqrt n(\hat\theta - \theta^*)$ hội tụ tới $N(0, J^{-1} K J^{-1})$, và mỗi dạng toàn phương với ma trận $J$ có trung bình giới hạn $\operatorname{tr}(J \cdot J^{-1} K J^{-1}) = \operatorname{tr}(J^{-1} K)$. Trong một mô hình đúng $K = J = I$ và số hạng phạt lại là $2p$.
:::

::: solution exr:msel-ambroise
1. Với hàng nghìn gen nhiễu và ít mẫu mô, có những gen tình cờ tách được hai lớp của các mẫu mô đã cho. Việc chọn trên mọi mẫu mô tìm ra chúng, và chúng cũng tách được các mẫu mô để riêng, vì các mẫu mô này đã tham gia vào việc chọn. @fig:msel-pitfall cho thấy sai số giảm xuống 0.010 với 100 trong 1000 đặc trưng.
2. Bên trong các phần: với mỗi phần, chọn các gen và khớp quy tắc trên các mẫu mô còn lại, rồi đếm số lỗi trên phần đó. Bootstrap: với mỗi mẫu, chọn các gen và khớp quy tắc chỉ trên mẫu đó, rồi đo nó trên các mẫu mô mà mẫu không chứa. Sau đó kết hợp với sai số huấn luyện bằng các trọng số .632+ của Efron và Tibshirani [@efron1997]. Trong cả hai cách, các mẫu mô để riêng chỉ được dùng để đếm lỗi.
3. Nhãn để riêng độc lập với các gen và với mọi hàng khác, nên nó độc lập với phép dự đoán $\hat c$. Khi đó $P(\text{error}) = P(\hat c = 0)P(\text{label} = 1) + P(\hat c = 1)P(\text{label} = 0) = \frac12$.
:::

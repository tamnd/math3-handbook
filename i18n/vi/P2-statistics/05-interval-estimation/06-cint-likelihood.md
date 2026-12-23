---
title: Khoảng hợp lý
source: content/P2-statistics/05-interval-estimation/06-cint-likelihood.md
source_hash: "502745d6"
translator: agent
reviewed_by: ""
---

Khoảng Wald thay [[log-likelihood|hàm log hợp lý]] bằng một parabol tại đỉnh của nó. Khi hàm log hợp lý lệch, parabol là một chỉ dẫn kém. Một khoảng thứ hai dùng chính hàm log hợp lý: nó giữ các giá trị của $\theta$ có hàm hợp lý không thấp hơn cực đại quá nhiều. Chương 4 đã dùng ý tưởng này cho [[profile-likelihood|hàm hợp lý profile]] (@def:mle-profile), với con số 1.92. Mục này giải thích con số đó.

::: definition def:cint-likelihood-interval (Khoảng hợp lý)
Cho $\hat\theta_n$ làm cực đại hàm log hợp lý $\ell_n$. **Khoảng hợp lý** với mức $1 - \alpha$ là tập
$$ \bigl\{ \theta \in \Theta : 2\bigl(\ell_n(\hat\theta_n) - \ell_n(\theta)\bigr) \le \chi^2_{1, \alpha} \bigr\} . $$
Với $\alpha = 0.05$, $\chi^2_{1, 0.05} = 3.841 = 1.96^2$, nên tập này giữ các $\theta$ với $\ell_n(\theta) \ge \ell_n(\hat\theta_n) - 1.92$.
:::

::: lean def:cint-likelihood-interval
:::

Nếu $\ell_n$ lõm, như trong một họ mũ (Chương 3), thì tập này là một khoảng. Tổng quát, nó có thể là một hợp của nhiều khoảng, và cái tên chỉ là thói quen.

::: proposition prop:cint-likelihood-asymptotic (Khoảng hợp lý có mức tiệm cận) {lean="none: rests on thm:mle-asymptotic-normal"}
Dưới các điều kiện của @thm:mle-asymptotic-normal, với $\theta_0$ là giá trị thật,
$$ P_{\theta_0}\Bigl( 2\bigl(\ell_n(\hat\theta_n) - \ell_n(\theta_0)\bigr) \le \chi^2_{1,\alpha} \Bigr) \to 1 - \alpha . $$
:::

::: proof
Cho $B_n$ là biến cố trong chứng minh của @thm:mle-asymptotic-normal, trên đó $S_n(\hat\theta_n) = 0$ và $|\hat\theta_n - \theta_0| < \delta$; $P(B_n) \to 1$. Trên $B_n$, định lý Taylor cho $\ell_n$ tại $\hat\theta_n$ cho một điểm $\tilde\theta_n$ nằm giữa $\hat\theta_n$ và $\theta_0$ với
$$ \ell_n(\theta_0) = \ell_n(\hat\theta_n) + 0 + \tfrac12 \ell_n''(\tilde\theta_n)(\theta_0 - \hat\theta_n)^2 . $$
Vậy $\Lambda_n = 2(\ell_n(\hat\theta_n) - \ell_n(\theta_0)) = Y_n \cdot Z_n^2$, trong đó $Z_n = \sqrt{n I(\theta_0)} (\hat\theta_n - \theta_0)$ và $Y_n = -\frac{\ell_n''(\tilde\theta_n)}{n I(\theta_0)}$. Theo định lý giá trị trung bình, ta viết $-\frac1n\ell_n''(\tilde\theta_n) = -\frac1n S_n'(\theta_0) - (\tilde\theta_n - \theta_0) \frac1n S_n''(\theta_n^{**})$ với một điểm $\theta_n^{**}$ nằm giữa. Phần 2 và 3 của chứng minh đó cho thấy đại lượng này dần tới $I(\theta_0)$ theo xác suất, nên $Y_n \to 1$. Khi đó cũng có $\sqrt{Y_n} \to 1$, tại những nơi $Y_n > 0$, và định lý Slutsky (@thm:sdist-slutsky) cho $W_n = \sqrt{Y_n} Z_n \to \mathcal N(0, 1)$ theo phân phối. Bây giờ $\{\Lambda_n \le \chi^2_{1,\alpha}\} = \{|W_n| \le z_{\alpha/2}\}$ trên $B_n$, vì $\chi^2_{1,\alpha} = z_{\alpha/2}^2$. Xác suất của nó dần tới $1 - \alpha$, và các biến cố nằm ngoài $B_n$ không làm thay đổi giới hạn.
:::

Thống kê $2(\ell_n(\hat\theta_n) - \ell_n(\theta_0))$ là thống kê tỉ số hợp lý của Chương 6. Định lý Wilks ở đó cho phân phối giới hạn của nó với nhiều tham số.

::: example ex:cint-poisson-likelihood (Những chiếc xe của Kenji)
Kenji đếm số xe chạy qua cửa sổ nhà mình trong mười khoảng thời gian một phút, tổng cộng 12 xe. Trong mô hình Poisson, $\ell(\lambda) = 12 \ln\lambda - 10\lambda$ sai khác một hằng số, và $\hat\lambda = 1.2$. Khoảng hợp lý là tập nghiệm của
$$ 12 \ln\frac{\lambda}{1.2} - 10(\lambda - 1.2) \ge -1.92 , $$
và phương pháp chia đôi cho $[0.643, 2.013]$. Khoảng Wald là $1.2 \pm 1.96 \sqrt{0.12} = [0.521, 1.879]$, đối xứng quanh 1.2. Khoảng hợp lý dài hơn về bên phải, giống như hàm log hợp lý (@fig:cint-likelihood). Một khoảng chính xác cho trung bình Poisson, dựng giống như khoảng Clopper-Pearson, là $[0.620, 2.096]$, và khoảng hợp lý gần với nó hơn.
:::

::: figure fig:cint-likelihood {fig=p2-cint-likelihood width=1}
Những chiếc xe của Kenji: hàm log hợp lý $\ell(\lambda) - \ell(1.2)$ (màu nhấn) và parabol của nó tại đỉnh (nét đứt), mà khoảng Wald dùng. Đường nằm ngang tại $-1.92$ cắt hàm log hợp lý tại 0.643 và 2.013, và cắt parabol tại 0.521 và 1.879.
:::

## Tính bất biến

Cho $\psi = g(\theta)$ với một hàm $g$ đơn điệu ngặt. Hàm hợp lý của $\psi$ tại $g(\theta)$ bằng hàm hợp lý của $\theta$, và giá trị cực đại là như nhau. Vậy khoảng hợp lý cho $\psi$ là ảnh của khoảng cho $\theta$. Với những chiếc xe của Kenji, xác suất của một phút không có xe nào là $e^{-\lambda}$, và khoảng hợp lý 95 phần trăm của nó là $[e^{-2.013}, e^{-0.643}] = [0.134, 0.526]$. Khoảng Wald không có tính chất này: phương pháp delta áp dụng cho $e^{-\lambda}$ cho một khoảng không phải là ảnh của khoảng Wald cho $\lambda$. Ta có thể chọn tham số mà ở đó parabol khớp tốt nhất, nhưng khoảng hợp lý giúp ta khỏi phải chọn.

::: pitfall pit:cint-wald-boundary (Khoảng Wald có thể ra khỏi không gian tham số)
Với 2 xe trong mười phút, $\hat\lambda = 0.2$ và khoảng Wald là $0.2 \pm 0.277$, chứa các cường độ âm. Cắt nó tại 0 che giấu vấn đề nhưng không sửa được độ phủ. Khoảng hợp lý với cùng dữ liệu là $[0.033, 0.618]$, nằm trong $(0, \infty)$ theo cách dựng, vì $\ell(\lambda) \to -\infty$ khi $\lambda \to 0$.
:::

Với nhiều tham số, ta thay $\ell_n$ bằng hàm log hợp lý profile của tham số cần quan tâm. Với mười giá trị cân nặng của Sara ở Chương 4, khoảng profile cho $\sigma$ là $[0.85, 2.08]$. Khoảng chính xác của @prop:cint-variance-interval với cùng dữ liệu là $[0.904, 2.399]$. Khoảng profile quá ngắn và bị dịch sang trái: hàm hợp lý profile đặt giá trị ước lượng $\bar x$ vào chỗ của $\mu$ như thể đó là kỳ vọng thật, và vì vậy bỏ qua một bậc tự do. Với mười giá trị, sự khác biệt thấy rõ; với một trăm giá trị, nó nhỏ.

::: check chk:cint-likelihood
1. Với 7 lần thành công trong 20 phép thử, hãy viết bất đẳng thức xác định khoảng hợp lý 95 phần trăm cho $p$.
2. Chứng minh rằng khoảng hợp lý cho cường độ của phân phối mũ từ $n$ giá trị có tổng $s$ là ảnh của khoảng cho trung bình $\frac1\lambda$ qua $x \mapsto \frac1x$.
3. Vì sao khoảng hợp lý cho một trung bình Poisson không bao giờ chứa 0 khi tổng số đếm dương?
:::

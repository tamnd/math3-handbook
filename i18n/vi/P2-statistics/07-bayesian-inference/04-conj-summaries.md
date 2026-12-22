---
title: "Tóm tắt hậu nghiệm"
source: content/P2-statistics/07-bayesian-inference/04-conj-summaries.md
source_hash: "3f479088"
translator: agent
reviewed_by: ""
---

Hậu nghiệm là cả một phân phối, còn một báo cáo cần vài con số. Các đại lượng tóm tắt điểm thường dùng là **kỳ vọng hậu nghiệm** $E(\theta \mid x) = \int \theta \, \pi(\theta \mid x) \, d\theta$, trung vị hậu nghiệm, và mốt hậu nghiệm, tức giá trị làm cực đại $\pi(\theta \mid x)$. Với một tiên nghiệm phẳng, mốt là giá trị ước lượng hợp lý cực đại. Với một phân phối đối xứng có một đỉnh, ba đại lượng này trùng nhau. Với một hậu nghiệm lệch, chúng khác nhau, và @sec:conj-decision giải thích cách một hàm tổn thất chọn giữa chúng.

::: example ex:conj-point-summaries (Ba đại lượng tóm tắt của một hậu nghiệm)
Với hậu nghiệm $\operatorname{Beta}(16, 8)$ của Minh, kỳ vọng là $0.667$, trung vị là $0.671$ và mốt là $0.682$. Một hậu nghiệm lệch hơn tách chúng xa hơn. Kenji thấy 2 lần thành công trong 12 phép thử, và tiên nghiệm đều cho $\operatorname{Beta}(3, 11)$. Kỳ vọng của nó là $\frac{3}{14} = 0.214$, trung vị của nó là $0.200$ và mốt của nó là $\frac{2}{12} = 0.167$.
:::

## Khoảng tin cậy Bayes

::: definition def:conj-credible (Tập tin cậy Bayes)
Cho $0 < \alpha < 1$. Một tập $C(x) \subseteq \Theta$ là một **khoảng tin cậy Bayes** $1 - \alpha$ (hay tập tin cậy Bayes) nếu $P(\theta \in C(x) \mid x) = \int_{C(x)} \pi(\theta \mid x) \, d\theta \ge 1 - \alpha$. Với một tham số thực có hàm phân vị hậu nghiệm $Q(\cdot \mid x)$, khoảng đuôi bằng nhau là $[Q(\frac\alpha2 \mid x), Q(1 - \frac\alpha2 \mid x)]$.
:::

::: lean def:conj-credible
:::

Khoảng đuôi bằng nhau đặt xác suất $\frac\alpha2$ vào mỗi đuôi. Với các hậu nghiệm beta và gamma, các phân vị đến từ các hàm beta và gamma không đầy đủ, như trong gói `dist` của Chương 2.

::: example ex:conj-equal-tailed (Các khoảng đuôi bằng nhau)
Với $\operatorname{Beta}(16, 8)$, khoảng đuôi bằng nhau 95% là $[0.471, 0.836]$. Minh có thể nói: khi biết dữ liệu và tiên nghiệm, tỉ lệ nằm trong khoảng này với xác suất 0.95. Với những cú ngựa đá của @ex:conj-horse-kicks, hậu nghiệm $\operatorname{Gamma}(124, 202)$ cho khoảng 95% là $[0.511, 0.727]$ ca tử vong mỗi quân đoàn-năm.
:::

Khoảng đuôi bằng nhau không phải là khoảng ngắn nhất khi hậu nghiệm lệch. Tập ngắn nhất với một xác suất cho trước chứa các điểm mà tại đó mật độ lớn nhất.

::: definition def:conj-hpd (Tập mật độ hậu nghiệm cao nhất)
Một **khoảng mật độ hậu nghiệm cao nhất** $1 - \alpha$ (tập HPD) là một tập $C = \{\theta : \pi(\theta \mid x) \ge c\}$, trong đó $c$ là số lớn nhất sao cho $P(\theta \in C \mid x) \ge 1 - \alpha$.
:::

::: lean def:conj-hpd
:::

Mọi điểm bên trong một tập HPD có mật độ hậu nghiệm cao hơn mọi điểm bên ngoài nó. Với một hậu nghiệm liên tục, tập HPD có độ dài nhỏ nhất trong các tập có xác suất $1 - \alpha$ (@exr:conj-compute-hpd). Nếu mật độ chỉ có một đỉnh, tập HPD là một khoảng $[l, u]$ với $\pi(l \mid x) = \pi(u \mid x)$. Để tìm nó, hãy tìm khoảng ngắn nhất trong các khoảng có xác suất $1 - \alpha$.

::: algorithm alg:conj-hpd (Khoảng HPD của một hậu nghiệm có một đỉnh)
Đầu vào: hàm phân vị hậu nghiệm $Q$ và mức $1 - \alpha$.

1. Với $u \in [0, \alpha]$, đặt $w(u) = Q(u + 1 - \alpha) - Q(u)$, độ dài của khoảng có xác suất $1 - \alpha$ bắt đầu tại phân vị $u$.
2. Cực tiểu hóa $w$ trên $[0, \alpha]$ bằng tìm kiếm lát cắt vàng: giữ hai điểm bên trong, so sánh $w$ tại hai điểm đó, và bỏ phần của khoảng bao nằm phía sau giá trị lớn hơn. Dừng khi khoảng bao ngắn hơn một dung sai.
3. Trả về $[Q(u^*), Q(u^* + 1 - \alpha)]$ với $u^*$ cuối cùng.
:::

Với một mật độ có một đỉnh, $w$ có một cực tiểu duy nhất trên $[0, \alpha]$. Tại cực tiểu, $w'(u) = \frac{1}{\pi(Q(u + 1 - \alpha))} - \frac{1}{\pi(Q(u))} = 0$, nên hai đầu mút có mật độ bằng nhau. Mã Go đi theo thuật toán.

```go file=examples/P2/bayes/bayes.go region=hpd
// HPD returns the shortest interval [q(u), q(u+level)] with the posterior
// probability level, for a posterior with one peak and the quantile
// function q (alg:conj-hpd). It minimizes the length over u in
// [0, 1-level] by golden section search.
func HPD(q func(float64) float64, level float64) (lo, hi float64) {
    width := func(u float64) float64 { return q(u+level) - q(u) }
    g := (math.Sqrt(5) - 1) / 2
    a, b := 0.0, 1-level
    for b-a > 1e-12 {
        u1, u2 := b-g*(b-a), a+g*(b-a)
        if width(u1) < width(u2) {
            b = u2
        } else {
            a = u1
        }
    }
    u := (a + b) / 2
    return q(u), q(u + level)
}
```

::: example ex:conj-hpd (Một hậu nghiệm lệch)
Với hậu nghiệm $\operatorname{Beta}(3, 11)$ của Kenji, khoảng đuôi bằng nhau 95% là $[0.050, 0.454]$, với độ dài $0.404$. Khoảng HPD là $[0.032, 0.421]$, với độ dài $0.389$. Nó dịch sang trái, về phía đỉnh, và bỏ đi một phần của đuôi phải dài (@fig:conj-credible). Với $\operatorname{Beta}(16, 8)$ của Minh, khoảng HPD là $[0.481, 0.845]$, và hai khoảng chênh nhau 0.01.
:::

::: figure fig:conj-credible {fig=p2-conj-credible width=0.8}
Hai khoảng 95% cho hậu nghiệm $\operatorname{Beta}(3, 11)$. Khoảng đuôi bằng nhau $[0.050, 0.454]$ để lại 2.5% ở mỗi đuôi. Khoảng HPD $[0.032, 0.421]$ ngắn hơn, và hai đầu mút của nó có cùng mật độ (đường nằm ngang).
:::

## Khoảng cho một hàm của tham số

Câu hỏi thường nói về một hàm của $\theta$, chẳng hạn tỉ số odds $\frac{p}{1-p}$ hay khoảng thời gian trung bình $\frac1\lambda$ của @ex:conj-bus. Hậu nghiệm của $g(\theta)$ suy ra từ hậu nghiệm của $\theta$, và không cần dữ liệu mới hay tiên nghiệm mới. Với một hàm $g$ tăng, phân vị cấp $u$ của $g(\theta)$ là $g$ của phân vị cấp $u$ của $\theta$. Vậy khoảng đuôi bằng nhau cho $g(\theta)$ là ảnh của khoảng đuôi bằng nhau cho $\theta$. Với một hàm $g$ giảm, hai đầu mút đổi chỗ cho nhau.

Khoảng HPD không có tính chất này. Mật độ của $g(\theta)$ có thừa số $|\frac{d}{dy} g^{-1}(y)|$, thừa số này làm thay đổi độ cao tại hai đầu mút. Vậy ảnh của khoảng HPD cho $\theta$ nói chung không phải là khoảng HPD cho $g(\theta)$.

::: example ex:conj-odds (Tỉ số odds nảy mầm)
Với hậu nghiệm $\operatorname{Beta}(16, 8)$ của Minh, khoảng đuôi bằng nhau 95% cho $p$ là $[0.471, 0.836]$. Ánh xạ $p \mapsto \frac{p}{1-p}$ tăng, nên khoảng đuôi bằng nhau cho tỉ số odds là $[\frac{0.471}{0.529}, \frac{0.836}{0.164}] = [0.890, 5.11]$. Khoảng HPD cho $p$ là $[0.481, 0.845]$, và ảnh của nó là $[0.927, 5.44]$. Khoảng HPD của chính tỉ số odds, tính từ các phân vị của nó bằng @alg:conj-hpd, là $[0.671, 4.46]$. Tỉ số odds có một đuôi phải dài, và khoảng ngắn nhất dịch sang trái.
:::

Một khoảng tin cậy từ ước lượng hợp lý cực đại cần một sai số chuẩn mới cho mỗi $g$, theo phương pháp delta. Câu trả lời Bayes chỉ cần các phân vị của hậu nghiệm.

## Khoảng tin cậy Bayes và khoảng tin cậy

Một khoảng tin cậy và một khoảng tin cậy Bayes trả lời những câu hỏi khác nhau. Mức tin cậy của Chương 5 là một xác suất trên các mẫu lặp lại với $\theta$ cố định (@def:cint-coverage). Mức của một khoảng tin cậy Bayes là một xác suất trên $\theta$ với dữ liệu cố định. Với 14 hạt nảy mầm trong 20, tiên nghiệm đều cho khoảng tin cậy Bayes 95% là $[0.478, 0.854]$, còn khoảng Clopper-Pearson (@def:cint-clopper-pearson) là $[0.457, 0.881]$. Chúng gần nhau nhưng không bằng nhau.

Một khoảng tin cậy Bayes cũng có thể có độ phủ của riêng nó. Với $n = 20$, khoảng đuôi bằng nhau từ tiên nghiệm đều có [[coverage-probability|xác suất phủ]] $0.975$ tại $p = 0.3$ và $0.925$ tại $p = 0.05$. Lấy trung bình theo tiên nghiệm, độ phủ của nó đúng bằng $0.95$, vì $P(\theta \in C(X)) = E\big(P(\theta \in C(X) \mid X)\big) = 0.95$ theo quy tắc tháp. Với một $\theta$ cố định, không có bảo đảm nào như vậy. @sec:conj-normal-gamma tìm một trường hợp mà hai khoảng trùng nhau.

::: pitfall pit:conj-credible-confidence (Đọc một khoảng tin cậy như một khoảng tin cậy Bayes)
“Trung bình thật nằm trong $[0.70, 2.46]$ với xác suất 0.95” là một phát biểu về một hậu nghiệm. Một khoảng tin cậy không hỗ trợ phát biểu đó, trừ khi có một tiên nghiệm biến khoảng ấy thành một khoảng tin cậy Bayes. Một khoảng tin cậy Bayes không hỗ trợ một khẳng định về độ phủ dài hạn tại mọi $\theta$.
:::

::: check chk:conj-summaries
1. Vì sao khoảng HPD của một hậu nghiệm đối xứng có một đỉnh bằng khoảng đuôi bằng nhau?
2. Một hậu nghiệm có hai đỉnh tách rời. Tập HPD của nó có phải là một khoảng không?
:::

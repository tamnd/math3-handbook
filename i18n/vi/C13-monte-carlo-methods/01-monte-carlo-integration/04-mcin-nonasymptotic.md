---
title: "Các cận với một n cố định"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/04-mcin-nonasymptotic.md
source_hash: "b8267923"
translator: agent
reviewed_by: ""
---

Khoảng của @sec:mcin-clt là một phát biểu về giới hạn. Đôi khi ta cần một bảo đảm cho chính $n$ mà ta dùng: “với $n$ mẫu, sai số không quá $\varepsilon$ với xác suất ít nhất $1 - \delta$”. Mục này cho ba cận như vậy và so sánh chi phí của chúng.

## Chebyshev và Hoeffding

Nếu $\pi(f^2) < \infty$, bất đẳng thức Chebyshev (@thm:chebyshev-inequality) và @prop:mcin-consistency cho

$$ \mathbb{P}(\lvert \hat{\theta}_n - \theta \rvert \ge \varepsilon) \le \frac{\sigma^2}{n \varepsilon^2} . $$ {#eq:mcin-chebyshev}

Vậy $n \ge \sigma^2/(\delta \varepsilon^2)$ mẫu là đủ. Với $\varepsilon = 0.01$, $\delta = 0.05$ và $\sigma = 1$, điều này đòi $n = 200\,000$. Định lý giới hạn trung tâm gợi ý $n = z^2 \sigma^2/\varepsilon^2 = 38\,415$ với $z = 1.959964$, nhưng nó không cho bảo đảm nào.

Nếu $f$ nhận giá trị trong $[b_1, b_2]$, ta có thể làm tốt hơn khi $\delta$ nhỏ. Áp dụng bất đẳng thức Hoeffding (@thm:hoeffding) cho tổng các $Y_i$ với $s = n\varepsilon$, rồi áp dụng lại cho tổng các $-Y_i$. Mỗi đuôi không quá $\exp(-2 n^2 \varepsilon^2 / (n (b_2 - b_1)^2))$, nên

$$ \mathbb{P}(\lvert \hat{\theta}_n - \theta \rvert \ge \varepsilon) \le 2 \exp\Big( -\frac{2 n \varepsilon^2}{(b_2 - b_1)^2} \Big) , \qquad n \ge \frac{(b_2 - b_1)^2 \ln(2/\delta)}{2 \varepsilon^2} \ \text{ là đủ.} $$ {#eq:mcin-hoeffding}

Với một hàm chỉ thị, $b_2 - b_1 = 1$. Với $\varepsilon = 0.01$ và $\delta = 0.05$, điều này cho $n = 18\,445$. Định lý giới hạn trung tâm với phương sai lớn nhất $p(1 - p) \le 1/4$ gợi ý $n = 9604$. Vậy ở đây bảo đảm tốn khoảng gấp 2 lần. Khi $\delta$ giảm, $n$ của Hoeffding chỉ tăng như $\ln(1/\delta)$, còn $n$ của Chebyshev tăng như $1/\delta$. Tỉ số so với định lý giới hạn trung tâm thậm chí còn giảm dần về 1 (@exr:mcin-hoeffding-clt).

Cận Hoeffding cần một $f$ bị chặn. Cận Chebyshev chỉ cần một phương sai, nhưng $n$ của nó tăng như $1/\delta$. Liệu ta có thể chỉ giả thiết phương sai mà vẫn chỉ trả $\ln(1/\delta)$ không? Có, nếu ta đổi ước lượng.

## Trung vị của các trung bình

Ý tưởng này cũ và ngắn gọn. Chia mẫu thành $k$ nhóm, lấy trung bình của mỗi nhóm, và trả về trung vị của $k$ trung bình đó. Phương pháp này gọi là trung vị của các trung bình. Một nhóm có một giá trị bất thường làm hỏng trung bình của chính nó, nhưng không làm hỏng trung vị.

::: proposition prop:mcin-median-of-means (Cận của trung vị của các trung bình) {lean="none: ProbabilityTheory.meas_ge_le_variance_div_sq is Chebyshev's inequality; the estimator is not in Mathlib"}
Cho $\pi(f^2) < \infty$, và cho $n = km$ với các số nguyên $k, m \ge 1$. Chia $Y_1, \dots, Y_n$ thành $k$ nhóm, mỗi nhóm gồm $m$ giá trị liên tiếp, và gọi $M_1, \dots, M_k$ là các trung bình nhóm. Gọi $\hat{\theta}$ là số nhỏ thứ $\lceil k/2 \rceil$ trong $M_1, \dots, M_k$. Khi đó

$$ \mathbb{P}\Big( \lvert \hat{\theta} - \theta \rvert > \frac{2\sigma}{\sqrt{m}} \Big) \le e^{-k/8} . $$ {#eq:mcin-median-of-means}
:::

::: proof
Đặt $r = 2\sigma/\sqrt{m}$. Nếu $\sigma = 0$, mọi $Y_i$ bằng $\theta$ hầu chắc chắn, và khẳng định đúng. Vậy giả sử $\sigma > 0$. Gọi nhóm $j$ là *xấu* nếu $\lvert M_j - \theta \rvert > r$, và gọi $B_j$ là hàm chỉ thị của biến cố này.

*Mỗi nhóm xấu với xác suất không quá 1/4.* $M_j$ là một ước lượng thô từ $m$ mẫu, nên $\operatorname{Var} M_j = \sigma^2/m$ theo @prop:mcin-consistency. Bất đẳng thức Chebyshev cho $\mathbb{P}(B_j = 1) \le (\sigma^2/m)/r^2 = 1/4$.

*Một sai số lớn đòi một nửa số nhóm là xấu.* Sắp xếp các trung bình thành $M_{(1)} \le \dots \le M_{(k)}$, để $\hat{\theta} = M_{(q)}$ với $q = \lceil k/2 \rceil$. Nếu $\hat{\theta} > \theta + r$, thì $k - q + 1 \ge k/2$ trung bình $M_{(q)}, \dots, M_{(k)}$ đều vượt quá $\theta + r$, và chúng xấu. Nếu $\hat{\theta} < \theta - r$, thì $q \ge k/2$ trung bình $M_{(1)}, \dots, M_{(q)}$ đều nằm dưới $\theta - r$, và chúng xấu. Trong cả hai trường hợp, $B = B_1 + \dots + B_k \ge k/2$.

*Hiếm khi một nửa số nhóm là xấu.* Các nhóm dùng những tập mẫu rời nhau, nên $B_1, \dots, B_k$ độc lập. Chúng nhận giá trị trong $[0, 1]$, và $\mathbb{E} B \le k/4$. Vậy $B \ge k/2$ kéo theo $B - \mathbb{E} B \ge k/4$. Bất đẳng thức Hoeffding (@thm:hoeffding) với $s = k/4$ cho

$$ \mathbb{P}\Big( \lvert \hat{\theta} - \theta \rvert > r \Big) \le \mathbb{P}\Big( B - \mathbb{E} B \ge \frac{k}{4} \Big) \le \exp\Big( -\frac{2 (k/4)^2}{k} \Big) = e^{-k/8} . $$
:::

Để đạt mức $\delta$, lấy $k = \lceil 8 \ln(1/\delta) \rceil$ nhóm. Khi đó bán kính là $2\sigma/\sqrt{m} = 2\sigma \sqrt{k/n}$, xấp xỉ $\sigma \sqrt{32 \ln(1/\delta)/n}$. Hãy so với bán kính $\sigma/\sqrt{n\delta}$ của cận Chebyshev cho trung bình thông thường. Với $n = 1000$ và $\sigma = 1$, chương trình cho bảng sau; khi $k$ không chia hết $n$, nó dùng $m = \lfloor n/k \rfloor$ và bỏ các mẫu còn lại.

| $\delta$ | $k$ | $m$ | bán kính của trung vị của các trung bình | bán kính của Chebyshev |
| --- | --- | --- | --- | --- |
| $10^{-2}$ | 37 | 27 | $0.385$ | $0.316$ |
| $10^{-3}$ | 56 | 17 | $0.485$ | $1.000$ |
| $10^{-4}$ | 74 | 13 | $0.555$ | $3.162$ |
| $10^{-6}$ | 111 | 9 | $0.667$ | $31.62$ |
| $10^{-9}$ | 166 | 6 | $0.816$ | $1000$ |

Bán kính của Chebyshev có phải chỉ là một điểm yếu của chứng minh không? Không. [@catoni2012, Proposition 6.2] cho, với mỗi $n$ và mỗi $\delta$ nhỏ, một phân phối có phương sai $\sigma^2$ mà theo phân phối đó trung bình thông thường lệch khoảng $\sigma/\sqrt{n\delta}$ với xác suất ít nhất $\delta$. Khi chỉ biết phương sai, trung bình thông thường không thể làm tốt hơn.

## Phân phối Student với ba bậc tự do

Phân phối Student $t_3$ có kỳ vọng 0, phương sai 3, và mômen bậc ba vô hạn. Vậy cận Hoeffding và @prop:mcin-berry-esseen không áp dụng được. Lấy $n = 1000$ chia thành $k = 40$ nhóm, mỗi nhóm $m = 25$. Bán kính là $r = 2\sqrt{3}/5 = 0.6928$, và @eq:mcin-median-of-means chặn xác suất của một sai số lớn hơn bởi $e^{-5} = 0.0067$. @fig:mcin-median-means cho thấy một mẫu như vậy.

::: figure fig:mcin-median-means {fig=c13-mcin-median-means width=0.9}
Một mẫu gồm $n = 1000$ giá trị của phân phối Student $t_3$, chia thành $k = 40$ nhóm, mỗi nhóm $m = 25$. Mỗi chấm là một trung bình nhóm, ở độ cao bằng số thứ tự của nhóm. Đường thẳng đứng là trung vị của 40 trung bình, đường nét đứt màu xám là kỳ vọng đúng 0, và dải là $\pm 2\sigma/\sqrt{m} = \pm 0.6928$. Các trung bình nhóm phân tán, nhưng trung vị nằm gần 0.
:::

Chương trình chạy $10^5$ mẫu như vậy với các hạt giống $(55, r)$. Trung bình thông thường lệch quá $r$ trong 2 lần chạy, còn trung vị của các trung bình thì không lần nào. Thật ra, ở phần thân của phân phối sai số, trung bình thông thường tốt hơn. Sai số của nó có các phân vị $0.090$, $0.144$ và $0.197$ tại các mức $0.9$, $0.99$ và $0.999$. Với trung vị của các trung bình, các phân vị là $0.103$, $0.162$ và $0.204$. Cái lợi của trung vị của các trung bình là bảo đảm, và bảo đảm này đúng với mọi phân phối có phương sai $\sigma^2$. Với $t_3$, trung bình thông thường hoạt động tốt hơn bảo đảm của nó, vì định lý giới hạn trung tâm đã có tác dụng tại $n = 1000$.

::: check chk:mcin-nonasymptotic

1. Với $f$ trong $[0, 4]$, $\varepsilon = 0.1$ và $\delta = 0.01$, @eq:mcin-hoeffding đòi $n$ bằng bao nhiêu?
2. Trong chứng minh của @prop:mcin-median-of-means, vì sao $B_1, \dots, B_k$ độc lập?
3. Trung vị của các trung bình cần bao nhiêu nhóm với $\delta = 10^{-6}$?
:::

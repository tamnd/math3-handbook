---
title: Dùng xấp xỉ chuẩn
source: content/P1-probability/11-central-limit-theorem/07-clt-uses.md
source_hash: "08032f24"
translator: agent
reviewed_by: ""
---

Mục này biến định lý thành các quy tắc thực hành. Quy tắc thứ nhất cải thiện xấp xỉ cho các biến nhận giá trị nguyên. Quy tắc thứ hai cho các khoảng sai số từ dữ liệu, không cần cận nào cho các biến. Cả hai đều là xấp xỉ, và phần cuối của mục cho thấy chúng thất bại ở đâu.

## Hiệu chỉnh liên tục

Một biến nguyên $S$ đặt khối lượng của nó trên các số nguyên, còn đường cong chuẩn trải nó ra trên cả đường thẳng. Hãy nghĩ xác suất $\mathbb{P}(S = k)$ là diện tích của một hộp rộng 1 trên $[k - \frac12, k + \frac12]$. Khi đó $\mathbb{P}(S \le b)$ là diện tích của các hộp đến $b + \frac12$, và đường cong chuẩn nên được cắt tại $b + \frac12$, không phải tại $b$. **Hiệu chỉnh liên tục** là phép dịch $\frac12$ này tại mỗi đầu của một khoảng số nguyên. @fig:clt-continuity-correction cho thấy nó.

::: proposition prop:normal-approximation-binomial (Xấp xỉ chuẩn với hiệu chỉnh liên tục)
Cho $S_n$ có phân phối nhị thức với các tham số $n$ và $p \in (0, 1)$, và đặt $q = 1 - p$. Với các số nguyên $a \le b$ đặt
$$ N_n(a, b) = \Phi\Big(\frac{b + \frac12 - np}{\sqrt{npq}}\Big) - \Phi\Big(\frac{a - \frac12 - np}{\sqrt{npq}}\Big) . $$
Khi đó $\sup_{a \le b} \big| \mathbb{P}(a \le S_n \le b) - N_n(a, b) \big| \to 0$ khi $n \to \infty$.
:::

::: proof
Cho $F_n$ là hàm phân phối của $Z_n = \frac{S_n - np}{\sqrt{npq}}$, và đặt $h = \frac{1}{\sqrt{npq}}$. Với $x_k = (k - np)h$,
$$ \mathbb{P}(a \le S_n \le b) = F_n(x_b) - F_n(x_{a-1}) . $$
Theo @thm:de-moivre-laplace và định lý Pólya (@prop:clt-polya), $\varepsilon_n = \sup_x |F_n(x) - \Phi(x)| \to 0$. Hai đối số của $\Phi$ trong $N_n(a, b)$ là $x_b + \frac h2$ và $x_{a-1} + \frac h2$. Đạo hàm của $\Phi$ là $\varphi \le \frac{1}{\sqrt{2\pi}} < \frac12$, nên một phép dịch $\frac h2$ làm $\Phi$ thay đổi ít hơn $\frac h4$. Do đó hiệu trong phát biểu không vượt quá $2\varepsilon_n + \frac h2$, với mọi $a \le b$, và đại lượng này tiến về 0.
:::

::: lean prop:normal-approximation-binomial
:::

Mệnh đề chứng minh rằng phép hiệu chỉnh không gây hại. Giá trị của nó nằm ở độ lớn của sai số. Khi $p = \frac12$, sai số khi có hiệu chỉnh có bậc $\frac1n$, trong khi sai số khi không có nó có bậc $\frac{1}{\sqrt n}$. Với các $p$ khác, phép hiệu chỉnh loại bỏ sai số bậc $\frac{1}{\sqrt n}$ đến từ các hộp, và để lại sai số đến từ độ lệch. Cùng phép hiệu chỉnh đó áp dụng cho mọi biến nhận giá trị nguyên, chẳng hạn một số đếm Poisson hay tổng các con xúc xắc.

::: figure fig:clt-continuity-correction {fig=p1-continuity-correction width=1}
Hiệu chỉnh liên tục cho $S$ có phân phối nhị thức với các tham số 20 và $\frac12$. Mỗi xác suất $\mathbb{P}(S = k)$ là một hộp rộng 1 có tâm tại $k$; các hộp với $k \le 8$ được tô. Vùng tô màu dưới đường cong chuẩn kết thúc tại $8.5$. Chính xác: $\mathbb{P}(S \le 8) = 0.2517$. Không có hiệu chỉnh, $\Phi\big(\frac{8 - 10}{\sqrt5}\big) = 0.1855$; có hiệu chỉnh, $\Phi\big(\frac{8.5 - 10}{\sqrt5}\big) = 0.2512$.
:::

Các ví dụ trước được cải thiện theo cùng cách. Với 10000 lần tung của @ex:clt-tosses, khoảng $[4949.5, 5050.5]$ cho $\Phi(1.01) - \Phi(-1.01) = 0.6875$, bằng giá trị chính xác đến bốn chữ số. Với 600 con xúc xắc của @ex:clt-dice-600, tổng có bước nhảy 1, và $\mathbb{P}(S_{600} \ge 2150) \approx 1 - \Phi\big(\frac{2149.5 - 2100}{41.83}\big) = 0.11835$, so với giá trị chính xác $0.11838$.

::: example ex:clt-airline (Bán vé vượt số ghế)
Một hãng hàng không bán 320 vé cho một chuyến bay có 300 ghế. Mỗi hành khách đến với xác suất $0.9$, độc lập với những người khác. Xác suất để số hành khách đến nhiều hơn số ghế là bao nhiêu?

Số hành khách $S$ có phân phối nhị thức với kỳ vọng 288 và độ lệch chuẩn $\sqrt{320 \cdot 0.9 \cdot 0.1} = 5.367$. Với hiệu chỉnh liên tục,
$$ \mathbb{P}(S \ge 301) \approx 1 - \Phi\Big(\frac{300.5 - 288}{5.367}\Big) = 1 - \Phi(2.329) \approx 0.0099 . $$
Giá trị chính xác là $0.0068$. Sai số tuyệt đối nhỏ, $0.003$, nhưng sai số tương đối là 45 phần trăm. Phân phối nhị thức với $p = 0.9$ lệch sang trái, nên đuôi phải của nó mỏng hơn đuôi chuẩn. Ở xa trong một đuôi, xấp xỉ chuẩn cho đúng bậc độ lớn, nhưng không cho đúng các chữ số. Để quyết định về rủi ro bán vé vượt số ghế, hãy tính tổng nhị thức chính xác.
:::

## Khoảng tin cậy

Ứng dụng quan trọng nhất của định lý là cho độ lớn của sai số của một trung bình mẫu. Luật yếu nói rằng $\overline{X}_n$ gần $\mu$. Định lý giới hạn trung tâm nói gần đến mức nào: $\overline{X}_n - \mu$ xấp xỉ chuẩn với độ lệch chuẩn $\frac{\sigma}{\sqrt n}$, nên
$$ \mathbb{P}\Big(|\overline{X}_n - \mu| \le 1.96 \frac{\sigma}{\sqrt n}\Big) = \mathbb{P}(|Z_n| \le 1.96) \to \Phi(1.96) - \Phi(-1.96) = 0.95 . $$
Thường thì $\sigma$ cũng chưa biết. Thay nó bằng độ lệch chuẩn mẫu
$$ s_n = \sqrt{\frac{1}{n - 1} \sum_{i=1}^n (X_i - \overline{X}_n)^2} , $$
hội tụ hầu chắc chắn đến $\sigma$ theo luật mạnh (@exr:clt-sample-sd). Đại lượng $\frac{s_n}{\sqrt n}$ là **sai số chuẩn** của trung bình.

::: definition def:confidence-interval (Khoảng tin cậy)
Cho $\theta$ là một số chưa biết, và cho $L$ và $U$ là các biến ngẫu nhiên, tính từ dữ liệu, với $L \le U$. Khoảng $[L, U]$ là một **khoảng tin cậy** cho $\theta$ với mức $1 - \alpha$ khi $\mathbb{P}(L \le \theta \le U) \ge 1 - \alpha$. Một dãy khoảng $[L_n, U_n]$ có mức tiệm cận $1 - \alpha$ khi $\mathbb{P}(L_n \le \theta \le U_n) \to 1 - \alpha$.
:::

::: lean def:confidence-interval
:::

Với dữ liệu i.i.d. có phương sai hữu hạn, khoảng
$$ \overline{X}_n \pm 1.96 \, \frac{s_n}{\sqrt n} $$ {#eq:clt-interval}
có mức tiệm cận $0.95$. Với $\sigma$ thay cho $s_n$, đây là phép tính ở trên. Việc đổi từ $\sigma$ sang $s_n$ là một phiên bản của @prop:clt-affine trong đó thừa số $\frac{\sigma}{s_n}$ là ngẫu nhiên. Đó là định lý Slutsky, mà Tập P3 chứng minh. Với các mức khác, thay $1.96$ bằng số $z$ với $\Phi(z) = 1 - \frac\alpha2$, chẳng hạn $z = 1.645$ cho 90 phần trăm và $z = 2.576$ cho 99 phần trăm.

Xác suất nói về quy trình, không nói về một khoảng cụ thể. Trước khi có dữ liệu, khoảng là ngẫu nhiên, và nó chứa $\mu$ với xác suất $0.95$. Sau khi có dữ liệu, khoảng đã cố định, và nó chứa $\mu$ hoặc không. @fig:clt-confidence-interval cho thấy 50 lần lặp lại quy trình.

::: figure fig:clt-confidence-interval {fig=p1-confidence-interval width=1}
Năm mươi khoảng tin cậy 95 phần trăm cho kỳ vọng của một con xúc xắc cân đối. Mỗi khoảng đến từ 50 lần gieo, theo @eq:clt-interval. Đường thẳng đứng là kỳ vọng thật $3.5$. Ba khoảng (các lần 21, 28 và 29, tô màu nhấn) không chứa nó; số kỳ vọng là $2.5$.
:::

Hàm Go `Coverage` của `examples/P1/galton` lặp lại quy trình nhiều lần và đếm các khoảng chứa $\mu$.

```go file=examples/P1/galton/galton.go region=interval
hits := 0
for r := 0; r < runs; r++ {
    sum, sumsq := 0.0, 0.0
    for i := 0; i < n; i++ {
        x := draw(rng)
        sum += x
        sumsq += x * x
    }
    mean := sum / float64(n)
    s := math.Sqrt((sumsq - float64(n)*mean*mean) / float64(n-1))
    if math.Abs(mean-mu) <= 1.96*s/math.Sqrt(float64(n)) {
        hits++
    }
}
return float64(hits) / float64(runs)
```

Phép kiểm thử sinh dữ liệu mũ với kỳ vọng 1, một phân phối lệch mạnh, và lập 10000 khoảng cho mỗi $n$. Độ phủ là $0.813$ với $n = 5$, $0.919$ với $n = 30$ và $0.948$ với $n = 1000$. Mức $0.95$ chỉ đúng trong giới hạn, và với một phân phối lệch, giới hạn đến chậm.

::: example ex:clt-poll (Cuộc thăm dò, lần thứ ba)
Với cuộc thăm dò của @ex:lln-poll, tỉ lệ mẫu $\hat p$ có độ lệch chuẩn $\sqrt{p(1 - p)/n} \le \frac{1}{2\sqrt n}$. Sai số không quá 3 điểm phần trăm với xác suất khoảng 95 phần trăm khi $1.96 \cdot \frac{1}{2\sqrt n} \le 0.03$, tức là
$$ n \ge \Big(\frac{1.96}{0.06}\Big)^2 = 1067.1 . $$
Vậy 1068 người là đủ, so với 2050 từ bất đẳng thức Hoeffding (@ex:lln-poll-hoeffding) và 5556 từ bất đẳng thức Chebyshev. Đây là cỡ của các cuộc thăm dò thực tế. Cái giá là bảo đảm bây giờ chỉ là xấp xỉ: nó là một giới hạn, không phải một bất đẳng thức.
:::

::: example ex:clt-monte-carlo (Khoảng sai số cho Monte Carlo)
Trong @alg:monte-carlo cho $\pi$, mỗi mẫu $Y = 4 \cdot \mathbf{1}\{U^2 + V^2 \le 1\}$ có độ lệch chuẩn $\sigma = 4\sqrt{\frac\pi4(1 - \frac\pi4)} \approx 1.642$. Để sai số không quá $0.01$ với xác suất khoảng 95 phần trăm, ta cần $1.96 \cdot \frac{1.642}{\sqrt n} \le 0.01$, nên $n \approx 103{,}600$. Bất đẳng thức Hoeffding, chỉ biết rằng $Y$ nằm trong $[0, 4]$, đòi hỏi $295{,}111$ điểm. Trong thực hành $\sigma$ chưa biết, và chương trình báo cáo ước lượng $\pm 1.96$ sai số chuẩn. Cột cuối của bảng trong @sec:lln-monte-carlo chính là sai số chuẩn đó.
:::

::: pitfall pit:clt-approximate-coverage (Mức chỉ là xấp xỉ)
Khoảng @eq:clt-interval không chứa $\mu$ với xác suất $0.95$ khi $n$ cố định. Với các mẫu nhỏ từ một phân phối lệch, nó trượt thường xuyên hơn nhiều, như phép kiểm thử của `Coverage` cho thấy. Với một đuôi nặng, mẫu có thể không chứa giá trị lớn nào, và khi đó $s_n$ nhỏ hơn $\sigma$ nhiều. Với phương sai vô hạn, khoảng không có ý nghĩa. Ngoài ra, định lý cần các quan sát độc lập: nếu dữ liệu tương quan dương, sai số thật lớn hơn $\frac{s_n}{\sqrt n}$, và khoảng quá ngắn.
:::

::: check chk:clt-uses
1. Hãy xấp xỉ xác suất có nhiều nhất 40 lần mặt ngửa trong 100 lần tung một đồng xu cân đối, có và không có hiệu chỉnh liên tục.
2. Một mẫu gồm 400 phép đo có trung bình $12.3$ và độ lệch chuẩn $2.0$. Hãy cho một khoảng tin cậy 95 phần trăm cho kỳ vọng thật.
3. Một cuộc thăm dò phải hỏi bao nhiêu người để sai số không quá 1 điểm phần trăm với xác suất khoảng 95 phần trăm?
:::

---
title: Tâm và độ phân tán
source: content/P2-statistics/01-descriptive-statistics/02-desc-summaries.md
source_hash: "3184e2e2"
translator: agent
reviewed_by: ""
---

Một số tóm tắt về tâm là một số đại diện cho toàn bộ dữ liệu. S22 đưa ra hai số như vậy, trung bình và trung vị, và nói rằng trung vị bền vững trước các giá trị bất thường còn trung bình thì không. Mục này nói mỗi số giỏi nhất ở việc gì, thêm một số tóm tắt nằm giữa hai số đó, và làm tương tự cho độ phân tán. Ta viết dữ liệu đã sắp xếp là $x_{(1)} \le x_{(2)} \le \cdots \le x_{(n)}$; Mục 3 nghiên cứu chúng như các biến ngẫu nhiên.

## Trung bình và trung vị

Trung bình của dữ liệu là $\bar{x} = \frac1n \sum_{i=1}^n x_i$. Trung vị của dữ liệu là giá trị ở giữa $x_{((n+1)/2)}$ khi $n$ lẻ, và là trung bình $\frac12 (x_{(n/2)} + x_{(n/2+1)})$ của hai giá trị ở giữa khi $n$ chẵn. Mỗi số là tâm tốt nhất theo cách đo khoảng cách của riêng nó.

::: proposition prop:desc-mean-minimizes (Trung bình cực tiểu hóa tổng bình phương các độ lệch)
Với mọi số thực $x_1, \ldots, x_n$ và $c$,
$$ \sum_{i=1}^n (x_i - c)^2 = \sum_{i=1}^n (x_i - \bar{x})^2 + n (\bar{x} - c)^2 . $$
Vậy tổng bình phương các độ lệch so với $c$ nhỏ nhất tại $c = \bar{x}$, và chỉ tại đó.
:::

::: proof
Viết $x_i - c = (x_i - \bar{x}) + (\bar{x} - c)$ và khai triển bình phương. Tổng các số hạng chéo là $2 (\bar{x} - c) \sum_i (x_i - \bar{x})$, và $\sum_i (x_i - \bar{x}) = n\bar{x} - n\bar{x} = 0$. Số hạng cuối $n (\bar{x} - c)^2$ dương trừ khi $c = \bar{x}$.
:::

::: proposition prop:desc-median-minimizes (Một trung vị cực tiểu hóa tổng các độ lệch tuyệt đối)
Đặt $g(c) = \sum_{i=1}^n \lvert x_i - c \rvert$. Nếu $n$ lẻ, $g$ đạt giá trị nhỏ nhất chỉ tại trung vị $x_{((n+1)/2)}$. Nếu $n$ chẵn, $g$ đạt giá trị nhỏ nhất tại mọi điểm của khoảng $[x_{(n/2)}, x_{(n/2+1)}]$, và do đó tại trung vị.
:::

::: proof
Mỗi số hạng $\lvert x_i - c \rvert$ là một hàm liên tục của $c$ với hệ số góc $-1$ khi $c < x_i$ và $+1$ khi $c > x_i$. Vậy $g$ liên tục và tuyến tính từng khúc. Tại một điểm $c$ không phải là một giá trị dữ liệu, hệ số góc của nó là $L(c) - R(c)$, trong đó $L(c)$ là số giá trị nằm dưới $c$ và $R(c) = n - L(c)$ là số giá trị nằm trên $c$. Hệ số góc âm khi có ít hơn $\frac{n}{2}$ giá trị nằm dưới $c$, và dương khi có nhiều hơn $\frac{n}{2}$ giá trị như vậy. Với $n$ lẻ, hệ số góc đổi dấu tại $x_{((n+1)/2)}$, nên $g$ giảm cho đến điểm này và tăng sau nó. Với $n$ chẵn, hệ số góc bằng 0 giữa $x_{(n/2)}$ và $x_{(n/2+1)}$, nên $g$ không đổi ở đó. Nó giảm trước khoảng này và tăng sau khoảng này.
:::

@fig:desc-mean-median biểu diễn hai hàm này cho dữ liệu giấc ngủ. Tổng bình phương là một parabol có đỉnh tại $\bar{x} = 1.58$. Tổng các giá trị tuyệt đối là một đường gấp khúc có giá trị nhỏ nhất trên $[1.3, 1.3]$, tức là điểm duy nhất 1.3, vì hai giá trị ở giữa bằng nhau.

::: figure fig:desc-mean-median {fig=p2-desc-mean-median width=1}
Dữ liệu giấc ngủ. (a) Tổng bình phương các độ lệch $\sum_i (x_i - c)^2$, một parabol có giá trị nhỏ nhất tại trung bình $1.58$. (b) Tổng các độ lệch tuyệt đối $\sum_i \lvert x_i - c \rvert$, một đường gấp khúc có một góc tại mỗi giá trị dữ liệu và có giá trị nhỏ nhất tại trung vị $1.3$.
:::

Hai mệnh đề giải thích cách hành xử của hai số tóm tắt. Một giá trị nằm xa thêm một bình phương lớn vào tổng thứ nhất. Để làm bình phương đó nhỏ đi, điểm cực tiểu dịch về phía giá trị đó. Trong tổng thứ hai, một giá trị nằm xa chỉ thêm một hệ số góc $\pm 1$, giống như một giá trị nằm gần. Vậy trung vị không quan tâm một giá trị nằm xa đến đâu, mà chỉ quan tâm nó nằm ở phía nào.

## Trung bình cắt tỉa

Trung bình dùng mọi giá trị với trọng số bằng nhau, còn trung vị chỉ dùng một hoặc hai giá trị ở giữa. Một trung bình cắt tỉa bỏ đi một phần cố định các giá trị ở mỗi đầu và lấy trung bình của phần còn lại.

::: definition def:desc-trimmed-mean (Trung bình cắt tỉa)
Cho $0 \le \alpha < \frac12$ và $g = \lfloor \alpha n \rfloor$. **Trung bình cắt tỉa** của dữ liệu ở mức $\alpha$ là
$$ \bar{x}_\alpha = \frac{1}{n - 2g} \sum_{i = g + 1}^{n - g} x_{(i)} , $$
trung bình của các giá trị còn lại sau khi bỏ $g$ giá trị nhỏ nhất và $g$ giá trị lớn nhất.
:::

Với $\alpha = 0$, trung bình cắt tỉa là trung bình. Khi $\alpha$ gần $\frac12$, nó chỉ giữ một hoặc hai giá trị ở giữa, nên nó là trung vị. Các mức $\alpha = 0.1$ và $\alpha = 0.2$ thường được dùng. Giám khảo môn nhảy cầu và trượt băng nghệ thuật dùng cùng ý tưởng này khi họ bỏ điểm cao nhất và điểm thấp nhất. Mã lệnh sắp xếp dữ liệu và cộng phần ở giữa:

```go file=examples/P2/describe/describe.go region=trimmed
g := int(math.Floor(alpha * float64(len(s)))) // removed at each end
sum := 0.0
for _, x := range s[g : len(s)-g] {
    sum += x
}
return sum / float64(len(s)-2*g)
```

Một số tóm tắt bền vững trước các giá trị bất thường khi một vài giá trị nằm xa không thể dịch chuyển nó đi xa. Tên gọi trong S22 là một thống kê bền vững. Một cách đo điều này là phần nhỏ nhất của các giá trị mà ta phải thay đổi để dịch chuyển số tóm tắt đi xa tùy ý. Với trung bình, phần đó là $\frac1n$: một giá trị dời đến $10^9$ làm trung bình dịch đi khoảng $\frac{10^9}{n}$. Với trung bình cắt tỉa ở mức $\alpha$, phần đó là $\frac{g + 1}{n}$, khoảng $\alpha$. Với trung vị, phần đó khoảng $\frac12$. @fig:desc-trimmed dời hiệu số giờ ngủ lớn nhất từ 4.6 đến 20 và theo dõi ba số tóm tắt.

::: figure fig:desc-trimmed {fig=p2-desc-trimmed width=1}
Dữ liệu giấc ngủ với giá trị lớn nhất $x_{(10)}$ dời từ 4.6 đến 20. Trung bình tăng theo một đường thẳng có hệ số góc $\frac{1}{10}$, từ 1.58 đến 3.12. Trung bình cắt tỉa ở mức $\alpha = 0.1$ giữ ở 1.4, và trung vị giữ ở 1.3.
:::

## Phương sai mẫu

Độ phân tán của dữ liệu quanh trung bình được đo bằng trung bình của bình phương các độ lệch. Với một mẫu, có hai phiên bản, với số chia $n$ và với số chia $n - 1$.

::: definition def:desc-sample-variance (Phương sai mẫu)
Cho $X_1, \ldots, X_n$ là một mẫu với $n \ge 2$. **Phương sai mẫu** là
$$ S_n^2 = \frac{1}{n - 1} \sum_{i=1}^n (X_i - \overline{X}_n)^2 , $$
và căn bậc hai $S_n$ của nó là độ lệch chuẩn mẫu. Cùng tổng đó chia cho $n$ được viết là $\hat{\sigma}_n^2$, nên $\hat{\sigma}_n^2 = \frac{n - 1}{n} S_n^2$.
:::

Trên dữ liệu, $s^2$ và $s$ là các giá trị của $S_n^2$ và $S_n$; $s$ là độ lệch chuẩn mẫu của S22. Số chia $n - 1$ có lý do của nó, và mệnh đề tiếp theo nêu lý do đó.

::: proposition prop:desc-variance-identity (Đồng nhất thức phương sai)
Với mọi số thực $x_1, \ldots, x_n$,
$$ \sum_{i=1}^n (x_i - \bar{x})^2 = \sum_{i=1}^n x_i^2 - n \bar{x}^2 . $$
Nếu $X_1, \ldots, X_n$ là một mẫu độc lập cùng phân phối từ một phân phối có phương sai $\sigma^2 < \infty$, thì $\mathbb{E}[S_n^2] = \sigma^2$ và $\mathbb{E}[\hat{\sigma}_n^2] = \frac{n - 1}{n} \sigma^2$.
:::

::: proof
Khẳng định thứ nhất là @prop:desc-mean-minimizes với $c = 0$. Với khẳng định thứ hai, gọi $\mu$ là kỳ vọng của phân phối và dùng @prop:desc-mean-minimizes với $c = \mu$:
$$ \sum_{i=1}^n (X_i - \mu)^2 = \sum_{i=1}^n (X_i - \overline{X}_n)^2 + n (\overline{X}_n - \mu)^2 . $$
Lấy kỳ vọng. Vế trái có kỳ vọng $n \sigma^2$. Theo @thm:variance-of-sum, trung bình $\overline{X}_n$ có phương sai $\frac{\sigma^2}{n}$, nên số hạng cuối có kỳ vọng $\sigma^2$. Vậy tổng ở giữa có kỳ vọng $(n - 1) \sigma^2$, và chia cho $n - 1$ ta được $\mathbb{E}[S_n^2] = \sigma^2$.
:::

Các độ lệch $X_i - \overline{X}_n$ được đo từ trung bình mẫu, mà theo @prop:desc-mean-minimizes nằm gần dữ liệu hơn $\mu$. Vậy trung bình chúng hơi quá nhỏ, và số chia $n - 1$ hiệu chỉnh điều đó. Theo ngôn ngữ của Chương 3, $S_n^2$ là một ước lượng không chệch của $\sigma^2$ còn $\hat{\sigma}_n^2$ thì không. Với $n = 10$, sự khác biệt là 5 phần trăm trong độ lệch chuẩn. Bảng năm 1908 của Student cho độ lệch chuẩn của các hiệu số giờ ngủ là 1.17, với số chia $n$; với $n - 1$, nó là 1.23.

## Tính phương sai

Đồng nhất thức $\sum (x_i - \bar{x})^2 = \sum x_i^2 - n\bar{x}^2$ gợi ý một chương trình đọc dữ liệu một lần và cộng các giá trị và bình phương của chúng. Đó là công thức của nhiều máy tính bỏ túi cũ:

```go file=examples/P2/describe/describe.go region=onepass
for _, x := range xs {
    s += x
    s2 += x * x
}
mean = s / n
variance = (s2 - n*mean*mean) / (n - 1)
```

Trong số học chính xác, công thức này đúng. Trong số học dấu phẩy động, nó có thể sai. Lấy bốn giá trị $10^9 + 4$, $10^9 + 7$, $10^9 + 13$ và $10^9 + 16$, với phương sai mẫu $\frac{36 + 9 + 9 + 36}{3} = 30$. Tổng bình phương gần $4 \cdot 10^{18}$, và một số float64 gần $4 \cdot 10^{18}$ có khoảng cách giữa hai số kề nhau là 512. Hiệu của hai số lớn không giữ được chữ số đúng nào, và chương trình in ra $-170.67$, một phương sai âm.

Phương pháp hai lượt tính $\bar{x}$ trước rồi tính $\sum (x_i - \bar{x})^2$. Phương pháp này chính xác, nhưng nó đọc dữ liệu hai lần, và nó không thể làm việc trên một dòng giá trị không được lưu lại. B. P. Welford đưa ra một phép cập nhật giữ trung bình và tổng bình phương các độ lệch khi các giá trị lần lượt đến [@welford1962].

::: algorithm alg:desc-welford (Phương pháp Welford)
Đầu vào: các giá trị $x_1, x_2, \ldots$, lần lượt từng giá trị. Đầu ra: sau $k$ giá trị, trung bình $m_k$ của chúng và $M_k = \sum_{i \le k} (x_i - m_k)^2$.

1. Bắt đầu với $k = 0$, $m_0 = 0$ và $M_0 = 0$.
2. Với mỗi giá trị mới $x$, tăng $k$ thêm 1 và đặt $d = x - m_{k-1}$.
3. Đặt $m_k = m_{k-1} + \frac{d}{k}$.
4. Đặt $M_k = M_{k-1} + d \, (x - m_k)$.
5. Phương sai mẫu của $k$ giá trị đầu tiên là $\frac{M_k}{k - 1}$ với $k \ge 2$.
:::

```go file=examples/P2/describe/describe.go region=welford
w.n++
d := x - w.mean            // the distance to the old mean
w.mean += d / float64(w.n) // the new mean
w.m2 += d * (x - w.mean)   // old distance times new distance
```

Phép cập nhật trung bình là trung bình của $k - 1$ giá trị và một giá trị nữa, với các trọng số $\frac{k-1}{k}$ và $\frac1k$. Với phép cập nhật $M_k$, áp dụng @prop:desc-mean-minimizes cho $k - 1$ giá trị đầu tiên với $c = m_k$, và cộng thêm số hạng của $x_k$:
$$ M_k = M_{k-1} + (k - 1)(m_{k-1} - m_k)^2 + (x_k - m_k)^2 . $$
Ở đây $m_{k-1} - m_k = -\frac{d}{k}$ và $x_k - m_k = \frac{k-1}{k} d$. Hai số hạng được cộng thêm là $\frac{(k-1) d^2}{k^2} + \frac{(k-1)^2 d^2}{k^2} = \frac{k - 1}{k} d^2 = d \, (x_k - m_k)$, như ở bước 4.

Phương pháp này không bao giờ tạo ra một bình phương lớn. Nó làm việc với các khoảng cách $d$ đến trung bình hiện tại, có cỡ bằng độ phân tán. Trên bốn giá trị gần $10^9$, nó trả về 30. Các phép thử của gói cũng rút $10^5$ giá trị $10^9 + Z$ với $Z$ có phân phối chuẩn tắc. Ở đó phương pháp Welford khớp với phương sai thật đến 6 chữ số, còn công thức một lượt sai một thừa số lớn hơn $10^4$.

## Độ lệch tuyệt đối trung vị

Độ lệch chuẩn mẫu dùng các bình phương, nên một giá trị bất thường có thể làm nó lớn tùy ý. Khoảng tứ phân vị $Q_3 - Q_1$ của S13 bền vững trước các giá trị như vậy (xem khoảng tứ phân vị). Một cách đo bền vững thứ hai dùng trung vị hai lần.

::: definition def:desc-mad (Độ lệch tuyệt đối trung vị)
Cho $m$ là trung vị của dữ liệu $x_1, \ldots, x_n$. **Độ lệch tuyệt đối trung vị** là trung vị của các khoảng cách $\lvert x_1 - m \rvert, \ldots, \lvert x_n - m \rvert$. Ta viết nó là $\operatorname{MAD}$.
:::

Với dữ liệu chuẩn, MAD nhỏ hơn độ lệch chuẩn. Nếu $X$ có phân phối chuẩn với kỳ vọng $\mu$ và độ lệch chuẩn $\sigma$, thì trung vị của $\lvert X - \mu \rvert$ là $\sigma \, \Phi^{-1}(\frac34) \approx 0.6745 \, \sigma$. Vậy $1.4826 \cdot \operatorname{MAD}$ ước lượng $\sigma$ với dữ liệu chuẩn, và gói có thừa số này dưới dạng hằng số `MADNormal`.

::: example ex:desc-sleep-summaries (Các số tóm tắt của dữ liệu giấc ngủ)
Các hiệu số đã sắp xếp là 0.0, 0.8, 1.0, 1.2, 1.3, 1.3, 1.4, 1.8, 2.4, 4.6. Tổng của chúng là 15.8, nên $\bar{x} = 1.58$, và hai giá trị ở giữa cho trung vị $1.3$. Với trung bình cắt tỉa ở mức $\alpha = 0.1$, $g = 1$: ta bỏ 0.0 và 4.6 và được $\frac{11.2}{8} = 1.4$.

Bình phương các độ lệch so với 1.58 có tổng 13.616, nên $s^2 = \frac{13.616}{9} = 1.513$ và $s = 1.230$. Các khoảng cách đến trung vị 1.3, đã sắp xếp, là 0, 0, 0.1, 0.1, 0.3, 0.5, 0.5, 1.1, 1.3, 3.3. Trung vị của chúng là $\operatorname{MAD} = 0.4$, và $1.4826 \cdot 0.4 = 0.59$. Các tứ phân vị của S13 là $Q_1 = 1.0$ và $Q_3 = 1.8$, nên khoảng tứ phân vị là 0.8.

Các cách đo độ phân tán bền vững, 0.59 và $\frac{0.8}{1.349} = 0.59$, khớp với nhau và bằng một nửa $s = 1.23$. Giá trị 4.6 chiếm 9.1 trong 13.616 của tổng bình phương.
:::

Thừa số $1.349$ là $2 \, \Phi^{-1}(\frac34)$, khoảng tứ phân vị của phân phối chuẩn tắc. Khi MAD đã nhân hệ số và khoảng tứ phân vị đã nhân hệ số nhỏ hơn nhiều so với $s$, một vài giá trị nằm xa chiếm phần lớn tổng bình phương. Đây là lý do để xem xét các giá trị đó trước khi dùng $s$.

::: pitfall pit:desc-two-mads (Hai số tóm tắt cùng được gọi là MAD)
S13 định nghĩa độ lệch tuyệt đối trung bình, trung bình của các khoảng cách đến trung bình. Mục này định nghĩa độ lệch tuyệt đối trung vị, trung vị của các khoảng cách đến trung vị. Cả hai đều được gọi là MAD trong một số sách và chương trình. Với dữ liệu giấc ngủ, số thứ nhất là 0.81 và số thứ hai là 0.4. Hãy nói rõ bạn dùng số nào.
:::

::: check chk:desc-summaries
1. Tìm trung bình, trung vị và trung bình cắt tỉa ở mức $\alpha = 0.2$ của dữ liệu 2, 3, 3, 4, 5, 6, 30.
2. Với cùng dữ liệu đó, tìm $s^2$ và MAD.
3. Chứng minh rằng cộng cùng một số $b$ vào mọi giá trị làm trung bình, trung vị và trung bình cắt tỉa dịch đi $b$, và giữ nguyên $s^2$ và MAD.
:::

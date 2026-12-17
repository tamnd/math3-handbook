---
title: "Mẫu ngẫu nhiên đơn giản và các tầng"
source: content/S22-statistics/01-studies-experiments/02-sty-random.md
source_hash: "9bbd81a0"
translator: agent
reviewed_by: ""
---

Một cô giáo có một lớp 30 học sinh và muốn hỏi 5 em về bài tập về nhà. Cô có thể hỏi 5 em ngồi bàn đầu. Nhưng học sinh ngồi bàn đầu có thể khác các bạn còn lại, và cô có thể vô tình thiên vị một số em. Một cách làm công bằng loại bỏ sự lựa chọn của chính cô khỏi quá trình. Cô viết 30 cái tên lên những tấm thẻ giống nhau, trộn chúng trong một cái hộp và rút ra 5 thẻ. Đây là mẫu ngẫu nhiên của S13 (@def:smp-random). Trong mục này ta đặt cho nó một tên gọi chính xác và chứng minh “công bằng” có nghĩa là gì đối với nó.

## Mẫu ngẫu nhiên đơn giản

::: definition def:sty-srs (Mẫu ngẫu nhiên đơn giản)
Một **mẫu ngẫu nhiên đơn giản** gồm $n$ phần tử từ một tổng thể có $N$ phần tử được chọn sao cho mỗi nhóm trong $\binom{N}{n}$ nhóm $n$ phần tử đều có cùng xác suất là mẫu.
:::

Rút tên từ một cái hộp cho một mẫu ngẫu nhiên đơn giản, nếu các thẻ giống nhau và được trộn đều. Một máy tính rút $n$ số khác nhau từ 1 đến $N$ cũng vậy. Lớp học ở trên có $\binom{30}{5} = 142506$ nhóm 5 em có thể có, và mỗi nhóm là mẫu với xác suất $\frac{1}{142506}$.

::: proposition prop:sty-srs-chance (Mỗi phần tử có cùng cơ hội)
Trong một mẫu ngẫu nhiên đơn giản gồm $n$ phần tử từ một tổng thể có $N$ phần tử, mỗi phần tử của tổng thể nằm trong mẫu với xác suất $\frac{n}{N}$.
:::

::: proof
Cố định một phần tử $M$. Một nhóm $n$ phần tử chứa $M$ gồm $M$ và $n - 1$ phần tử trong $N - 1$ phần tử còn lại. Vậy có $\binom{N-1}{n-1}$ nhóm như thế. Mỗi nhóm là mẫu với cùng một xác suất, nên xác suất để $M$ nằm trong mẫu là
$$ \frac{\binom{N-1}{n-1}}{\binom{N}{n}} = \frac{(N-1)\cdots(N-n+1)}{(n-1)\cdots 1} \cdot \frac{n \cdots 1}{N (N-1)\cdots(N-n+1)} = \frac{n}{N} . $$
:::

Với lớp học này, mỗi học sinh được hỏi với xác suất $\frac{5}{30} = \frac{1}{6}$. Thật vậy, $\binom{29}{4} = 23751$ trong số 142506 nhóm chứa một học sinh cho trước, và $\frac{23751}{142506} = \frac{1}{6}$.

Mệnh đề đảo của mệnh đề này là sai. Một cách chọn có thể cho mỗi phần tử cùng một cơ hội mà vẫn không phải là mẫu ngẫu nhiên đơn giản. Xếp 30 học sinh thành 6 hàng, mỗi hàng 5 em, rồi gieo một con xúc xắc để chọn một hàng. Mỗi học sinh được chọn với xác suất $\frac16$, nhưng một nhóm 5 em từ các hàng khác nhau không bao giờ có thể là mẫu. Các công thức ở những chương sau dành cho mẫu ngẫu nhiên đơn giản, không dành cho những thiết kế như thế.

## Khung chọn mẫu

Để rút tên từ một cái hộp, ta cần một tấm thẻ cho mỗi phần tử của tổng thể. Danh sách mà từ đó ta rút mẫu có tên gọi riêng.

::: definition def:sty-frame (Khung chọn mẫu)
**Khung chọn mẫu** của một cuộc khảo sát là danh sách các đơn vị mà từ đó ta rút mẫu, chẳng hạn một danh sách tên, địa chỉ hoặc số điện thoại.
:::

Trong một cuộc khảo sát hoàn hảo, khung chọn mẫu chính là tổng thể. Trên thực tế chúng khác nhau, như @fig:sty-frame cho thấy. Một danh sách số điện thoại bỏ sót những người không có điện thoại. Một danh sách địa chỉ bỏ sót những người vô gia cư và có thể chứa những ngôi nhà bỏ trống. Một mẫu ngẫu nhiên đơn giản từ khung chọn mẫu là công bằng đối với khung, nhưng nó không thể chạm tới những phần tử mà khung bỏ sót. Nếu những phần tử đó khác với phần còn lại, mẫu đã bị lệch trước khi câu hỏi đầu tiên được đặt ra. Mục sau sẽ quay lại điều này.

::: figure fig:sty-frame {fig=s22-sty-frame width=1}
Tổng thể và khung chọn mẫu. Một mẫu từ khung chỉ chạm tới phần được tô của tổng thể.
:::

## Mẫu phân tầng

Một mẫu ngẫu nhiên đơn giản của một trường học có thể tình cờ chứa ít học sinh của một khối lớp. @fig:sty-samples (a) cho thấy một trường hợp như vậy: một tổng thể 60 phần tử trong ba nhóm 10, 20 và 30, và một mẫu ngẫu nhiên đơn giản gồm 12 phần tử với 4, 3 và 5 phần tử từ ba nhóm. Nếu các nhóm khác nhau, sự mất cân đối này làm tăng sai số của ước lượng. Một mẫu phân tầng ngăn được điều đó.

::: definition def:sty-stratified (Mẫu phân tầng)
Chia một tổng thể thành các nhóm không giao nhau và cùng nhau chứa mọi phần tử. Các nhóm này được gọi là các **tầng**. Một **mẫu phân tầng** là một mẫu gồm một mẫu ngẫu nhiên đơn giản từ mỗi tầng, tất cả được rút độc lập. Mẫu có **phân bổ theo tỉ lệ** khi cỡ của phần lấy từ mỗi tầng tỉ lệ với cỡ của tầng đó.
:::

Với phân bổ theo tỉ lệ, mẫu 12 phần tử từ tổng thể 60 phần tử lấy $\frac{12}{60} = \frac15$ của mỗi tầng: 2, 4 và 6 phần tử, như trong @fig:sty-samples (b).

::: figure fig:sty-samples {fig=s22-sty-samples width=1}
Một tổng thể 60 phần tử trong ba tầng có 10, 20 và 30 phần tử, mỗi hàng chấm ứng với 10 phần tử. Các chấm tô đặc là mẫu 12 phần tử. (a) Một mẫu ngẫu nhiên đơn giản. (b) Một mẫu phân tầng với phân bổ theo tỉ lệ.
:::

::: proposition prop:sty-strata (Phân bổ theo tỉ lệ)
Một tổng thể có $N$ phần tử được chia thành các tầng có $N_1, \ldots, N_k$ phần tử. Một mẫu phân tầng với phân bổ theo tỉ lệ lấy $n_h = \frac{n N_h}{N}$ phần tử từ tầng $h$, trong đó $n = n_1 + \cdots + n_k$ và mỗi $n_h$ là một số tự nhiên. Khi đó:

1. mỗi phần tử của tổng thể nằm trong mẫu với xác suất $\frac{n}{N}$;
2. nếu $\bar{x}_h$ là trung bình của một biến trong phần của mẫu lấy từ tầng $h$, thì trung bình của cả mẫu là $\sum_{h=1}^{k} \frac{N_h}{N}\, \bar{x}_h$.
:::

::: proof
1. Một phần tử của tầng $h$ chỉ có thể vào mẫu qua mẫu ngẫu nhiên đơn giản gồm $n_h$ phần tử từ $N_h$ phần tử của tầng đó. Theo @prop:sty-srs-chance, xác suất của nó là $\frac{n_h}{N_h} = \frac{n N_h}{N} \cdot \frac{1}{N_h} = \frac{n}{N}$.

2. Phần lấy từ tầng $h$ có $n_h$ giá trị với trung bình $\bar{x}_h$, nên tổng của chúng là $n_h \bar{x}_h$. Tổng của cả $n$ giá trị là $\sum_h n_h \bar{x}_h$, và trung bình là
$$ \frac{1}{n} \sum_{h=1}^{k} n_h \bar{x}_h = \frac{1}{n} \sum_{h=1}^{k} \frac{n N_h}{N}\, \bar{x}_h = \sum_{h=1}^{k} \frac{N_h}{N}\, \bar{x}_h . $$
:::

Phần 2 nói rằng trung bình mẫu gán cho mỗi tầng trọng số bằng phần của tầng đó trong tổng thể. Trung bình của tổng thể là $\sum_h \frac{N_h}{N} \mu_h$, trong đó $\mu_h$ là trung bình của tầng $h$, theo @prop:smp-parts của S13. Vậy mỗi phần của mẫu ước lượng đúng phần tương ứng của tổng thể, với trọng số đúng.

::: example ex:sty-strata (Thời gian đọc sách trong một trường học)
Một trường có 200 học sinh ở các khối dưới, 300 ở các khối giữa và 500 ở các khối trên. Trường muốn một mẫu 50 em. Phân bổ theo tỉ lệ lấy $\frac{50}{1000} = \frac{1}{20}$ của mỗi tầng: 10, 15 và 25 học sinh. Giả sử ba phần báo cáo thời gian đọc trung bình là 90, 70 và 40 phút mỗi tuần. Các số này là giả định. Ước lượng của trung bình toàn trường là
$$ 0.2 \cdot 90 + 0.3 \cdot 70 + 0.5 \cdot 40 = 18 + 21 + 20 = 59 \text{ phút}. $$
:::

Mẫu phân tầng của @fig:sty-samples (b) cho mỗi phần tử cơ hội $\frac15$, như một mẫu ngẫu nhiên đơn giản. Nhưng nó không phải là một mẫu ngẫu nhiên đơn giản: một nhóm 12 phần tử không có phần tử nào của tầng thứ nhất có xác suất 0. Đây chính là ý đồ của thiết kế. Các tầng hữu ích khi các phần tử trong cùng một tầng giống nhau còn các tầng thì khác nhau, như học sinh ở các lứa tuổi khác nhau.

::: check chk:sty-random
1. Một câu lạc bộ có 40 thành viên, và một mẫu ngẫu nhiên đơn giản gồm 8 người được chọn. Xác suất để một thành viên cho trước được chọn là bao nhiêu? Có bao nhiêu mẫu có thể có? Hãy viết đáp số dưới dạng một hệ số nhị thức.
2. Một công ty có 120 nhân viên văn phòng và 480 công nhân nhà máy. Công ty muốn một mẫu phân tầng 50 người với phân bổ theo tỉ lệ. Công ty hỏi bao nhiêu người thuộc mỗi loại?
3. Một thành phố lấy danh sách tất cả các hộ gia đình có điện thoại cố định làm khung chọn mẫu. Hãy nêu một nhóm của tổng thể mà khung này bỏ sót.
:::

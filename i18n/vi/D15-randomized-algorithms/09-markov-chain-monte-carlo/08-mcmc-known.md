---
title: "Những điều đã biết"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/08-mcmc-known.md
source_hash: "d7200ce8"
translator: agent
reviewed_by: ""
---

Với mô hình hạt cứng, @prop:mcmc-hardcore-fast cho trộn nhanh với $\lambda < 1/(\Delta - 1)$, và @prop:mcmc-bipartite-bottleneck cho trộn chậm trên $K_{n, n}$ với mỗi $\lambda$ cố định, khi $\Delta = n$ tăng. Ranh giới thật sự với các đồ thị có bậc lớn nhất $\Delta \ge 3$ nằm tại **ngưỡng tính duy nhất**
$$
\lambda_c(\Delta)
    = \frac{(\Delta - 1)^{\Delta - 1}}{(\Delta - 2)^{\Delta}} .
$$
Đó là hoạt độ lớn nhất mà tại đó mô hình hạt cứng trên cây vô hạn có mọi bậc bằng $\Delta$ chỉ có một phân phối giới hạn, theo nghĩa của vật lý thống kê [@sly2010]. Viết $\lambda_c(\Delta) = \frac{1}{\Delta - 2} \big(1 + \frac{1}{\Delta - 2}\big)^{\Delta - 1}$. Thừa số cuối cùng tiến tới $e$, nên $\lambda_c(\Delta)$ xấp xỉ $e/(\Delta - 2)$ khi $\Delta$ lớn. Chương trình `TestNumbersThreshold` tính các giá trị dưới đây (@fig:mcmc-threshold).

| $\Delta$ | $\lambda_c(\Delta)$ | thập phân | $1/(\Delta - 1)$ | $e/(\Delta - 2)$ |
|---:|---:|---:|---:|---:|
| 3 | $4$ | 4.0000 | 0.5000 | 2.7183 |
| 4 | $27/16$ | 1.6875 | 0.3333 | 1.3591 |
| 5 | $256/243$ | 1.0535 | 0.2500 | 0.9061 |
| 6 | $3125/4096$ | 0.7629 | 0.2000 | 0.6796 |
| 8 | $7^7/6^8$ | 0.4903 | 0.1429 | 0.4530 |
| 10 | $9^9/8^{10}$ | 0.3608 | 0.1111 | 0.3398 |

::: figure fig:mcmc-threshold {fig=d15-mcmc-threshold width=0.8}
Ngưỡng tính duy nhất $\lambda_c(\Delta)$ với $\Delta = 3, \dots, 10$ (các điểm phía trên), đường cong $e/(\Delta - 2)$ (nét chấm), và cận $1/(\Delta - 1)$ của @prop:mcmc-hardcore-fast (các điểm phía dưới). Ghép cặp theo đường dừng lại ở xa phía dưới ngưỡng.
:::

Các kết quả dưới đây được phát biểu tính đến ngày 2026-12-31, và mỗi kết quả đến từ một bài báo mà chúng tôi nêu tên.

1. Dưới ngưỡng, Weitz đã đưa ra một thuật toán tất định xấp xỉ $Z(\lambda)$ trong phạm vi một thừa số $1 \pm \varepsilon$ trong thời gian đa thức với mỗi $\Delta$ cố định, trên các đồ thị có bậc lớn nhất $\Delta$ với $\lambda < \lambda_c(\Delta)$ [@weitz2006]. Anari, Liu và Oveis Gharan đã chứng minh rằng động lực học Glauber trộn trong thời gian đa thức trên toàn bộ miền này [@anariliuoveisgharan2020]. Chen, Liu và Vigoda đã cải tiến thời gian thành $O(n \ln n)$ với mỗi $\Delta$ cố định [@chenliuvigoda2021].
2. Trên ngưỡng, Sly đã chứng minh rằng với mỗi $\Delta \ge 3$ có một $\varepsilon(\Delta) > 0$ sao cho không thuật toán ngẫu nhiên đa thức nào xấp xỉ được $Z(\lambda)$ với $\lambda_c(\Delta) < \lambda < \lambda_c(\Delta) + \varepsilon(\Delta)$, trừ khi $\mathrm{NP} = \mathrm{RP}$ [@sly2010]. Miền $\Delta \ge 3$ là miền mà Galanis, Štefankovič và Vigoda phát biểu [@galanisstefankovicvigoda2016]. Sly và Sun đã chứng minh điều này với mọi $\lambda > \lambda_c(\Delta)$, trên các đồ thị có mọi bậc bằng $\Delta$ [@slysun2014]. Galanis, Štefankovič và Vigoda đã chứng minh điều tương tự cho mô hình Ising phản sắt từ [@galanisstefankovicvigoda2016].
3. Tại ngưỡng, Chen, Chen, Yin và Zhang đã chứng minh rằng động lực học Glauber với $\lambda = \lambda_c(\Delta)$ trộn trong thời gian đa thức, nhưng trên một số đồ thị nó không trộn trong thời gian gần tuyến tính [@chenchenyinzhang2025].

Vậy ngưỡng của mô hình hạt cứng đã được biết: dưới $\lambda_c(\Delta)$ và tại $\lambda_c(\Delta)$ có các bộ lấy mẫu chạy trong thời gian đa thức; trên ngưỡng, đếm gần đúng và lấy mẫu là khó trừ khi $\mathrm{NP} = \mathrm{RP}$. Tính khó ở đây được hiểu theo nghĩa của D12.

Với các cách tô màu, người ta biết ít hơn. Jerrum đã chứng minh thời gian trộn $O(n \ln n)$ với $q > 2\Delta$ [@jerrum1995], và @thm:mcmc-colourings là cận của ông. Vigoda đã chỉ ra rằng với $q > \frac{11}{6} \Delta$, động lực học Glauber trộn trong $O(n^2 \ln n)$ bước, bằng một xích tô màu lại các mảnh lớn hơn [@vigoda2000; @levin2017, Notes to Chapter 14]. Tính đến ngày 2026-12-31, cận tốt nhất đã được phản biện với mọi đồ thị có bậc lớn là của Carlson và Vigoda. Với mỗi $\Delta \ge 125$ cố định và $q \ge 1.809 \Delta$, động lực học Glauber trộn trong $O(n \ln n)$ bước [@carlsonvigoda2025]. Levin, Peres và Wilmer gọi câu hỏi liệu $q > \Delta + C$, với một hằng số $C$, có đủ cho trộn trong thời gian đa thức, hay thậm chí cho trộn trong $O(n \ln n)$ bước, là “một câu hỏi mở then chốt” (“a key open question”) [@levin2017, Notes to Chapter 14]. Chúng tôi không tìm thấy câu trả lời nào đã được phản biện cho câu hỏi này. Hai bản thảo cuối năm 2026, chưa được phản biện, tuyên bố các cận gần $\Delta$ hơn nhiều, và phần ghi chú của chương này mô tả chúng.

::: check chk:mcmc-known

1. Với $\Delta = 4$, số nào lớn hơn: cận $1/(\Delta - 1)$ hay $\lambda_c(\Delta)$, và lớn hơn bao nhiêu lần?
:::

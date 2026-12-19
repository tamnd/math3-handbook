---
title: Bài tập
source: content/P2-statistics/05-interval-estimation/exercises.md
source_hash: "b1820e8f"
translator: agent
reviewed_by: ""
---

::: exercise exr:cint-t-data {level=1}
Hãy đưa ra khoảng $t$ 95 phần trăm cho tuổi thọ trung bình của nhãn hiệu B từ mười viên pin của Ana trong @ex:cint-batteries. So sánh nó với khoảng $t$ cho nhãn hiệu A. Nếu hai khoảng như vậy chồng lên nhau, có suy ra được rằng hai trung bình có thể bằng nhau không?
:::

::: exercise exr:cint-variance {level=1}
Hãy đưa ra khoảng 90 phần trăm cho $\sigma^2$ và cho $\sigma$ từ tám viên pin của nhãn hiệu A ($s_1^2 = 3.945$), với $\chi^2_{7, 0.05} = 14.067$ và $\chi^2_{7, 0.95} = 2.167$.
:::

::: exercise exr:cint-wilson-eight {level=1}
Một cuộc khảo sát thấy 8 trong 20 học sinh đi bộ đến trường. Hãy đưa ra các khoảng Wald và Wilson 95 phần trăm cho tỉ lệ này, và so sánh tâm của chúng.
:::

::: exercise exr:cint-sleep-99 {level=2}
Với các hiệu số giấc ngủ, hãy đưa ra khoảng ghép cặp 99 phần trăm cho số giờ ngủ thêm trung bình, với $t_{9, 0.005} = 3.250$, và cận tin cậy dưới 99 phần trăm, với $t_{9, 0.01} = 2.821$. Kết luận rằng loại thuốc thứ hai làm tăng giấc ngủ có còn đứng vững ở mức này không?
:::

::: exercise exr:cint-pooled {level=2}
Hai phương pháp giảng dạy được thử trên hai nhóm học sinh độc lập. Nhóm 1 có $m = 12$ học sinh, với điểm tăng trung bình 5.2 và $s_1 = 0.8$. Nhóm 2 có $n = 15$, với điểm tăng trung bình 4.6 và $s_2 = 0.9$. Giả sử các phân phối chuẩn có chung phương sai.

1. Hãy đưa ra khoảng gộp 95 phần trăm cho $\mu_1 - \mu_2$.
2. Hãy đưa ra khoảng của Welch, và so sánh.
:::

::: exercise exr:cint-welch-df {level=2}
Chứng minh rằng $\nu$ của Welch trong @prop:cint-welch thỏa mãn $\min(m, n) - 1 \le \nu \le m + n - 2$. Khi nào thì $\nu = m + n - 2$?
:::

::: exercise exr:cint-plan {level=2}
1. Một cuộc thăm dò cần đưa ra một khoảng 95 phần trăm cho một tỉ lệ với nửa độ rộng 2 điểm. Nó cần bao nhiêu người? Cần bao nhiêu người cho mức 99 phần trăm?
2. Một nhà máy muốn biết khối lượng trung bình của các bao hàng với sai số trong vòng 2 g ở mức 95 phần trăm, và dữ liệu cũ cho $\sigma \approx 15$ g. Nhà máy phải cân bao nhiêu bao?
:::

::: exercise exr:cint-zero {level=2}
Một quy trình mới làm ra 10 chi tiết và không chi tiết nào hỏng. Hãy đưa ra các khoảng Wald, Wilson và Clopper-Pearson 95 phần trăm cho tỉ lệ hỏng $p$. Bạn sẽ báo cáo khoảng nào?
:::

::: exercise exr:cint-exponential-mean {level=2}
Với năm thời gian chờ của Lan có tổng 6.5 phút (@ex:cint-exponential-rate), hãy đưa ra khoảng 95 phần trăm cho thời gian chờ trung bình $\frac1\lambda$, và cận tin cậy dưới 95 phần trăm cho nó, với $\chi^2_{10, 0.05} = 18.307$.
:::

::: exercise exr:cint-coverage-curves {level=2 compute=true}
Dùng gói `examples/P2/interval`.

1. Tính độ phủ chính xác của các khoảng Wald, Wilson và Clopper-Pearson 95 phần trăm bằng `Coverage` với $n = 30$ tại $p = 0.01, 0.02, \ldots, 0.99$, và vẽ ba đường cong.
2. Làm lại với $n = 100$ và $n = 1000$. Đường cong Wald có tiến tới 0.95 ở mọi nơi không?
3. Thêm khoảng của Agresti và Coull như một `Method` mới, và so sánh đường cong của nó với đường cong của Wilson.
:::

::: exercise exr:cint-one-sided-exact {level=3}
Cho $X$ có phân phối nhị thức với các tham số $n$ và $p$. Với $x < n$, cho $p_U^1(x)$ là nghiệm của $P_p(X \le x) = \alpha$, và cho $p_U^1(n) = 1$.

1. Chứng minh rằng $P_p(p \le p_U^1(X)) \ge 1 - \alpha$ với mọi $p$.
2. Chứng minh rằng $p_U^1(0) = 1 - \alpha^{1/n}$, và $p_U^1(0) \approx \frac3n$ với $\alpha = 0.05$ và $n$ lớn. Đây là quy tắc ba.
:::

::: exercise exr:cint-arcsine {level=3}
1. Cho $\hat p$ là tỉ lệ thành công trong $n$ phép thử. Chứng minh rằng $\sqrt n\,(\arcsin\sqrt{\hat p} - \arcsin\sqrt p) \to \mathcal N(0, \frac14)$ theo phân phối với $0 < p < 1$.
2. Hãy đưa ra khoảng arcsin cho 8 trên 20, và so sánh nó với các khoảng của @exr:cint-wilson-eight.
:::

::: exercise exr:cint-wald-low {level=3}
Chứng minh rằng với mọi $n$, có một $p \in (0, 1)$ tại đó độ phủ của khoảng Wald 95 phần trăm cho một tỉ lệ thấp hơn 0.95. Gợi ý: xét biến cố $X = 0$.
:::

::: exercise exr:cint-predict-exponential {level=3}
Cho $X_1, \ldots, X_{n+1}$ là i.i.d. có phân phối mũ với cường độ $\lambda$.

1. Chứng minh rằng $\frac{X_{n+1}}{\bar X_n}$ có phân phối $F(2, 2n)$, nên nó là một đại lượng trục.
2. Suy ra một khoảng dự báo cho $X_{n+1}$ với mức $1 - \alpha$.
3. Tính nó cho năm thời gian chờ của Lan, $\bar x = 1.3$, với $F_{2,10,0.025} = 5.456$ và $F_{2,10,0.975} = 0.0254$.
:::

::: exercise exr:cint-neyman {level=4 source=neyman1937}
Hãy đọc phần trong bài báo năm 1937 của Neyman định nghĩa khoảng tin cậy. Phát biểu định nghĩa của ông bằng ký hiệu của @def:cint-confidence-set, và giải thích cách ông đọc hệ số tin cậy khớp với @pit:cint-probability-of-mu như thế nào.
:::

::: exercise exr:cint-brown {level=4 source=brown2001}
Brown, Cai và DasGupta gọi độ phủ của khoảng Wald cho một tỉ lệ là thất thường và dai dẳng. Hãy dùng @alg:cint-coverage để tính nó tại $p = 0.2$ với mỗi $n$ từ 10 đến 100. Tìm các giá trị của $n$ có độ phủ thấp nhất, và giải thích vì sao đường cong dao động.
:::

::: exercise exr:cint-wilson-1927 {level=4 source=wilson1927}
Bài ghi chú năm 1927 của Wilson giải một bất đẳng thức theo $p$ thay vì đặt $\hat p$ vào sai số chuẩn. Hãy theo lập luận của ông, suy ra @prop:cint-wilson-solves bằng ký hiệu của ông, và giải thích tâm của khoảng của ông liên hệ thế nào với quy tắc kế tiếp được nêu trong tiêu đề bài viết.
:::

## Cùng trao đổi

- Một tờ báo viết: “cuộc thăm dò có biên sai số 3 điểm, nên mức ủng hộ thật nằm giữa 47 và 53 phần trăm.” Câu này đúng ở đâu và thiếu gì?
- Khoảng Clopper-Pearson không bao giờ phủ dưới 95 phần trăm, còn khoảng Wilson đôi khi có. Bạn sẽ dùng khoảng nào cho một thiết bị y tế, và khoảng nào cho một cuộc khảo sát ý kiến?
- Một nghiên cứu báo cáo 20 khoảng ở mức 95 phần trăm, và một trong số đó loại trừ số không. Bạn sẽ đọc kết quả này thế nào?

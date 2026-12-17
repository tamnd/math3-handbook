---
title: Lời giải
source: content/S13-data-and-chance/08-experiments/solutions.md
source_hash: "288ab242"
translator: agent
reviewed_by: ""
---

::: answer chk:frq-relative
1. Mặt ngửa: $\tfrac{28}{50} = 0.56$. Mặt sấp: $\tfrac{22}{50} = 0.44$, hay $1 - 0.56$.
2. $\tfrac{34}{80} = 0.425$, tức là $42.5\%$.
3. Các mặt 1 và 2 xuất hiện $8 + 11 = 19$ lần, nên tần số tương đối là $\tfrac{19}{60} \approx 0.32$.
4. $0.4 + 0.35 + 0.3 = 1.05$. Theo @prop:frq-rf, các tần số tương đối của tất cả các kết quả cộng lại bằng 1, nên một trong số chúng bị sai.
:::

::: answer chk:frq-settle
1. Mai: 0.48 cách $\tfrac{1}{2}$ là 0.02, còn 0.42 của Leo cách nó 0.08. Loạt của Mai gần hơn.
2. Nếu A xảy ra: $\tfrac{10}{25} = 0.4$, thay đổi $0.4 - 0.375 = 0.025$. Nếu không: $\tfrac{9}{25} = 0.36$, thay đổi 0.015. Cả hai đều nhiều nhất là $\tfrac{1}{25} = 0.04$.
3. Không. Theo @prop:frq-jump, lần thử thứ 1,001 làm tần số tương đối thay đổi nhiều nhất là $\tfrac{1}{1001}$, nhỏ hơn 0.001.
4. Không. Nếu con xúc xắc cân đối, mặt 6 có xác suất $\tfrac{1}{6}$ ở mọi lần gieo. Con xúc xắc không nhớ các lần gieo trước.
:::

::: answer chk:frq-estimate
1. $\tfrac{132}{200} = 0.66$.
2. Khoảng $0.66 \times 50 = 33$ lần.
3. Không. Theo @prop:frq-pool, tần số tương đối gộp nằm từ 0.3 đến 0.42.
4. Ra mặt ngửa với một đồng xu bị cong. Hai trường hợp kia có các kết quả đồng khả năng mà ta đếm được: $\tfrac{1}{6}$ và $\tfrac{3}{8}$.
:::

::: answer chk:frq-simulation
1. Bốn chữ số bất kỳ, chẳng hạn 0, 1, 2 và 3.
2. Gieo một con xúc xắc, và cho các mặt 1 và 2 ứng với màu đỏ. Hai trong sáu mặt cho $\tfrac{2}{6} = \tfrac{1}{3}$.
3. Dùng 35 trong 100 cặp, chẳng hạn các cặp từ 00 đến 34.
4. Không khối nào có ba chữ số từ 7 đến 9, nên xác suất thực nghiệm là $\tfrac{0}{20} = 0$. Biến cố này không phải là không thể: Chương 9 tìm được xác suất của nó là $0.3 \times 0.3 \times 0.3 = 0.027$. Hai mươi lần thử là quá ít để thấy nó.
:::

::: solution exr:frq-spin
Đỏ $\tfrac{18}{50} = 0.36$, xanh lam $\tfrac{20}{50} = 0.4$ và trắng $\tfrac{12}{50} = 0.24$. Kiểm tra: $0.36 + 0.4 + 0.24 = 1$.
:::

::: solution exr:frq-coin30
Mặt ngửa: $\tfrac{17}{30} \approx 0.57$. Mặt sấp: $\tfrac{13}{30} \approx 0.43$.
:::

::: solution exr:frq-die-rf
Mặt 1: $\tfrac{8}{60} \approx 0.13$. Một số chẵn: $\tfrac{11 + 12 + 13}{60} = \tfrac{36}{60} = 0.6$. Không ra 6: $1 - \tfrac{13}{60} = \tfrac{47}{60} \approx 0.78$.
:::

::: solution exr:frq-read
1. Các hiệu là $0.7 - 0.3 = 0.4$ sau 10 lần tung, rồi 0.2, 0.06, 0.13 và 0.02. Chúng cách xa nhau nhất sau 10 lần tung.
2. 0.54 của Mai cách $\tfrac{1}{2}$ là 0.04, còn 0.41 của Leo cách nó 0.09. Loạt của Leo cách xa hơn.
3. $200 - 98 = 102$ lần mặt sấp.
:::

::: solution exr:frq-predict
Khoảng $0.62 \times 50 = 31$ lần trong 50 lần thả, và khoảng $0.62 \times 1000 = 620$ lần trong 1,000 lần thả.
:::

::: solution exr:frq-digits
Với 0.3, ba chữ số bất kỳ, chẳng hạn 0, 1 và 2. Với 0.5, năm chữ số bất kỳ, chẳng hạn các chữ số chẵn. Với 0.25, 25 cặp bất kỳ trong 100 cặp, chẳng hạn từ 00 đến 24 (@prop:frq-digits).
:::

::: solution exr:frq-true
1. Sai. Theo @prop:frq-rf, một tần số tương đối nằm từ 0 đến 1.
2. Sai. Mai được 7 lần mặt ngửa trong 10 lần tung đầu tiên, một tần số tương đối 0.7.
3. Đúng. Các tần số tương đối thay đổi từ loạt thử này sang loạt thử khác, như ở @fig:frq-pins.
:::

::: solution exr:frq-jump
1. Với mặt ngửa: $\tfrac{5}{10} = 0.5$. Với mặt sấp: $\tfrac{4}{10} = 0.4$.
2. $\tfrac{5}{10} - \tfrac{4}{9} = \tfrac{45 - 40}{90} = \tfrac{1}{18} \approx 0.056$, và $\tfrac{4}{10} - \tfrac{4}{9} = \tfrac{36 - 40}{90} = -\tfrac{2}{45} \approx -0.044$. Độ lớn của cả hai độ thay đổi đều nhiều nhất là $\tfrac{1}{10}$, đúng như @prop:frq-jump nói.
:::

::: solution exr:frq-kerrich
$44 + 450 = 494$ lần mặt ngửa trong 1,000 lần tung, nên tần số tương đối là $\tfrac{494}{1000} = 0.494$. Các lần tung sau không bù lại những lần mặt ngửa còn thiếu: Kerrich vẫn thiếu 6 lần mặt ngửa so với một nửa. Nhưng 6 lần mặt ngửa còn thiếu trong 1,000 lần tung là một tỉ lệ nhỏ hơn 6 lần trong 100 lần.
:::

::: solution exr:frq-owed
Không ai đúng cả. Nếu con xúc xắc cân đối, mặt 6 có xác suất $\tfrac{1}{6}$ ở mọi lần gieo, dù các lần gieo trước ra thế nào. Con xúc xắc không có trí nhớ, nên mặt 6 không “đến hạn”, và cũng không phải là không may mắn.
:::

::: solution exr:frq-pool
1. Nhóm A: $\tfrac{12}{20} = 0.6$. Nhóm B: $\tfrac{33}{50} = 0.66$. Gộp lại: $\tfrac{12 + 33}{20 + 50} = \tfrac{45}{70} \approx 0.643$.
2. Số trung bình cộng là $\tfrac{0.6 + 0.66}{2} = 0.63$. Nó coi hai nhóm như nhau, nhưng nhóm B thực hiện 50 lần thử còn nhóm A chỉ 20 lần. Kết quả gộp đếm mỗi lần thả một lần, nên nó gần kết quả của nhóm B hơn.
:::

::: solution exr:frq-cap
Mặt trên hướng lên: $\tfrac{52}{80} = 0.65$. Mặt trên hướng xuống: $1 - 0.65 = 0.35$. Trong 300 lần thả, mặt trên hướng xuống khoảng $0.35 \times 300 = 105$ lần.
:::

::: solution exr:frq-fair
1. $\tfrac{1}{6} \times 600 = 100$.
2. $\tfrac{160}{600} \approx 0.27$. Với 600 lần gieo, tần số tương đối nên gần $\tfrac{1}{6} \approx 0.17$, và 160 lớn hơn 100 rất nhiều. Có lý do chính đáng để nghi ngờ rằng con xúc xắc không cân đối.
3. Không nhiều bằng. Tần số tương đối như nhau, nhưng 60 lần gieo là ít, và các tần số tương đối của chúng dao động nhiều hơn. Con xúc xắc cân đối của Leo ở @fig:frq-die60 đã cho 13 lần ra mặt 6 trong 60 lần gieo.
:::

::: solution exr:frq-girls
Hai con gái nghĩa là hai chữ số chẵn. Điều đó xảy ra với 64, 46 và 80, nên xác suất thực nghiệm là $\tfrac{3}{10} = 0.3$. Mười lần thử là quá ít để có một ước lượng tốt. Bốn gia đình đồng khả năng gái gái, gái trai, trai gái và trai trai cho xác suất $\tfrac{1}{4}$.
:::

::: solution exr:frq-bus
Một chữ số ngẫu nhiên cho mỗi ngày: các chữ số 0 và 1 nghĩa là đến muộn, và 2 đến 9 nghĩa là đúng giờ, nên đến muộn có xác suất 0.2. Một lần thử là một khối năm chữ số, cho một tuần. Hãy đếm các khối có ít nhất hai chữ số là 0 hoặc 1. Hãy thực hiện nhiều lần thử, chẳng hạn 100 lần, và chia số đếm được cho số lần thử.
:::

::: solution exr:frq-rain
Một ngày không thể cho thấy bản tin đã sai. Bản tin có nghĩa là trong nhiều ngày có thời tiết như vậy, trời mưa vào khoảng 70% số ngày đó. Vậy khoảng 30% số ngày như vậy trời không mưa, và ngày mai là một trong số đó. Để kiểm tra các bản tin, hãy thu thập nhiều ngày có dự báo “70%” và tìm tần số tương đối của mưa.
:::

::: solution exr:frq-which
1. Đếm: 4 trong 36 cặp cho tổng 9, nên $\tfrac{4}{36} = \tfrac{1}{9}$.
2. Dữ liệu: các lần ném của Mai không phải là các kết quả đồng khả năng.
3. Phép thử: một chiếc thìa không có tính đối xứng giữa hai cách rơi.
4. Đếm: EXPERIMENT có 10 chữ cái với 3 chữ E, nên $\tfrac{3}{10}$.
:::

::: hint exr:frq-odd
Giả sử $\tfrac{f}{n} = \tfrac{1}{2}$, và nhân cả hai vế với $2 \times n$.
:::

::: solution exr:frq-odd
Giả sử có $f$ lần mặt ngửa trong $n$ lần tung, và $\tfrac{f}{n} = \tfrac{1}{2}$. Nhân với $2 \times n$: $2 \times f = n$. Vậy $n$ là số chẵn. Với $n$ lẻ thì điều này không thể xảy ra, nên tần số tương đối không bằng $\tfrac{1}{2}$. Với $n = 2 \times k$ chẵn, các lần tung có thể cho $k$ lần mặt ngửa và $k$ lần mặt sấp, và khi đó tần số tương đối là $\tfrac{k}{2 \times k} = \tfrac{1}{2}$.
:::

::: hint exr:frq-gap
Gọi $h$ là số lần mặt ngửa và $t$ là số lần mặt sấp. Khi đó $h + t = n$ và $h - t = d$. Hãy cộng hai phương trình.
:::

::: solution exr:frq-gap
1. Với $h + t = n$ và $h - t = d$, cộng lại ta được $2 \times h = n + d$, nên $h = \tfrac{n + d}{2}$. Tần số tương đối là $\tfrac{h}{n} = \tfrac{n + d}{2 \times n} = \tfrac{1}{2} + \tfrac{d}{2 \times n}$.
2. Kerrich có $10000 - 5067 = 4933$ lần mặt sấp, nên $d = 5067 - 4933 = 134$. Tần số tương đối là $\tfrac{1}{2} + \tfrac{134}{20000} = 0.5 + 0.0067 = 0.5067$.
3. Tần số tương đối khác $\tfrac{1}{2}$ một lượng $\tfrac{d}{2 \times n}$. Khi $n$ tăng nhanh hơn $d$, phân số này nhỏ dần. Sau 100 lần tung đầu tiên của Kerrich, $d = 44 - 56 = -12$ và $\tfrac{d}{2 \times n} = -0.06$. Sau 10,000 lần tung, $d = 134$ có độ lớn lớn hơn, nhưng $\tfrac{d}{2 \times n} = 0.0067$ nhỏ hơn nhiều.
:::

::: hint exr:frq-mean-pool
Hãy viết tần số tương đối gộp dưới dạng $\tfrac{r_1 \times n_1 + r_2 \times n_2}{n_1 + n_2}$, và trừ đi số trung bình cộng.
:::

::: solution exr:frq-mean-pool
Các nhóm có $r_1 \times n_1$ và $r_2 \times n_2$ lần thử có biến cố, nên tần số tương đối gộp là $\tfrac{r_1 \times n_1 + r_2 \times n_2}{n_1 + n_2}$. Hiệu của nó với số trung bình cộng là
$$\frac{r_1 \times n_1 + r_2 \times n_2}{n_1 + n_2} - \frac{r_1 + r_2}{2} = \frac{2 \times r_1 \times n_1 + 2 \times r_2 \times n_2 - (r_1 + r_2) \times (n_1 + n_2)}{2 \times (n_1 + n_2)}.$$
Khai triển tử số: $r_1 \times n_1 + r_2 \times n_2 - r_1 \times n_2 - r_2 \times n_1 = (r_1 - r_2) \times (n_1 - n_2)$. Một tích bằng 0 khi và chỉ khi một trong các thừa số của nó bằng 0. Vậy tần số tương đối gộp bằng số trung bình cộng khi và chỉ khi $r_1 = r_2$ hoặc $n_1 = n_2$.
:::

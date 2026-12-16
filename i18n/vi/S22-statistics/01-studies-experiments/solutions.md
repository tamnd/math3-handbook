---
title: Lời giải
source: content/S22-statistics/01-studies-experiments/solutions.md
source_hash: "8902dae4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sty-population
1. Một tham số. Dữ liệu bao gồm mọi em bé của tổng thể, nên đây là một cuộc tổng điều tra, và 3.4 kg là trung bình của cả tổng thể.
2. Tổng thể là 7 triệu người lớn, và tham số là tỉ lệ những người trong số họ tin tưởng tin tức. Mẫu là 1200 người được hỏi, và thống kê là $\frac{492}{1200} = 0.41$.
3. Chẳng hạn 1, 1, 0, 1, 0: ba số một và hai số không, với trung bình $\frac35 = 0.6$.
:::

::: answer chk:sty-random
1. Theo @prop:sty-srs-chance, xác suất là $\frac{8}{40} = \frac15$. Có $\binom{40}{8} = 76904685$ mẫu có thể có.
2. Công ty có 600 người lao động, nên lấy $\frac{50}{600} = \frac{1}{12}$ của mỗi loại: 10 nhân viên văn phòng và 40 công nhân nhà máy.
3. Các hộ chỉ dùng điện thoại di động, các hộ không có điện thoại, và những người không sống trong một hộ gia đình, chẳng hạn sinh viên ở ký túc xá hoặc người vô gia cư.
:::

::: answer chk:sty-bias
1. Ở đây $r = 0.3$ và $p_R = 0.7$. Theo @cor:sty-bounds, $p$ nằm trong khoảng từ $0.3 \cdot 0.7 = 0.21$ đến $0.21 + 0.7 = 0.91$.
2. $p = 0.3 \cdot 0.7 + 0.7 \cdot 0.4 = 0.21 + 0.28 = 0.49$, và $p_R - p = 0.21$. Kiểm tra: $(1 - 0.3)(0.7 - 0.4) = 0.21$.
3. Sai lệch chọn mẫu: chỉ thính giả của đài này mới có thể gọi điện, và những người có quan điểm mạnh mẽ gọi thường xuyên hơn. Mẫu tự chọn chính nó, nên nó không phải là một mẫu ngẫu nhiên của bất kỳ tổng thể nào.
:::

::: answer chk:sty-observational
1. $0.5 \cdot 0.2 + 0.5 \cdot 0.05 = 0.125$ và $0.1 \cdot 0.2 + 0.9 \cdot 0.05 = 0.065$. Hiệu là $0.06 = (0.5 - 0.1)(0.2 - 0.05)$.
2. Chẳng hạn thu nhập của gia đình. Nó có thể khác nhau giữa các nhóm, và nó liên quan đến điểm số qua sách vở, phòng học yên tĩnh và sự giúp đỡ ở nhà.
3. Một nghiên cứu quan sát. Các nhà nghiên cứu đặt câu hỏi, nhưng họ không quyết định ai ăn gì.
:::

::: answer chk:sty-experiments
1. Chọn 30 trong 60 học sinh bằng một mẫu ngẫu nhiên đơn giản để tham gia chương trình, và cuối cùng kiểm tra cả 60 em với những người chấm bài không biết nhóm. Giả dược là một lượng thời gian thêm bằng như vậy dành cho việc đọc thông thường.
2. $\frac{30}{2} = 15$.
3. Sự đồng ý có liên quan đến gia đình. Những gia đình không đồng ý thường kém khá giả hơn, và con của họ có nguy cơ mắc bại liệt thấp hơn. Nhóm giả dược gồm những trẻ được cha mẹ đồng ý.
:::

## Bài tập

::: solution exr:sty-name
(a) 2000 quả táo; khối lượng trung bình của chúng; 40 quả táo được cân; 182 g.

(b) 60 000 khách hàng; tỉ lệ những người trong số họ hài lòng; những khách hàng đã trả lời, trong số 300 người được hỏi; 57%. Sự không trả lời có thể làm nó bị lệch.

(c) 400 trạm vào thời điểm đó; trung vị độ ồn tại cả 400 trạm; 25 trạm; 71 dB.
:::

::: solution exr:sty-param-stat
(a) Một tham số: 28 học sinh là cả tổng thể. (b) Một thống kê. (c) Một tham số. (d) Một thống kê: xác suất ra mặt ngửa là tham số, và 200 lần tung là một mẫu của các lần tung đồng xu này.
:::

::: solution exr:sty-srs-chance
(a) $\binom{500}{25}$. (b) $\binom{499}{24}$, vì 24 phần tử còn lại đến từ 499 học sinh khác. (c) $\binom{499}{24} \Big/ \binom{500}{25} = \frac{25}{500} = \frac{1}{20}$, đúng bằng $\frac{n}{N}$.
:::

::: solution exr:sty-alloc
Thị trấn có $10000$ hộ, và mẫu lấy $\frac{800}{10000} = \frac{2}{25}$ của mỗi khu phố: 120, 200 và 480 hộ. Theo @prop:sty-strata, mỗi hộ được chọn với xác suất $\frac{2}{25} = 0.08$.
:::

::: solution exr:sty-wording
(a) Từ “tuyệt vời” dẫn dắt đến câu trả lời có. Trung lập: “Thị trưởng có nên được bầu thêm nhiệm kỳ thứ hai không?” (b) Từ “lãng phí” phán xét câu trả lời. Trung lập: “Mỗi ngày bạn dùng điện thoại bao nhiêu giờ?” (c) Nó hỏi hai điều cùng lúc. Hãy hỏi hai câu, một câu về giờ nghỉ trưa và một câu về các bài kiểm tra.
:::

::: solution exr:sty-obs-exp
(a) Quan sát: các bệnh nhân tự chọn đi bộ. (b) Một thí nghiệm ngẫu nhiên hóa. (c) Một thí nghiệm, vì thành phố chọn các con phố, nhưng không được ngẫu nhiên hóa; những con phố có nhiều tai nạn nhất trong một năm thường có ít tai nạn hơn vào năm sau dù sao đi nữa, như Chương 7 giải thích. (d) Quan sát.
:::

::: solution exr:sty-nonresp
(a) $r = 0.4$ và $p_R = 0.55$, nên $p$ nằm trong khoảng từ $0.22$ đến $0.22 + 0.6 = 0.82$. (b) $p = 0.4 \cdot 0.55 + 0.6 \cdot 0.35 = 0.22 + 0.21 = 0.43$, và $p_R - p = 0.12 = 0.6 \cdot 0.2$. (c) Không. Sai lệch $(1 - r)(p_R - p_N) = 0.12$ chỉ phụ thuộc vào $r$, $p_R$ và $p_N$, không phụ thuộc vào cỡ mẫu.
:::

::: solution exr:sty-mix
(a) A: $0.7 \cdot 15\% + 0.3 \cdot 3\% = 11.4\%$. B: $0.3 \cdot 15\% + 0.7 \cdot 3\% = 6.6\%$. (b) $(0.7 - 0.3)(15\% - 3\%) = 4.8$ điểm phần trăm, và $11.4 - 6.6 = 4.8$. (c) Tờ báo nên so sánh bệnh nhân cao tuổi với bệnh nhân cao tuổi và bệnh nhân trẻ với bệnh nhân trẻ. Khi đó hai bệnh viện như nhau.
:::

::: solution exr:sty-strata-mean
Theo @prop:sty-strata, ước lượng là $0.15 \cdot 6.5 + 0.25 \cdot 5.0 + 0.6 \cdot 3.2 = 0.975 + 1.25 + 1.92 = 4.145$ giờ, khoảng 4.1 giờ. Trung bình thông thường 4.9 cho mỗi khu phố cùng một trọng số, nhưng khu phố thứ ba chiếm 60% số hộ.
:::

::: solution exr:sty-rows
(a) Một học sinh được hỏi đúng khi con xúc xắc ra số của hàng có học sinh đó, với xác suất $\frac16$. (b) Cách này chỉ có thể chọn 6 nhóm, là 6 hàng. Một mẫu ngẫu nhiên đơn giản có thể chọn bất kỳ nhóm nào trong $\binom{30}{5} = 142506$ nhóm. (c) Trong một mẫu ngẫu nhiên đơn giản, mọi nhóm 5 em đều có cùng xác suất. Ở đây một nhóm gồm học sinh từ hai hàng có xác suất 0.
:::

::: solution exr:sty-plots
(a) Chọn 10 trong 20 ô bằng một mẫu ngẫu nhiên đơn giản để bón phân, chăm sóc mọi ô như nhau về mọi mặt khác, và so sánh sản lượng trung bình. (b) Những ô trông tốt nhất có thể có đất tốt hơn hoặc nhiều nắng hơn, và khi đó chúng là các biến gây nhiễu. (c) Các ô đối chứng không được bón phân; cây cối không phản ứng với sự kỳ vọng, nên không cần giả dược. Nhưng người đánh giá sản lượng bằng mắt không nên biết các nhóm.
:::

::: solution exr:sty-salk-rates
$\frac{56}{221998} \cdot 100000 \approx 25.2$, $\frac{391}{725173} \cdot 100000 \approx 53.9$ và $\frac{54}{123605} \cdot 100000 \approx 43.7$. Phép so sánh công bằng là tỉ lệ của những trẻ được cha mẹ đồng ý nhưng không được tiêm vắc xin. Thiết kế này không có nhóm như thế: mọi trẻ lớp 2 được đồng ý đều được tiêm vắc xin, còn ở lớp 1 và lớp 3 thì không ai hỏi ý kiến đồng ý.
:::

::: solution exr:sty-balance-small
(a) AB: 2, AC: 1, AD: 1, BC: 1, BD: 1, CD: 0. (b) Mỗi nhóm có xác suất $\frac16$, nên số kỳ vọng là $\frac{2 + 1 + 1 + 1 + 1 + 0}{6} = 1 = \frac{2}{2}$, như @prop:sty-balance khẳng định. (c) Hai người hút thuốc ở cùng một nhóm khi nhóm can thiệp là AB hoặc CD, nên xác suất là $\frac{2}{6} = \frac13$.
:::

::: hint exr:sty-one-side
Đếm các nhóm $m$ đối tượng chứa cả $k$ đối tượng: $m - k$ phần tử còn lại của chúng đến từ $2m - k$ đối tượng khác.
:::

::: solution exr:sty-one-side
(a) Nhóm can thiệp có khả năng như nhau là mỗi nhóm trong $\binom{2m}{m}$ nhóm $m$ đối tượng. Nó chứa cả $k$ đối tượng có đặc điểm đó đúng khi $m - k$ phần tử còn lại của nó được chọn từ $2m - k$ đối tượng không có đặc điểm đó, theo $\binom{2m-k}{m-k}$ cách. Vậy xác suất là $\binom{2m-k}{m-k} \big/ \binom{2m}{m}$.

(b) $\binom{16}{6} \big/ \binom{20}{10} = \frac{8008}{184756} \approx 0.043$, và với $m = 100$, $k = 10$ xác suất khoảng 0.00077.

(c) Trong một thí nghiệm lớn, khó xảy ra một sự mất cân đối mạnh của một đặc điểm, kể cả một đặc điểm mà không ai đo.
:::

::: hint exr:sty-reverse-mix
Hãy dùng cách điều trị chủ yếu cho các ca nặng. Chẳng hạn, cho 20% ca nặng và 2% ca nhẹ tử vong khi được điều trị, và 30% và 4% khi không được điều trị. Cho 75% bệnh nhân được điều trị và 25% bệnh nhân không được điều trị là ca nặng.
:::

::: solution exr:sty-reverse-mix
Với các số liệu trong gợi ý, tỉ lệ tử vong khi được điều trị là $0.75 \cdot 20\% + 0.25 \cdot 2\% = 15.5\%$, và khi không được điều trị là $0.25 \cdot 30\% + 0.75 \cdot 4\% = 10.5\%$. Vậy cách điều trị trông tệ hơn trong cả nhóm, dù nó tốt hơn cho mỗi loại ca. Để điều này xảy ra, nhóm được điều trị phải có tỉ lệ ca nặng lớn hơn nhiều, và các ca nặng phải tử vong thường xuyên hơn nhiều so với các ca nhẹ.
:::

::: hint exr:sty-random-response
Chia theo đồng xu: khi ra mặt ngửa, câu trả lời là “có” với xác suất $p$, và khi ra mặt sấp thì luôn là “có”.
:::

::: solution exr:sty-random-response
(a) Đồng xu ra mặt ngửa với xác suất $\frac12$, và khi đó câu trả lời là “có” với xác suất $p$. Nó ra mặt sấp với xác suất $\frac12$, và khi đó câu trả lời chắc chắn là “có”. Theo công thức xác suất toàn phần của S21, $y = \frac12 p + \frac12 \cdot 1$. (b) $p = 2y - 1 = 2 \cdot 0.62 - 1 = 0.24$. (c) Không ai, kể cả người hỏi, có thể biết một câu “có” cụ thể đến từ đồng xu hay từ sự thật. Vì vậy một câu trả lời trung thực không làm lộ học sinh.
:::

::: hint exr:sty-salk-consent
Tỉ lệ đồng ý là $a = \frac{221998}{221998 + 123605} \approx 0.642$. Giải $53.9 = a\, q + (1 - a) \cdot 43.7$ để tìm $q$.
:::

::: solution exr:sty-salk-consent
Với $a \approx 0.642$, @prop:sty-rate-mix cho $53.9 = 0.642\, q + 0.358 \cdot 43.7$, nên $q = \frac{53.9 - 15.6}{0.642} \approx 59.6$. Ước lượng này của tỉ lệ ở trẻ được đồng ý nhưng không được tiêm vắc xin cao hơn hẳn 54, nên thiết kế quan sát đã đánh giá thấp vắc xin. Nó vẫn thấp hơn 71. Hai loại vùng là những nơi khác nhau, các lớp khác nhau về tuổi, và các giả thiết không nhất thiết đúng.
:::

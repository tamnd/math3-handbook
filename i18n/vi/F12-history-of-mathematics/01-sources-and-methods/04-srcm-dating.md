---
title: Định niên đại
source: content/F12-history-of-mathematics/01-sources-and-methods/04-srcm-dating.md
source_hash: "05203714"
translator: agent
reviewed_by: ""
---

Một nguồn không có niên đại cho bạn biết ai đó đã biết điều gì, nhưng không cho biết khi nào. Có bốn cách định niên đại một nguồn, và một nhà sử học dùng mọi cách mà nguồn cho phép: văn bản, nơi chốn, chữ viết và hình thức, và vật liệu.

## Văn bản, nơi chốn và hình thức

**Văn bản.** Một số nguồn tự ghi niên đại của mình. Một ghi chú của người chép ở cuối, một *lời ghi cuối sách*, có thể cho một cái tên và một năm. Bản chép tay B của bộ Elements có một ghi chú như vậy ở tờ cuối cùng. Một giáo sĩ tên là Stephen đã viết nó vào năm 6397 tính từ khi tạo dựng thế giới, tức là năm 888 sau Công nguyên [@heath1908, vol. I, pp. 47-48].

**Nơi chốn.** Một tấm đất sét mà một cuộc khai quật tìm thấy trong một tầng có niên đại của một di chỉ nhận niên đại từ tầng đó. Nhiều tấm đất sét không có ghi chép như vậy. Plimpton 322 đã bị đào lên trái phép vào những năm 1920, và George Plimpton đã mua nó trên thị trường [@robson2001, pp. 171-172]. Nơi chốn của nó, thành phố cổ Larsa, đến từ bảng giá của một người buôn và từ hình thức chữ viết của nó (p. 172).

**Chữ viết và hình thức.** Chữ viết thay đổi theo thời gian và nơi chốn, và các thói quen của một nghề cũng vậy. Robson định niên đại Plimpton 322 theo cách này [@robson2001, p. 172].

1. Các ký hiệu và cách viết các tiêu đề của nó khớp với các ký hiệu và cách viết của các tấm đất sét khác từ Larsa.
2. Các bảng trên những tấm đất sét rộng hơn cao, với tiêu đề cuối cùng là MU.BI.IM, “tên của nó”, xuất hiện từ năm 1822 trước Công nguyên trở về sau.
3. Hammurabi của Babylon đã chiếm Larsa năm 1762 trước Công nguyên.

Vậy tấm đất sét thuộc khoảng sáu mươi năm trước năm 1762 trước Công nguyên. Mỗi bước là một lập luận từ nhiều tấm đất sét khác, và một phát hiện mới có thể dời niên đại.

**Vật liệu.** Vỏ cây, giấy da, giấy cói và gỗ từng là vật sống, và cacbon của chúng mang một chiếc đồng hồ. Phần còn lại của mục này nói về chiếc đồng hồ đó.

## Đồng hồ cacbon phóng xạ

Một cây lấy cacbon từ không khí trong khi nó lớn lên, và một phần nhỏ của lượng cacbon đó là đồng vị phóng xạ cacbon-14. Khi vỏ của một cây bạch dương được tạo thành, không có cacbon phóng xạ mới nào đi vào nó nữa, và cacbon phóng xạ trong nó phân rã [@chivall2024, p. 2]. Một phòng thí nghiệm đo lượng còn lại và biến phép đo thành một tuổi.

Mô hình là sự suy giảm theo hàm mũ của @def:hlf-half-life. Nếu chu kỳ bán rã là $h$ năm, thì sau $t$ năm còn lại một phần $F = 2^{-t/h}$ của cacbon phóng xạ. Các phòng thí nghiệm cố định các chi tiết bằng một quy ước, mà Stuiver và Polach đã trình bày năm 1977 [@stuiver1977, p. 356]. Quy ước này lấy chu kỳ bán rã của Libby là 5568 năm, giả định rằng mức cacbon phóng xạ trong không khí luôn như nhau, và đếm các năm ngược từ năm 1950. Tỉ số đo được không phụ thuộc vào năm đo, vì mẫu vật và mẫu chuẩn hiện đại mất cacbon phóng xạ với cùng tốc độ (p. 356).

::: definition def:srcm-conventional-age (Tuổi cacbon phóng xạ quy ước) {lean="none: a convention of laboratories, defined through a measured ratio"}
Gọi $F$ là tỉ số giữa hoạt độ cacbon phóng xạ của một mẫu vật và hoạt độ của mẫu chuẩn hiện đại, được đo và chuẩn hóa như các quy ước đòi hỏi. **Tuổi cacbon phóng xạ quy ước** của mẫu vật là số $t$ năm trước năm 1950 thỏa $F = 2^{-t/5568}$. Nó được viết bằng năm BP, viết tắt của “before present”, “trước hiện tại”, trong đó hiện tại là năm 1950.
:::

::: proposition prop:srcm-radiocarbon-age (Tuổi cacbon phóng xạ và sai số của nó) {lean="none: a formula of calculus with a first-order error"}
Đặt $\tau = 5568 / \ln 2$, *thời gian sống trung bình*. Một mẫu vật có phần $F$ của hoạt độ hiện đại có tuổi quy ước
$$ t = -\tau \ln F, \qquad \tau = 8033 \text{ năm, làm tròn tới năm gần nhất.} $$ {#eq:srcm-age}
Nếu phần đo được có một sai số ngẫu nhiên với trung bình 0 và độ lệch chuẩn $\sigma_F$, thì đến bậc nhất, sai số của $t$ có trung bình 0 và độ lệch chuẩn $\tau \sigma_F / F$.
:::

::: proof
Lấy lôgarit tự nhiên của $F = 2^{-t/5568}$. Ta được $\ln F = -(t/5568) \ln 2$, nên $t = -(5568/\ln 2) \ln F = -\tau \ln F$. Một phép tính cho $5568/\ln 2 = 8032.93$, nên $\tau = 8033$, làm tròn tới năm gần nhất.

Với sai số, đặt $g(F) = -\tau \ln F$. Theo @thm:elem-log-derivative, $g'(F) = -\tau/F$. Theo @prop:linear-approximation, một giá trị đo được $F + e$ cho
$$ g(F + e) = g(F) - \frac{\tau}{F} e + e \, \varepsilon(e), \qquad \varepsilon(e) \to 0 \text{ khi } e \to 0. $$
Đến bậc nhất, ta bỏ số hạng cuối. Khi đó sai số của tuổi là $-(\tau/F) e$. Theo @prop:rvr-linear trung bình của nó là 0, và theo @prop:rvr-var-linear độ lệch chuẩn của nó là $(\tau/F) \sigma_F$.
:::

Trong thực tế $e$ nhỏ so với $F$, nên số hạng bị bỏ $e \, \varepsilon(e)$ nhỏ so với số hạng mà ta giữ.

::: example ex:srcm-age-087 (Một mẫu vật có 87 phần trăm hoạt độ)
Một phòng thí nghiệm đo được $F = 0.87$. Khi đó $t = -8032.93 \ln 0.87 = 1118.7$, nên tuổi quy ước là 1119 năm BP. @fig:srcm-decay đọc cùng tuổi đó trên đường cong. @exr:srcm-age-error tìm sai số của nó với $\sigma_F = 0.0025$.
:::

::: figure fig:srcm-decay {fig=f12-srcm-decay width=0.8}
Phần $F = 2^{-t/5568}$ của hoạt độ hiện đại theo tuổi quy ước $t$. Các đường nét đứt đọc ra $t = 1119$ năm với $F = 0.87$, và chu kỳ bán rã $t = 5568$ năm với $F = 1/2$.
:::

::: remark
Chu kỳ bán rã mà các nhà vật lý đo ngày nay là khoảng 5730 năm [@chivall2024, p. 2]. Với niên đại học, Stuiver và Polach vẫn khuyên dùng tuổi quy ước với 5568 năm [@stuiver1977, pp. 359 and 362-363]. Với 5730 năm, tuổi 1119 ứng với $F = 0.87$ sẽ trở thành 1151. Quy ước này không gây hại, vì đường cong hiệu chuẩn ở cuối mục này cũng được làm từ các tuổi quy ước.
:::

Chương trình trong examples/F12/sources tính @eq:srcm-age và sai số của nó. Ở đây `LibbyHalfLife` là 5568, `f` là $F$ và `sf` là $\sigma_F$.

```go file=examples/F12/sources/radiocarbon.go region=age
tau := LibbyHalfLife / math.Ln2
t = -tau * math.Log(f)
st = tau * sf / f
```

## Nhiều niên đại của một hiện vật

Một phòng thí nghiệm đưa mỗi tuổi kèm độ lệch chuẩn của nó, chẳng hạn $1145 \pm 23$. Khi nhiều mẫu của một hiện vật được định niên đại, hai câu hỏi xuất hiện. Đâu là một tuổi duy nhất tốt nhất, và các tuổi có phù hợp với một tuổi chung nào không?

Cho $t_1, \dots, t_k$ là các phép đo độc lập của một đại lượng $\theta$, với $E(t_i) = \theta$ và các độ lệch chuẩn $\sigma_1, \dots, \sigma_k$. Một *trung bình tuyến tính* là một tổng $\sum c_i t_i$ với $\sum c_i = 1$. Theo @thm:rvr-linearity và @prop:rvr-linear, trung bình của nó là $\sum c_i \theta = \theta$, với mọi cách chọn các $c_i$ như thế. Vì vậy ta so sánh các trung bình tuyến tính qua phương sai của chúng.

::: definition def:srcm-weighted-mean (Trung bình có trọng số nghịch đảo phương sai) {lean="none: a definition of statistics used for one worked example"}
Cho $t_1, \dots, t_k$ có các độ lệch chuẩn $\sigma_1, \dots, \sigma_k$. Các *trọng số* của chúng là $w_i = 1/\sigma_i^2$, và $W = \sum w_i$. **Trung bình có trọng số nghịch đảo phương sai** (inverse-variance weighted mean) là $\bar{t} = \frac{1}{W} \sum_{i=1}^{k} w_i t_i$, và *thống kê về sự phù hợp* là
$$ T = \sum_{i=1}^{k} w_i (t_i - \bar{t})^2 . $$ {#eq:srcm-test}
:::

Một niên đại chính xác có trọng số lớn. Hai niên đại có sai số 20 và 40 năm có các trọng số theo tỉ số $4 : 1$, nên khoảng cách từ trung bình tới niên đại chính xác hơn chỉ bằng một phần tư khoảng cách tới niên đại kia, như @fig:srcm-weights cho thấy.

::: figure fig:srcm-weights {fig=f12-srcm-weights width=0.8}
Hai niên đại của một hiện vật, $1000 \pm 20$ và $1100 \pm 40$. Các thanh phía trên trục có chiều cao $w_i = 1/\sigma_i^2$. Phía dưới trục là các khoảng một độ lệch chuẩn, trung bình có trọng số $1020 \pm 17.9$, và trung bình thông thường 1050 dưới dạng một dấu rỗng.
:::

::: proposition prop:srcm-weighted-mean (Trung bình có trọng số) {lean="none: a finite computation with variances, proved in the text"}
Cho $t_1, \dots, t_k$ độc lập, với $E(t_i) = \theta$ và các độ lệch chuẩn $\sigma_i > 0$.

1. Trong mọi trung bình tuyến tính $\sum c_i t_i$ với $\sum c_i = 1$, trung bình có trọng số $\bar{t}$ có phương sai nhỏ nhất, và không trung bình tuyến tính nào khác có cùng phương sai đó.
2. Phương sai của $\bar{t}$ là $1/W$.
3. $T = \sum w_i t_i^2 - \left( \sum w_i t_i \right)^2 / W$.
:::

::: proof
Cho $\sum c_i t_i$ là một trung bình tuyến tính. Các số hạng $c_i t_i$ độc lập, nên @thm:rvr-independent, áp dụng $k - 1$ lần, và @prop:rvr-var-linear cho
$$ \operatorname{Var}\Big(\sum c_i t_i\Big) = \sum c_i^2 \sigma_i^2 . $$
Viết $c_i = w_i/W + d_i$. Vì $\sum c_i = 1$ và $\sum w_i/W = 1$, các số $d_i$ có tổng bằng 0. Khai triển bình phương và dùng $w_i \sigma_i^2 = 1$:
$$ \sum c_i^2 \sigma_i^2 = \sum \frac{w_i^2 \sigma_i^2}{W^2} + \frac{2}{W} \sum w_i \sigma_i^2 d_i + \sum d_i^2 \sigma_i^2 = \frac{1}{W} + \frac{2}{W} \sum d_i + \sum d_i^2 \sigma_i^2 . $$
Số hạng ở giữa bằng 0, nên phương sai là $1/W + \sum d_i^2 \sigma_i^2$. Số này ít nhất là $1/W$, với dấu bằng xảy ra khi và chỉ khi mọi $d_i$ bằng 0, tức là khi $c_i = w_i/W$ với mỗi $i$. Trung bình tuyến tính đó là $\bar{t}$, và điều này chứng minh các phần 1 và 2.

Với phần 3, khai triển bình phương trong @eq:srcm-test và dùng $\sum w_i t_i = W \bar{t}$:
$$ T = \sum w_i t_i^2 - 2 \bar{t} \sum w_i t_i + \bar{t}^2 W = \sum w_i t_i^2 - W \bar{t}^2 = \sum w_i t_i^2 - \frac{\left( \sum w_i t_i \right)^2}{W} . $$
:::

Vậy một trung bình có trọng số được báo cáo dưới dạng $\bar{t} \pm 1/\sqrt{W}$. Thống kê $T$ nhỏ khi các niên đại nằm gần trung bình của chúng, đo theo đơn vị là chính các sai số của chúng.

$T$ có thể lớn đến đâu trước khi ta nghi ngờ rằng các niên đại có chung một giá trị? Chúng tôi phát biểu một sự kiện của thống kê mà không chứng minh. Giả sử các $t_i$ độc lập và có phân phối chuẩn, với cùng một trung bình và các độ lệch chuẩn $\sigma_i$. Khi đó $T$ có phân phối khi bình phương với $k - 1$ bậc tự do. Sách hướng dẫn của OxCal, chương trình mà báo cáo về Bakhshali dùng, đưa ra các công thức của chúng tôi cho $\bar{t}$, $1/\sqrt{W}$ và $T$, và nói rằng $T$ có phân phối này [@bronkramsey2025]. Về phân phối này, sách hướng dẫn dẫn tới một bài báo của Ward và Wilson [@wardwilson1978], mà chúng tôi chưa mở. Cuốn sách phổ thông về thống kê của bộ sách này trình bày phân phối khi bình phương; cuốn sách này không chứng minh nó.

Khi đó phép kiểm định như sau. Gọi $c$ là giá trị mà một biến có phân phối khi bình phương với $k - 1$ bậc tự do vượt quá với xác suất 5 phần trăm. Nếu $T > c$, ta bác bỏ một giá trị chung ở mức ý nghĩa 5 phần trăm. Chương trình của chúng tôi tính các giá trị này: 3.84 với một bậc tự do, 7.81 với ba và 9.49 với bốn. Chương trình tính $\bar{t}$, $W$ và $T$ trong hai vòng lặp, và `swtt` kiểm tra $T$ theo phần 3 của @prop:srcm-weighted-mean.

```go file=examples/F12/sources/radiocarbon.go region=combine
var sw, swt, swtt float64
for i := range t {
    w := 1 / (s[i] * s[i])
    sw += w
    swt += w * t[i]
    swtt += w * t[i] * t[i]
}
mean := swt / sw
var T float64
for i := range t {
    d := t[i] - mean
    T += d * d / (s[i] * s[i])
}
```

## Bản chép tay Bakhshali

Bản chép tay Bakhshali là một văn bản toán học trên vỏ cây bạch dương, được tìm thấy năm 1881 ở Bakhshālī, một ngôi làng gần Peshawar, nay thuộc Pakistan [@chivall2024, p. 1]. Lịch sử của nó thuộc về Mục 5.7; ở đây ta dùng các niên đại của nó. Phòng thí nghiệm cacbon phóng xạ của Oxford đã công bố tuổi của năm tờ, tính bằng năm BP [@chivall2024, p. 4].

| Tờ | Tuổi (năm BP) |
| --- | --- |
| 15 | $1145 \pm 23$ |
| 16 | $1047 \pm 23$ |
| 23 | $1096 \pm 24$ |
| 33 | $1108 \pm 26$ |
| 55 | $1137 \pm 23$ |

Phòng thí nghiệm định niên đại các tờ 16, 17 và 33 lần đầu năm 2017, và các tờ khác cùng một mẫu thứ hai của tờ 16 năm 2018 [@chivall2024, p. 3]. Báo cáo loại bỏ mẫu thứ nhất của tờ 16, vì mẫu thứ hai cho thấy nó không chính xác, và tờ 17, một giá trị ngoại lai. Cuốn sách này chỉ dùng năm tuổi của báo cáo.

::: example ex:srcm-bakhshali-five (Năm tờ)
Các trọng số là $1/23^2$ với các tờ 15, 16 và 55, $1/24^2$ với tờ 23 và $1/26^2$ với tờ 33. Chương trình của chúng tôi cho $\bar{t} = 1106.7$, $1/\sqrt{W} = 10.6$ và $T = 11.45$. Với $k = 5$ có bốn bậc tự do, và $11.45 > 9.49$. Năm tuổi không qua được phép kiểm định: ở mức ý nghĩa 5 phần trăm chúng không có chung một giá trị. Các thương $(t_i - \bar{t})/\sigma_i$ cho thấy vấn đề nằm ở đâu. Chúng là $1.66$, $-2.60$, $-0.45$, $0.05$ và $1.32$, và tờ 16 ở xa nhất. @fig:srcm-bakhshali cho thấy năm tuổi cùng hai trung bình.
:::

Báo cáo đưa ra cùng kết luận. Năm tuổi “không qua được một phép kiểm định khi bình phương (T=11.416; trong đó ngưỡng 5% là 9.5)”. Điều này có nghĩa “là chúng tôi không thể nói rằng mọi tờ đều chứa cacbon cùng một tuổi” [@chivall2024, p. 7]. Sự khác biệt nhỏ giữa 11.45 và 11.416 có lẽ đến từ việc làm tròn, và @exr:srcm-bakhshali-t yêu cầu bạn giải thích nó.

::: example ex:srcm-bakhshali-four (Bốn tờ)
Bỏ tờ 16 ra. Chương trình cho $\bar{t} = 1122.9$, $1/\sqrt{W} = 12.0$ và $T = 2.88$. Với ba bậc tự do, $2.88 < 7.81$, nên bốn tuổi qua được phép kiểm định. Báo cáo tìm được $T = 2.9$ so với ngưỡng 7.8 [@chivall2024, p. 7].
:::

::: figure fig:srcm-bakhshali {fig=f12-srcm-bakhshali width=0.8}
Năm tuổi cacbon phóng xạ của các tờ Bakhshali, với các thanh một độ lệch chuẩn. Đường liền và dải của nó cho thấy trung bình có trọng số của cả năm tờ, và đường nét đứt cho thấy trung bình của bốn tờ khi không có tờ 16. Hình vẽ sơ đồ theo các con số đã công bố [@chivall2024, p. 4], không theo tỉ lệ trên trục các tờ.
:::

Một phép kiểm định không qua được không nói tờ nào sai, hay có tờ nào sai hay không. Báo cáo nêu ba nguyên nhân có thể: cách cacbon đi vào vỏ cây, sự khó khăn khi định niên đại những mẫu nhỏ như thế, và các trang được viết trên vỏ cây có tuổi khác nhau [@chivall2024, p. 7].

## Từ năm cacbon phóng xạ tới năm dương lịch

Một tuổi cacbon phóng xạ không phải là một năm dương lịch. Quy ước giả định một mức cacbon phóng xạ không đổi trong không khí, nhưng mức đó đã không phải là hằng số. Vì vậy một phòng thí nghiệm chuyển mỗi tuổi thành năm dương lịch bằng một *đường cong hiệu chuẩn* [@reimer2020, p. 726]. Một niên đại đã hiệu chuẩn là một khoảng năm, thường với xác suất 95.4 phần trăm [@chivall2024, p. 2]. Báo cáo về Bakhshali dùng đường cong IntCal20 (p. 3), được làm cho bắc bán cầu [@reimer2020, p. 727]. Đường cong là một bảng dài các điểm có sai số [@bronkramsey2025]. Cuốn sách này lấy các khoảng đã hiệu chuẩn từ các báo cáo.

Với bốn tờ, báo cáo đưa ra khoảng đã hiệu chuẩn từ năm 889 tới năm 979 sau Công nguyên, với xác suất 95.4 phần trăm [@chivall2024, p. 7]. Ngay cả khoảng này cũng định niên đại vỏ cây, không phải chữ viết. Một người chép không thể viết trên vỏ cây chưa tồn tại. Vì vậy niên đại của vỏ cây là một *terminus post quem*, một niên đại mà sau đó chữ viết mới được viết (p. 7). Sau bao lâu là một câu hỏi mà cacbon phóng xạ không thể trả lời.

::: check chk:srcm-dating

1. Vì sao tuổi quy ước không thay đổi khi một mẫu vật được đo vào năm 2020 thay vì năm 1950?
2. Một niên đại thứ ba của cùng hiện vật có sai số 10 năm. Nó làm thay đổi trung bình có trọng số nhiều hơn hay ít hơn một niên đại có sai số 40 năm?
3. Bốn niên đại của một hiện vật cho $T = 9.0$. Chúng có qua được phép kiểm định ở mức ý nghĩa 5 phần trăm không?
4. Một niên đại cacbon phóng xạ của một tờ vỏ cây bạch dương định niên đại cái gì?
:::

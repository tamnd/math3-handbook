---
title: "Nghịch lý Simpson"
source: content/S22-statistics/11-mistakes/02-mis-simpson.md
source_hash: "f0e954a4"
translator: agent
reviewed_by: ""
---

Tính chung cho sáu khoa ở phần mở đầu, nam có tỉ lệ được nhận cao hơn, còn bên trong phần lớn các khoa thì nữ có tỉ lệ cao hơn. Mục này cho thấy vì sao cả hai điều có thể cùng đúng.

## Một sự đảo chiều trong một bảng nhỏ

Ta bắt đầu với một ví dụ nhỏ bịa ra, trong đó sự đảo chiều là hoàn toàn.

::: example ex:mis-clinics (Hai phòng khám)
Các con số của ví dụ này là bịa ra. Hai phòng khám P và Q chữa cho các bệnh nhân mắc một bệnh ở thể nhẹ và ở thể nặng. Bảng cho số bệnh nhân khỏi bệnh trên số bệnh nhân được chữa.

| | Thể nhẹ | Thể nặng | Tất cả |
|---|---|---|---|
| Phòng khám P | 90 trên 100 (90%) | 300 trên 400 (75%) | 390 trên 500 (78%) |
| Phòng khám Q | 340 trên 400 (85%) | 70 trên 100 (70%) | 410 trên 500 (82%) |

Phòng khám P có tỉ lệ khỏi bệnh cao hơn với thể nhẹ và với thể nặng. Nhưng phòng khám Q có tỉ lệ cao hơn khi tính trên tất cả bệnh nhân của mình.
:::

Bảng không có lỗi nào. Lý do nằm ở thành phần bệnh nhân. Phòng khám P chữa chủ yếu các ca nặng, 400 trong số 500 bệnh nhân của nó. Phòng khám Q chữa chủ yếu các ca nhẹ. Các ca nhẹ khỏi bệnh thường xuyên hơn ở cả hai phòng khám. Vì vậy phòng khám Q có một tỉ lệ chung cao nhờ các bệnh nhân dễ chữa của nó.

::: definition def:mis-simpson (Nghịch lý Simpson)
Dữ liệu được chia thành các nhóm, và hai cách điều trị, hoặc hai loại người, được so sánh bằng một tỉ lệ. **Nghịch lý Simpson** xảy ra khi một phép so sánh đúng bên trong mọi nhóm, còn phép so sánh ngược lại đúng với các tổng trên tất cả các nhóm.
:::

Cái tên “nghịch lý” không chính xác, vì không có gì mâu thuẫn. Hai phép so sánh trả lời hai câu hỏi khác nhau, như mệnh đề tiếp theo cho thấy.

## Tỉ lệ là trung bình có trọng số

Ở Chương 1, ta đã thấy rằng tỉ lệ của một nhóm có hai mức của một biến là một trung bình có trọng số của hai tỉ lệ (@prop:sty-rate-mix). Điều đó cũng đúng với số nhóm bất kỳ.

::: proposition prop:mis-rate-weights (Tỉ lệ chung là một trung bình có trọng số)
Chia $n$ người thành $k$ nhóm với các cỡ $n_1, \ldots, n_k$, và gọi $q_j$ là tỉ lệ của một biến cố trong nhóm $j$. Khi đó tỉ lệ của biến cố trong cả $n$ người là
$$ \sum_{j=1}^{k} w_j q_j \quad\text{với}\quad w_j = \frac{n_j}{n} . $$
Các trọng số $w_j$ dương và có tổng bằng 1.
:::

::: proof
Nhóm $j$ có $n_j q_j$ người có biến cố đó. Vì vậy tổng số người có biến cố là $\sum_j n_j q_j$, và tỉ lệ chung là $\frac1n \sum_j n_j q_j = \sum_j \frac{n_j}{n} q_j$. Tổng các trọng số là $\frac{1}{n}\sum_j n_j = 1$.
:::

Như vậy tỉ lệ chung là một [[weighted-mean|trung bình có trọng số]] của các tỉ lệ nhóm (@def:dst-weighted), và các trọng số là phần của các nhóm. Hai tỉ lệ chung có thể khác nhau vì các tỉ lệ nhóm khác nhau, hoặc vì các trọng số khác nhau. Với các trọng số bằng nhau, sự đảo chiều không thể xảy ra.

::: proposition prop:mis-equal-weights (Với các trọng số bằng nhau thì không có đảo chiều)
Giả sử hai cách điều trị có các tỉ lệ $p_j$ và $q_j$ trong các nhóm $j = 1, \ldots, k$, với $p_j \geq q_j$ với mọi $j$. Nếu cả hai cách điều trị có cùng các trọng số $w_1, \ldots, w_k$, thì
$$ \sum_{j=1}^{k} w_j p_j \geq \sum_{j=1}^{k} w_j q_j . $$
Nếu $p_j > q_j$ với ít nhất một $j$, bất đẳng thức là chặt.
:::

::: proof
Hiệu của hai vế là $\sum_j w_j (p_j - q_j)$. Mỗi số hạng là một trọng số dương nhân với một số ít nhất bằng 0, nên tổng ít nhất bằng 0. Nếu một số hạng có $p_j > q_j$, số hạng đó dương, và tổng cũng dương.
:::

Trong @ex:mis-clinics, các trọng số khác nhau. Phòng khám P có các trọng số 0.2 và 0.8 cho thể nhẹ và thể nặng, còn phòng khám Q có 0.8 và 0.2. Các tỉ lệ chung là $0.2 \cdot 90\% + 0.8 \cdot 75\% = 78\%$ và $0.8 \cdot 85\% + 0.2 \cdot 70\% = 82\%$. Nếu ta cho phòng khám Q các trọng số của phòng khám P, tỉ lệ của nó trở thành $0.2 \cdot 85\% + 0.8 \cdot 70\% = 73\%$. Bây giờ P tốt hơn, đúng như @prop:mis-equal-weights nói.

Như vậy một sự đảo chiều cần hai điều: các tỉ lệ nhóm khác nhau nhiều từ nhóm này sang nhóm khác, và hai cách điều trị với thành phần các nhóm khác nhau. Biến xác định các nhóm, ở đây là thể bệnh, là một [[confounding-variable|biến gây nhiễu]] (@def:sty-confounding): nó liên quan đến phòng khám, và nó làm thay đổi khả năng khỏi bệnh.

## Tuyển sinh ở Berkeley

Bây giờ ta có thể đọc dữ liệu của phần mở đầu. Bảng cho các số đếm của sáu khoa lớn nhất năm 1973 [@bickel1975].

| Khoa | Nam được nhận | Nam nộp đơn | Tỉ lệ | Nữ được nhận | Nữ nộp đơn | Tỉ lệ |
|---|---|---|---|---|---|---|
| A | 512 | 825 | 62.1% | 89 | 108 | 82.4% |
| B | 353 | 560 | 63.0% | 17 | 25 | 68.0% |
| C | 120 | 325 | 36.9% | 202 | 593 | 34.1% |
| D | 138 | 417 | 33.1% | 131 | 375 | 34.9% |
| E | 53 | 191 | 27.7% | 94 | 393 | 23.9% |
| F | 22 | 373 | 5.9% | 24 | 341 | 7.0% |
| Tất cả | 1198 | 2691 | 44.5% | 557 | 1835 | 30.4% |

@fig:mis-shares cho thấy các trọng số, tức là phần những người nộp đơn vào mỗi khoa. Trong 2691 người nam, 825 + 560 = 1385 người, tức 51.5%, nộp đơn vào A và B. Hai khoa này nhận hơn 60% số người nộp đơn. Trong 1835 người nữ, chỉ 133 người, tức 7.2%, nộp đơn vào A và B. Những người nữ khác chủ yếu nộp đơn vào C, D, E và F, là những khoa nhận nhiều nhất 35% số người nộp đơn.

::: figure fig:mis-shares {fig=s22-mis-shares width=1}
Phần trăm trong tổng số người nộp đơn nam (các cột trắng) và trong tổng số người nộp đơn nữ (các cột tô đậm) đã nộp đơn vào mỗi khoa trong sáu khoa của Berkeley năm 1973 [@bickel1975]. Dưới mỗi khoa là tỉ lệ được nhận của khoa đó, tính chung cho nam và nữ.
:::

Theo @prop:mis-rate-weights, tỉ lệ chung của nam là một trung bình có trọng số với các trọng số lớn đặt vào các khoa dễ vào. Tỉ lệ chung của nữ có các trọng số lớn đặt vào các khoa khó vào. Vì vậy các tỉ lệ chung chủ yếu so sánh sự lựa chọn khoa, chứ không so sánh các quyết định của các khoa.

::: example ex:mis-standard (Các trọng số bằng nhau cho Berkeley)
Cho các tỉ lệ của nữ các trọng số của nam. Điều này có nghĩa là $\frac{825}{2691}$ cho A, $\frac{560}{2691}$ cho B, và cứ thế. Khi đó trung bình có trọng số của các tỉ lệ của nữ là khoảng 51.6%, so với 44.5% của nam với cùng các trọng số đó. Bây giờ cho các tỉ lệ của nam các trọng số của nữ. Trung bình có trọng số là khoảng 30.2%, so với 30.4% của nữ. Với bộ trọng số bằng nhau nào trong hai bộ, tỉ lệ của nữ cũng ít nhất cao bằng tỉ lệ của nam.
:::

Bickel, Hammel và O'Connell đã nghiên cứu tất cả các khoa của Berkeley theo cách này [@bickel1975]. Họ kết luận rằng khác biệt trong các tổng đến từ các khoa mà người nữ nộp đơn vào, chứ không đến từ một sự thiên vị của các khoa chống lại người nữ. Các khoa mà nhiều người nữ chọn có nhiều người nộp đơn hơn cho mỗi chỗ, và chúng nhận một phần nhỏ hơn của mọi người.

::: pitfall pit:mis-always-split (Chia nhóm không phải lúc nào cũng đúng)
Sau ví dụ này, người ta có thể nghĩ rằng bảng đã chia nhóm luôn là bảng đúng. Điều đó sai. Việc chia nhóm phải dùng một biến có trước cách điều trị và ảnh hưởng đến kết quả, như thể bệnh hay khoa. Nếu ta chia theo một biến mà chính cách điều trị làm thay đổi, việc chia nhóm có thể che giấu một hiệu ứng thật. Dùng bảng nào là tùy câu hỏi, không tùy phép tính.
:::

::: check chk:mis-simpson
1. Trong @ex:mis-clinics, cho phòng khám P các trọng số của phòng khám Q, 0.8 cho thể nhẹ và 0.2 cho thể nặng. Tìm tỉ lệ của nó, và so sánh với 82%.
2. Một trường có tỉ lệ thi đỗ 70% với nam và 60% với nữ ở mỗi môn trong hai môn. Nữ có thể có tỉ lệ thi đỗ cao hơn khi tính chung cả hai môn không? Hãy giải thích bằng các trọng số.
3. Trong bảng Berkeley, tìm tỉ lệ của khoa A tính chung cho nam và nữ.
:::

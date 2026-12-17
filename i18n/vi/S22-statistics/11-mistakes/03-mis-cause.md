---
title: "Nguyên nhân, thời gian và hồi quy"
source: content/S22-statistics/11-mistakes/03-mis-cause.md
source_hash: "712b1ae2"
translator: agent
reviewed_by: ""
---

Một sai lầm thường gặp là đọc ra một nguyên nhân từ dữ liệu không thể cho thấy nguyên nhân. Chương 6 đã cho thấy một tương quan không chứng minh một nguyên nhân (@sec:crr-cause), như với cỡ giày và khả năng đọc (@ex:crr-shoes). Mục này thêm hai cách nữa khiến người ta thấy một nguyên nhân sai: một thứ tự theo thời gian và một lực kéo về phía trung bình.

## Sau điều này, nên vì điều này

::: definition def:mis-post-hoc (Ngụy biện post hoc)
**Ngụy biện post hoc** là kết luận rằng một biến cố B do một biến cố A gây ra, chỉ vì B đến sau A. Cái tên này đến từ câu Latin “post hoc, ergo propter hoc”: sau điều này, nên vì điều này.
:::

Huff đặt tên chương của ông về sai lầm này là “Post Hoc Rides Again” [@huff1954]. Sai lầm này rất tự nhiên, vì một nguyên nhân luôn đến trước kết quả của nó. Nhưng điều ngược lại không đúng: nhiều biến cố đến trước một kết quả mà không gây ra kết quả đó.

::: example ex:mis-cold (Một cách chữa cảm lạnh)
Một người đàn ông bị cảm lạnh uống một loại trà thảo mộc trong một tuần. Sau một tuần, cơn cảm lạnh hết. Ông nói rằng trà đã chữa khỏi cho ông. Nhưng phần lớn các cơn cảm lạnh tự hết trong vòng một hoặc hai tuần mà không cần chữa gì, nên điều này không phải là bằng chứng cho trà. Để kiểm tra trà, ta cần một nhóm được uống trà và một nhóm không được uống trà, như trong Chương 1.
:::

## Hồi quy về trung bình

Sai lầm tiếp theo khó nhận ra hơn. Nó xuất hiện mỗi khi ta chọn người, hoặc nơi chốn, vì một giá trị cực đoan, rồi đo chúng lại. Chương 7 đã tìm ra [[regression-effect|hiệu ứng hồi quy]] bằng đường thẳng bình phương tối thiểu (@def:lsl-regression-effect): các cặp có giá trị thứ nhất cực đoan có giá trị thứ hai, tính trung bình, ít cực đoan hơn. Ở đây ta thấy cùng hiệu ứng đó trong một mô hình nhỏ mà mọi con số đều có thể đếm được, hoàn toàn không cần đường thẳng.

Hãy coi điểm một bài kiểm tra là tổng của hai phần. Một phần là năng lực thật của học sinh. Phần kia là may rủi: những câu hỏi được ra, giấc ngủ của đêm hôm trước. Một học sinh có điểm cao nhất nhiều khả năng có năng lực cao, và nhiều khả năng cũng gặp may. Ở bài kiểm tra tiếp theo, năng lực vẫn còn, nhưng may rủi là mới.

::: example ex:mis-skill-luck (Năng lực và may rủi)
Các con số của mô hình này là bịa ra. Mỗi học sinh có một năng lực $s$, là một trong các số 1, 2, 3, 4 hoặc 5. Ở mỗi bài kiểm tra trong hai bài, học sinh có một may rủi $\ell_1$ hoặc $\ell_2$, là một trong các số $-2$, $-1$, 0, 1 hoặc 2. Các điểm là $t_1 = s + \ell_1$ và $t_2 = s + \ell_2$. Cả $5^3 = 125$ bộ ba $(s, \ell_1, \ell_2)$ đều đồng khả năng, nên ta lấy một lớp gồm 125 học sinh, mỗi học sinh ứng với một bộ ba. Các điểm chạy từ $-1$ đến 7, và trung bình của mỗi bài kiểm tra là 3.
:::

::: proposition prop:mis-regression (Điểm thứ hai của một nhóm)
Trong @ex:mis-skill-luck, lấy các học sinh có điểm thứ nhất là $t$, với $t$ từ $-1$ đến 7. Trung bình điểm thứ hai của họ là $\frac{t + 3}{2}$.
:::

::: proof
Một học sinh có $t_1 = t$ khi $s + \ell_1 = t$. Với một năng lực $s$ cho trước, có một may rủi như vậy, $\ell_1 = t - s$, nếu số này nằm từ $-2$ đến 2. Vì vậy năng lực của nhóm là các số tự nhiên $s$ với $1 \leq s \leq 5$ và $t - 2 \leq s \leq t + 2$, tức là từ $u = \max(1, t - 2)$ đến $v = \min(5, t + 2)$. Mỗi cặp $(s, \ell_1)$ xuất hiện với cả 5 giá trị của $\ell_2$. Vì vậy nhóm có 5 học sinh cho mỗi năng lực từ $u$ đến $v$, và trung bình của các $\ell_2$ của họ là $\frac{-2 - 1 + 0 + 1 + 2}{5} = 0$. Trung bình của $t_2 = s + \ell_2$ là trung bình của các năng lực từ $u$ đến $v$, cộng 0. Trung bình của các số tự nhiên liên tiếp là trung bình của số đầu và số cuối, $\frac{u + v}{2}$. Nếu $t \leq 3$, thì $u = 1$ và $v = t + 2$, nên $u + v = t + 3$. Nếu $t \geq 3$, thì $u = t - 2$ và $v = 5$, nên một lần nữa $u + v = t + 3$. Vì vậy trung bình điểm thứ hai là $\frac{t + 3}{2}$.
:::

Trung bình điểm thứ hai $\frac{t + 3}{2}$ nằm chính giữa điểm thứ nhất $t$ và trung bình 3 của lớp. @fig:mis-regression cho thấy điều này. Các học sinh có điểm thứ nhất cao nhất, 6 và 7, gồm 15 học sinh. Trung bình điểm thứ nhất của họ là $\frac{19}{3} \approx 6.3$, và trung bình điểm thứ hai của họ là $\frac{14}{3} \approx 4.7$. 15 học sinh có điểm thứ nhất thấp nhất, $-1$ và 0, có trung bình điểm thứ nhất là $-\frac{1}{3}$ và trung bình điểm thứ hai là $\frac{4}{3}$. Những người giỏi nhất kém đi và những người kém nhất giỏi lên, dù không có gì thay đổi giữa hai bài kiểm tra.

::: figure fig:mis-regression {fig=s22-mis-regression width=0.8}
Trung bình điểm thứ hai của các học sinh ứng với mỗi điểm thứ nhất trong @ex:mis-skill-luck. Các điểm nằm trên đường thẳng $t_2 = \frac{t_1 + 3}{2}$, thoải hơn đường nét đứt của các điểm số bằng nhau.
:::

Đây là hiệu ứng hồi quy của Chương 7 ở một dạng chính xác. Đường thẳng đi qua các trung bình có hệ số góc $\frac12$. Ở đây năng lực và may rủi có cùng độ phân tán, nên tính trung bình, một nửa của một độ lệch cực đoan là năng lực và một nửa là may rủi. Độ phân tán của các điểm thứ hai bằng độ phân tán của các điểm thứ nhất. Vì vậy cả lớp không trở nên giống nhau hơn; chỉ một nhóm được chọn vì một giá trị thứ nhất cực đoan mới dịch về phía trung bình.

Một đội thể thao có năm tốt nhất trong một giải đấu, hay một học sinh có điểm thấp nhất lớp, thường dịch về phía trung bình ở lần sau. Một phần của giá trị cực đoan là may rủi, và may rủi không lặp lại. Quy sự thay đổi đó cho một hành động được thực hiện ở giữa là ngụy biện hồi quy của Chương 7 (@pit:lsl-fallacy).

::: pitfall pit:mis-regression-cause (Xử lý nhóm tệ nhất)
Một thị trấn đặt camera tốc độ trên 10 con đường có nhiều tai nạn nhất năm trước, và năm sau những con đường này có ít tai nạn hơn. Theo hiện tượng hồi quy về trung bình, nhiều khả năng chúng vẫn có ít tai nạn hơn dù không có camera. Để tìm hiệu quả của camera, hãy lấy một nhóm các con đường nguy hiểm và đặt camera cho một nửa trong số đó, được chọn ngẫu nhiên (@def:sty-rce).
:::

::: check chk:mis-cause
1. Một người phụ nữ bị đau lưng vào ngày tệ nhất và đến gặp một thầy lang. Hai ngày sau, cơn đau giảm. Hãy nêu hai lý do không liên quan đến thầy lang.
2. Trong @ex:mis-skill-luck, tìm trung bình điểm thứ hai của các học sinh có điểm thứ nhất là 5.
3. Giải thích vì sao các học sinh có điểm thứ nhất là 3 có trung bình điểm thứ hai là 3.
:::

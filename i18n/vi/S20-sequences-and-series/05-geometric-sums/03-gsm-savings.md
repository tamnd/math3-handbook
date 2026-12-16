---
title: "Tiết kiệm bằng các khoản gửi bằng nhau"
source: content/S20-sequences-and-series/05-geometric-sums/03-gsm-savings.md
source_hash: "47c6a791"
translator: agent
reviewed_by: ""
---

Kế hoạch của Sara trong câu hỏi mở đầu nhận cùng một khoản tiền ở cuối mỗi tháng. Trong S18, bạn đã tìm giá trị của một kế hoạch như vậy với một lần gửi mỗi năm (@prop:cmpd-savings). Ở đây ta đặt tên cho các kế hoạch này, cho phép kỳ có độ dài bất kỳ, và cho phép các khoản gửi bắt đầu ngay hoặc tăng dần.

## Niên kim

::: definition def:gsm-annuity (Niên kim)
Một **niên kim** là một dãy các khoản tiền bằng nhau, được gửi hoặc trả cách nhau những khoảng thời gian bằng nhau. Thời gian từ một khoản đến khoản tiếp theo là kỳ, và tiền lãi được cộng vào một lần trong mỗi kỳ, với lãi suất $i$ cho một kỳ. Nếu không nói gì khác, mỗi khoản được gửi ở cuối kỳ của nó.
:::

Một kế hoạch tiết kiệm 100 mỗi tháng là một niên kim, và các khoản trả của một khoản vay, của tiền thuê nhà và của lương hưu cũng vậy. Kỳ có thể là một tháng, một quý, một năm hay một khoảng thời gian bất kỳ khác. Lãi suất $i$ phải là lãi suất cho một kỳ: 0,4 % một tháng với Sara.

::: theorem thm:gsm-annuity (Giá trị của một niên kim)
Một niên kim có $n$ khoản $P$, với lãi suất $i > 0$ cho một kỳ. Ngay sau khoản cuối cùng, các khoản tiền và tiền lãi của chúng có tổng là
$$ A = P \cdot \frac{(1 + i)^n - 1}{i}. $$
:::

::: proof
Chứng minh của @prop:cmpd-savings đúng với kỳ bất kỳ. Khoản thứ $k$ được hưởng lãi trong $n - k$ kỳ, nên nó tăng thành $P(1 + i)^{n-k}$. Các giá trị này lập thành một tổng của cấp số nhân có $n$ số hạng, số hạng đầu $P$ và công bội $1 + i$. Theo @thm:gsm-sum, tổng là $P \cdot \frac{(1 + i)^n - 1}{(1 + i) - 1}$, và $(1 + i) - 1 = i$.
:::

Với Sara, $P = 100$, $i = 0.004$ và $n = 120$. Vậy kế hoạch có
$$ A = 100 \cdot \frac{1.004^{120} - 1}{0.004} \approx 100 \cdot 153.632 = 15\,363.20. $$
Cô đã gửi vào 12 000, nên 3363,20 là tiền lãi. Phân số $\frac{(1 + i)^n - 1}{i}$ là giá trị của một niên kim 1. Trước đây các ngân hàng in nó thành bảng; ngày nay máy tính cho ta giá trị này.

::: example ex:gsm-goal (Tiết kiệm cho một mục tiêu)
Minh muốn có 8000 sau 3 năm để mua một chiếc xe. Ngân hàng của Minh trả lãi 0,3 % một tháng. Minh phải tiết kiệm bao nhiêu ở cuối mỗi tháng?

Minh gửi $n = 36$ lần với $i = 0.003$. Theo @thm:gsm-annuity, $P \cdot \frac{1.003^{36} - 1}{0.003} = 8000$. Phân số khoảng 37,9559, nên $P \approx \frac{8000}{37.9559} \approx 210.77$. Tổng cộng Minh gửi vào $36 \cdot 210.77 = 7587.72$, và tiền lãi cho phần còn lại.
:::

Một số kế hoạch nhận mỗi khoản ở đầu kỳ của nó. Khi đó mỗi khoản được hưởng lãi thêm một kỳ, nên giá trị ở cuối kỳ cuối cùng bằng $(1 + i)$ lần giá trị của @thm:gsm-annuity. Bạn đã gặp kết quả này ở @exr:cmpd-start-of-year trong S18. Nếu Sara gửi ở đầu mỗi tháng, cô có $1.004 \cdot 15\,363.20 \approx 15\,424.65$ ở cuối tháng 120.

## Các khoản gửi tăng dần

Nhiều người tăng khoản tiết kiệm khi lương của họ tăng. Khi đó các khoản gửi không còn bằng nhau, nhưng chúng vẫn lập thành một cấp số nhân.

::: theorem thm:gsm-growing (Các khoản gửi tăng theo một tỉ lệ cố định)
Ở cuối mỗi kỳ, trong $n$ kỳ, có một khoản được gửi vào. Khoản thứ nhất là $D$, và mỗi khoản bằng $1 + g$ lần khoản trước nó. Lãi suất là $i > 0$ cho một kỳ, và $g \ne i$. Ngay sau khoản cuối cùng, kế hoạch có
$$ A = D \cdot \frac{(1 + i)^n - (1 + g)^n}{i - g}. $$
:::

::: proof
Khoản thứ $k$ là $D(1 + g)^{k-1}$, và nó tăng trong $n - k$ kỳ thành $D(1 + g)^{k-1}(1 + i)^{n-k}$. Đưa $D(1 + i)^{n-1}$ ra khỏi mỗi số hạng, và đặt $q = \frac{1 + g}{1 + i}$. Khi đó
$$ A = D(1 + i)^{n-1}\left(1 + q + q^2 + \dots + q^{n-1}\right). $$
Vì $g \ne i$ nên $q \ne 1$, và @thm:gsm-sum cho $A = D(1 + i)^{n-1} \cdot \frac{q^n - 1}{q - 1}$. Mà $(1 + i)^{n-1}\left(q^n - 1\right) = \frac{(1 + g)^n - (1 + i)^n}{1 + i}$ và $q - 1 = \frac{g - i}{1 + i}$. Chia cho nhau, và các thừa số $1 + i$ triệt tiêu.
:::

::: example ex:gsm-growing (Một kế hoạch tăng 3 % mỗi năm)
Lan tiết kiệm 1200 ở cuối năm thứ nhất, và mỗi năm cô tiết kiệm nhiều hơn năm trước 3 %. Tài khoản của cô trả lãi 5 % một năm. Sau 20 năm, cô có
$$ 1200 \cdot \frac{1.05^{20} - 1.03^{20}}{0.05 - 0.03} \approx 50\,831.19. $$
Cô đã gửi vào $1200 \cdot \frac{1.03^{20} - 1}{0.03} \approx 32\,244.45$, theo @thm:gsm-sum. Với 1200 mỗi năm và không tăng, cô sẽ chỉ có 39 679,14.
:::

## Bắt đầu sớm

Thời gian làm được nhiều việc hơn các khoản gửi. Ana tiết kiệm 2000 ở cuối mỗi năm từ 25 tuổi đến 34 tuổi, rồi cô dừng lại và để tiền trong tài khoản. Tom bắt đầu từ 35 tuổi và tiết kiệm 2000 ở cuối mỗi năm cho đến 64 tuổi. Cả hai đều được lãi 6 % một năm. Ai có nhiều tiền hơn ở tuổi 65?

Ana gửi 10 lần, và theo @thm:gsm-annuity, các khoản này có giá trị $2000 \cdot \frac{1.06^{10} - 1}{0.06} \approx 26\,361.59$ ở tuổi 35. Sau đó số tiền này tăng thêm trong 30 năm nữa, thành $26\,361.59 \cdot 1.06^{30} \approx 151\,407.56$. Tom gửi 30 lần, có giá trị $2000 \cdot \frac{1.06^{30} - 1}{0.06} \approx 158\,116.37$ ở tuổi 65. Ana đã gửi vào 20 000 và Tom đã gửi vào 60 000, nhưng cuối cùng họ có số tiền gần như nhau, như @fig:gsm-early cho thấy.

::: figure fig:gsm-early {fig=s20-gsm-early width=0.9}
Tài khoản của Ana và Tom từ 25 tuổi đến 65 tuổi, mỗi năm một chấm, với lãi suất 6 % một năm. Ana gửi vào 2000 mỗi năm trong 10 năm rồi dừng lại. Tom gửi vào 2000 mỗi năm trong 30 năm. Ở tuổi 65, Ana có 151 407,56 và Tom có 158 116,37.
:::

::: check chk:gsm-savings
1. Tìm giá trị của một niên kim 250 mỗi quý trong 5 năm, với lãi suất 1 % một quý, ngay sau khoản cuối cùng.
2. Bạn phải tiết kiệm bao nhiêu ở cuối mỗi năm trong 10 năm, với lãi suất 4 % một năm, để có 30 000?
3. Trong @thm:gsm-growing, vì sao ta phải có $g \ne i$? Tìm giá trị của kế hoạch khi $g = i$.
:::

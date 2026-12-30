---
title: "Giá trị hiện tại và trả một khoản vay"
source: content/S20-sequences-and-series/05-geometric-sums/04-gsm-loans.md
source_hash: "9592973f"
translator: agent
reviewed_by: ""
---

Người tiết kiệm trả tiền bây giờ và nhận tiền về sau. Người đi vay nhận tiền bây giờ và trả về sau. Để so sánh tiền ở những thời điểm khác nhau, ta dời mỗi khoản tiền về cùng một thời điểm. Với người tiết kiệm, thời điểm này là lúc kết thúc, và với người đi vay, đó là lúc bắt đầu.

## Giá trị hiện tại

::: definition def:gsm-present-value (Giá trị hiện tại)
Cho lãi suất là $i > 0$ cho một kỳ. **Giá trị hiện tại** của một khoản $A$ được trả sau $k$ kỳ là
$$ \frac{A}{(1 + i)^k} = A(1 + i)^{-k}. $$
Đó là khoản tiền sẽ tăng thành $A$ sau $k$ kỳ với lãi suất $i$.
:::

Bạn đã gặp giá trị hiện tại trong S18 (@sec:cmpd-yearly). Chẳng hạn, với lãi suất 5 % một năm, giá trị hiện tại của 1000 sau 3 năm là $1000 \cdot 1.05^{-3} \approx 863.84$. Nếu bây giờ bạn gửi 863,84 vào ngân hàng, bạn có 1000 sau 3 năm. Dời một khoản tiền về trước $k$ kỳ là chia nó cho $(1 + i)^k$, và dời nó về sau $k$ kỳ là nhân nó với $(1 + i)^k$.

::: theorem thm:gsm-present (Giá trị hiện tại của một niên kim)
Một niên kim có $n$ khoản $P$, ở cuối các kỳ $1, 2, \dots, n$, với lãi suất $i > 0$ cho một kỳ. Các giá trị hiện tại của các khoản này có tổng là
$$ V = P \cdot \frac{1 - (1 + i)^{-n}}{i}. $$
:::

::: proof
Khoản ở cuối kỳ $k$ có giá trị hiện tại $P(1 + i)^{-k}$. Vậy
$$ V = P(1 + i)^{-1} + P(1 + i)^{-2} + \dots + P(1 + i)^{-n}. $$
Đây là một tổng của cấp số nhân có $n$ số hạng, số hạng đầu $P(1 + i)^{-1}$ và công bội $(1 + i)^{-1}$, nhỏ hơn 1. Theo @thm:gsm-sum,
$$ V = \frac{P}{1 + i} \cdot \frac{1 - (1 + i)^{-n}}{1 - (1 + i)^{-1}}. $$
Mẫu số là $1 - \frac{1}{1 + i} = \frac{i}{1 + i}$, nên các thừa số $1 + i$ triệt tiêu và $V = P \cdot \frac{1 - (1 + i)^{-n}}{i}$.
:::

@fig:gsm-present biểu diễn năm số hạng của tổng với 1000 mỗi năm và lãi suất 6 %. Khoản trả càng muộn thì giá trị hiện tại của nó càng nhỏ. Gộp lại, chúng có giá trị $1000 \cdot \frac{1 - 1.06^{-5}}{0.06} \approx 4212.36$ ở thời điểm hiện tại.

::: figure fig:gsm-present {fig=s20-gsm-present width=0.95}
Năm khoản 1000 ở cuối các năm 1 đến 5 trên một trục thời gian, với lãi suất 6 % một năm. Mỗi mũi tên dời một khoản về năm 0. Các cột ở năm 0 là các giá trị hiện tại 943,40; 890,00; 839,62; 792,09 và 747,26. Nếu không làm tròn, tổng của chúng là 4212,36.
:::

Giá trị $V$ lúc bắt đầu và giá trị $A$ của @thm:gsm-annuity lúc kết thúc đi đôi với nhau: $V(1 + i)^n = P \cdot \frac{(1 + i)^n - 1}{i} = A$. Vậy $V$ là giá trị hiện tại của $A$, đúng như phải thế.

## Khoản trả của một khoản vay

Một ngân hàng cho vay $L$ bây giờ và nhận lại $n$ khoản trả bằng nhau $P$. Với lãi suất $i$ của khoản vay, các khoản trả phải có giá trị bằng $L$ ở thời điểm hiện tại. Trong S18, bạn đã chứng minh điều này ở @exr:cmpd-loan-present. Vậy $L = V$, và ta giải để tìm $P$.

::: proposition prop:gsm-payment (Khoản trả của một khoản vay)
Một khoản vay $L$ với lãi suất $i > 0$ cho một kỳ được trả lại bằng $n$ khoản bằng nhau ở cuối các kỳ. Mỗi khoản trả là
$$ P = \frac{L i}{1 - (1 + i)^{-n}}. $$
:::

::: proof
Khoản nợ bằng 0 sau lần trả cuối cùng khi và chỉ khi các khoản trả có giá trị bằng $L$ ở thời điểm hiện tại, như trong @prop:cmpd-loan và @exr:cmpd-loan-present. Theo @thm:gsm-present, điều này nghĩa là $P \cdot \frac{1 - (1 + i)^{-n}}{i} = L$. Nhân với $i$ và chia cho $1 - (1 + i)^{-n}$, là một số dương.
:::

Nhân cả tử và mẫu với $(1 + i)^n$, và bạn được $P = \frac{L i (1 + i)^n}{(1 + i)^n - 1}$, dạng của @prop:cmpd-loan.

## Bảng trả nợ

::: definition def:gsm-repayment-table (Bảng trả nợ)
Một **bảng trả nợ** của một khoản vay có một hàng cho mỗi khoản trả. Mỗi hàng cho biết khoản trả, tiền lãi của kỳ, phần của khoản trả dùng để trả bớt nợ, và khoản nợ sau lần trả.
:::

Trong mỗi kỳ, tiền lãi bằng $i$ lần khoản nợ lúc đầu kỳ. Khoản trả trước hết trả tiền lãi này. Phần còn lại của khoản trả trả bớt một phần khoản nợ. Kenji vay 20 000 với lãi suất 6 % một năm trong 5 năm. Theo @prop:gsm-payment, mỗi năm anh trả $P = \frac{20\,000 \cdot 0.06}{1 - 1.06^{-5}} \approx 4747.93$. Đây là bảng trả nợ của anh, với mỗi khoản tiền làm tròn đến hai chữ số thập phân.

| năm | khoản trả | tiền lãi | trả bớt nợ | nợ còn lại |
|---|---|---|---|---|
| 1 | 4747,93 | 1200,00 | 3547,93 | 16 452,07 |
| 2 | 4747,93 | 987,12 | 3760,81 | 12 691,26 |
| 3 | 4747,93 | 761,48 | 3986,45 | 8704,81 |
| 4 | 4747,93 | 522,29 | 4225,64 | 4479,17 |
| 5 | 4747,92 | 268,75 | 4479,17 | 0,00 |

Việc làm tròn để thừa ra 0,01 ở cuối, nên khoản trả cuối cùng nhỏ hơn 0,01. Tổng cộng Kenji trả $5 \cdot 4747.93 - 0.01 = 23\,739.64$, nên khoản vay làm anh tốn 3739,64 tiền lãi.

Hãy nhìn cột “trả bớt nợ”: $3760.81 \approx 1.06 \cdot 3547.93$, và $3986.45 \approx 1.06 \cdot 3760.81$. Các phần trả bớt nợ tăng theo thừa số 1,06 mỗi năm.

::: proposition prop:gsm-principal (Các phần trả bớt nợ)
Một khoản vay $L$ với lãi suất $i > 0$ cho một kỳ được trả lại bằng $n$ khoản bằng nhau $P$. Gọi $c_k$ là phần của khoản trả thứ $k$ dùng để trả bớt nợ. Khi đó $c_1 = P - iL$, và $c_{k+1} = (1 + i)c_k$ với mỗi $k$. Vậy $c_1, c_2, \dots, c_n$ là một cấp số nhân với công bội $1 + i$, và tổng của nó bằng $L$.
:::

::: proof
Gọi $B_k$ là khoản nợ sau lần trả thứ $k$, với $B_0 = L$. Khoản trả thứ $k + 1$ trả tiền lãi $iB_k$, nên $c_{k+1} = P - iB_k$, và khoản nợ giảm xuống còn $B_k - c_{k+1}$. Nói riêng, $c_1 = P - iL$. Vì $B_k = B_{k-1} - c_k$,
$$ c_{k+1} = P - iB_k = P - iB_{k-1} + ic_k = c_k + ic_k = (1 + i)c_k. $$
Gộp lại, các phần $c_1, \dots, c_n$ trả hết toàn bộ khoản nợ, vì khoản nợ bằng 0 sau lần trả cuối cùng. Vậy tổng của chúng bằng $L$.
:::

Mệnh đề này cho một cách kiểm tra @prop:gsm-payment. Theo @thm:gsm-sum, tổng các phần là $c_1 \cdot \frac{(1 + i)^n - 1}{i}$. Với $c_1 = P - iL$, tổng này bằng $L$ khi và chỉ khi $P\left((1 + i)^n - 1\right) = iL(1 + i)^n$, và đây lại là khoản trả của @prop:cmpd-loan.

## Các khoản vay dài hạn

Với một khoản vay dài hạn, tiền lãi chiếm phần lớn các khoản trả đầu tiên. Ana và Tom mua một căn hộ với khoản vay 200 000, lãi suất 4 % một năm trong 25 năm. Khoản trả của họ là $\frac{200\,000 \cdot 0.04}{1 - 1.04^{-25}} \approx 12\,802.39$ mỗi năm. Tiền lãi của năm thứ nhất là 8000, nên chỉ có 4802,39 của khoản trả thứ nhất dùng để trả bớt nợ. Tổng cộng họ trả $25 \cdot 12\,802.39 \approx 320\,060$, nhiều hơn khoản vay 120 060. @fig:gsm-split cho thấy mỗi khoản trả được chia ra như thế nào. Lúc đầu khoản nợ giảm chậm: sau 15 trong 25 năm, họ vẫn còn nợ 103 838,87, nhiều hơn một nửa khoản vay.

::: figure fig:gsm-split {fig=s20-gsm-split width=0.9}
25 khoản trả hằng năm 12 802,39 cho một khoản vay 200 000 với lãi suất 4 %. Phần đậm của mỗi cột là tiền lãi, và phần nhạt trả bớt nợ. Các phần nhạt tăng theo thừa số 1,04 mỗi năm, từ 4802,39 đến khoảng 12 310.
:::

::: check chk:gsm-loans
1. Tìm giá trị hiện tại của 5000 sau 4 năm với lãi suất 3 % một năm.
2. Tìm giá trị hiện tại của 60 khoản 300, mỗi khoản ở cuối mỗi tháng, với lãi suất 0,5 % một tháng.
3. Một khoản vay 9000 với lãi suất 1 % một tháng được trả lại bằng 24 khoản bằng nhau hằng tháng. Tìm khoản trả và hàng đầu tiên của bảng trả nợ.
4. Trong bảng của Kenji, phần đầu tiên trả bớt nợ là 3547,93. Dùng @prop:gsm-principal để tìm phần trả bớt nợ ở năm 5 mà không dùng bảng.
:::

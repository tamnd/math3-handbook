---
title: Chi phí của các phép tính số học
source: content/T1-elementary-number-theory/11-primality-factoring/01-prt-cost.md
source_hash: "c5060229"
translator: agent
reviewed_by: ""
---

Một phép thử cho một số nguyên có 600 chữ số phải được đánh giá theo chi phí của nó. Ta đếm các phép toán chữ số: tổng hoặc tích của hai chữ số, kèm phần nhớ, trong một cơ số $b$. Trên giấy, $b = 10$. Máy tính làm việc với các từ 64 bit, nên $b = 2^{64}$, và một từ chứa khoảng 19 chữ số thập phân.

::: proposition prop:prt-power-cost (Chi phí của các phép tính modulo)
Cho $n \geq 2$ có $k$ chữ số trong cơ số $b$. Có một hằng số $c$, không phụ thuộc vào $n$ lẫn $b$, sao cho các điều sau đúng.

1. Một tổng hoặc một hiệu của hai số nhỏ hơn $n$ tốn nhiều nhất $c k$ phép toán chữ số.
2. Một tích $xy \bmod n$ của hai số dư tốn nhiều nhất $c k^2$ phép toán chữ số.
3. Một lũy thừa $a^e \bmod n$ với $1 \leq e < n$ tốn nhiều nhất $2 c k^3 \log_2 b$ phép toán chữ số.
:::

::: proof
Phần 1 là phép cộng ở trường học, mỗi lần một chữ số và một phần nhớ. Với phần 2, phép nhân ở trường học lập $k^2$ tích của một chữ số của $x$ với một chữ số của $y$, rồi cộng $k$ hàng đã dịch chỗ. Phép chia dài $xy < n^2$ cho $n$ tìm nhiều nhất $k + 1$ chữ số của thương. Mỗi chữ số được đoán từ các chữ số đầu, rồi được kiểm tra bằng một phép nhân và một phép trừ $k + 1$ chữ số, và Knuth chứng tỏ rằng phép đoán sai lệch nhiều nhất 2 [@knuth1997]. Vậy phần dư cũng tốn một hằng số nhân $k^2$. Với phần 3, @prop:zn-power-cost dùng nhiều nhất $2 \log_2 e$ tích modulo $n$, và $\log_2 e < \log_2 n \leq k \log_2 b$.
:::

Vậy nhân đôi số chữ số làm một lũy thừa modulo tốn kém gấp khoảng tám lần. Có những phương pháp nhân nhanh hơn. Phương pháp Karatsuba năm 1962 nhân hai số có $k$ chữ số với khoảng $k^{1.585}$ phép toán chữ số [@knuth1997], và gói `math/big` của Go dùng nó cho các số dài. Với các phép thử trong chương này, chặn của phép nhân ở trường học là đủ.

## Phép chia thử

Theo @prop:pc-trial-division, một hợp số $n$ có một ước nguyên tố $p \leq \sqrt n$. Vậy $n$ là số nguyên tố nếu không có $p \leq \sqrt n$ nào chia hết nó. Với $n$ có $k$ chữ số, việc này cần đến khoảng $10^{k/2}/2$ phép chia cho các số lẻ nhỏ hơn $\sqrt n$. Chỉ chia cho các số nguyên tố giúp ích ít: theo Chương 10, có khoảng $\sqrt n/\log \sqrt n$ số như thế.

Với $k = 600$, phép chia thử cần khoảng $10^{300}$ phép chia. Một lũy thừa Fermat $a^{n-1} \bmod n$ cần khoảng 4000 tích modulo $n$, mỗi tích gồm khoảng $(600/19)^2 \approx 1000$ tích của các từ. @fig:prt-cost so sánh hai cách. Phép chia thử mất một giây ở gần 19 chữ số, một năm ở gần 30 chữ số, và kéo dài hơn tuổi của vũ trụ ở gần 53 chữ số. Hai mươi lũy thừa modulo $n$ vẫn dưới một giây cho đến 1000 chữ số.

::: figure fig:prt-cost {fig=t1-prt-cost width=0.85}
Một mô hình của thời gian kiểm tra một số nguyên có $k$ chữ số, với $10 \leq k \leq 1000$, trên một máy tính thực hiện $10^9$ phép toán mỗi giây trên các từ 19 chữ số. Phép chia thử cần khoảng $10^{k/2}/2$ phép chia. Phép thử Miller-Rabin với 20 cơ sở cần 20 lũy thừa modulo $n$. Các đường nét đứt đánh dấu một giây, một năm và tuổi của vũ trụ.
:::

Phần còn lại của chương thay việc tìm một ước bằng các sự kiện về lũy thừa modulo $n$ đúng với mọi số nguyên tố. Một phép thử như thế thì nhanh, và công việc là chứng tỏ rằng các hợp số trượt nó.

::: check chk:prt-cost
1. @alg:zn-power-mod cần bao nhiêu phép bình phương và phép nhân cho $2^{560} \bmod 561$?
2. Phép chia thử cần khoảng bao nhiêu phép chia cho các số lẻ với một số nguyên tố gần $10^{20}$?
3. Một lũy thừa modulo một số nguyên có 300 chữ số mất 1 mili giây. Theo @prop:prt-power-cost, với 600 chữ số thì nó mất khoảng bao lâu?
:::

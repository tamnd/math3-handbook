---
title: Các số trong bộ Elements
source: content/F12-history-of-mathematics/03-greek-mathematics/08-eucl-numbers.md
source_hash: "d4cd7fd5"
translator: agent
reviewed_by: ""
---

Các Quyển VII tới IX của bộ Elements nói về các số nguyên. Một số là một số lượng gồm các đơn vị, và một số “đo” một số khác nếu nó chia hết số đó. Quyển VII mở đầu bằng anthyphairesis (@sec:eucl-anthyphairesis). Quyển IX kết thúc bằng hai kết quả vẫn còn được dạy: có nhiều số nguyên tố hơn mọi danh sách cho trước, và một quy tắc tạo ra các số hoàn hảo.

## Nhiều số nguyên tố hơn mọi số lượng cho trước

Heath dịch IX.20 như sau [@heath1908, vol. II, p. 412]:

> “Các số nguyên tố nhiều hơn mọi số lượng các số nguyên tố cho trước.”

Euclid lấy ba số nguyên tố $A$, $B$, $C$ làm số lượng cho trước. Ông lấy số nhỏ nhất $DE$ mà chúng đo được và cộng thêm đơn vị $DF$. Số $EF$ hoặc là số nguyên tố, hoặc có một số nguyên tố $G$ đo được nó. Trong trường hợp thứ hai, $G$ không phải là $A$, $B$ hay $C$, vì nếu không thì $G$ sẽ đo được $DE$ và $EF$, và do đó đo được đơn vị. Trong cả hai trường hợp đều có một số nguyên tố không nằm trong danh sách (p. 412). Bằng lời hiện đại, không danh sách hữu hạn nào chứa mọi số nguyên tố. Đây là @thm:infinitely-many-primes trong F1, với cùng chứng minh.

Phát biểu lại làm mất hai điều. Euclid không bao giờ nói về tập hợp mọi số nguyên tố, hay về một tập hợp vô hạn. Ông chỉ ra rằng mọi danh sách cho trước đều có thể làm dài thêm, và ông chỉ ra điều đó cho một danh sách gồm ba số, như một mẫu cho mọi danh sách. Và Euclid dùng số nhỏ nhất mà các số nguyên tố đo được, còn chứng minh hiện đại dùng tích của chúng. Cả hai đều dùng được, vì chứng minh chỉ cần một số mà mỗi số nguyên tố đã cho đều đo được.

## Số hoàn hảo

Một số là *hoàn hảo* nếu nó bằng tổng các ước thực sự của nó, các “phần” của nó theo cách nói của Euclid. Chẳng hạn $6 = 1 + 2 + 3$ và $28 = 1 + 2 + 4 + 7 + 14$. Mệnh đề cuối cùng của Quyển IX, IX.36, viết [@heath1908, vol. II, p. 421]:

> “Nếu bắt đầu từ một đơn vị, ta đặt liên tiếp bao nhiêu số tùy ý theo tỉ lệ gấp đôi, cho tới khi tổng của tất cả trở thành số nguyên tố, và nếu tổng đó nhân với số cuối cùng tạo ra một số nào đó, thì tích sẽ là số hoàn hảo.”

Các số theo tỉ lệ gấp đôi là $1, 2, 4, \ldots, 2^{n-1}$. Tổng của chúng là $2^n - 1$, và số cuối cùng trong chúng là $2^{n-1}$.

::: proposition prop:eucl-perfect (Elements IX.36) {lean="none: Mathlib has Nat.Perfect, and the chapter proves the fact in full"}
Cho $n \ge 2$. Nếu $p = 2^n - 1$ là số nguyên tố thì $N = 2^{n-1} p$ là số hoàn hảo.
:::

::: proof
Trước hết ta tìm mọi ước của $N$. Cho $d$ chia hết $N$, và viết $d = 2^i m$ với $m$ lẻ. Khi đó $m$ chia hết $N = 2^{n-1} p$. Vì $m$ lẻ, nó không có thừa số nguyên tố chung nào với $2^{n-1}$, nên theo bổ đề Euclid (@thm:euclid-lemma), $m$ chia hết $p$. Vậy $m = 1$ hoặc $m = p$. Ngoài ra $2^i$ chia hết $2^{n-1} p$ với $p$ lẻ, nên $i \le n - 1$. Do đó các ước của $N$ là các số $2^i$ và $2^i p$ với $0 \le i \le n - 1$. $2n$ số này khác nhau, vì số nguyên tố $p$ chia hết mỗi $2^i p$ và không chia hết $2^i$ nào.

Tổng của chúng là
$$ \sum_{i=0}^{n-1} 2^i + p \sum_{i=0}^{n-1} 2^i = (1 + p)(2^n - 1) = 2^n p = 2N. $$
Các ước thực sự là mọi ước trừ chính $N$, nên tổng của chúng là $2N - N = N$.
:::

Với $n = 2, 3, 5, 7$, các số $2^n - 1$ là các số nguyên tố $3, 7, 31, 127$, và quy tắc cho $6$, $28$, $496$ và $8128$. Với $n = 11$ nó không dùng được, vì $2^{11} - 1 = 2047 = 23 \cdot 89$ không phải là số nguyên tố (@exr:eucl-perfect-numbers). Heath thuật lại rằng Nicomachus biết bốn số hoàn hảo này và không biết số nào khác [@heath1921v1, p. 74]. Nicomachus nói rằng có một số dưới 10, một số giữa 10 và 100, một số giữa 100 và 1000, và một số giữa 1000 và $10^4$. Ông nói thêm rằng chúng lần lượt tận cùng bằng 6 và 8. Heath nhận xét rằng mọi số có dạng của Euclid đều tận cùng bằng 6 hoặc 8, nhưng không lần lượt: số thứ năm và số thứ sáu đều tận cùng bằng 6. Iamblichus gợi ý rằng quy luật này tiếp diễn, với một số hoàn hảo giữa $10^{4k}$ và $10^{4(k+1)}$ cho mỗi $k$. Danh sách của Heath ở p. 75 cho thấy điều này sai. Số hoàn hảo thứ năm là $33\,550\,336$, và cả số thứ sáu lẫn số thứ bảy đều nằm giữa $10^8$ và $10^{12}$.

Điều ngược lại của IX.36 cũng đúng: mọi số hoàn hảo chẵn đều có dạng $2^{n-1}(2^n - 1)$ với $2^n - 1$ là số nguyên tố. Điều ngược lại được ghi nhận là của Euler. Cuốn T1 chứng minh nó trong Chương 5 của mình, về các hàm số học. Chúng tôi chưa mở bài báo của Euler, nên cuốn sách này không cho niên đại hay nơi xuất bản của nó. Người ta chưa biết có số hoàn hảo lẻ nào hay không.

::: check chk:eucl-numbers

1. Tìm các ước thực sự của 496 và kiểm tra rằng tổng của chúng là 496.
2. Trong chứng minh IX.20 của Euclid với $A = 2$, $B = 3$, $C = 7$, hãy tìm $EF$. Nó có phải là số nguyên tố không?
3. Vì sao trong @prop:eucl-perfect phải có $n \ge 2$?
:::

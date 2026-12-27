---
title: "Một thuật toán đa thức mạnh"
source: content/C7-combinatorial-optimization/04-flows-cuts/06-fcut-mean-cycle.md
source_hash: "ecfae701"
translator: agent
reviewed_by: ""
---

Theo @thm:fcut-optimality, một luồng là rẻ nhất khi và chỉ khi mạng thặng dư của nó không có chu trình âm. Vậy đây là một thuật toán chỉ gồm một dòng: *chừng nào còn một chu trình âm, hãy gửi nhiều nhất có thể đi một vòng theo nó.* Mỗi vòng làm luồng rẻ hơn. Với dữ liệu nguyên, thuật toán dừng. Nhưng nó cần bao nhiêu vòng?

Hãy thêm vào mạng của @fig:flw-slow một cung từ $t$ đến $s$ với chi phí $-1$ và khả năng thông qua $2C$, và cho mọi cung khác chi phí 0. Một cách chọn chu trình không khéo cần $2C$ vòng, như trong D12. Goldberg và Tarjan tìm ra rằng một quy tắc tốt là đủ: *lấy một chu trình có chi phí trung bình nhỏ nhất.*

## Hai vòng làm bằng tay

Một lưu thông trên bốn đỉnh bắt đầu với $f = 0$.

| cung | $1 \to 2$ | $2 \to 3$ | $3 \to 1$ | $3 \to 4$ | $4 \to 1$ |
| --- | --- | --- | --- | --- | --- |
| khả năng thông qua | 3 | 3 | 2 | 2 | 2 |
| chi phí | 1 | $-3$ | 0 | $-2$ | 1 |

Có hai chu trình. Chu trình 1, 2, 3 có chi phí $-2$ và trung bình $-\frac23$. Chu trình 1, 2, 3, 4 có chi phí $-3$ và trung bình $-\frac34$. Trung bình thứ hai nhỏ hơn, nên ta gửi 2 đơn vị đi một vòng theo chu trình này, và khi đó $3 \to 4$ và $4 \to 1$ đều đầy. Bây giờ vẫn còn chỗ cho 1 đơn vị theo vòng 1, 2, 3. Khi đó $1 \to 2$ và $2 \to 3$ đều đầy. Luồng là $3, 3, 1, 2, 2$, với chi phí $2 \cdot (-3) + 1 \cdot (-2) = -8$.

Bây giờ mạng thặng dư có các cung ngược của cả năm cung, và $3 \to 1$ theo chiều thuận với phần còn trống 1. Các chu trình có ít nhất ba cung của nó là 1, 3, 2 với chi phí 2, rồi 1, 4, 3, 2 với chi phí 3, và 1, 4, 3 với chi phí 1. Một cung và cung ngược của chính nó tạo thành một chu trình có chi phí 0. Không chu trình nào âm, nên luồng là rẻ nhất.

## Định lý

Thuật toán *triệt tiêu theo trung bình nhỏ nhất* (minimum mean canceling) bắt đầu với một luồng chấp nhận được $f$ bất kỳ. Chừng nào $D_f$ còn một chu trình âm, thuật toán lấy một [[minimum-mean-cycle|chu trình có trung bình nhỏ nhất]] $C$ của $D_f$ và gửi nhiều nhất có thể đi một vòng theo $C$.

::: theorem thm:fcut-mean-cycle (Goldberg và Tarjan) {lean="none: Mathlib không có luồng trên mạng; được các phép thử Go kiểm tra"}
Cho $D$ có $n$ đỉnh và $m$ cung, với các khả năng thông qua $0 \le u \le \infty$ và các chi phí thực $c$. Giả sử $D$ không có chu trình âm nào gồm toàn các cung có khả năng thông qua vô hạn. Khi đó thuật toán triệt tiêu theo trung bình nhỏ nhất, từ mỗi luồng chấp nhận được, dừng với một luồng có chi phí nhỏ nhất sau nhiều nhất $m^2 \lceil n \ln(2n) \rceil = O(n m^2 \log n)$ vòng.
:::

Cận này không phụ thuộc vào độ lớn của các số. Chứng minh đo xem một luồng còn cách luồng tốt nhất bao xa. Với một luồng chấp nhận được $f$, cho $\varepsilon(f)$ là số $\varepsilon \ge 0$ nhỏ nhất sao cho có một hàm $\pi$ với
$$ c_\pi(e) \ge -\varepsilon \quad \text{với mỗi cung } e \text{ của } D_f . $$ {#eq:fcut-epsilon}
Theo @thm:fcut-optimality, $f$ là rẻ nhất khi và chỉ khi $\varepsilon(f) = 0$. Nếu $D_f$ có một chu trình âm, cho $\mu < 0$ là trung bình nhỏ nhất. Theo @eq:spst-mean-dual, $\varepsilon(f) = -\mu$. Trong ví dụ, $\varepsilon$ là $\frac34$, rồi $\frac23$, rồi 0.

::: proof
Mỗi vòng đều làm được: một chu trình âm có một cung với phần còn trống hữu hạn, vì các cung ngược có phần còn trống hữu hạn và $D$ không có chu trình âm nào gồm toàn các cung có khả năng thông qua vô hạn.

*Bước 1: $\varepsilon$ không bao giờ tăng.* Cho $C$ là chu trình của một vòng, cho $\varepsilon = \varepsilon(f)$, và cho $\pi$ thỏa @eq:fcut-epsilon. Trung bình của $c$ trên $C$ là $-\varepsilon$, và trung bình của $c_\pi$ cũng vậy. Không cung nào của $C$ có $c_\pi(e) < -\varepsilon$, nên mọi cung của $C$ có đúng $c_\pi(e) = -\varepsilon$. Các cung thặng dư mới là các cung ngược của các cung của $C$, và chúng có chi phí rút gọn $+\varepsilon$. Vậy sau vòng đó, @eq:fcut-epsilon vẫn đúng với cùng $\pi$ và $\varepsilon$.

*Bước 2: trong $m$ vòng, $\varepsilon$ giảm theo hệ số $1 - \frac1n$ hoặc nhanh hơn, nếu thuật toán chưa dừng.* Cho $\varepsilon_0$ là giá trị trước các vòng này, và cố định một $\pi$ cho nó. Chừng nào mọi cung của các chu trình được chọn có $c_\pi(e) < 0$, mọi cung thặng dư mới có chi phí rút gọn dương, và cung có phần còn trống nhỏ nhất biến mất. Vậy mỗi vòng như thế làm giảm số cung thặng dư có $c_\pi(e) < 0$. Lúc bắt đầu, số này nhiều nhất là $m$, vì $a$ và $\bar a$ có chi phí rút gọn đối nhau. Nếu cả $m$ vòng đều thuộc loại này, thì không còn cung thặng dư nào có chi phí rút gọn âm, và luồng là rẻ nhất. Nếu không, hãy xét vòng đầu tiên mà chu trình $C$ của nó có một cung với $c_\pi(e) \ge 0$. Cho đến lúc đó, mọi cung thặng dư có $c_\pi(e) \ge -\varepsilon_0$. Chu trình có $\lvert C \rvert \le n$ cung, nên trung bình của nó ít nhất là
$$ \frac{(\lvert C \rvert - 1)(-\varepsilon_0)}{\lvert C \rvert} \ge -\Bigl(1 - \frac1n\Bigr) \varepsilon_0 . $$
Vậy $\varepsilon$ nhiều nhất là $(1 - \frac1n) \varepsilon_0$ trước vòng này, và theo bước 1, cả về sau nữa.

*Bước 3: một cung có chi phí rút gọn lớn thì cố định.* Cho $f'$ là một luồng của lần chạy có $\varepsilon' = \varepsilon(f') > 0$, và cho $\pi'$ thỏa @eq:fcut-epsilon với $f'$ và $\varepsilon'$. Cho $e$ là một cung thuận hoặc một cung ngược có $c_{\pi'}(e) \le -2n\varepsilon'$. Ta khẳng định rằng luồng trên cung của $e$ là như nhau trong $f'$ và trong mọi luồng $f''$ về sau. Trước hết, $e$ không nằm trong $D_{f'}$, vì chi phí rút gọn của nó nhỏ hơn $-\varepsilon'$. Vậy nếu luồng trên cung đó thay đổi, thì theo @lem:fcut-difference cho $f'$ và $f''$, có một chu trình $C$ trong $D_{f'}$ chứa cung ngược của $e$. Cung này có chi phí rút gọn ít nhất là $2n\varepsilon'$, và các cung khác của $C$, nhiều nhất là $n - 1$ cung, có chi phí rút gọn ít nhất là $-\varepsilon'$. Vậy $c(C) \ge 2n\varepsilon' - (n - 1)\varepsilon' > n\varepsilon'$. Thay đổi từ $f'$ đến $f''$ gửi một lượng dương đi một vòng theo $C$. Vậy trong $D_{f''}$, mọi cung của $C$ dùng được theo chiều ngược lại. Chu trình theo chiều kia có nhiều nhất $n$ cung và có chi phí dưới $-n\varepsilon'$. Trung bình của nó dưới $-\varepsilon'$, và do đó $\varepsilon(f'') > \varepsilon'$. Điều này mâu thuẫn với bước 1.

*Bước 4: đếm số vòng.* Cho $K = m \lceil n \ln(2n) \rceil$. Theo bước 2, trong $K$ vòng, $\varepsilon$ giảm ít nhất theo hệ số
$$ \Bigl(1 - \frac1n\Bigr)^{n \ln(2n)} \le e^{-\ln(2n)} = \frac{1}{2n} , $$
nếu thuật toán không dừng trước đó. Hãy cắt lần chạy thành các khối gồm $K$ vòng. Cho $f$ là luồng ở đầu một khối, $C$ là chu trình đầu tiên của khối, và $f'$ là luồng ở cuối khối, với $\varepsilon' > 0$ và $\pi'$ như ở bước 3. Trung bình của $c_{\pi'}$ trên $C$ là $-\varepsilon(f) \le -2n\varepsilon'$. Vậy một cung $e$ nào đó của $C$ có $c_{\pi'}(e) \le -2n\varepsilon'$. Theo bước 3, luồng của cung này cố định kể từ cuối khối. Trước khối đó luồng ấy chưa cố định, vì vòng đầu tiên đã làm nó thay đổi. Vậy mỗi khối cố định thêm một cung mới. Sau $m$ khối, mọi cung đều cố định. Nhưng mỗi vòng đều làm thay đổi một số cung. Vậy lần chạy kết thúc sau nhiều nhất $mK$ vòng. Lúc kết thúc không còn chu trình âm, và luồng là rẻ nhất.
:::

Mỗi vòng cần trung bình nhỏ nhất của một chu trình. Theo @thm:spst-karp, với một đỉnh mới có một cung đến mỗi đỉnh khác, việc này mất $O(nm)$ bước nếu mỗi đỉnh có một cung. Vậy thuật toán cần $O(n^2 m^3 \log n)$ phép cộng, phép so sánh và phép chia, với mọi chi phí và khả năng thông qua thực. Với dữ liệu hữu tỉ, mọi luồng là bội của cùng một phân số, nên các số vẫn ngắn. Thuật toán là [[strongly-polynomial-algorithm|đa thức mạnh]] theo nghĩa của @def:gopt-strongly-polynomial. Thuật toán đầu tiên thuộc loại này là của Tardos [@tardos1985].

Hai điều suy ra ngay.

- *Luồng nguyên.* Nếu các khả năng thông qua và các lượng cung cấp là số nguyên, hãy bắt đầu với một luồng chấp nhận được nguyên. Mọi vòng gửi các lượng nguyên. Vậy có một luồng rẻ nhất là luồng nguyên, kể cả khi các chi phí không phải là số nguyên.
- *Chi phí âm không gây trở ngại.* Thuật toán không đòi hỏi một thế chấp nhận được lúc bắt đầu như @alg:fcut-successive. Nó tìm ra một thế như vậy lúc kết thúc.

::: pitfall pit:fcut-cheapest-cycle (Trung bình nhỏ nhất không phải là chi phí nhỏ nhất)
Chu trình có chi phí nhỏ nhất cũng là một cách chọn tự nhiên. Nhưng tìm nó là NP-khó: nếu mọi chi phí là $-1$, đó là một chu trình dài nhất. Trung bình nhỏ nhất thì dễ tìm, và nó là thước đo đúng cho chứng minh.
:::

::: check chk:fcut-mean-cycle
1. Trong ví dụ có bốn đỉnh, chi phí của $3 \to 4$ đổi từ $-2$ thành $-1$. Bây giờ chu trình nào đến trước, và chi phí lúc kết thúc là bao nhiêu?
2. Vì sao số cung thặng dư có $c_\pi(e) < 0$ nhiều nhất là $m$, dù $D_f$ có thể có $2m$ cung?
3. Mọi chi phí được nhân với 1000. Điều gì xảy ra với lần chạy và với $\varepsilon$?
:::

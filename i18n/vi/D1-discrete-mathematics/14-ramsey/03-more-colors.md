---
title: Nhiều màu hơn
source: content/D1-discrete-mathematics/14-ramsey/03-more-colors.md
source_hash: "7d87dd43"
translator: agent
reviewed_by: ""
---

Tô màu các cạnh của một đồ thị đầy đủ bằng ba màu thay vì hai. Liệu lại có một cỡ buộc phải có một tam giác cùng một màu? Mẹo là gộp hai màu thành một và dùng định lý cho ít màu hơn.

## Số Ramsey cho $r$ màu

::: definition def:ram-multicolor (Số Ramsey cho nhiều màu hơn)
Cho $r \ge 1$ và $k_1, \dots, k_r \ge 1$. Số Ramsey $R(k_1, \dots, k_r)$ là số $n$ nhỏ nhất sao cho mọi cách tô màu các cạnh của $K_n$ bằng các màu $1, \dots, r$ đều có, với một $i$ nào đó, một $K_{k_i}$ màu $i$. Ta viết $R_r(3)$ thay cho $R(3, \dots, 3)$ với $r$ thành phần.
:::

::: lean def:ram-multicolor
:::

Với $r = 2$, đây là @def:ramsey-number với đỏ là màu 1 và xanh là màu 2. Với $r = 1$ chỉ có một màu, mọi cạnh đều có màu đó, và $R(k_1) = k_1$.

::: theorem thm:ram-multicolor (Định lý Ramsey cho $r$ màu)
Với mọi $r \ge 1$ và $k_1, \dots, k_r \ge 1$, số $R(k_1, \dots, k_r)$ tồn tại. Với $r \ge 3$,
$$ R(k_1, \dots, k_r) \le R\bigl(k_1, \dots, k_{r-2}, R(k_{r-1}, k_r)\bigr) . $$ {#eq:ram-merge}
:::

::: proof
Ta dùng quy nạp theo $r$. Các trường hợp $r = 1$ và $r = 2$ đúng theo nhận xét ở trên và theo @thm:ramsey-finite. Cho $r \ge 3$, và đặt $m = R(k_{r-1}, k_r)$. Theo giả thiết quy nạp, $n = R(k_1, \dots, k_{r-2}, m)$ tồn tại, với $r - 1$ màu.

Lấy một cách tô màu các cạnh của $K_n$ bằng $r$ màu. Gộp các màu $r - 1$ và $r$ thành một màu mới, gọi là $r - 1$. Kết quả là một cách tô màu bằng $r - 1$ màu. Theo cách chọn $n$, nó có một $K_{k_i}$ màu $i$ với một $i \le r - 2$ nào đó, hoặc một $K_m$ theo màu gộp. Trong trường hợp đầu, ta đã xong, vì các màu $1, \dots, r - 2$ không thay đổi. Trong trường hợp thứ hai, các cạnh của $K_m$ này chỉ có các màu cũ $r - 1$ và $r$. Vì $m = R(k_{r-1}, k_r)$, nó chứa một $K_{k_{r-1}}$ màu $r - 1$ hoặc một $K_{k_r}$ màu $r$.
:::

::: lean thm:ram-multicolor
:::

Phép gộp chứng minh sự tồn tại nhưng cho các cận kém. Với tam giác, phép tách tại một đỉnh làm tốt hơn.

## Ba màu và tam giác

::: proposition prop:ram-r333 (Ba màu)
$R(3, 3, 3) \le 17$.
:::

::: proof
Tô màu các cạnh của $K_{17}$ bằng ba màu, và cố định một đỉnh $v$. Nó có 16 cạnh. Theo nguyên lý chuồng bồ câu tổng quát (@thm:pigeonhole-general), có ít nhất $\lceil 16/3 \rceil = 6$ cạnh trong số đó cùng màu, chẳng hạn màu 1, đi tới các đỉnh của một tập $A$ với $|A| \ge 6$. Nếu một cạnh bên trong $A$ có màu 1, nó tạo với $v$ một tam giác màu 1. Nếu không, các cạnh bên trong $A$ chỉ có các màu 2 và 3. Vì $|A| \ge 6 = R(3, 3)$, tập $A$ chứa một tam giác màu 2 hoặc màu 3.
:::

::: lean prop:ram-r333
:::

Cận này là chính xác: năm 1955, R. E. Greenwood và A. M. Gleason đã đưa ra một cách tô màu của $K_{16}$ bằng ba màu không có tam giác đơn sắc nào [@greenwood1955]. Vậy $R(3, 3, 3) = 17$ (@exr:ram-r333). Đó là giá trị chính xác duy nhất đã biết của một số Ramsey với nhiều hơn hai màu, ngoài các trường hợp tầm thường.

Cùng phép tách đó dùng được cho $r$ màu. Một đỉnh của $K_n$ có $n - 1$ cạnh. Nếu $n - 1 > r (R_{r-1}(3) - 1)$, nguyên lý chuồng bồ câu cho một màu có ít nhất $R_{r-1}(3)$ cạnh trong số đó, và lập luận kết thúc như trên. Điều này cho
$$ R_r(3) \le r \bigl(R_{r-1}(3) - 1\bigr) + 2 , $$ {#eq:ram-triangle-colors}
và @exr:ram-multicolor-bound biến nó thành $R_r(3) \le 3 \cdot r!$. Mục 5 dùng các số $R_r(3)$ để giải một phương trình trên các số nguyên.

::: example ex:ram-r333-bound (Từ hai màu sang ba màu)
Với $r = 2$, @eq:ram-triangle-colors cho $R(3, 3) \le 2 (R_1(3) - 1) + 2 = 2 \cdot 2 + 2 = 6$, lại là bài toán bữa tiệc. Với $r = 3$ nó cho $R_3(3) \le 3 \cdot 5 + 2 = 17$, chính là @prop:ram-r333. Với $r = 4$ nó cho $R_4(3) \le 4 \cdot 16 + 2 = 66$. Giá trị thật của $R_4(3)$ chưa được biết; nó nằm giữa 51 và 62.
:::

::: check chk:ram-colors
1. $R(3, 3, 2)$ bằng bao nhiêu? (Một $K_2$ màu 3 là một cạnh màu 3.)
2. Dùng @eq:ram-merge để chặn trên $R(3, 3, 3)$, và so sánh kết quả với @prop:ram-r333.
3. Vì sao chứng minh của @prop:ram-r333 không dùng được cho $K_{16}$?
:::

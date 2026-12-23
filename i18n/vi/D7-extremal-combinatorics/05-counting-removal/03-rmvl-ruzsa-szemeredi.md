---
title: "Định lý Ruzsa-Szemerédi"
source: content/D7-extremal-combinatorics/05-counting-removal/03-rmvl-ruzsa-szemeredi.md
source_hash: "a7f71914"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể trả lời câu hỏi mở đầu. Một hệ thỏa mãn điều kiện sáu điểm có không quá $o(n^2)$ bộ ba.

::: theorem thm:rmvl-ruzsa-szemeredi (Ruzsa và Szemerédi)
Với mỗi $\varepsilon > 0$, có một số $n_0$ sao cho $f(n; 6, 3) \le \varepsilon n^2$ với mọi $n \ge n_0$. Nói cách khác, $f(n; 6, 3) = o(n^2)$.
:::

Đây là **định lý Ruzsa-Szemerédi**, còn được gọi là định lý $(6, 3)$. Ý tưởng như sau. Đồ thị của các bộ ba có không quá $n^2$ tam giác, một số nhỏ so với $n^3$. Nhưng các tam giác này không có cạnh chung, nên với mỗi tam giác ta phải xóa một cạnh riêng.

::: proof
Cho $S$ là một tập các bộ ba trên $n$ điểm thỏa mãn điều kiện sáu điểm. Theo @lem:rmvl-linear, nó có một tập con tuyến tính $S'$ với $t \ge \lvert S \rvert - \frac{n}{4}$ bộ ba. Gọi $G$ là đồ thị của các bộ ba của $S'$. Theo @prop:rmvl-triangles, các tam giác của nó là $t$ bộ ba của $S'$, và không có hai tam giác nào có cạnh chung. Vậy $3t \le \binom{n}{2}$, và phải xóa ít nhất $t$ cạnh của $G$ để phá hủy mọi tam giác.

Gọi $\delta$ là số mà @thm:rmvl-triangle-removal cho với $\frac{\varepsilon}{2}$. Nếu $n \ge \frac{1}{\delta}$ thì $G$ có $t \le \frac{n^2}{6} \le \delta n^3$ tam giác. Vậy chỉ cần xóa không quá $\frac{\varepsilon}{2} n^2$ cạnh, và $t \le \frac{\varepsilon}{2} n^2$. Với $n \ge \frac{1}{\varepsilon}$, ta cũng có $\frac{n}{4} \le \frac{\varepsilon}{2} n^2$. Vậy $\lvert S \rvert \le \varepsilon n^2$ với $n \ge n_0 = \max\left( \frac{1}{\delta}, \frac{1}{\varepsilon} \right)$.
:::

## Cận dưới

Cận $o(n^2)$ tốt đến mức nào? Gọi $r_3(n)$ là kích thước của tập con lớn nhất của $\{1, \dots, n\}$ không có ba số hạng lập thành cấp số cộng. Chẳng hạn $r_3(9) = 5$, với tập $\{1, 2, 6, 8, 9\}$ là một ví dụ. Nếu cắt $\{1, \dots, a + b\}$ thành $a$ số đầu tiên và $b$ số cuối cùng, ta thấy rằng
$$ r_3(a + b) \le r_3(a) + r_3(b) . $$ {#eq:rmvl-subadditive}

::: proposition prop:rmvl-lower (Một cận dưới từ cấp số cộng)
Với mọi $n \ge 3$, ta có $f(n; 6, 3) \ge \dfrac{n \, r_3(n)}{64}$.
:::

::: proof
Gọi $m$ là số lẻ lớn nhất với $3m \le n$. Khi đó $n < 3(m + 2)$, nên $n \le 3m + 5 \le 8m$. Đặt $q = \frac{m+1}{2}$, và cho $A \subseteq \{1, \dots, q\}$ là một tập có $r_3(q)$ phần tử và không có ba số hạng lập thành cấp số cộng.

Tập $A$ cũng không có cấp số cộng modulo $m$. Với $x, y, z \in A$, cả $x + y$ và $2z$ đều nằm giữa 2 và $m + 1$. Hiệu của chúng có giá trị tuyệt đối nhỏ hơn $m$. Vậy đồng dư thức $x + y \equiv 2z \pmod m$ cho phương trình $x + y = 2z$, và khi đó $x = y = z$. Theo @prop:rmvl-construction, có $m \, r_3(q)$ bộ ba trên $3m \le n$ điểm thỏa mãn điều kiện sáu điểm. Vì $n \le 3m + 5 \le 8q$, bất đẳng thức @eq:rmvl-subadditive cho $r_3(n) \le 8 \, r_3(q)$. Vậy số bộ ba ít nhất là $\frac{n}{8} \cdot \frac{r_3(n)}{8}$.
:::

Hai kết quả này cùng nhau cho $\frac{n \, r_3(n)}{64} \le o(n^2)$, nên $r_3(n) = o(n)$. Đây là một định lý năm 1953 của K. F. Roth [@roth1953]. Ta đã chứng minh nó bằng các tam giác trong đồ thị. Trong @sec:rmvl-corners, ta có lại nó lần thứ hai, từ một định lý về các điểm trong mặt phẳng.

Số $r_3(n)$ lớn đến mức nào? Năm 1946, F. A. Behrend dựng các tập lớn không chứa cấp số cộng [@behrend1946]. Có một hằng số $c > 0$ với
$$ r_3(n) \ge n \, e^{-c \sqrt{\log n}} \quad \text{với mọi } n \ge 1 . $$ {#eq:rmvl-behrend}
Kết quả này được phát biểu mà không chứng minh, vì các tập của Behrend thuộc về D8. Hàm $e^{c \sqrt{\log n}}$ tăng chậm hơn mọi lũy thừa $n^{\gamma}$ với $\gamma > 0$. Vậy $f(n; 6, 3) \ge n^{2 - \gamma}$ với mỗi $\gamma > 0$ cố định và mọi $n$ đủ lớn, và cấp thật sự của $f(n; 6, 3)$ không phải là một lũy thừa của $n$.

::: example ex:rmvl-power (Không có lũy thừa nào của $\varepsilon$ đủ cho bổ đề xóa bỏ)
Các tập của Behrend còn cho thấy rằng $\delta$ trong @thm:rmvl-triangle-removal không thể là một lũy thừa của $\varepsilon$. Giả sử $\delta = \varepsilon^C$ dùng được với một số $C \ge 1$ nào đó và mọi $\varepsilon$ đủ nhỏ. Cho $m$ là một số lẻ lớn. Theo chứng minh của @prop:rmvl-lower và theo @eq:rmvl-behrend, có một đồ thị có $n = 3m$ đỉnh và $t \ge n^{2 - \gamma}$ tam giác đôi một không có cạnh chung, ngoài ra không có tam giác nào khác. Lấy $\gamma = \frac{1}{2C}$ và $\varepsilon = \frac{1}{2} n^{-\gamma}$. Với đồ thị này, ta phải xóa ít nhất $t > \varepsilon n^2$ cạnh. Nhưng nó có không quá $n^2$ tam giác, và ta có
$$ \varepsilon^C n^3 = 2^{-C} \, n^{3 - 1/2} > n^2 $$
với $n$ lớn. Vậy theo định lý, chỉ cần xóa không quá $\varepsilon n^2$ cạnh, và ta có một mâu thuẫn.
:::

Các cận trên tốt nhất đã biết cho $f(n; 6, 3)$ đến từ các cận tốt nhất trong bổ đề xóa bỏ, và chúng còn cách xa cận dưới. Bài tổng quan của D. Conlon và J. Fox trình bày những gì đã biết [@conlonfox2013].

::: pitfall pit:rmvl-six (Sáu điểm, không phải bảy)
Các con số 6 và 3 là quan trọng. Nếu ta chỉ cấm 4 điểm chứa 2 bộ ba thì hai bộ ba có không quá một điểm chung, và có các hệ gồm khoảng $\frac{n^2}{6}$ bộ ba (các hệ bộ ba Steiner). Nếu ta cấm 7 điểm chứa 4 bộ ba thì chưa ai biết số bộ ba có nhất thiết là $o(n^2)$ hay không. @exr:rmvl-seven-four cho một cận dưới.
:::

::: check chk:rmvl-ruzsa-szemeredi
1. Trong chứng minh của @thm:rmvl-ruzsa-szemeredi, vì sao phải xóa ít nhất $t$ cạnh của $G$?
2. Tính cận dưới của @prop:rmvl-lower với $n = 9$. So sánh nó với $f(9; 6, 3) = 6$.
3. Chứng minh rằng $r_3(n) \le \frac{2n + 2}{3}$ từ $r_3(3) = 2$ và @eq:rmvl-subadditive.
:::

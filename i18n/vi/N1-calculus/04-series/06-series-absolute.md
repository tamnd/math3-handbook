---
title: Hội tụ tuyệt đối và bán hội tụ
source: content/N1-calculus/04-series/06-series-absolute.md
source_hash: "b7bbfdb5"
translator: agent
reviewed_by: ""
---

Dấu của một chuỗi không nhất thiết phải xen kẽ. Lấy mẫu dấu $+ + - - + + - - \cdots$ cho các số hạng $1/n^2$:
$$ 1 + \frac14 - \frac19 - \frac1{16} + \frac1{25} + \frac1{36} - \cdots . $$
Tiêu chuẩn Leibniz không áp dụng được, và các tiêu chuẩn so sánh cần các số hạng không âm. Nhưng độ lớn của các số hạng lập thành chuỗi $\sum 1/n^2$, và chuỗi này hội tụ. Ở xa, mỗi khối của chuỗi có giá trị tuyệt đối nhiều nhất bằng khối tương ứng của $\sum 1/n^2$, vì các dấu chỉ có thể làm các số hạng triệt tiêu bớt. Vậy tiêu chuẩn Cauchy cho $\sum 1/n^2$ chuyển sang chuỗi này, và chuỗi hội tụ.

::: definition def:absolute-convergence (Hội tụ tuyệt đối)
Chuỗi $\sum a_n$ **hội tụ tuyệt đối** khi chuỗi $\sum |a_n|$ hội tụ.
:::

::: lean def:absolute-convergence
:::

::: proposition prop:absolute-implies-convergent (Hội tụ tuyệt đối kéo theo hội tụ)
Nếu $\sum a_n$ hội tụ tuyệt đối thì nó hội tụ, và $\bigl|\sum_{n=1}^\infty a_n\bigr| \le \sum_{n=1}^\infty |a_n|$.
:::

::: proof
Cho $\varepsilon > 0$. Theo @prop:ser-cauchy áp dụng cho chuỗi $\sum |a_n|$, có một $N$ sao cho $|a_{n+1}| + \dots + |a_m| < \varepsilon$ với mọi $m > n \ge N$. Theo bất đẳng thức tam giác $|x + y| \le |x| + |y|$ ở Chương 1,
$$ |a_{n+1} + \dots + a_m| \le |a_{n+1}| + \dots + |a_m| < \varepsilon $$
với cùng các $m$ và $n$ đó. Vậy $\sum a_n$ thỏa tiêu chuẩn Cauchy và hội tụ. Bất đẳng thức tam giác cũng cho $|s_n| \le \sum_{k=1}^n |a_k| \le \sum_{k=1}^\infty |a_k|$ với mỗi $n$, và @prop:limit-preserves-le chuyển bất đẳng thức này qua giới hạn.
:::

::: lean prop:absolute-implies-convergent
:::

Nhờ mệnh đề này, mỗi tiêu chuẩn của hai mục trước trở thành một tiêu chuẩn cho chuỗi có số hạng mang dấu bất kỳ: chỉ cần áp dụng nó cho $|a_n|$. Ở dạng này, tiêu chuẩn tỉ số dùng $|a_{n+1}|/|a_n|$.

::: example ex:ser-absolute (Các chuỗi hội tụ tuyệt đối)
1. Mọi chuỗi hình học với $|r| < 1$ đều hội tụ tuyệt đối, vì $\sum |r|^n$ là chuỗi hình học với công bội $|r| < 1$.
2. $\sum \frac{(-1)^n}{n^2}$ và chuỗi với các dấu $+ + - - \cdots$ ở trên hội tụ tuyệt đối.
3. $\sum \frac{(-3)^n}{n!}$ hội tụ tuyệt đối theo tiêu chuẩn tỉ số, vì $\frac{3^{n+1}/(n+1)!}{3^n/n!} = \frac{3}{n + 1} \to 0$.
4. $\sum \frac{\sin n}{n^2}$ hội tụ tuyệt đối, vì $|\sin n| \le 1$ (Chương 16 định nghĩa $\sin$).
:::

::: definition def:conditional-convergence (Bán hội tụ)
Một chuỗi hội tụ nhưng không hội tụ tuyệt đối được gọi là **bán hội tụ**.
:::

::: lean def:conditional-convergence
:::

Chuỗi điều hòa đan dấu $1 - \frac12 + \frac13 - \cdots$ là ví dụ tiêu biểu: nó hội tụ theo @thm:alternating-series-test, và chuỗi các độ lớn của nó là chuỗi điều hòa, một chuỗi phân kỳ. Điều tương tự đúng với $\sum (-1)^{n+1}/\sqrt n$. Phản ví dụ theo chiều ngược lại là $\sum (-1)^n$: độ lớn các số hạng của nó không dần tới 0, nên nó không hội tụ tuyệt đối mà cũng không bán hội tụ; nó phân kỳ.

## Đổi thứ tự các số hạng

Một tổng hữu hạn không phụ thuộc vào thứ tự các số hạng của nó. Với chuỗi, điều này không còn đúng. Viết chuỗi điều hòa đan dấu với một số hạng dương theo sau là hai số hạng âm:
$$ 1 - \frac12 - \frac14 + \frac13 - \frac16 - \frac18 + \frac15 - \frac1{10} - \frac1{12} + \cdots . $$
Mỗi số hạng của $1 - \frac12 + \frac13 - \cdots$ xuất hiện đúng một lần. Nhóm mỗi số hạng dương với số hạng âm đứng ngay sau nó:
$$ \Bigl(1 - \frac12\Bigr) - \frac14 + \Bigl(\frac13 - \frac16\Bigr) - \frac18 + \Bigl(\frac15 - \frac1{10}\Bigr) - \frac1{12} + \cdots = \frac12 - \frac14 + \frac16 - \frac18 + \frac1{10} - \frac1{12} + \cdots . $$
Đây là một nửa chuỗi điều hòa đan dấu. Chính xác hơn, tổng riêng sau $3k$ số hạng của chuỗi mới bằng $\tfrac12 s_{2k}$, trong đó $s_{2k}$ là một tổng riêng của chuỗi cũ, vì nhóm ba số hạng thứ $k$ là $\frac{1}{2k - 1} - \frac{1}{2(2k - 1)} - \frac{1}{4k} = \frac12\bigl(\frac{1}{2k - 1} - \frac{1}{2k}\bigr)$. Các tổng riêng sau $3k + 1$ và $3k + 2$ số hạng sai khác tổng này bởi những số hạng dần tới 0. Vậy chuỗi mới hội tụ về $\tfrac12 \ln 2 \approx 0.347$, một nửa tổng của chuỗi cũ.

::: definition def:rearrangement (Chuỗi sắp xếp lại)
Cho $\sigma : \{1, 2, 3, \dots\} \to \{1, 2, 3, \dots\}$ là một song ánh. Chuỗi $\sum_{n=1}^\infty a_{\sigma(n)}$ là một **chuỗi sắp xếp lại** của chuỗi $\sum_{n=1}^\infty a_n$.
:::

::: lean def:rearrangement
:::

Song ánh nói rằng mỗi số hạng $a_k$ xuất hiện đúng một lần trong chuỗi mới, tại vị trí $n = \sigma^{-1}(k)$. Với chuỗi ở trên, $\sigma$ liệt kê các chỉ số $1, 2, 4, 3, 6, 8, 5, 10, 12, \dots$.

Với các chuỗi hội tụ tuyệt đối, thứ tự không quan trọng.

::: proposition prop:ser-rearrange-absolute (Sắp xếp lại một chuỗi hội tụ tuyệt đối)
Nếu $\sum a_n$ hội tụ tuyệt đối với tổng $L$ thì mọi chuỗi sắp xếp lại $\sum a_{\sigma(n)}$ của nó đều hội tụ tuyệt đối, với cùng tổng $L$.
:::

::: proof
Cho $\varepsilon > 0$, và gọi $s_n$ và $t_m$ là các tổng riêng của chuỗi và của chuỗi sắp xếp lại. Theo @prop:ser-tail áp dụng cho $\sum |a_n|$, có một $N$ sao cho $\sum_{k > N} |a_k| < \varepsilon$. Khi đó, theo @prop:absolute-implies-convergent, cũng có $|L - s_N| = \bigl|\sum_{k > N} a_k\bigr| < \varepsilon$. Các chỉ số $1, \dots, N$ xuất hiện trong số $\sigma(1), \sigma(2), \dots$; gọi $M$ là một vị trí mà tới đó tất cả các chỉ số này đã xuất hiện. Với $m \ge M$, tổng $t_m$ chứa $a_1, \dots, a_N$ và một số số hạng $a_k$ khác với các chỉ số $k > N$ đôi một khác nhau. Vậy
$$ |t_m - s_N| \le \sum_{k > N} |a_k| < \varepsilon , \qquad |t_m - L| \le |t_m - s_N| + |s_N - L| < 2\varepsilon . $$
Vậy $t_m \to L$. Cùng lập luận đó áp dụng cho các số hạng $|a_{\sigma(n)}|$ cho thấy $\sum |a_{\sigma(n)}|$ hội tụ.
:::

::: lean prop:ser-rearrange-absolute
:::

## Định lý Riemann

Với các chuỗi bán hội tụ, điều ngược lại xảy ra, và ở dạng mạnh nhất. @fig:ser-rearrangement cho thấy một chuỗi sắp xếp lại của $1 - \frac12 + \frac13 - \cdots$ có tổng bằng 2. Quy tắc là tham lam: lấy các số hạng dương theo thứ tự của chúng cho tới khi tổng vượt 2, rồi lấy các số hạng âm cho tới khi tổng giảm xuống 2 hoặc thấp hơn, và lặp lại.

::: figure fig:ser-rearrangement {fig=n1-rearrangement width=1}
Một chuỗi sắp xếp lại của $1 - \tfrac12 + \tfrac13 - \cdots$ có tổng bằng 2, với 240 số hạng. Nó lấy các số hạng dương $1, \tfrac13, \tfrac15, \dots$ cho tới khi tổng vượt 2 (sau tám số hạng như vậy, tại $\tfrac1{15}$), rồi lấy các số hạng âm $-\tfrac12, -\tfrac14, \dots$ cho tới khi tổng giảm trở lại, và cứ thế tiếp tục. Đường cong màu xám là chuỗi theo thứ tự ban đầu của nó, dần tới $\ln 2$ (Chương 16).
:::

::: theorem thm:riemann-rearrangement (Định lý sắp xếp lại của Riemann)
Cho $\sum a_n$ là một chuỗi bán hội tụ, và $c$ là một số thực. Khi đó có một chuỗi sắp xếp lại của $\sum a_n$ hội tụ về $c$.
:::

::: lean thm:riemann-rearrangement
:::

Chứng minh này dài hơn các chứng minh khác trong chương. Khi đọc lần đầu, hình vẽ và quy tắc tham lam là những điểm chính.

::: proof
Gọi $P_1, P_2, \dots$ là các số hạng $a_n > 0$ theo thứ tự của chúng, và $-Q_1, -Q_2, \dots$ là các số hạng $a_n \le 0$ theo thứ tự của chúng, sao cho $Q_j \ge 0$. Mỗi số hạng của chuỗi nằm trong đúng một trong hai danh sách.

Cả hai danh sách đều vô hạn, và $\sum P_i = \sum Q_j = \infty$. Để thấy điều này, xét các tổng riêng $s_n$ của $\sum a_n$ và $S_n$ của $\sum |a_n|$. Gọi $p_n$ và $q_n$ lần lượt là tổng các số hạng dương và tổng độ lớn các số hạng còn lại trong số $a_1, \dots, a_n$. Khi đó $s_n = p_n - q_n$ và $S_n = p_n + q_n$, nên $p_n = (S_n + s_n)/2$ và $q_n = (S_n - s_n)/2$. Ở đây $S_n \to \infty$ vì chuỗi không hội tụ tuyệt đối, còn $s_n$ hội tụ. Vậy $p_n \to \infty$ và $q_n \to \infty$.

Ta xây dựng chuỗi sắp xếp lại từng số hạng một. Đặt $t_0 = 0$. Nếu tổng riêng $t_{m-1}$ hiện có nhiều nhất bằng $c$, số hạng kế tiếp là $P_i$ đầu tiên chưa được dùng; nếu $t_{m-1} > c$, số hạng kế tiếp là $-Q_j$ đầu tiên chưa được dùng. Mỗi số hạng được dùng nhiều nhất một lần.

Mỗi danh sách được dùng vô hạn lần. Nếu từ một vị trí nào đó trở đi ta chỉ lấy các số hạng $P$, thì các tổng sẽ luôn nhiều nhất bằng $c$ trong khi tăng thêm $P_i, P_{i+1}, \dots$, mà tổng của các số này là $\infty$; điều đó không thể xảy ra. Tương tự, các số hạng $Q$ không thể dừng lại. Vì mỗi danh sách được lấy theo thứ tự của nó và được dùng vô hạn lần, mọi số hạng của chuỗi đều xuất hiện, nên đây là một chuỗi sắp xếp lại. Ngoài ra, các tổng chuyển từ phía này sang phía kia của $c$ vô hạn lần.

Ta gọi $m$ là một chỉ số vượt nếu $t_{m-1} \le c < t_m$ hoặc $t_{m-1} > c \ge t_m$. Tại một chỉ số vượt, $|t_m - c|$ nhiều nhất bằng độ lớn $u_m$ của số hạng vừa được thêm vào. Giữa hai chỉ số vượt, các tổng tiến về phía $c$ mà không vượt qua nó, nên $|t_m - c|$ không tăng. Vậy $|t_m - c| \le u_k$, trong đó $k \le m$ là chỉ số vượt cuối cùng trước $m$.

Cuối cùng, $u_k \to 0$. Các số hạng $a_n$ dần tới 0 theo @prop:ser-terms-to-zero, nên với mỗi $\varepsilon > 0$ chỉ có hữu hạn số hạng thỏa $|a_n| \ge \varepsilon$, và tất cả chúng đều xuất hiện trong chuỗi sắp xếp lại trước một vị trí $K$ nào đó. Với $m$ đủ lớn để chỉ số vượt cuối cùng $k$ trước $m$ nằm sau $K$, ta có $|t_m - c| \le u_k < \varepsilon$. Vậy $t_m \to c$.
:::

Cùng quy tắc đó, với các đích $1, 2, 3, \dots$ thay cho một đích $c$ duy nhất, cho một chuỗi sắp xếp lại dần tới $\infty$ (@exr:ser-rearrange-infinity). Vậy một chuỗi bán hội tụ không có một tổng độc lập với thứ tự. Tổng của nó thuộc về chuỗi cùng với thứ tự của chuỗi. Một chuỗi hội tụ tuyệt đối thì giống một tổng hữu hạn.

::: remark rem:ser-why-order
Hai loại hội tụ khác nhau ở nguồn gốc của sự hội tụ. Trong một chuỗi hội tụ tuyệt đối, các số hạng đủ nhỏ để tổng độ lớn của chúng là một số hữu hạn. Trong một chuỗi bán hội tụ, riêng các số hạng dương đã có tổng $\infty$, và các số hạng âm cũng vậy; tổng hữu hạn chỉ vì thứ tự làm chúng triệt tiêu nhau. Một thứ tự mới làm chúng triệt tiêu theo một cách khác.
:::

::: pitfall pit:ser-regroup
Nhóm các số hạng và di chuyển các số hạng là hai phép toán khác nhau. Đặt thêm dấu ngoặc vào một chuỗi hội tụ không làm thay đổi tổng của nó, vì các tổng riêng mới là một số trong các tổng riêng cũ (@exr:ser-brackets). Di chuyển các số hạng tới vị trí khác có thể làm thay đổi tổng, trừ khi chuỗi hội tụ tuyệt đối. Bỏ dấu ngoặc có thể biến một chuỗi hội tụ thành một chuỗi phân kỳ: $(1 - 1) + (1 - 1) + \cdots = 0$, nhưng $1 - 1 + 1 - \cdots$ phân kỳ.
:::

::: check chk:ser-absolute
1. Trong các chuỗi sau, chuỗi nào hội tụ tuyệt đối, chuỗi nào bán hội tụ, và chuỗi nào phân kỳ: $\sum \frac{(-1)^n}{n^{3/2}}$, $\sum \frac{(-1)^n}{2n + 1}$, $\sum \frac{(-1)^n n}{n + 1}$?
2. Trong chuỗi sắp xếp lại $1 - \frac12 - \frac14 + \frac13 - \cdots$, số hạng nào đứng ở vị trí 10?
3. Một chuỗi sắp xếp lại của $\sum \frac{(-1)^n}{n^2}$ có thể có tổng bằng 5 không?
:::

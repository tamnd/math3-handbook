---
title: "Chứng minh định lý bằng tính compact"
source: content/D7-extremal-combinatorics/11-graph-limits/06-glim-applications.md
source_hash: "a0fc7ec3"
translator: agent
reviewed_by: ""
---

## Phương pháp

Một phát biểu có dạng “với mỗi $\varepsilon$ có một $\delta$” có thể được chứng minh bằng phản chứng. Nếu phát biểu sai với một $\varepsilon$ nào đó, thì có các phản ví dụ $G_1, G_2, \dots$ ứng với $\delta = 1, \frac{1}{2}, \frac{1}{3}, \dots$ Một dãy con hội tụ đến một graphon $W$, và trong $W$ các sai số nhỏ đã biến mất. Ta nghiên cứu $W$, rồi chuyển cấu trúc của giới hạn này trở lại các đồ thị. Cái giá phải trả là chứng minh không cho giá trị nào của $\delta$.

Bổ đề tiếp theo là đường quay lại. Bổ đề này nói rằng một phân hoạch của $[0, 1]$ cho một phân hoạch của tập đỉnh, trong đó số cạnh giữa các phần gần như được giữ nguyên.

::: lemma lem:glim-assign (Từ một giới hạn đến một đồ thị)
Cho $G$ là một đồ thị có $n \ge 1$ đỉnh, $W$ là một graphon, $\eta \ge 0$ và $\varphi$ là một phép sắp xếp lại thỏa mãn $\lVert W_G - W^\varphi \rVert_\square \le \eta$. Cho $J_1, \dots, J_M$ là một phân hoạch của $[0, 1]$ thành các tập Borel, và cho $B$ là một tập các cặp $(a, b)$ với $1 \le a, b \le M$, trong đó hễ tập này chứa $(a, b)$ thì nó cũng chứa $(b, a)$. Khi đó có một ánh xạ $\alpha \colon V(G) \to \{1, \dots, M\}$ sao cho số cạnh $ij$ của $G$ thỏa mãn $(\alpha(i), \alpha(j)) \in B$ không vượt quá
$$ \frac{n^2}{2} \Big( \sum_{(a, b) \in B} \int_{J_a \times J_b} W + \lvert B \rvert \, \eta \Big) . $$ {#eq:glim-assign}
:::

::: proof
Đặt $K_a = \varphi^{-1}(J_a)$. Chọn $\alpha(i)$ một cách ngẫu nhiên, độc lập giữa các đỉnh, với $\mathbb{P}(\alpha(i) = a) = n \lvert I_i \cap K_a \rvert$. Với $(a, b)$ cố định, giá trị kỳ vọng của số cặp có thứ tự $(i, j)$ thỏa mãn $ij \in E(G)$, $\alpha(i) = a$ và $\alpha(j) = b$ là
$$ \sum_{(i, j) \colon ij \in E(G)} n^2 \lvert I_i \cap K_a \rvert \lvert I_j \cap K_b \rvert = n^2 \int_{K_a \times K_b} W_G \le n^2 \Big( \int_{K_a \times K_b} W^\varphi + \eta \Big) = n^2 \Big( \int_{J_a \times J_b} W + \eta \Big) . $$
Ta cộng các giá trị này theo $B$. Mỗi cạnh cho hai cặp có thứ tự, nên giá trị kỳ vọng của số cạnh trong bổ đề không vượt quá số @eq:glim-assign. Có một cách chọn $\alpha$ cho số cạnh không lớn hơn giá trị trung bình.
:::

## Trở lại bổ đề xóa bỏ

::: theorem thm:glim-removal (Bổ đề xóa bỏ đồ thị, bằng giới hạn)
Cho $H$ là một đồ thị có $h$ đỉnh và ít nhất một cạnh. Với mỗi $\varepsilon > 0$, có một $\delta > 0$ có tính chất sau. Nếu một đồ thị trên $n \ge 1$ đỉnh có không quá $\delta n^h$ bản sao của $H$, thì ta có thể xóa không quá $\varepsilon n^2$ cạnh để phần còn lại không chứa $H$.
:::

Đây là @thm:rmvl-graph-removal. Chứng minh mới không dùng bổ đề chính quy Szemerédi.

::: proof
Kế hoạch: một giới hạn $W$ của các phản ví dụ thỏa mãn $t(H, W) = 0$. Ta chia $[0, 1]$ thành các khoảng nhỏ và xóa các cạnh trong mọi khối mà ở đó tập các điểm có $W > 0$ không chiếm gần hết diện tích.

*Giới hạn.* Giả sử định lý sai với $H$ và $\varepsilon$. Khi đó với mỗi $k \ge 1$, có một đồ thị $G_k$ có $n_k$ đỉnh và có không quá $\frac{1}{k} n_k^h$ bản sao của $H$, mà việc xóa không quá $\varepsilon n_k^2$ cạnh không thể làm cho đồ thị này không chứa $H$. Đồ thị $G_k$ có ít nhất một bản sao, nên $n_k^h \ge k$, và $n_k \to \infty$. Mỗi bản sao ứng với không quá $h!$ đơn ánh, và có không quá $\binom{h}{2} n_k^{h-1}$ ánh xạ không phải là đơn ánh. Do đó $t(H, G_k) \le \frac{h!}{k} + \binom{h}{2} \frac{1}{n_k} \to 0$. Theo @thm:glim-compactness, ta có thể giả sử rằng $\delta_\square(G_k, W) \to 0$ với một graphon $W$. Theo @thm:glim-counting, ta có $t(H, W) = 0$.

*Các khối tốt.* Đặt $Z = \{ (x, y) : W(x, y) > 0 \}$. Với $m \ge 1$, chia $[0, 1]$ thành $M = 2^m$ khoảng $J_1, \dots, J_M$ có cùng độ dài. Gọi một khối $J_a \times J_b$ là *tốt* nếu $Z$ phủ nhiều hơn tỉ lệ $1 - \frac{1}{2e(H)}$ của diện tích khối, và là *xấu* nếu không. Giả sử có một ánh xạ $\theta \colon V(H) \to \{1, \dots, M\}$ sao cho $J_{\theta(u)} \times J_{\theta(v)}$ là tốt với mọi cạnh $uv$ của $H$. Chọn các điểm độc lập $x_v$, mỗi điểm có phân phối đều trên $J_{\theta(v)}$. Với mỗi cạnh, xác suất để $(x_u, x_v) \notin Z$ nhỏ hơn $\frac{1}{2e(H)}$. Do đó với xác suất lớn hơn $\frac{1}{2}$, mọi nhân tử $W(x_u, x_v)$ đều dương, nên $t(H, W) > 0$. Đây là một mâu thuẫn. Vậy không có ánh xạ $\theta$ nào như thế.

*Các khối xấu có phần đóng góp nhỏ.* Gọi $g_m$ là hàm có giá trị trên mỗi khối bằng trung bình của $\mathbf{1}_Z$ trên khối đó. Các hàm $g_1, g_2, \dots$ tạo thành một martingale bị chặn trên hình vuông, và theo @thm:mconv-levy-upward, ta có $g_m \to \mathbf{1}_Z$ trong $L^1$, vì các khối của mọi bước sinh ra các tập Borel của $[0, 1)^2$. Tại một điểm của $Z$ trong một khối xấu, ta có $\mathbf{1}_Z - g_m \ge \frac{1}{2e(H)}$. Do đó phần của $Z$ trong các khối xấu có diện tích không vượt quá $2e(H) \lVert \mathbf{1}_Z - g_m \rVert_1$, và tích phân của $W$ trên tất cả các khối xấu không lớn hơn số đó. Ta cố định một $m$ sao cho tích phân này không vượt quá $\varepsilon$.

*Phép xóa.* Gọi $B$ là tập các cặp $(a, b)$ ứng với các khối xấu. Chọn $k$ đủ lớn để $\delta_\square(G_k, W) < \eta$ với $\eta = \frac{\varepsilon}{M^2}$. @lem:glim-assign cho một ánh xạ $\alpha \colon V(G_k) \to \{1, \dots, M\}$ mà với nó có không quá $\frac{n_k^2}{2} (\varepsilon + M^2 \eta) = \varepsilon n_k^2$ cạnh $ij$ có khối $(\alpha(i), \alpha(j))$ là xấu. Hãy xóa các cạnh này. Nếu phần còn lại chứa một bản sao của $H$, thì $\alpha$ cho một ánh xạ $\theta$ từ $V(H)$ biến mỗi cạnh thành một khối tốt. Không có ánh xạ nào như thế. Vậy phần còn lại không chứa $H$, mâu thuẫn với cách chọn $G_k$.
:::

## Tính ổn định mà không có con số

Định lý Mantel (@thm:tur-mantel) có một dạng ổn định: một đồ thị không chứa tam giác mà có gần $\frac{n^2}{4}$ cạnh thì gần giống đồ thị $T_2(n)$, là đồ thị hai phía đầy đủ có số đỉnh ở hai phía gần bằng nhau nhất có thể. Trong Chương 1, kết quả này có một $\delta$ tường minh (@thm:tstb-stability). Với các giới hạn, ta chỉ phải giải bài toán cực trị cho các graphon, trong đó bài toán có một nghiệm chính xác duy nhất.

::: proposition prop:glim-stability (Tính ổn định của bài toán tam giác)
Với mỗi $\varepsilon > 0$, có một $\delta > 0$ sao cho với mọi $n \ge 1$, mỗi đồ thị có $n$ đỉnh, không chứa tam giác và có ít nhất $\frac{n^2}{4} - \delta n^2$ cạnh đều có khoảng cách đến $T_2(n)$ không vượt quá $\varepsilon n^2$ (@def:tstb-edit-distance).
:::

::: proof
Giả sử điều này sai với một $\varepsilon$ nào đó, và cho $G_k$ là một phản ví dụ có $n_k$ đỉnh ứng với $\delta = \frac{1}{k}$. Nếu một số $n$ nào đó xuất hiện vô hạn lần trong các số $n_k$, thì $\frac{n^2}{4} - \frac{n^2}{k} > \lfloor \frac{n^2}{4} \rfloor - 1$ với $k$ lớn. Khi đó $G_k$ có $\lfloor \frac{n^2}{4} \rfloor$ cạnh và là $T_2(n)$ theo @thm:tur-mantel, mâu thuẫn. Do đó $n_k \to \infty$, và ta có thể giả sử rằng $\delta_\square(G_k, W) \to 0$.

*Giới hạn.* Ta có $t(K_3, W) = 0$ và $t(K_2, W) = \lim \frac{2 e(G_k)}{n_k^2} \ge \frac{1}{2}$. Đặt $d = d_W$. Với hầu hết mọi $(x, y)$ thỏa mãn $W(x, y) > 0$, ta có $\int W(x, z) W(y, z) \, dz = 0$. Do đó $W(x, \cdot)$ và $W(y, \cdot)$ dương trên hai tập mà giao của chúng có độ đo 0, và $d(x) + d(y) \le 1$. Ta nhân với $W(x, y)$ và lấy tích phân:
$$ 2 \int_0^1 d(x)^2 \, dx = \int W(x, y) \big( d(x) + d(y) \big) \, dx \, dy \le \int W = \int_0^1 d(x) \, dx . $$
Với $q = \int_0^1 d$, ta được $2 q^2 \le 2 \int d^2 \le q$. Do đó $q \le \frac{1}{2}$, nên $q = \frac{1}{2}$ và $\int d^2 = q^2$. Điều này có nghĩa là $d = \frac{1}{2}$ hầu khắp nơi. Với hầu hết mọi $(x, y)$ thỏa mãn $W(x, y) > 0$, mỗi tập trong hai tập nói trên có độ đo ít nhất là $d(x) = d(y) = \frac{1}{2}$. Do đó cả hai tập có độ đo $\frac{1}{2}$, và $W(x, \cdot) = 1$ trên tập thứ nhất. Ta cố định một $x$ như vậy mà cũng thỏa mãn $\int W(x, z) W(x, z') W(z, z') \, dz \, dz' = 0$, và đặt $A = \{ z : W(x, z) > 0 \}$. Khi đó $\lvert A \rvert = \frac{1}{2}$ và $W = 0$ hầu khắp nơi trên $A \times A$. Vì $d = \frac{1}{2}$, ta được $W = 1$ trên $A \times A^c$ và trên $A^c \times A$, và sau đó $W = 0$ trên $A^c \times A^c$, tất cả đều hầu khắp nơi.

*Trở lại các đồ thị.* Cho $\eta > 0$. Với $k$ lớn, ta có $\frac{1}{k} < \eta$, $\frac{1}{n_k} < \eta$ và $\delta_\square(G_k, W) < \eta$. Ta áp dụng @lem:glim-assign với $J_1 = A$, $J_2 = A^c$ và $B = \{ (1, 1), (2, 2) \}$. Bổ đề cho một phân hoạch của $n = n_k$ đỉnh thành hai tập $X$ và $Y$ với không quá $\eta n^2$ cạnh bên trong $X$ và bên trong $Y$. Có ít nhất $\frac{n^2}{4} - 2 \eta n^2$ cạnh đi từ $X$ sang $Y$. Do đó $\lvert X \rvert \lvert Y \rvert \ge \frac{n^2}{4} - 2 \eta n^2$, nghĩa là $\big\lvert \lvert X \rvert - \frac{n}{2} \big\rvert \le \sqrt{2 \eta} \, n$, và có không quá $2 \eta n^2$ cặp giữa $X$ và $Y$ không phải là cạnh. Sau không quá $3 \eta n^2$ thay đổi, $G_k$ trở thành đồ thị hai phía đầy đủ với hai phía $X$ và $Y$. Nếu ta chuyển không quá $\sqrt{2 \eta} \, n + 1$ đỉnh sang phía bên kia, với không quá $n$ thay đổi cho mỗi đỉnh, thì đồ thị này trở thành $T_2(n)$. Do đó khoảng cách không vượt quá $(4 \eta + \sqrt{2 \eta}) n^2$. Với $\eta$ nhỏ, số này nhỏ hơn $\varepsilon n^2$, mâu thuẫn.
:::

## Các đồ thị tựa ngẫu nhiên có giới hạn là hằng số

::: proposition prop:glim-quasirandom (Giới hạn là hằng số)
Cho $0 \le p \le 1$, và cho $G_1, G_2, \dots$ là các đồ thị có số đỉnh tiến ra vô cùng. Các phát biểu sau tương đương: (a) dãy là tựa ngẫu nhiên với mật độ $p$; (b) $\delta_\square(G_n, p) \to 0$; (c) $t(K_2, G_n) \to p$ và $t(C_4, G_n) \to p^4$.
:::

::: proof
Một hằng số không thay đổi qua một phép sắp xếp lại, nên $\delta_\square(G_n, p) = \lVert W_{G_n} - p \rVert_\square$. Theo @eq:glim-discrepancy, (a) và (b) tương đương. Theo @thm:glim-counting, từ (b) suy ra (c). Bây giờ giả sử (c) đúng, và giả sử $\delta_\square(G_n, p) \ge \varepsilon > 0$ với vô hạn $n$. Theo tính compact, một số đồ thị trong số này tạo thành một dãy hội tụ đến một graphon $W$ thỏa mãn $\delta_\square(W, p) \ge \varepsilon$. Ta cũng có $t(K_2, W) = p$ và $t(C_4, W) = p^4$. Theo @exr:glim-c4-equality, ta có $W = p$ hầu khắp nơi, mâu thuẫn.
:::

Đây là phần chính của @thm:szrl-quasirandom, và một câu giải thích tại sao nhiều tính chất trong định lý đó tương đương với nhau: mỗi tính chất trong số đó buộc giới hạn phải là một hằng số.

::: check chk:glim-applications
1. Trong chứng minh của @thm:glim-removal, tại sao xóa các cạnh trong những khối có $W = 0$ hầu khắp nơi là chưa đủ?
2. Graphon nào là giới hạn của các đồ thị $T_3(n)$, sai khác quan hệ tương đương? Tìm mật độ cạnh và mật độ tam giác của graphon đó.
3. Cho $G_n$ là các đồ thị có $n$ đỉnh, với $t(K_2, G_n) \to \frac{1}{2}$ và $t(C_4, G_n) \to \frac{1}{16}$. Giới hạn của $t(K_3, G_n)$ là bao nhiêu?
:::

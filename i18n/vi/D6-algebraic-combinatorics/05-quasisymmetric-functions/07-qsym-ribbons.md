---
title: "Hàm Schur dải băng"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/07-qsym-ribbons.md
source_hash: "7a27fec3"
translator: agent
reviewed_by: ""
---

Một số hình dạng lệch mỏng đến mức mỗi cách điền chúng thực chất là một dãy. Các hàm Schur của chúng nối ba họ $h_\alpha$, $s_\lambda$ và $F_\alpha$ với nhau, và chúng đếm các hoán vị theo tập điểm giảm.

## Dải băng

::: definition def:qsym-ribbon (Dải băng, hàm Schur dải băng) {lean="none: Mathlib không có bảng Young lệch"}
Cho $\alpha = (\alpha_1, \dots, \alpha_k) \vDash n$ với $n \ge 1$. *Dải băng* (ribbon) $R_\alpha$ là biểu đồ lệch có $k$ hàng với độ dài $\alpha_k, \dots, \alpha_1$ từ trên xuống. Mỗi hàng kết thúc ở cột mà hàng ngay trên nó bắt đầu. **Hàm Schur dải băng** là $r_\alpha = s_{R_\alpha}$, hàm Schur lệch của hình dạng này. Ta đặt $r_\varnothing = 1$.
:::

Vậy hai hàng kề nhau có chung đúng một cột, và dải băng không chứa hình vuông nào gồm bốn ô. @fig:qsym-ribbon vẽ dải băng của $\alpha = (2, 1, 3)$. Các hàng của nó có độ dài $3, 1, 2$ từ trên xuống, và nó là hình dạng lệch $(4, 2, 2)/(1, 1)$. Dải băng của $(n)$ là một hàng, nên $r_n = h_n$. Dải băng của $(1, \dots, 1)$ là một cột, nên $r_{1 \cdots 1} = e_n$.

Đọc các ô của $R_\alpha$ từ dưới bên trái lên trên bên phải. Trước hết đọc hàng dưới cùng từ trái sang phải, rồi đến hàng ngay trên nó, và cứ tiếp tục như vậy. $\alpha_1$ ô đầu tiên của cách đọc này là hàng dưới cùng. Từ mỗi ô, cách đọc đi sang phải một ô, hoặc đi lên một ô ở cuối một hàng. Các bước đi lên đến sau các ô thứ $\alpha_1$, thứ $\alpha_1 + \alpha_2$, và cứ thế, tức là sau các ô trong $D(\alpha)$. Hai ô của $R_\alpha$ kề nhau trong một hàng hoặc một cột chỉ khi chúng liên tiếp trong cách đọc.

::: figure fig:qsym-ribbon {fig=d6-qsym-ribbon width=0.97}
Dải băng của $(2, 1, 3)$. Bên trái: một cách điền chuẩn, với các số $3, 5, 2, 1, 4, 6$ theo thứ tự đọc. Bên phải: đường đọc từ dưới bên trái lên trên bên phải. Đường này đi lên sau các ô thứ $2$ và thứ $3$ của cách đọc, tức là tại $D(2, 1, 3) = \{2, 3\}$.
:::

Gọi $c_1, \dots, c_n$ là các ô theo thứ tự đọc, và viết $a_m$ cho số trong ô $c_m$. Một bước sang phải là một bước dọc theo một hàng, và tại đó các số không giảm. Một bước đi lên là một bước dọc theo một cột, đọc từ dưới lên, và tại đó các số giảm ngặt. Các điều kiện khác của một bảng Young suy ra từ các điều kiện này, vì các hàng và các cột của $R_\alpha$ gồm các ô liên tiếp. Vậy các bảng Young lệch có hình dạng $R_\alpha$ là các dãy số nguyên dương $a_1, \dots, a_n$ với

$$ a_m > a_{m+1} \text{ với } m \in D(\alpha) , \qquad a_m \le a_{m+1} \text{ với } m \notin D(\alpha) . $$ {#eq:qsym-ribbon-sequence}

Tương tự, các cách điền chuẩn của $R_\alpha$ là các hoán vị $w \in S_n$, đọc dọc theo dải băng, với $\operatorname{Des}(w) = D(\alpha)$. Trong hình, từ $352146$ có tập điểm giảm $\{2, 3\}$.

## Năm đẳng thức

::: proposition prop:qsym-ribbon (Các đẳng thức về dải băng) {lean="none: Mathlib không có bảng Young lệch"}
Cho $\alpha \vDash n$ với $n \ge 1$.

1. $h_\alpha = \sum_\beta r_\beta$, với tổng lấy theo các $\beta \vDash n$ sao cho $D(\beta) \subseteq D(\alpha)$.
2. $r_\alpha = \sum_\beta (-1)^{\ell(\alpha) - \ell(\beta)} h_\beta$, với tổng lấy theo cùng các $\beta$ đó.
3. Cho $\beta \vDash m$ với $m \ge 1$, và đặt $\alpha \cdot \beta = (\alpha_1, \dots, \alpha_k, \beta_1, \dots, \beta_l)$ và $\alpha \odot \beta = (\alpha_1, \dots, \alpha_{k-1}, \alpha_k + \beta_1, \beta_2, \dots, \beta_l)$, là kết quả của phép ghép nối và phép ghép nối gần $\alpha$ với $\beta$. Khi đó $r_\alpha r_\beta = r_{\alpha \cdot \beta} + r_{\alpha \odot \beta}$.
4. Với mỗi phân hoạch $\lambda \vdash n$, $\langle r_\alpha, s_\lambda \rangle$ là số các $T \in \operatorname{SYT}(\lambda)$ với $\operatorname{Des}(T) = D(\alpha)$.
5. $\langle r_\alpha, h_1^n \rangle$ là số các hoán vị $w \in S_n$ với $\operatorname{Des}(w) = D(\alpha)$.
:::

::: proof
1. Các đơn thức của $h_\alpha = h_{\alpha_1} \cdots h_{\alpha_k}$ tương ứng với các dãy $a_1, \dots, a_n$ không giảm trong mỗi khối trong số $k$ khối có độ dài $\alpha_1, \dots, \alpha_k$. Gọi $S$ là tập các điểm cuối khối $m \in D(\alpha)$ với $a_m > a_{m+1}$. Gọi $\beta$ là hợp thành với $D(\beta) = S$. Khi đó $a$ là một dãy như trong @eq:qsym-ribbon-sequence cho $\beta$. Ngược lại, mỗi dãy như vậy cho một $\beta$ với $D(\beta) \subseteq D(\alpha)$ thì không giảm trong các khối của $\alpha$, và tập $S$ của nó là $D(\beta)$. Vậy mỗi đơn thức xuất hiện ở hai vế với cùng một hệ số.
2. Đây là phép nghịch đảo của phần 1 theo các tập con của $D(\alpha)$, như trong phần 3 của @prop:qsym-bases. Lưu ý rằng $\ell(\alpha) - \ell(\beta) = \lvert D(\alpha) \rvert - \lvert D(\beta) \rvert$.
3. Một cặp dãy cho $\alpha$ và $\beta$ trong @eq:qsym-ribbon-sequence cho dãy ghép nối của chúng, có độ dài $n + m$. Nếu dãy thứ nhất kết thúc bằng một số lớn hơn số đầu tiên của dãy thứ hai, thì dãy mới thuộc về $\alpha \cdot \beta$, vì $D(\alpha \cdot \beta) = D(\alpha) \cup \{n\} \cup (n + D(\beta))$. Trong trường hợp còn lại, dãy mới thuộc về $\alpha \odot \beta$, vì $D(\alpha \odot \beta) = D(\alpha) \cup (n + D(\beta))$. Mỗi dãy cho $\alpha \cdot \beta$ hoặc $\alpha \odot \beta$ xuất hiện đúng một lần.
4. Cho $\beta \vDash n$, và gọi $\mu$ là phân hoạch có các phần của $\beta$. Khi đó $h_\beta = h_\mu$, và theo @def:hinn-hall-inner-product, $\langle h_\mu, s_\lambda \rangle$ là hệ số $K_{\lambda\mu}$ của $m_\mu$ trong @eq:schf-kostka. Theo @cor:qsym-kostka-descent, đây là số $N_B$ các $T \in \operatorname{SYT}(\lambda)$ với $\operatorname{Des}(T) \subseteq B$, trong đó $B = D(\beta)$. Theo phần 2, $\langle r_\alpha, s_\lambda \rangle = \sum_{B \subseteq D(\alpha)} (-1)^{\lvert D(\alpha) \rvert - \lvert B \rvert} N_B$. Một bảng Young với $\operatorname{Des}(T) = C \subseteq D(\alpha)$ được đếm trong $N_B$ với $C \subseteq B \subseteq D(\alpha)$. Các dấu triệt tiêu nhau, trừ khi $C = D(\alpha)$, như trong phần 3 của @prop:qsym-bases.
5. Theo @def:hinn-hall-inner-product và tính đối xứng của dạng (@cor:hinn-isometry), $\langle f, h_1^n \rangle$ là hệ số của $m_{1 \cdots 1}$ trong $f$, tức là hệ số của $x_1 x_2 \cdots x_n$. Một bảng Young lệch có hình dạng $R_\alpha$ với đơn thức này có các số $1, \dots, n$, mỗi số một lần. Vậy nó là một cách điền chuẩn, và các cách điền này tương ứng với các hoán vị có $\operatorname{Des}(w) = D(\alpha)$.
:::

Trong phần 5, tập điểm giảm là tập điểm giảm của từ $w$ đọc dọc theo dải băng. Nó không phải là tập điểm giảm của cách điền xem như một bảng Young trong @def:qsym-tableau-descent. Cách điền của @fig:qsym-ribbon có từ đọc $352146$ với tập điểm giảm $\{2, 3\}$. Xem như một bảng Young chuẩn, nó có tập điểm giảm $\{1, 2, 4\}$.

Ba trường hợp nhỏ cho thấy các đẳng thức hoạt động. Với $\alpha = (1, 1, 1)$, phần 2 cho $r_{111} = h_{111} - h_{12} - h_{21} + h_3 = h_1^3 - 2 h_2 h_1 + h_3$, tức là $e_3$. Phần 3 với $\alpha = \beta = (1)$ cho $r_1 r_1 = r_{11} + r_2$, tức là $h_1^2 = e_2 + h_2$. Với $\alpha = (2, 1, 3)$, phần 5 đếm các $w \in S_6$ với $\operatorname{Des}(w) = \{2, 3\}$. Chương trình của chúng tôi tìm thấy $26$ hoán vị như vậy, và hệ số của $x_1 \cdots x_6$ trong $r_{213}$ cũng là $26$. Các phép thử của gói kiểm tra phần 2 với mọi $\alpha$ có $\lvert \alpha \rvert \le 6$, và phần 3 với mọi cặp có $\lvert \alpha \rvert + \lvert \beta \rvert \le 6$.

Theo @cor:schf-orthonormal và phần 4, $r_\alpha$ là một tổng các hàm Schur với các hệ số $\ge 0$. Theo @thm:qsym-schur, nó cũng là một tổng các hàm $F_\alpha$ với các hệ số $\ge 0$, một hàm cho mỗi cách điền chuẩn.

::: check chk:qsym-ribbons
1. Vẽ dải băng của $(1, 3)$ và viết nó thành một hình dạng lệch $\lambda/\mu$.
2. Dùng phần 2 của @prop:qsym-ribbon để viết $r_{12}$ và $r_{21}$ theo cơ sở $h_\lambda$.
3. Dùng phần 4 để khai triển $r_{21}$ theo các hàm Schur.
:::

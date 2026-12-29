---
title: "Định lý Deligne"
source: content/F10-topos-theory/07-geometric-morphisms/08-gmor-deligne.md
source_hash: "1f05f270"
translator: agent
reviewed_by: ""
---

Mục 7.7 đã cho một topos không có điểm nào. Tôpô của nó cần các hợp vô hạn. Mục này chứng minh rằng một topos có các phủ thử được trên các họ hữu hạn thì có đủ điểm. Chứng minh dựng mỗi điểm như một đối giới hạn của các xấp xỉ, mỗi lần một phủ.

::: definition def:gmor-coherent-site (Site mạch lạc) {lean="none: chương này không có liên kết với Lean"}
Một site nhỏ $(\mathcal{C}, J)$ là một **site mạch lạc** nếu $\mathcal{C}$ có các giới hạn hữu hạn và mỗi sàng phủ chứa một họ hữu hạn các mũi tên sinh ra một sàng phủ.
:::

Họ rỗng là hữu hạn, nên một vật có thể có phủ rỗng. Một tập sắp thứ tự bộ phận hữu hạn với một tôpô bất kỳ là một site mạch lạc khi nó có các giao hữu hạn và một phần tử lớn nhất. Site Zariski của Chương 2 là mạch lạc. Các vành có trình bày hữu hạn đóng với các đối giới hạn hữu hạn, nên $\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}}$ có các giới hạn hữu hạn. Các phủ $R \to R[1/f_i]$ của nó có hữu hạn thành viên, và chúng tạo thành một cơ sở (@prop:gtop-zariski-basis). Tôpô hợp trên một đại số Boole đầy đủ, không tầm thường và không có nguyên tử, thì không mạch lạc, theo định lý tiếp theo và @prop:gmor-no-points.

Ta chỉ ra rằng $\mathsf{Sh}(\mathcal{C}, J)$ có đủ điểm với mỗi site mạch lạc. Trong phần còn lại của mục này, cố định $c_0$ và một sàng $S_0 \notin J(c_0)$. Theo @prop:gmor-enough-points (từ phần 2 suy ra phần 1), với mỗi cặp như vậy chỉ cần tìm một điểm $p$ có $(S_0)_p \neq A_p(c_0)$. Các cặp tạo thành một tập, nên các điểm này tạo thành một tập.

Một điểm là một hàm tử phẳng liên tục $A \colon \mathcal{C} \to \mathsf{Set}$ (@thm:gmor-continuous), và ở đây phẳng nghĩa là khớp trái, tức là bảo toàn các giới hạn hữu hạn (@thm:gmor-lex-extension). Ta dựng $A$ như một đối giới hạn của các hàm tử khớp trái chưa liên tục.

## Cặp tốt

Gọi một cặp $(A, x)$ là *tốt* nếu $A \colon \mathcal{C} \to \mathsf{Set}$ là khớp trái, $x \in A(c_0)$, và không có $(e, a) \in \operatorname{el}(A)$ và $w \colon e \to c_0$ nào với $A(w) a = x$ và $w^\ast S_0 \in J(e)$.

Một cặp tốt có $x \notin (S_0)_A$. Thật vậy, nếu $x = A(f) b$ với $f \colon b' \to c_0$ trong $S_0$ và $b \in A(b')$, thì $(b', b)$ và $w = f$ cho $w^\ast S_0 = \top$.

Cặp $(\mathcal{C}(c_0, -), 1_{c_0})$ là tốt. Một phần tử $(e, a)$ là một mũi tên $a \colon c_0 \to e$, và $A(w) a = 1_{c_0}$ nghĩa là $w a = 1_{c_0}$. Nếu $w^\ast S_0$ phủ $e$, thì $a^\ast w^\ast S_0 = S_0$ sẽ phủ $c_0$.

Các cặp tốt được bảo toàn qua đối giới hạn. Cho $(A_i, x_i)$ là các cặp tốt trên một phạm trù lọc, với các ánh xạ $A_i \to A_j$ gửi $x_i$ đến $x_j$, và cho $A$ là đối giới hạn, với $x$ là ảnh của các $x_i$. Khi đó $A$ là khớp trái (@thm:lim-filtered-commute). Nếu $(e, a)$ và $w$ chỉ ra rằng $(A, x)$ không tốt, thì $a$ đến từ một $a_i \in A_i(e)$ nào đó. Theo @prop:lim-filtered-set, $A_j(w) a_j = x_j$ tại một chỉ số $j$ về sau, và $(A_j, x_j)$ không tốt.

## Một bước

Một *chỗ khuyết* của một hàm tử khớp trái $A$ là một họ hữu hạn $(f_k \colon d_k \to d)_{1 \leq k \leq n}$ sinh ra một sàng phủ, cùng với một phần tử $y \in A(d)$ không nằm trong ảnh $A(f_k)(A(d_k))$ nào.

::: lemma lem:gmor-deligne-step (Khử một chỗ khuyết) {lean="none: chương này không có liên kết với Lean"}
Cho $(A, x)$ là tốt, và cho $(f_k)_{1 \leq k \leq n}$ và $y \in A(d)$ là một chỗ khuyết. Khi đó $n \geq 1$, và có một cặp tốt $(A', x')$ và một phép biến đổi tự nhiên $\alpha \colon A \to A'$ với $\alpha(x) = x'$ và $\alpha(y)$ nằm trong ảnh của một $A'(f_k)$ nào đó.
:::

::: proof
Vì $A$ là khớp trái, nó là phẳng, và $\operatorname{el}(A)$ là đối lọc (@thm:gmor-lex-extension, @thm:gmor-filtering). Chọn $(e_0, a_0) \in \operatorname{el}(A)$ với các mũi tên $g_0 \colon e_0 \to d$ và $h_0 \colon e_0 \to c_0$ sao cho $A(g_0) a_0 = y$ và $A(h_0) a_0 = x$. Cho $I$ là phạm trù các bộ $(e, a, u)$ với $u \colon (e, a) \to (e_0, a_0)$ trong $\operatorname{el}(A)$. Nó là đối lọc: hai vật có một cận dưới chung trong $\operatorname{el}(A)$, và một cận dưới nữa làm cho hai hợp thành đến $(e_0, a_0)$ bằng nhau. Theo @eq:gmor-tensor-elements áp dụng cho $\mathsf{y}(c)$ và theo @prop:lim-filtered-set,
$$ A(c) \cong \operatorname{colim}_{(e, a, u) \in I^{\mathrm{op}}} \mathcal{C}(e, c) . $$
Theo @prop:lim-filtered-set, việc hạn chế về $I$ không làm thay đổi gì. Mỗi vật của $\operatorname{el}(A)$ có một vật của $I$ nằm dưới nó, và mỗi vật nằm dưới một vật $(e, a, u)$ của $I$ thì thuộc $I$, với hợp thành của $u$. Nếu hai phần tử của các vật của $I$ trở thành bằng nhau tại một vật $Y$ của $\operatorname{el}(A)$, thì hai hợp thành $Y \to (e_0, a_0)$ trở thành bằng nhau tại một vật nào đó nằm dưới $Y$, vì $\operatorname{el}(A)$ là đối lọc. Vậy hai phần tử trở thành bằng nhau trong $I$.

Với mỗi $k$ và mỗi vật $(e, a, u)$ của $I$, cho $e \times_d d_k$ là kéo lùi của $f_k$ theo $g_0 u \colon e \to d$, với các phép chiếu $\pi_1$ và $\pi_2$. Định nghĩa
$$ A'_k(c) = \operatorname{colim}_{(e, a, u) \in I^{\mathrm{op}}} \mathcal{C}(e \times_d d_k, c) . $$
Các hàm tử biểu diễn được bảo toàn các giới hạn, nên $A'_k$ là khớp trái theo @thm:lim-filtered-commute. Phép hợp thành với $\pi_1$ cho $\alpha \colon A \to A'_k$. Cho $x'_k = \alpha(x)$, lớp của $h_0 \pi_1$. Lớp của $g_0 \pi_1 = f_k \pi_2$ là $\alpha(y)$, và nó là $A'_k(f_k)$ của lớp của $\pi_2$.

Giả sử không có $(A'_k, x'_k)$ nào là tốt. Với mỗi $k$, có $(b, z) \in \operatorname{el}(A'_k)$ và $w \colon b \to c_0$ với $A'_k(w) z = x'_k$ và $w^\ast S_0 \in J(b)$. Cho $z$ là lớp của $r \colon e \times_d d_k \to b$. Theo @prop:lim-filtered-set, tại một vật $(e, a, u)$ nào đó về sau của $I$, ta có $w r = h_0 u \pi_1$, với $r$ đã được kéo lùi. Vậy $(h_0 u \pi_1)^\ast S_0 = r^\ast w^\ast S_0$ phủ. Lấy một vật $(e^\ast, a^\ast, u^\ast)$ nằm dưới tất cả hữu hạn vật này. Điều này cũng làm được khi $n = 0$, vì $I$ khác rỗng. Cho $R = (h_0 u^\ast)^\ast S_0$, một sàng trên $e^\ast$. Khi đó, theo tính ổn định, $\pi_1^\ast R$ phủ $e^\ast \times_d d_k$ với mỗi $k$. Các $\pi_1$ với $1 \leq k \leq n$ sinh ra kéo lùi theo $g_0 u^\ast$ của sàng của các $f_k$, nên chúng sinh ra một sàng phủ của $e^\ast$. Với một mũi tên $\pi_1 s$ của sàng này, $(\pi_1 s)^\ast R = s^\ast \pi_1^\ast R$ phủ. Theo tính bắc cầu (@def:gtop-topology), $R$ phủ $e^\ast$. Nhưng $A(h_0 u^\ast) a^\ast = x$, nên $(A, x)$ không tốt.

Vậy có một $(A'_k, x'_k)$ là tốt, và ta lấy $k$ nhỏ nhất như vậy. Khi $n = 0$, lập luận trên chỉ ra rằng $(A, x)$ không tốt. Vậy một cặp tốt không có chỗ khuyết nào với họ rỗng: $A(d) = \varnothing$ khi $d$ có phủ rỗng.
:::

## Xích

::: theorem thm:gmor-deligne (Định lý Deligne về điểm) {lean="none: chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site mạch lạc. Khi đó $\mathsf{Sh}(\mathcal{C}, J)$ có đủ điểm. Chính xác hơn, có một tập các điểm tách các ánh xạ.
:::

::: proof
Như đã giải thích ở trên, chỉ cần dựng một điểm cho mỗi cặp $(c_0, S_0)$. Cho $\Phi$ là tập các họ hữu hạn sinh ra các sàng phủ. Một hàm tử khớp trái $A$ là liên tục nếu nó không có chỗ khuyết nào. Thật vậy, mỗi sàng phủ chứa một họ trong $\Phi$, và một sàng lớn hơn có hợp các ảnh lớn hơn.

*Một lượt.* Cho $(A, x)$ là tốt. Dùng tiên đề chọn, sắp thứ tự tốt tập các cặp $(\varphi, y)$ với $\varphi \in \Phi$ và $y \in A(\operatorname{cod} \varphi)$. Định nghĩa các cặp tốt $(B_\beta, x_\beta)$ dọc theo thứ tự này, bằng đệ quy siêu hạn. Bắt đầu với $B_0 = A$. Ở bước của $(\varphi, y)$, giữ nguyên $B_\beta$ nếu ảnh của $y$ không là chỗ khuyết cho $\varphi$; trong trường hợp ngược lại, áp dụng @lem:gmor-deligne-step. Ở một giai đoạn giới hạn, lấy đối giới hạn; theo nhận xét ở trên, đối giới hạn đó là tốt. Các ánh xạ tự nhiên bảo toàn các ảnh: nếu $y = A(f_k)(z)$, thì $\alpha(y) = A'(f_k)(\alpha(z))$. Vậy cặp $(A^+, x^+)$ ở cuối phép đệ quy không có chỗ khuyết nào với một phần tử đến từ $A$.

*Một dãy đếm được các lượt.* Cho $A_0 = \mathcal{C}(c_0, -)$ với $x_0 = 1_{c_0}$, và $A_{m+1} = A_m^+$. Cho $A_\omega$ là đối giới hạn, với $x_\omega$ là ảnh của $x_0$. Nó là tốt. Mỗi phần tử của $A_\omega(d)$ đến từ một $A_m(d)$ nào đó, và các chỗ khuyết của nó bị khử trong $A_{m+1}$. Vậy $A_\omega$ không có chỗ khuyết nào, và nó là khớp trái và liên tục. Nó cho một điểm $p$ với $A_p \cong A_\omega$ (@thm:gmor-continuous), và $x_\omega \notin (S_0)_p$, nên $(S_0)_p \neq A_p(c_0)$.
:::

Định lý này là **định lý Deligne về điểm**. Chứng minh dùng tiên đề chọn ba lần: để chọn $(e_0, a_0)$ ở mỗi bước, để sắp thứ tự tốt các cặp của mỗi lượt, và để chọn một điểm cho mỗi cặp $(c_0, S_0)$ như trong @cor:gmor-set-of-points.

Các phần tử mới của $A^+$ có thể mang theo các chỗ khuyết mới, nên một lượt là không đủ. Xích đếm được sửa điều này: mỗi phần tử xuất hiện ở một giai đoạn hữu hạn, và các chỗ khuyết của nó bị khử ở giai đoạn tiếp theo. @fig:gmor-deligne cho thấy việc ghi chép này.

::: figure fig:gmor-deligne {fig=f10-gmor-deligne width=0.9}
Cách dựng một điểm. Mỗi hàng là một lượt: một xích siêu hạn các cặp tốt khử các chỗ khuyết của các phần tử có mặt lúc bắt đầu lượt. Phần tử được đánh dấu $x$ được mang theo, và tại giai đoạn nào cũng không có sàng phủ kéo lùi từ $S_0$ nào chạm tới nó. Đối giới hạn $A_\omega$ của các lượt là một hàm tử khớp trái và liên tục, một điểm nhìn thấy rằng $S_0$ không phủ. Chương trình kiểm tra rằng mỗi ánh xạ được vẽ đi từ một giai đoạn trước đến một giai đoạn sau, và rằng $x$ được đánh dấu trong mỗi hàng.
:::

Chứng minh cho nhiều hơn các điểm. Mỗi điểm là một đối giới hạn của các hàm tử biểu diễn được, dựng từ dữ liệu hữu hạn. Với site Zariski, mỗi vành địa phương cho một điểm, và @exr:gmor-zariski-points chỉ ra bằng tay rằng các điểm này là đủ. Mỗi điểm đều có dạng này [@maclanemoerdijk1992]; ta không chứng minh điều đó, và không có gì ở phần sau dựa vào nó. Chương 10 đọc một điểm của một topos mạch lạc như một mô hình của một lý thuyết, và đọc định lý Deligne như định lý đầy đủ của logic.

::: check chk:gmor-deligne
Cho $\mathcal{C}$ là tập sắp thứ tự bộ phận $\{0 < a < 1\}$, với tôpô trong đó sàng rỗng phủ $0$ và chỉ các sàng cực đại phủ $a$ và $1$. Site này có mạch lạc không? Tìm các điểm của nó, và kiểm tra phần 2 của @prop:gmor-enough-points cho sàng $\{0\}$ trên $a$.
:::

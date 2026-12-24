---
title: "Bổ đề Hopf và nguyên lý cực đại mạnh"
source: content/N11-elliptic-equations/05-maximum-principles/03-emx-strong.md
source_hash: "a661a3c8"
translator: agent
reviewed_by: ""
---

## Đạo hàm tại biên

Một hàm điều hòa có một cực đại ở bên trong là hằng số nếu miền của nó liên thông. Hopf tìm ra cho điều này một chứng minh chỉ cần nguyên lý yếu và một hàm so sánh tốt. Chứng minh bắt đầu từ biên. Tại một điểm biên mà $u$ lớn nhất, đạo hàm theo hướng pháp tuyến hướng ra ngoài không âm. Bổ đề tiếp theo, một dạng tổng quát của [[hopf-boundary-lemma|bổ đề Hopf]] trong N9, nói rằng đạo hàm này dương.

::: lemma lem:emx-hopf (Bổ đề Hopf)
Cho $B = B_R(y)$ là một hình cầu, $x_0 \in \partial B$ và $\nu = (x_0 - y) / R$. Cho $L$ là eliptic đều ở dạng không divergence trong $B$ với các hệ số bị chặn. Cho $u$ thuộc lớp $C^2$ trên $B$ và liên tục trên $B \cup \{ x_0 \}$, với $Lu \le 0$ trong $B$ và $u(x) < u(x_0)$ với mọi $x \in B$. Giả sử một trong các điều sau đúng:

1. $c = 0$ trong $B$;
2. $c \ge 0$ trong $B$ và $u(x_0) \ge 0$;
3. $u(x_0) = 0$, và $c$ có dấu bất kỳ.

Khi đó
$$ \liminf_{t \to 0^+} \frac{u(x_0) - u(x_0 - t \nu)}{t} > 0 . $$ {#eq:emx-hopf}
:::

::: proof
*Chuẩn bị.* Hình cầu $B_{R/2}(x_0 - \frac R2 \nu)$ chỉ tiếp xúc với $\partial B$ tại $x_0$. Ta thay $B$ bằng hình cầu này. Khi đó $u$ liên tục trên $\bar B$ và $u < u(x_0)$ trên $\bar B \setminus \{ x_0 \}$. Cho tâm của nó là $0$, và lại gọi bán kính của nó là $R$.

*Một toán tử cho cả ba trường hợp.* Đặt $m = u(x_0)$ và $w = u - m$, nên $w < 0$ trong $B$. Đặt $L_+ = L_0 + c_+$, trong đó $L_0 = L - c$. Khi đó $L_+ w \le 0$ trong $B$. Trong các trường hợp 1 và 2 ta có $c_+ = c$ và $L_+ w = Lu - cm \le 0$. Trong trường hợp 3, $w = u \le 0$ và $L_+ u = Lu + c_- u \le 0$.

*Hàm so sánh.* Trong vành $D = \{ \frac R2 < |x| < R \}$ đặt $h(x) = e^{-k |x|^2} - e^{-k R^2}$ với một số $k > 0$ (@fig:emx-hopf). Khi đó $h > 0$ trong $D$ và $h = 0$ khi $|x| = R$. Ta có $\partial_i h = -2k x_i e^{-k|x|^2}$ và $\partial_{ij} h = (4k^2 x_i x_j - 2k \delta_{ij}) e^{-k|x|^2}$, trong đó $\delta_{ij}$ bằng $1$ khi $i = j$ và bằng $0$ trong các trường hợp khác. Vì $h \le e^{-k|x|^2}$ và $a_{ii} \le a_1$,
$$ L_+ h \le e^{-k|x|^2} \Big( -4k^2 a_0 \frac{R^2}4 + 2k \big( n a_1 + R \lVert b \rVert_\infty \big) + \sup_B c_+ \Big) . $$
Với $k$ lớn, biểu thức trong ngoặc âm. Ta cố định một $k$ như vậy. Khi đó $L_+ h < 0$ trong $D$.

*So sánh.* Trên mặt cầu trong $|x| = \frac R2$, hàm liên tục $w$ không vượt quá $-\delta$ với một $\delta > 0$ nào đó. Chọn $\varepsilon > 0$ với $\varepsilon h \le \delta$ ở đó. Khi đó $w + \varepsilon h \le 0$ trên cả hai mặt cầu, và $L_+ (w + \varepsilon h) \le 0$ trong $D$. Vậy $w \le -\varepsilon h$ trong $D$ theo @thm:emx-weak, phần 2. Với $w(x_0) = 0$ ta được
$$ \frac{u(x_0) - u(x_0 - t\nu)}{t} \ge \varepsilon \, \frac{h(x_0 - t \nu)}{t} \longrightarrow 2 \varepsilon k R \, e^{-k R^2} > 0 \qquad (t \to 0^+) . $$
:::

::: figure fig:emx-hopf {fig=n11-emx-hopf width=0.95}
(a) Một hình cầu trong $U$ tiếp xúc với biên tại $x_0$, và vành $\frac R2 < |x - y| < R$ được tô đậm. (b) Hàm $h$ dọc theo một bán kính với $R = 1$ và $k = 2, 4, 8$, chia cho giá trị của nó tại $\frac R2$. Nó bằng $0$ khi $|x| = R$ với một độ dốc khác $0$. Với $k$ lớn, nó lồi dọc theo bán kính trong toàn bộ vành, và điều này cho $L_+ h < 0$.
:::

Bổ đề cần một *hình cầu trong* tại $x_0$: một hình cầu nằm trong $U$ có $x_0$ trên biên của nó. Với một biên thuộc lớp $C^2$, hình cầu này tồn tại tại mọi điểm. Tại một góc nhỏ hơn $\pi$ thì không, và ở đó bổ đề sai (@exr:emx-corner). Hãy nhớ trường hợp thứ ba: nếu giá trị tại điểm tiếp xúc bằng $0$, thì dấu của $c$ không có vai trò gì.

## Không có cực đại ở bên trong

::: theorem thm:emx-strong (Nguyên lý cực đại mạnh)
Cho $U$ liên thông, bị chặn hoặc không. Cho $L$ là eliptic đều ở dạng không divergence trong $U$ với các hệ số bị chặn. Cho $u$ thuộc lớp $C^2$ trên $U$ với $Lu \le 0$, và cho $u$ đạt giá trị lớn nhất $M$ trong $U$, tức là $u \le M$ trong $U$ và $u(x_1) = M$ với một $x_1 \in U$ nào đó. Giả sử $c = 0$, hoặc $c \ge 0$ và $M \ge 0$, hoặc $M = 0$. Khi đó $u = M$ trong $U$.
:::

::: proof
Đặt $K = \{ x \in U : u(x) = M \}$ và $V = U \setminus K$. Tập $V$ là mở, và ta giả sử nó không rỗng. Vì $U$ liên thông và $K$ không rỗng, $V$ không đóng trong $U$. Vậy có một điểm $p \in K$ thuộc bao đóng của $V$. Chọn $r > 0$ với $B_{2r}(p) \subset U$ và một điểm $y \in V$ với $|y - p| < r$.

Cho $R$ là bán kính lớn nhất với $B_R(y) \cap K = \emptyset$. Khi đó $0 < R \le |y - p| < r$, nên $\bar B_R(y) \subset U$, và có một điểm $x_0 \in K$ trên mặt cầu $\partial B_R(y)$. Trong hình cầu đó $u < M = u(x_0)$. Theo @lem:emx-hopf, đạo hàm của $u$ tại $x_0$ theo hướng $x_0 - y$ dương. Nhưng $u$ đạt cực đại tại điểm trong $x_0$, nên $\nabla u(x_0) = 0$. Điều này vô lý, và $V$ rỗng.
:::

Với một nghiệm trên, áp dụng định lý vào $-u$. Ta phát biểu trường hợp $M = 0$.

::: corollary cor:emx-positive (Dương hoặc bằng không)
Cho $U$ liên thông, và cho $L$ như trong @thm:emx-strong với $c$ có dấu bất kỳ. Cho $u$ thuộc lớp $C^2$ trên $U$ với $u \ge 0$ và $Lu \ge 0$. Khi đó $u > 0$ trong $U$ hoặc $u = 0$ trong $U$. Trong trường hợp thứ nhất, cho $x_0 \in \partial U$ có một hình cầu trong, và cho $u$ thuộc lớp $C^1$ trên $U \cup \{ x_0 \}$ với $u(x_0) = 0$. Khi đó đạo hàm của $u$ tại $x_0$ theo hướng pháp tuyến hướng ra ngoài của hình cầu đó âm.
:::

::: proof
Nếu $u$ bằng $0$ tại một điểm của $U$, thì $-u$ đạt giá trị lớn nhất $0$ ở đó, và @thm:emx-strong cho $u = 0$. Khẳng định cuối cùng là @lem:emx-hopf cho $-u$ trong hình cầu đó, ở trường hợp 3.
:::

::: example ex:emx-ordered (Hai nghiệm khác nhau và có thứ tự không thể chạm nhau)
Cho $U$ liên thông, cho $f$ thuộc lớp $C^1$ trên $\mathbb{R}$, và cho $u \le v$ là hai nghiệm bị chặn của $-\Delta u = f(u)$ thuộc lớp $C^2$ trên $U$. Hiệu của chúng $w = v - u \ge 0$ thỏa mãn
$$ -\Delta w = f(v) - f(u) = -c \, w , \qquad c(x) = -\int_0^1 f' \big( u(x) + s w(x) \big) \, ds . $$ {#eq:emx-difference}
Hàm $c$ bị chặn, và ta không biết dấu của nó. Theo @cor:emx-positive, $w > 0$ ở mọi nơi hoặc $w = 0$ ở mọi nơi. Vậy nếu hai nghiệm khác nhau và nghiệm này không vượt quá nghiệm kia thì chúng không bao giờ chạm nhau.
:::

::: check chk:emx-strong
1. Trong chứng minh của @lem:emx-hopf, vì sao ta làm việc trong một vành chứ không phải trong toàn bộ hình cầu?
2. Hàm $u = x_1^2$ trong $U = \mathbb{R}^2$ đạt giá trị nhỏ nhất $0$ trên một đường thẳng, và $-\Delta u = -2$. Vì sao điều này không mâu thuẫn với @cor:emx-positive? Bạn có tìm được một $c$ bị chặn với $-\Delta u + cu \ge 0$ không?
3. Cho $U$ là hợp của hai hình cầu rời nhau. Hãy cho một hàm không phải là hằng số, với $\Delta u = 0$ và có cực đại trong $U$.
4. Giả sử trong một $U$ liên thông ta có $-\Delta u = u - u^3$ với $-1 \le u \le 1$. Hãy chứng tỏ rằng $u = 1$, $u = -1$, hoặc $-1 < u < 1$ trong $U$.
:::

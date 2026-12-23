---
title: Liên thông hay bụi
source: content/N10-dynamical-systems/13-julia-sets/06-jul-dichotomy.md
source_hash: "81f5bf22"
translator: agent
reviewed_by: ""
---

Tập Mandelbrot lúc đầu được vẽ như một bản đồ các tham số, nhưng nó cũng là một danh mục các hình dạng. Việc $c$ có nằm trong $M$ hay không quyết định hình dạng của $K_c$, và chỉ có hai loại.

::: theorem thm:jul-dichotomy (Tính lưỡng phân)
Nếu $c \in M$ thì $K_c$ và $J_c$ liên thông. Nếu $c \notin M$ thì $K_c = J_c$, và tập này đồng phôi với tập Cantor.
:::

Ta phát biểu định lý này của Fatou và Julia mà không chứng minh đầy đủ [@carleson1993; @milnor2006]. Ý tưởng như sau. Gọi $R$ là bán kính thoát, và viết $W_n = f^{-n}(D_R)$, sao cho $K_c = \bigcap_n W_n$ với $W_0 \supseteq W_1 \supseteq \cdots$. Nghịch ảnh qua $z \mapsto z^2 + c$ của một miền được bao bởi một đường cong đóng duy nhất lại là một miền như vậy nếu miền đó chứa giá trị tới hạn $c$, và là hai miền rời nhau nếu không. Nếu $0 \in K_c$ thì $c = f(0)$ nằm trong mọi $W_n$. Vậy mỗi $W_{n+1} = f^{-1}(W_n)$ liên thông, và giao của một dãy lồng nhau các tập compact liên thông là liên thông. Nếu $0 \notin K_c$ thì một $W_n$ nào đó không chứa $c$, và từ bước đó trở đi mỗi mảnh tách làm hai, như với $c$ của @fig:jul-escape từ bước $33$ trở đi (@pit:jul-grid). Với $c = i$, quỹ đạo của $0$ rơi vào một chu trình đẩy (@exr:jul-misiurewicz). Khi đó $K_i$ liên thông, và không có phần trong, nên $K_i = J_i$, cái cây của @fig:jul-opening [@carleson1993]. Chứng minh khẳng định thứ hai cần nhiều hơn chương này. Trong phần còn lại của mục này, ta thực hiện nửa sau khi $|c|$ đủ lớn để các mảnh co lại với một tỉ lệ cố định.

::: theorem thm:jul-cantor (Tập Julia Cantor)
Cho $|c| \ge (3 + \sqrt6)/2 = 2.724745$. Khi đó $K_c = J_c$, và có một phép đồng phôi $h \colon \Sigma_2 \to K_c$ với $h \circ \sigma = f_c \circ h$, trong đó $\Sigma_2$ là không gian dãy của @def:symb-sequence-space và $\sigma$ là phép dịch (@def:symb-shift). Nói riêng, $K_c$ đồng phôi với tập Cantor.
:::

Kết luận tương tự đúng với mọi $|c| > 2$ [@carleson1993; @milnor2006]. @exr:jul-cantor-extend hạ cận xuống $(5 + 2\sqrt5)/4 = 2.368034$ với cùng chứng minh, còn toàn bộ miền giá trị cần các ý tưởng đằng sau @thm:jul-dichotomy.

::: proof
Đặt $r = |c| - \frac12$, sao cho $r^2 - r \ge |c|$ theo cận của $|c|$, và $r > 1$. Gọi $D$ là đĩa đóng $|z| \le r$.

1. Thoát. Với $|z| > r$, vì $-|c| - r \ge -r^2$,
$$ |f(z)| - r \ge |z|^2 - |c| - r \ge |z|^2 - r^2 \ge 2r(|z| - r) . $$
Vậy khoảng cách vượt quá $r$ tăng theo hệ số $2r > 1$ ở mỗi bước, và mọi quỹ đạo rời khỏi $D$ đều thoát. Do đó $K_c \subseteq D$ và $f^{-1}(D) \subseteq D$.
2. Hai nhánh. Nếu $z \in D$ thì $u = z - c$ nằm trong đĩa $D'$ bán kính $r$ tâm $-c$, và $|u| \ge |c| - r = \frac12$. Vì $r < |c|$, đĩa $D'$ không chạm tia $\{ tc : t \ge 0 \}$. Viết $-c = |c| e^{i\theta}$, và với $u$ ngoài tia đó, đặt $g(u) = \sqrt{|u|}\, e^{i\varphi/2}$, trong đó $\varphi$ là argument của $u$ trong $(\theta - \pi, \theta + \pi)$. Khi đó $g$ liên tục với $g(u)^2 = u$, và các giá trị của nó nằm trong một nửa mặt phẳng mở $H$ có biên đi qua $0$. Từ $(g(u) - g(v))(g(u) + g(v)) = u - v$ và $g(u) + g(v) \ne 0$ ta được $g'(v) = 1/(2g(v))$.
3. Hai mảnh. Các nghịch ảnh của $z \in D$ là $G_0(z) = g(z - c)$ và $G_1(z) = -g(z - c)$. Vậy $f^{-1}(D) = V_0 \cup V_1$ với $V_i = G_i(D)$, và $V_0 \subseteq H$, $V_1 \subseteq -H$ rời nhau. Theo bước 1, cả hai đều nằm trong $D$.
4. Co. Trên $D$ ta có $|G_i'(z)| = 1/(2\sqrt{|z - c|}) \le \kappa = 1/(2\sqrt{|c| - r}) = 1/\sqrt2$. Đạo hàm của $G_i$, như một ánh xạ của mặt phẳng, là phép nhân với $G_i'(z)$, có chuẩn $|G_i'(z)|$. Vì $D$ lồi, bất đẳng thức giá trị trung bình (@thm:bder-mean-value) cho $|G_i(z) - G_i(w)| \le \kappa |z - w|$ trên $D$.
5. Mã hóa. Với một từ $w = w_0 \cdots w_{n-1}$, đặt $V_w = G_{w_0} \circ \cdots \circ G_{w_{n-1}}(D)$, tập các $z \in D$ với $f^j(z) \in V_{w_j}$ với $j < n$. Tập này compact, khác rỗng, và có đường kính không vượt quá $2r\kappa^n$. Với $s \in \Sigma_2$, các tập $V_{s_0 \cdots s_{n-1}}$ lồng nhau, nên theo @cor:cpt-nested-compact chúng giao nhau tại đúng một điểm $h(s)$, và quỹ đạo của điểm này ở lại trong $D$, nên $h(s) \in K_c$.
6. Phép liên hợp. Nếu $z \in K_c$ thì mỗi $f^j(z)$ nằm trong $K_c \subseteq f^{-1}(D) = V_0 \cup V_1$, trong đúng một trong hai tập. Hành trình $s$ của nó có $h(s) = z$, và không dãy nào khác thỏa mãn, nên $h$ là một song ánh. Nếu $s$ và $t$ trùng nhau ở $n$ số hạng đầu thì $|h(s) - h(t)| \le 2r\kappa^n$, nên $h$ liên tục. Vì $\Sigma_2$ compact, $h$ là một phép đồng phôi. Vì $f \circ G_{s_0}$ là ánh xạ đồng nhất, $f(V_{s_0 \cdots s_n}) = V_{s_1 \cdots s_n}$, và điều này cho $f(h(s)) = h(\sigma(s))$.
7. Không có phần trong. Theo @prop:symb-cantor, $\Sigma_2$ và do đó $K_c$ đồng phôi với tập Cantor. Một đĩa là liên thông, nên nó không nằm trong $K_c$. Vậy $K_c$ không có phần trong, và $J_c = K_c$.
:::

Chứng minh này là chứng minh cho ánh xạ logistic với tham số vượt quá $4$ trong @thm:symb-logistic, dưới dạng phức. Ở đó hai mảnh là các khoảng và sự co đến từ $|f'| > 1$. Ở đây chúng là hai phần của $f^{-1}(D)$, và sự co đến từ $|G_i'| = 1/(2|G_i|)$, nhỏ vì $V_0$ và $V_1$ ở xa $0$. Với $c \le -(3 + \sqrt6)/2$ thực, tập Cantor nằm trên trục thực. Đặt $\beta = \frac12 + \sqrt{\frac14 - c}$, nên $\beta^2 = \beta - c$. Cận của $|c|$ tương đương với $\beta \le r$, nên khoảng $I = [-\beta, \beta]$ nằm trong $D$. Với $x \in I$ ta được $0 < x - c \le \beta^2$, nên $G_0(x) = \sqrt{x - c}$ và $G_1(x) = -\sqrt{x - c}$ nằm trong $I$. Do đó với mỗi $s \in \Sigma_2$, các tập $V_{s_0 \cdots s_{n-1}} \cap I$ là compact, lồng nhau và khác rỗng, và điểm chung $h(s)$ của chúng nằm trong $I$. Vậy $K_c \subseteq I$. Theo @eq:jul-logistic-parameter, $c < -2$ ứng với $\mu > 4$, và $K_c$ là tập Cantor $\Lambda$ của @thm:symb-logistic trong các tọa độ khác. Điều tương tự đúng với mọi $c < -2$ thực [@milnor2006].

@fig:jul-cantor cho thấy ba tầng đầu tiên của cách dựng với $c = -1.5 + 2i$, có $|c| = 2.5$. Giá trị $c$ này nằm trong miền của @exr:jul-cantor-extend, với $r = 2.2$ và $\kappa = 0.9129$.

::: figure fig:jul-cantor {fig=n10-jul-cantor panels=1 width=0.8}
$K_c$ với $c = -1.5 + 2i$. Đường tròn bao $D_r$ với $r = 2.2$. Bên trong nó là hai mảnh $V_0$ và $V_1$ của $f^{-1}(D_r)$, $4$ mảnh của $f^{-2}(D_r)$ và $8$ mảnh của $f^{-3}(D_r)$, đậm dần theo tầng. Các chấm: $300$ điểm của $K_c$ tìm bằng phép lặp ngược.
:::

Tập thứ tư của @fig:jul-opening, với $c = -0.8 + 0.4i$, nằm ở đầu kia của miền giá trị. Ở đây $|c| = 0.8944$, thấp hơn nhiều so với các cận của chứng minh trên, nên chỉ có @thm:jul-dichotomy cho ta biết $K_c$ là một tập Cantor. Quỹ đạo của $0$ rời khỏi $D_2$ lần đầu ở bước $7$. Vậy $c = f(0)$ nằm trong $W_5$ nhưng không nằm trong $W_6$, và $W_7$ là miền đầu tiên tách thành hai mảnh. Với $c$ của @fig:jul-escape, lần tách đầu tiên chỉ đến ở bước $33$, và khi đó các mảnh nằm quá gần nhau để tách được trên một lưới.

## Những gì đã biết về M

Tính lưỡng phân biến $M$ thành tập các $c$ với $J_c$ liên thông. Mandelbrot vẽ nó năm 1980, bằng máy tính, như một tập các $\lambda$ cho ánh xạ $z \mapsto \lambda z(1 - z)$ [@mandelbrot1980]. Brooks và Matelski đã vẽ nó năm 1978, trong một nghiên cứu về các nhóm ánh xạ Möbius, công bố năm 1981 [@brooks1981]. Các bản in thời đó cho thấy những đốm nhỏ có vẻ tách khỏi thân chính. Douady và Hubbard chứng minh rằng $M$ liên thông, nên các đảo được nối với thân bằng những sợi quá mảnh để vẽ được [@douady1982; @douady1984]. Shishikura chứng minh rằng $\partial M$ có số chiều Hausdorff bằng $2$, lớn nhất mà một tập con của mặt phẳng cho phép [@shishikura1998]. Câu hỏi $M$ có liên thông địa phương hay không vẫn còn mở. Một câu trả lời khẳng định sẽ mô tả $M$ hoàn toàn bằng tổ hợp các phần của nó.

::: check chk:jul-dichotomy
1. $K_c$ có liên thông với $c = i$ không? Với $c = 3i$ thì sao?
2. Trong chứng minh, vì sao $V_0 \cap V_1$ rỗng?
3. Điểm nào của $K_c$ ứng với dãy hằng $(0, 0, \ldots)$?
:::

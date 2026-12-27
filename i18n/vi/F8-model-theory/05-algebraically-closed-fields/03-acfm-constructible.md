---
title: "Cái bóng của các tập cho bởi đa thức"
source: content/F8-model-theory/05-algebraically-closed-fields/03-acfm-constructible.md
source_hash: "0498fd47"
translator: agent
reviewed_by: ""
---

Phép khử cho biết các tập định nghĩa được của một trường đóng đại số là những tập nào. Mục này đặt tên cho các tập ấy, chứng minh rằng bóng của chúng có cùng dạng, và biến chứng minh thành một chương trình. Trong mục này $K$ là một trường đóng đại số, và “định nghĩa được” nghĩa là định nghĩa được với tham số trong $K$.

## Tập xây dựng được

Một tập $X \subseteq K^n$ là *xây dựng được* nếu $X$ là một hợp hữu hạn của các tập
$$ \{ x \in K^n : f_1(x) = \dots = f_r(x) = 0, \ g(x) \neq 0 \} $$
với $f_1, \dots, f_r, g \in K[x_1, \dots, x_n]$. Đây là @def:vdim-constructible của G7 cho đa tạp $K^n$. Ở đó các tập đóng là các tập không điểm $Z(S)$ của các tập đa thức $S$, và theo @cor:noeth-polynomials, mỗi $Z(S)$ là tập không điểm của hữu hạn đa thức. Khi đó một tập mở là một hợp hữu hạn của các tập $\{h \neq 0\}$. Vậy một tập $U \cap Z$ với $U$ mở và $Z$ đóng là một hợp hữu hạn của các tập có dạng trên, và mỗi tập có dạng ấy là $Z(f_1, \dots, f_r) \cap \{g \neq 0\}$.

::: theorem thm:acfm-projection (Các tập định nghĩa được là xây dựng được)
Cho $K$ là một trường đóng đại số.

1. Một tập $X \subseteq K^n$ được định nghĩa bởi một công thức không có lượng từ với tham số khi và chỉ khi $X$ xây dựng được.
2. Mỗi tập định nghĩa được $X \subseteq K^n$ đều xây dựng được.
3. Cho $X \subseteq K^n$ là một tập xây dựng được, và cho $F \colon K^n \to K^m$ là một ánh xạ cho bởi các đa thức. Khi đó $F(X)$ xây dựng được. Nói riêng, hình chiếu của một tập xây dựng được lên một số tọa độ là một tập xây dựng được.
:::

::: proof
1. Một công thức nguyên tử $t_1 = t_2$ với các tham số $a$ định nghĩa tập không điểm của $f = t_1 - t_2$, một đa thức có hệ số trong vành con sinh bởi $a$. Ta đưa một công thức không có lượng từ về dạng chuẩn tắc tuyển. Mỗi thành phần của tuyển là một hội của các công thức $f_i = 0$ và $g_j \neq 0$. Vì $K$ là một miền nguyên, công thức $g_1 \neq 0 \wedge \dots \wedge g_s \neq 0$ đúng khi và chỉ khi $g_1 \cdots g_s \neq 0$, và khi $s = 0$ ta lấy $g = 1$. Vậy tập đã cho xây dựng được. Ngược lại, một tập xây dựng được thì được định nghĩa bởi một công thức như thế, với tham số là các hệ số của các $f_i$ và $g$.
2. Giả sử $\varphi(x, a)$ định nghĩa $X$. Theo @thm:acfm-elimination có một công thức không có lượng từ $\theta(x, z)$ sao cho $\operatorname{ACF} \models \forall x \, \forall z \, (\varphi(x, z) \leftrightarrow \theta(x, z))$. Vậy $\theta(x, a)$ định nghĩa $X$, và ta áp dụng phần 1.
3. Tập $F(X) = \{ y : \exists x \, (x \in X \wedge y = F(x)) \}$ định nghĩa được. Ta áp dụng phần 2.
:::

Phần 3 là định lý Chevalley cho $K^n$. G7 chứng minh định lý này cho mọi đa tạp tựa xạ ảnh bằng lý thuyết số chiều (@prop:vdim-image). Ở đây định lý có được từ phép khử, và chứng minh không xét đến số chiều.

::: corollary cor:acfm-line (Các tập con định nghĩa được của đường thẳng)
Cho $K$ là một trường đóng đại số. Mỗi tập con định nghĩa được của $K$ là hữu hạn hoặc có phần bù hữu hạn. Vậy $\mathbb{R}$ không phải là một tập con định nghĩa được của $\mathbb{C}$.
:::

::: proof
Theo @thm:acfm-projection, tập đã cho là một hợp hữu hạn của các tập $\{f_1 = \dots = f_r = 0, \ g \neq 0\}$ theo một biến. Nếu có $f_i$ là một đa thức khác đa thức không, thì tập này hữu hạn theo @prop:idom-roots. Nếu mọi $f_i$ đều là đa thức không, thì tập này là $\{g \neq 0\}$: nó có phần bù hữu hạn nếu $g \neq 0$ và rỗng nếu $g = 0$. Hợp của hữu hạn tập, mỗi tập hữu hạn hoặc có phần bù hữu hạn, là một tập hữu hạn hoặc có phần bù hữu hạn. Hai tập $\mathbb{R}$ và $\mathbb{C} \setminus \mathbb{R}$ đều vô hạn.
:::

Chương 10 xuất phát từ tính chất này của đường thẳng, và xây dựng một lý thuyết số chiều trên đó.

::: example ex:acfm-shadows (Bóng của bốn tập)
1. Hypebol $\{xy = 1\}$ có bóng $\{x \neq 0\}$ trên trục thứ nhất. Bóng này mở và không đóng, vì một tập đóng trong $K$ khác $K$ thì hữu hạn. Tương tự, tập $\{(x, y, z) : xy = z, \ z \neq 0\}$ có bóng $\{(x, z) : x \neq 0, \ z \neq 0\}$ khi ta quên $y$.
2. Đường tròn $\{x^2 + y^2 = 1\}$ trong $\mathbb{C}^2$ có bóng $\mathbb{C}$, vì $y^2 = 1 - x^2$ có nghiệm với mỗi $x$. Trên $\mathbb{R}$ bóng là $[-1, 1]$, và tập này không phải là một hợp hữu hạn của các điểm và các tập $\{g \neq 0\}$.
3. Ảnh của $(x, y) \mapsto (x, xy)$ là $Y = \{u \neq 0\} \cup \{(0, 0)\}$ (G7, @ex:vdim-crush). Tập $Y$ không đóng: một đa thức bằng $0$ trên $\{u \neq 0\}$ thì bằng $0$ tại vô hạn điểm của mỗi đường thẳng $\{v = c\}$, nên bằng $0$ trên cả đường thẳng ấy. Vậy mỗi tập đóng chứa $Y$ đều chứa điểm $(0, 1)$, mà điểm này không thuộc $Y$. Phần bù của $Y$ không đóng: một đa thức bằng $0$ tại $(0, c)$ với mọi $c \neq 0$ thì bằng $0$ tại $(0, 0)$, theo @prop:idom-roots áp dụng cho biến $v$.
:::

@fig:acfm-hyperbola vẽ các phần 1 và 3 trên $\mathbb{R}$, ở đó hai tập trông giống như trên $\mathbb{C}$.

::: figure fig:acfm-hyperbola {fig=f8-acfm-hyperbola width=0.95}
Bên trái: hypebol $xy = 1$ và bóng của nó trên trục thứ nhất, trong đó điểm $0$ bị bỏ ra. Bên phải: ảnh của $(x, y) \mapsto (x, xy)$, tức là mặt phẳng bỏ đi đường thẳng $u = 0$ rồi thêm lại gốc tọa độ. Hai hình được vẽ trên $\mathbb{R}$, và bỏ qua các điểm phức.
:::

## Bước khử

Bây giờ ta khử một lượng từ tồn tại bằng một chương trình. Cho $y = (y_1, \dots, y_m)$ là các biến tham số, và viết các đa thức trong $\mathbb{Z}[y][x]$, tức là các đa thức theo $x$ có hệ số là các đa thức theo $y$. Bậc là bậc theo $x$. Phép toán duy nhất cần cẩn thận là phép chia, vì hệ số cao nhất không nhất thiết khả nghịch.

::: lemma lem:acfm-pseudo-division (Phép giả chia (pseudo-division))
Cho $R$ là một vành giao hoán, cho $p \in R[x]$ là một đa thức bậc $d$ có hệ số cao nhất $c$, và cho $g \in R[x]$ là một đa thức bậc $e$. Đặt $k = \max(e - d + 1, 0)$. Khi đó có $s, r \in R[x]$ sao cho $c^k g = s p + r$ và $r = 0$ hoặc $\deg r < d$.
:::

::: proof
Khi $g = 0$ ta lấy $s = r = 0$. Trong trường hợp còn lại ta chứng minh bằng quy nạp theo $e$. Nếu $e < d$, thì $k = 0$, và ta lấy được $s = 0$, $r = g$. Giả sử $e \geq d$, và gọi $b$ là hệ số cao nhất của $g$. Khi đó $g' = c g - b x^{e - d} p$ bằng $0$ hoặc có bậc $e' < e$. Đặt $k' = \max(e' - d + 1, 0)$, nên $k' \leq e - d$. Theo giả thiết quy nạp, $c^{k'} g' = s' p + r'$. Nhân với $c^{e - d - k'}$. Ta được $c^{e - d + 1} g = (c^{e - d - k'} s' + c^{e - d} b x^{e - d}) p + c^{e - d - k'} r'$. Nếu $g' = 0$, ta lấy $s' = r' = 0$.
:::

Ta viết $\operatorname{prem}(g, p)$ cho đa thức $r$ này, được tính theo các bước của chứng minh. Một hội các literal theo $x$ trở thành một tập hữu hạn $P$ các phương trình $p = 0$ và một điều kiện khác không $q \neq 0$, trong đó $q$ là tích của các vế trái trong các điều kiện khác không.

::: algorithm alg:acfm-projection (Khử một lượng từ)
Đầu vào: một tập hữu hạn $P \subseteq \mathbb{Z}[y][x]$ và $q \in \mathbb{Z}[y][x]$. Đầu ra: một công thức không có lượng từ $E(P, q)$ theo $y$.

1. Bỏ các đa thức bằng $0$ ra khỏi $P$.
2. Nếu $P$ rỗng, trả về tuyển của các công thức $a \neq 0$, trong đó $a$ chạy trên các hệ số của $q$. Nếu $q = 0$, tuyển này là $\bot$.
3. Nếu $P$ không rỗng, lấy $p \in P$ có bậc $d$ nhỏ nhất, với hệ số cao nhất $c \in \mathbb{Z}[y]$. Gọi $P_0$ là tập $P$ trong đó $p$ được thay bằng $p - c x^d$.
4. Nếu $P = \{p\}$, gọi $F$ là tuyển của các công thức $a \neq 0$, trong đó $a$ chạy trên các hệ số của $\operatorname{prem}(q^d, p)$.
5. Nếu $P$ có các phần tử khác, gọi $P_1$ là tập $P$ trong đó mỗi $p' \neq p$ được thay bằng $\operatorname{prem}(p', p)$, và đặt $F = E(P_1, q)$.
6. Trả về $(c = 0 \wedge E(P_0, q)) \vee (c \neq 0 \wedge F)$.
:::

::: proposition prop:acfm-projection-correct (Chương trình đúng)
Chương trình dừng. Với mỗi trường đóng đại số $K$ và mỗi $b \in K^m$, đầu ra đúng tại $b$ khi và chỉ khi có $x \in K$ sao cho $p(x, b) = 0$ với mọi $p \in P$ và $q(x, b) \neq 0$.
:::

::: proof
Gọi $\mu(P)$ là tổng của các số $1 + \deg p$ với $p \in P$. Các lời gọi trong bước 3 và bước 5 có $\mu$ nhỏ hơn. Trong bước 3, bậc của $p$ giảm hoặc $p$ trở thành $0$. Trong bước 5, mỗi $p' \neq p$ có bậc ít nhất là $d$, còn $\operatorname{prem}(p', p)$ có bậc nhỏ hơn $d$. Vậy chương trình dừng.

Ta dùng quy nạp theo $\mu$. Viết $p_b$ cho đa thức trong $K[x]$ mà ta nhận được khi thay $y$ bằng $b$. Bước 2 đúng: có $x$ với $q_b(x) \neq 0$ khi và chỉ khi $q_b$ không phải là đa thức không, vì $K$ vô hạn (@prop:idom-roots). Nếu $c(b) = 0$, thì $p_b = (p - c x^d)_b$, và thành phần thứ nhất của tuyển trong bước 6 đúng theo giả thiết quy nạp. Giả sử $c(b) \neq 0$, khi đó $p_b$ có bậc $d$.

Bước 4. Nếu $d = 0$, thì $p_b = c(b)$ không có nghiệm, và $\operatorname{prem}(1, p) = 0$, vì $c \cdot 1 = 1 \cdot p + 0$. Vậy $F$ là $\bot$, đúng như cần có. Giả sử $d \geq 1$. Vì $K$ đóng đại số, ta có $p_b = c(b) \prod_i (x - \alpha_i)^{m_i}$ với các $\alpha_i$ khác nhau và $m_i \leq d$. Mỗi nghiệm của $p_b$ đều là nghiệm của $q_b$ khi và chỉ khi $p_b$ chia hết $q_b^d$. Thật vậy, nếu mỗi $\alpha_i$ là một nghiệm của $q_b \neq 0$, thì $q_b = h \prod_i (x - \alpha_i)$ theo @thm:pring-roots, và $q_b^d$ là một bội của $p_b$. Nếu $q_b = 0$, cả hai vế đều đúng. Ngược lại, khi $p_b$ chia hết $q_b^d$, mỗi nghiệm của $p_b$ là một nghiệm của $q_b^d$, nên là một nghiệm của $q_b$. Tính giá trị của $c^k q^d = s p + r$ tại $b$ và chia cho $c(b)^k$. Theo tính duy nhất trong @thm:pring-division, $r_b / c(b)^k$ là số dư của $q_b^d$ khi chia cho $p_b$. Vậy có nghiệm $x$ của $p_b$ với $q_b(x) \neq 0$ khi và chỉ khi $r_b \neq 0$, và đó chính là $F$ tại $b$.

Bước 5. Từ $c^k p' = s p + r'$ tại $b$ ta có: nếu $p_b(x) = 0$, thì $p'_b(x) = 0$ khi và chỉ khi $r'_b(x) = 0$, vì $c(b) \neq 0$. Vậy tại $b$, hai tập $P$ và $P_1$ có cùng các không điểm chung, và $F$ đúng theo giả thiết quy nạp.
:::

Đầu ra là cùng một công thức cho mọi trường đóng đại số, ở mọi đặc số. Với một công thức có nhiều lượng từ, ta đưa công thức về dạng chuẩn tiền tố, viết $\forall$ thành $\neg \exists \neg$, và bỏ các lượng từ từ trong ra ngoài. Mỗi $\exists x$ được chuyển qua các phép tuyển của một dạng chuẩn tắc tuyển. Đây là một chứng minh thứ hai của @thm:acfm-elimination. Với một câu thì không có $y$, và đầu ra là một tổ hợp Boole của các câu $\chi_n$. Vậy $\operatorname{ACF}_p$ quyết định được với mỗi $p$: ta tính đầu ra và tính chân trị của đầu ra ấy trong $\mathbb{F}_p$ hoặc trong $\mathbb{Q}$.

Cây các lời gọi có độ sâu nhiều nhất là $\mu(P)$, và mỗi lời gọi thực hiện nhiều nhất hai lời gọi. Vậy có nhiều nhất $2^{\mu(P)}$ lá. Các giả dư (pseudo-remainder) có thể có bậc cao theo $y$ và các hệ số nguyên lớn, và ta không khẳng định gì về cỡ của chúng.

::: example ex:acfm-projection-run (Hai lần chạy)
1. Với $\exists x \, (y x - 1 = 0)$, ta có $P = \{yx - 1\}$, $q = 1$, $d = 1$ và $c = y$. Bước 4 cho $\operatorname{prem}(1, yx - 1) = 1$, nên $F$ là $1 \neq 0$. Lời gọi $E(\{-1\}, 1)$ có $d = 0$ và cho $(-1 = 0 \wedge 1 \neq 0) \vee (-1 \neq 0 \wedge \bot)$, một công thức sai. Đầu ra tương đương với $y \neq 0$.
2. Với $\exists x \, (a x^2 + b x + c = 0)$, lần chạy chia trường hợp theo $a$, rồi theo $b$, rồi theo $c$, như @fig:acfm-cases cho thấy. Đầu ra tương đương với $a \neq 0 \vee b \neq 0 \vee c = 0$.
:::

::: figure fig:acfm-cases {fig=f8-acfm-cases width=0.95}
Cây các lời gọi cho $\exists x \, (a x^2 + b x + c = 0)$. Mỗi nút kiểm tra một hệ số cao nhất, và mỗi lá là một công thức từ bước 2 hoặc bước 4. Hình vẽ bỏ qua các công thức $1 \neq 0$ và $\bot$ của các lá, và chỉ ghi đúng hoặc sai.
:::

Gói `acf` thực hiện các bước này với số nguyên chính xác. Hàm `Exists` của gói đi theo sáu bước trên.

::: check chk:acfm-constructible
1. Hãy chạy chương trình với $\exists x \, (x^2 - y = 0 \wedge x \neq 0)$. Bạn nhận được đầu ra nào?
2. Vì sao bước 4 dùng $q^d$ mà không dùng $q$? Nêu một ví dụ trong đó $p$ không chia hết $q$, nhưng mỗi nghiệm của $p$ đều là nghiệm của $q$.
3. Tập $\{(x, y) \in \mathbb{C}^2 : \exists z \, (x z^2 + y z + 1 = 0)\}$ mở, đóng, hay không mở cũng không đóng?
:::

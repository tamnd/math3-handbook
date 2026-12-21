---
title: Không gian Ba Lan
source: content/G1-topology/11-complete-baire/03-cplt-polish.md
source_hash: "d4e900f5"
translator: agent
reviewed_by: ""
---

Giải tích và xác suất làm việc trong các không gian như $\mathbb{R}^n$, tập Cantor và các không gian hàm liên tục. Chúng đầy đủ và có một tập đếm được trù mật. Tôpô của một không gian như vậy là đối tượng của lý thuyết tập mô tả.

::: definition def:cplt-polish (Không gian Ba Lan)
Một **không gian Ba Lan** là một không gian [[separable-space|khả li]] khả mêtric đầy đủ.
:::

::: lean def:cplt-polish
:::

Các không gian $\mathbb{R}^n$, $[0, 1]$, tập Cantor và khối lập phương Hilbert là không gian Ba Lan, và $\mathbb{P}$ cũng vậy, vì một không gian con của một không gian mêtric khả li là khả li. Một không gian con đóng hoặc mở của một không gian Ba Lan là không gian Ba Lan, và mỗi không gian con $G_\delta$ cũng vậy, theo @thm:cplt-alexandrov. Một tích đếm được các không gian Ba Lan là không gian Ba Lan (@exr:cplt-product-polish). Một không gian Ba Lan thỏa tiên đề đếm được thứ hai, theo @prop:metz-necessary. Không gian $\mathbb{Q}$ khả li và không phải là không gian Ba Lan.

## Không gian các dãy số tự nhiên

::: definition def:cplt-baire-sequence-space (Không gian Baire của các dãy)
**Không gian Baire của các dãy** là tích $\mathcal{N} = \mathbb{N}^{\mathbb{N}}$ của đếm được bản sao của không gian rời rạc $\mathbb{N} = \{ 0, 1, 2, \dots \}$. Các điểm của nó là các dãy số tự nhiên $x = (x_0, x_1, x_2, \dots)$.
:::

::: lean def:cplt-baire-sequence-space
:::

Lý thuyết tập mô tả gọi $\mathcal{N}$ là không gian Baire. Ta thêm “của các dãy” để phân biệt nó với các không gian Baire của @def:baire-space. Với một dãy hữu hạn $s = (s_0, \dots, s_{k - 1})$, *tập trụ* $N_s$ là tập các $x \in \mathcal{N}$ bắt đầu bằng $s$. Các tập trụ là các tập mở cơ sở của tôpô tích, và chúng cũng đóng: phần bù của $N_s$ là hợp của các tập trụ $N_t$ với $t$ có độ dài $k$ và $t \ne s$. Các dãy hữu hạn tạo thành một cây, và một điểm của $\mathcal{N}$ là một nhánh vô hạn của cây (@fig:cplt-opening).

Với $x \ne y$, cho $n$ là chỉ số nhỏ nhất với $x_n \ne y_n$ và đặt $d(x, y) = 2^{-n}$; đặt $d(x, x) = 0$. Quả cầu bán kính $2^{-k}$ quanh $x$ là tập trụ $N_{(x_0, \dots, x_k)}$. Vậy $d$ là một mêtric tương thích. Nó đầy đủ. Nếu $(x^{(m)})$ là một dãy Cauchy thì với mỗi $n$ các tọa độ $x^{(m)}_n$ là hằng khi $m$ lớn, và dãy hội tụ tới điểm gồm các giá trị hằng này. Các dãy bằng $0$ từ một chỉ số nào đó trở đi tạo thành một tập đếm được trù mật. Vậy $\mathcal{N}$ là không gian Ba Lan.

Các số vô tỉ trông khác hẳn, nhưng chúng tạo thành một bản sao của $\mathcal{N}$. Ta xét các số vô tỉ trong $(0, 1)$, và @exr:cplt-irrationals-nn mở rộng kết quả cho $\mathbb{P}$. Mỗi số vô tỉ $x \in (0, 1)$ có một khai triển duy nhất thành liên phân số
$$ x = \cfrac{1}{a_1 + \cfrac{1}{a_2 + \cfrac{1}{a_3 + \dotsb}}} $$
với các số nguyên $a_i \ge 1$, và mỗi dãy $(a_i)$ như vậy cho một số vô tỉ $x$. Các $a_i$ là các thương riêng của $x$. Thuật toán lấy $a_1 = \lfloor 1/x \rfloor$ và tiếp tục với $1/x - a_1$.

::: theorem thm:cplt-nn-irrationals (Các số vô tỉ và $\mathcal{N}$)
Ánh xạ $\Phi \colon \mathcal{N} \to \mathbb{P} \cap (0, 1)$ gửi $x$ tới số vô tỉ có các thương riêng $x_0 + 1, x_1 + 1, x_2 + 1, \dots$ là một phép đồng phôi.
:::

::: proof
Ánh xạ là một song ánh nhờ tính duy nhất của khai triển. Các số có các thương riêng đầu tiên $a_1, \dots, a_k$ tạo thành tập các số vô tỉ của một khoảng mở $I(a_1, \dots, a_k)$. Với $k = 1$ khoảng này là $(1/(a_1 + 1), 1/a_1)$, và ở mỗi bước khoảng của thương tiếp theo là một khoảng con, theo cùng cách (@fig:cplt-continued-fraction). Vậy $\Phi$ biến mỗi tập trụ lên tập các số vô tỉ của một khoảng mở, và $\Phi^{-1}$ liên tục. Các khoảng ở bước thứ $k$ có độ dài không quá $2^{-(k - 1)}$, vì mẫu số của các đầu mút tăng ít nhất nhanh như các số Fibonacci. Vậy với $x$ và $\varepsilon > 0$ có một $k$ sao cho $\Phi(N_{(x_0, \dots, x_k)})$ nằm trong khoảng bán kính $\varepsilon$ quanh $\Phi(x)$, và $\Phi$ liên tục.
:::

::: figure fig:cplt-continued-fraction {fig=g1-cplt-continued-fraction width=1.0}
Các khoảng chứa các số vô tỉ trong $(0, 1)$ có thương riêng đầu tiên cho trước $a_1 = 1, 2, 3, \dots$; chúng tụ lại tại $0$. Bên dưới, thương riêng thứ hai $a_2$ lại chia khoảng ứng với $a_1 = 2$. Các khoảng này là ảnh của các tập trụ của $\mathcal{N}$.
:::

Vậy các số vô tỉ đồng phôi với $\mathcal{N}$. Không gian $\mathcal{N}$ không chỉ là một ví dụ. Nó ánh xạ lên mọi không gian Ba Lan.

::: theorem thm:cplt-polish-image (Không gian Ba Lan là ảnh của $\mathcal{N}$)
Mỗi không gian Ba Lan khác rỗng $X$ là ảnh của một ánh xạ liên tục $f \colon \mathcal{N} \to X$.
:::

::: proof
Cho $d$ là một mêtric tương thích đầy đủ trên $X$. Mỗi tập đóng khác rỗng $F$ của $X$, với mỗi $\varepsilon > 0$, là hợp của đếm được tập đóng khác rỗng có đường kính không quá $\varepsilon$. Hãy lấy một tập con đếm được trù mật $\{ p_0, p_1, \dots \}$ của $F$, tập này tồn tại vì $X$ thỏa tiên đề đếm được thứ hai, và các tập $F \cap \overline{B}(p_i, \varepsilon/2)$.

Nhờ nhận xét này, với mỗi dãy hữu hạn $s$ ta chọn một tập đóng khác rỗng $F_s$. Cho $F_{()} = X$. Khi đã có $F_s$ với $s$ có độ dài $k$, cho $F_s = \bigcup_n F_{s n}$ với mỗi $F_{s n}$ khác rỗng, đóng và có đường kính không quá $2^{-k}$; lặp lại các tập nếu hợp chỉ có hữu hạn số hạng. Với $x \in \mathcal{N}$ các tập $F_{(x_0, \dots, x_k)}$ lồng nhau, đóng và khác rỗng, và đường kính của chúng dần tới $0$. Theo @thm:cmpl-cantor-intersection chúng có đúng một điểm chung $f(x)$ (@fig:cplt-polish-image).

Nếu $x$ và $y$ trùng nhau tới chỉ số $k$ thì $f(x)$ và $f(y)$ nằm trong $F_{(x_0, \dots, x_k)}$, nên $d(f(x), f(y)) \le 2^{-k}$. Vậy $f$ liên tục. Cho $p \in X$. Chọn $n_0$ với $p \in F_{(n_0)}$, rồi $n_1$ với $p \in F_{(n_0, n_1)}$, và cứ thế. Khi đó $p = f(n_0, n_1, \dots)$, nên $f$ ánh xạ lên $X$.
:::

::: lean thm:cplt-polish-image
:::

::: figure fig:cplt-polish-image {fig=g1-cplt-polish-image width=0.95}
Ánh xạ của @thm:cplt-polish-image. Bên trái là các tập trụ $N_{(0)}, N_{(1)}, N_{(2)}$ của $\mathcal{N}$ và các tập trụ $N_{(1, 0)}, N_{(1, 1)}, N_{(1, 2)}$ bên trong $N_{(1)}$. Bên phải là một không gian Ba Lan được phủ bởi các tập đóng $F_{(0)}, F_{(1)}, F_{(2)}$, chồng lên nhau, và bởi các tập đóng nhỏ hơn bên trong $F_{(1)}$. Mỗi tập trụ được ánh xạ vào tập đóng có cùng chỉ số.
:::

::: check chk:cplt-polish
1. Trong $\mathcal{N}$, $d(x, y)$ bằng bao nhiêu với $x = (1, 2, 3, 0, 0, \dots)$ và $y = (1, 2, 4, 0, 0, \dots)$?
2. Tập trụ $N_{(2, 5)}$ có compact không? (Hãy xét các điểm $(2, 5, m, 0, 0, \dots)$.)
3. Hai thương riêng đầu tiên của $x = 3/(7 + \sqrt{2})$ là gì? Gợi ý: hãy tính $1/x$.
:::

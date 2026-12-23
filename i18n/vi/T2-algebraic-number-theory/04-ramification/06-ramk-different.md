---
title: "Iđêan sai phân"
source: content/T2-algebraic-number-theory/04-ramification/06-ramk-different.md
source_hash: "560899d8"
translator: agent
reviewed_by: ""
---

Biệt thức là một số. Nó nói rằng một nguyên tố trên $p$ có $e > 1$, nhưng không nói đó là nguyên tố nào, và nó không nói gì về một mở rộng $L$ của $K$. Trong mục này ta tìm một iđêan của $\mathcal{O}_L$ mà các nhân tử nguyên tố của nó chính là các nguyên tố phân nhánh $\mathfrak{P}$. Với $K = \mathbb{Q}$, chuẩn của nó là $\lvert d_L \rvert$. Ý tưởng là hỏi xem một tập có thể lớn hơn $\mathcal{O}_L$ bao nhiêu khi mọi vết vẫn phải là số nguyên.

## Đối ngẫu của vành các số nguyên

Cho $K \subseteq L$ là các trường số. Tập
$$ \mathcal{O}_L^{\vee} = \{x \in L : \operatorname{Tr}_{L/K}(xy) \in \mathcal{O}_K \text{ với mọi } y \in \mathcal{O}_L\} $$ {#eq:ramk-dual}
là *đối ngẫu* của $\mathcal{O}_L$ đối với vết. Nó chứa $\mathcal{O}_L$, vì vết của số nguyên là số nguyên (@prop:nrmd-embeddings).

::: lemma lem:ramk-dual (Đối ngẫu là một iđêan phân)
Tập $\mathcal{O}_L^{\vee}$ là một iđêan phân của $\mathcal{O}_L$ chứa $\mathcal{O}_L$.
:::

::: proof
Định nghĩa cho thấy tập này đóng với phép cộng và với phép nhân với các phần tử của $\mathcal{O}_L$. Ta cần một mẫu số chung. Cho $w_1, \dots, w_r$ là một cơ sở của $L$ trên $K$ với mọi $w_i$ thuộc $\mathcal{O}_L$, và cho $D = \det(\operatorname{Tr}_{L/K}(w_iw_j))$. Khi đó $D \in \mathcal{O}_K$, và $D \neq 0$ theo A7, @lem:intx-trace-form. Cho $x = \sum_j x_jw_j$ thuộc đối ngẫu, với $x_j \in K$. Các số $\operatorname{Tr}_{L/K}(xw_i) = \sum_j x_j\operatorname{Tr}_{L/K}(w_jw_i)$ thuộc $\mathcal{O}_K$. Theo quy tắc Cramer, $Dx_j \in \mathcal{O}_K$ với mọi $j$. Vậy $Dx \in \mathcal{O}_L$, và $D\mathcal{O}_L^{\vee} \subseteq \mathcal{O}_L$.
:::

::: lean lem:ramk-dual
:::

::: definition def:ramk-different (Iđêan sai phân)
*Iđêan sai phân* của $L$ trên $K$ là iđêan $\mathfrak{D}_{L/K} = (\mathcal{O}_L^{\vee})^{-1}$ của $\mathcal{O}_L$. Với $K = \mathbb{Q}$ nó là **iđêan sai phân của một trường số** $L$, và ta viết $\mathfrak{D}_L$.
:::

::: lean def:ramk-different
:::

Nó nằm trong $\mathcal{O}_L$, vì đối ngẫu chứa $\mathcal{O}_L$. Tên gọi đến từ hiệu của các nghiệm. Nếu $\mathcal{O}_K = \mathbb{Z}[a]$ thì iđêan sai phân được sinh bởi $f'(a) = \prod_{j > 1}(a - a_j)$, tích các hiệu của $a = a_1$ và các liên hợp của nó.

::: proposition prop:ramk-different-derivative (Iđêan sai phân và đạo hàm)
Cho $\mathcal{O}_K = \mathbb{Z}[a]$, và cho $f(x)$ là đa thức tối tiểu của $a$. Khi đó $\mathfrak{D}_K = f'(a)\mathcal{O}_K$.
:::

::: proof
Cho $a_1, \dots, a_n$ là các liên hợp của $a$. Phân tích của $1/f(x)$ thành phân thức đơn giản là $\sum_i \frac{1}{f'(a_i)(x - a_i)}$. Hãy khai triển hai vế theo các lũy thừa của $1/x$, và so sánh các hệ số của $x^{-k-1}$. Vì $1/f(x) = x^{-n} + \dots$ có hệ số nguyên, ta được
$$ \operatorname{Tr}\Bigl(\frac{a^k}{f'(a)}\Bigr) = \sum_{i=1}^{n} \frac{a_i^k}{f'(a_i)} = \begin{cases} 0 & \text{với } 0 \leq k \leq n - 2, \\ 1 & \text{với } k = n - 1, \end{cases} $$ {#eq:ramk-euler}
và các số nguyên với $k \geq n$. Cho $v_j = a^j/f'(a)$ với $0 \leq j < n$. Các $v_j$ sinh ra nhóm $f'(a)^{-1}\mathcal{O}_K$, và chúng thuộc đối ngẫu. Ma trận với các phần tử $\operatorname{Tr}(a^iv_j)$ chỉ có $0$ ở phía trên đường chéo phụ và chỉ có $1$ trên đường chéo này, nên định thức của nó là $\pm 1$. Cho $x = \sum_j x_jv_j$ thuộc đối ngẫu, với $x_j \in \mathbb{Q}$. Cả $n$ số $\operatorname{Tr}(a^ix)$ là số nguyên, và nghịch đảo của ma trận có các phần tử nguyên. Vậy các $x_j$ là số nguyên. Do đó đối ngẫu là $f'(a)^{-1}\mathcal{O}_K$.
:::

::: lean prop:ramk-different-derivative
:::

## Chuẩn của iđêan sai phân

::: theorem thm:ramk-different-norm (Chuẩn của iđêan sai phân)
Với mọi trường số $K$, $\operatorname{N}\mathfrak{D}_K = \lvert d_K \rvert$.
:::

::: proof
Cho $\omega_1, \dots, \omega_n$ là một cơ sở nguyên. Dạng vết không suy biến, nên có một cơ sở đối ngẫu $\omega_1^\vee, \dots, \omega_n^\vee$ của $K$ với $\operatorname{Tr}(\omega_i\omega_j^\vee) = 1$ khi $i = j$ và $0$ khi $i \neq j$. Với $x = \sum_j x_j\omega_j^\vee$ ta có $\operatorname{Tr}(x\omega_j) = x_j$. Vậy $x \in \mathcal{O}_K^\vee$ khi và chỉ khi mọi $x_j$ là số nguyên, và các $\omega_j^\vee$ là một cơ sở của nhóm $\mathcal{O}_K^\vee$. Nói riêng
$$ \omega_i = \sum_{j=1}^{n} \operatorname{Tr}(\omega_i\omega_j)\,\omega_j^\vee . $$
Vậy ma trận các vết biểu diễn một cơ sở của $\mathcal{O}_K$ theo một cơ sở của $\mathcal{O}_K^\vee$, và chỉ số $[\mathcal{O}_K^\vee : \mathcal{O}_K]$ là giá trị tuyệt đối của định thức $d_K$ của nó.

Chỉ số này cũng là một chuẩn. Chọn một số nguyên dương $m$ với $m\mathcal{O}_K^\vee \subseteq \mathcal{O}_K$. Phép nhân với $m$ cho thấy $[\mathcal{O}_K^\vee : \mathcal{O}_K]$ là chỉ số của $m\mathcal{O}_K$ trong $m\mathcal{O}_K^\vee$. Chỉ số đó là $\operatorname{N}(m\mathcal{O}_K)/\operatorname{N}(m\mathcal{O}_K^\vee)$. Vì $m\mathcal{O}_K = m\mathcal{O}_K^\vee \cdot \mathfrak{D}_K$ và chuẩn có tính nhân, thương là $\operatorname{N}\mathfrak{D}_K$.
:::

::: lean thm:ramk-different-norm
:::

::: example ex:ramk-different (Iđêan sai phân của hai trường)
Trong $\mathbb{Q}(\sqrt{-5})$ số $x + y\sqrt{-5}$ thuộc đối ngẫu khi và chỉ khi $2x$ và $-10y$ là số nguyên. Vậy $\frac12, \frac{\sqrt{-5}}{10}$ là một cơ sở của đối ngẫu (@fig:ramk-different). Đối ngẫu là iđêan phân sinh bởi $1/(2\sqrt{-5})$, và $\mathfrak{D} = (2\sqrt{-5})$, đúng như $f'(\sqrt{-5})$ nói với $f(x) = x^2 + 5$. Chuẩn của nó là $20$. Với $\mathfrak{p}_2^2 = (2)$ và $\mathfrak{p}_5 = (\sqrt{-5})$ ta được $\mathfrak{D} = \mathfrak{p}_2^2\,\mathfrak{p}_5$.

Trong $\mathbb{Q}(\theta)$ với $\theta = \sqrt[3]{2}$ ta có $\mathfrak{D} = (3\theta^2)$, với chuẩn $27 \cdot 4 = 108$. Theo @ex:ramk-cbrt2 đây là $\mathfrak{p}_3^3\,\mathfrak{p}_2^2$ với $\mathfrak{p}_2 = (\theta)$ và $\mathfrak{p}_3 = (\theta + 1)$.
:::

::: figure fig:ramk-different {fig=t2-ramk-different width=0.7}
Vành $\mathbb{Z}[\sqrt{-5}]$ (các điểm lớn) trong đối ngẫu của nó đối với vết (mọi điểm). Một ô của vành chứa $20$ ô của đối ngẫu, và $20 = \lvert d_K \rvert$ là chuẩn của iđêan sai phân.
:::

Trong các ví dụ này, cả hai nguyên tố có $e = 2$ trong trường thứ nhất và $e = 3$ trong trường thứ hai. Các số mũ trong $\mathfrak{D}$ là $2$ và $1$ trong trường thứ nhất, và $2$ và $3$ trong trường thứ hai. Định lý tiếp theo giải thích khi nào số mũ là $e - 1$.

## Số mũ tại một nguyên tố

::: theorem thm:ramk-different-exponent (Các số mũ của iđêan sai phân)
Cho $\mathfrak{P}$ là một nguyên tố của $L$ trên nguyên tố $\mathfrak{p}$ của $K$, với chỉ số phân nhánh $e$. Khi đó $\mathfrak{P}^{e-1}$ chia hết $\mathfrak{D}_{L/K}$. Số mũ của $\mathfrak{P}$ trong $\mathfrak{D}_{L/K}$ bằng $e - 1$ khi và chỉ khi $e$ không chia hết cho đặc số của $\mathcal{O}_K/\mathfrak{p}$.
:::

::: proof
Cho $k = \mathcal{O}_K/\mathfrak{p}$ và $\ell = \mathcal{O}_L/\mathfrak{P}$, và viết $\mathfrak{p}\mathcal{O}_L = \mathfrak{P}^e\mathfrak{q}$, trong đó $\mathfrak{P}$ không chia hết $\mathfrak{q}$.

*Một tiêu chuẩn.* Với $m \geq 0$, iđêan $\mathfrak{P}^m$ chia hết $\mathfrak{D}_{L/K}$ khi và chỉ khi $\mathfrak{P}^{-m} \subseteq \mathcal{O}_L^\vee$. Vì $\mathfrak{P}^{-m}$ đóng với phép nhân với $\mathcal{O}_L$, điều này nói rằng $T = \operatorname{Tr}_{L/K}(\mathfrak{P}^{-m})$ nằm trong $\mathcal{O}_K$. Ở đây $T$ là một $\mathcal{O}_K$-môđun và $\mathfrak{p}$ khả nghịch, nên điều này đúng khi và chỉ khi $\mathfrak{p}T \subseteq \mathfrak{p}$. Vết là tuyến tính trên $K$, nên $\mathfrak{p}T$ là tập các vết của $\mathfrak{p}\mathfrak{P}^{-m}$. Do đó
$$ \mathfrak{P}^m \mid \mathfrak{D}_{L/K} \iff \operatorname{Tr}_{L/K}(J) \subseteq \mathfrak{p} \quad \text{với } J = \mathfrak{P}^{e-m}\mathfrak{q} . $$ {#eq:ramk-trace-criterion}
Với $m \leq e$, $J$ là một iđêan của $\mathcal{O}_L$. Theo Bước 1 và Bước 2 của chứng minh của @thm:ramk-fundamental, lớp của $\operatorname{Tr}_{L/K}(x)$ trong $k$ với $x \in \mathcal{O}_L$ là vết của phép nhân với $x$ trên không gian vectơ $\mathcal{O}_L/\mathfrak{p}\mathcal{O}_L$ trên $k$.

*Trường hợp $m = e - 1$.* Ở đây $J = \mathfrak{P}\mathfrak{q}$. Với $x \in J$, lũy thừa $x^e$ thuộc $\mathfrak{p}\mathcal{O}_L$. Vậy phép nhân với $x$ trên $\mathcal{O}_L/\mathfrak{p}\mathcal{O}_L$ là lũy linh, và vết của nó là $0$. Theo @eq:ramk-trace-criterion, $\mathfrak{P}^{e-1}$ chia hết $\mathfrak{D}_{L/K}$.

*Trường hợp $m = e$.* Ở đây $J = \mathfrak{q}$. Ta có $\mathcal{O}_L/\mathfrak{p}\mathcal{O}_L \cong \mathcal{O}_L/\mathfrak{P}^e \times \mathcal{O}_L/\mathfrak{q}$, và một phần tử $x \in \mathfrak{q}$ tác động như $0$ trên nhân tử thứ hai. Trên nhân tử thứ nhất có xích $\mathfrak{P}^j/\mathfrak{P}^e$, và theo @eq:ramk-graded, $x$ tác động trên mỗi bậc trong $e$ bậc của xích như phép nhân với lớp $\bar x$ của nó trên $\ell$. Vậy
$$ \operatorname{Tr}_{L/K}(x) \bmod \mathfrak{p} = e \cdot \operatorname{Tr}_{\ell/k}(\bar x) \quad \text{với } x \in \mathfrak{q} . $$ {#eq:ramk-e-times-trace}
Vì $\mathfrak{q}$ và $\mathfrak{P}$ nguyên tố cùng nhau, $\bar x$ nhận mọi giá trị trong $\ell$. Mở rộng $\ell$ của trường hữu hạn $k$ là tách được, nên $\operatorname{Tr}_{\ell/k}$ không phải là ánh xạ không. Vậy $\operatorname{Tr}_{L/K}(\mathfrak{q}) \subseteq \mathfrak{p}$ đúng khi và chỉ khi $e = 0$ trong $k$. Theo @eq:ramk-trace-criterion, $\mathfrak{P}^e$ chia hết $\mathfrak{D}_{L/K}$ khi và chỉ khi đặc số của $k$ chia hết $e$.
:::

::: lean thm:ramk-different-exponent
:::

Với $e = 1$ định lý nói rằng $\mathfrak{P}$ không chia hết $\mathfrak{D}_{L/K}$. Với $e \geq 2$ thì nó chia hết. Vậy *các nhân tử nguyên tố của $\mathfrak{D}_{L/K}$ là các nguyên tố $\mathfrak{P}$ với $e(\mathfrak{P}/\mathfrak{p}) \geq 2$*, và chỉ có hữu hạn nguyên tố của $K$ phân nhánh trong $L$. Với $K = \mathbb{Q}$, chuẩn lại cho ta @thm:ramk-discriminant, và còn hơn thế: nếu $p$ không chia hết số $e_i$ nào thì số mũ của $p$ trong $d_K$ là $\sum (e_i - 1)f_i$. Với $p = 503$ trong trường của Dedekind, số này là $1$. Sự phân nhánh với $e$ nguyên tố cùng nhau với đặc số được gọi là thuần, và nếu không thì nó là hoang dại. Số nguyên tố $2$ phân nhánh hoang dại trong $\mathbb{Q}(\sqrt{-5})$ và phân nhánh thuần trong $\mathbb{Q}(\sqrt[3]{2})$.

## Tháp

::: corollary cor:ramk-tower (Iđêan sai phân và biệt thức trong một tháp)
Cho $F \subseteq K \subseteq L$ là các trường số. Khi đó
$$ \mathfrak{D}_{L/F} = \mathfrak{D}_{L/K} \cdot \mathfrak{D}_{K/F}\mathcal{O}_L , \qquad \lvert d_L \rvert = \lvert d_K \rvert^{[L : K]} \cdot \operatorname{N}\mathfrak{D}_{L/K} . $$ {#eq:ramk-tower}
Vậy $d_K^{[L : K]}$ chia hết $d_L$.
:::

::: lean cor:ramk-tower
:::

Chứng minh là @exr:ramk-tower. Đây là công thức mà Chương 2 đã báo trước sau @ex:nrmd-i-sqrt5. Với $L = \mathbb{Q}(i, \sqrt5)$ ta có $d_L = 400$, và ba trường con bậc hai cho
$$ 400 = (-4)^2 \cdot 25 = 5^2 \cdot 16 = (-20)^2 \cdot 1 . $$ {#eq:ramk-400}
Các thừa số cuối là chuẩn của các iđêan sai phân tương đối. Vậy trên $\mathbb{Q}(\sqrt{-5})$ iđêan sai phân là $(1)$, và không nguyên tố nào của $\mathbb{Q}(\sqrt{-5})$ phân nhánh trong $L$.

::: check chk:ramk-different
1. Tìm iđêan sai phân của $\mathbb{Q}(\sqrt5)$ từ định nghĩa, và kiểm tra chuẩn của nó.
2. Cho $p$ là một số nguyên tố lẻ. Tìm số mũ của $(1 - \zeta_p)$ trong iđêan sai phân của $\mathbb{Q}(\zeta_p)$ từ @thm:ramk-different-exponent, và so sánh chuẩn của nó với @eq:nrmd-cyclotomic.
3. Trường của một nghiệm của $x^3 - x^2 + x + 1$ có $d_K = -44$. Tìm $e$ với các nguyên tố trên $2$ và trên $11$, và các số mũ trong iđêan sai phân.
:::

---
title: "Các ứng dụng"
source: content/T8-diophantine-approximation/09-subspace-theorem/09-dsub-uses.md
source_hash: "e894f973"
translator: agent
reviewed_by: ""
---

@fig:dsub-uses cho thấy các kết quả của mục này và các chương dùng định lý.

::: figure fig:dsub-uses {fig=t8-dsub-uses width=0.9}
Các kết quả dựa vào định lý không gian con. Các ô viền liền dựa vào trường hợp $n = 3$, được chứng minh trong chương này, còn các ô viền đứt dựa vào các phần chỉ được phát biểu.
:::

## Dạng norm

Cho $K = \mathbb{Q}(\alpha, \beta)$ là một trường số bậc $d$ với $1, \alpha, \beta$ độc lập tuyến tính trên $\mathbb{Q}$. Gọi $\sigma_1, \dots, \sigma_d$ là các phép nhúng của $K$ vào $\mathbb{C}$, $L(x) = x_1 + \alpha x_2 + \beta x_3$, và $L^{(j)}(x) = x_1 + \sigma_j(\alpha)x_2 + \sigma_j(\beta)x_3$. *Dạng norm* là
$$ N(x) = L^{(1)}(x)\cdots L^{(d)}(x) = N_{K/\mathbb{Q}}(L(x)) , $$
một dạng có hệ số hữu tỉ. Một **phương trình dạng norm** là $N(x) = m$ với $m \in \mathbb{Q}$, $m \neq 0$, và ẩn $x \in \mathbb{Z}^3$. Vì $L$ là đơn ánh trên $\mathbb{Q}^3$, ta có $N(x) \neq 0$ với $x \neq 0$.

::: corollary cor:dsub-norm-form (Phương trình dạng norm với ba biến) {lean="none: rests on the subspace theorem, which is not in Mathlib"}
Cho $d \geq 4$, và giả sử ba dạng $L^{(j)}$ bất kỳ đều độc lập tuyến tính. Khi đó các nghiệm của $N(x) = m$ nằm trong hữu hạn mặt phẳng. Nếu $d \geq 5$, thì chỉ có hữu hạn nghiệm. Nếu $d = 4$, thì mọi nghiệm, trừ hữu hạn nghiệm, nằm trong hữu hạn mặt phẳng có tính chất sau: trên mỗi mặt phẳng, $N$ là một hằng số nhân với bình phương của một dạng toàn phương hai biến.
:::

::: proof
*Các mặt phẳng.* Có $c > 0$ sao cho ba dạng bất kỳ trong các dạng này thỏa mãn $\max(\lvert L^{(i)}(x)\rvert, \lvert L^{(j)}(x)\rvert, \lvert L^{(k)}(x)\rvert) \geq c\lvert x\rvert$. Cho $x$ là một nghiệm, và gọi $L^{(i)}, L^{(j)}, L^{(k)}$ là ba dạng có giá trị nhỏ nhất tại $x$. Mọi giá trị khác ít nhất là $c\lvert x\rvert$, nên
$$ \lvert L^{(i)}(x)L^{(j)}(x)L^{(k)}(x)\rvert \leq \lvert m\rvert(c\lvert x\rvert)^{3-d} < \lvert x\rvert^{-1/2} $$
với $\lvert x\rvert$ lớn. Với mỗi bộ ba trong hữu hạn bộ ba, @thm:dsub-three, cùng với @rem:dsub-complex, đặt các $x$ này vào hữu hạn không gian con thực sự. Mỗi không gian con đó nằm trong một mặt phẳng.

*Các đường thẳng.* Trên một đường thẳng $\mathbb{Q}t$ với $t$ nguyên thủy, ta có $N(kt) = k^dN(t)$, nên không quá hai số nguyên $k$ cho một nghiệm.

*Một mặt phẳng.* Cho $T$ là một mặt phẳng, $t_1, t_2$ là một cơ sở của dàn $T \cap \mathbb{Z}^3$, và $\gamma = L(t_2)/L(t_1) \in K$. Khi đó $L(at_1 + bt_2) = L(t_1)(a + b\gamma)$, và $\gamma \notin \mathbb{Q}$. Đặt $e = [K : \mathbb{Q}(\gamma)]$ và $f = d/e$. Trên $T$, dạng $L^{(j)}$ là $\sigma_j(L(t_1))(a + b\sigma_j(\gamma))$. Hai trong các dạng thu hẹp này tỉ lệ với nhau khi và chỉ khi các $\sigma_j(\gamma)$ tương ứng bằng nhau, và mỗi giá trị $\sigma_j(\gamma)$ xuất hiện với $e$ chỉ số $j$. Ba dạng thu hẹp tỉ lệ với nhau sẽ đến từ ba dạng phụ thuộc, vì các dạng triệt tiêu trên $T$ tạo thành một không gian có số chiều $1$. Vậy $e \leq 2$, và
$$ N(at_1 + bt_2) = N(L(t_1))\,g(a, b)^e , \qquad g(a, b) = N_{\mathbb{Q}(\gamma)/\mathbb{Q}}(a + b\gamma) , $$
với một dạng hai biến $g$ có bậc $f$, là tích của $f$ dạng đôi một không tỉ lệ với nhau.

Nếu $f \geq 3$, phương pháp của bước thứ nhất dùng được trong $T$. Giá trị lớn nhất của hai dạng bất kỳ trong $f$ dạng này ít nhất là $c'\lvert(a, b)\rvert$, và $g(a, b)$ nhận không quá hai giá trị. Vậy dạng nhỏ nhất không quá $C\lvert(a, b)\rvert^{1-f}$, và tích của nó với một dạng khác bất kỳ nhỏ hơn $\lvert(a, b)\rvert^{-1/2}$ với $\lvert(a, b)\rvert$ lớn. Theo @prop:dsub-two, cùng với @rem:dsub-complex, các nghiệm trong $T$ nằm trên hữu hạn đường thẳng, nên chỉ có hữu hạn nghiệm.

Nếu $d \geq 5$, thì $f \geq 3$ trong mọi trường hợp: từ $d = 5$ suy ra $e = 1$, còn $d \geq 6$ cho $f \geq d/2 \geq 3$. Nếu $d = 4$, các mặt phẳng với $e = 1$ chứa hữu hạn nghiệm, còn trên các mặt phẳng khác, $f = 2$ và $N = N(L(t_1))g^2$.
:::

Với $L = x + y\sqrt2 + z\sqrt3$, bốn dạng $x \pm \sqrt2\,y \pm \sqrt3\,z$ thỏa mãn giả thiết: mỗi bộ ba có định thức $\pm4\sqrt6$. Trên $z = 0$, ta có $\gamma = \sqrt2$, $e = 2$ và $N = (x^2 - 2y^2)^2$. Vậy $N = 1$ tại $(3, 2, 0)$, $(17, 12, 0)$ và tại mọi nghiệm của phương trình Pell. Các mặt phẳng $y = 0$ và $x = 0$ cũng có tính chất như vậy, với các điểm $(2, 0, 1)$ và $(0, 1, 1)$.

::: example ex:dsub-cube-root (Bậc ba)
Cho $\theta = \sqrt[3]2$ và $L = x + \theta y + \theta^2z$, nên $d = 3$ và hệ quả không áp dụng được. Dạng norm là $x^3 + 2y^3 + 4z^3 - 6xyz$, và nó bằng $1$ tại $(1, 1, 1)$. Vậy $\varepsilon = 1 + \theta + \theta^2$ là một phần tử khả nghịch, và các lũy thừa của nó cho các nghiệm $(5, 4, 3)$, $(19, 15, 12)$, $(73, 58, 46)$, $\dots$ của $N(x) = 1$. Không có tập hữu hạn mặt phẳng nào chứa tất cả các nghiệm này. Thật vậy, hai liên hợp kia của $\varepsilon$ có giá trị tuyệt đối $\varepsilon^{-1/2} < 1$. Vậy với $a \in \mathbb{Z}^3$, $a \neq 0$, giá trị $a \cdot x$ tại điểm của $\varepsilon^k$ là $\varepsilon^k(\frac{a_1}3 + \frac{a_2\theta^2}6 + \frac{a_3\theta}6) + O(1)$. Biểu thức trong ngoặc khác $0$, nên giá trị này chỉ bằng $0$ với hữu hạn $k$.
:::

## Chữ số của các số đại số

Cho $b \geq 2$ và $0 < \xi < 1$ với các chữ số $0.a_1a_2a_3\ldots$ trong cơ số $b$. Gọi $p(n)$ là số các khối khác nhau $a_{k+1}\cdots a_{k+n}$ có độ dài $n$. Với một số hữu tỉ, $p(n)$ bị chặn. Người ta tin rằng $p(n) = b^n$ với mọi số đại số vô tỉ $\xi$. Tính đến ngày 25 tháng 12 năm 2026, trong các tài liệu đã qua phản biện mà ta biết, điều này chưa được chứng minh cho một số nào như vậy.

::: theorem thm:dsub-adamczewski-bugeaud (Adamczewski và Bugeaud) {lean="none: rests on the p-adic subspace theorem, which is not in Mathlib"}
Nếu $\xi$ là số đại số vô tỉ, thì $p(n)/n \to \infty$.
:::

Đây là **định lý Adamczewski-Bugeaud** [@adamczewskibugeaud2007]. Ta chứng minh bước dùng đến @thm:dsub-p-adic. Một từ $UV^w$, với $w > 1$ là số thực, gồm $U$, sau đó là $\lfloor w\rfloor$ bản sao của $V$, rồi $\lceil(w - \lfloor w\rfloor)\lvert V\rvert\rceil$ chữ cái đầu tiên của $V$. Bổ đề tổ hợp của họ [@adamczewskibugeaud2007] nói như sau. Cho $\xi$ vô tỉ và $p(n) \leq \kappa n$ với vô hạn $n$. Khi đó có $w > 1$ và $C$ sao cho các chữ số của $\xi$ bắt đầu bằng $UV^w$ với vô hạn cặp từ, trong đó $\lvert V\rvert \to \infty$ và $\lvert U\rvert \leq C\lvert V\rvert$.

::: proposition prop:dsub-repetitions (Các khối lặp lại ở gần đầu) {lean="none: rests on the p-adic subspace theorem, which is not in Mathlib"}
Cho $\xi$ vô tỉ, $w > 1$ và $C \geq 0$. Nếu các chữ số của $\xi$ bắt đầu bằng $UV^w$ với vô hạn cặp có $\lvert V\rvert \to \infty$ và $\lvert U\rvert \leq C\lvert V\rvert$, thì $\xi$ là số siêu việt.
:::

::: proof
Đặt $r = \lvert U\rvert$ và $s = \lvert V\rvert$. Số $\rho$ với các chữ số $UVVV\ldots$ là $p/(b^{r+s} - b^r)$ với một số nguyên $p$. Hai số $\xi$ và $\rho$ có chung ít nhất $r + ws$ chữ số đầu tiên. Vậy
$$ \bigl\lvert(b^{r+s} - b^r)\xi - p\bigr\rvert \leq b^{r+s}\,b^{-r-ws} = b^{-(w-1)s} . $$
Lấy $K = \mathbb{Q}$, $S = \{\infty\}\cup\{\ell : \ell \mid b\}$ và $x = (b^{r+s}, b^r, p)$. Tại $\infty$, lấy các dạng $x_1$, $x_2$ và $\xi x_1 - \xi x_2 - x_3$, còn tại mỗi số nguyên tố $\ell \mid b$, lấy các dạng $x_1$, $x_2$, $x_3$. Mỗi hệ là độc lập. Vì $\lvert p\rvert_\ell \leq 1$ và $\prod_{\ell\mid b}\lvert b\rvert_\ell = b^{-1}$, tích trong @eq:dsub-p-adic không quá
$$ b^{r+s}\,b^r\,b^{-(w-1)s}\cdot b^{-(r+s)}b^{-r} = b^{-(w-1)s} . $$
Ngoài ra $H(x) \leq \lvert x\rvert \leq b^{r+s} \leq b^{(C+1)s}$, nên tích nhỏ hơn $H(x)^{-\delta}$ với $\delta = (w-1)/(2(C+1))$. Nếu $\xi$ là số đại số, @thm:dsub-p-adic sẽ đặt vô hạn điểm trong các điểm này vào một mặt phẳng $z_1x_1 + z_2x_2 + z_3x_3 = 0$. Chia cho $b^{r+s}$ và cho $s \to \infty$. Vì $p/b^{r+s} \to \xi$, ta được $z_1 + z_3\xi = 0$, nên $z_1 = z_3 = 0$, và khi đó $z_2 = 0$. Đây là một mâu thuẫn.
:::

Cùng với bổ đề tổ hợp, điều này chứng minh @thm:dsub-adamczewski-bugeaud.

::: example ex:dsub-thue-morse (Số Thue-Morse)
Cho $\mu$ là ánh xạ $0 \mapsto 01$, $1 \mapsto 10$ trên các từ, và $t = 0110100110010110\ldots$ là dãy Thue-Morse, sao cho $\mu(t) = t$. Đặt $\xi = 0.0110100110\ldots$ trong cơ số $2$, tức là $\xi = 0.41245\ldots$. Vì $t$ bắt đầu bằng $0110$ và $\mu^j(t) = t$, dãy này bắt đầu bằng $\mu^j(0)\mu^j(1)\mu^j(1)$. Đây là $UV^2$ với $\lvert U\rvert = \lvert V\rvert = 2^j$. Dưới đây ta chứng tỏ rằng $\xi$ vô tỉ, nên @prop:dsub-repetitions với $w = 2$, $C = 1$ cho thấy $\xi$ là số siêu việt.

Ở đây $t_{2n} = t_n$ và $t_{2n+1} = 1 - t_n$. Giả sử dãy này tuần hoàn từ một chỗ nào đó trở đi, và gọi $P$ là chu kỳ nhỏ nhất. Nếu $P = 2Q$, thì $t_n = t_{2n+2Q} = t_{n+Q}$ với $n$ lớn, trái với cách chọn $P$. Nếu $P = 2Q + 1$, thì $t_{2n+1+P} = t_{2n+1}$ và $t_{2n+P} = t_{2n}$ cho $t_{n+Q+1} = 1 - t_n = t_{n+Q}$ với $n$ lớn. Vậy $t$ không đổi từ một chỗ nào đó trở đi, trái với $t_{2n+1} = 1 - t_{2n}$.
:::

## Thương của các dãy truy hồi

Corvaja và Zannier [@corvajazannier2002] nghiên cứu thương $F(n)/G(n)$ của hai dãy truy hồi tuyến tính, khi thương này nhận giá trị trong một vành hữu hạn sinh với vô hạn $n$. Trong một *dãy truy hồi tuyến tính*, mỗi số hạng là một tổ hợp tuyến tính cố định của một số cố định các số hạng trước nó. Dưới một điều kiện về các nghiệm đặc trưng, họ chứng minh rằng thương đó trùng với một dãy truy hồi tuyến tính, sai khác một thừa số đa thức. Sau đây là một trường hợp đặc biệt.

::: theorem thm:dsub-corvaja-zannier (Corvaja và Zannier) {lean="none: rests on the p-adic subspace theorem, which is not in Mathlib"}
Cho $a, b \geq 2$ là các số nguyên. Nếu $a^n - 1$ là ước của $b^n - 1$ với vô hạn $n \geq 1$, thì $b$ là một lũy thừa của $a$.
:::

Chứng minh của họ áp dụng @thm:dsub-p-adic, với các chỗ là $\infty$ và các ước nguyên tố của $ab$, cho khai triển của $(b^n - 1)\sum_{k\geq1}a^{-kn}$.

::: check chk:dsub-uses
1. Tính $N(5, 4, 3)$ với dạng norm của @ex:dsub-cube-root.
2. Trong chứng minh của @cor:dsub-norm-form, vì sao từ $d = 5$ suy ra $e = 1$?
3. Viết $\xi = 0.\overline{01}$ trong cơ số $2$ dưới dạng phân số, và nói vì sao @prop:dsub-repetitions không áp dụng được cho nó.
:::

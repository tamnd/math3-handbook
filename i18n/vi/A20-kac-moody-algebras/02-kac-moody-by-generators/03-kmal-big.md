---
title: "Đại số lớn"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/03-kmal-big.md
source_hash: "a3e5ef9c"
translator: agent
reviewed_by: ""
---

Trước hết ta chỉ áp đặt các quy tắc của @eq:kmal-rules, với $\mathfrak{h}$ thay cho bao tuyến tính của các $h_i$. Kết quả là một đại số lớn, nhưng dạng của nó thì rõ: ba phần, mỗi phần được phân bậc theo $Q$.

Cố định một ma trận phức $A$ cỡ $n \times n$ và một thể hiện $(\mathfrak{h}, \Pi, \Pi^\vee)$ của $A$. Chọn một cơ sở của $\mathfrak{h}$. Gọi $\tilde{\mathfrak{g}}(A)$ là đại số Lie cho bởi các phần tử sinh $e_1, \dots, e_n$, $f_1, \dots, f_n$ và cơ sở của $\mathfrak{h}$, với các hệ thức
$$ \begin{aligned} [e_i, f_j] &= \delta_{ij}\,\alpha_i^\vee, & [h, h'] &= 0, \\ [h, e_i] &= \langle \alpha_i, h \rangle\, e_i, & [h, f_i] &= -\langle \alpha_i, h \rangle\, f_i, \end{aligned} $$ {#eq:kmal-relations}
với mọi $i, j$ và mọi $h, h'$ trong cơ sở, theo nghĩa của @def:pbw-relations. Ở đây $\alpha_i^\vee$ và $\langle \alpha_i, h \rangle$ được viết theo cơ sở, và nhờ tính tuyến tính, các hệ thức khi đó đúng với mọi $h, h' \in \mathfrak{h}$. Gọi $\tilde{\mathfrak{n}}_+$ là đại số con sinh bởi các $e_i$ và $\tilde{\mathfrak{n}}_-$ là đại số con sinh bởi các $f_i$. Với $\alpha \in \mathfrak{h}^*$, đặt $\tilde{\mathfrak{g}}_\alpha = \{x : [h, x] = \langle \alpha, h \rangle x \text{ với mọi } h \in \mathfrak{h}\}$, không gian trọng của $\alpha$. Chiều cao của $\alpha = \sum_i k_i \alpha_i$ là $\operatorname{ht} \alpha = \sum_i k_i$.

Một vectơ trọng cần một trọng mà ta đọc ra được. Ta dùng bổ đề sau rất thường xuyên, cả trong các mục sau.

::: lemma lem:kmal-weight-parts (Các thành phần trọng) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Cho $M$ là một không gian vectơ phức mà $\mathfrak{h}$ tác động lên nó bằng các ánh xạ tuyến tính giao hoán với nhau, và giả sử $M$ được sinh bởi các vectơ trọng. Khi đó

1. $M$ là tổng trực tiếp của các không gian trọng $M_\mu$ của nó;
2. mỗi không gian con $N$ thỏa $\mathfrak{h} N \subseteq N$ là tổng các thành phần trọng của nó: $N = \bigoplus_\mu (N \cap M_\mu)$.
:::

::: proof
Lấy $x = v_1 + \dots + v_k$ với $v_r \in M_{\mu_r}$ và $\mu_1, \dots, \mu_k$ đôi một khác nhau. Tích các dạng tuyến tính $\mu_r - \mu_s$, $r < s$, là một hàm đa thức khác không trên không gian hữu hạn chiều $\mathfrak{h}$, nên nó khác không tại một $h$ nào đó. Khi đó các số $c_r = \langle \mu_r, h \rangle$ đôi một khác nhau, và $h^p x = \sum_r c_r^p v_r$ với $p = 0, \dots, k - 1$. Ma trận Vandermonde $(c_r^p)$ khả nghịch, nên mỗi $v_r$ là một tổ hợp của $x, hx, \dots, h^{k-1}x$. Nếu $x = 0$ thì mọi $v_r = 0$, và ta được phần 1. Nếu $x \in N$ thì mọi $v_r \in N$, và ta được phần 2.
:::

Bổ đề và chứng minh của nó vẫn đúng khi thay $\mathfrak{h}$ bằng một không gian hữu hạn chiều bất kỳ gồm các ánh xạ giao hoán với nhau. @exr:kmal-two-generators dùng bổ đề này cho $\mathfrak{h}'$.

::: theorem thm:kmal-big-algebra (Cấu trúc của đại số lớn) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Cho $A$ là một ma trận phức cỡ $n \times n$ có một thể hiện $(\mathfrak{h}, \Pi, \Pi^\vee)$.

1. Ánh xạ $\mathfrak{h} \to \tilde{\mathfrak{g}}(A)$ là đơn ánh, và ta xem $\mathfrak{h}$ là một không gian con.
2. $\tilde{\mathfrak{g}}(A) = \tilde{\mathfrak{n}}_- \oplus \mathfrak{h} \oplus \tilde{\mathfrak{n}}_+$ như một không gian vectơ.
3. $\tilde{\mathfrak{n}}_+ = \bigoplus_{\alpha} \tilde{\mathfrak{g}}_\alpha$ và $\tilde{\mathfrak{n}}_- = \bigoplus_\alpha \tilde{\mathfrak{g}}_{-\alpha}$, với $\alpha$ chạy trên $Q_+ \setminus \{0\}$, và $\tilde{\mathfrak{g}}_0 = \mathfrak{h}$. Mỗi $\tilde{\mathfrak{g}}_{\pm\alpha}$ có chiều không quá $n^{\operatorname{ht}\alpha}$.
4. $\tilde{\mathfrak{n}}_+$ là một đại số Lie tự do trên $e_1, \dots, e_n$, và $\tilde{\mathfrak{n}}_-$ là một đại số Lie tự do trên $f_1, \dots, f_n$.
5. Trong các iđêan của $\tilde{\mathfrak{g}}(A)$ có giao với $\mathfrak{h}$ bằng $0$, có một iđêan lớn nhất là $\mathfrak{r}$, và $\mathfrak{r} = (\mathfrak{r} \cap \tilde{\mathfrak{n}}_-) \oplus (\mathfrak{r} \cap \tilde{\mathfrak{n}}_+)$.
:::

Chứng minh cần một môđun mà các $f_i$ tác động tự do lên nó. Cố định $\lambda \in \mathfrak{h}^*$, cho $V$ có cơ sở $v_1, \dots, v_n$, và gọi $T = T(V)$ là [[tensor-algebra|đại số tensor]] của $V$. Các từ $v_{i_1} \otimes \dots \otimes v_{i_k}$ tạo thành một cơ sở của $T$, và ta gán cho một từ như vậy trọng $\lambda - \alpha_{i_1} - \dots - \alpha_{i_k}$. Định nghĩa các ánh xạ trên $T$ bởi

1. $f_i(a) = v_i \otimes a$;
2. $h(w) = \langle \mu, h \rangle w$ với một từ $w$ có trọng $\mu$;
3. $e_i(1) = 0$ và $e_i(v_j \otimes a) = v_j \otimes e_i(a) + \delta_{ij}\, \alpha_i^\vee(a)$, quy nạp theo bậc của $a$.

@fig:kmal-tensor-module vẽ các ánh xạ này với $n = 2$.

::: figure fig:kmal-tensor-module {fig=a20-kmal-tensor-module width=0.9}
Môđun tensor với $n = 2$, các từ có bậc không quá $2$. Mỗi từ nằm tại bậc $(k_1, k_2)$ của nó, tức là số chữ $v_1$ và số chữ $v_2$ trong từ. Các ánh xạ $f_1$ và $f_2$ đi xuống một bước và thêm một chữ vào bên trái; các ánh xạ $e_1$ và $e_2$ đi ngược lên một bước. Mũi tên liền nét là $f_i$, mũi tên đứt nét là $e_i$.
:::

::: example ex:kmal-verma (Môđun tensor với $n = 1$)
Cho $A = (2)$, vậy $\mathfrak{h} = \mathbb{C}\alpha^\vee$, và viết $v^k$ cho từ gồm $k$ chữ và $l = \langle \lambda, \alpha^\vee \rangle$. Từ $v^{k-1}$ có trọng $\lambda - (k - 1)\alpha$, nên $\alpha^\vee(v^{k-1}) = (l - 2k + 2)v^{k-1}$. Nếu $e(v^{k-1}) = c_{k-1} v^{k-2}$ thì quy tắc 3 cho $e(v^k) = (c_{k-1} + l - 2k + 2)v^{k-1}$. Với $c_1 = l$, ta được $e(v^k) = k(l - k + 1)v^{k-1}$. Đây là môđun Verma của $\mathfrak{sl}_2$ (@def:hwm-verma).
:::

::: proof
Kế hoạch: kiểm tra các hệ thức trên $T$. Dùng $T$ để thấy rằng $\mathfrak{h}$ nhúng đơn ánh vào đại số và $\tilde{\mathfrak{n}}_-$ là tự do. Dùng các trọng để có tổng trực tiếp, và một phép đối hợp để xử lý $\tilde{\mathfrak{n}}_+$.

*Các hệ thức đúng trên $T$.* Quy nạp theo bậc, $e_i$ biến một từ có trọng $\mu$ thành một tổ hợp của các từ có trọng $\mu + \alpha_i$. Trong quy tắc 3, từ $v_j \otimes e_i(a)$ có trọng $\mu + \alpha_i$. Khi $i = j$, số hạng $\alpha_i^\vee(a)$ là một bội của $a$, và $a$ có trọng $\mu + \alpha_j$. Ngoài ra $f_i$ hạ trọng đi $\alpha_i$. Cho $w$ là một từ có trọng $\mu$. Khi đó
$$ [h, e_i]\, w = \big(\langle \mu + \alpha_i, h \rangle - \langle \mu, h \rangle\big)\, e_i w = \langle \alpha_i, h \rangle\, e_i w, $$
và tương tự $[h, f_i] w = -\langle \alpha_i, h \rangle f_i w$. Các ánh xạ $h$ và $h'$ đều chéo trong cơ sở các từ, nên $[h, h'] = 0$. Quy tắc 3 nói $e_i f_j a = f_j e_i a + \delta_{ij} \alpha_i^\vee(a)$, tức là $[e_i, f_j] = \delta_{ij}\alpha_i^\vee$. Vậy các phần tử sinh tác động lên $T$ với mọi hệ thức @eq:kmal-relations, và tính chất phổ dụng của @def:pbw-relations cho một đồng cấu $\rho\colon \tilde{\mathfrak{g}}(A) \to \mathfrak{gl}(T)$.

*Phần 1.* Nếu $h \in \mathfrak{h}$ có ảnh bằng $0$ trong $\tilde{\mathfrak{g}}(A)$ thì $\rho(h) = 0$, nên $\langle \lambda, h \rangle = 0$ theo quy tắc 2 áp dụng cho từ $1$. Điều này đúng với mọi $\lambda$, nên $h = 0$.

*Tổng.* Đại số con $\tilde{\mathfrak{n}}_+$ là bao tuyến tính của các móc $[e_{i_1}, [e_{i_2}, \dots, [e_{i_{k-1}}, e_{i_k}] \dots]]$. Bao tuyến tính $P$ của các móc này ổn định dưới mỗi $\operatorname{ad} e_i$; theo đồng nhất thức Jacobi, các $x$ thỏa $[x, P] \subseteq P$ tạo thành một đại số con, và đại số con này chứa các $e_i$; vậy $P$ là một đại số con. Vì $\operatorname{ad} h$ là một phép suy dẫn, một móc như vậy là một vectơ trọng có trọng $\alpha_{i_1} + \dots + \alpha_{i_k}$. Quy nạp theo $k$, ta được $[f_j, P] \subseteq P + \mathfrak{h}$: thật vậy, $[f_j, e_i] = -\delta_{ij}\alpha_i^\vee$, và
$$ [f_j, [e_i, y]] = [[f_j, e_i], y] + [e_i, [f_j, y]] \in [\mathfrak{h}, P] + [e_i, P + \mathfrak{h}] \subseteq P. $$
Điều tương tự đúng khi đổi vai trò của $e$ và $f$. Vậy $S = \tilde{\mathfrak{n}}_- + \mathfrak{h} + \tilde{\mathfrak{n}}_+$ ổn định dưới $\operatorname{ad}$ của mọi phần tử sinh. Các $x$ thỏa $[x, S] \subseteq S$ tạo thành một đại số con chứa các phần tử sinh, nên đại số con này là $\tilde{\mathfrak{g}}(A)$. Do đó $S$ là một đại số con chứa các phần tử sinh, và $S = \tilde{\mathfrak{g}}(A)$.

*Phần 2 và 3.* Các $\alpha_i$ độc lập tuyến tính, nên các trọng $\alpha \in Q_+ \setminus \{0\}$, trọng $0$, và các trọng $-\alpha$ đôi một khác nhau. Ở đây ta dùng điều kiện 1 của @def:kmal-realization. Khi $\det A = 0$, các $\alpha_i$ phụ thuộc tuyến tính trên bao tuyến tính của các $\alpha_i^\vee$, và các phần tử thêm vào của $\mathfrak{h}$ làm cho chúng độc lập tuyến tính. Vậy trọng của một móc cho biết bậc của nó, tức là số lần mỗi $e_i$ xuất hiện trong móc. Bây giờ $\tilde{\mathfrak{g}}(A)$ được sinh bởi các vectơ trọng, và @lem:kmal-weight-parts làm cho tổng $S$ là tổng trực tiếp và cho phần 3. Một bậc $\alpha$ có không quá $n^{\operatorname{ht}\alpha}$ móc.

*Phần 4.* Gọi $L$ là đại số Lie tự do trên các chữ $x_1, \dots, x_n$ (@def:pbw-free), và cho $\pi\colon L \to \tilde{\mathfrak{n}}_-$ biến $x_i$ thành $f_i$. Ánh xạ $\pi$ là toàn ánh. Gọi $\iota\colon L \to T$ là đồng cấu Lie sao cho $\iota(x_i) = v_i$. Các ánh xạ $u \mapsto \rho(\pi(u))$ và $u \mapsto$ (phép nhân bên trái với $\iota(u)$) là các đồng cấu Lie $L \to \mathfrak{gl}(T)$ trùng nhau trên các chữ, nên chúng bằng nhau. Áp dụng cả hai cho từ $1$: $\rho(\pi(u))\,1 = \iota(u)$. Theo phần 2 của @thm:pbw-free-envelope (đẳng cấu ở đó là ánh xạ đồng nhất trên các chữ), $\iota$ là đơn ánh. Vậy $\pi(u) = 0$ kéo theo $u = 0$, và $\pi$ là một đẳng cấu.

Với $\tilde{\mathfrak{n}}_+$, các quy tắc $e_i \mapsto -f_i$, $f_i \mapsto -e_i$, $h \mapsto -h$ tôn trọng @eq:kmal-relations; chẳng hạn $[-f_i, -e_j] = -\delta_{ij}\alpha_i^\vee$. Vậy chúng định nghĩa một đồng cấu $\tilde{\omega}$ sao cho $\tilde{\omega}^2 = 1$ trên các phần tử sinh. Do đó $\tilde{\omega}$ là một tự đẳng cấu, và nó biến $\tilde{\mathfrak{n}}_-$ lên $\tilde{\mathfrak{n}}_+$ với $f_i \mapsto -e_i$.

*Phần 5.* Cho $I$ là một iđêan sao cho $I \cap \mathfrak{h} = 0$. Nó ổn định dưới $\mathfrak{h}$, nên theo @lem:kmal-weight-parts nó là tổng các thành phần trọng của nó. Thành phần trọng $0$ của nó là $I \cap \mathfrak{h} = 0$, nên $I \subseteq \tilde{\mathfrak{n}}_- \oplus \tilde{\mathfrak{n}}_+$. Tổng $\mathfrak{r}$ của mọi iđêan như vậy là một iđêan, và nó nằm trong $\tilde{\mathfrak{n}}_- \oplus \tilde{\mathfrak{n}}_+$, nên nó có giao với $\mathfrak{h}$ bằng $0$. Đó là iđêan lớn nhất. Các thành phần trọng của nó nằm trong $\tilde{\mathfrak{n}}_-$ hoặc trong $\tilde{\mathfrak{n}}_+$, và điều này cho khẳng định cuối cùng.
:::

Với $A = (2)$, đại số Lie tự do trên một chữ là $\mathbb{C}f$, nên $\tilde{\mathfrak{g}}((2)) = \mathbb{C}f \oplus \mathbb{C}\alpha^\vee \oplus \mathbb{C}e$, và đây là $\mathfrak{sl}_2$. Với $n \ge 2$, các phần tự do có chiều vô hạn, và phần còn lại của chương nói về iđêan $\mathfrak{r}$.

::: check chk:kmal-big
Trong môđun tensor với $n = 2$, hãy tính $e_1(v_2 \otimes v_1)$ và $e_1(v_1 \otimes v_2)$ theo $l = \langle \lambda, \alpha_1^\vee \rangle$ và $a_{12}$.
:::

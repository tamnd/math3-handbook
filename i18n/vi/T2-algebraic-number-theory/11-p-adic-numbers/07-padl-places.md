---
title: "Các chỗ của một trường số"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/07-padl-places.md
source_hash: "1b7821f4"
translator: agent
reviewed_by: ""
---

Cho $K$ là một trường số bậc $n$. $K$ có những giá trị tuyệt đối nào?

## Bổ sung đầy đủ tại một nguyên tố

Cho $\mathfrak{p}$ là một nguyên tố của $K$ trên $p$, với chỉ số phân nhánh $e$ và bậc thặng dư $f$. Với $x \in K^\times$, cho $v_{\mathfrak{p}}(x)$ là số mũ của $\mathfrak{p}$ trong iđêan $(x)$. Đây là một định giá rời rạc, và vành của nó là địa phương hóa của $\mathcal{O}_K$ tại $\mathfrak{p}$ (A7, @prop:dede-local và @eq:dede-ideal-valuation). Vậy
$$ \lvert x \rvert_{\mathfrak{p}} = (\operatorname{N}\mathfrak{p})^{-v_{\mathfrak{p}}(x)} $$ {#eq:padl-prime-value}
là một giá trị tuyệt đối phi Archimedes trên $K$. Cho $K_{\mathfrak{p}}$ là bổ sung đầy đủ, một trường theo @lem:padl-completion, và cho $\mathcal{O}_{\mathfrak{p}}$ là hình cầu đơn vị đóng của nó. Ta cố định $\pi \in \mathcal{O}_K$ với $v_{\mathfrak{p}}(\pi) = 1$. Như với $\mathbb{Z}_p$, vành $\mathcal{O}_{\mathfrak{p}}$ là một vành định giá rời rạc với phần tử đơn trị hóa $\pi$.

Với $x \in \mathbb{Q}$, ta có $v_{\mathfrak{p}}(x) = e\,v_p(x)$ và $\operatorname{N}\mathfrak{p} = p^f$, nên $\lvert x \rvert_{\mathfrak{p}} = \lvert x \rvert_p^{ef}$. Do đó bao đóng của $\mathbb{Q}$ trong $K_{\mathfrak{p}}$ là $\mathbb{Q}_p$.

::: theorem thm:padl-local-degree (Bậc địa phương) {lean="none: bậc địa phương bằng e nhân f cần bổ sung đầy đủ tại một nguyên tố như một mở rộng trường của các số p-adic, và Mathlib có bổ sung đầy đủ adic nhưng không có bậc này"}
Trường $K_{\mathfrak{p}}$ là một mở rộng của $\mathbb{Q}_p$ có bậc $ef$. Vành $\mathcal{O}_{\mathfrak{p}}$ là một $\mathbb{Z}_p$-môđun tự do hạng $ef$, và nó là bao đóng nguyên của $\mathbb{Z}_p$ trong $K_{\mathfrak{p}}$.
:::

::: proof
*Trường thặng dư.* Cho $x \in \mathcal{O}_{\mathfrak{p}}$. Có $y \in K$ với $x - y \in \pi\mathcal{O}_{\mathfrak{p}}$. Khi đó $v_{\mathfrak{p}}(y) \geq 0$, nên $y = a/s$ với $a, s \in \mathcal{O}_K$ và $s \notin \mathfrak{p}$. Vì $\mathfrak{p}$ tối đại, có $t \in \mathcal{O}_K$ với $st - 1 \in \mathfrak{p}$, và $x - at \in \pi\mathcal{O}_{\mathfrak{p}}$. Vậy $\mathcal{O}_{\mathfrak{p}}/\pi\mathcal{O}_{\mathfrak{p}} = \mathcal{O}_K/\mathfrak{p}$, một trường có $p^f$ phần tử. Cho $w_1, \dots, w_f \in \mathcal{O}_K$ cho một cơ sở của nó trên $\mathbb{F}_p$. Ta chứng tỏ rằng $ef$ tích $w_i\pi^j$ với $0 \leq j < e$ là một cơ sở của $\mathcal{O}_{\mathfrak{p}}$ trên $\mathbb{Z}_p$.

*Chúng sinh ra.* Mỗi $x \in \mathcal{O}_{\mathfrak{p}}$ là $\sum_i a_iw_i + \pi x'$ với $a_i \in \{0, \dots, p - 1\}$ và $x' \in \mathcal{O}_{\mathfrak{p}}$. Ta làm như vậy với $x'$, và cứ thế trong $e$ bước. Vì $\pi^e$ là $p$ nhân một phần tử khả nghịch, $x = y_0 + px_1$, trong đó $y_0$ là một tổ hợp của các tích với các hệ số trong $\{0, \dots, p - 1\}$. Ta lặp lại điều này với $x_1$ và được $x = y_0 + py_1 + p^2y_2 + \cdots$. Hệ số của mỗi tích là một khai triển $p$-adic, nên nó nằm trong $\mathbb{Z}_p$.

*Chúng độc lập.* Cho $s_j = \sum_i a_{ij}w_i$ với $a_{ij} \in \mathbb{Q}_p$, không phải tất cả bằng $0$ với $j$ này, và cho $m = \min_i v_p(a_{ij})$. Các hệ số của $p^{-m}s_j$ nằm trong $\mathbb{Z}_p$ và không cùng chia hết cho $p$. Vậy $p^{-m}s_j$ khả nghịch, và $v_{\mathfrak{p}}(s_j\pi^j) = em + j$. Với các $j$ khác nhau, các giá trị này khác nhau modulo $e$. Vậy một tổng các số hạng như vậy có đúng một số hạng lớn nhất, và theo @eq:padl-isosceles, nó khác $0$.

*Trường và bao đóng nguyên.* Mỗi $x \in K_{\mathfrak{p}}$ là $p^{-k}$ nhân một phần tử của $\mathcal{O}_{\mathfrak{p}}$ với một $k$ nào đó. Vậy các tích là một cơ sở của $K_{\mathfrak{p}}$ trên $\mathbb{Q}_p$. Các phần tử của $\mathcal{O}_{\mathfrak{p}}$ nguyên trên $\mathbb{Z}_p$, vì môđun này hữu hạn sinh. Ngược lại, cho $x^k = c_{k - 1}x^{k - 1} + \dots + c_0$ với $c_i \in \mathbb{Z}_p$. Nếu $\lvert x \rvert_{\mathfrak{p}} > 1$ thì vế trái lớn hơn mỗi số hạng ở vế phải. Vậy $\lvert x \rvert_{\mathfrak{p}} \leq 1$.
:::

## Các nhân tử trên $\mathbb{Q}_p$

Định lý Kummer-Dedekind phân tích một đa thức modulo $p$, và nó bỏ qua các số nguyên tố chia hết chỉ số. Trên $\mathbb{Q}_p$ không có ngoại lệ nào.

::: theorem thm:padl-factors (Các nguyên tố là các nhân tử) {lean="none: chứng minh dùng công thức cho bậc địa phương, mà Mathlib không có"}
Cho $K = \mathbb{Q}(a)$, cho $h(x)$ là đa thức tối tiểu của $a$ trên $\mathbb{Q}$, và cho $p$ là một số nguyên tố. Với mỗi nguyên tố $\mathfrak{p}$ của $K$ trên $p$, cho $h_{\mathfrak{p}}(x)$ là đa thức tối tiểu của $a \in K_{\mathfrak{p}}$ trên $\mathbb{Q}_p$. Khi đó
$$ h(x) = \prod_{\mathfrak{p} \mid p} h_{\mathfrak{p}}(x) . $$ {#eq:padl-factors}
Các nhân tử khác nhau và bất khả quy, và $h_{\mathfrak{p}}(x)$ có bậc $e(\mathfrak{p}/p)f(\mathfrak{p}/p)$.
:::

::: proof
Cơ sở $w_i\pi^j$ nằm trong $K = \mathbb{Q}(a)$. Vậy $K_{\mathfrak{p}} = \mathbb{Q}_p(a)$, và bậc của $h_{\mathfrak{p}}(x)$ là $ef$. Vì $h(a) = 0$, $h_{\mathfrak{p}}(x)$ chia hết $h(x)$.

Giả sử $h_{\mathfrak{p}}(x) = h_{\mathfrak{q}}(x)$ với hai nguyên tố. Khi đó một đẳng cấu $K_{\mathfrak{p}} \to K_{\mathfrak{q}}$ trên $\mathbb{Q}_p$ đưa $a$ tới $a$. Nó là ánh xạ đồng nhất trên $K$, và nó đưa $\mathcal{O}_{\mathfrak{p}}$ tới $\mathcal{O}_{\mathfrak{q}}$, vì cả hai là bao đóng nguyên của $\mathbb{Z}_p$. Theo @prop:dede-crt, có $x \in \mathcal{O}_K$ với $x \equiv 1 \pmod{\mathfrak{p}}$ và $x \in \mathfrak{q}$. Khi đó $1/x$ nằm trong $\mathcal{O}_{\mathfrak{p}}$ và không nằm trong $\mathcal{O}_{\mathfrak{q}}$, một mâu thuẫn.

Vậy các $h_{\mathfrak{p}}(x)$ là các nhân tử bất khả quy khác nhau của $h(x)$. Tổng các bậc của chúng là $\sum ef = n$ theo @thm:ramk-fundamental, và đây là bậc của $h(x)$.
:::

::: example ex:padl-factors (Hai trường bậc ba)
- Cho $h(x) = x^3 - 2$ và $p = 5$. Modulo $5$, số $3$ là một nghiệm và $h'(3) = 27$ khả nghịch. Vậy có một nghiệm $\xi \in \mathbb{Z}_5$, với các chữ số $3, 0, 2, 2, \dots$, và $h(x) = (x - \xi)(x^2 + \xi x + \xi^2)$. Nhân tử thứ hai có biệt thức $-3\xi^2$, và $-3 \equiv 2$ không phải một bình phương modulo $5$. Vậy các bậc là $1$ và $2$, như với các nguyên tố trên $5$ trong @ex:ramk-cbrt2.
- Trường của Dedekind, trong đó $2$ phân rã hoàn toàn, có $h(x) = x^3 - x^2 - 2x - 8$ và một chỉ số chẵn với mọi phần tử sinh (@prop:ramk-no-power-basis). Modulo $2$, ta có $h(x) \equiv x^2(x + 1)$, và điều này không cho thấy các nguyên tố. Với $a = 4, 6, 7$, ta có $\lvert h(a) \rvert_2 < \lvert h'(a) \rvert_2^2$. Vậy @thm:padl-hensel cho ba nghiệm trong $\mathbb{Z}_2$, đồng dư với $20, 22, 23$ modulo $32$.
:::

## Mọi chỗ

Một phép nhúng $\sigma \colon K \to \mathbb{C}$ cho giá trị tuyệt đối $\lvert \sigma(x) \rvert$, và phép nhúng liên hợp cho cùng giá trị tuyệt đối đó. Với công thức tích, ta đặt $\lvert x \rvert_\sigma = \lvert \sigma(x) \rvert$ với $\sigma$ thực và $\lvert x \rvert_\sigma = \lvert \sigma(x) \rvert^2$ với phép nhúng phức. Bình phương này không phải một giá trị tuyệt đối (@pit:padl-square), nhưng nó đếm cả hai phép nhúng liên hợp.

::: theorem thm:padl-places (Các chỗ của $K$ và công thức tích) {lean="none: thư viện này có công thức tích, nhưng chưa có danh sách tất cả các chỗ"}
1. Mỗi giá trị tuyệt đối không tầm thường trên $K$ tương đương với $\lvert x \rvert_{\mathfrak{p}}$ với một nguyên tố $\mathfrak{p}$, hoặc với $\lvert \sigma(x) \rvert$ với một phép nhúng $\sigma$, duy nhất sai khác phép lấy liên hợp.
2. Cho $x \in K^\times$. Khi đó $\lvert x \rvert_v = 1$ với mọi chỗ $v$ trừ hữu hạn chỗ, và $\prod_v \lvert x \rvert_v = 1$. Ở đây $v$ chạy qua các nguyên tố và qua các phép nhúng sai khác phép lấy liên hợp.
:::

::: proof
1. *Trường hợp phi Archimedes.* Cho $\lVert x \rVert$ là giá trị tuyệt đối đó. Ta có $\lVert x \rVert \leq 1$ với $x \in \mathcal{O}_K$, như với bao đóng nguyên trong @thm:padl-local-degree. Vậy $\mathfrak{p} = \{x \in \mathcal{O}_K : \lVert x \rVert < 1\}$ là một iđêan nguyên tố. Nó khác $0$, vì giá trị tuyệt đối không tầm thường. Nếu $v_{\mathfrak{p}}(x) = 0$ thì $x = a/s$ với $a, s \in \mathcal{O}_K \setminus \mathfrak{p}$, và $\lVert x \rVert = 1$. Vậy $\lVert x \rVert = \lVert \pi \rVert^{v_{\mathfrak{p}}(x)}$ với mọi $x \in K^\times$, một lũy thừa của $\lvert x \rvert_{\mathfrak{p}}$. Giá trị tuyệt đối xác định $\mathfrak{p}$.

    *Trường hợp Archimedes.* Theo @prop:padl-nonarchimedean, một số nguyên nào đó có $\lVert m \rVert > 1$. Vậy $\lVert x \rVert = \lvert x \rvert_\infty^s$ trên $\mathbb{Q}$ theo @thm:padl-ostrowski. Bổ sung đầy đủ của $K$ chứa bao đóng $\mathbb{R}$ của $\mathbb{Q}$. Cho $K = \mathbb{Q}(a)$. Trường $\mathbb{R}(a)$ là đại số trên $\mathbb{R}$, nên ta có thể đồng nhất nó với $\mathbb{R}$ hoặc $\mathbb{C}$, và điều này cho một phép nhúng $\sigma$ của $K$. Cho $z \in \mathbb{R}(a)$ với $\lvert z \rvert = 1$. Mỗi lũy thừa là $z^k = u + iv$ với $\lvert u \rvert, \lvert v \rvert \leq 1$, và $\lVert i \rVert = 1$. Vậy $\lVert z \rVert^k \leq 2$ với mọi $k \in \mathbb{Z}$, và $\lVert z \rVert = 1$. Một $z \neq 0$ tổng quát là $\lvert z \rvert$ nhân một số như vậy. Do đó $\lVert x \rVert = \lvert \sigma(x) \rvert^s$ trên $K$.

    *Tính duy nhất.* Cho $\lvert \sigma(x) \rvert = \lvert \tau(x) \rvert^s$ với mọi $x \in K$. Với $x = 2$, ta được $s = 1$. Ta so sánh $\lvert \sigma(a + 1) \rvert^2$ và $\lvert \tau(a + 1) \rvert^2$ và thấy rằng $\sigma(a)$ và $\tau(a)$ có cùng phần thực. Vậy chúng bằng nhau hoặc liên hợp với nhau.
2. Chỉ cần lấy $x \in \mathcal{O}_K$, vì mỗi phần tử của $K^\times$ là thương của các phần tử như vậy. Chỉ các nguyên tố chia hết $(x)$ mới có $\lvert x \rvert_{\mathfrak{p}} \neq 1$. Chuẩn của iđêan có tính nhân (@thm:idfn-norm-multiplicative). Vậy tích trên mọi nguyên tố là $1/\operatorname{N}(x\mathcal{O}_K)$, và đây là $1/\lvert \operatorname{N}(x) \rvert$ theo @prop:idfn-norm-principal. Tích trên các phép nhúng là $\lvert \operatorname{N}(x) \rvert$ theo @prop:nrmd-embeddings.
:::

Vậy các chỗ của $K$ nằm trên các chỗ của $\mathbb{Q}$, và trên mỗi chỗ đó, các bậc địa phương có tổng $n$ (@fig:padl-places). Với $\infty$, đây là $r_1 + 2r_2 = n$ với $r_1$ phép nhúng thực và $r_2$ cặp phép nhúng phức.

::: figure fig:padl-places {fig=t2-padl-places width=0.95}
Các chỗ của $\mathbb{Q}(\sqrt[3]2)$ trên các chỗ $2, 3, 5, 7, 31, \infty$ của $\mathbb{Q}$. Mỗi hộp có bề rộng là bậc địa phương, nên mọi cột có bề rộng $3$.
:::

::: check chk:padl-places
1. Cho $K = \mathbb{Q}(i)$ và $x = 2 + i$. Tìm mọi chỗ với $\lvert x \rvert_v \neq 1$, và kiểm tra công thức tích.
2. $x^2 + 1$ có bao nhiêu nhân tử trên $\mathbb{Q}_2$, $\mathbb{Q}_3$, $\mathbb{Q}_5$?
3. Các nhân tử bất khả quy của $x^4 + 1$ trên $\mathbb{Q}_3$ và trên $\mathbb{Q}_{17}$ có những bậc nào?
:::

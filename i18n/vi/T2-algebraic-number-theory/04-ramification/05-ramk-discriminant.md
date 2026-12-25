---
title: "Những số nguyên tố nào phân nhánh"
source: content/T2-algebraic-number-theory/04-ramification/05-ramk-discriminant.md
source_hash: "daa3286c"
translator: agent
reviewed_by: ""
---

Trong các ví dụ của ta, ít số nguyên tố phân nhánh: $2$ và $5$ trong $\mathbb{Q}(\sqrt{-5})$, $2$ và $3$ trong $\mathbb{Q}(\sqrt[3]{2})$, và $5$ trong $\mathbb{Q}(\zeta_5)$. Biệt thức của các trường này là $-20$, $-108$ và $125$. Trong mục này ta chứng minh rằng các số nguyên tố phân nhánh là các ước của biệt thức. Lý do là $d_K$ modulo $p$ là biệt thức của vành hữu hạn $\mathcal{O}_K/p\mathcal{O}_K$, và vành này biết một nhân tử nguyên tố có lặp lại hay không.

## Dạng vết modulo một số nguyên tố

Cho $\omega_1, \dots, \omega_n$ là một cơ sở nguyên của $K$, và cho $V = \mathcal{O}_K/p\mathcal{O}_K$. Các lớp $\bar\omega_i$ là một cơ sở của $V$ trên $\mathbb{F}_p$. Với $x \in V$, cho $\operatorname{Tr}_V(x)$ là vết của ánh xạ tuyến tính $y \mapsto xy$ của $V$. Nếu $\alpha \in \mathcal{O}_K$ có lớp $x$ thì ma trận của phép nhân với $x$ là rút gọn của ma trận của phép nhân với $\alpha$. Vậy $\operatorname{Tr}_V(x)$ là lớp của $\operatorname{Tr}(\alpha)$ modulo $p$, và
$$ d_K \equiv \det\bigl(\operatorname{Tr}_V(\bar\omega_i\bar\omega_j)\bigr) \pmod p . $$ {#eq:ramk-disc-mod-p}
Vế phải khác $0$ khi và chỉ khi dạng song tuyến tính $(x, y) \mapsto \operatorname{Tr}_V(xy)$ trên $V$ không suy biến, tức là khi không có $x \neq 0$ nào thỏa $\operatorname{Tr}_V(xy) = 0$ với mọi $y$.

::: theorem thm:ramk-discriminant (Định lý biệt thức của Dedekind)
Một số nguyên tố $p$ phân nhánh trong $K$ khi và chỉ khi $p$ chia hết $d_K$. Vậy chỉ có hữu hạn số nguyên tố phân nhánh trong $K$.
:::

::: proof
Cho $p\mathcal{O}_K = \mathfrak{p}_1^{e_1} \cdots \mathfrak{p}_g^{e_g}$.

Trước hết giả sử có $e_i$ ít nhất là $2$. Khi đó iđêan $\mathfrak{p}_1 \cdots \mathfrak{p}_g$ thực sự lớn hơn $p\mathcal{O}_K$. Vậy có $x \neq 0$ trong $V$ là lớp của một phần tử của $\mathfrak{p}_1 \cdots \mathfrak{p}_g$. Với $m = \max e_i$ ta có $x^m = 0$. Với mọi $y \in V$ cũng có $(xy)^m = 0$, nên phép nhân với $xy$ là một ánh xạ lũy linh, và vết của nó là $0$. Do đó dạng suy biến, và $p \mid d_K$.

Bây giờ cho mọi $e_i$ là $1$. Theo định lý phần dư Trung Hoa, $V$ là tích của các trường $V_i = \mathcal{O}_K/\mathfrak{p}_i$. Phép nhân với $x = (x_1, \dots, x_g)$ tác động riêng trên từng nhân tử, nên
$$ \operatorname{Tr}_V(x) = \sum_{i=1}^{g} \operatorname{Tr}_{V_i/\mathbb{F}_p}(x_i) . $$ {#eq:ramk-trace-sum}
Trong một cơ sở của $V$ gồm các cơ sở của các nhân tử, ma trận của dạng có các khối dọc đường chéo, mỗi $V_i$ một khối. Một mở rộng hữu hạn của trường hữu hạn $\mathbb{F}_p$ là tách được, nên định thức của mỗi khối khác $0$ (A7, @lem:intx-trace-form). Vậy dạng không suy biến, và $p$ không chia hết $d_K$. Câu cuối của định lý suy ra từ $d_K \neq 0$.
:::

::: lean thm:ramk-discriminant
:::

::: example ex:ramk-ramified (Đọc biệt thức)
- Trường bậc ba của Dedekind có $d_K = -503$, và $503$ là số nguyên tố. Vậy $503$ là số nguyên tố phân nhánh duy nhất của nó. Biệt thức của đa thức $x^3 - x^2 - 2x - 8$ là $-2012$, và ước $2$ của nó không phân nhánh. Chỉ số của $a$ nguyên tố cùng nhau với $503$, và modulo $503$ đa thức là $(x - 354)^2(x - 299)$. Vậy có hai nguyên tố trên $503$, một với $e = 2$ và một với $e = 1$, cả hai với $f = 1$.
- Trong $\mathbb{Q}(\zeta_p)$ với một số nguyên tố lẻ $p$, biệt thức là $\pm p^{p-2}$ theo @eq:nrmd-cyclotomic. Vậy $p$ là số nguyên tố phân nhánh duy nhất. Như với $p = 5$, $\Phi_p(x) \equiv (x - 1)^{p-1}$ modulo $p$, nên $p$ phân nhánh hoàn toàn. Các số $(1 - \zeta_p^i)/(1 - \zeta_p)$ là các phần tử khả nghịch với $1 \leq i < p$ (so sánh với @exr:nrmd-one-minus-zeta), và $p = \Phi_p(1)$ là tích của các $1 - \zeta_p^i$. Vậy $(p) = (1 - \zeta_p)^{p-1}$.
- Với $d$ không có ước chính phương, các số nguyên tố phân nhánh của $\mathbb{Q}(\sqrt d)$ là các ước của $d$, và cả $2$ khi $d \equiv 3 \pmod 4$. Điều này khớp với @prop:ramk-quadratic.
:::

Thường thì ta không biết $d_K$ mà chỉ biết đa thức $f(x)$ của một phần tử sinh $a$. Theo @thm:nrmd-index, $\operatorname{disc} f = [\mathcal{O}_K : \mathbb{Z}[a]]^2\, d_K$. Vậy một số nguyên tố không chia hết $\operatorname{disc} f$ thì không phân nhánh, và nó cũng không chia hết chỉ số. Một số nguyên tố chia hết $\operatorname{disc} f$ đúng một lần thì phân nhánh. Chỉ những số nguyên tố có bình phương chia hết $\operatorname{disc} f$ mới cần thêm công sức.

Có trường nào khác $\mathbb{Q}$ mà trong đó không số nguyên tố nào phân nhánh hay không? Theo định lý, đây là câu hỏi về một trường với $d_K = \pm 1$. Chương 5 chứng minh bằng hình học của các số rằng không có trường nào như thế. Trên một trường cơ sở lớn hơn thì các mở rộng như vậy tồn tại: $\mathbb{Q}(\sqrt{-5}, i)$ là một mở rộng bậc $2$ của $\mathbb{Q}(\sqrt{-5})$ trong đó mọi nguyên tố đều không phân nhánh (@exr:ramk-unramified). Iđêan sai phân của một mở rộng, trong mục tiếp theo, cho thấy ngay điều này.

::: check chk:ramk-discriminant
1. Trường của một nghiệm của $x^3 - x - 1$ có biệt thức $-23$. Những số nguyên tố nào phân nhánh? Phân tích đa thức modulo $23$, và cho biết $e$ và $f$ với mỗi nguyên tố trên $23$.
2. Đa thức $x^4 - x - 1$ có biệt thức $-283$. Những số nguyên tố nào phân nhánh trong trường của một nghiệm?
3. Những số nguyên tố nào phân nhánh trong $\mathbb{Q}(\sqrt{21})$, và những số nào trong $\mathbb{Q}(\sqrt{15})$?
:::

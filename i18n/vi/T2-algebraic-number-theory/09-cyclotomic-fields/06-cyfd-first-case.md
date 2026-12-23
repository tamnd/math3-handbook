---
title: "Trường hợp thứ nhất của định lý lớn Fermat"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/06-cyfd-first-case.md
source_hash: "9ae42891"
translator: agent
reviewed_by: ""
---

Bây giờ ta có mọi thứ cho chứng minh năm 1847 ở dạng đúng của nó. Ta phát biểu định lý, chứng minh một bổ đề về các iđêan, rồi làm phép tính modulo $p$.

## Phát biểu

Với một số nguyên tố lẻ $p$, người ta chia định lý lớn Fermat thành hai phần. Ta gọi khẳng định $x^p + y^p = z^p$ không có nghiệm nguyên nào với $p \nmid xyz$ là **trường hợp thứ nhất của định lý lớn Fermat**. Trường hợp thứ hai nói về các nghiệm mà trong đó $p$ chia hết $xyz$ và $xyz \neq 0$.

Với $p$ nhỏ, ta có thể thử một đồng dư. Một lập phương là $0$ hoặc $\pm1$ modulo $9$. Nếu $3 \nmid xyz$ thì $x^3 + y^3$ là $0$ hoặc $\pm2$ modulo $9$, và $z^3$ là $\pm1$. Vậy trường hợp thứ nhất đúng với $p = 3$. Tương tự, một lũy thừa bậc năm là $0$, $\pm1$ hoặc $\pm7$ modulo $25$. Nếu $5 \nmid xyz$ thì $x^5 + y^5$ là $0$, $\pm2$, $\pm6$, $\pm8$ hoặc $\pm14$, và không số nào trong đó là $\pm1$ hay $\pm7$ modulo $25$. Nhưng với $p = 7$, đồng dư modulo $49$ có nghiệm (@exr:cyfd-forty-nine). Vậy ta cần một ý tưởng tốt hơn.

::: theorem thm:cyfd-first-case (Kummer: trường hợp thứ nhất cho một số nguyên tố chính quy) {lean="none: trường hợp thứ nhất của Fermat cho các số nguyên tố chính quy là một lập luận dài với bổ đề Kummer về đơn vị, mà Mathlib không có"}
Cho $p$ là một số nguyên tố chính quy. Khi đó không có các số nguyên $x, y, z$ với $x^p + y^p = z^p$ và $p \nmid xyz$.
:::

## Các iđêan nguyên tố cùng nhau

::: lemma lem:cyfd-coprime (Các nhân tử nguyên tố cùng nhau) {lean="none: tính nguyên tố cùng nhau của các iđêan sinh bởi x cộng một lũy thừa của căn của đơn vị nhân y cần số học iđêan trong vành các số nguyên chia đường tròn, một chứng minh dài mà Mathlib không có"}
Cho $x$ và $y$ là các số nguyên nguyên tố cùng nhau với $p \nmid x + y$. Khi đó các iđêan $(x + \zeta^i y)$ với $0 \leq i < p$ đôi một nguyên tố cùng nhau trong $\mathbb{Z}[\zeta]$.
:::

::: proof
Giả sử một nguyên tố $\mathfrak{q}$ chứa $x + \zeta^i y$ và $x + \zeta^j y$ với $0 \leq i < j < p$. Khi đó nó chứa hiệu $\zeta^i(1 - \zeta^{j-i})y$. Số $1 - \zeta^{j-i}$ là một đơn vị nhân $\lambda$ theo @eq:cyfd-ratio. Vậy $\lambda y \in \mathfrak{q}$. Tương tự $\zeta^j(x + \zeta^i y) - \zeta^i(x + \zeta^j y)$ cho $\lambda x \in \mathfrak{q}$.

Nếu $\lambda \notin \mathfrak{q}$ thì $x, y \in \mathfrak{q}$, và $1 \in \mathfrak{q}$ vì $x$ và $y$ nguyên tố cùng nhau. Điều này sai. Nếu $\lambda \in \mathfrak{q}$ thì $\zeta^i \equiv 1 \pmod{\mathfrak{q}}$, nên $x + y \in \mathfrak{q}$. Ngoài ra $\mathfrak{q} \cap \mathbb{Z} = p\mathbb{Z}$, vì $\lambda$ chia hết $p$. Vậy $p \mid x + y$, trái với giả thiết.
:::

## Chứng minh

::: proof (Chứng minh của @thm:cyfd-first-case)
Với $p = 3$, ta có đồng dư modulo $9$. Cho $p \geq 5$, và giả sử có một nghiệm.

*Bước 1. Một phương trình đối xứng.* Thay $z$ bởi $-z$. Khi đó $x^p + y^p + z^p = 0$ với $p \nmid xyz$, và $x$, $y$ và $z$ có vai trò như nhau. Nếu một số nguyên tố chia hết hai trong các số thì nó chia hết số thứ ba, và ta chia cả ba cho nó. Vậy ta có thể giả sử chúng đôi một nguyên tố cùng nhau. Theo định lý nhỏ Fermat, $x + y + z \equiv 0 \pmod p$. Nếu $x \equiv y \equiv z \pmod p$ thì $3x \equiv 0$, điều này sai vì $p \geq 5$ và $p \nmid x$. Vậy hai trong các số khác nhau modulo $p$, và ta gọi chúng là $x$ và $y$. Bây giờ
$$ x \not\equiv y \pmod p , \qquad p \nmid x + y , $$ {#eq:cyfd-choice}
vì $x + y \equiv -z$.

*Bước 2. Các iđêan.* Theo @eq:cyfd-factor
$$ \prod_{i=0}^{p-1}(x + \zeta^i y) = (-z)^p . $$
Các nhân tử đôi một nguyên tố cùng nhau theo @lem:cyfd-coprime. Vậy mỗi iđêan $(x + \zeta^i y)$ là một lũy thừa bậc $p$ (@prop:idfn-product-power). Nói riêng $(x + \zeta y) = \mathfrak{a}^p$.

*Bước 3. Trở lại các số.* Iđêan $\mathfrak{a}^p$ là iđêan chính và $p$ chính quy. Theo @lem:cyfd-regular, $\mathfrak{a} = (\alpha)$ với $\alpha \in \mathbb{Z}[\zeta]$. Vậy $x + \zeta y = u\alpha^p$ với một đơn vị $u$.

*Bước 4. Đơn vị biến mất.* Theo @cor:cyfd-units-integer, có một số nguyên $k$ với
$$ x + \zeta y - \zeta^k x - \zeta^{k-1}y \equiv 0 \pmod p . $$ {#eq:cyfd-four-terms}

*Bước 5. Mâu thuẫn.* Ta có thể lấy $0 \leq k < p$. Ta so sánh bốn số mũ $0$, $1$, $k$, $k - 1$ modulo $p$.

- Nếu $k = 0$ thì các số hạng có $x$ triệt tiêu nhau, và $(\zeta - \zeta^{-1})y$ chia hết cho $p$. Các số mũ $1$ và $-1$ khác nhau modulo $p$. Theo @lem:cyfd-basis, $p \mid y$.
- Nếu $k = 1$ thì đồng dư là $(x - y)(1 - \zeta) \equiv 0$. Theo @lem:cyfd-basis, $p \mid x - y$, trái với @eq:cyfd-choice.
- Nếu $k = 2$ thì các số hạng có $y$ triệt tiêu nhau, và $x(1 - \zeta^2) \equiv 0$. Vậy $p \mid x$.
- Nếu $3 \leq k \leq p - 1$ thì $0$, $1$, $k - 1$ và $k$ là bốn số mũ khác nhau. Có $p \geq 5$ lũy thừa của $\zeta$, nên một lũy thừa có hệ số $0$, và @lem:cyfd-basis áp dụng được. Vậy $p \mid x$.

Mỗi trường hợp mâu thuẫn với $p \nmid xyz$ hoặc $x \not\equiv y$.
:::

@fig:cyfd-proof cho thấy các bước và chỗ dùng của mỗi giả thiết.

::: figure fig:cyfd-proof {fig=t2-cyfd-proof width=0.95}
Các bước của chứng minh trường hợp thứ nhất. Nhãn trên một mũi tên là sự kiện mà bước đó dùng. Giả thiết $p$ chính quy chỉ được dùng một lần, giữa iđêan và số.
:::

::: example ex:cyfd-first-case-five (Chứng minh với $p = 5$)
Với $p = 5$, Bước 5 dùng hết chỗ trống đang có. Trường hợp $k = 3$ có các số mũ $0, 1, 2, 3$, và trường hợp $k = 4$ có $0, 1, 3, 4$. Trong mỗi trường hợp, thiếu đúng một lũy thừa của $\zeta$. Với $p = 3$, không có chỗ cho bốn số mũ, và tổng $1 + \zeta + \zeta^2 = 0$ phá hỏng lập luận. Đồng dư modulo $9$ thay thế nó.
:::

::: pitfall pit:cyfd-choice (Trường hợp $x \equiv y$)
Trường hợp $k = 1$ chỉ cho $x \equiv y \pmod p$. Tự nó, đây không phải một mâu thuẫn. Ta phải chọn tên của ba số trước khi phân tích, như trong Bước 1. Nếu bắt đầu với $x^p + y^p = z^p$ và không đổi dấu của $z$ thì tính đối xứng của ba số bị che đi, và ta có thể bỏ sót trường hợp này.
:::

## Chứng minh này xử lý được gì

Các số nguyên tố chính quy dưới $100$ là mọi số nguyên tố lẻ trừ $37$, $59$ và $67$, như Mục 8 cho thấy. Vậy định lý giải quyết trường hợp thứ nhất cho $21$ số mũ dưới $100$. Với một số nguyên tố không chính quy, chứng minh dừng ở Bước 3 và chỉ ở đó. Ta vẫn có thể dùng những thông tin yếu hơn về lớp của $\mathfrak{a}$. Lớp này không tùy ý, vì nó đến từ một phương trình đặc biệt, và phần lớn lý thuyết sau này nghiên cứu các lớp như vậy.

::: check chk:cyfd-first-case
1. Vì sao một đồng dư modulo $p$ không đủ để chứng minh trường hợp thứ nhất với bất kỳ $p$ nào?
2. Chứng minh dùng $p \nmid xyz$ trong những bước nào?
3. Cho $p = 5$, $x = 1$, $y = 1$. Ước chung của các số $x + \zeta^i y$ là gì? Làm như vậy với $x = 2$, $y = 3$.
:::

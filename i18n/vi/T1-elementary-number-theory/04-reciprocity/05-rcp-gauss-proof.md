---
title: Chứng minh bằng tổng Gauss
source: content/T1-elementary-number-theory/04-reciprocity/05-rcp-gauss-proof.md
source_hash: "1047228c"
translator: agent
reviewed_by: ""
---

Cho $p$ và $q$ là hai số nguyên tố lẻ phân biệt. Tổng Gauss $g$ là một căn bậc hai của $p^* = \left(\frac{-1}{p}\right) p$. Ta nâng nó lên lũy thừa $q$ theo hai cách. Một mặt, $g^q = g \cdot (p^*)^{(q-1)/2}$, và $(p^*)^{(q-1)/2} \equiv \left(\frac{p^*}{q}\right)$ theo tiêu chuẩn Euler. Mặt khác, lũy thừa bậc $q$ của một tổng bằng tổng các lũy thừa bậc $q$ modulo $q$, và điều này biến $g$ thành $\left(\frac{q}{p}\right) g$. So sánh hai vế cho ta luật. Để giữ mọi bước trong các số nguyên, ta làm việc với đa thức $G(x)$ thay cho số phức $g$.

## Lũy thừa modulo q

Hai đa thức có hệ số nguyên được gọi là đồng dư modulo $q$ nếu các hệ số của chúng đồng dư. Phép cộng và phép nhân giữ nguyên các đồng dư như vậy.

::: proposition prop:rcp-frobenius-sum (Lũy thừa bậc q của một tổng)
Cho $q$ là một số nguyên tố và $A(x)$ là một đa thức có hệ số nguyên. Khi đó $A(x)^q \equiv A(x^q) \pmod q$. Nói riêng, $G(x)^q \equiv G(x^q) \pmod q$ với $q$ lẻ.
:::

::: proof
Với hai đa thức, $(B + C)^q = \sum_{k} \binom{q}{k} B^k C^{q-k}$, và $q \mid \binom{q}{k}$ với $0 < k < q$. Vậy $(B + C)^q \equiv B^q + C^q \pmod q$, và theo quy nạp, lũy thừa bậc $q$ của một tổng các số hạng bằng tổng các lũy thừa bậc $q$ của chúng. Một số hạng $c x^a$ có $(c x^a)^q = c^q x^{aq}$, và $c^q \equiv c$ theo định lý Fermat nhỏ. Vậy $A(x)^q \equiv \sum c_a x^{aq} = A(x^q)$.
:::

## Đồng dư modulo q và đa thức chia đường tròn

Ta cần một đồng dư cho phép dùng cả hai quy tắc cùng lúc: hệ số modulo $q$, và $\Phi_p(x) = 0$. Viết $A \equiv B \pmod{q, \Phi_p}$ nếu $A - B = qU + \Phi_p V$ với các đa thức $U$, $V$ có hệ số nguyên. Quan hệ này cũng giữ nguyên phép cộng và phép nhân. Vì $\Phi_p$ chia hết $x^p - 1$, một đồng dư modulo $x^p - 1$ cũng đúng modulo $(q, \Phi_p)$, và một đồng dư modulo $q$ cũng vậy.

::: lemma lem:rcp-constant
Cho $c$ là một số nguyên với $c \equiv 0 \pmod{q, \Phi_p}$. Khi đó $q \mid c$.
:::

::: proof
Viết $c = qU + \Phi_p V$ và rút gọn mọi hệ số modulo $q$. Khi đó $\bar c = \bar\Phi_p \bar V$ dưới dạng đa thức có hệ số modulo $q$. Nếu $\bar V \neq 0$, hệ số cao nhất của nó nhân với hệ số cao nhất 1 của $\Phi_p$ không bằng $0$ modulo $q$, nên vế phải có bậc ít nhất là $p - 1 \geq 2$. Vế trái là một hằng số. Vậy $\bar V = 0$, và khi đó $\bar c = 0$, tức là $q \mid c$.
:::

## Chứng minh thứ hai

::: proof (Chứng minh thứ hai của luật thuận nghịch bậc hai)
Đặt $p^* = \left(\frac{-1}{p}\right) p$. Mọi đồng dư dưới đây đều modulo $(q, \Phi_p)$. Theo @thm:rcp-gauss-sum-square, $G(x)^2 \equiv p^*$. Vậy
$$
G(x)^q = G(x) \bigl(G(x)^2\bigr)^{(q-1)/2} \equiv (p^*)^{(q-1)/2} G(x).
$$
Theo @prop:rcp-frobenius-sum và @prop:rcp-shift với $b = q$,
$$
G(x)^q \equiv G(x^q) \equiv \left(\frac{q}{p}\right) G(x).
$$
Vậy $\bigl((p^*)^{(q-1)/2} - \left(\frac{q}{p}\right)\bigr) G(x) \equiv 0$. Nhân với $G(x)$ và dùng $G(x)^2 \equiv p^*$ thêm một lần nữa:
$$
\Bigl((p^*)^{(q-1)/2} - \left(\frac{q}{p}\right)\Bigr) p^* \equiv 0.
$$
Vế trái là một số nguyên, nên $q$ chia hết nó, theo @lem:rcp-constant. Vì $q \nmid p^*$, ta được $(p^*)^{(q-1)/2} \equiv \left(\frac{q}{p}\right) \pmod q$. Theo tiêu chuẩn Euler, vế trái $\equiv \left(\frac{p^*}{q}\right)$. Hai số $\pm 1$ đồng dư modulo $q \geq 3$ thì bằng nhau, nên $\left(\frac{q}{p}\right) = \left(\frac{p^*}{q}\right)$. Đây là dạng ngắn của luật trong @sec:rcp-statement, với vai trò của $p$ và $q$ đổi cho nhau.
:::

@fig:rcp-proof-map so sánh hai chứng minh. Chứng minh thứ nhất là sơ cấp, nhưng nó che đi lý do của luật. Chứng minh thứ hai cho thấy luật đến từ đâu: $\sqrt{p^*}$ nằm trong trường sinh bởi các căn của đơn vị cấp $p$. Phép nâng lên lũy thừa $q$ tác động lên trường đó theo hai cách, và hai cách phải cho cùng kết quả. Ý tưởng này mở rộng sang các luật thuận nghịch bậc ba và bậc cao hơn, và nó là điểm khởi đầu của lý thuyết số đại số.

::: figure fig:rcp-proof-map {fig=t1-rcp-proof-map width=0.95}
Hai chứng minh của luật thuận nghịch bậc hai. Hàng trên: bổ đề Gauss, bổ đề Eisenstein và phép đếm điểm nguyên trong một hình chữ nhật. Hàng dưới: tổng Gauss, bình phương $p^*$ của nó, lũy thừa bậc $q$ được tính theo hai cách, và phép so sánh với tiêu chuẩn Euler.
:::

::: check chk:rcp-gauss-proof
1. Hãy kiểm tra @prop:rcp-frobenius-sum với $A(x) = 1 + x$ và $q = 3$.
2. Trong chứng minh với $p = 3$ và $q = 5$, $p^*$ và $(p^*)^{(q-1)/2}$ modulo 5 bằng bao nhiêu? Chứng minh cho ký hiệu nào?
:::

---
title: "Từ Liouville đến Roth"
source: content/T8-diophantine-approximation/07-siegels-lemma/01-dsie-opening.md
source_hash: "ae7ccd3d"
translator: agent
reviewed_by: ""
---

Các phân số $\frac54$, $\frac{63}{50}$ và $\frac{635}{504}$ gần với $\sqrt[3]{2} = 1.259921\ldots$. Ta so sánh sai số với một lũy thừa của mẫu số. *Số mũ* của $p/q$ là số $\tau$ với $\lvert\sqrt[3]{2} - p/q\rvert = q^{-\tau}$.

| Phân số | Sai số | Số mũ |
| --- | --- | --- |
| $5/4$ | $9.921 \cdot 10^{-3}$ | $3.328$ |
| $63/50$ | $7.895 \cdot 10^{-5}$ | $2.415$ |
| $635/504$ | $4.150 \cdot 10^{-7}$ | $2.362$ |

Mỗi số vô tỉ có vô hạn phân số với số mũ lớn hơn $2$ (@prop:cfr-dirichlet). Số mũ có thể luôn vượt trên $2$ bao xa?

## Một câu hỏi và năm câu trả lời

Cho $\alpha$ là một số đại số thực bậc $n$. Với những $\tau$ nào thì
$$ \left\lvert\alpha - \frac pq\right\rvert < \frac1{q^\tau} $$ {#eq:dsie-tau}
chỉ có hữu hạn nghiệm? Trong chương này, một nghiệm là một phân số tối giản $p/q$ với $q \geq 1$. Một ước chung sẽ chỉ làm cho vế phải nhỏ hơn.

Ta cần hằng số của Liouville viết theo các hệ số, nên ta nhắc lại chứng minh của @thm:aclo-liouville. Với một đa thức $P$ có hệ số nguyên, gọi $H(P)$ là giá trị tuyệt đối lớn nhất của một hệ số. *Đa thức tối tiểu trên $\mathbb{Z}$* của $\alpha$ là đa thức nguyên bản bất khả quy $f \in \mathbb{Z}[x]$ với $f(\alpha) = 0$ và hệ số cao nhất dương.

::: proposition prop:dsie-liouville (Cận Liouville với hằng số của nó) {lean="none: Mathlib has Liouville.exists_pos_real_of_irrational_root, with a constant that is not explicit"}
Cho $\alpha$ là một số đại số thực bậc $n \geq 2$, với đa thức tối tiểu $f$ trên $\mathbb{Z}$. Khi đó, với mọi số nguyên $p$ và $q \geq 1$,
$$ \left\lvert\alpha - \frac pq\right\rvert \geq \frac{c(\alpha)}{q^n}, \qquad c(\alpha) = \frac1{n^2H(f)(1 + \lvert\alpha\rvert)^{n-1}} . $$ {#eq:dsie-liouville}
:::

::: proof
Vì $c(\alpha) \leq 1$, ta có thể giả sử $\lvert\alpha - p/q\rvert < 1$. Đa thức $f$ bất khả quy và có bậc ít nhất $2$, nên $f(p/q) \neq 0$. Số $q^nf(p/q)$ là một số nguyên, nên $\lvert f(p/q)\rvert \geq q^{-n}$. Theo định lý giá trị trung bình, $\lvert f(p/q)\rvert = \lvert\alpha - p/q\rvert\,\lvert f'(t)\rvert$ với một số $t$ nằm giữa $\alpha$ và $p/q$. Ở đây, $\lvert t\rvert \leq 1 + \lvert\alpha\rvert$, và mỗi hạng tử trong $n$ hạng tử của $f'(t)$ không quá $nH(f)(1 + \lvert\alpha\rvert)^{n-1}$.
:::

Nếu $\tau > n$, thì một nghiệm của @eq:dsie-tau có $q^{\tau - n} < 1/c(\alpha)$. Vậy chỉ có hữu hạn nghiệm, và ta có thể liệt kê chúng. Mỗi bước về sau hạ số mũ xuống bằng cách khai thác thêm cùng một ý tưởng. Danh sách sau cho điều kiện về $\tau$ để có hữu hạn nghiệm.

- Liouville 1844 [@liouville1844]: $\tau > n$.
- Thue 1909 [@thue1909]: $\tau > \frac n2 + 1$.
- Siegel 1921 [@siegel1921a]: $\tau > \min_s\bigl(\frac n{s+1} + s\bigr)$, trong đó $s$ chạy qua các số nguyên với $0 \leq s \leq n - 1$.
- Dyson 1947 [@dyson1947], và Gelfond [@gelfond1960]: $\tau > \sqrt{2n}$.
- Roth 1955 [@roth1955]: $\tau > 2$.

Với $n \geq 2$, số mũ của Roth là tốt nhất có thể, theo định lý Dirichlet. Chương này chứng minh định lý Thue, và Chương 8 chứng minh định lý Roth về xấp xỉ. @fig:dsie-exponents cho thấy năm số mũ với mỗi bậc.

::: example ex:dsie-five-exponents (Bậc 3 và bậc 7)
Với $n = 3$, số mũ của Liouville và số mũ của Thue là $3$ và $\frac52$. Giá trị nhỏ nhất của Siegel được lấy trên $3$, $\frac32 + 1$ và $1 + 2$, nên nó cũng là $\frac52$. Hai số mũ còn lại là $\sqrt6 = 2.449\ldots$ và $2$.

Với $n = 7$, Liouville có $7$ và Thue có $\frac92$. Giá trị nhỏ nhất của Siegel là $\frac73 + 2 = \frac{13}3 = 4.333\ldots$ tại $s = 2$. Tiếp theo là $\sqrt{14} = 3.741\ldots$ và $2$.
:::

## Một số mũ nhỏ hơn bậc giải được một phương trình

Ta được gì nếu với $\sqrt[3]{2}$, số $3$ giảm xuống $2.9$? Cho $m \neq 0$ là một số nguyên, và ta tìm các số nguyên với
$$ x^3 - 2y^3 = m . $$ {#eq:dsie-cubic}
Đặt $\alpha = \sqrt[3]{2}$. Vế trái là $(x - \alpha y)(x^2 + \alpha xy + \alpha^2y^2)$, và nhân tử thứ hai ít nhất bằng $\frac34\alpha^2y^2 > y^2$. Vậy một nghiệm với $y > 0$ có
$$ \left\lvert\alpha - \frac xy\right\rvert < \frac{\lvert m\rvert}{y^3} . $$ {#eq:dsie-near-asymptote}
Cận Liouville không loại trừ điều này. Nhưng hãy xét một số $\tau < 3$. Ngay khi $y^{3 - \tau} \geq \lvert m\rvert$, phân số $x/y$ là một nghiệm của @eq:dsie-tau. Vì vậy, mỗi số mũ nhỏ hơn bậc cho một định lý về phương trình (@exr:dsie-cubic). @fig:dsie-curve cho thấy đường cong ở gần đường tiệm cận của nó.

::: figure fig:dsie-curve {fig=t8-dsie-curve width=0.85}
Đường cong $x^3 - 2y^3 = 1$ và đường tiệm cận $x = \sqrt[3]{2}\,y$ của nó, vẽ bằng nét đứt. Các điểm đặc là $(1, 0)$ và $(-1, -1)$, chúng nằm trên đường cong. Các điểm rỗng $(4, 3)$ và $(5, 4)$ ở gần đường cong, và tại đó $x^3 - 2y^3$ bằng $10$ và $-3$.
:::

## Kế hoạch của Thue

Chứng minh của Liouville lấy giá trị của một đa thức tại một phân số. Một đa thức một biến tốt hơn cũng không giúp được gì. Nếu $P \in \mathbb{Z}[x]$ có không điểm cấp $m$ tại $\alpha$, thì $f^m$ là ước của $P$. Vậy $P(p/q)$ có cỡ $\lvert\alpha - p/q\rvert^m$, với mẫu số $q^{\deg P}$ và $\deg P \geq nm$, và ta lại trở về số mũ $n$.

Thue lấy một đa thức hai biến $P(x, y)$ và hai phân số tốt $p_1/q_1$ và $p_2/q_2$. Chứng minh có bốn bước của @sec:dliu-hermite.

1. *Hàm phụ trợ.* Một đa thức $P(x, y) = P_0(x) - yP_1(x)$ với các hệ số nguyên nhỏ, sao cho $P(x, \alpha)$ có không điểm cấp cao tại $\alpha$.
2. *Nó nhỏ* tại điểm $(p_1/q_1, p_2/q_2)$ gần $(\alpha, \alpha)$.
3. *Nó khác không*, hoặc một đạo hàm cấp thấp theo $x$ khác không tại đó.
4. *Cận dưới.* Một phân số khác không với mẫu số đã biết không thể quá nhỏ.

Một đa thức được dựng cho một chứng minh như vậy gọi là một **đa thức phụ trợ**. Bổ đề Siegel chứng minh rằng nó tồn tại, và chặn các hệ số của nó. Cái lợi đến từ biến thứ hai: bậc theo $x$ là khoảng $\frac n2m$ chứ không phải $nm$, vì $P_0$ và $P_1$ cộng lại có số hệ số gấp đôi.

@sec:dsie-siegel xét bổ đề Siegel kỹ hơn. Chứng minh của định lý Thue không cần đến mục đó, và ở đó @lem:dgsc-siegel là đủ.

::: check chk:dsie-opening
1. Tính số mũ của phân số $\frac{29}{23}$ đối với $\sqrt[3]{2}$ đến hai chữ số thập phân.
2. Cho $n = 9$. Số $s$ nào cho giá trị nhỏ nhất của Siegel, và năm số mũ là gì?
3. Định lý Liouville với $\tau > n$ cho một danh sách mọi nghiệm của @eq:dsie-tau. Bạn cần số nào để có danh sách này?
:::

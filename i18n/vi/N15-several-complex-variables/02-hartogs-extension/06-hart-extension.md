---
title: "Định lý Hartogs về các lỗ compact"
source: content/N15-several-complex-variables/02-hartogs-extension/06-hart-extension.md
source_hash: "5aee7277"
translator: agent
reviewed_by: ""
---

Trong Mục 2.2, lỗ là một điểm, hoặc là một hình cầu trong một hình cầu. Bây giờ lỗ là một tập compact $K$ bất kỳ trong một tập mở $\Omega$. Ta không cần họ đường tròn nào. Thay vào đó, ta dùng phương trình.

::: theorem thm:hart-extension (Định lý thác triển Hartogs) {lean="none: thư viện không có định lý này"}
Cho $n \ge 2$, cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, và cho $K \subset \Omega$ là một tập compact, có thể rỗng, sao cho $\Omega \setminus K$ liên thông và khác rỗng. Khi đó mỗi $f \in \mathcal{O}(\Omega \setminus K)$ có đúng một thác triển $F \in \mathcal{O}(\Omega)$.
:::

Đây là **định lý thác triển Hartogs**. Trước khi đọc chứng minh, hãy xem ý tưởng trong @fig:hart-cutoff. Nhân $f$ với một hàm trơn bằng 0 ở gần $K$ và bằng 1 ở xa $K$. Tích này xác định và trơn trên toàn bộ $\Omega$, và bằng $f$ ở xa $K$. Tích không chỉnh hình, nhưng sai số $\bar\partial$ của tích có giá compact. @thm:hart-compact khử sai số này và không thay đổi gì ở gần biên ngoài.

::: figure fig:hart-cutoff {fig=n15-hart-cutoff width=0.7}
Các tập trong chứng minh. Tập $K$ là tập tối màu, và tập được tô màu quanh $K$ là giá của $\chi$. Dạng $f \bar\partial \chi$ chỉ có thể khác 0 trong phần nằm giữa hai đường cong, nơi có thể có $0 < \chi < 1$. Trong phần sáng của $\Omega$ ở ngoài giá, ta có $\chi = 0$ và $u = 0$, nên $F = f$.
:::

::: proof
Nếu $K$ rỗng, lấy $F = f$. Bây giờ giả sử $K$ khác rỗng.

*Hàm cắt.* Cho $\delta > 0$ nhỏ đến mức mọi điểm cách $K$ không quá $2\delta$ đều thuộc $\Omega$ (@cor:mcont-nearest-point). Theo @prop:pou-cutoff, có $\chi \in C^\infty_c(\Omega)$ sao cho $\chi = 1$ tại mọi điểm cách $K$ không quá $\delta$ và $\chi = 0$ tại mọi điểm cách $K$ ít nhất $2\delta$. Đặt $F_0 = (1 - \chi) f$ trên $\Omega \setminus K$ và $F_0 = 0$ trên $K$. Khi đó $F_0 = 0$ ở gần $K$, nên $F_0 \in C^\infty(\Omega)$.

*Sai số.* Trên $\Omega \setminus K$, ta có $\bar\partial F_0 = - f \, \bar\partial\chi$, vì $\bar\partial f = 0$. Gọi $g$ là dạng bằng $f \, \bar\partial\chi$ trên $\Omega \setminus K$, và $g = 0$ trên $K$ và ở ngoài $\Omega$. Giá của $g$ là tập con của $\operatorname{supp} \chi$ và không chứa các điểm ở gần $K$. Vậy $g$ là một dạng trơn trên $\mathbb{C}^n$ có giá compact. Dạng này là $\bar\partial$-đóng: trên $\Omega \setminus K$, dạng này là $\bar\partial (f \chi)$, còn mỗi điểm khác có một lân cận mà trên đó dạng này bằng 0.

*Phần hiệu chỉnh.* Theo @thm:hart-compact, có $u \in C^\infty_c(\mathbb{C}^n)$ sao cho $\bar\partial u = g$. Đặt
$$ F = F_0 + u = (1 - \chi) f + u \qquad \text{trên } \Omega . $$ {#eq:hart-correction}
Khi đó $\bar\partial F = -g + g = 0$, nên $F \in \mathcal{O}(\Omega)$, theo @prop:hsev-dbar.

*Hàm $F$ là một thác triển của $f$.* Đặt $S = \operatorname{supp} \chi$ và gọi $V$ là thành phần không bị chặn của $\mathbb{C}^n \setminus S$. Chỉ có một thành phần như vậy, như trong chứng minh của @thm:hart-compact. Hàm $u$ chỉnh hình trên $V$ và bằng 0 khi $\lvert z \rvert$ lớn, nên $u = 0$ trên $V$. Vì $S$ khác rỗng, $V \ne \mathbb{C}^n$, và $V$ có một điểm biên $p$. Một điểm biên của một thành phần của tập mở $\mathbb{C}^n \setminus S$ không thuộc $\mathbb{C}^n \setminus S$. Vậy $p \in S \subset \Omega$, và $\Omega$ là một lân cận của $p$. Do đó $V \cap \Omega$ khác rỗng. Tập này mở và không cắt $K \subseteq S$. Trên $V \cap \Omega$, ta có $\chi = 0$ và $u = 0$, nên $F = f$. Vì $\Omega \setminus K$ liên thông, $F = f$ trên $\Omega \setminus K$, theo @thm:hsev-identity.

*Chỉ có một thác triển.* Trước hết, $\Omega$ liên thông. Tập liên thông $\Omega \setminus K$ là tập con của một thành phần của $\Omega$. Nếu có một thành phần khác, thì thành phần đó là một tập con của $K$. Thành phần đó đóng trong $\Omega$, nên là một tập con vừa compact vừa mở của $\mathbb{C}^n$, và một tập như vậy là rỗng. Hai thác triển bằng nhau trên tập mở $\Omega \setminus K$, nên bằng nhau trên $\Omega$.
:::

Leon Ehrenpreis đưa ra kiểu chứng minh này năm 1961. Hàm $u$ không nhất thiết bằng 0 ở gần $K$. Ở đó $F = u$, nên phần hiệu chỉnh chính là thác triển.

## Các điều kiện

*Số chiều.* Với $n = 1$, hàm $\frac1z$ trên $\Delta \setminus \{0\}$ không thác triển được. Trong chứng minh, $g = \frac1z \bar\partial \chi$ có mômen $m_0 = \int \bar\partial(\chi) \frac1z \, d\lambda = - \pi$, theo @eq:hart-pompeiu-compact cho $\chi$ tại điểm 0. Vậy biến đổi của $g$ không bằng 0 ở xa.

*Phần bù liên thông.* Cho $\Omega = B(0, 2) \subset \mathbb{C}^2$ và $K$ là mặt cầu $\lvert (z, w) - (1, 0) \rvert = \frac12$. Tập $\Omega \setminus K$ có hai phần, phần trong và phần ngoài mặt cầu, và $z \ne 0$ ở phần trong. Đặt $f = \frac1z$ ở phần trong và $f = 0$ ở phần ngoài. Khi đó $f \in \mathcal{O}(\Omega \setminus K)$. Một thác triển lên $\Omega$ sẽ bằng 0 trên một tập mở, nên theo @thm:hsev-identity sẽ bằng 0 ở khắp nơi. Vậy $f$ không có thác triển.

*Lỗ là tập compact.* Một lỗ chạm đến biên của $\Omega$ có thể không lấp kín được.

::: example ex:hart-line (Một vỏ cầu bỏ đi một đường thẳng)
Cho $\Omega = \{ (z, w) \in B(0, 2) : z \ne 0 \}$ và $K = \{ (z, w) \in \Omega : \lvert (z, w) \rvert \le 1 \}$. Tập $\Omega \setminus K$ là một vỏ cầu đã bỏ đi đường thẳng $z = 0$. Hàm $f = \frac1z$ chỉnh hình trên tập này và thác triển được lên $\Omega$. Nhưng $K$ không compact: tập $K$ chứa các điểm $(\frac1m, 0)$, và giới hạn của các điểm này không thuộc $\Omega$. Vậy ở đây định lý không nói lên điều gì.

Bây giờ ta xét hình cầu $B(0, 2)$ thay cho $\Omega$. Vỏ cầu bỏ đi đường thẳng là $B(0, 2) \setminus K_1$ với $K_1 = \overline{B}(0, 1) \cup \{ z = 0 \}$. Tập này đóng trong $B(0, 2)$, nhưng cũng không compact: tập này chạm đến mặt cầu $\lvert (z, w) \rvert = 2$. Hàm $\frac1z$ không có thác triển lên hình cầu.

Một hàm bị chặn trên vỏ cầu bỏ đi đường thẳng thì lại thác triển được lên hình cầu. Mục 2.7 lấp kín đường thẳng, và sau đó @cor:hart-isolated lấp kín lỗ.
:::

Định lý cho ta thông tin mới về các không điểm. Cho $f$ là một hàm chỉnh hình trên $\mathbb{C}^n$ với $n \ge 2$. Nếu các không điểm của $f$ tạo thành một tập compact, thì $\frac1f$ chỉnh hình ở quanh tập này và thác triển được vào trong. Vậy $f$ không có không điểm nào: @exr:hart-zeros-compact.

::: check chk:hart-extension
1. Cho $\Omega = \Delta^2$ và $K = \{ (z, 0) : \lvert z \rvert \le \frac12 \}$. Tập $\Omega \setminus K$ có liên thông không? Hàm $\frac1w$ có mâu thuẫn với định lý không?
2. Chứng minh dùng tính liên thông của $\Omega \setminus K$ ở chỗ nào?
3. Giả sử $f$ đã chỉnh hình trên $\Omega$. Khi đó $u$ trong @eq:hart-correction là gì?
:::

---
title: "Các trường thuần túy có bậc nguyên tố"
source: content/T5-local-fields/08-different-discriminant/07-ldif-pure.md
source_hash: "ad1656d5"
translator: agent
reviewed_by: ""
---

Trong T2, ta đã khá vất vả mới tìm được các số nguyên của $\mathbb{Q}(\sqrt[3]m)$. Với $\sqrt[5]m$ hoặc $\sqrt[7]m$, việc tìm một cơ sở nguyên cần một phép tính dài. Nhưng bây giờ biệt thức lại dễ tính, và ta tính được cùng một lúc cho mọi số nguyên tố lẻ.

::: theorem thm:ldif-pure (Biệt thức của các trường thuần túy có bậc nguyên tố) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $p$ là một số nguyên tố lẻ, và cho $m > 1$ là một số nguyên không chia hết cho lũy thừa bậc $p$ của bất kỳ số nguyên tố nào. Đặt $E = \mathbb{Q}(\sqrt[p]m)$. Khi đó $[E : \mathbb{Q}] = p$ và
$$ d_E = (-1)^{\frac{p - 1}2}\, p^s \prod_{q \mid m,\ q \neq p} q^{p - 1} , \qquad s = \begin{cases} 2p - 1 & \text{nếu } p \mid m , \\ p - 2 & \text{nếu } p \nmid m \text{ và } m^{p - 1} \equiv 1 \pmod{p^2} , \\ p & \text{trong các trường hợp khác.} \end{cases} $$ {#eq:ldif-pure}
:::

::: proof
Đặt $a = \sqrt[p]m$ và $h(x) = x^p - m$.

*Các số nguyên tố $q$ là ước của $m$.* Đặt $r = v_q(m)$. Khi đó $1 \leq r \leq p - 1$. Đa giác Newton của $h(x)$ trên $\mathbb{Q}_q$ có đúng một cạnh, với hệ số góc $-\frac rp$, và phân số này tối giản. Do đó mỗi nghiệm có định giá $\frac rp$, và $\mathbb{Q}_q(a)$ phân nhánh hoàn toàn với bậc $p$. Nói riêng, $h(x)$ bất khả quy trên $\mathbb{Q}_q$ và trên $\mathbb{Q}$. Có ít nhất một số nguyên tố $q$ như vậy vì $m > 1$. Nếu $q \neq p$ thì mở rộng này phân nhánh hiền, và $d = p - 1$ theo @thm:ldif-exponent.

*Trường hợp $q = p$.* Ta chọn các số nguyên $u, w \geq 0$ sao cho $ur - wp = 1$. Phần tử $\Pi = \frac{a^u}{p^w}$ có định giá $v_p(\Pi) = \frac{ur}p - w = \frac1p$. Do đó nó là một phần tử đơn trị hóa, và $\Pi^p = \frac{m^u}{p^{wp}} = c$ là một số với $v_p(c) = 1$. Đa thức tối tiểu của $\Pi$ là $x^p - c$. Trong @eq:ldif-eisenstein chỉ có hạng tử ứng với $i = p$ là hữu hạn, và $d = p + p - 1 = 2p - 1$.

*Trường hợp $p \nmid m$ và $m^{p - 1} \equiv 1 \pmod{p^2}$.* Khi $p$ lẻ, ánh xạ $u \mapsto u^p$ là một đẳng cấu từ $1 + p\mathbb{Z}_p$ lên $1 + p^2\mathbb{Z}_p$, theo phần 2 của @lem:lcdv-p-power với $n = 1 > \frac1{p - 1}$. Do đó $m^{p - 1} = u^p$ với một $u \in \mathbb{Z}_p$ nào đó, và $m = m^p/m^{p - 1} = c^p$ với phần tử khả nghịch $c = \frac mu$. Với một căn của đơn vị $\zeta$ có cấp $p$, ta được
$$ x^p - m = (x - c) \cdot \prod_{j = 1}^{p - 1}(x - c\zeta^j) . $$
Theo @thm:lunr-cyclotomic, các số $c\zeta^j$ liên hợp với nhau trên $\mathbb{Q}_p$. Do đó các bổ sung đầy đủ của $E$ nằm trên $p$ là $\mathbb{Q}_p$ và $\mathbb{Q}_p(\zeta)$. Trường thứ hai phân nhánh hiền với $e = p - 1$ và $f = 1$, nên $s = p - 2$.

*Trường hợp $p \nmid m$ và $m^{p - 1} \not\equiv 1 \pmod{p^2}$.* Ta xét
$$ h(x + m) = x^p + \sum_{i = 1}^{p - 1} \binom pi m^{p - i}x^i + m^p - m . $$ {#eq:ldif-pure-shift}
Hệ số tự do $m(m^{p - 1} - 1)$ chia hết cho $p$ nhưng không chia hết cho $p^2$. Mọi hệ số khác, trừ hệ số của $x^p$, đều chia hết cho $p$. Do đó đây là một đa thức Eisenstein. Hệ số của $x$ là $pm^{p - 1}$, với định giá $1$. Trong @eq:ldif-eisenstein, hạng tử ứng với $i = 1$ là $p$, và mọi hạng tử khác đều lớn hơn. Vậy $d = p$.

*Các số nguyên tố khác.* Biệt thức của $x^p - m$ là $\pm p^pm^{p - 1}$. Do đó một số nguyên tố không phải là ước của $pm$ thì không phân nhánh.

*Dấu.* Trường này có một phép nhúng thực và $\frac{p - 1}2$ cặp phép nhúng phức. Theo @prop:nrmd-sign, dấu là $(-1)^{\frac{p - 1}2}$.
:::

Khi $p = 3$, định lý này là @prop:nrmd-pure-cubic. Ở đó, trường hợp $s = 1$ là trường hợp $m \equiv \pm1 \pmod 9$, và đây chính là điều kiện $m^2 \equiv 1 \pmod 9$. @fig:ldif-pure cho thấy các số mũ này với các số $m$ nhỏ.

::: figure fig:ldif-pure {fig=t5-ldif-pure width=0.95}
Số mũ của $3$ trong biệt thức của $\mathbb{Q}(\sqrt[3]m)$ với các số $m$ từ $2$ đến $60$ không có nhân tử lập phương. Số mũ này bằng $5$ nếu $3$ là ước của $m$, bằng $1$ nếu $m \equiv \pm1 \pmod 9$, và bằng $3$ với mọi $m$ khác. Các chấm rỗng là các điểm có số mũ $1$. Hình mẫu lặp lại với chu kỳ $9$, trừ các chỗ trống tại các bội của $8$ và của $27$.
:::

::: example ex:ldif-fifth-root-seven (Trường $\mathbb{Q}(\sqrt[5]7)$)
Lấy $p = 5$ và $m = 7$. Ta có $7^2 = 49 \equiv -1 \pmod{25}$, nên $7^4 \equiv 1 \pmod{25}$. Số $7$ là một lũy thừa bậc năm trong $\mathbb{Z}_5$. Do đó $s = 3$, và
$$ d_E = 5^3 \cdot 7^4 = 300125 . $$
Biệt thức của $x^5 - 7$ là $5^5 \cdot 7^4$. Vậy chỉ số của $\mathbb{Z}[\sqrt[5]7]$ trong $\mathcal{O}_E$ bằng $5$. Khi $m = 2$, ta có $2^4 = 16$, và $16 \not\equiv 1 \pmod{25}$. Do đó $\mathbb{Q}(\sqrt[5]2)$ có biệt thức $5^5 \cdot 2^4 = 50000$, và vành các số nguyên của nó là $\mathbb{Z}[\sqrt[5]2]$.
:::

Điều kiện $m^{p - 1} \equiv 1 \pmod{p^2}$ hiếm khi xảy ra. Với một $p$ cố định, nó đúng với $p - 1$ trong số $p(p - 1)$ lớp khả nghịch modulo $p^2$, vì các lớp này tạo thành nhóm cyclic $(\mathbb{Z}/p^2)^\times$. Với $m = 2$, số nguyên tố $p$ nhỏ nhất có tính chất này là $1093$, và số tiếp theo là $3511$. Do đó số mũ của $1093$ trong biệt thức của $\mathbb{Q}(\sqrt[1093]2)$ là $1091$, còn với mọi số nguyên tố lẻ $p$ nhỏ hơn, số mũ của $p$ trong biệt thức của $\mathbb{Q}(\sqrt[p]2)$ là $p$.

::: pitfall pit:ldif-pure (Ba giả thiết)
Số $m$ không được có nhân tử nào là một lũy thừa bậc $p$. Nếu có thì trước hết phải chia cho nhân tử đó: $\mathbb{Q}(\sqrt[3]{54}) = \mathbb{Q}(\sqrt[3]2)$. Bậc phải là một số nguyên tố: với $x^4 - m$, hệ số góc có thể là $-\frac24$, và khi đó mở rộng không nhất thiết phân nhánh hoàn toàn. Và $p$ phải lẻ: khi $p = 2$, ánh xạ $u \mapsto u^2$ trên $1 + 2\mathbb{Z}_2$ không phải là một đẳng cấu lên $1 + 4\mathbb{Z}_2$, và các trường bậc hai có quy tắc riêng modulo $4$.
:::

::: check chk:ldif-pure
1. Tính biệt thức của $\mathbb{Q}(\sqrt[7]2)$ và của $\mathbb{Q}(\sqrt[5]{10})$.
2. Tìm mọi $m$ với $2 \leq m < 25$ sao cho $5$ có số mũ $3$ trong biệt thức của $\mathbb{Q}(\sqrt[5]m)$.
3. Với những số nguyên tố lẻ $p$ nào và những $m$ nào thì $\mathbb{Z}[\sqrt[p]m]$ là vành các số nguyên của $\mathbb{Q}(\sqrt[p]m)$?
:::

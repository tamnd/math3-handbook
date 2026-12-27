---
title: Sự tồn tại
source: content/A3-groups/05-sylow/02-syl-existence.md
source_hash: "6de5f5ee"
translator: agent
reviewed_by: ""
---

Để tìm một nhóm con cấp $p^k$, ta cho $G$ tác động lên các tập con của $G$ có $p^k$ phần tử, bằng phép nhân bên trái. Một nhóm con $H$ cấp $p^k$ là một trong các tập con này, và nhóm con ổn định của nó chính là $H$. Chứng minh đi theo chiều ngược lại: nó tìm một tập con có nhóm con ổn định cấp $p^k$. Phép đếm cần một sự kiện về hệ số nhị thức modulo $p$.

## Một hệ số nhị thức modulo p

Lấy $p = 3$ và nhìn vào tam giác Pascal modulo 3 (@fig:syl-pascal-mod-p). Nhiều phần tử là bội của 3. Nhưng ở hàng $n = 3^k m$, với $3 \nmid m$, phần tử $\binom{n}{3^k}$ không bao giờ là bội của 3. Chẳng hạn $\binom{6}{3} = 20 \equiv 2$, $\binom{12}{3} = 220 \equiv 1$, $\binom{15}{3} = 455 \equiv 2$ và $\binom{18}{9} = 48620 \equiv 2 \pmod 3$. Mỗi lần, số dư bằng số dư của $m$.

::: figure fig:syl-pascal-mod-p {fig=a3-syl-pascal-mod-p width=0.75}
Các hàng 0 tới 26 của tam giác Pascal, mỗi phần tử được tô theo số dư của nó modulo 3: trắng cho 0, nhạt cho 1 và đậm cho 2. Ở hàng $n = 3^k m$, với $3 \nmid m$, phần tử $\binom{n}{3^k}$ được khoanh tròn. Nó đồng dư với $m$ modulo 3, nên nó không bao giờ có màu trắng.
:::

Trong chứng minh, ta dùng các đa thức theo $x$ với hệ số nguyên. Ta viết $f \equiv g \pmod p$ khi mỗi hệ số của $f - g$ là một bội của $p$. Nếu $f \equiv g$ thì $fh \equiv gh$ với mọi đa thức $h$ như vậy, vì mỗi hệ số của $(f - g)h$ là một tổng các tích có một nhân tử lấy từ $f - g$. Vậy có thể nhân các đồng dư thức của đa thức, như với các đồng dư thức của số nguyên.

::: lemma lem:syl-binomial-mod-p (Một hệ số nhị thức modulo p)
Cho $p$ là một số nguyên tố, và cho $k \geq 0$ và $m \geq 1$. Khi đó
$$ \binom{p^k m}{p^k} \equiv m \pmod p . $$ {#eq:syl-binomial}
:::

::: proof
Trước hết, $p$ chia hết $\binom{p}{i}$ với $0 < i < p$. Thật vậy, $\binom{p}{i} \, i! \, (p - i)! = p!$, và $p$ chia hết vế phải. Các thừa số của $i!$ và $(p - i)!$ đều nhỏ hơn $p$, nên theo bổ đề Euclid (@thm:euclid-lemma), $p$ không chia hết $i! \, (p - i)!$. Vậy $p$ chia hết $\binom{p}{i}$. Theo định lý nhị thức (@thm:binomial-theorem), điều này cho
$$ (1 + x)^p \equiv 1 + x^p \pmod p . $$
Cùng lập luận đó với $x^{p^{j}}$ thay cho $x$ cho $(1 + x^{p^j})^p \equiv 1 + x^{p^{j+1}}$. Quy nạp theo $j$, ta được $(1 + x)^{p^j} \equiv 1 + x^{p^j}$ với mọi $j$: nâng đồng dư thức cho $j$ lên lũy thừa $p$, và dùng đồng dư thức ở trên. Giờ hãy nâng đồng dư thức cho $j = k$ lên lũy thừa $m$:
$$ (1 + x)^{p^k m} \equiv (1 + x^{p^k})^m \pmod p . $$
So sánh các hệ số của $x^{p^k}$. Ở vế trái, hệ số đó là $\binom{p^k m}{p^k}$. Ở vế phải, $x^{p^k}$ chỉ xuất hiện trong số hạng $m \, x^{p^k}$, nên hệ số là $m$.
:::

::: lean lem:syl-binomial-mod-p
:::

Khi $p \nmid m$, bổ đề nói rằng $p$ không chia hết $\binom{p^k m}{p^k}$. Đây là sự kiện duy nhất về số mà chứng minh sự tồn tại cần đến.

## Định lý thứ nhất

::: theorem thm:syl-first (Định lý Sylow thứ nhất)
Cho $G$ là một nhóm hữu hạn và $p$ là một số nguyên tố, với $|G| = p^k m$ và $p \nmid m$. Khi đó $G$ có một nhóm con cấp $p^k$.
:::

::: proof
Gọi $X$ là tập các tập con của $G$ có $p^k$ phần tử. Với $g \in G$ và $A \in X$, tập $gA = \{ga : a \in A\}$ có $p^k$ phần tử, vì $a \mapsto ga$ là đơn ánh. Quy tắc $g \cdot A = gA$ là một tác động của $G$ lên $X$: $eA = A$ và $g(hA) = (gh)A$.

Theo @lem:syl-binomial-mod-p, $|X| = \binom{p^k m}{p^k} \equiv m \not\equiv 0 \pmod p$. Các quỹ đạo phân hoạch $X$, nên tổng các cỡ quỹ đạo bằng $|X|$. Do đó có một quỹ đạo có cỡ không phải là bội của $p$. Chọn $A$ trong một quỹ đạo như vậy, và gọi $H = G_A = \{g \in G : gA = A\}$ là nhóm con ổn định của nó. Nó là một nhóm con (@prop:act-stabilizer-subgroup).

Theo định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer), $|G| = |G \cdot A| \cdot |H|$. Ở đây $p^k$ chia hết $|G|$ và $p$ không chia hết $|G \cdot A|$, nên theo bổ đề Euclid, $p^k$ chia hết $|H|$. Nói riêng, $|H| \geq p^k$.

Mặt khác, chọn $a \in A$. Với $h \in H$ ta có $ha \in hA = A$, và $h \mapsto ha$ là đơn ánh. Vậy $|H| \leq |A| = p^k$. Do đó $|H| = p^k$.
:::

::: lean thm:syl-first
:::

::: example ex:syl-first-s3 (Chứng minh cho S3 và p = 2)
Cho $G = S_3$ và $p = 2$, nên $p^k = 2$ và $m = 3$. Tập $X$ các tập con 2 phần tử của $S_3$ có $\binom{6}{2} = 15$ phần tử, và $15 \equiv 1 \equiv 3 \pmod 2$. Lấy $A = \{e, (1\ 2)\}$. Nhóm con ổn định của nó chứa $(1\ 2)$, vì $(1\ 2)A = A$, nên nó là $\{e, (1\ 2)\}$ và quỹ đạo của $A$ có $6/2 = 3$ phần tử: ba lớp kề trái của $\{e, (1\ 2)\}$. Quỹ đạo này có cỡ lẻ, như chứng minh đòi hỏi. Tương tự, $\{e, (1\ 3)\}$ và $\{e, (2\ 3)\}$ cho thêm hai quỹ đạo cỡ 3. Tập $\{e, r\}$ nằm trong một quỹ đạo cỡ 6, vì chỉ có $e$ giữ cố định nó. Vậy $15 = 3 + 3 + 3 + 6$, và ba trong bốn quỹ đạo có cỡ lẻ.
:::

Nhóm con ổn định $H$ của một tập $A$ trong chứng minh thỏa mãn $HA = A$, nên $A$ là hợp của các lớp kề phải $Ha$. Khi $|H| = |A|$, tập $A$ là một lớp kề phải $Ha$, và khi đó $gA = (gHg^{-1})(ga)$ là một lớp kề phải của nhóm con liên hợp $gHg^{-1}$. Vậy một quỹ đạo có cỡ nguyên tố cùng nhau với $p$ gồm các lớp kề phải của các $p$-nhóm con Sylow, như trong ví dụ. Chứng minh này là của [Helmut Wielandt]{.idx} [@wielandt1959]. Cùng lập luận đó với các tập con cỡ $p^j$, với mọi $p^j$ chia hết $|G|$, cho một nhóm con cấp $p^j$, như @exr:syl-wielandt-general cho thấy.

Định lý thứ nhất chứa định lý Cauchy. Nếu $P$ là một $p$-nhóm con Sylow với $k \geq 1$, hãy chọn $x \neq e$ trong $P$. Cấp của nó là $p^j$ với $j \geq 1$, nên $x^{p^{j-1}}$ có cấp $p$.

::: check chk:syl-existence
1. Tìm $\binom{20}{4}$ modulo 2 và $\binom{10}{5}$ modulo 5 bằng @lem:syl-binomial-mod-p.
2. Trong chứng minh cho $G = S_3$ và $p = 3$, $X$ có bao nhiêu tập con, và nhóm con ổn định của $A_3$ là gì?
3. Vì sao nhóm con ổn định của $A$ là một nhóm con, chứ không chỉ là một tập con?
:::

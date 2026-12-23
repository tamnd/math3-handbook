---
title: Lời giải
source: content/A5-galois-theory/05-finite-fields/solutions.md
source_hash: "013f6915"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ffld-order
1. Không có trường nào có 15 phần tử, vì 15 không phải là một lũy thừa của một số nguyên tố. Các trường có $25 = 5^2$ và $27 = 3^3$ phần tử tồn tại, như @sec:ffld-exist cho thấy.
2. Với bảng của @ex:ffld-f8, $(\alpha^2 + \alpha)(\alpha^2 + \alpha + 1) = \alpha^4\alpha^5 = \alpha^9 = \alpha^2$. Tiếp theo, $\alpha^2 + 1 = \alpha^6$, nên nghịch đảo của nó là $\alpha^{-6} = \alpha$. Thật vậy $\alpha(\alpha^2 + 1) = \alpha^3 + \alpha = 1$.
3. Trên $\mathbb{F}_5$, $2^2 = 4 = -1$, nên $x^2 + 1 = (x - 2)(x - 3)$. Vành thương có ước của không: các lớp của $x - 2$ và $x - 3$ khác không và tích của chúng bằng 0.
:::

::: answer chk:ffld-exist
1. Vì $\alpha^2 = \alpha + 1$, $(x + \alpha)(x + \alpha + 1) = x^2 + x + \alpha^2 + \alpha = x^2 + x + 1$. Khi đó $x(x + 1)(x^2 + x + 1) = x(x^3 + 1) = x^4 + x$, và $x^4 + x = x^4 - x$ trong đặc số 2.
2. Đạo hàm của $x^q - x$ là $qx^{q-1} - 1 = -1$, không có nghiệm, nên không có nghiệm bội. Nhưng $x^q - 1 = (x - 1)^q$ theo ánh xạ Frobenius, nên 1 là một nghiệm bội $q$.
3. Các phần tử của một trường con có 4 phần tử thỏa $a^4 = a$, và các phần tử của trường lớn thỏa $a^8 = a$. Khi đó $a^8 = (a^4)^2 = a^2$, nên $a^2 = a$ và $a \in \{0, 1\}$. Chỉ còn 2 phần tử, không phải 4. (Công thức tháp cho cùng kết quả: $[\mathbb{F}_8 : \mathbb{F}_2] = 3$ không phải là bội của 2.)
:::

::: answer chk:ffld-cyclic
1. Có $\varphi(8) = 4$ phần tử sinh. Với $g = 1 + i$, chúng là $g, g^3, g^5, g^7$, tức là $1 + i$, $1 + 2i$, $2 + 2i$, $2 + i$.
2. Bảng cho $\alpha^3 + \alpha^2 + 1 = \alpha^{13}$, nên chỉ số là 13. Tiếp theo $\alpha^3 + 1 = \alpha^{14}$, nên nghịch đảo của nó là $\alpha^{-14} = \alpha$. Kiểm tra: $\alpha(\alpha^3 + 1) = \alpha^4 + \alpha = 1$.
3. Không. $\alpha^6$ có cấp $15/\gcd(6, 15) = 5$.
:::

::: answer chk:ffld-subfields
1. Các ước của 6 là 1, 2, 3, 6, nên các trường con là $\mathbb{F}_3$, $\mathbb{F}_9$, $\mathbb{F}_{27}$ và $\mathbb{F}_{729}$. Dàn có hình thoi: $\mathbb{F}_9$ và $\mathbb{F}_{27}$ nằm giữa đáy và đỉnh, và không trường nào chứa trường kia.
2. $\mathbb{F}_8 \subset \mathbb{F}_{64}$, vì 3 chia hết 6, nên giao là $\mathbb{F}_8$. Trường hợp thành của $\mathbb{F}_4$ và $\mathbb{F}_8$ có $2^c$ phần tử với $2 \mid c$ và $3 \mid c$, và $\mathbb{F}_{64}$ chứa cả hai, nên nó là $\mathbb{F}_{64}$.
3. Từ bảng, $\alpha^{10} = \alpha^2 + \alpha + 1$ và $\alpha^5 = \alpha^2 + \alpha$. Vậy $\alpha^5 + \alpha^{10} = 1$ và $\alpha^5\alpha^{10} = \alpha^{15} = 1$. Đây là tổng và tích các nghiệm của $x^2 + x + 1$, và $\alpha^5$ là một nghiệm.
:::

::: answer chk:ffld-frobenius
1. Các quỹ đạo là $\{0\}$, $\{1\}$, $\{\alpha, \alpha^2, \alpha^4\}$ và $\{\alpha^3, \alpha^6, \alpha^5\}$, vì $\alpha^{12} = \alpha^5$. Các đa thức tối tiểu là $x$, $x + 1$, $x^3 + x + 1$ và $x^3 + x^2 + 1$. Tích của chúng là $x^8 - x$.
2. $\operatorname{Fr}$ giữ cố định đúng các nghiệm của $x^3 - x$, tức là $0, 1, 2$. Vì $\operatorname{Fr}(1 + i) = 1 + i^3 = 1 - i$, đa thức tối tiểu là $(x - 1 - i)(x - 1 + i) = x^2 - 2x + 2 = x^2 + x + 2$.
3. $\operatorname{Fr}$ có cấp 4 trên $\mathbb{F}_{81}$. Các điểm bất động của $\operatorname{Fr}^2$ là các nghiệm của $x^9 - x$, tức trường con $\mathbb{F}_9$.
:::

::: answer chk:ffld-irreducible
1. $N_2(6) = (2^6 - 2^3 - 2^2 + 2)/6 = 54/6 = 9$ và $N_3(4) = (3^4 - 3^2)/4 = 72/4 = 18$.
2. Các nhân tử bậc 3 là $x^3 + x + 1$ và $x^3 + x^2 + 1$. Theo bậc 1, 2, 3, 6 có 2, 1, 2, 9 nhân tử, và $2 \cdot 1 + 1 \cdot 2 + 2 \cdot 3 + 9 \cdot 6 = 64$.
3. Mọi ước thực sự $m$ của $n$ chia hết $n/\ell$ với một số nguyên tố $\ell$ nào đó chia hết $n$. Khi đó một nhân tử bậc $m$ cũng chia hết $x^{p^{n/\ell}} - x$, nên ước chung lớn nhất với $x^{p^{n/\ell}} - x$ đã phát hiện ra nó.
:::

::: answer chk:ffld-lfsr
1. Các trạng thái là $1000, 0100, 0010, 0001, 1100, 0110$. Trạng thái cuối là $x + x^2$, tức $x^5$ modulo $x^4 + x + 1$.
2. $x^3 + x + 1$ bất khả quy và $x$ sinh ra $\mathbb{F}_8^\times$, nên chu kỳ là 7. Tiếp theo $x^3 + x^2 + x + 1 = (x + 1)^3$, và $x^4 + 1 = (x + 1)^4$ là $x^k + 1$ đầu tiên mà nó chia hết, nên chu kỳ là 4.
3. $\texttt{80} = x^7$, và $x \cdot x^7 = x^8 = x^4 + x^3 + x + 1$, tức byte $\texttt{1B}$. Tiếp theo $\texttt{03} \cdot \texttt{03} = (x + 1)^2 = x^2 + 1$, tức byte $\texttt{05}$.
:::

## Bài tập

::: solution exr:ffld-f8-inverse
$\alpha^2 + \alpha + 1 = \alpha^5$, nên nghịch đảo của nó là $\alpha^2$. Vì $100 = 14 \cdot 7 + 2$, $\alpha^{100} = \alpha^2$. Với căn bậc hai, $b = \alpha^k$ cần $2k \equiv 1 \pmod 7$, nên $k = 4$ và $b = \alpha^4 = \alpha^2 + \alpha$. Kiểm tra: $(\alpha^2 + \alpha)^2 = \alpha^4 + \alpha^2 = \alpha$. Chỉ có một căn bậc hai, vì phép bình phương là ánh xạ Frobenius và là đơn ánh.
:::

::: solution exr:ffld-f13-generator
Ở đây $q - 1 = 12 = 2^2 \cdot 3$. Theo @prop:ffld-generators, kiểm tra $2^6 = 64 = 12 \neq 1$ và $2^4 = 16 = 3 \neq 1$, nên 2 là một phần tử sinh. Nhưng $3^3 = 27 = 1$, nên 3 có cấp 3. Các phần tử sinh là $2^k$ với $\gcd(k, 12) = 1$: $2^1 = 2$, $2^5 = 6$, $2^7 = 11$ và $2^{11} = 7$.
:::

::: solution exr:ffld-f64-subfields
Các trường con của $\mathbb{F}_{64}$ là $\mathbb{F}_2, \mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_{64}$, hình thoi $\mathbb{F}_2, \mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_{64}$ trong @fig:ffld-lattices. Các trường con của $\mathbb{F}_{4096}$ là $\mathbb{F}_{2^m}$ với $m = 1, 2, 3, 4, 6, 12$, với các bao hàm $1 \to 2 \to 4 \to 12$, $1 \to 3 \to 6 \to 12$ và $2 \to 6$. Một phần tử cấp $d$ nằm trong $\mathbb{F}_{2^m}$ đúng khi $d$ chia hết $2^m - 1$. Vì $7 \mid 2^m - 1$ đúng khi $3 \mid m$, các phần tử cấp 7 nằm trong $\mathbb{F}_8$ và $\mathbb{F}_{64}$. Vì 2 có cấp 6 modulo 9, các phần tử cấp 9 chỉ nằm trong $\mathbb{F}_{64}$.
:::

::: solution exr:ffld-frobenius-f27
Các giá trị tại $0, 1, 2$ là $-1, -1, 5 = 2$, nên không có nghiệm, và một đa thức bậc ba không có nghiệm thì bất khả quy. Khi đó $\operatorname{Fr}(\beta) = \beta^3 = \beta + 1$ và $\operatorname{Fr}^2(\beta) = (\beta + 1)^3 = \beta^3 + 1 = \beta + 2$. Tổng là $3\beta + 3 = 0$. Đây không phải là ngẫu nhiên: theo @prop:ffld-conjugates, ba phần tử này là các nghiệm của $x^3 - x - 1$, và tổng của chúng bằng đối của hệ số của $x^2$.
:::

::: solution exr:ffld-f32-generators
Nhóm $\mathbb{F}_{32}^\times$ có cấp nguyên tố 31. Cấp của một phần tử chia hết 31, nên mọi phần tử khác 1 có cấp 31. Điều đó cho 30 phần tử sinh. Vì 5 là số nguyên tố, trường con thực sự duy nhất là $\mathbb{F}_2$. Vậy mỗi phần tử trong 30 phần tử ngoài $\mathbb{F}_2$ có bậc 5 trên $\mathbb{F}_2$, và theo @prop:ffld-conjugates quỹ đạo của nó dưới $\operatorname{Fr}$ có 5 phần tử. 30 phần tử chia thành 6 quỹ đạo, mỗi quỹ đạo ứng với một đa thức bậc năm bất khả quy, khớp với $N_2(5) = (32 - 2)/5 = 6$. Với bất kỳ đa thức nào trong số đó, lớp của $x$ trong $\mathbb{F}_2[x]/(f) \cong \mathbb{F}_{32}$ khác 0 và 1, nên nó là một phần tử sinh, và $f$ nguyên thủy. Phép kiểm thử `TestExercises` đếm 30 phần tử sinh.
:::

::: solution exr:ffld-discrete-log
Các lôgarit là $\operatorname{ind}_\alpha(\alpha^3 + \alpha + 1) = 7$, $\operatorname{ind}_\alpha(\alpha^3 + \alpha^2 + \alpha) = 11$ và $\operatorname{ind}_\alpha(\alpha^2 + 1) = 8$. Vậy thương là $\alpha^{7 + 11 - 8} = \alpha^{10} = \alpha^2 + \alpha + 1$. Tiếp theo $\alpha^3 + \alpha = \alpha^9$, và $b = \alpha^k$ cần $2k \equiv 9 \pmod{15}$, nên $k = 12$ và $b = \alpha^3 + \alpha^2 + \alpha + 1$. Cuối cùng, $(\alpha^7)^j = \alpha^9$ cần $7j \equiv 9 \pmod{15}$. Vì $7 \cdot 13 = 91 \equiv 1$, $j = 9 \cdot 13 = 117 \equiv 12$. Kiểm tra: $7 \cdot 12 = 84 \equiv 9 \pmod{15}$.
:::

::: solution exr:ffld-count-degree-six
Theo công thức Möbius, với $\mu(1) = 1$, $\mu(2) = \mu(3) = -1$, $\mu(6) = 1$ và $\mu(4) = \mu(12) = 0$,
$$ N_3(6) = \frac{3^6 - 3^3 - 3^2 + 3}{6} = \frac{696}{6} = 116 , \qquad N_2(12) = \frac{2^{12} - 2^6 - 2^4 + 2^2}{12} = \frac{4020}{12} = 335 . $$
Các số hạng với $d = 4$ và $d = 12$ trong tổng thứ hai biến mất, vì $\mu(4) = \mu(12) = 0$. Chúng sẽ mang $2^3$ và $2^1$.
:::

::: solution exr:ffld-sum-two-squares
Nếu $q$ chẵn, ánh xạ Frobenius $a \mapsto a^2$ là toàn ánh, nên $c = b^2 + 0^2$ với một $b$ nào đó. Nếu $q$ lẻ thì $a^2 = b^2$ đúng khi $b = \pm a$, và $a \neq -a$ với $a \neq 0$. Vậy tập $S$ các bình phương, kể cả 0, có $1 + (q - 1)/2 = (q + 1)/2$ phần tử. Tập $c - S = \{c - b^2\}$ cũng có $(q + 1)/2$ phần tử. Gộp lại chúng có $q + 1 > q$ phần tử, nên chúng giao nhau: $a^2 = c - b^2$ với một $a, b$ nào đó. Phép kiểm thử `TestExercises` kiểm tra mọi phần tử của $\mathbb{F}_9$.
:::

::: solution exr:ffld-x4-plus-1
Với $p = 2$, $x^4 + 1 = (x + 1)^4$. Cho $p$ lẻ. Khi đó $p^2 - 1 = (p - 1)(p + 1)$ là tích của hai số chẵn liên tiếp, một trong hai chia hết cho 4, nên $8 \mid p^2 - 1$. Khi đó nhóm cyclic $\mathbb{F}_{p^2}^\times$ có một phần tử $\zeta$ cấp 8. Lũy thừa $\zeta^4$ của nó có cấp 2, và $-1$ là phần tử cấp 2 duy nhất, nên $\zeta^4 = -1$. Vậy $\zeta$ là một nghiệm của $x^4 + 1$ nằm trong $\mathbb{F}_{p^2}$, và đa thức tối tiểu của nó trên $\mathbb{F}_p$ có bậc 1 hoặc 2. Nó là một nhân tử thực sự của $x^4 + 1$. Phép kiểm thử `TestExercises` xác nhận điều này với $p \leq 23$.
:::

::: solution exr:ffld-lfsr-cycles
Một bước là $(s_0, s_1, s_2, s_3) \mapsto (s_3, s_0 + s_3, s_1 + s_3, s_2 + s_3)$. Từ $1000$ các trạng thái là $1000, 0100, 0010, 0001, 1111$, rồi lại $1000$. Vậy chu kỳ là 5, vì $x^5 - 1 = (x - 1)(x^4 + x^3 + x^2 + x + 1)$. Đa thức này bất khả quy, nên theo @prop:ffld-lfsr-period mọi trạng thái khác không có chu kỳ 5. Mười lăm trạng thái chia thành ba chu trình. Chu trình của $1100$ là $1100, 0110, 0011, 1110, 0111$, và chu trình thứ ba là $1010, 0101, 1101, 1001, 1011$.
:::

::: solution exr:ffld-primitive-table
Phép kiểm thử `TestPrimitiveTable` tìm ra 1, 1, 2, 2, 6, 6, 18, 16 đa thức nguyên thủy với $n = 1, \dots, 8$, trong số 2, 1, 2, 3, 6, 9, 18, 30 đa thức bất khả quy. Các số này bằng $\varphi(2^n - 1)/n$: chẳng hạn $\varphi(255)/8 = 128/8 = 16$ và $\varphi(63)/6 = 36/6 = 6$. Lý do: một phần tử sinh của $\mathbb{F}_{2^n}^\times$ không nằm trong trường con thực sự nào, nên đa thức tối tiểu của nó có bậc $n$ và nguyên thủy. $n$ liên hợp của nó có cùng cấp, nên mỗi đa thức nguyên thủy ứng với $n$ trong số $\varphi(2^n - 1)$ phần tử sinh.
:::

::: solution exr:ffld-lean-generator
```lean
example : (3 : ZMod 7) ^ 6 = 1 ∧ (3 : ZMod 7) ^ 2 ≠ 1 ∧ (3 : ZMod 7) ^ 3 ≠ 1 := by
  decide
```
Trong `ZMod 7`, các lũy thừa là $3^2 = 2$, $3^3 = 6$ và $3^6 = 1$, và `decide` tính chúng. Ở đây $6 = 2 \cdot 3$, nên $6/3 = 2$ và $6/2 = 3$ là hai số mũ mà phần 3 của @prop:ffld-generators yêu cầu.
:::

::: solution exr:ffld-wilson
Cho $g$ là một phần tử sinh. Tích các phần tử khác không là $g^{0 + 1 + \dots + (q-2)} = g^{(q-1)(q-2)/2}$. Nếu $q$ lẻ, $h = g^{(q-1)/2}$ có $h^2 = 1$ và $h \neq 1$, nên $h = -1$, và tích bằng $h^{q-2} = -1$, vì $q - 2$ lẻ. Nếu $q$ chẵn, tích bằng $(g^{q-1})^{(q-2)/2} = 1 = -1$. Với tổng, $0^k = 0$, và các số hạng còn lại là các lũy thừa $(g^k)^j$ với $0 \leq j \leq q - 2$. Vì $g^k \neq 1$, tổng cấp số nhân bằng $\bigl((g^k)^{q-1} - 1\bigr)/(g^k - 1) = 0$.
:::

::: solution exr:ffld-euler-criterion
Cho $g$ là một phần tử sinh và $a = g^j$. Nếu $j$ chẵn, $a = (g^{j/2})^2$. Nếu $a = (g^i)^2$ thì $j \equiv 2i \pmod{q - 1}$, và $q - 1$ chẵn, nên $j$ chẵn. Vậy $a$ là một bình phương đúng khi $j$ chẵn, điều đúng với $(q - 1)/2$ số mũ $0 \leq j < q - 1$. Tiếp theo, $a^{(q-1)/2} = g^{j(q-1)/2}$ bằng 1 đúng khi $q - 1$ chia hết $j(q-1)/2$, tức là khi $j$ chẵn. Cuối cùng, $-1 = g^{(q-1)/2}$, như trong @exr:ffld-wilson, nên $-1$ là một bình phương đúng khi $(q - 1)/2$ chẵn, tức là khi $q \equiv 1 \pmod 4$.
:::

::: solution exr:ffld-intersection
Đặt $d = \gcd(m, n)$. Giao $E$ là một trường con của $\mathbb{F}_{p^m}$ và của $\mathbb{F}_{p^n}$. Theo @thm:ffld-subfields, nó có $p^k$ phần tử với $k \mid m$ và $k \mid n$, nên $k \mid d$. Ngược lại, nếu $a^{p^d} = a$ thì áp dụng điều này $m/d$ lần cho $a^{p^m} = a$, và tương tự $a^{p^n} = a$. Vậy $\mathbb{F}_{p^d} = \{a : a^{p^d} = a\}$ nằm trong cả hai, và $E = \mathbb{F}_{p^d}$. Với trường hợp thành $C$, giả sử nó có $p^c$ phần tử. Nó chứa $\mathbb{F}_{p^m}$ và $\mathbb{F}_{p^n}$ như các trường con, nên $m \mid c$ và $n \mid c$, và khi đó $e = \operatorname{lcm}(m, n)$ chia hết $c$. Vì $e \mid N$, trường con $\mathbb{F}_{p^e}$ tồn tại và chứa cả hai, theo lập luận ở trên. Vậy $C = \mathbb{F}_{p^e}$.
:::

::: solution exr:ffld-trace
Mỗi ánh xạ $a \mapsto a^{q^i}$ là một lũy thừa của $\operatorname{Fr}$, nên nó cộng tính. Với $c \in \mathbb{F}_q$, $(ca)^{q^i} = c^{q^i}a^{q^i} = ca^{q^i}$. Vậy $\operatorname{Tr}$ là $\mathbb{F}_q$-tuyến tính. Tiếp theo,
$$ \operatorname{Tr}(a)^q = a^q + a^{q^2} + \dots + a^{q^n} = \operatorname{Tr}(a) , $$
vì $a^{q^n} = a$. Vậy $\operatorname{Tr}(a)$ là một nghiệm của $x^q - x$, và nằm trong $\mathbb{F}_q$. Cuối cùng, $\operatorname{Tr}(a)$ là một đa thức theo $a$ bậc $q^{n-1}$, nên nó có không quá $q^{n-1} < q^n$ nghiệm. Khi đó ảnh là một $\mathbb{F}_q$-không gian con khác không của $\mathbb{F}_q$, tức là toàn bộ $\mathbb{F}_q$.
:::

::: solution exr:ffld-closure
Nếu $K$ hữu hạn thì $g = 1 + \prod_{a \in K}(x - a)$ có bậc $\lvert K\rvert \geq 2$ và $g(a) = 1$ với mọi $a \in K$. Vậy $K$ không đóng đại số.

Cho $f$ là một đa thức khác hằng trên $\Omega$. Các hệ số của nó nằm trong một $\mathbb{F}_{Q}$ nào đó với $Q = p^{n!}$. Cho $g$ là một nhân tử bất khả quy của $f$ trên $\mathbb{F}_Q$, có bậc $d$. Trong trường $\mathbb{F}_Q[x]/(g)$, có $Q^d$ phần tử, lớp của $x$ là một nghiệm của $x^{Q^d} - x$ theo @prop:ffld-roots-xq. Vậy $g$ chia hết $x^{Q^d} - x$. Đặt $m = n + d$. Tích $(n + 1)(n + 2)\cdots(n + d)$ chứa một bội của $d$, nên $n!\,d$ chia hết $m!$. Theo @thm:ffld-subfields, $\mathbb{F}_{p^{m!}}$ chứa $Q^d = p^{n!d}$ nghiệm của $x^{Q^d} - x$, nên đa thức này phân rã ở đó. Khi đó nhân tử $g$ của nó có một nghiệm trong $\mathbb{F}_{p^{m!}} \subset \Omega$, và $f$ cũng vậy.
:::

::: solution exr:ffld-galois-imaginaries
Vì $F$ bất khả quy, $\mathbb{F}_p[x]/(F)$ là một trường, và các biểu thức là các phần tử của nó, mỗi phần tử được viết đúng một lần. Nhóm các phần tử khả nghịch của nó có $N = p^\nu - 1$ phần tử, nên $a^N = 1$ với $a \neq 0$ theo định lý Lagrange. Với mỗi $d \mid N$, gọi $\psi(d)$ là số các phần tử cấp $d$. Nếu $\psi(d) > 0$, chọn $a$ cấp $d$. Các lũy thừa của nó là $d$ nghiệm phân biệt của $x^d - 1$, đa thức có không quá $d$ nghiệm. Vậy mọi phần tử cấp $d$ là một lũy thừa của $a$, và $\psi(d) = \varphi(d)$. Do đó $\psi(d) \leq \varphi(d)$ với mọi $d$. Nhóm cyclic cấp $N$ cho thấy $\sum_{d \mid N}\varphi(d) = N$, và cũng có $\sum_{d \mid N}\psi(d) = N$. Vậy $\psi(d) = \varphi(d)$ với mọi $d$, và $\psi(N) = \varphi(N) \geq 1$.
:::

::: solution exr:ffld-moore
Trường $K$ chứa $\mathbb{F}_p$, và mọi phần tử khác không là một lũy thừa của $g$, nên $K = \mathbb{F}_p(g)$. Ánh xạ lấy giá trị tại $g$ cho $\mathbb{F}_p[x]/(m) \cong \mathbb{F}_p(g) = K$, và $\deg m = n$. Vì $g^{p^n} = g$, đa thức $m$ chia hết $x^{p^n} - x$. Trong $K'$, @prop:ffld-roots-xq cho $x^{p^n} - x = \prod_{b \in K'}(x - b)$. Theo tính phân tích duy nhất trong $K'[x]$, nhân tử monic $m$ là một tích của một số $x - b$, nên nó có một nghiệm $b \in K'$. Khi đó $x \mapsto b$ xác định một đồng cấu vành $\mathbb{F}_p[x]/(m) \to K'$. Nó là đơn ánh, vì nguồn của nó là một trường, và cả hai vế đều có $p^n$ phần tử. Vậy $K \cong \mathbb{F}_p[x]/(m) \cong K'$.
:::

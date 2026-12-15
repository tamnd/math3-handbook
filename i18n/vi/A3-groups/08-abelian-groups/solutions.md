---
title: Lời giải
source: content/A3-groups/08-abelian-groups/solutions.md
source_hash: "bc1eaa63"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fab-additive
1. Ánh xạ $\mathbb{Z}^2 \to \mathbb{Z}/4 \times \mathbb{Z}/6$, $(a, b) \mapsto (a \bmod 4, b \bmod 6)$, là toàn ánh, và hạt nhân của nó là $4\mathbb{Z} \times 6\mathbb{Z}$, sinh bởi các quan hệ $(4, 0)$ và $(0, 6)$.
2. $T(\mathbb{Z}^2 \times \mathbb{Z}/6) = \{0\} \times \{0\} \times \mathbb{Z}/6$, và $T(\mathbb{R}^\times) = \{1, -1\}$, vì $x^n = 1$ với $n \geq 1$ buộc $|x| = 1$.
3. $n(1, 1) = (n, n \bmod 2)$, có tọa độ thứ nhất là $n \neq 0$ khi $n \neq 0$. Vậy $(1, 1)$ có cấp vô hạn. Phần tử $2(1, 1) = (2, 0)$ cũng có cấp vô hạn vì cùng lý do đó.
:::

::: answer chk:fab-free
1. Định thức là $3 \cdot 7 - 5 \cdot 4 = 1$, nên các hàng tạo thành một cơ sở theo @prop:fab-unimodular. Ma trận nghịch đảo là $\begin{pmatrix} 7 & -5 \\ -4 & 3 \end{pmatrix}$, và hàng đầu tiên của nó cho $(1, 0) = 7(3, 5) - 5(4, 7)$.
2. Một nhóm có cơ sở gồm $n \geq 1$ phần tử thì đẳng cấu với $\mathbb{Z}^n$, là nhóm vô hạn, còn nhóm có cơ sở rỗng là nhóm tầm thường. Nhóm $\mathbb{Z}/3$ hữu hạn và không tầm thường.
3. Các tọa độ cuối của các phần tử của $H$ lấp đầy toàn bộ $\mathbb{Z}$, vì $(1, 1) \in H$. Vậy $d = 1$ và $h = (1, 1)$. Các phần tử của $H$ có tọa độ cuối bằng $0$ là các $(x, 0)$ với $x$ chẵn, có cơ sở $(2, 0)$. Vậy $(2, 0), (1, 1)$ là một cơ sở của $H$.
:::

::: answer chk:fab-smith
1. Lấy hàng 2 trừ 3 lần hàng 1 ta được $\begin{pmatrix} 2 & 4 \\ 0 & -4 \end{pmatrix}$. Lấy cột 2 trừ 2 lần cột 1 ta được $\operatorname{diag}(2, -4)$, và nhân hàng 2 với $-1$ ta được $\operatorname{diag}(2, 4)$. Các định thức con cho $\Delta_1 = 2$ và $\Delta_2 = 8$, nên $d_2 = 4$.
2. Các phần tử có $\gcd$ bằng $1$, nên dạng Smith là $\begin{pmatrix} 1 & 0 & 0 \end{pmatrix}$. Bằng các phép biến đổi: $(6, 10, 15) \to (6, 4, 15) \to (2, 4, 15) \to (2, 0, 15) \to (2, 0, 1) \to (1, 0, 2) \to (1, 0, 0)$.
3. Nếu $\det A = \pm 1$ thì $d_1 \cdots d_n = \Delta_n(A) = 1$ theo @prop:fab-smith-minors, nên mọi $d_i = 1$.
:::

::: answer chk:fab-structure
1. $\Delta_1 = 3$ và $\Delta_2 = |9 - 36| = 27$, nên dạng Smith là $\operatorname{diag}(3, 9)$, và nhóm là $\mathbb{Z}/3 \times \mathbb{Z}/9$.
2. Quan hệ thứ ba cho $z = -x - y$, nên $x$ và $y$ sinh ra nhóm, với các quan hệ $2x = 0$ và $3y = 0$. Nhóm là $\mathbb{Z}/2 \times \mathbb{Z}/3 \cong \mathbb{Z}/6$. Ma trận quan hệ với các hàng $(2, 0, 0)$, $(0, 3, 0)$ và $(1, 1, 1)$ có dạng Smith $\operatorname{diag}(1, 1, 6)$.
3. Nhóm có $|\det A| = 144$ phần tử, theo @prop:fab-index-det. Nhóm là $\mathbb{Z}/2 \times \mathbb{Z}/6 \times \mathbb{Z}/12$.
:::

::: answer chk:fab-elementary-divisors
1. $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$ và $\mathbb{Z}/18 \cong \mathbb{Z}/2 \times \mathbb{Z}/9$, nên các ước sơ cấp là $2, 4, 3, 9$. Các cột là $2 \cdot 3$ và $4 \cdot 9$, nên các nhân tử bất biến là $6, 36$.
2. Có $p(5) = 7$ nhóm: $\mathbb{Z}/32$, $\mathbb{Z}/16 \times \mathbb{Z}/2$, $\mathbb{Z}/8 \times \mathbb{Z}/4$, $\mathbb{Z}/8 \times (\mathbb{Z}/2)^2$, $(\mathbb{Z}/4)^2 \times \mathbb{Z}/2$, $\mathbb{Z}/4 \times (\mathbb{Z}/2)^3$ và $(\mathbb{Z}/2)^5$.
3. Cả ba nhóm đều có các ước sơ cấp $2, 4, 3, 5$, nên cả ba đẳng cấu với nhau, với các nhân tử bất biến $2, 60$.
:::

::: answer chk:fab-applications
1. Số mũ là $\operatorname{lcm}(4, 6, 10) = 60$, và $(1, 1, 1)$ có cấp 60.
2. Cấp của $2$ là ước của $10$. Vì $2^2 = 4$ và $2^5 = 32 \equiv 10$ không bằng $1$ modulo 11, nên cấp là $10$.
3. $U(45) \cong U(9) \times U(5) \cong \mathbb{Z}/6 \times \mathbb{Z}/4 \cong \mathbb{Z}/2 \times \mathbb{Z}/12$, nhóm này không cyclic. $U(50) \cong U(2) \times U(25) \cong \mathbb{Z}/20$ là nhóm cyclic, vì $50 = 2 \cdot 5^2$.
:::

## Bài tập

::: solution exr:fab-order-36
Vì $36 = 2^2 \cdot 3^2$, có $p(2) \, p(2) = 4$ nhóm:

| các ước sơ cấp | các nhân tử bất biến |
| --- | --- |
| $4, 9$ | $36$ |
| $2, 2, 9$ | $2, 18$ |
| $4, 3, 3$ | $3, 12$ |
| $2, 2, 3, 3$ | $6, 6$ |
:::

::: solution exr:fab-which-iso
Các ước sơ cấp là $2, 4, 3, 3$ với $\mathbb{Z}/6 \times \mathbb{Z}/12$; $2, 4, 9$ với $\mathbb{Z}/2 \times \mathbb{Z}/36$; $4, 2, 9$ với $\mathbb{Z}/4 \times \mathbb{Z}/18$; và $3, 8, 3$ với $\mathbb{Z}/3 \times \mathbb{Z}/24$. Chỉ có $\mathbb{Z}/2 \times \mathbb{Z}/36$ và $\mathbb{Z}/4 \times \mathbb{Z}/18$ là đẳng cấu. Cả hai đều có các nhân tử bất biến $2, 36$.
:::

::: solution exr:fab-convert
1. $2$ giữ nguyên, $6 = 2 \cdot 3$ và $60 = 4 \cdot 3 \cdot 5$. Các ước sơ cấp là $2, 2, 4, 3, 3, 5$.
2. Các hàng là $2, 4$ cho số nguyên tố 2, $3, 9$ cho 3, và $5$ cho 5, được dồn về bên phải. Các cột cho $2 \cdot 3 = 6$ và $4 \cdot 9 \cdot 5 = 180$. Các nhân tử bất biến là $6, 180$, và $6 \cdot 180 = 1080 = 2 \cdot 4 \cdot 3 \cdot 9 \cdot 5$.
:::

::: solution exr:fab-smith-two
Lấy hàng 2 trừ hàng 1 ta được các hàng $(4, 6)$ và $(2, -2)$. Đổi chỗ hai hàng, rồi lấy hàng 2 trừ 2 lần hàng 1 mới: các hàng $(2, -2)$ và $(0, 10)$. Cộng cột 1 vào cột 2: các hàng $(2, 0)$ và $(0, 10)$. Vậy $D = \operatorname{diag}(2, 10)$. Các định thức con cho $\Delta_1 = 2$ và $\Delta_2 = |16 - 36| = 20 = 2 \cdot 10$. Nhóm là $\mathbb{Z}/2 \times \mathbb{Z}/10$, có cấp 20.
:::

::: solution exr:fab-torsion-examples
1. $\{0\} \times \mathbb{Z}/4 \times \mathbb{Z}/6$.
2. $\{1, -1\}$.
3. Nhóm con xoắn của $\mathbb{C}^\times$ là tập tất cả các căn của đơn vị $e^{2\pi i k/n}$. Các phần tử có cấp là ước của 4 là $1, i, -1, -i$.
:::

::: solution exr:fab-primitive-root
Modulo 11, cấp của $2$ là ước của 10, và $2^2 = 4$ và $2^5 \equiv 10$ không bằng $1$, nên cấp là 10. Modulo 13, cấp là ước của 12, và $2^4 = 16 \equiv 3$ và $2^6 = 64 \equiv 12$ không bằng $1$, nên cấp là 12. Modulo 7, $2^3 = 8 \equiv 1$, nên cấp là 3. Modulo 17, $3^8 \equiv 16 \equiv -1$, nên $3$ có cấp 16 và là một căn nguyên thủy. Số $2$ thì không, vì $2^8 = 256 \equiv 1$.
:::

::: solution exr:fab-count
$1000 = 2^3 \cdot 5^3$ cho $p(3)^2 = 9$. $360 = 2^3 \cdot 3^2 \cdot 5$ cho $p(3) \, p(2) \, p(1) = 3 \cdot 2 \cdot 1 = 6$. $p^2 q^3$ cho $p(2) \, p(3) = 2 \cdot 3 = 6$.
:::

::: solution exr:fab-smith-three
Đổi chỗ hàng 1 và hàng 3, để đưa phần tử trụ $2$ vào vị trí $(1, 1)$: các hàng $(2, 6, 10)$, $(4, 8, 6)$, $(6, 4, 2)$. Lấy hàng 2 trừ 2 lần hàng 1 và hàng 3 trừ 3 lần hàng 1, rồi khử hàng đầu tiên bằng các phép biến đổi cột: phần còn lại là $\begin{pmatrix} -4 & -14 \\ -14 & -28 \end{pmatrix}$. Đổi dấu cả hai hàng: $\begin{pmatrix} 4 & 14 \\ 14 & 28 \end{pmatrix}$. Lấy cột 2 trừ 3 lần cột 1 ta được $\begin{pmatrix} 4 & 2 \\ 14 & -14 \end{pmatrix}$. Đổi chỗ hai cột, rồi lấy cột 2 trừ 2 lần cột 1 và hàng 2 cộng 7 lần hàng 1 ta được $\operatorname{diag}(2, 42)$. Vậy $D = \operatorname{diag}(2, 2, 42)$ và $\mathbb{Z}^3 / R(A) \cong \mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/42$. Cấp của nó là $168 = \det A$.
:::

::: solution exr:fab-z3-quotient
Lấy cột 2 và cột 3 trừ cột 1, rồi lấy cột 3 trừ cột 2: $\operatorname{diag}(2, 4, 6)$. Đây chưa phải dạng Smith, vì $4 \nmid 6$. Theo @thm:sdp-crt, $\mathbb{Z}/4 \times \mathbb{Z}/6 \cong \mathbb{Z}/4 \times \mathbb{Z}/2 \times \mathbb{Z}/3 \cong \mathbb{Z}/2 \times \mathbb{Z}/12$. Vậy các nhân tử bất biến là $2, 2, 12$ và các ước sơ cấp là $2, 2, 4, 3$. Cấp là $48 = 2 \cdot 4 \cdot 6$. Các phần tử của $L$ là $(2a, 2a + 4b, 2a + 4b + 6c)$. Bội $k(0, 1, 0)$ nằm trong $L$ khi $a = 0$, $k = 4b$ và $4b + 6c = 0$, tức là khi $k$ là bội của cả 4 và 6. Vậy lớp kề của $(0, 1, 0)$ có cấp 12, bằng số mũ.
:::

::: solution exr:fab-units-small
Theo @cor:sdp-units-crt và @prop:fab-units-structure: $U(15) \cong U(3) \times U(5) \cong \mathbb{Z}/2 \times \mathbb{Z}/4$; $U(16) \cong \mathbb{Z}/2 \times \mathbb{Z}/4$; $U(20) \cong U(4) \times U(5) \cong \mathbb{Z}/2 \times \mathbb{Z}/4$; $U(24) \cong U(8) \times U(3) \cong (\mathbb{Z}/2)^3$. Ba nhóm đầu đẳng cấu với nhau. Nhóm cuối thì không, vì mọi phần tử của nó có cấp nhiều nhất là 2.
:::

::: solution exr:fab-index-triangular
Cho $(x, y)$, chia $y = qc + y'$ với $0 \leq y' < c$, rồi trừ đi $q(b, c)$: kết quả có tọa độ thứ hai là $y'$. Sau đó chia tọa độ thứ nhất của nó cho $a$ và trừ đi một bội của $(a, 0)$, để được $(x', y')$ với $0 \leq x' < a$. Về tính duy nhất, giả sử hai điểm như vậy sai khác nhau $u(a, 0) + v(b, c)$. Các tọa độ thứ hai sai khác nhau $vc$ với $|vc| < c$, nên $v = 0$. Khi đó các tọa độ thứ nhất sai khác nhau $ua$ với $|ua| < a$, nên $u = 0$. Vậy $ac$ điểm này là một hệ đại diện của các lớp kề, và $[\mathbb{Z}^2 : L] = ac$.
:::

::: solution exr:fab-q-not-fg
Cho $q_1, \dots, q_n$ là các phân số, và cho $N$ là một mẫu số chung. Mọi tổ hợp nguyên của các $q_i$ là một phân số $m/N$. Phân số $1/(2N)$ không có dạng này, nên các $q_i$ không sinh ra $\mathbb{Q}$.
:::

::: solution exr:fab-q-not-free
1. Viết $a = r/s$ và $b = t/u$ với $r, t \neq 0$. Khi đó $(ts) a - (ru) b = tr - rt = 0$, và $ts \neq 0$.
2. $\mathbb{Q}$ không xoắn, vì $n q = 0$ với $n \neq 0$ kéo theo $q = 0$. Theo phần 1, một cơ sở có nhiều nhất một phần tử, nên nếu $\mathbb{Q}$ tự do thì nó là nhóm cyclic, và do đó hữu hạn sinh, mâu thuẫn với @exr:fab-q-not-fg. @cor:fab-torsion-free chỉ nói về các nhóm hữu hạn sinh.
:::

::: solution exr:fab-exponent-small
$\mathbb{Z}/4 \times \mathbb{Z}/6$ có số mũ 12, và $(1, 1)$ có cấp 12. $U(21) \cong U(3) \times U(7) \cong \mathbb{Z}/2 \times \mathbb{Z}/6$ có số mũ 6, và $2$ có cấp 6 modulo 21. Các cấp trong $S_4$ là $1, 2, 3$ và $4$, nên số mũ là 12, nhưng không có phần tử nào có cấp 12. Hai nhóm đầu là nhóm abel, như @prop:fab-exponent-element đòi hỏi.
:::

::: solution exr:fab-smith-compute
Dạng Smith là $D = \begin{pmatrix} 2 & 0 & 0 & 0 \\ 0 & 2 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix}$, và `Structure` trả về hạng 2 và các nhân tử bất biến $2, 2$. Vậy $\mathbb{Z}^4 / R(A) \cong \mathbb{Z}^2 \times \mathbb{Z}/2 \times \mathbb{Z}/2$. Các ma trận $P$ và $Q$ phụ thuộc vào các lựa chọn của thuật toán; chương trình kiểm tra $PAQ = D$ và $\det P, \det Q = \pm 1$. Hàng thứ ba của $A$ là tổng của hai hàng đầu, nên các hàng sinh ra một nhóm con hạng 2, và $\Delta_3(A) = 0$. Điều này buộc $d_3 = 0$.
:::

::: solution exr:fab-rank-matrices
1. Đặt các vectơ $\varphi(e_1), \dots, \varphi(e_m)$ làm các hàng của $B$, và các vectơ $\varphi^{-1}(e_1), \dots, \varphi^{-1}(e_n)$ làm các hàng của $C$. Một đồng cấu từ $\mathbb{Z}^m$ được xác định bởi ảnh của các $e_i$, nên $\varphi(x) = xB$ và $\varphi^{-1}(y) = yC$.
2. $x = \varphi^{-1}(\varphi(x)) = xBC$ với mọi $x$, nên $BC = I_m$, và tương tự $CB = I_n$.
3. Trên $\mathbb{Q}$, hạng của một tích không vượt quá hạng của mỗi nhân tử, và hạng của một ma trận $m \times n$ không vượt quá $\min(m, n)$. Từ $BC = I_m$ ta được $m \leq \min(m, n)$, nên $m \leq n$. Từ $CB = I_n$ ta được $n \leq m$.
:::

::: solution exr:fab-full-rank
1. Theo @thm:fab-subgroup-free, $H$ có một cơ sở gồm $k \leq n$ vectơ. Cho $A$ là ma trận $k \times n$ có các hàng là các vectơ này, và cho $PAQ = D$ là dạng Smith của nó. Theo chứng minh của @lem:fab-change-presentation, $H = R(A) = R(D) Q^{-1}$. Các hàng của $D$ là $d_1 e_1, \dots, d_k e_k$, nên các vectơ $d_i e_i Q^{-1}$ sinh ra $H$. Đặt $f_i = e_i Q^{-1}$, các hàng của $Q^{-1}$, chúng tạo thành một cơ sở của $\mathbb{Z}^n$ theo @prop:fab-unimodular. Các $d_i$ khác $0$, vì $k$ vectơ $d_i f_i$ sinh ra một nhóm hạng $k$.
2. Trong cơ sở $f_1, \dots, f_n$, nhóm thương là $\mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_k \times \mathbb{Z}^{n-k}$, nhóm này hữu hạn khi và chỉ khi $k = n$.
:::

::: solution exr:fab-subgroups-all-orders
Viết $G$ dưới dạng tích của các nhóm $\mathbb{Z}/p_i^{a_i}$. Khi đó $m = \prod_i p_i^{b_i}$, trong đó các số mũ $b_i$ có thể chọn với $0 \leq b_i \leq a_i$, vì lũy thừa của mỗi số nguyên tố trong $m$ không vượt quá lũy thừa của nó trong $|G|$. Nhóm cyclic $\mathbb{Z}/p_i^{a_i}$ có nhóm con $\langle p_i^{a_i - b_i} \rangle$ cấp $p_i^{b_i}$, và tích của các nhóm con này có cấp $m$. Nhóm $A_4$ cấp 12 không có nhóm con cấp 6 (@exr:alt-a4-no-six).
:::

::: solution exr:fab-exponent-element
1. $mn(g + h) = n(mg) + m(nh) = 0$, nên cấp $r$ của $g + h$ là ước của $mn$. Từ $r(g + h) = 0$ ta được $rg = -rh \in \langle g \rangle \cap \langle h \rangle$, một nhóm con có cấp là ước của cả $m$ và $n$, nên nó bằng $\{0\}$. Vậy $rg = 0$ và $rh = 0$, do đó $m \mid r$ và $n \mid r$. Vì $\gcd(m, n) = 1$, ta có $mn \mid r$.
2. Số mũ là bội chung nhỏ nhất của các cấp, nên có một phần tử $g$ có cấp $p_i^{a_i} s$ chia hết cho $p_i^{a_i}$. Khi đó $s g$ có cấp đúng bằng $p_i^{a_i}$ theo @prop:grp-order-of-power.
3. Các phần tử ở phần 2 có cấp nguyên tố cùng nhau từng đôi. Theo phần 1, áp dụng $k - 1$ lần, tổng của chúng có cấp $p_1^{a_1} \cdots p_k^{a_k} = e$.
:::

::: solution exr:fab-units-two
1. Với $j = 0$, $5 = 1 + 4$. Nếu $5^{2^j} = 1 + 2^{j+2} u$ với $u$ lẻ, thì
$$ 5^{2^{j+1}} = 1 + 2^{j+3} u + 2^{2j+4} u^2 \equiv 1 + 2^{j+3} u \pmod{2^{j+4}} , $$
vì $2j + 4 \geq j + 4$. Vì $u$ lẻ, $2^{j+3} u \equiv 2^{j+3} \pmod{2^{j+4}}$.
2. Với $j = k - 2$, phần 1 cho $5^{2^{k-2}} \equiv 1 \pmod{2^k}$. Với $j = k - 3$, nó cho $5^{2^{k-3}} \equiv 1 + 2^{k-1} \not\equiv 1 \pmod{2^k}$. Vậy cấp là $2^{k-2}$.
3. Trong $\mathbb{Z}/2 \times \mathbb{Z}/2^{k-2}$ các phần tử cấp 2 là $(1, 0)$, $(0, 2^{k-3})$ và $(1, 2^{k-3})$. Chúng ứng với $-1$, $5^{2^{k-3}} \equiv 2^{k-1} + 1$ và $-(2^{k-1} + 1) \equiv 2^{k-1} - 1$ modulo $2^k$.
:::

::: solution exr:fab-uniqueness-direct
Theo @thm:fab-uniqueness với $j = 1$, $|G[p]| = p^{c_1}$, trong đó $c_1$ là số các $a_i$ thỏa mãn $a_i \geq 1$, tức là số các ước sơ cấp là lũy thừa của $p$. Nhóm $\mathbb{Z}/2 \times \mathbb{Z}/8$ có $|G[2]| = 4$, và $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/4$ có $|G[2]| = 8$, nên chúng không đẳng cấu. Cả $\mathbb{Z}/2 \times \mathbb{Z}/8$ và $\mathbb{Z}/4 \times \mathbb{Z}/4$ đều có $|G[2]| = 4$. Nhưng $|G[4]| = 2 \cdot 4 = 8$ với nhóm thứ nhất và $4 \cdot 4 = 16$ với nhóm thứ hai.
:::

::: solution exr:fab-smith-1861
1. Đặt $y = Q^{-1} x$, đây là một vectơ nguyên khi và chỉ khi $x$ là vectơ nguyên. Khi đó $Ax = b$ trở thành $D y = Pb$, tức là $d_i y_i = (Pb)_i$ với mọi $i$. Mọi $d_i \neq 0$, vì $\det A \neq 0$. Vậy hệ có nghiệm nguyên khi và chỉ khi $d_i \mid (Pb)_i$ với mọi $i$.
2. Đặt $N = |\det A|$. Hệ có nghiệm nguyên khi và chỉ khi $b$ nằm trong nhóm con $A\mathbb{Z}^n$ sinh bởi các cột. Theo @prop:adjugate, $A \operatorname{adj} A = (\det A) I$, nên $N \mathbb{Z}^n \subseteq A \mathbb{Z}^n$. Các $b$ với $0 \leq b_i < N$ là đại diện của $N^n$ lớp kề của $N\mathbb{Z}^n$, và những phần tử nằm trong $A\mathbb{Z}^n$ là đại diện của các lớp kề nằm trong $A\mathbb{Z}^n$. Số các lớp kề đó là $[A\mathbb{Z}^n : N\mathbb{Z}^n] = N^n / N = N^{n-1}$, theo @prop:fab-index-det áp dụng cho ma trận chuyển vị của $A$.
3. Phương trình thứ nhất cho $x = 3 - 2y$, và phương trình thứ hai trở thành $18 - 4y = 10$, nên $y = 2$ và $x = -1$. Trong hệ thứ hai, $2x + 4y$ là số chẵn nên không thể bằng $1$.
:::

::: solution exr:fab-basis-theorem
1. Nếu $G = \langle g \rangle + K$ với $\langle g \rangle \cap K = \{0\}$, thì $G \cong \langle g \rangle \times K$ theo @thm:sdp-internal-direct. Nhóm $K$ nhỏ hơn, nên theo giả thiết quy nạp nó là tích của các nhóm cyclic, và do đó $G$ cũng vậy.
2. Lấy $x \notin \langle g \rangle$, và cho $k \geq 1$ là số nhỏ nhất sao cho $p^k x \in \langle g \rangle$; số này tồn tại vì cấp của $x$ là một lũy thừa của $p$. Đặt $h = p^{k-1} x$. Nếu $p \nmid c$, thì $cg$ có cấp $p^a$, nên $ph = cg$ có cấp $p^a$ và $h$ có cấp $p^{a+1}$, mâu thuẫn với cách chọn $g$.
3. $p h' = ph - cg = 0$, và $h' \notin \langle g \rangle$ vì $h \notin \langle g \rangle$. Vậy $\langle h' \rangle$ có cấp $p$ và chỉ giao $\langle g \rangle$ tại $0$. Nếu $p^{a-1} g \in \langle h' \rangle$, thì nó sẽ nằm trong $\langle g \rangle \cap \langle h' \rangle = \{0\}$, điều này sai. Vậy $g + \langle h' \rangle$ có cấp $p^a$ trong $\bar G = G / \langle h' \rangle$, là cấp lớn nhất có thể. Theo giả thiết quy nạp, $\bar G = \langle \bar g \rangle + \bar K$ với $\langle \bar g \rangle \cap \bar K = \{0\}$. Cho $K$ là nghịch ảnh của $\bar K$ trong $G$. Khi đó $\langle g \rangle + K = G$. Nếu $mg \in K$, thì $m \bar g \in \bar K \cap \langle \bar g \rangle$, nên $m \bar g = 0$, do đó $p^a \mid m$, và $mg = 0$. Vậy $\langle g \rangle \cap K = \{0\}$.
:::

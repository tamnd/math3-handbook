---
title: Nhóm con sinh bởi một tập và nhóm cyclic
source: content/A3-groups/02-subgroups-cosets/02-cos-cyclic.md
source_hash: "75e400ea"
translator: agent
reviewed_by: ""
---

Bắt đầu từ một phần tử $g$ của một nhóm, rồi nhân nó với chính nó và với nghịch đảo của nó. Các lũy thừa $g^n$ tạo thành một nhóm con, nhóm con nhỏ nhất chứa $g$. Trong $\mathbb{Z}/12$ các bội của $4$ cho $\{0, 4, 8\}$, và các bội của $5$ cho cả mười hai lớp. Mục này dựng nhóm con nhỏ nhất chứa một tập cho trước bất kỳ, và nghiên cứu các nhóm mà một phần tử lấp đầy.

## Nhóm con sinh bởi một tập

::: definition def:cos-generated (Nhóm con sinh bởi một tập)
Cho $S$ là một tập con của một nhóm $G$. **Nhóm con sinh bởi** $S$, ký hiệu $\langle S \rangle$, là giao của mọi nhóm con của $G$ chứa $S$. Khi $\langle S \rangle = G$, ta nói $S$ sinh ra $G$, và các phần tử của $S$ là các [phần tử sinh]{.idx} của $G$. Với $S = \{g_1, \dots, g_k\}$ ta viết $\langle g_1, \dots, g_k \rangle$.
:::

::: lean def:cos-generated
:::

Theo @prop:cos-intersection, $\langle S \rangle$ là một nhóm con. Nó chứa $S$, và nó nằm trong mọi nhóm con chứa $S$, nên nó là nhóm con nhỏ nhất như vậy. Mô tả này ngắn, nhưng nó không cho biết các phần tử là gì. Mệnh đề tiếp theo cho biết điều đó.

::: proposition prop:cos-words (Các từ theo các phần tử sinh)
Nhóm con $\langle S \rangle$ là tập mọi tích $s_1^{\epsilon_1} s_2^{\epsilon_2} \cdots s_k^{\epsilon_k}$ với $k \ge 0$, mỗi $s_i$ thuộc $S$ và mỗi $\epsilon_i$ bằng $1$ hoặc $-1$. Tích rỗng, với $k = 0$, là $e$.
:::

::: proof
Gọi $W$ là tập các tích này, các [từ]{.idx} theo $S$. Mọi nhóm con chứa $S$ đều chứa nghịch đảo của các phần tử của $S$ và mọi tích của chúng, nên nó chứa $W$. Do đó $W \subseteq \langle S \rangle$. Ngược lại, $W$ là một nhóm con: nó chứa $e$, tích của hai từ là một từ, và nghịch đảo của một từ là từ $s_k^{-\epsilon_k} \cdots s_1^{-\epsilon_1}$. Nó chứa $S$, nên $\langle S \rangle \subseteq W$.
:::

::: lean prop:cos-words
:::

Trong một nhóm hữu hạn không cần đến các nghịch đảo, vì $s^{-1}$ là một lũy thừa của $s$. Khi đó $\langle S \rangle$ là tập các tích của các phần tử của $S$, đó chính là thứ mà phép tính bao đóng của Chương 1 tính ra. Theo @thm:grp-dihedral-elements, $D_n = \langle r, s \rangle$. Chương 1 cũng đã dựng $S_4$ dưới dạng $\langle (1\ 2\ 3\ 4), (1\ 2) \rangle$.

## Nhóm cyclic

Với một phần tử duy nhất, các từ là các lũy thừa: $\langle g \rangle = \{g^n : n \in \mathbb{Z}\}$, vì theo @prop:grp-exponent-laws mọi tích các bản sao của $g$ và $g^{-1}$ là một lũy thừa của $g$.

::: definition def:cos-cyclic (Nhóm cyclic)
Nhóm con $\langle g \rangle$ là **nhóm con cyclic** sinh bởi $g$. Một nhóm $G$ là một **nhóm cyclic** khi $G = \langle g \rangle$ với một $g$ nào đó thuộc $G$, gọi là một phần tử sinh của $G$.
:::

::: lean def:cos-cyclic
:::

::: proposition prop:cos-cyclic-order (Cấp của một nhóm con cyclic)
Nếu $g$ có cấp $n$ thì $\langle g \rangle = \{e, g, \dots, g^{n-1}\}$ có đúng $n$ phần tử. Nếu $g$ có cấp vô hạn thì các lũy thừa $g^k$ đôi một khác nhau và $\langle g \rangle$ vô hạn.
:::

::: proof
Với cấp hữu hạn, đây là @prop:grp-order-divides: các lũy thừa $e, g, \dots, g^{n-1}$ đôi một khác nhau, và mọi lũy thừa của $g$ là một trong số chúng. Nếu $g^a = g^b$ với $a < b$ thì $g^{b-a} = e$ và $g$ có cấp hữu hạn. Vậy với $g$ có cấp vô hạn, các lũy thừa đôi một khác nhau.
:::

::: lean prop:cos-cyclic-order
:::

Vậy hai cách dùng từ cấp là khớp nhau: cấp của $g$ là cấp của nhóm $\langle g \rangle$. Một nhóm cyclic là nhóm abel, vì $g^a g^b = g^{a+b} = g^b g^a$.

::: example ex:cos-cyclic-groups (Nhóm cyclic và các nhóm khác)
1. $\mathbb{Z} = \langle 1 \rangle = \langle -1 \rangle$ là nhóm cyclic vô hạn. Các phần tử sinh duy nhất của nó là $1$ và $-1$, vì $\langle 2 \rangle = 2\mathbb{Z}$ không chứa $1$.
2. $\mathbb{Z}/n = \langle 1 \rangle$ là nhóm cyclic cấp $n$. Trong $\mathbb{Z}/12$, $\langle 4 \rangle = \{0, 4, 8\}$, $\langle 8 \rangle = \{0, 8, 4\}$ và $\langle 5 \rangle = \mathbb{Z}/12$.
3. $U(5) = \langle 2 \rangle$, vì các lũy thừa của $2$ modulo 5 là $2, 4, 3, 1$. Ở Chương 1 điều này cho $U(5) \cong \mathbb{Z}/4$.
4. $U(8) = \{1, 3, 5, 7\}$ không phải là nhóm cyclic: bình phương của mỗi phần tử bằng $1$, nên mỗi nhóm con cyclic có nhiều nhất 2 phần tử.
5. $D_n$ không phải là nhóm cyclic với $n \ge 3$, vì nó không abel. $V_4$ cũng không, theo lập luận như với $U(8)$.
:::

Mọi nhóm cyclic cấp $n$ đều đẳng cấu với $\mathbb{Z}/n$. Nếu $G = \langle g \rangle$ có cấp $n$ thì ánh xạ $k \mapsto g^k$ là một song ánh từ $\mathbb{Z}/n$ tới $G$ theo @prop:grp-order-divides, và nó biến tổng thành tích theo @prop:grp-exponent-laws. Tương tự, một nhóm cyclic vô hạn đẳng cấu với $\mathbb{Z}$. Vậy, sai khác một đẳng cấu, với mỗi cấp có đúng một nhóm cyclic.

## Các nhóm con của một nhóm cyclic

::: theorem thm:cos-subgroups-of-z (Các nhóm con của nhóm các số nguyên)
Mọi nhóm con $H$ của $\mathbb{Z}$ đều là $n\mathbb{Z}$ với đúng một số nguyên $n \ge 0$.
:::

::: proof
Nếu $H = \{0\}$ thì $H = 0\mathbb{Z}$. Nếu không, $H$ chứa một số nguyên khác không và số đối của nó, nên nó chứa một số nguyên dương. Gọi $n$ là số nguyên dương nhỏ nhất trong $H$, số này tồn tại theo nguyên lý sắp thứ tự tốt của F1. Mọi bội của $n$ nằm trong $H$, nên $n\mathbb{Z} \subseteq H$. Cho $a \in H$. Thuật toán chia (@thm:division-algorithm) cho $a = qn + r$ với $0 \le r < n$. Khi đó $r = a - qn$ nằm trong $H$, và $r < n$, nên $r = 0$ theo cách chọn $n$. Vậy $a \in n\mathbb{Z}$, và $H = n\mathbb{Z}$. Số nguyên $n$ là duy nhất, vì nó là phần tử dương nhỏ nhất của $n\mathbb{Z}$ khi $n \ge 1$.
:::

::: lean thm:cos-subgroups-of-z
:::

Định lý này cho lại đẳng thức Bézout của F1. Tập $a\mathbb{Z} + b\mathbb{Z}$ gồm mọi tổng $ax + by$ là một nhóm con của $\mathbb{Z}$, nên nó là $d\mathbb{Z}$ với một $d \ge 0$ nào đó. Một ước chung của $a$ và $b$ chia hết mỗi $ax + by$, nên nó chia hết $d$, và $d$ chia hết $a$ và $b$ vì chúng nằm trong $d\mathbb{Z}$. Vậy $d = \gcd(a, b)$, và $d = ax + by$ với một $x$, $y$ nào đó.

::: theorem thm:cos-cyclic-subgroups (Các nhóm con của một nhóm cyclic)
Cho $G = \langle g \rangle$ là nhóm cyclic cấp $n$. Mọi nhóm con của $G$ đều là nhóm cyclic, và cấp của nó chia hết $n$. Với mỗi ước $d$ của $n$, $G$ có đúng một nhóm con cấp $d$, cụ thể là $\langle g^{n/d} \rangle$.
:::

::: proof
Cho $H \le G$, và đặt $I = \{k \in \mathbb{Z} : g^k \in H\}$. Theo các quy tắc lũy thừa, $I$ là một nhóm con của $\mathbb{Z}$, và nó chứa $n$, vì $g^n = e$. Theo @thm:cos-subgroups-of-z, $I = m\mathbb{Z}$ với một $m \ge 1$ nào đó, và $m$ chia hết $n$. Mỗi phần tử của $H$ là $g^k$ với $k$ thuộc $m\mathbb{Z}$, nên $H = \langle g^m \rangle$ là nhóm cyclic. Theo @prop:grp-order-of-power, $g^m$ có cấp $n/\gcd(n, m) = n/m$, nên $|H| = n/m$ chia hết $n$.

Giờ cho $d$ chia hết $n$. Nhóm con $\langle g^{n/d} \rangle$ có cấp $n/(n/d) = d$. Nếu $H$ là một nhóm con bất kỳ cấp $d$ thì phần đầu cho $H = \langle g^m \rangle$ với $n/m = d$, nên $m = n/d$, và $H$ chính là nhóm con đó.
:::

::: lean thm:cos-cyclic-subgroups
:::

Vậy các nhóm con của $\mathbb{Z}/12$ tương ứng với các ước 1, 2, 3, 4, 6, 12 của 12, và một nhóm con nằm trong một nhóm con khác khi và chỉ khi cấp của nhóm thứ nhất chia hết cấp của nhóm thứ hai. @fig:cos-lattice-z12 vẽ hai thứ tự này cạnh nhau. Các căn bậc mười hai của đơn vị, tức các đỉnh của một 12-giác đều trên đường tròn đơn vị, tạo thành một nhóm cyclic cấp 12 khác. Các nhóm con của nó là các căn của đơn vị có cấp 1, 2, 3, 4, 6 và 12, mà @fig:cos-roots-subgroups vẽ thành các đa giác đều.

::: figure fig:cos-lattice-z12 {fig=a3-cos-lattice-z12 width=0.85}
Các nhóm con của $\mathbb{Z}/12$ và các ước của 12. Bên trái, một đoạn thẳng đi lên từ $H$ tới $K$ khi $H \le K$ và không có gì ở giữa; bên phải, nó đi lên từ $d$ tới $e$ khi $d$ chia hết $e$. Nhóm con $\langle 12/d \rangle$ cấp $d$ nằm ở vị trí của $d$.
:::

::: figure fig:cos-roots-subgroups {fig=a3-cos-roots-subgroups width=0.95}
Các nhóm con cấp 2, 3, 4 và 6 của các căn bậc mười hai của đơn vị. Mỗi nhóm con là một đa giác đều có một đỉnh tại điểm $1$, và tích của hai căn cộng các góc của chúng.
:::

## Các phần tử sinh của một nhóm cyclic

::: corollary cor:cos-generators (Các phần tử sinh của một nhóm cyclic)
Cho $G = \langle g \rangle$ có cấp $n$. Khi đó $g^k$ sinh ra $G$ khi và chỉ khi $\gcd(n, k) = 1$. Vậy $G$ có đúng $\varphi(n)$ phần tử sinh, trong đó $\varphi$ là hàm phi Euler (@def:euler-phi).
:::

::: proof
Phần tử $g^k$ sinh ra $G$ khi và chỉ khi cấp của nó là $n$. Theo @prop:grp-order-of-power cấp của nó là $n/\gcd(n, k)$, bằng $n$ khi và chỉ khi $\gcd(n, k) = 1$. Trong các số $k = 0, \dots, n-1$, số các $k$ như vậy là $\varphi(n)$.
:::

::: lean cor:cos-generators
:::

Các phần tử sinh của $\mathbb{Z}/12$ là $1$, $5$, $7$ và $11$, và $\varphi(12) = 4$. Đếm các phần tử của $\mathbb{Z}/n$ theo nhóm con mà mỗi phần tử sinh ra cho một công thức cho $\varphi$.

::: proposition prop:cos-phi-sum (Tổng của hàm phi Euler trên các ước)
Với mọi $n \ge 1$, tổng của $\varphi(d)$ trên các ước $d$ của $n$ bằng $n$.
:::

::: proof
Mỗi phần tử $x$ của $\mathbb{Z}/n$ sinh ra một nhóm con cyclic $\langle x \rangle$, có cấp $d$ nào đó chia hết $n$. Theo @thm:cos-cyclic-subgroups, nhóm con đó là nhóm con duy nhất $C_d$ cấp $d$. Vậy các phần tử của $\mathbb{Z}/n$ chia thành các lớp, mỗi lớp ứng với một $d$, và lớp của $d$ là tập các phần tử sinh của $C_d$. Theo @cor:cos-generators lớp đó có $\varphi(d)$ phần tử. Cộng các lớp lại ta được $n$.
:::

::: lean prop:cos-phi-sum
:::

Với $n = 12$: $\varphi(1) + \varphi(2) + \varphi(3) + \varphi(4) + \varphi(6) + \varphi(12) = 1 + 1 + 2 + 2 + 2 + 4 = 12$.

::: check chk:cos-cyclic
1. Hãy liệt kê các phần tử của $\langle 6 \rangle$ và của $\langle 9 \rangle$ trong $\mathbb{Z}/15$.
2. Những phần tử nào sinh ra $\mathbb{Z}/8$?
3. Nhóm $U(9) = \{1, 2, 4, 5, 7, 8\}$ có phải là nhóm cyclic không?
:::

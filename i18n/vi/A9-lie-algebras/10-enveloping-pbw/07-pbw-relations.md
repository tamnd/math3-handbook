---
title: "Phần tử sinh và hệ thức"
source: content/A9-lie-algebras/10-enveloping-pbw/07-pbw-relations.md
source_hash: "1b088571"
translator: agent
reviewed_by: ""
---

## Phép trình bày

Một phép trình bày của một nhóm là một thương của một nhóm tự do (@def:pres-presentation). Với các đại số Lie tự do ta làm được điều tương tự.

::: definition def:pbw-relations (Đại số Lie cho bởi các phần tử sinh và các hệ thức)
Cho $X$ là một tập hợp và $R$ là một tập con của $\mathcal{L}(X)$. Đại số Lie với các phần tử sinh $X$ và các hệ thức $R$ là
$$ \langle X \mid R \rangle = \mathcal{L}(X)/I , $$
trong đó $I$ là iđêan nhỏ nhất của $\mathcal{L}(X)$ chứa $R$. Ta cũng viết một hệ thức dưới dạng một phương trình: $u = v$ thay cho phần tử $u - v$.
:::

::: lean def:pbw-relations
:::

Theo @prop:pbw-free-universal, một đồng cấu $\langle X \mid R \rangle \to M$ cũng chính là một ánh xạ $g \colon X \to M$ sao cho các phần tử $g(x)$ thỏa mãn các hệ thức trong $M$. Mọi đại số Lie có một phép trình bày: lấy một cơ sở $(x_i)$ làm các phần tử sinh và mọi phương trình $[x_i, x_j] = \sum_l c_{ij}^l x_l$ làm các hệ thức. Với $\mathfrak{sl}_2$ điều này nói như sau.

::: proposition prop:pbw-sl2-presentation (Một phép trình bày của $\mathfrak{sl}_2$) {lean="none: an isomorphism from a presented Lie algebra onto sl2; Mathlib does not have it"}
Trên mọi trường $k$, đại số Lie
$$ P = \langle e, h, f \mid [h, e] = 2e, \ [h, f] = -2f, \ [e, f] = h \rangle $$
đẳng cấu với $\mathfrak{sl}_2(k)$.
:::

::: proof
Các ma trận $e$, $h$, $f$ thỏa mãn các hệ thức (@eq:lalg-sl2-table). Vậy có một đồng cấu $\pi \colon P \to \mathfrak{sl}_2(k)$, và nó là toàn ánh. Cho $W \subseteq P$ là không gian sinh bởi các lớp của $e$, $h$, $f$. Theo các hệ thức, móc của hai lớp bất kỳ trong ba lớp nằm trong $W$. Vậy $W$ là một đại số con chứa các phần tử sinh, và $W = P$. Vậy $\dim P \le 3$, và $\pi$ là đơn ánh.
:::

Một đồng cấu lên toàn bộ một đại số đã biết chặn dưới một đại số được trình bày, và việc tính toán với các hệ thức chặn trên nó.

::: example ex:pbw-heisenberg (Đại số Heisenberg)
Cho $P = \langle p, q \mid [p, [p, q]] = 0, \ [q, [p, q]] = 0 \rangle$, và cho $z = [p, q]$. Khi đó $z$ giao hoán với cả hai phần tử sinh. Theo đồng nhất thức Jacobi, các phần tử giao hoán với $z$ lập thành một đại số con, nên $z$ nằm trong tâm. Vậy $P$ sinh bởi $p$, $q$, $z$ như một không gian vectơ. Đại số Heisenberg (@def:lalg-heisenberg) thỏa mãn các hệ thức và có số chiều $3$. Vậy $P$ là đại số Heisenberg. Hai phần tử $[p, [p, q]]$ và $[q, [p, q]]$ sinh ra không gian $\mathcal{L}_3(X)$, nên chúng xóa phần này và mọi phần cao hơn: $\dim P = 2 + 1$.
:::

## Đại số bao của một phép trình bày

Phát biểu tiếp theo biến một câu hỏi về một đại số Lie được trình bày thành một câu hỏi về một đại số kết hợp. Nó dùng phép nhúng $\mathcal{L}(X) \subseteq k\langle X \rangle$ của @thm:pbw-free-envelope.

::: proposition prop:pbw-relations-envelope (Đại số bao của một phép trình bày) {lean="none: needs the enveloping algebra of a quotient Lie algebra, which Mathlib does not describe"}
Cho $(R)$ là iđêan hai phía của $k\langle X \rangle$ sinh bởi $R$. Khi đó $U(\langle X \mid R \rangle) \cong k\langle X \rangle/(R)$.
:::

::: proof
Cho $P = \langle X \mid R \rangle$ và $Q = k\langle X \rangle/(R)$. Các ảnh của $X$ trong đại số Lie $Q$ thỏa mãn các hệ thức. Vậy có một đồng cấu đại số Lie $P \to Q$, và nó mở rộng thành $U(P) \to Q$. Theo chiều kia, đồng cấu $k\langle X \rangle \to U(P)$ với $x \mapsto \iota(x)$ đưa mỗi phần tử của $R$ đến $0$, nên nó cho $Q \to U(P)$. Cả hai ánh xạ hợp giữ cố định các phần tử sinh, nên chúng là các ánh xạ đồng nhất.
:::

Với $\mathfrak{sl}_2$ ta được $U(\mathfrak{sl}_2) = k\langle e, h, f \rangle$ với các hệ thức $he - eh = 2e$, $hf - fh = -2f$ và $ef - fe = h$. Đây là các quy tắc @eq:pbw-sl2-rules. Với đại số Heisenberg ta được đại số có hai phần tử sinh $p$, $q$, trong đó $pq - qp$ giao hoán với $p$ và $q$. Trong đặc số $0$, nếu ta còn đòi hỏi $pq - qp = 1$, thì ta được đại số Weyl (@exr:pbw-weyl-quotient).

Mọi đại số Lie nửa đơn trên $\mathbb{C}$ có một phép trình bày ngắn loại này. Chương 9 viết ra các hệ thức Serre, chỉ dùng các phần tử của ma trận Cartan. Nó cũng nói điều gì được chứng minh về chúng.

::: check chk:pbw-relations
1. $\langle x, y \mid [x, y] = y \rangle$ là đại số Lie nào? Cho biết số chiều của nó.
2. Chứng tỏ rằng $\langle x, y \mid [x, y] = x, \ [x, y] = y \rangle$ bằng $0$.
3. $U(\langle x, y \mid [x, y] = 0 \rangle)$ là đại số nào?
:::

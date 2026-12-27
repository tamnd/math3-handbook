---
title: Định lý đẳng cấu thứ hai và thứ ba
source: content/A3-groups/03-homomorphisms-quotients/06-hom-correspondence.md
source_hash: "d549d2da"
translator: agent
reviewed_by: ""
---

Định lý đẳng cấu thứ nhất có ba định lý đi kèm. Chúng trả lời ba câu hỏi. Điều gì xảy ra với một nhóm con khi ta chia cho một nhóm con chuẩn tắc? Nhóm thương của một nhóm thương là gì? Các nhóm con của một nhóm thương là gì?

## Định lý đẳng cấu thứ hai

::: theorem thm:hom-second-isomorphism (Định lý đẳng cấu thứ hai)
Cho $H$ là một nhóm con và $N$ là một nhóm con chuẩn tắc của $G$. Khi đó $HN = \{hn : h \in H, n \in N\}$ là một nhóm con của $G$, $N$ chuẩn tắc trong $HN$, $H \cap N$ chuẩn tắc trong $H$, và
$$ HN/N \cong H/(H \cap N) . $$
:::

::: lean thm:hom-second-isomorphism
:::

Chứng minh là @exr:hom-second-proof. Kế hoạch là áp dụng định lý đẳng cấu thứ nhất cho ánh xạ $H \to HN/N$, $h \mapsto hN$, ánh xạ này là toàn ánh với hạt nhân $H \cap N$. @fig:hom-diamond vẽ bốn nhóm con thành một hình thoi. Định lý nói rằng hai cạnh đậm cho các nhóm thương đẳng cấu. Với các nhóm hữu hạn, nó cho $|HN| = |H|\,|N|/|H \cap N|$, đó là @prop:cos-product-formula trong trường hợp $N$ chuẩn tắc.

::: figure fig:hom-diamond {fig=a3-hom-diamond width=0.95}
Hình thoi của định lý đẳng cấu thứ hai. Bên trái: các nhóm con $HN$, $H$, $N$ và $H \cap N$, với hai nhóm thương đẳng cấu trên hai cạnh đậm. Bên phải: trường hợp $S_4$, với $H = S_3$ là các hoán vị giữ cố định 4 và $N = V$, khi đó cả hai nhóm thương đều có cấp 6.
:::

::: example ex:hom-s4-mod-v (Nhóm thương của $S_4$ theo $V$)
Trong $S_4$, cho $N = V$, là chuẩn tắc theo @ex:hom-normal-examples, và cho $H = S_3$ là sáu hoán vị giữ cố định 4. Một phần tử của $V$ khác $e$ di chuyển mọi điểm, nên $H \cap V = \{e\}$. Khi đó $|HV| = 6 \cdot 4 / 1 = 24$, nên $HV = S_4$. Định lý cho
$$ S_4/V = HV/V \cong H/\{e\} \cong S_3 . $$
Vậy mỗi lớp kề của $V$ chứa đúng một hoán vị giữ cố định 4. Các phép thử của gói `quotient` kiểm tra điều này trên bảng của $S_4$.
:::

## Định lý đẳng cấu thứ ba

::: theorem thm:hom-third-isomorphism (Định lý đẳng cấu thứ ba)
Cho $K$ và $N$ là các nhóm con chuẩn tắc của $G$ với $K \subseteq N$. Khi đó $N/K$ là một nhóm con chuẩn tắc của $G/K$, và
$$ (G/K)/(N/K) \cong G/N . $$
:::

::: proof
Ánh xạ thương $\pi_N : G \to G/N$ có hạt nhân $N$, chứa $K$. Theo @prop:hom-universal, có một đồng cấu $\psi : G/K \to G/N$ với $\psi(aK) = aN$. Nó là toàn ánh, vì mọi $aN$ đều là một giá trị. Hạt nhân của nó là tập các $aK$ với $a \in N$, tức là $N/K$. Vậy $N/K$ chuẩn tắc trong $G/K$ theo @prop:hom-kernel-normal, và định lý đẳng cấu thứ nhất cho $(G/K)/(N/K) \cong G/N$.
:::

::: lean thm:hom-third-isomorphism
:::

Chẳng hạn, lấy $G = \mathbb{Z}$, $N = 4\mathbb{Z}$ và $K = 12\mathbb{Z}$. Định lý nói rằng $\mathbb{Z}/12$ modulo các bội của 4 là $\mathbb{Z}/4$, điều mà ta đã tìm ra bằng tay trong @ex:hom-quotients. Chia cho $K$ trước rồi chia cho ảnh của $N$ cũng giống như chia cho $N$ ngay một lần.

## Nhóm con của một nhóm thương

::: theorem thm:hom-correspondence (Định lý tương ứng)
Cho $N$ là một nhóm con chuẩn tắc của $G$, với ánh xạ thương $\pi : G \to G/N$. Ánh xạ $H \mapsto H/N = \pi(H)$ là một song ánh từ các nhóm con $H$ của $G$ chứa $N$ tới các nhóm con của $G/N$. Ánh xạ ngược của nó đưa một nhóm con $\bar H$ của $G/N$ tới $\pi^{-1}(\bar H)$. Song ánh này giữ quan hệ bao hàm, nó giữ chỉ số, $[G : H] = [G/N : H/N]$, và $H$ chuẩn tắc trong $G$ khi và chỉ khi $H/N$ chuẩn tắc trong $G/N$.
:::

::: lean thm:hom-correspondence
:::

Chứng minh là @exr:hom-correspondence-proof. Hình minh họa là @fig:hom-correspondence. Phía trên $N = \langle 4 \rangle$ trong $\mathbb{Z}/24$ có ba nhóm con, $\langle 4 \rangle$, $\langle 2 \rangle$ và $\langle 1 \rangle$, và nhóm thương $\mathbb{Z}/4$ có đúng ba nhóm con, xếp thành một dây chuyền. Phần còn lại của dàn của $\mathbb{Z}/24$ không được nhóm thương nhìn thấy.

::: figure fig:hom-correspondence {fig=a3-hom-correspondence width=0.95}
Định lý tương ứng với $G = \mathbb{Z}/24$ và $N = \langle 4 \rangle$. Bên trái: tám nhóm con của $\mathbb{Z}/24$, với ba nhóm con chứa $N$ được tô đặc. Bên phải: ba nhóm con của $(\mathbb{Z}/24)/N \cong \mathbb{Z}/4$, cùng với cấp của chúng. Dây chuyền được tô đặc ở bên trái khớp với dây chuyền ở bên phải.
:::

Định lý tương ứng biến các câu hỏi về một nhóm thương thành các câu hỏi về $G$. Chẳng hạn, các nhóm con của $S_4$ chứa $V$ tương ứng với các nhóm con của $S_4/V \cong S_3$. Có sáu nhóm con như vậy. Ba nhóm con chuẩn tắc $\{e\}$, $A_3$ và $S_3$ của $S_3$ tương ứng với các nhóm con chuẩn tắc $V$, $A_4$ và $S_4$ của $S_4$.

::: check chk:hom-correspondence
1. Những nhóm con nào của $\mathbb{Z}$ chứa $12\mathbb{Z}$? Hãy cho chúng tương ứng với các nhóm con của $\mathbb{Z}/12$.
2. Hãy áp dụng định lý đẳng cấu thứ hai cho $H = \langle 6 \rangle$ và $N = \langle 4 \rangle$ trong $\mathbb{Z}$, viết theo lối cộng.
3. Cho $N \trianglelefteq G$ với $[G : N] = 5$. Có bao nhiêu nhóm con của $G$ chứa $N$?
:::

---
title: "Các nhóm nhỏ, tính bằng tay"
source: content/A8-representations-of-finite-groups/01-representations-modules/07-rgal-small.md
source_hash: "e18d9553"
translator: agent
reviewed_by: ""
---

Bây giờ ta tìm mọi biểu diễn bất khả quy của một vài nhóm nhỏ trên $\mathbb{C}$, sai khác một phép tương đương.

## Nhóm abel

Theo @thm:rgal-abelian-degree-one, một biểu diễn bất khả quy của $C_n = \langle g \rangle$ là một đường thẳng trên đó $g$ tác động bằng một số $\lambda$ với $\lambda^n = 1$. Vậy $\lambda = \zeta^m$ với một $m = 0, \dots, n - 1$, và $n$ biểu diễn này đôi một không tương đương. Nhóm $C_2 \times C_2 = \{1, a, b, ab\}$ có bốn biểu diễn bất khả quy với $a \mapsto \pm 1$ và $b \mapsto \pm 1$.

## Nhóm $S_3$

Cho $V$ là một biểu diễn bất khả quy của $S_3$. Nếu $\dim V = 1$ thì $V$ là biểu diễn tầm thường hoặc biểu diễn dấu, theo @prop:rgal-sign-standard. Bây giờ cho $\dim V \ge 2$, và viết $s = s_1$, sao cho $rs = sr^{-1}$. Cho $v$ là một vectơ riêng của $\rho(r)$, với $\rho(r)v = \lambda v$ và $\lambda^3 = 1$, và đặt $w = \rho(s)v$. Khi đó
$$ \rho(r)w = \rho(rs)v = \rho(sr^{-1})v = \lambda^{-1}w, \qquad \rho(s)w = \rho(s^2)v = v. $$
Vậy không gian $U$ sinh bởi $v$ và $w$ là một biểu diễn con, và $U = V$ vì $V$ bất khả quy. Vì $\dim V \ge 2$, các vectơ $v$ và $w$ là một cơ sở. Nếu $\lambda = 1$ thì $r$ tác động như $I$ và $s$ đổi chỗ $v$ và $w$, nên đường thẳng của $v + w$ là một biểu diễn con, điều này không thể xảy ra. Vậy $\lambda$ là $\omega$ hoặc $\omega^2$, và
$$ r \mapsto \begin{pmatrix} \lambda & 0 \\ 0 & \lambda^{-1} \end{pmatrix}, \qquad s \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}. $$
Đổi chỗ $v$ và $w$ biến $\lambda = \omega$ thành $\lambda = \omega^2$, nên sai khác một phép tương đương chỉ có một biểu diễn như vậy. Mặt phẳng của tam giác bất khả quy và có bậc $2$ (@prop:rgal-s3-irreducible), nên nó chính là biểu diễn này. Như vậy $S_3$ có đúng ba biểu diễn bất khả quy, có bậc $1$, $1$ và $2$.

## Nhóm $D_4$

Cùng lập luận ấy dùng được cho $D_4$, với $r$ cấp $4$ và $srs^{-1} = r^{-1}$. @exr:rgal-linear-d4-q8 tìm ra bốn đặc trưng tuyến tính, cho bởi $r \mapsto \pm 1$ và $s \mapsto \pm 1$. Với một biểu diễn bất khả quy $V$ có bậc ít nhất $2$, một vectơ riêng $v$ của $\rho(r)$ với trị riêng $\lambda$, $\lambda^4 = 1$, và $w = \rho(s)v$ sinh ra $V$. Nếu $\lambda = \pm 1$ thì $\lambda^{-1} = \lambda$, nên $r$ tác động như vô hướng $\lambda$ và đường thẳng của $v + w$ là một biểu diễn con. Vậy $\lambda = \pm i$, và cả hai lựa chọn cho cùng một biểu diễn bậc $2$, đó là hình vuông của @sec:rgal-examples. Hình vuông bất khả quy trên $\mathbb{C}$: một đường thẳng bất biến là một đường thẳng riêng của $s = \operatorname{diag}(1, -1)$, nên nó là đường thẳng của $e_1$ hoặc của $e_2$, và $r$ ánh xạ mỗi đường thẳng này thành đường thẳng kia. Vectơ $v = (1, -i)$ là một vectơ riêng của $r$ với trị riêng $i$, và $sv = (1, i)$, nên hình vuông là trường hợp $\lambda = i$. Vậy $D_4$ có bốn biểu diễn bất khả quy bậc $1$ và một biểu diễn bất khả quy bậc $2$.

## Danh sách đã đầy đủ chưa?

Với $S_3$ và $D_4$, lập luận bắt đầu từ một biểu diễn bất khả quy bất kỳ, nên các danh sách là đầy đủ. Trong trường hợp tổng quát ta cần một phép thử tốt hơn. Để ý rằng $1^2 + 1^2 + 2^2 = 6 = |S_3|$ và $4 \cdot 1^2 + 2^2 = 8 = |D_4|$. Chương 3 chứng minh rằng điều này luôn xảy ra trên $\mathbb{C}$, và số biểu diễn bất khả quy bằng số lớp liên hợp.

## Một đường thẳng không có phần bù

Trên $\mathbb{C}$, mọi biểu diễn của các nhóm này là một tổng trực tiếp của các biểu diễn bất khả quy, như Chương 2 chứng minh. Trên $\mathbb{F}_2$ điều này không đúng với $C_2 = \{1, g\}$. Ma trận
$$ A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} $$
có $A^2 = I$ trên $\mathbb{F}_2$, nên $g \mapsto A$ là một biểu diễn trên $\mathbb{F}_2^2$. Đường thẳng của $e_1$ là một biểu diễn con. Hai đường thẳng còn lại là đường thẳng của $e_2$ và của $e_1 + e_2$, và $A$ đổi chỗ chúng (@fig:rgal-triangular). Vậy không đường thẳng nào là phần bù của đường thẳng của $e_1$, và $\mathbb{F}_2^2$ không là tổng trực tiếp của các biểu diễn bất khả quy. Đây là $\mathbb{F}_2[C_2]$-môđun của A6, @prop:ssm-f2-c2. Chương 2 chỉ ra rằng điều này sai vì $2$, đặc số của trường, chia hết $|C_2|$.

::: figure fig:rgal-triangular {fig=a8-rgal-triangular width=0.95}
Ma trận $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ tác động trên bốn điểm của $\mathbb{F}_2^2$. Nó giữ cố định $00$ và $10$ và đổi chỗ $01$ và $11$. Đường thẳng $\{00, 10\}$ bất biến, còn hai đường thẳng kia $\{00, 01\}$ và $\{00, 11\}$ bị đổi chỗ cho nhau, nên không đường thẳng nào là một phần bù bất biến.
:::

::: check chk:rgal-small
1. Liệt kê các biểu diễn bất khả quy của $C_4$ trên $\mathbb{C}$, và cho biết biểu diễn nào trung thành.
2. Trong biểu diễn của $S_3$ ở trên với $\lambda = \omega$, tìm ma trận của $s r$.
3. Tìm các biểu diễn con của biểu diễn $g \mapsto A$ trên $\mathbb{F}_2$.
:::

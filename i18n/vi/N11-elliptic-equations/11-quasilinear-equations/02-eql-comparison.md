---
title: "So sánh"
source: content/N11-elliptic-equations/11-quasilinear-equations/02-eql-comparison.md
source_hash: "c15aceec"
translator: agent
reviewed_by: ""
---

## Phương trình tựa tuyến tính

::: definition def:eql-quasilinear (Phương trình eliptic tựa tuyến tính)
Một **phương trình eliptic tựa tuyến tính** là phương trình tuyến tính theo các đạo hàm cấp hai, với các hệ số có thể phụ thuộc vào nghiệm và gradient của nghiệm. Ta xét
$$ Qu = - \sum_{i,j=1}^n a_{ij}(\nabla u) \, \partial_{ij} u = 0 , $$ {#eq:eql-quasilinear}
trong đó $a_{ij} = a_{ji} \in C^\infty(\mathbb{R}^n)$ và ma trận $(a_{ij}(p))$ xác định dương với mỗi $p \in \mathbb{R}^n$.
:::

Dạng tổng quát là $-\sum a_{ij}(x, u, \nabla u) \, \partial_{ij} u + b(x, u, \nabla u) = 0$. Dạng @eq:eql-quasilinear có hai ví dụ mà ta cần.

- Phương trình mặt cực tiểu, với $a_{ij}(p) = \delta_{ij} - \frac{p_i p_j}{1 + |p|^2}$.
- Phương trình $\operatorname{div} \nabla G(\nabla u) = 0$ với một mật độ $G \in C^\infty(\mathbb{R}^n)$ mà ma trận $D^2 G(p)$ xác định dương với mỗi $p$. Ở đây $a_{ij} = \partial_{ij} G$ (@eq:edg-nondivergence).

Ta không đòi hỏi một hằng số $a_0 > 0$ dùng chung cho mọi $p$. Định nghĩa chỉ cho điều này với $p$ bị chặn: nếu $|p| \le K$, thì các giá trị riêng của $(a_{ij}(p))$ nằm giữa hai số dương phụ thuộc vào $K$, vì chúng là các hàm liên tục của $p$ trên một tập compact. Do đó một cận của độ dốc rất có giá trị.

Mỗi hàm afin $l(x) = \alpha + \beta \cdot x$ thỏa mãn $Ql = 0$, và nếu $u$ là một nghiệm thì $u + \alpha$ và các bản tịnh tiến $u(\cdot + \tau)$ cũng là nghiệm. @sec:eql-boundary-gradient và @sec:eql-interior-gradient dựa vào ba điều này.

## Hai nghiệm

Phương trình không tuyến tính, nên hiệu của hai nghiệm không thỏa mãn cùng phương trình đó. Nhưng nó thỏa mãn *một* phương trình tuyến tính.

::: theorem thm:eql-comparison (So sánh cho phương trình tựa tuyến tính)
Giả sử $Q$ như trong @def:eql-quasilinear, và $u, v \in C^2(U)$ thỏa mãn $Qu \le Qv$ trong $U$.

1. Nếu $u$ và $v$ liên tục trên $\bar U$ và $u \le v$ trên $\partial U$, thì $u \le v$ trong $U$.
2. Nếu $U$ liên thông, $u \le v$ trong $U$ và $u(x_1) = v(x_1)$ với một $x_1 \in U$ nào đó, thì $u = v$ trong $U$.
:::

::: proof
*Phương trình tuyến tính.* Đặt $w = u - v$. Theo định lý cơ bản của giải tích
$$ a_{ij}(\nabla u) - a_{ij}(\nabla v) = \sum_{k=1}^n \partial_k w \int_0^1 \partial_{p_k} a_{ij} \big( \nabla v + s \nabla w \big) \, ds . $$
Vậy $Qu - Qv = - \sum a_{ij}(\nabla u) \, \partial_{ij} w - \sum \big( a_{ij}(\nabla u) - a_{ij}(\nabla v) \big) \, \partial_{ij} v$ bằng
$$ Lw = - \sum_{i,j} a_{ij}(\nabla u) \, \partial_{ij} w + \sum_k b_k \, \partial_k w , \qquad b_k = - \sum_{i,j} \partial_{ij} v \int_0^1 \partial_{p_k} a_{ij} \big( \nabla v + s \nabla w \big) \, ds . $$ {#eq:eql-linearized}
Theo giả thiết, $Lw \le 0$ trong $U$. Lấy $V \Subset U$. Trên tập compact $\bar V$, các gradient và các đạo hàm cấp hai của $u$ và $v$ bị chặn. Vậy $L$ là eliptic đều trong $V$ với các hệ số bị chặn, và nó không có số hạng cấp không.

*Phần 1.* Giả sử $m = \max_{\bar U} w > 0$. Tập $E = \{ x \in \bar U : w(x) = m \}$ là compact, và nó nằm trong $U$, vì $w \le 0$ trên $\partial U$. Chọn một tập mở $V$ với $E \subset V \Subset U$. Trên $\partial V$ ta có $w < m$. Nhưng theo @thm:emx-weak, $\max_{\bar V} w = \max_{\partial V} w < m$. Đây là một mâu thuẫn.

*Phần 2.* Ở đây $w \le 0$, và $E = \{ x \in U : w(x) = 0 \}$ là một tập đóng trong $U$ và khác rỗng. Lấy $x \in E$ và một hình cầu $V \Subset U$ có tâm $x$. Theo @thm:emx-strong, $w = 0$ trong $V$. Vậy $E$ là tập mở, và $E = U$.
:::

@fig:eql-comparison minh họa cả hai phần. Toán tử $L$ phụ thuộc vào $u$ và $v$, và gần $\partial U$ các hệ số của nó có thể không bị chặn. Chứng minh tránh điều này nhờ tập $V$ bao quanh các điểm mà tại đó giá trị lớn nhất đạt được.

::: figure fig:eql-comparison {fig=n11-eql-comparison width=0.95}
Mặt cắt của hai màng có cùng vòng ngoài. (a) Hai nghiệm có thứ tự trên biên thì vẫn giữ thứ tự đó ở bên trong. (b) Trường hợp không thể xảy ra: $u$ chạm $v$ từ phía dưới tại một điểm trong. Tại điểm này $\nabla u = \nabla v$, và $w = u - v$ là nghiệm của một phương trình tuyến tính và có giá trị lớn nhất ở đó.
:::

::: corollary cor:eql-unique (Tính duy nhất và độ lớn của nghiệm)
Với mỗi $g \in C(\partial U)$ có nhiều nhất một hàm $u \in C^2(U) \cap C(\bar U)$ với $Qu = 0$ trong $U$ và $u = g$ trên $\partial U$. Hàm này thỏa mãn $\min g \le u \le \max g$. Nếu $u$ và $v$ thỏa mãn $Q u = Q v = 0$ và liên tục trên $\bar U$, thì $\max_{\bar U} |u - v| = \max_{\partial U} |u - v|$.
:::

::: proof
Đặt $m = \max_{\partial U} |u - v|$. Hàm $v + m$ là một nghiệm, và $u \le v + m$ trên $\partial U$. Theo @thm:eql-comparison, $u \le v + m$ trong $U$, và tương tự $v \le u + m$. Nếu hai giá trị biên bằng nhau thì $m = 0$. Các cận của $u$ có được nhờ so sánh với các hằng số $\min g$ và $\max g$.
:::

Vậy bước 1 của kế hoạch đã xong, và không cần điều kiện nào trên $U$.

::: example ex:eql-two-films (Sợi dây dịch đi một milimét)
Hai sợi dây phía trên cùng một đường cong $\partial U$ có độ cao sai khác nhau không quá $1$ mm. Khi đó độ cao của hai màng sai khác nhau không quá $1$ mm, tại mỗi điểm và với mọi hình dạng của hai sợi dây. Các gradient có thể sai khác nhau nhiều hơn. Gần một điểm biên, @cor:eql-unique không cho một cận nào của các gradient này.
:::

Dạng của phương trình có vai trò quan trọng trong chứng minh. Nếu phương trình chứa chính $u$ với dấu không thuận lợi, thì có thể có hai nghiệm với cùng giá trị biên, như đối với phương trình tuyến tính với $c < 0$. Trong @exr:eql-no-comparison có một ví dụ với công thức tường minh.

::: check chk:eql-comparison
1. Giả sử $u$ là một nghiệm của phương trình mặt cực tiểu trong $U$. Những bội $tu$ nào cũng là nghiệm?
2. Toán tử $L$ trong @eq:eql-linearized là gì nếu $Q = -\Delta$?
3. Vì sao ta cần $V$ trong chứng minh của phần 1? Những hệ số nào có thể không bị chặn trong $U$?
4. Giả sử $u$ và $v$ là hai nghiệm trong một tập $U$ liên thông với $u \le v$ và $u \ne v$. Chúng có thể bằng nhau tại một điểm của $U$ không?
:::

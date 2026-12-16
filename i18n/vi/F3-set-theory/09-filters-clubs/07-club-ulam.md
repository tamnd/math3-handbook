---
title: Định lý Ulam
source: content/F3-set-theory/09-filters-clubs/07-club-ulam.md
source_hash: "eee5096d"
translator: agent
reviewed_by: ""
---

Độ đo Lebesgue cho mỗi tập con của $[0, 1]$ trong một họ lớn một kích thước giữa $0$ và $1$, và kích thước cộng được qua đếm được tập rời nhau. Liệu mỗi tập con của một tập có thể nhận một kích thước với các tính chất này không? Ta đặt câu hỏi cho các độ đo chỉ nhận giá trị $0$ và $1$. Trên $\omega_1$, câu trả lời là không.

::: theorem thm:club-ulam (Định lý Ulam)
Giả sử tiên đề chọn. Không có hàm $\mu : \mathcal{P}(\omega_1) \to \{0, 1\}$ nào có ba tính chất sau.

1. $\mu(\omega_1) = 1$.
2. $\mu(\{\alpha\}) = 0$ với mỗi $\alpha < \omega_1$.
3. $\mu(\bigcup_n A_n) = \sum_n \mu(A_n)$ với mỗi dãy $(A_n)_{n \in \omega}$ các tập con đôi một rời nhau của $\omega_1$.
:::

Trước hết ta biến $\mu$ thành một siêu lọc. Đặt $U = \{A : \mu(A) = 1\}$. Theo tính chất 3, $\mu(A) + \mu(\omega_1 \setminus A) = 1$, nên $U$ chứa $A$ hoặc phần bù của nó, và không chứa cả hai. Nếu $A \subseteq B$ thì $\mu(B) = \mu(A) + \mu(B \setminus A) \ge \mu(A)$. Một hợp đếm được các tập có độ đo $0$ có độ đo $0$: hãy viết nó thành một hợp rời các tập con của các tập đã cho. Vậy $U$ là một siêu lọc đóng với các giao đếm được, theo luật De Morgan, và nó không chứa tập một phần tử nào. Ngược lại, một siêu lọc như thế cho một $\mu$ có ba tính chất. Vậy @thm:club-ulam nói điều sau:

*Không có siêu lọc không chính nào trên* $\omega_1$ *đóng với các giao đếm được.*

Một siêu lọc $U$ như thế sẽ không chứa tập đếm được $A$ nào. Tập $\omega_1 \setminus A$ là giao của đếm được các tập $\omega_1 \setminus \{\alpha\}$ với $\alpha \in A$, mỗi tập đều thuộc $U$. Vậy $\omega_1 \setminus A \in U$. Cùng lập luận đó chỉ ra rằng nếu một hợp đếm được $\bigcup_n A_n$ thuộc $U$ thì có một $A_n$ thuộc $U$.

::: proof
Giả sử $U$ là một siêu lọc không chính trên $\omega_1$ đóng với các giao đếm được. Mỗi $\beta < \omega_1$ là đếm được. Nhờ tiên đề chọn, ta cố định với mỗi $\beta$ một đơn ánh $f_\beta : \beta \to \omega$. Với $\alpha < \omega_1$ và $n \in \omega$, đặt
$$
A_{\alpha, n} = \{\beta < \omega_1 : \alpha < \beta \text{ và } f_\beta(\alpha) = n\}.
$$ {#eq:club-ulam-matrix}
Đây là *ma trận Ulam*, được vẽ trong @fig:club-ulam-matrix. Nó có hai tính chất.

1. *Các tập trong một hàng rời nhau.* Cho $\alpha \ne \alpha'$. Nếu $\beta \in A_{\alpha, n} \cap A_{\alpha', n}$ thì $f_\beta(\alpha) = f_\beta(\alpha') = n$, điều này không thể xảy ra vì $f_\beta$ là đơn ánh.
2. *Một cột phủ gần như toàn bộ* $\omega_1$. Với $\alpha$ cố định, $\bigcup_n A_{\alpha, n} = \{\beta : \beta > \alpha\}$, và phần bù $\alpha + 1$ của nó đếm được.

Theo tính chất 2, $\bigcup_n A_{\alpha, n} \in U$ với mỗi $\alpha$. Vậy có một $A_{\alpha, n}$ thuộc $U$. Gọi $n_\alpha$ là $n$ nhỏ nhất như thế. Ánh xạ $\alpha \mapsto n_\alpha$ đi từ $\omega_1$ vào $\omega$, nên nó không phải là đơn ánh, và có $\alpha \ne \alpha'$ với $n_\alpha = n_{\alpha'} = n$. Khi đó $A_{\alpha, n}$ và $A_{\alpha', n}$ đều thuộc $U$, và chúng rời nhau theo tính chất 1. Điều này không thể xảy ra.
:::

::: figure fig:club-ulam-matrix {fig=f3-club-ulam-matrix width=0.8}
Ma trận Ulam: một hàng cho mỗi $n \in \omega$ và một cột cho mỗi $\alpha < \omega_1$. Các tập $A_{\alpha, n}$ trong một hàng đôi một rời nhau. Các tập trong một cột phủ mọi $\beta > \alpha$. Nếu $U$ chọn một tập từ mỗi cột, được tô màu, thì có hai lựa chọn nằm trong cùng một hàng.
:::

Vậy bộ lọc club trên $\omega_1$ không phải là một siêu lọc: nó đóng với các giao đếm được theo @thm:club-club-filter, và nó không chứa tập đếm được nào. Ma trận Ulam chứng minh được nhiều hơn. Với $\alpha$ cố định, hợp $\bigcup_n A_{\alpha, n}$ chứa một đuôi, nên nó là tập dừng, và theo Mục 9.5 có một $A_{\alpha, n}$ là tập dừng. Lấy $n$ nhỏ nhất như thế làm $n_\alpha$. Theo @prop:cho-countable-union, $\omega_1$ không phải là một hợp đếm được các tập đếm được, nên có không đếm được $\alpha$ có cùng $n_\alpha$. Các tập $A_{\alpha, n}$ của chúng đôi một rời nhau và là tập dừng. Vậy $\omega_1$ là hợp của $\aleph_1$ tập dừng đôi một rời nhau và một tập còn lại.

Cùng chứng minh đó đúng với mỗi bản số kế tiếp $\lambda^+$ thay cho $\omega_1$, với các đơn ánh $f_\beta : \beta \to \lambda$ (@exr:club-ulam). Một bản số không đếm được $\kappa$ mang một siêu lọc không chính đóng với giao của ít hơn $\kappa$ tập được gọi là *đo được*. Định lý Ulam nói rằng $\omega_1$ không đo được, và @exr:club-ulam nói điều tương tự cho mỗi bản số kế tiếp.

::: check chk:club-ulam
1. Đặt $\mu(A) = 1$ nếu $\omega_1 \setminus A$ đếm được, và $\mu(A) = 0$ nếu ngược lại. Tính chất nào của @thm:club-ulam không thỏa?
2. Những $\beta$ nào thuộc $\bigcup_n A_{5, n}$? Liệu $A_{5, n}$ có thể rỗng với một $n$ nào đó không?
3. Chứng minh dùng tiên đề chọn ở đâu?
:::

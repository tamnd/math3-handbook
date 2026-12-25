---
title: "Các nhóm Whitehead"
source: content/F9-forcing/09-martins-axiom/10-itma-whitehead.md
source_hash: "b68b8d59"
translator: agent
reviewed_by: ""
---

## Một câu hỏi của đại số mà ZFC không trả lời được {#sec:itma-whitehead-link link=A10}

Mục này nối chương này với phần đại số đồng điều của A10, và phần còn lại của cuốn sách không phụ thuộc vào mục này. Mọi nhóm ở đây đều là nhóm abel và được viết với dấu $+$. Một nhóm là *tự do* nếu nó có một cơ sở: mỗi phần tử viết được theo đúng một cách thành một tổng các bội nguyên của hữu hạn phần tử cơ sở.

Cho $f: B \to A$ là một đồng cấu lên $A$. Một *phép tách* của $f$ là một đồng cấu $g: A \to B$ với $f(g(a)) = a$ với mọi $a \in A$. Nếu $A$ tự do, thì mỗi $f$ như vậy có một phép tách: chọn một giá trị cho mỗi phần tử cơ sở. Một nhóm $A$ là một **nhóm Whitehead** nếu mỗi đồng cấu lên $A$ có hạt nhân đẳng cấu với $\mathbb{Z}$ đều có một phép tách. Vậy các nhóm tự do là nhóm Whitehead. Whitehead hỏi liệu mọi nhóm Whitehead có tự do hay không. Với các nhóm đếm được, câu trả lời là có. Với lực lượng $\aleph_1$, Shelah chỉ ra rằng hai tiên đề của cuốn sách này quyết định câu hỏi, theo hai hướng khác nhau.

::: theorem thm:itma-shelah-whitehead (Shelah)
1. Nếu $\mathbf{V} = \mathbf{L}$, thì mỗi nhóm Whitehead có lực lượng $\aleph_1$ đều tự do.
2. Nếu $\mathrm{MA}(\aleph_1)$ đúng, thì có một nhóm Whitehead có lực lượng $\aleph_1$ mà không tự do.
:::

Ta phát biểu định lý này mà không chứng minh; xem [@shelah1974]. Nhưng ta chứng minh bước mà ở đó phần 1 gặp ◊. Bước này phá hủy một phép tách cho trước.

::: lemma lem:itma-whitehead-step (Một bước)
Cho $A_0 \subseteq A_1$ là các nhóm sao cho $A_1 / A_0$ không phải là một nhóm Whitehead. Cho $f_0: B_0 \to A_0$ là một đồng cấu lên $A_0$ với hạt nhân $Z \cong \mathbb{Z}$, và cho $g_0$ là một phép tách của $f_0$. Khi đó có một nhóm $B_1 \supseteq B_0$ và một đồng cấu $f_1$ từ $B_1$ lên $A_1$ mở rộng $f_0$ và có cùng hạt nhân $Z$, sao cho không có phép tách nào của $f_1$ mở rộng $g_0$.
:::

::: proof
Đặt $C = A_1 / A_0$. Có một đồng cấu $h: E \to C$ lên $C$ không có phép tách, với hạt nhân đẳng cấu với $\mathbb{Z}$. Ta có thể giả sử rằng hạt nhân này là $Z$. Đặt
$$ B_1 = \{(e, a) \in E \times A_1 : h(e) = a + A_0\}, \qquad f_1(e, a) = a . $$
Vì $h$ là toàn ánh, $f_1$ là ánh xạ lên $A_1$. Hạt nhân của nó gồm các cặp $(z, 0)$ với $z \in Z$.

Mỗi phần tử của $B_0$ có đúng một dạng $z + g_0(a)$ với $z \in Z$ và $a \in A_0$. Ánh xạ $z + g_0(a) \mapsto (z, a)$ là một đồng cấu đơn ánh từ $B_0$ vào $B_1$, vì $h(z) = 0 = a + A_0$. Ta dùng ánh xạ này để xem $B_0$ là một nhóm con của $B_1$. Khi đó $f_1$ mở rộng $f_0$, và $g_0(a) = (0, a)$.

Giả sử có một phép tách $g_1$ của $f_1$ mở rộng $g_0$. Khi đó $g_1(a) = (u(a), a)$ với một đồng cấu $u: A_1 \to E$ thỏa mãn $h(u(a)) = a + A_0$, và $u(a) = 0$ với $a \in A_0$. Vậy $u$ xác định một đồng cấu $\bar{u}: C \to E$ cho bởi $\bar{u}(a + A_0) = u(a)$, và $h(\bar{u}(c)) = c$. Đây là một phép tách của $h$, mà $h$ không có phép tách nào.
:::

Sau đây là cách mà ◊ dùng bổ đề này. Cho $A$ là hợp của một xích tăng các nhóm tự do đếm được $A_\alpha$ với $\alpha < \omega_1$, trong đó ta lấy hợp ở các chỗ giới hạn, và giả sử $A_{\alpha + 1} / A_\alpha$ không phải là một nhóm Whitehead với mỗi số thứ tự giới hạn $\alpha$. Ta xây dựng $f_\alpha: B_\alpha \to A_\alpha$ theo từng bước. Một phép tách của ánh xạ cuối cùng $f$ sẽ là một tập có lực lượng $\aleph_1$, và ta không thể phá hủy lần lượt tất cả $2^{\aleph_1}$ ứng viên. Nhưng ◊ đoán được phần dưới $\alpha$ của mỗi ứng viên với một số thứ tự giới hạn $\alpha$ nào đó, và ở bước này, bổ đề phá hủy ứng viên ấy. Vậy $f$ không có phép tách, và $A$ không phải là một nhóm Whitehead. Đối với phần 1, ta cần một dạng của ◊ cho mỗi tập dừng, và dạng này cũng đúng trong $\mathbf{L}$.

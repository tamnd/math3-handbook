---
title: Nhóm đối xứng từ các vị trí kề nhau
source: content/F14-monoidal-categories/05-braided-categories/04-brcr-symmetric-group.md
source_hash: "479676b0"
translator: agent
reviewed_by: ""
---

Bây giờ hãy quên đi sợi nào nằm phía trước. Khi đó một chỗ giao cắt làm hai lần là phần tử đơn vị, nên $s_i^2 = 1$. Các quan hệ mới này, cùng với các quan hệ bện, có cho nhóm đối xứng không, hay ta cần thêm quan hệ?

::: theorem thm:brcr-symmetric-presentation (Trình bày của nhóm đối xứng)
Cho $n \ge 1$. Nhóm đối xứng $S_n$ có các phần tử sinh $s_i = (i \ \ i + 1)$ với $1 \le i \le n - 1$ và các quan hệ @eq:brcr-braid-relations và $s_i^2 = 1$.
:::

Các chuyển vị $(i \ \ i + 1)$ thỏa các quan hệ này và sinh ra $S_n$. Vậy nhóm có trình bày này ít nhất cũng lớn bằng $S_n$. Để thấy rằng nó không lớn hơn, ta đếm các lớp kề, trước hết với $n = 4$.

::: example ex:brcr-cosets (Bốn phần tử)
Cho $\Gamma$ là nhóm có các phần tử sinh $s_1, s_2, s_3$ và các quan hệ của định lý với $n = 4$, và cho $H$ là nhóm con sinh bởi $s_1$ và $s_2$. Ta xét bốn phần tử $p_1 = s_1 s_2 s_3$, $p_2 = s_2 s_3$, $p_3 = s_3$ và $p_4 = 1$. Khi xem như hoán vị, $p_k$ gửi 4 tới $k$. Nếu ta nhân một lớp kề $p_k H$ về bên trái với một phần tử sinh, ta lại được một trong bốn lớp kề ấy. Chẳng hạn, $s_1 p_2 H = p_1 H$ và $s_1 p_3 H = s_3 s_1 H = p_3 H$. Ta cũng có $s_2 p_1 H = s_2 s_1 s_2 s_3 H = s_1 s_2 s_1 s_3 H = s_1 s_2 s_3 s_1 H = p_1 H$. @fig:brcr-cosets cho thấy cả mười hai tích. Vậy bốn lớp kề là đủ, và $\lvert \Gamma \rvert \le 4 \, \lvert H \rvert$.
:::

::: figure fig:brcr-cosets {fig=f14-brcr-cosets width=0.85}
Bốn lớp kề $p_k H$ với $n = 4$, xếp thành một hàng. Một cạnh có nhãn $s_i$ nối hai lớp kề được phần tử sinh $s_i$ đổi chỗ cho nhau, và một khuyên có nghĩa là $s_i$ giữ nguyên lớp kề đó. Mọi hoán vị trong lớp kề $p_k H$ đều gửi 4 tới $k$, nên hình này cũng là tác động của $s_1, s_2, s_3$ lên các số $1, 2, 3, 4$.
:::

::: proof
*Chứng minh @thm:brcr-symmetric-presentation.* Cho $\Gamma_n$ là nhóm có trình bày này. Ánh xạ $\Gamma_n \to S_n$, $s_i \mapsto (i \ \ i + 1)$, tồn tại theo @thm:pres-dyck và theo phép tính cho @prop:brcr-first-maps, và nó là toàn ánh theo @prop:alt-transpositions-generate. Vậy ta chỉ cần chứng minh $\lvert \Gamma_n \rvert \le n!$. Ta dùng quy nạp theo $n$. Với $n = 1$, nhóm này là tầm thường.

Cho $n \ge 2$, và cho $H$ là nhóm con của $\Gamma_n$ sinh bởi $s_1, \dots, s_{n - 2}$. Các phần tử này thỏa các quan hệ của $\Gamma_{n - 1}$. Vậy $H$ là một ảnh của $\Gamma_{n - 1}$ và $\lvert H \rvert \le (n - 1)!$. Với $1 \le k \le n$, đặt $p_k = s_k s_{k + 1} \cdots s_{n - 1}$, trong đó $p_n = 1$.

*Khẳng định.* Với mọi $j$ và $k$, phần tử $s_j p_k$ nằm trong một trong các lớp kề $p_1 H, \dots, p_n H$. Có bốn trường hợp.

- Nếu $j = k - 1$ thì $s_{k - 1} p_k = p_{k - 1}$.
- Nếu $j = k$ thì $s_k p_k = s_k^2 \, p_{k + 1} = p_{k + 1}$.
- Nếu $j < k - 1$ thì $s_j$ giao hoán với mỗi chữ của $p_k$. Vậy $s_j p_k = p_k s_j$, và $s_j \in H$ vì $j \le n - 2$.
- Nếu $j > k$ thì $s_j$ giao hoán với $s_k, \dots, s_{j - 2}$. Ta dời nó sang phải cho đến khi nó gặp $s_{j - 1} s_j$, và $s_j s_{j - 1} s_j = s_{j - 1} s_j s_{j - 1}$. Chữ cuối $s_{j - 1}$ giao hoán với $s_{j + 1}, \dots, s_{n - 1}$ và dời về cuối. Vậy $s_j p_k = p_k s_{j - 1}$, và $s_{j - 1} \in H$.

Theo khẳng định, hợp $U = p_1 H \cup \dots \cup p_n H$ thỏa $s_j U \subseteq U$ với mỗi $j$. Vì $s_j^{-1} = s_j$, mỗi phần tử của $\Gamma_n$ là một tích các phần tử sinh. Tập $U$ chứa $1 = p_n$, nên $U = \Gamma_n$. Do đó $\lvert \Gamma_n \rvert \le n \, \lvert H \rvert \le n \cdot (n - 1)! = n!$.
:::

Trong khẳng định trên, quan hệ $s_i^2 = 1$ chỉ được dùng trong một trường hợp, $j = k$. Hạt nhân của $\pi \colon B_n \to S_n$ là nhóm các *bện thuần*, trong đó mỗi sợi trở về vị trí của nó.

::: corollary cor:brcr-pure (Hạt nhân của ánh xạ hoán vị)
Hạt nhân của $\pi \colon B_n \to S_n$ là nhóm con chuẩn tắc nhỏ nhất của $B_n$ chứa $s_1^2, \dots, s_{n - 1}^2$. Các phần tử của nó là các tích của những phần tử $g s_i^{2} g^{-1}$ và $g s_i^{-2} g^{-1}$ với $g \in B_n$.
:::

::: proof
Cho $N$ là nhóm con chuẩn tắc nhỏ nhất này. Khi đó $B_n / N$ được cho bởi các phần tử sinh $s_i$ với các quan hệ bện và $s_i^2 = 1$. Theo @thm:brcr-symmetric-presentation, ánh xạ $B_n / N \to S_n$ là một đẳng cấu, nên $N = \ker \pi$. Các tích trong phát biểu lập thành một nhóm con, phép liên hợp bảo toàn nó, và mỗi nhóm con chuẩn tắc chứa mọi $s_i^2$ đều chứa nó. Vậy nó là $N$.
:::

Nói bằng lời: hai bện có cùng hoán vị khi và chỉ khi có thể biến bện này thành bện kia bằng cách đổi vai trò giữa sợi nằm phía trước và sợi nằm phía sau ở một số chỗ giao cắt.

::: check chk:brcr-symmetric-group
1. Trong $\Gamma$ của @ex:brcr-cosets, tìm $h \in H$ sao cho $s_3 p_1 = p_1 h$.
2. Viết các phần tử của $S_3$ dưới dạng $p_k h$ với $k \in \{1, 2, 3\}$ và $h \in \{1, s_1\}$.
:::

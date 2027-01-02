---
title: "Tính phân phối của tương đẳng dẫn tới đâu"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/09-jns-next.md
source_hash: "6cb4ece0"
translator: agent
reviewed_by: ""
---

@fig:jns-hierarchy tập hợp các điều kiện của Chương 8 và của chương này. Mỗi mũi tên là một phép kéo theo đã được chứng minh trong hai chương đó. Một hạng thức Pixley tồn tại khi và chỉ khi đa tạp là đa tạp số học (@thm:jns-pixley). Theo định nghĩa, các đa tạp số học có tương đẳng giao hoán và có tương đẳng phân phối. Một hạng thức đa số là một hạng thức gần nhất trí, và một hạng thức gần nhất trí cho tính phân phối (@prop:jns-nu-cd). Tính giao hoán và tính phân phối đều cho tính môđula (@cor:mlc-cp-modular, và mỗi dàn phân phối đều môđula).

::: figure fig:jns-hierarchy {fig=a14-jns-hierarchy width=0.9}
Các điều kiện của Chương 8 và Chương 9. Một mũi tên từ một điều kiện đến một điều kiện khác có nghĩa là mỗi đa tạp có tính chất thứ nhất thì có tính chất thứ hai. CP, CD và CM là viết tắt của có tương đẳng giao hoán, có tương đẳng phân phối và có tương đẳng môđula.
:::

Không mũi tên một chiều nào đảo ngược được. Các dàn có tương đẳng phân phối và không có tương đẳng giao hoán (@ex:mlc-chain-three). Các nhóm có tương đẳng giao hoán và không có tương đẳng phân phối (@ex:jns-groups). Một hạng thức đa số cho các hạng thức gần nhất trí với mỗi số ngôi lớn hơn, nhưng @exr:jns-nu-not-majority cho thấy số ngôi $4$ không cho số ngôi $3$. Các mũi tên từ CP và từ CD đến CM cũng không đảo ngược được. Các nhóm có tương đẳng môđula và không có tương đẳng phân phối. Các dàn có tương đẳng môđula và không có tương đẳng giao hoán.

Mũi tên từ các hạng thức gần nhất trí đến tính phân phối cũng không đảo ngược được. Cho $\mathbf{2}_\to$ là đại số kéo theo của @ex:mlc-implication, với $a \to b = a' \vee b$. Trên $\{0, 1\}$, ta có $0 \to a = 1$, $1 \to a = a$, $a \to 1 = 1$, $a \to a = 1$ và $(a \to b) \to b = a \vee b$. Đặt
$$ t_1 = (z \to (y \to x)) \to x , \qquad t_2 = (x \to y) \to z . $$
Trong $\mathbf{2}_\to$, $t_1(x, y, x) = 1 \to x = x$ và $t_1(x, x, y) = 1 \to x = x$. Kiểm tra các trường hợp $x = 0$ và $x = 1$ cho $t_2(x, y, x) = (x \to y) \to x = x$. Ngoài ra $t_2(x, x, y) = y$, và $t_1(x, y, y) = (y \to x) \to x = x \vee y = t_2(x, y, y)$. Bảng sau cho mọi giá trị của ba dạng này trên $\{0, 1\}$.

| $x y$ | $t_1(x, y, x)$ | $t_2(x, y, x)$ | $t_1(x, x, y)$ | $t_2(x, x, y)$ | $t_1(x, y, y)$ | $t_2(x, y, y)$ |
|---|---|---|---|---|---|---|
| $00$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $01$ | $0$ | $0$ | $0$ | $1$ | $1$ | $1$ |
| $10$ | $1$ | $1$ | $1$ | $0$ | $1$ | $1$ |
| $11$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |

Vậy $x, t_1, t_2, z$ là các hạng thức Jónsson cho $\mathbf{2}_\to$ với $n = 3$. Theo @lem:hsp-identities-preserved, chúng là các hạng thức Jónsson cho $\mathsf{V}(\mathbf{2}_\to)$, nên đa tạp này có tương đẳng phân phối theo @thm:jns-jonsson-terms.

$\mathsf{V}(\mathbf{2}_\to)$ không có hạng thức gần nhất trí nào. Gọi biến ở đầu bên phải của một hạng thức là biến cuối của nó. Mỗi hạng thức không phải là một biến nhận giá trị $1$ trong $\mathbf{2}_\to$ khi biến cuối của nó bằng $1$. Điều này suy ra bằng quy nạp theo hạng thức: với $s \to u$, hoặc $u$ là biến đó, hoặc $u$ nhận giá trị $1$, và $a \to 1 = 1$. Cho $t$ là một hạng thức gần nhất trí có số ngôi $d + 1 \geq 3$. Nó không phải là một biến $x_j$, vì $y$ ở vị trí $j$ cho giá trị $y$. Cho $x_i$ là biến cuối của nó. Đặt $x_i = 1$ và mọi biến khác bằng $0$. Khi đó @eq:jns-nu cho giá trị $0$, nhưng $t$ nhận giá trị $1$.

## Cơ sở hữu hạn

Một đa tạp $\mathcal{V}$ có lý thuyết đẳng thức *có cơ sở hữu hạn* khi có ít nhất một tập hữu hạn $\Sigma$ các đồng nhất thức sao cho $\operatorname{Mod} \Sigma = \mathcal{V}$. Một đa tạp là *hữu hạn sinh* khi nó là $\mathsf{V}(\mathcal{K})$ với một tập hữu hạn $\mathcal{K}$ các đại số hữu hạn. Không phải mọi đại số hữu hạn đều có lý thuyết đẳng thức có cơ sở hữu hạn. Burris và Sankappanavar kể ra hai ví dụ [@burrissankappanavar1981, Chapter V, §4, p. 227]. Lyndon tìm ra một ví dụ có bảy phần tử năm 1954, và Murskiĭ tìm ra một ví dụ có ba phần tử năm 1965. Bổ đề Jónsson là công cụ chính của định lý sau, mà sách này phát biểu không kèm chứng minh.

> **Định lý Baker.** Nếu $\mathcal{V}$ là một đa tạp hữu hạn sinh, có tương đẳng phân phối và có ngôn ngữ hữu hạn, thì $\mathcal{V}$ có lý thuyết đẳng thức có cơ sở hữu hạn [@burrissankappanavar1981, Chapter V, Theorem 4.18, p. 237].

Baker chứng minh định lý này năm 1977 [@baker1977]; sách này đã không mở bài báo đó. Chứng minh của Burris và Sankappanavar bắt đầu từ nhận xét sau @thm:jns-jonsson-lemma. Mỗi thành viên bất khả quy trực tiếp con hữu hạn của $\mathcal{V}$ nằm trong $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$, và do đó nằm trong $\mathsf{HS}(\mathcal{K})$. Vậy, sai khác một đẳng cấu, các thành viên này là một số hữu hạn đại số hữu hạn. Theo định lý, $\mathsf{V}(L)$ có lý thuyết đẳng thức có cơ sở hữu hạn với mỗi dàn hữu hạn $L$.

## Vượt ra ngoài tính phân phối

Chứng minh của bổ đề Jónsson dùng tính phân phối của $\operatorname{Con} B$ ở Bước 3, và đây là chỗ duy nhất mà chứng minh dùng đến nó. Lý thuyết các đa tạp có tương đẳng môđula cần hoán tử của các tương đẳng, và sách này không bàn đến hoán tử. Tính phân phối và tính môđula là các đồng nhất thức tương đẳng: các đồng nhất thức dàn đúng trong mỗi dàn tương đẳng của đa tạp. Kearnes và Kiss đặc trưng các đa tạp thỏa mãn một đồng nhất thức tương đẳng không tầm thường [@kearneskiss2013, Section 1.4, p. 11]. Đó là các đa tạp thỏa mãn một điều kiện Mal'cev lũy đẳng không đúng trong đa tạp các nửa dàn. Chương 8 của họ bàn về tính nửa phân phối đối với giao và tính nửa phân phối đối với hội của tương đẳng [@kearneskiss2013, Chapter 8, p. 167].

Chương 10 chuyển từ các đa tạp sang các clone (lớp đóng các phép toán). Định lý của Baker và Pixley nói rằng các phép toán hạng thức của $A$ là các phép toán bảo toàn các đại số con của $A^d$. Chương 10 nghiên cứu liên hệ này giữa các phép toán và các quan hệ cho mọi đại số hữu hạn, không cần hạng thức gần nhất trí.

::: check chk:jns-next

1. Hãy dùng @fig:jns-hierarchy để quyết định một đa tạp có một hạng thức Pixley thì có tương đẳng môđula hay không.
2. Hãy cho một đa tạp có tương đẳng phân phối không có tương đẳng giao hoán, và một đa tạp có tương đẳng giao hoán không có tương đẳng phân phối.
:::

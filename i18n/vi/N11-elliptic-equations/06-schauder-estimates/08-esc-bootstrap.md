---
title: "Thêm đạo hàm, và các số hạng phi tuyến"
source: content/N11-elliptic-equations/06-schauder-estimates/08-esc-bootstrap.md
source_hash: "166f0001"
translator: agent
reviewed_by: ""
---

## Dữ liệu trơn, nghiệm trơn

Nếu dữ liệu có thêm $k$ đạo hàm, ta lấy đạo hàm phương trình $k$ lần. Đạo hàm của một nghiệm là nghiệm của một phương trình cùng loại, và ước lượng lại áp dụng được.

::: theorem thm:esc-higher (Các đạo hàm cấp cao)
Cho $k \ge 0$ là một số nguyên. Cho $L$ là eliptic đều trên $U$ với các hệ số thuộc $C^{k,\gamma}(\bar U)$, và cho $f \in C^{k,\gamma}(\bar U)$.

1. Nếu $u \in C^2(U)$ bị chặn và $Lu = f$ trong $U$, thì $u \in C^{k+2,\gamma}(\bar V)$ với mỗi tập mở $V \Subset U$.
2. Cho $U$ bị chặn với biên thuộc lớp $C^{k+2,\gamma}$ và cho $G \in C^{k+2,\gamma}(\bar U)$. Nếu $u \in C^2(\bar U)$, $Lu = f$ trong $U$ và $u = G$ trên $\partial U$, thì $u \in C^{k+2,\gamma}(\bar U)$.

Trong cả hai trường hợp, chuẩn của $u$ không vượt quá $C \big( \sup_U |u| + \lVert f \rVert_{C^{k,\gamma}} \big)$, và trong trường hợp 2 có thêm số hạng $\lVert G \rVert_{C^{k+2,\gamma}}$. Ở đây $C$ không phụ thuộc vào $u$, $f$ và $G$.
:::

::: proof
Với $k = 0$, đây là @eq:esc-interior-set và @thm:esc-global. Cho $k \ge 1$, và giả sử định lý đúng với $k - 1$.

*Phần 1.* Ta biết rằng $u$ thuộc $C^{k+1,\gamma}$ trên các tập con compact, với một cận. Đặt $v = \partial_l u$. Nếu $v$ thuộc lớp $C^2$, thì
$$ L v = \partial_l f + \sum_{i,j} (\partial_l a_{ij}) \, \partial_{ij} u - (\partial_l b) \cdot \nabla u - (\partial_l c) \, u . $$ {#eq:esc-derivative-equation}
Vế phải thuộc $C^{k-1,\gamma}$ trên các tập con compact. Theo định lý với $k - 1$, ta được $v \in C^{k+1,\gamma}$, và do đó $u \in C^{k+2,\gamma}$. Với $k \ge 2$, hàm $v$ thuộc lớp $C^2$ theo giả thiết quy nạp.

Với $k = 1$, dùng tỉ sai phân. Đặt $v_h = D_l^h u$, và $g^h(x) = g(x + h e_l)$. Theo @lem:edq-rules,
$$ L v_h = D_l^h f + \sum_{i,j} (D_l^h a_{ij}) \, (\partial_{ij} u)^h - (D_l^h b) \cdot (\nabla u)^h - (D_l^h c) \, u^h . $$
Với $g \in C^{1,\gamma}$ ta có $D_l^h g(x) = \int_0^1 \partial_l g(x + \tau h e_l) \, d\tau$. Vậy chuẩn của $D_l^h g$ trong $C^{0,\gamma}$ không vượt quá chuẩn của $\partial_l g$ trên một tập lớn hơn một chút. Vì vậy vế phải bị chặn trong $C^{0,\gamma}$ trên các tập con compact, với mọi $h$ nhỏ, và $\sup |v_h|$ cũng vậy. Theo @eq:esc-interior-set, các hàm $v_h$ bị chặn trong $C^{2,\gamma}$ trên mỗi hình cầu nằm trong $U$. Theo @prop:esc-compact, một dãy $v_{h_j}$ với $h_j \to 0$ hội tụ trong $C^2$ của hình cầu đó, và giới hạn là $\partial_l u$. Vậy $\partial_l u$ thuộc lớp $C^2$.

*Phần 2.* Như trong chứng minh của @thm:esc-global, ta có thể giả sử $G = 0$ và làm phẳng biên. Các hệ số @eq:esc-flat-operator chỉ chứa các đạo hàm tới cấp hai của $\Psi$, nên chúng thuộc $C^{k,\gamma}$. Gọi $w$ là nghiệm trong nửa hình cầu. Ta chứng tỏ bằng quy nạp theo $k$: nếu $w \in C^2(\bar B_1^+)$ bằng $0$ trên mặt đáy phẳng, và $\tilde L w = \tilde f$ với $\tilde f$ và các hệ số thuộc $C^{k,\gamma}(\bar B_1^+)$, thì $w \in C^{k+2,\gamma}(\bar B_{1/2}^+)$, với một cận theo $\sup |w|$ và chuẩn của $\tilde f$. Bằng một phép đổi thang và một phủ, điều tương tự đúng cho $\bar B_s^+$ với mỗi $s < 1$. Với $k = 0$, đây là @lem:esc-half-ball. Cho $k \ge 1$. Với $l < n$, các hàm $\partial_l w$ và $D_l^h w$ bằng $0$ trên mặt đáy phẳng. Vì vậy lập luận của phần 1 dùng được cho chúng, với @lem:esc-half-ball thay cho ước lượng bên trong và khẳng định với $k - 1$ thay cho định lý. Ta được $\partial_l w \in C^{k+1,\gamma}$ trong một nửa hình cầu nhỏ hơn. Mọi số hạng ở vế phải của @eq:esc-last bây giờ thuộc $C^{k,\gamma}$, nên $\partial_{nn} w$ cũng vậy. Do đó $w \in C^{k+2,\gamma}$.
:::

Nếu các hệ số, $f$, $G$ và biên đều trơn, thì định lý đúng với mọi $k$, và $u \in C^\infty(\bar U)$. Như trong @cor:edq-smooth, không bước nào mất gì cả: $k$ đạo hàm của $f$ cho $k + 2$ đạo hàm của $u$.

## Leo một cái thang

Sức mạnh thật sự lộ ra khi vế phải phụ thuộc vào nghiệm.

::: proposition prop:esc-semilinear (Các nghiệm bị chặn là trơn)
Cho $f \in C^\infty(\mathbb{R})$, và cho $u \in H^1(U)$ là một nghiệm yếu bị chặn của $-\Delta u = f(u)$ trong $U$. Khi đó $u \in C^\infty(U)$, sau khi thay đổi trên một tập có độ đo không.
:::

::: proof
*Bước đầu tiên.* Hàm $f(u)$ bị chặn. Theo @thm:esc-divergence với $A = I$ và $F = 0$, áp dụng trên các hình cầu nhỏ, $u$ thuộc lớp $C^{1,\gamma}$ trên mỗi $V \Subset U$. Theo @prop:emx-classical, $u$ thuộc lớp $C^2$, và phương trình đúng tại mỗi điểm.

*Các bước tiếp theo.* Giả sử $u \in C^{m,\gamma}(\bar V)$ với mỗi $V \Subset U$, với một $m \ge 1$. Theo quy tắc dây chuyền và @prop:esc-rules, $f(u)$ có cùng tính chất đó. Theo @thm:esc-higher với $k = m$, ta được $u \in C^{m+2,\gamma}(\bar V)$ với mỗi $V \Subset U$. Vậy có thể thay $m$ bằng $m + 2$, và ta bắt đầu lại.
:::

Đây là **lập luận bootstrap**, tức là nâng dần tính chính quy: một chút độ trơn của $u$ làm cho vế phải $f(u)$ trơn hơn, phương trình cho $u$ thêm hai đạo hàm, và các đạo hàm này lại được đưa vào vế phải. Cái thang là
$$ L^\infty \to C^{1,\gamma} \to C^{3,\gamma} \to C^{5,\gamma} \to \dots . $$
Mỗi bước là một lần áp dụng một định lý tuyến tính. Bước đầu tiên là bước cần cẩn thận, vì nó bắt đầu khi chưa có chút độ trơn nào.

::: pitfall pit:esc-unbounded (Bước đầu tiên cần một cận)
Cho $n \ge 3$ và $u = -2 \log |x|$ trong $B_1$. Khi đó $-\Delta u = \frac{2(n-2)}{|x|^2} = 2(n-2) \, e^u$, và $u \in H^1(B_1)$ là một nghiệm yếu (@chk:esc-bootstrap). Hàm $f(s) = 2(n-2) e^s$ trơn. Nhưng $u$ thậm chí không bị chặn. Lập luận bootstrap chỉ bắt đầu được nếu $f(u)$ thuộc một không gian mà từ đó lý thuyết tuyến tính cho một điều gì tốt hơn. Chương 8 trở lại vấn đề này với $f(u) = |u|^{p-1} u$.
:::

Với các phương trình mà hệ số phụ thuộc vào $\nabla u$, cái thang còn bị gãy thêm một bậc ở dưới cùng. Việc đóng băng đòi hỏi các hệ số liên tục Hölder, nên $\nabla u$ phải liên tục Hölder trước bước đầu tiên. Chương 9 cung cấp bước này bằng một ý tưởng mới, và Chương 11 ghép các phần lại với nhau.

::: check chk:esc-bootstrap
1. Hãy chứng minh các khẳng định trong @pit:esc-unbounded. Điều kiện $n \ge 3$ được dùng ở đâu?
2. Cho $f(s) = |s|^{1/2}$. Cái thang cho biết một nghiệm bị chặn $u$ trơn đến mức nào ở gần một điểm mà $u \ne 0$, và ở gần một điểm mà $u = 0$?
3. Trong chứng minh phần 2 của @thm:esc-higher, vì sao $D_n^h w$ không dùng được?
4. Cho $u$ là một nghiệm yếu bị chặn của $-\Delta u = \lambda u$. Cần bao nhiêu bước để tới $C^{10}$?
:::

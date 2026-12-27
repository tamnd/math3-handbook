---
title: "Con hydra và số học Peano"
source: content/F13-proof-theory/06-indp-unprovable/05-indp-hydra-unprovable.md
source_hash: "6d740c26"
translator: agent
reviewed_by: ""
---

Mỗi trận đấu đều kết thúc, và chứng minh đã dùng một dãy giảm các số thứ tự dưới $\varepsilon_0$. Sau Mục 6.3, bạn có thể đoán điều sắp đến. Ta tìm một chiến lược mà các trận đấu của nó là những đường đi, so sánh độ dài với hệ thống phân cấp Hardy, và chọn những con hydra có độ dài quá lớn đối với $\mathsf{PA}$.

## Đầu bên phải

Ta nói một con hydra *được sắp thứ tự* nếu tại mỗi nút, các số thứ tự của các con không tăng từ trái sang phải. Mỗi con hydra đều có thể được sắp thứ tự mà không thay đổi số thứ tự của nó. Khi đó nó trông giống như mã của nó: các nhánh tại gốc là các số hạng $\omega^{\alpha_1} + \dots + \omega^{\alpha_k}$, từ trái sang phải.

*Đầu bên phải* được tìm thấy bằng cách đi từ gốc, lần nào cũng đi đến con cuối cùng. Giả sử Hercules chặt đầu này ở giai đoạn $n$, trong một con hydra được sắp thứ tự có mã $\alpha \ne 0$. Con hydra tiếp theo là gì? Ta chỉ ra:
$$ \text{nó được sắp thứ tự, và mã của nó là } \beta \text{ nếu } \alpha = \beta + 1, \text{ và là } \alpha[n] \text{ nếu } \alpha \text{ là giới hạn.} $$ {#eq:indp-right-cut}
Cho $\alpha = \gamma + \omega^\delta$ với số hạng cuối $\omega^\delta$. Chứng minh dùng quy nạp theo chiều cao của con hydra, và đi theo ba trường hợp của @def:onot-fundamental-sequence.

- Nếu $\delta = 0$ thì nhánh cuối là một đầu trên gốc. Đầu này mất đi, không có gì mọc ra, và còn lại $\gamma$.
- Nếu $\delta = \eta + 1$ thì con cuối cùng của nhánh cuối là đầu ấy, và ông của nó là gốc. Nhánh này mất đầu và có mã $\eta$. Cùng với $n$ bản sao mới, có $n + 1$ nhánh với mã $\eta$. Vậy mã là $\gamma + \omega^\eta \cdot (n + 1) = \alpha[n]$. Các nhánh này đứng ở bên phải, và $\eta$ nhỏ hơn mọi số mũ của $\gamma$, nên con hydra được sắp thứ tự.
- Nếu $\delta$ là giới hạn thì ông của đầu nằm bên trong nhánh cuối. Vậy nhát chặt là một nhát chặt trong nhánh này, xem như một con hydra riêng, và theo giả thiết quy nạp, mã của nhánh trở thành $\delta[n]$. Mã mới là $\gamma + \omega^{\delta[n]} = \alpha[n]$. Vì $\delta[n] < \delta$, con hydra được sắp thứ tự.

Vậy trận đấu là một đường đi trên các mã, và số của giai đoạn tăng trong mỗi bước:
$$ (\beta + 1, \; n) \; \longrightarrow \; (\beta, \; n + 1) , \qquad (\lambda, \; n) \; \longrightarrow \; (\lambda[n], \; n + 1) \; \text{ với số thứ tự giới hạn } \lambda . $$ {#eq:indp-battle-step}
Hãy so sánh điều này với các bước của Hardy trong @eq:ptot-hardy-step. Có một điểm khác: ở đây số cũng tăng trong bước giới hạn. Điều đó làm cho trận đấu dài hơn.

Hãy bắt đầu một trận đấu ở giai đoạn $n$ với con hydra được sắp thứ tự có mã $\alpha$, và cho Hercules luôn chặt đầu bên phải. Gọi $B_\alpha(n)$ là giai đoạn mà ở đó chỉ còn lại gốc. (Trong các mục trước, chữ $B$ với một cơ số làm chỉ số là phép nâng cơ số. Trong mục này, chỉ số luôn là một mã, và $B_\alpha(n)$ luôn là một giai đoạn.) Số bước là $B_\alpha(n) - n$. Theo @eq:indp-battle-step,
$$ B_0(n) = n , \qquad B_{\beta + 1}(n) = B_\beta(n + 1) , \qquad B_\lambda(n) = B_{\lambda[n]}(n + 1) . $$ {#eq:indp-battle}

::: example ex:indp-battle-lengths (Các độ dài)
Với $\omega$, ta được $B_\omega(n) = B_{n + 1}(n + 1) = 2n + 2$. Trong một trận đấu với $\omega \cdot c$, các số hạng được dùng hết lần lượt từ bên phải, và mỗi số hạng đưa giai đoạn từ $n$ đến $2n + 2$. Nếu ta cộng thêm 2 thì đây là phép nhân đôi: $2n + 4 = 2(n + 2)$. Vậy
$$ B_{\omega \cdot c}(n) = 2^c (n + 2) - 2 , \qquad B_{\omega^2}(n) = B_{\omega \cdot (n + 1)}(n + 1) = 2^{n + 1} (n + 3) - 2 . $$ {#eq:indp-battle-omega}
Từ giai đoạn 1, các trận đấu với các hydra $2$, $\omega$, $\omega + 1$, $\omega^2$ và $\omega^\omega$ kéo dài $2$, $3$, $5$, $13$ và $37$ bước. Trận đấu với $\omega^2$ từ các giai đoạn $1, \dots, 5$ cho bảng sau.

| Giai đoạn đầu tiên $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| Số bước $B_{\omega^2}(n) - n$ | $13$ | $36$ | $91$ | $218$ | $505$ |
| $H_{\omega^2}(n) - n$ | $6$ | $21$ | $60$ | $155$ | $378$ |

Trận đấu với $\omega^\omega$ đi đến $\omega^2$ ở giai đoạn 2, và $1 + 36 = 37$. Nếu nó bắt đầu ở giai đoạn 2 thì sao? Khi đó con hydra là $\omega^3$ ở giai đoạn 3 và $\omega^2 \cdot 4$ ở giai đoạn 4. Phải dùng hết một số hạng $\omega^2$ đến bốn lần. Số hạng thứ nhất kết thúc ở giai đoạn $B_{\omega^2}(4) = 222$, số hạng thứ hai kết thúc ở giai đoạn $225 \cdot 2^{223} - 2$, và còn hai số hạng nữa. @fig:indp-hydra-lengths cho thấy những độ dài mà ta còn vẽ được.
:::

::: figure fig:indp-hydra-lengths {fig=f13-indp-hydra-lengths width=0.95}
Số bước của các trận đấu từ các giai đoạn 1 đến 5, trên thang lôgarit. Các hydra là $\omega$, $\omega \cdot 2$, $\omega \cdot 3$ và $\omega^2$. Với ba con đầu, độ dài tăng cùng một lượng từ giai đoạn này sang giai đoạn kế tiếp. Với $\omega^2$, mỗi lần độ dài tăng hơn gấp đôi.
:::

Trong hàng thứ hai của bảng, các số nhỏ hơn. Điều này đúng một cách tổng quát:
$$ B_\alpha(n) \ge H_\alpha(n) \quad \text{với mọi mã } \alpha \text{ và mọi } n . $$ {#eq:indp-battle-hardy}
Ta chứng minh điều đó bằng quy nạp theo $\alpha$, cho mọi $n$ cùng một lúc. Với $\alpha = 0$, cả hai vế là $n$. Với một số thứ tự kế tiếp, $B_{\beta + 1}(n) = B_\beta(n + 1) \ge H_\beta(n + 1) = H_{\beta + 1}(n)$. Với một số thứ tự giới hạn $\lambda$,
$$ B_\lambda(n) = B_{\lambda[n]}(n + 1) \ge H_{\lambda[n]}(n + 1) > H_{\lambda[n]}(n) = H_\lambda(n) . $$
Bất đẳng thức thứ nhất là giả thiết quy nạp cho $\lambda[n] < \lambda$ và số $n + 1$. Bất đẳng thức thứ hai là phần 1 của @lem:ptot-hardy-monotone.

## Câu không chứng minh được

Một con hydra là một đối tượng hữu hạn có một mã số, và một trận đấu có hữu hạn bước cũng vậy. Một nhát chặt là một phép toán đệ quy nguyên thủy trên các mã số. Vậy “trận đấu từ $h$ ở giai đoạn 1 với đầu bên phải đã xong sau $k$ bước” là một công thức không có lượng từ $r(h, k) = 0$ của $\mathsf{PRA}$. Câu
$$ \forall h \, \exists k \; r(h, k) = 0 $$ {#eq:indp-hydra-right}
nói rằng Hercules thắng mọi trận đấu từ giai đoạn 1 với chiến lược này. Đối với mọi chiến lược cùng một lúc, ta dùng cận hữu hạn của mục trước. *Với mỗi con hydra $h$ có một số $k$ sao cho mỗi trận đấu từ $h$ ở giai đoạn 1 đã xong sau nhiều nhất $k$ bước*. Đây cũng là một câu số học, vì chỉ có hữu hạn trận đấu có $k$ bước, và mỗi trận đấu là một đối tượng hữu hạn.

::: theorem thm:indp-hydra-unprovable (Con hydra và $\mathsf{PA}$) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Gọi $h_n$ là con hydra được sắp thứ tự có mã $e_{n + 1} + n$: một đường đi có $n + 3$ cạnh, và ở bên phải của nó là $n$ đầu trên gốc. Trận đấu từ $h_n$ ở giai đoạn 1 với đầu bên phải kết thúc ở một giai đoạn lớn hơn $F_{\varepsilon_0}(n)$.

Câu @eq:indp-hydra-right đúng, và $\mathsf{PA}$ không chứng minh nó. Câu cho mọi chiến lược cũng đúng, và $\mathsf{PA}$ không chứng minh nó.
:::

::: proof
Trong $n$ bước đầu, $n$ đầu trên gốc bị chặt, và không có gì mọc ra. Khi đó giai đoạn là $n + 1$ và mã là $e_{n + 1} = \omega^{e_n}$. Theo @eq:indp-battle-hardy và @thm:ptot-hardy, trận đấu kết thúc ở giai đoạn
$$ B_{e_{n + 1}}(n + 1) \ge H_{\omega^{e_n}}(n + 1) = F_{e_n}(n + 1) > F_{e_n}(n) = F_{\varepsilon_0}(n) , $$
trong đó bất đẳng thức cuối là phần 2 của @thm:ptot-domination.

Giả sử $\mathsf{PA}$ chứng minh @eq:indp-hydra-right. Khi đó nó chứng minh $\forall n \, \exists k \; r(\hat{h}(n), k) = 0$, trong đó ký hiệu hàm $\hat{h}$ cho mã số của $h_n$. Theo @lem:ptot-search, chương trình tìm $k$ và cho ra $k + 1$ là toàn phần chứng minh được trong $\mathsf{PA}$. Sau $k$ bước, giai đoạn là $k + 1$. Vậy đầu ra ít nhất bằng giai đoạn mà ở đó trận đấu kết thúc, và nó lớn hơn $F_{\varepsilon_0}(n)$ với mỗi $n$. Điều này mâu thuẫn với phần 1 và phần 2 của @cor:ptot-epsilon, như trong chứng minh của @thm:indp-goodstein.

Nếu $\mathsf{PA}$ chứng minh câu cho mọi chiến lược thì nó cũng chứng minh @eq:indp-hydra-right, vì đầu bên phải là một trong các lựa chọn. Lý thuyết $\mathsf{PA}$ kiểm tra được điều này. Cả hai câu đều đúng: câu thứ nhất theo @thm:indp-hydra-ends, câu thứ hai theo lập luận với cây hữu hạn gồm mọi trận đấu.
:::

Ở đây $n$ đầu bên phải có nhiệm vụ mà tháp thứ hai đã có trong @thm:indp-goodstein. Chúng để cho đồng hồ chạy đến khi giai đoạn lớn hơn $n$. Chỉ khi đó cây lớn mới bị động đến.

Với một con hydra $h$ riêng lẻ, tình hình giống như với một dãy Goodstein riêng lẻ. Gọi $\alpha$ là số thứ tự của $h$. Lý thuyết $\mathsf{PA}$ chứng minh các luật của tổng tự nhiên (@prop:onot-arithmetization), và do đó nó chứng minh rằng mỗi nhát chặt làm cho số thứ tự nhỏ đi. Khi đó $\mathrm{TI}(\alpha + 1, A)$ cho một công thức $A$ thích hợp chỉ ra rằng mỗi trận đấu từ $h$ đều kết thúc. Điều mà $\mathsf{PA}$ không có là một chứng minh chung cho mọi con hydra.

Hãy nhìn chiều cao. Với mọi con hydra có chiều cao nhiều nhất là 2, tức là với các số thứ tự dưới $\omega^\omega$, một chứng minh là đủ, vì mọi số thứ tự này cùng ở dưới một mã. Điều đó cũng đúng với chiều cao 3, với chiều cao 4 và với mỗi chiều cao cố định khác. Sức mạnh của $\mathsf{PA}$ chỉ cạn khi chiều cao không bị chặn.

::: check chk:indp-hydra-unprovable

1. Theo dõi trận đấu với con hydra $\omega + 1$ từ giai đoạn 1 bằng @eq:indp-battle-step.
2. Tính $B_{\omega \cdot 2 + 1}(1)$ bằng @eq:indp-battle-omega.
3. Chứng minh của @eq:indp-battle-hardy sẽ hỏng ở chỗ nào nếu ta so sánh con hydra với $H$ tại một số lớn hơn, tức là so sánh $B_\alpha(n)$ với $H_\alpha(n + 1)$?
4. Hercules luôn chặt đầu bên trái của một con hydra được sắp thứ tự. Từ @eq:indp-right-cut, bạn có biết được điều gì về trận đấu này không?
:::

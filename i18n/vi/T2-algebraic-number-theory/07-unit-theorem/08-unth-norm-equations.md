---
title: "Các phương trình chứa một chuẩn"
source: content/T2-algebraic-number-theory/07-unit-theorem/08-unth-norm-equations.md
source_hash: "08be3092"
translator: agent
reviewed_by: ""
---

T1 mô tả các nghiệm của $x^2 - dy^2 = m$ bằng các lớp: hữu hạn nghiệm, mỗi nghiệm được nhân với các lũy thừa của một phần tử khả nghịch (T1, @prop:pell-general-classes). Vế trái là chuẩn của $x + y\sqrt d$. Bây giờ ta có thể chứng minh điều này cho chuẩn của mọi trường số.

Cho $E_1 = \{ u \in \mathcal{O}_K^{\times} : \operatorname{N}(u) = 1 \}$. Đây là một nhóm con của $\mathcal{O}_K^{\times}$ có chỉ số $1$ hoặc $2$, vì các phần tử khả nghịch có chuẩn $1$ hoặc $-1$ (@prop:nrmd-units). Nếu $\operatorname{N}(\alpha) = m$ và $u \in E_1$ thì $\operatorname{N}(\alpha u) = m$. Vậy $E_1$ tác động lên các nghiệm, và ta gọi các tập $\alpha E_1$ là *các lớp*.

::: proposition prop:unth-norm-equation (Các phương trình chuẩn có hữu hạn lớp) {lean="none: số hữu hạn các lớp nghiệm của một phương trình chuẩn cần định lý Dirichlet về phần tử khả nghịch cùng với tính hữu hạn của các iđêan có chuẩn cho trước, một chứng minh dài mà Mathlib không có"}
Cho $m \neq 0$ là một số nguyên. Các nghiệm $\alpha \in \mathcal{O}_K$ của $\operatorname{N}(\alpha) = m$ tạo thành hữu hạn lớp $\alpha E_1$. Ánh xạ $\alpha E_1 \mapsto (\alpha)$ là một song ánh từ các lớp tới các iđêan của $\mathcal{O}_K$ có chuẩn $\lvert m\rvert$ và có một phần tử sinh có chuẩn $m$.
:::

::: proof
Nếu $\operatorname{N}(\alpha) = m$ thì iđêan $(\alpha)$ có chuẩn $\lvert m\rvert$ (@prop:idfn-norm-principal), và mọi phần tử của $\alpha E_1$ sinh ra nó. Vậy ánh xạ được xác định, và theo cách chọn tập đích, nó là toàn ánh. Nếu $\operatorname{N}(\alpha) = \operatorname{N}(\beta) = m$ và $(\alpha) = (\beta)$ thì $u = \beta/\alpha$ là một phần tử khả nghịch có chuẩn $m/m = 1$. Vậy $\beta \in \alpha E_1$, và ánh xạ là đơn ánh. Chỉ có hữu hạn iđêan có chuẩn $\lvert m\rvert$ (@prop:idfn-finite).
:::

Theo @thm:unth-dirichlet, ta biết nhóm $E_1$: nó là $\mu \times \mathbb{Z}^r$, trong đó $\mu$ là nhóm các căn của đơn vị có chuẩn $1$. Với $r \geq 1$, một phương trình chuẩn không có nghiệm nào hoặc có vô hạn nghiệm. Với $r = 0$, nó có hữu hạn nghiệm.

Chứng minh cho một phương pháp. Liệt kê các iđêan có chuẩn $\lvert m\rvert$ từ sự phân tích của các số nguyên tố chia hết $m$. Với mỗi iđêan, quyết định xem nó có phải iđêan chính hay không, và tìm một phần tử sinh $\alpha$. Nếu $\operatorname{N}(\alpha) = -m$, nhân $\alpha$ với một phần tử khả nghịch có chuẩn $-1$. Nếu không có phần tử khả nghịch nào như vậy thì iđêan không cho nghiệm nào.

::: example ex:unth-norm-seven (Hai lớp với $x^2 - 2y^2 = 7$)
Cho $K = \mathbb{Q}(\sqrt2)$. Ở đây $E_1 = \{\pm(3 + 2\sqrt2)^k\}$, vì $\varepsilon = 1 + \sqrt2$ có chuẩn $-1$ và $\varepsilon^2 = 3 + 2\sqrt2$. Số nguyên tố $7$ phân rã, nên có hai iđêan có chuẩn $7$. Chúng là $(3 + \sqrt2)$ và $(3 - \sqrt2)$, và cả hai phần tử sinh có chuẩn $7$. Do đó có hai lớp (@fig:unth-norm-equation), và mọi nghiệm là
$$ x + y\sqrt2 = \pm(3 + \sqrt2)(3 + 2\sqrt2)^k \quad \text{và} \quad x + y\sqrt2 = \pm(3 - \sqrt2)(3 + 2\sqrt2)^k . $$
T1 đã tìm được hai lớp bằng một phép tìm kiếm trong một cửa sổ (T1, @ex:pell-general-7). Đại diện thứ hai của nó là $5 + 3\sqrt2 = (3 - \sqrt2)(3 + 2\sqrt2)$. Với $x^2 - 2y^2 = -7$, ta nhân với $\varepsilon$, có chuẩn $-1$. Điều này lại cho hai lớp, là các lớp của $(3 + \sqrt2)\varepsilon = 5 + 4\sqrt2$ và $(3 - \sqrt2)\varepsilon = 1 + 2\sqrt2$.
:::

::: figure fig:unth-norm-equation {fig=t2-unth-norm-equation width=0.78}
Các nghiệm nguyên của $x^2 - 2y^2 = 7$ với $\lvert x\rvert \leq 14$. Các chấm thuộc lớp của $3 + \sqrt2$ và các vòng tròn thuộc lớp của $3 - \sqrt2$. Phép nhân với $3 + 2\sqrt2$ chuyển mỗi nghiệm tới nghiệm tiếp theo trong lớp của nó. Phép phản xạ $y \mapsto -y$ đổi chỗ hai lớp.
:::

Trong một trường bậc ba, cùng phương pháp đó giải các phương trình ba ẩn.

::: example ex:unth-norm-cubic (Phương trình $x^3 + 2y^3 + 4z^3 - 6xyz = m$)
Theo @eq:unth-pure-norm, vế trái là chuẩn của $x + y\theta + z\theta^2$ với $\theta = \sqrt[3]2$, và $\mathcal{O}_K = \mathbb{Z}[\theta]$. Các phần tử khả nghịch có chuẩn $1$ là các lũy thừa của $\varepsilon = 1 + \theta + \theta^2$, vì $\operatorname{N}(-1) = -1$. Với $m = 5$, ta phân tích $x^3 - 2$ modulo $5$. Nó có nghiệm đơn $3$ và không có nghiệm nào khác. Vậy có một iđêan có chuẩn $5$. Phần tử $1 + \theta^2$ có chuẩn $1 + 4 = 5$ và sinh ra nó. Vậy mọi nghiệm nguyên được cho bởi
$$ x + y\theta + z\theta^2 = (1 + \theta^2)\varepsilon^k, \qquad k \in \mathbb{Z} . $$
Với $m = 7$ không có nghiệm nào. Các lập phương modulo $7$ là $0, 1, -1$, nên $x^3 - 2$ không có nghiệm nào modulo $7$. Khi đó $7$ trơ, và không có iđêan nào có chuẩn $7$.
:::

Nếu ta cố định một trong ba ẩn, chẳng hạn $z = 0$, thì câu hỏi thay đổi. Khi đó ta hỏi những lũy thừa nào có hệ số $0$ tại $\theta^2$. Đây là khó khăn của @ex:unth-ranks, phần 4.

Còn các vành như $\mathbb{Z}[\sqrt5]$, nhỏ hơn $\mathcal{O}_K$, thì sao? Cho $R$ là một [[order-in-number-field|thứ tự]] của $K$ và $f = [\mathcal{O}_K : R]$. Khi đó $f\mathcal{O}_K \subseteq R$. Nếu một phần tử khả nghịch $u$ là $1$ modulo $f\mathcal{O}_K$ thì $u$ và $u^{-1}$ nằm trong $R$. Các phần tử khả nghịch này là hạt nhân của một đồng cấu từ $\mathcal{O}_K^{\times}$ tới nhóm hữu hạn $(\mathcal{O}_K/f\mathcal{O}_K)^{\times}$. Vậy $R^{\times}$ có chỉ số hữu hạn trong $\mathcal{O}_K^{\times}$, và nó có cùng hạng $r$. Mỗi lớp $\alpha E_1$ là hợp của hữu hạn tập $\beta(E_1 \cap R)$, và mỗi tập trong số này nằm trong $R$ hoặc không có phần tử nào trong $R$. Vậy trong $R$ các nghiệm cũng tạo thành hữu hạn lớp, bây giờ đối với các phần tử khả nghịch của $R$ có chuẩn $1$. Điều này chứa tính hữu hạn của các lớp với $x^2 - dy^2 = m$ trong T1, với mọi $d$ dương không phải là bình phương.

::: check chk:unth-norm-equations
1. Mô tả mọi $\alpha \in \mathbb{Z}[i]$ với $\operatorname{N}(\alpha) = 5$ bằng các lớp. $E_1$ là gì?
2. $x^2 - 3y^2 = -1$ có nghiệm nguyên không? Điều này nói gì về các lớp của $x^2 - 3y^2 = 1$ và $x^2 - 3y^2 = -1$?
3. Tìm $k \geq 1$ nhỏ nhất với $\varphi^k \in \mathbb{Z}[\sqrt5]$ với $\varphi = (1 + \sqrt5)/2$.
:::

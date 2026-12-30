---
title: "Các vành có x^n = x"
source: content/A18-noncommutative-rings/05-primitive-rings-density/06-prmt-commutativity.md
source_hash: "ab86a462"
translator: agent
reviewed_by: ""
---

Nếu mọi phần tử của một vành là nghiệm của $t^n - t$ với một $n > 1$ phụ thuộc vào phần tử đó, thì vành đó giao hoán. Định lý trù mật đưa chứng minh về các vành chia.

Trong một vành Boole, $x^2 = x$ với mọi $x$, và một vành như vậy là giao hoán (@exr:prmt-boolean). Trong một trường hữu hạn $\mathbb{F}_q$, mọi $x$ thỏa $x^q = x$. Vành $\mathbb{Z}/6$ là tích của các trường $\mathbb{F}_2$ và $\mathbb{F}_3$, và trong vành này $x^3 = x$ với cả sáu phần tử: $0, 1, 8, 27, 64, 125$ bằng $0, 1, 2, 3, 4, 5$ modulo $6$. Jacobson chứng minh rằng một điều kiện kiểu này luôn buộc vành giao hoán [@jacobson1945c].

::: theorem thm:prmt-commutativity (Định lý giao hoán Jacobson) {lean="none: Mathlib has littleWedderburn but no primitive rings, which the proof needs"}
Cho $R$ là một vành mà với mỗi $x \in R$ có một số nguyên $n(x) > 1$ sao cho $x^{n(x)} = x$. Khi đó $R$ giao hoán.
:::

Đây là **định lý giao hoán Jacobson**. Số mũ $n(x)$ có thể thay đổi theo $x$. Trong mục này, ta gọi một vành có tính chất nêu trong định lý là vành potent.

Chứng minh gồm bốn bước như sau.

1. Các vành con và các vành thương của một vành potent là potent.
2. Một vành potent không có phần tử lũy linh khác không nào, và căn Jacobson của nó bằng $0$.
3. Vậy nó là một tích trực tiếp con của các vành potent nguyên thủy trái, và mỗi vành trong số đó là một vành chia, theo định lý trù mật.
4. Một vành chia potent là giao hoán, nhờ một vectơ riêng của $\delta(x) = ax - xa$ và định lý nhỏ Wedderburn.

::: proof
Bước 1. Một vành con giữ tính chất này. Với một iđêan $I$, ta có $(x + I)^{n(x)} = x^{n(x)} + I = x + I$.

Bước 2. Cho $x^k = 0$ và $n = n(x)$. Từ $x = x^n$, bằng quy nạp ta được $x = x^{n^j}$ với mọi $j \geq 1$, và $n^j \geq k$ khi $j$ đủ lớn, nên $x = 0$. Bây giờ cho $x \in J(R)$ và $n = n(x)$. Khi đó $x(1 - x^{n-1}) = x - x^n = 0$. Theo A6, @thm:jrad-characterizations, điều kiện 4 với $r = x^{n-2}$, phần tử $1 - x^{n-1}$ khả nghịch. Vậy $x = 0$, và $J(R) = 0$.

Bước 3. Theo @prop:prmt-radical, $R$ nhúng được vào một tích các vành $R/P$ với $P$ nguyên thủy. Một tích các vành giao hoán là giao hoán, nên chỉ cần chỉ ra rằng mỗi $R/P$ giao hoán. Theo bước 1, $R/P$ là potent, và nó nguyên thủy trái. Vì vậy, cho $R$ là một vành potent nguyên thủy trái với môđun đơn trung thành $V$ và vành chia $D$. Nếu $\dim V_D \geq 2$, thì theo @thm:prmt-structure, phần 2, vành $M_2(D)$ là một vành thương của một vành con của $R$. Theo bước 1, $M_2(D)$ là potent. Nhưng $E_{12} \neq 0$ và $E_{12}^2 = 0$, trái với bước 2. Vậy $\dim V_D = 1$, và $R \cong M_1(D) = D$ theo @thm:prmt-structure, phần 1.

Bước 4. Cho $D$ là một [[division-ring|vành chia]] potent. Với $n = n(2)$, ta có $2(2^{n-1} - 1) = 2^n - 2 = 0$. Vậy $2 = 0$, hoặc $2$ khả nghịch và $2^{n-1} - 1 = 0$. Trong cả hai trường hợp, một số nguyên dương bằng $0$ trong $D$. Ảnh của $\mathbb{Z}$ trong $D$ là một miền giao hoán $\mathbb{Z}/N$ với $N > 0$, nên $N$ là một số nguyên tố $p$, và $D$ chứa trường $\mathbb{F}_p$ trong tâm của nó.

Cho $a \in D$, và giả sử $a$ không thuộc tâm. Ta sẽ dẫn tới một mâu thuẫn. Cho $F = \mathbb{F}_p[a]$ là vành con sinh bởi $a$. Vì $a^{n(a)} = a$, vành $F$ được sinh tuyến tính trên $\mathbb{F}_p$ bởi $1, a, \dots, a^{n(a) - 1}$, nên $F$ hữu hạn. Nó là một miền giao hoán, nên nó là một trường: phép nhân với $y \neq 0$ là đơn ánh trên $F$, do đó là toàn ánh. Đặt $\lvert F \rvert = q = p^m$. Mọi $y \in F$ thỏa $y^q = y$, vì các phần tử khác không tạo thành một nhóm cấp $q - 1$.

Đặt $L_a(x) = ax$ và $R_a(x) = xa$. Các ánh xạ cộng tính này của $D$ giao hoán với nhau, và $\delta = L_a - R_a$ đưa $x$ tới $ax - xa$. Trong khai triển nhị thức của $(L_a - R_a)^p$, các hệ số ở giữa là bội của $p$, và $p$ triệt tiêu mọi ánh xạ cộng tính của $D$. Vậy $\delta^p = L_a^p - R_a^p = L_{a^p} - R_{a^p}$, và sau $m$ bước
$$ \delta^{q} = L_{a^q} - R_{a^q} = L_a - R_a = \delta . $$
Với $\lambda \in F$, ánh xạ $L_\lambda$ giao hoán với $\delta$, vì $\lambda a = a \lambda$ cho $\lambda(ax - xa) = a(\lambda x) - (\lambda x)a$. Vậy các ánh xạ $L_\lambda$ và $\delta$ nằm trong một vành giao hoán các ánh xạ cộng tính của $D$. Trong $F[t]$ ta có $t^q - t = \prod_{\lambda \in F} (t - \lambda)$, vì $q$ phần tử của $F$ là các nghiệm của đa thức monic bậc $q$ này. Ta thay $t$ bằng $\delta$ và thay $\lambda$ bằng $L_\lambda$:
$$ 0 = \delta^q - \delta = \prod_{\lambda \in F} (\delta - L_\lambda) . $$ {#eq:prmt-delta-product}

Vì $a$ không thuộc tâm, có $x$ với $\delta(x) \neq 0$. Thừa số ứng với $\lambda = 0$ là chính $\delta$. Mọi thừa số giao hoán với nhau, nên @eq:prmt-delta-product áp dụng cho $x$ nói rằng tích của các thừa số $\delta - L_\lambda$ với $\lambda \neq 0$ triệt tiêu $y_0 = \delta(x)$. Đánh số các $\lambda$ này là $\lambda_1, \dots, \lambda_{q-1}$, và đặt $y_k = (\delta - L_{\lambda_k}) y_{k-1}$. Khi đó $y_0 \neq 0$ và $y_{q-1} = 0$. Gọi $k$ là chỉ số nhỏ nhất với $y_k = 0$, và đặt $b = y_{k-1}$ và $\lambda = \lambda_k$. Khi đó $b \neq 0$, $\lambda \neq 0$ và
$$ ab - ba = \lambda b , \qquad \text{nên} \qquad b a b^{-1} = a - \lambda \in F . $$

Phép liên hợp bởi $b$ là một tự đẳng cấu vành của $D$. Nó đưa $a$ vào $F$, nên nó đưa $F = \mathbb{F}_p[a]$ vào $F$; vì $F$ hữu hạn, ảnh này là cả $F$. Vậy $bF = Fb$. Đặt $N = n(b)$. Khi đó $b^{N-1} = 1$, vì $b \neq 0$. Đặt
$$ S = F + Fb + Fb^2 + \dots + Fb^{N-2} . $$
Tập này chứa $1$, $a$ và $b$, và nó đóng với phép cộng. Với $f, g \in F$ ta có $(f b^i)(g b^j) = f (b^i g b^{-i}) b^{i+j}$ với $b^i g b^{-i} \in F$, và $b^{i+j}$ là một lũy thừa $b^l$ với $l < N - 1$. Vậy $S$ là một vành con của $D$ có nhiều nhất $q^{N-1}$ phần tử. Một vành con hữu hạn của một vành chia là một vành chia: với $s \neq 0$, phép nhân với $s$ là đơn ánh trên $S$, do đó là toàn ánh, nên $s^{-1} \in S$. Theo [[wedderburn-little-theorem|định lý nhỏ Wedderburn]] (A6, @thm:csa-little-wedderburn), $S$ giao hoán. Nhưng $ab - ba = \lambda b \neq 0$ trong $S$. Mâu thuẫn này chỉ ra rằng mọi $a \in D$ đều thuộc tâm.
:::

@fig:prmt-eigenvector cho thấy các không gian riêng của $\delta$ trong một vành nhỏ. Vành này không phải là vành chia, nhưng $\delta$ có các tính chất như trong chứng minh.

::: example ex:prmt-eigenvector (Các vectơ riêng trong vành ma trận cấp hai trên $\mathbb{F}_2$)
Cho $R = M_2(\mathbb{F}_2)$ và $a = \left(\begin{smallmatrix} 0 & 1 \\ 1 & 1 \end{smallmatrix}\right)$. Khi đó $a^2 = a + 1$, nên $F = \{0, 1, a, a^2\}$ là một trường có $4$ phần tử. Ánh xạ $\delta(x) = ax - xa = ax + xa$ thỏa $\delta^4 = \delta$, và $R$ là một không gian vectơ $2$ chiều trên $F$ với phép nhân bên trái. Chương trình của chúng ta tìm các nghiệm của $\delta(b) = \lambda b$ với mỗi $\lambda \in F$. Với $\lambda = 0$, đó là $4$ phần tử của $F$. Với $\lambda = 1$, đó là $0$ và ba ma trận
$$ \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix} . $$
Với $\lambda = a$ và $\lambda = a^2$, chỉ $b = 0$ là nghiệm. Mỗi ma trận $b$ trong ba ma trận này khả nghịch, và $b a b^{-1} = a + 1 = a^2$.
:::

::: figure fig:prmt-eigenvector {fig=a18-prmt-eigenvector width=0.8}
Mười sáu phần tử của $M_2(\mathbb{F}_2)$, vẽ thành các lưới $2 \times 2$ với các ô có phần tử $1$ được tô đậm. Phần tử ở hàng $f$ và cột $g$ là $f + g$, với $f$ thuộc trường $F = \mathbb{F}_2[a]$, tức hạt nhân của $\delta$, và $g$ thuộc hạt nhân của $\delta - 1$. Các cột $g_1, g_2, g_3$ là ba ma trận của @ex:prmt-eigenvector, theo thứ tự đó. Mỗi phần tử xuất hiện đúng một lần.
:::

Các phép kiểm tra của `examples/A18/density` dựng $47$ vành có nhiều nhất $16$ phần tử. Đó là các tích của các trường hữu hạn, của các vành $\mathbb{Z}/4$, $\mathbb{Z}/8$, $\mathbb{Z}/9$, $\mathbb{Z}/16$, $\mathbb{F}_2[t]/(t^k)$ với $k = 2, 3, 4$, và của hai vành $M_2(\mathbb{F}_2)$ (các ma trận cấp hai) và $T_2(\mathbb{F}_2)$ (các ma trận tam giác trên cấp hai). Đúng $24$ vành trong số đó là potent, tất cả chúng giao hoán, và chúng là các tích của các trường.

::: check chk:prmt-commutativity

1. Tìm một phần tử của $M_2(\mathbb{F}_2)$ không thỏa $x^n = x$ với bất kỳ $n > 1$ nào.
2. Trong $\mathbb{F}_2 \times \mathbb{F}_4$, với mỗi phần tử hãy tìm $n(x) > 1$ nhỏ nhất.
3. Trong bước 4, vì sao $F = \mathbb{F}_p[a]$ hữu hạn, trong khi $\mathbb{F}_p[t]$ vô hạn?
:::

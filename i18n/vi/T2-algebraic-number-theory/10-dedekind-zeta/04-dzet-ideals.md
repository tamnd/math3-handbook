---
title: "Đếm các iđêan"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/04-dzet-ideals.md
source_hash: "8e74e3ab"
translator: agent
reviewed_by: ""
---

Trong @sec:dzet-opening, mỗi iđêan của $\mathbb{Z}[i]$ là một điểm của một dàn, sai khác bốn phần tử khả nghịch. Trong một trường tổng quát, hai điều thay đổi. Một iđêan không nhất thiết là iđêan chính, và có thể có vô hạn phần tử khả nghịch. Một iđêan của lớp nghịch đảo giải quyết vấn đề thứ nhất. Với vấn đề thứ hai, ta cần một vật thể chứa một phần tử sinh từ mỗi họ, và định lý Dirichlet về các phần tử khả nghịch cho ta vật thể đó.

Cho $K$ là một trường số có bậc $n$ và ký số $(r_1, r_2)$, và cho $r = r_1 + r_2 - 1$. Như trong Chương 7, cho $e_i = 1$ với $i \leq r_1$ và $e_i = 2$ với $r_1 < i \leq r_1 + r_2$. Ta viết một điểm của $\mathbb{R}^n = \mathbb{R}^{r_1} \times \mathbb{C}^{r_2}$ là $x = (x_1, \dots, x_{r_1+r_2})$, với $x_i$ thực khi $i \leq r_1$ và phức khi $i > r_1$. Đặt
$$ \mathcal{N}(x) = \prod_{i=1}^{r_1+r_2} \lvert x_i \rvert^{e_i} . $$
Với $\alpha \in K$ ta có $\mathcal{N}(j_K(\alpha)) = \lvert\operatorname{N}(\alpha)\rvert$ theo @eq:geon-norm. Một phần tử $\alpha \in K$ tác động lên $\mathbb{R}^n$ bằng $\alpha x = (\sigma_1(\alpha)x_1, \dots, \sigma_{r_1+r_2}(\alpha)x_{r_1+r_2})$. Khi đó $j_K(\alpha\beta) = \alpha\,j_K(\beta)$.

## Một nón cho các phần tử khả nghịch

Ta chọn các phần tử khả nghịch cơ bản $\varepsilon_1, \dots, \varepsilon_r$ (@cor:unth-fundamental) và đặt $v_k = \operatorname{Log}_K(\varepsilon_k)$. Các vectơ này là một cơ sở của siêu phẳng $H$ gồm các vectơ có tổng các tọa độ bằng $0$. Vectơ $e = (e_1, \dots, e_{r_1+r_2})$ có tổng các tọa độ $n \neq 0$. Vậy $e, v_1, \dots, v_r$ là một cơ sở của $\mathbb{R}^{r+1}$. Nếu $\mathcal{N}(x) \neq 0$ thì không có $x_i$ nào là $0$, và có một cách để viết
$$ (e_1\log\lvert x_1\rvert, \dots, e_{r+1}\log\lvert x_{r+1}\rvert) = \frac{\log\mathcal{N}(x)}{n}\,e + c_1(x)v_1 + \dots + c_r(x)v_r . $$ {#eq:dzet-log-coordinates}
Hệ số của $e$ là đúng, vì các tọa độ ở vế trái có tổng $\log\mathcal{N}(x)$. Bây giờ cho
$$ F = \{ x \in \mathbb{R}^n : \mathcal{N}(x) \neq 0 \text{ và } 0 \leq c_k(x) < 1 \text{ với } k = 1, \dots, r \} . $$

::: lemma lem:dzet-cone (Một nón cho các phần tử khả nghịch)
1. Nếu $\mathcal{N}(x) \neq 0$ thì $ux \in F$ với đúng $w_K$ phần tử khả nghịch $u \in \mathcal{O}_K^{\times}$.
2. Với $t > 0$ ta có $tF = F$.
3. Tập $F_1 = \{ x \in F : \mathcal{N}(x) \leq 1 \}$ bị chặn và có biên Lipschitz, và thể tích của nó là
$$ v(F_1) = 2^{r_1}\pi^{r_2}R_K . $$
:::

::: proof
*Phần 1.* Mỗi phần tử khả nghịch là $u = \zeta\varepsilon_1^{k_1}\cdots\varepsilon_r^{k_r}$ với $\zeta \in \mu_K$ và các số nguyên $k_i$ theo một cách. Phép nhân với $u$ không thay đổi $\mathcal{N}(x)$, và nó cộng $\operatorname{Log}_K(u) = k_1v_1 + \dots + k_rv_r$ vào vế trái của @eq:dzet-log-coordinates. Vậy $c_i(ux) = c_i(x) + k_i$. Có một cách chọn $k_1, \dots, k_r$ với $0 \leq c_i(ux) < 1$ với mọi $i$, và $\zeta$ tự do. Điều này cho $w_K$ phần tử khả nghịch.

*Phần 2.* Phép nhân với $t$ cộng $(\log t)e$ vào vế trái của @eq:dzet-log-coordinates. Vậy $c_i(tx) = c_i(x)$.

*Phần 3, các tọa độ.* Với $c \in \mathbb{R}^r$, cho $E_i(c) = \prod_{k=1}^{r} \lvert\sigma_i(\varepsilon_k)\rvert^{c_k} > 0$. Tọa độ thứ $i$ của $\sum c_kv_k$ là $e_i\log E_i(c)$. Vậy $x \in F_1$ nghĩa là $\lvert x_i\rvert = \rho E_i(c)$ với mọi $i$, trong đó $0 < \rho \leq 1$, $c \in [0,1)^r$ và $\rho^n = \mathcal{N}(x)$. Còn lại là một dấu cho mỗi tọa độ thực và một góc cho mỗi tọa độ phức. Với một cách chọn các dấu $\eta = (\eta_1, \dots, \eta_{r_1})$, cho
$$ \Phi_\eta(\rho, c, \theta) = \bigl(\eta_1\rho E_1(c), \dots, \eta_{r_1}\rho E_{r_1}(c), \ \rho E_{r_1+1}(c)e^{2\pi i\theta_1}, \dots, \rho E_{r_1+r_2}(c)e^{2\pi i\theta_{r_2}}\bigr) . $$
Nó phụ thuộc vào $1 + r + r_2 = n$ biến thực. Ánh xạ $\Phi_\eta$ xác định và trơn trên cả $\mathbb{R}^n$. Tập $F_1$ là hợp rời của $2^{r_1}$ tập
$$ F_\eta = \{ \Phi_\eta(\rho, c, \theta) : 0 < \rho \leq 1, \ c \in [0,1)^r, \ \theta \in [0,1)^{r_2} \} . $$

*Phần 3, định thức Jacobi.* Cho $y_i = \rho E_i(c)$ và $l_i = e_i\log y_i$. Vectơ $l$ là $(\log\rho)e + \sum c_kv_k$. Vậy đạo hàm của nó theo $\log\rho, c_1, \dots, c_r$ là ma trận có các cột $e, v_1, \dots, v_r$. Cộng mọi hàng vào hàng cuối. Hàng này trở thành $(n, 0, \dots, 0)$, và định thức là $n$ nhân một định thức $r \times r$ có giá trị tuyệt đối là $R_K$ (@def:unth-regulator). Vì $dl_i = e_i\,dy_i/y_i$ và $d(\log\rho) = d\rho/\rho$ nên ta được
$$ \left\lvert\det\frac{\partial(y_1, \dots, y_{r+1})}{\partial(\rho, c_1, \dots, c_r)}\right\rvert = \frac{y_1 \cdots y_{r+1}}{2^{r_2}} \cdot \frac{nR_K}{\rho} . $$
Trong tọa độ cực với góc $2\pi\theta_j$, mỗi tọa độ phức có phần tử diện tích $2\pi y_i\,dy_i\,d\theta_j$. Vậy định thức Jacobi của $\Phi_\eta$ có giá trị tuyệt đối
$$ (2\pi)^{r_2} \cdot \frac{\prod_i y_i^{e_i}}{2^{r_2}} \cdot \frac{nR_K}{\rho} = \pi^{r_2}nR_K\rho^{n-1} , $$ {#eq:dzet-jacobian}
vì $\prod_i y_i^{e_i} = \rho^n$. Nó khác $0$ với $\rho > 0$.

*Phần 3, biên.* Cho $W = [0,1]^n$. Ánh xạ $\Phi_\eta$ là đơn ánh trên phần trong $W^\circ$: điểm $x$ xác định $\rho$, rồi các $c_k$, rồi các $\theta_j$. Theo định lý hàm ngược (N2, @thm:inverse-function), tập $\Phi_\eta(W^\circ)$ là mở, và nó nằm trong $F_\eta$. Tập $\Phi_\eta(W)$ là compact và chứa $F_\eta$. Vậy $F_\eta$ bị chặn, và biên của nó nằm trong $\Phi_\eta(W \setminus W^\circ)$. Đây là hợp của các ảnh của $2n$ mặt của $W$. Mỗi mặt là một hình lập phương có số chiều $n - 1$. Trên $W$, đạo hàm của $\Phi_\eta$ bị chặn, và $W$ là lồi, nên $\Phi_\eta$ là một ánh xạ Lipschitz ở đó. Do đó $F_\eta$ có biên Lipschitz. Biên của $F_1$ nằm trong hợp của các biên của các $F_\eta$, nên $F_1$ cũng có biên Lipschitz.

*Phần 3, thể tích.* Các tập $F_\eta$ và $\Phi_\eta(W)$ khác nhau một tập có thể tích không. Theo phép đổi biến (N2, @cor:cov-boundary) và @eq:dzet-jacobian
$$ v(F_\eta) = v(\Phi_\eta(W)) = \int_W \pi^{r_2}nR_K\rho^{n-1} = \pi^{r_2}R_K . $$
Có $2^{r_1}$ cách chọn các dấu.
:::

::: lean lem:dzet-cone
:::

Tập $F_1$ đến gần $0$, nơi lôgarit không phải là một ánh xạ Lipschitz. Tọa độ $\rho$ tránh được điều đó, vì $\Phi_\eta$ trơn cả tại $\rho = 0$.

::: example ex:dzet-cones (Ba nón)
1. Với $K = \mathbb{Q}$ ta có $r = 0$, và $F_1$ là $[-1, 1]$ bỏ $0$. Thể tích của nó là $2 = 2^1\pi^0 \cdot 1$.
2. Với một trường bậc hai ảo, lại có $r = 0$, và $F_1$ là đĩa đơn vị bỏ tâm, có diện tích $\pi$.
3. Với $K = \mathbb{Q}(\sqrt2)$ và $\varepsilon = 1 + \sqrt2$, tập $F$ gồm hai cặp hình quạt đối nhau (@fig:dzet-cone). Ta có $v_1 = (\log\varepsilon, -\log\varepsilon)$, nên $x \in F$ nghĩa là $\log\lvert x_1/x_2\rvert = 2c\log\varepsilon$ với $0 \leq c < 1$. Tức là $1 \leq \lvert x_1/x_2\rvert < \varepsilon^2$. Phần có $\lvert x_1x_2\rvert \leq 1$ có diện tích $4\log\varepsilon = 3.52\ldots$.
:::

::: figure fig:dzet-cone {fig=t2-dzet-cone width=0.7}
Nón $F$ cho $\mathbb{Q}(\sqrt2)$ và dàn $j_K(\mathbb{Z}[\sqrt2])$. Phần đậm hơn là $F_1$, nằm giữa các hypebol $x_1x_2 = \pm1$. Các điểm được đánh dấu là $\pm\alpha$ và các phần tử khác có cùng iđêan $(\alpha)$, với $\alpha = 3 + \sqrt2$. Đúng hai trong số chúng, $\alpha$ và $-\alpha$, nằm trong $F$.
:::

## Số các iđêan của một lớp

::: definition def:dzet-counting-function (Hàm đếm iđêan)
Với một trường số $K$ và một số thực $X > 0$, cho $I_K(X)$ là số các iđêan khác không $\mathfrak{a}$ của $\mathcal{O}_K$ với $\operatorname{N}\mathfrak{a} \leq X$. Hàm $I_K$ là **hàm đếm iđêan** của $K$. Với một lớp iđêan $C$, cho $I_C(X)$ là số các iđêan như vậy nằm trong $C$.
:::

::: lean def:dzet-counting-function
:::

Các số này hữu hạn theo @prop:idfn-finite. Ta đặt
$$ \kappa_K = \frac{2^{r_1}(2\pi)^{r_2}R_K}{w_K\sqrt{\lvert d_K\rvert}} . $$ {#eq:dzet-kappa}

::: theorem thm:dzet-ideal-count (Số các iđêan) {lean="none: Mathlib có giới hạn, nhưng không có số hạng sai số"}
Cho $K$ là một trường số có bậc $n$. Có một hằng số $A$ sao cho với mỗi lớp iđêan $C$ của $K$ và mọi $X \geq 1$
$$ \lvert I_C(X) - \kappa_KX \rvert \leq A\,X^{1 - 1/n} . $$
Vậy $\lvert I_K(X) - h_K\kappa_KX \rvert \leq h_KA\,X^{1-1/n}$.
:::

::: proof
Chọn một iđêan $\mathfrak{b} \neq 0$ của $\mathcal{O}_K$ trong lớp $C^{-1}$. Nếu $\mathfrak{a}$ là một iđêan trong $C$ với $\operatorname{N}\mathfrak{a} \leq X$ thì $\mathfrak{a}\mathfrak{b} = (\alpha)$ là iđêan chính, với $\alpha \in \mathfrak{b}$ và $\lvert\operatorname{N}(\alpha)\rvert \leq X\operatorname{N}\mathfrak{b}$. Ngược lại, nếu $\alpha \neq 0$ nằm trong $\mathfrak{b}$ và có chuẩn như vậy thì $\mathfrak{b}$ chia hết $(\alpha)$, và $\mathfrak{a} = (\alpha)\mathfrak{b}^{-1}$ là một iđêan loại này. Vậy $I_C(X)$ là số các iđêan chính khác không $(\alpha) \subseteq \mathfrak{b}$ với $\lvert\operatorname{N}(\alpha)\rvert \leq X\operatorname{N}\mathfrak{b}$.

Các phần tử sinh của $(\alpha)$ là các phần tử $u\alpha$ với $u \in \mathcal{O}_K^{\times}$. Theo phần 1 của @lem:dzet-cone, đúng $w_K$ trong số chúng có $j_K(u\alpha) \in F$. Do đó
$$ w_K\,I_C(X) = \#\{ \alpha \in \mathfrak{b} : j_K(\alpha) \in F \text{ và } \mathcal{N}(j_K(\alpha)) \leq X\operatorname{N}\mathfrak{b} \} . $$
Cho $t = (X\operatorname{N}\mathfrak{b})^{1/n}$. Khi đó $t \geq 1$. Vì $\mathcal{N}(tx) = t^n\mathcal{N}(x)$ và $tF = F$ nên tập ở vế phải là $j_K(\mathfrak{b}) \cap tF_1$. Bây giờ @thm:dzet-lattice-count áp dụng cho $F_1$ và cho dàn $j_K(\mathfrak{b})$, có đối thể tích là $2^{-r_2}\sqrt{\lvert d_K\rvert}\operatorname{N}\mathfrak{b}$ (@thm:geon-covolume). Số hạng chính là
$$ \frac{2^{r_1}\pi^{r_2}R_K}{2^{-r_2}\sqrt{\lvert d_K\rvert}\operatorname{N}\mathfrak{b}} \cdot X\operatorname{N}\mathfrak{b} = w_K\kappa_KX . $$
Sai số nhiều nhất là một hằng số nhân $t^{n-1} = (X\operatorname{N}\mathfrak{b})^{1-1/n}$. Ta chia cho $w_K$. Có hữu hạn lớp (@thm:fcls-finite), nên một hằng số $A$ là đủ cho tất cả. Khẳng định cuối là tổng theo $h_K$ lớp.
:::

Số hạng chính không phụ thuộc vào lớp. Vậy trong giới hạn, mỗi lớp trong $h_K$ lớp chứa cùng một phần các iđêan.

::: example ex:dzet-cbrt2-count (Các iđêan của $\mathbb{Z}[\sqrt[3]2]$)
Cho $K = \mathbb{Q}(\sqrt[3]2)$. Ở đây $r_1 = r_2 = 1$, $w_K = 2$, $d_K = -108$ và $R_K = 1.347\ldots$ (@ex:unth-pure-cubics), và $h_K = 1$. Vậy $\kappa_K = 2\pi \cdot 1.347\ldots/\sqrt{108} = 0.8146\ldots$. Một máy tính tìm được số các iđêan có chuẩn nhiều nhất là $X$:

| $X$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ |
| --- | --- | --- | --- | --- | --- |
| $I_K(X)$ | $9$ | $82$ | $820$ | $8144$ | $81471$ |
| $0.8146\ldots \cdot X$ | $8.1\ldots$ | $81.4\ldots$ | $814.6\ldots$ | $8146.2\ldots$ | $81462.4\ldots$ |

Định lý cho phép một sai số cỡ $X^{2/3}$. Với mọi $X \leq 10^5$, hiệu nhiều nhất là $89$, và $(10^5)^{2/3} = 2154.4\ldots$. @fig:dzet-ideals cho thấy phần đầu.
:::

::: figure fig:dzet-ideals {fig=t2-dzet-ideals width=0.85}
Số các iđêan của $\mathbb{Z}[\sqrt[3]2]$ có chuẩn nhiều nhất là $X$, với $X \leq 60$, và đường thẳng $0.8146X$. Bước nhảy tại $X$ là số các iđêan có chuẩn $X$.
:::

Phép đếm không cần một danh sách các iđêan. Một phép sàng đưa vào lần lượt từng iđêan nguyên tố tìm được số $a_m$ các iđêan có chuẩn $m$ cho mọi $m \leq X$ cùng một lúc.

::: algorithm alg:dzet-ideal-count (Số các iđêan có mỗi chuẩn) {lean="none: đặc tả của thuật toán là phép đếm các iđêan có chuẩn bị chặn cùng với số hạng sai số, và phát biểu Lean bỏ qua số hạng sai số"}
Đầu vào: một đa thức monic bất khả quy $f \in \mathbb{Z}[x]$ có một nghiệm $a$ sao cho $\mathbb{Z}[a]$ là vành các số nguyên của $K = \mathbb{Q}(a)$, và một số nguyên $X \geq 1$. Đầu ra: các số $a_1, \dots, a_X$ các iđêan có chuẩn $1, \dots, X$.

```go file=examples/T2/zeta/zeta.go region=ideals
// Ideals returns a list a in which a[m] is the number of ideals of norm m
// for 1 <= m <= x, in the ring Z[a] = O_K given by the root a of f.
func Ideals(f splitting.Poly, x int64) []int64 {
    a := make([]int64, x+1)
    a[1] = 1 // the ideal (1)
    for p := int64(2); p <= x; p++ {
        if !Prime(p) {
            continue
        }
        for _, q := range norms(f, p, x) {
            for m := int64(1); q*m <= x; m++ {
                a[q*m] += a[m]
            }
        }
    }
    return a
}
```
:::

Danh sách `norms` chứa $\operatorname{N}\mathfrak{p}$ cho mỗi iđêan nguyên tố $\mathfrak{p}$ trên $p$ với $\operatorname{N}\mathfrak{p} \leq X$, theo @thm:ramk-kummer-dedekind. Trước bước cho $\mathfrak{p}$ có chuẩn $q$, cho $a_m$ là số các iđêan có chuẩn $m$ là tích của các iđêan nguyên tố trước đó. Một iđêan cũng được phép chứa nhân tử $\mathfrak{p}$ thì hoặc không chứa nó, hoặc là $\mathfrak{p}$ nhân một iđêan như vậy. Vậy số mới tại $qm$ là số cũ cộng với số mới tại $m$. Vòng lặp chạy qua $m$ theo thứ tự tăng, nên mục tại $m$ đã là số mới khi nó được dùng.

::: check chk:dzet-ideals
1. Tính $\kappa_K$ cho $\mathbb{Q}(\sqrt{-5})$. Có khoảng bao nhiêu iđêan có chuẩn nhiều nhất là $1000$ trong $\mathbb{Z}[\sqrt{-5}]$, và bao nhiêu trong số đó là iđêan chính?
2. Mô tả tập $F$ cho $\mathbb{Q}(\sqrt5)$ bằng một điều kiện về $\lvert x_1/x_2\rvert$.
3. Vì sao chứng minh của @thm:dzet-ideal-count chia cho $w_K$?
:::

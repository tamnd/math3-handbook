---
title: "Bất đẳng thức Cheeger"
source: content/C5-data-analysis/09-spectral-clustering/07-spc-cheeger.md
source_hash: "2134df44"
translator: agent
reviewed_by: ""
---

@sec:spc-cuts đã cho thấy $\lambda_2(L_{\mathrm{sym}})$ chặn dưới mọi lát cắt chuẩn hóa. Một cận dưới không cho ta biết rằng vectơ riêng tìm ra một lát cắt tốt. Mục này chứng minh chiều ngược lại: một tập đọc ra từ vectơ riêng có độ dẫn không quá $\sqrt{2 \lambda_2}$. Hai cận cùng nhau tạo thành bất đẳng thức Cheeger, giải thích vì sao trị riêng thứ hai đo mức độ dễ tách của một đồ thị.

## Độ dẫn

::: definition def:spc-conductance (Độ dẫn)
Cho $W$ là một đồ thị tương tự có mọi bậc đều dương. **Độ dẫn** của một tập $S$ với $\emptyset \ne S \ne V$ là
$$ \varphi(S) = \frac{w(S, \bar S)}{\min(\operatorname{vol} S, \operatorname{vol} \bar S)} , $$
và độ dẫn của đồ thị là $\varphi(G) = \min_S \varphi(S)$.
:::

::: lean def:spc-conductance
:::

Độ dẫn là một lát cắt chuẩn hóa chỉ tính phía nhỏ hơn. Vì $1 / \min(a, b) \le 1/a + 1/b \le 2 / \min(a, b)$ với $a, b > 0$, ta có $\varphi(S) \le \operatorname{Ncut}(S, \bar S) \le 2 \varphi(S)$. Với bước ngẫu nhiên của @sec:spc-laplacians, $\varphi(S)$ là xác suất để một bước đi từ phân phối dừng, với điều kiện bắt đầu ở phía nhỏ hơn, rời khỏi phía đó. Một độ dẫn nhỏ là một nút thắt cổ chai đối với bước ngẫu nhiên [@sinclair1989].

::: lemma lem:spc-cheeger-easy (Nửa dễ)
$\lambda_2(L_{\mathrm{sym}}) \le 2 \varphi(G)$.
:::

::: proof
Với mỗi $S$, @thm:spc-ncut-relaxation cho $\lambda_2(L_{\mathrm{sym}}) \le \operatorname{Ncut}(S, \bar S) \le 2 \varphi(S)$. Lấy $S$ với $\varphi(S) = \varphi(G)$.
:::

::: lean lem:spc-cheeger-easy
:::

## Lát cắt quét

Nửa khó làm tròn một vectơ thành một tập bằng một ngưỡng. Một vectơ $y$ và một số $t$ cho tập mức $\{ i : y_i > t \}$. Khi $t$ giảm, các tập mức lớn dần, mỗi lần một đỉnh, theo thứ tự của các phần tử.

::: proposition prop:spc-sweep (Một tập mức tốt) {lean="none: Mathlib không có thể tích hay độ dẫn của một tập đỉnh trong một đồ thị có trọng số, cũng không có phép quét qua các tập mức của một vectơ"}
Cho $y \in \mathbb{R}^n$ với $y \ge 0$, $y \ne 0$ và $\operatorname{vol} \{ i : y_i > 0 \} \le \operatorname{vol} V / 2$. Khi đó có một tập mức $S_t = \{ i : y_i^2 > t \}$ với $0 \le t < \max_i y_i^2$ thỏa $\varphi(S_t) \le \sqrt{2 R(y)}$, trong đó $R$ là thương Rayleigh của @eq:spc-lambda2.
:::

::: proof
$R$ không đổi khi $y$ được co giãn, nên giả sử $\max_i y_i^2 = 1$. Với $0 < t < 1$ tập $S_t$ khác rỗng, và nó nằm trong giá của $y$, nên $\min(\operatorname{vol} S_t, \operatorname{vol} \bar S_t) = \operatorname{vol} S_t$. Ta so sánh hai tích phân theo $t \in (0, 1)$. Đỉnh $i$ nằm trong $S_t$ khi $t < y_i^2$, nên
$$ \int_0^1 \operatorname{vol} S_t \, dt = \sum_i d_i y_i^2 = y^{\mathsf T} D y . $$
Một cạnh $\{i, j\}$ bị cắt khi $t$ nằm giữa $y_i^2$ và $y_j^2$, nên
$$ \int_0^1 w(S_t, \bar S_t) \, dt = \sum_{i < j} w_{ij} \lvert y_i^2 - y_j^2 \rvert = \sum_{i < j} w_{ij} \lvert y_i - y_j \rvert \, (y_i + y_j) . $$
Theo bất đẳng thức Cauchy-Schwarz và $(y_i + y_j)^2 \le 2 y_i^2 + 2 y_j^2$, tổng cuối cùng không quá
$$ \Big( \sum_{i < j} w_{ij} (y_i - y_j)^2 \Big)^{1/2} \Big( 2 \sum_{i < j} w_{ij} (y_i^2 + y_j^2) \Big)^{1/2} = \sqrt{y^{\mathsf T} L y} \, \sqrt{2 \, y^{\mathsf T} D y} = \sqrt{2 R(y)} \; y^{\mathsf T} D y . $$
Vậy $\int_0^1 \big( w(S_t, \bar S_t) - \sqrt{2 R(y)} \operatorname{vol} S_t \big) \, dt \le 0$. Hàm dưới dấu tích phân là hằng trên mỗi khoảng giữa các giá trị $y_i^2$ liên tiếp, nên nó không quá 0 trên một khoảng như vậy. Với $t$ ở đó, $w(S_t, \bar S_t) \le \sqrt{2 R(y)} \operatorname{vol} S_t$, đó chính là khẳng định.
:::

## Bất đẳng thức

::: theorem thm:spc-cheeger (Bất đẳng thức Cheeger) {lean="none: thư viện này chỉ có cận dưới, chưa có cận trên"}
Cho $W$ là một đồ thị tương tự có mọi bậc đều dương, và cho $\lambda_2 = \lambda_2(L_{\mathrm{sym}})$. Khi đó
$$ \frac{\lambda_2}{2} \le \varphi(G) \le \sqrt{2 \lambda_2} . $$
Hơn nữa, cho $g$ là một vectơ riêng của $L_{\mathrm{rw}}$ ứng với $\lambda_2$ với $g^{\mathsf T} D \mathbf{1} = 0$, và sắp thứ tự các đỉnh sao cho $g_{v_1} \le \dots \le g_{v_n}$. Khi đó một trong các tập $\{v_1, \dots, v_j\}$ với $1 \le j < n$ có độ dẫn không quá $\sqrt{2 \lambda_2}$.
:::

::: proof
Bất đẳng thức bên trái là @lem:spc-cheeger-easy. Bất đẳng thức bên phải suy ra từ khẳng định thứ hai, mà ta chứng minh ngay sau đây.

Theo phần 2 của @thm:spc-laplacians, $L g = \lambda_2 D g$, nên $R(g) = \lambda_2$. Vì $g^{\mathsf T} D \mathbf{1} = 0$ và $g \ne 0$, $g$ không phải hằng. Khi $\lambda_2 > 0$ điều kiện $g^{\mathsf T} D \mathbf{1} = 0$ đúng với mọi vectơ riêng, vì $D^{1/2} g$ và $D^{1/2} \mathbf{1}$ là các vectơ riêng của $L_{\mathrm{sym}}$ ứng với các trị riêng khác nhau. Cho $m = g_{v_r}$, trung vị có trọng số của $g$, trong đó $r$ là chỉ số nhỏ nhất với $\operatorname{vol} \{v_1, \dots, v_r\} \ge \operatorname{vol} V / 2$. Khi đó các tập $\{ i : g_i < m \}$ và $\{ i : g_i > m \}$ đều có thể tích không quá $\operatorname{vol} V / 2$.

Đặt $z = g - m \mathbf{1}$. Tử số của $R$ chỉ dùng các hiệu, nên nó không đổi. Mẫu số tăng lên: $z^{\mathsf T} D z = g^{\mathsf T} D g - 2 m \, g^{\mathsf T} D \mathbf{1} + m^2 \operatorname{vol} V \ge g^{\mathsf T} D g$. Vậy $R(z) \le \lambda_2$, và $z \ne 0$.

Tách $z = z^+ - z^-$ với $z^+_i = \max(z_i, 0)$ và $z^-_i = \max(-z_i, 0)$. Với mỗi cạnh,
$$ (z_i - z_j)^2 \ge (z^+_i - z^+_j)^2 + (z^-_i - z^-_j)^2 . $$
Khi $z_i$ và $z_j$ cùng dấu, một số hạng ở vế phải bằng 0 và số hạng kia bằng vế trái. Khi $z_i > 0 > z_j$, vế trái là $(z_i + \lvert z_j \rvert)^2 \ge z_i^2 + z_j^2$, chính là vế phải. Lấy tổng theo các cạnh được $z^{\mathsf T} L z \ge (z^+)^{\mathsf T} L z^+ + (z^-)^{\mathsf T} L z^-$. Giá của $z^+$ và $z^-$ rời nhau, nên $z^{\mathsf T} D z = (z^+)^{\mathsf T} D z^+ + (z^-)^{\mathsf T} D z^-$. Với $a_1, a_2 \ge 0$ và $b_1, b_2 > 0$, $(a_1 + a_2) / (b_1 + b_2) \ge \min(a_1 / b_1, a_2 / b_2)$. Vậy một trong hai vectơ $z^+$ và $z^-$ khác không và có thương Rayleigh không quá $R(z) \le \lambda_2$. Nếu một trong hai bằng không, vectơ kia bằng $\pm z$.

Gọi vectơ này là $y$. Giá của nó có thể tích không quá $\operatorname{vol} V / 2$, nên @prop:spc-sweep áp dụng được và cho một tập mức $S$ với $\varphi(S) \le \sqrt{2 \lambda_2}$. Với $y = z^+$ các tập mức là $\{ i : g_i > m + \sqrt t \}$, gồm các đỉnh cuối cùng theo thứ tự. Với $y = z^-$ chúng là $\{ i : g_i < m - \sqrt t \}$, gồm các đỉnh đầu tiên. Vì $\varphi(S) = \varphi(\bar S)$, trong cả hai trường hợp có một tập $\{v_1, \dots, v_j\}$ có độ dẫn không quá $\sqrt{2 \lambda_2}$.
:::

Cả hai vế của bất đẳng thức đều chặt, sai khác hằng số. Với đồ thị siêu lập phương $Q_d$ vế trái đạt được: $\lambda_2 = 2/d$ và $\varphi = 1/d$. Với chu trình $C_n$ có $n$ chẵn, $\lambda_2 = 1 - \cos(2\pi/n)$ xấp xỉ $2 \pi^2 / n^2$, trong khi $\varphi = 2/n$ xấp xỉ $\sqrt{2 \lambda_2} / \pi$. Vậy không thể bỏ căn bậc hai (@exr:spc-cheeger-tight).

Với một đồ thị $k$-chính quy không có trọng số, $L_{\mathrm{sym}} = L / k$ và $\operatorname{vol} S = k \lvert S \rvert$. Vậy $\lambda_2(L_{\mathrm{sym}}) = \mu_2 / k$ và $\varphi(G) = h(G) / k$, với độ liên thông đại số $\mu_2$ và độ giãn nở cạnh $h(G)$ của D3. Định lý trở thành $\mu_2 / 2 \le h(G) \le \sqrt{2 k \mu_2}$, chính là trường hợp $k$-chính quy của @thm:gmx-cheeger. Nửa đầu của nó đúng với mọi đồ thị.

## Phép quét

Chứng minh cho một thuật toán, **lát cắt quét**. Nó cần $g = D^{-1/2} u$, trong đó $u$ là một vectơ riêng của $L_{\mathrm{sym}}$, và độ dẫn của mỗi tập $\{v_1, \dots, v_j\}$.

::: algorithm alg:spc-sweep (Lát cắt quét)
1. $u \leftarrow$ một vectơ riêng của $L_{\mathrm{sym}}$ ứng với $\lambda_2$, và $g_i \leftarrow u_i / \sqrt{d_i}$
2. sắp thứ tự các đỉnh sao cho $g_{v_1} \le \dots \le g_{v_n}$
3. $\mathit{cut} \leftarrow 0$, $\mathit{vol} \leftarrow 0$
4. với $j = 1, \dots, n - 1$:
5. | $\mathit{cut} \leftarrow \mathit{cut} + d_{v_j} - 2 w(v_j, \{v_1, \dots, v_{j - 1}\})$, $\mathit{vol} \leftarrow \mathit{vol} + d_{v_j}$
6. | $\varphi_j \leftarrow \mathit{cut} / \min(\mathit{vol}, \operatorname{vol} V - \mathit{vol})$
7. trả về tập $\{v_1, \dots, v_j\}$ có $\varphi_j$ nhỏ nhất
:::

Dòng 5 thêm $v_j$ vào tập. Các cạnh của nó tới tập thôi bị cắt, và các cạnh còn lại của nó bắt đầu bị cắt. Mỗi cạnh được đọc hai lần, nên các dòng 3 đến 7 tốn $O(n + \lvert E \rvert)$ phép toán sau bước sắp xếp. Hàm `Sweep` của gói `spectral` thực hiện các dòng 2 đến 7.

```go file=examples/C5/spectral/cuts.go region=spc-sweep
in := make([]bool, g.N)
cut, vol := 0.0, 0.0
phi = make([]float64, g.N-1)
for j, v := range order[:g.N-1] {
    inside := 0.0
    for t, u := range g.Nbr[v] {
        if in[u] {
            inside += g.Wt[v][t]
        }
    }
    in[v] = true
    cut += d[v] - 2*inside
    vol += d[v]
    phi[j] = cut / math.Min(vol, total-vol)
    if phi[j] < phi[best] {
        best = j
    }
}
```

@fig:spc-cheeger chạy phép quét trên câu lạc bộ karate và trên 100 đồ thị ngẫu nhiên. Trên câu lạc bộ, tập quét tốt nhất có 18 thành viên, gồm 17 thành viên của câu lạc bộ của người quản lý và thành viên 9, với độ dẫn $10/76 = 0.1316$. Các cận của định lý là $\lambda_2 / 2 = 0.0661$ và $\sqrt{2 \lambda_2} = 0.5143$. Tập quét tốt hơn cách chia theo dấu, có độ dẫn $0.1515$, và tốt hơn cách chia mà các thành viên đã chọn, có độ dẫn $0.1467$. Trên đồ thị của @fig:spc-cuts phép quét tìm ra hai nhóm, với độ dẫn $1/11 = \varphi(G)$.

::: figure fig:spc-cheeger {fig=c5-spc-cheeger width=0.95}
Trái: độ dẫn của các tập $\{v_1, \dots, v_j\}$ của phép quét trên câu lạc bộ karate, với giá trị nhỏ nhất $0.1316$ tại tập 18 thành viên, và các cận Cheeger $0.0661$ và $0.5143$ là các đường nét đứt. Phải: 100 đồ thị liên thông mô phỏng trên 10 đỉnh, mỗi cặp được nối với xác suất 0.4 bằng một cạnh có trọng số phân phối đều trên $[0.1, 1]$ (hạt giống 20261909). Độ dẫn $\varphi(G)$ (điểm đặc) và độ dẫn của tập quét tốt nhất (điểm rỗng) theo $\lambda_2$, nằm giữa các đường cong $\lambda / 2$ và $\sqrt{2 \lambda}$. Phép quét tìm ra $\varphi(G)$ ở 62 đồ thị và không quá $1.5055$ lần $\varphi(G)$ ở tất cả các đồ thị.
:::

Các đồ thị ngẫu nhiên nằm sâu bên trong các cận. Tỉ số nhỏ nhất của $\varphi(G)$ với $\lambda_2 / 2$ trong số chúng là $1.1385$, và phép quét thấp hơn nhiều so với $\sqrt{2 \lambda_2}$. Định lý là một cận cho trường hợp xấu nhất. Trên các đồ thị mà phân cụm được dùng, phép quét thường gần với tập tốt nhất, và nó chỉ tốn một vectơ riêng và một lần sắp xếp, trong khi việc tìm $\varphi(G)$ là NP-khó.

Chương này không bàn ba câu hỏi: chọn đồ thị theo lý thuyết như thế nào, phân cụm phổ hành xử ra sao khi số điểm tăng lên, và bất đẳng thức Cheeger mở rộng thế nào cho $k$ nhóm. Bài hướng dẫn của von Luxburg [@vonluxburg2007] khảo sát hai câu hỏi đầu. Cuốn sách của Chung [@chung1997] bàn sâu về độ dẫn và các trị riêng của đồ thị.

::: check chk:spc-cheeger
1. Chứng minh rằng $\varphi(S) \le \operatorname{Ncut}(S, \bar S) \le 2 \varphi(S)$.
2. Vì sao chứng minh của @thm:spc-cheeger phải dịch $g$ đi trung vị có trọng số $m$ trước khi tách nó thành $z^+$ và $z^-$?
3. Một đồ thị có $\lambda_2(L_{\mathrm{sym}}) = 0.02$. Bất đẳng thức Cheeger nói gì về $\varphi(G)$?
:::

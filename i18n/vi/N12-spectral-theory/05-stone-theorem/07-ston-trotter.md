---
title: "Công thức tích Trotter"
source: content/N12-spectral-theory/05-stone-theorem/07-ston-trotter.md
source_hash: "4d22dc36"
translator: agent
reviewed_by: ""
---

Toán tử Hamilton $H = -\Delta + V$ là một tổng của hai toán tử có nhóm viết được tường minh: $e^{-it(-\Delta)}$ là một nhân tử Fourier và $e^{-itV}$ là phép nhân với một hàm. Nhóm của tổng là giới hạn của các tích trên những khoảng thời gian ngắn.

::: theorem thm:ston-trotter (Công thức tích Trotter)
Cho $A$ và $B$ tự liên hợp, và giả sử $C = A + B$ tự liên hợp trên $D(A) \cap D(B)$. Khi đó với mọi $x \in \mathcal{H}$ và $t$ thực,
$$ e^{itC} x = \lim_{n \to \infty} \big( e^{itA/n} e^{itB/n} \big)^n x . $$ {#eq:ston-trotter}
:::

Đây là **công thức tích Trotter cho toán tử tự liên hợp**.

::: proof
Cho $S(s) = e^{isA} e^{isB}$ và $V(s) = e^{isC}$, là các toán tử unita. *Bước 1.* Với $x \in D(C) = D(A) \cap D(B)$,
$$ \frac{S(s) x - x}{s} = e^{isA} \frac{e^{isB} x - x}{s} + \frac{e^{isA} x - x}{s} \to i B x + i A x = i C x $$
khi $s \to 0$, theo phần 2 của @prop:ston-exp, vì $\lVert e^{isA} z_s - z \rVert \le \lVert z_s - z \rVert + \lVert e^{isA} z - z \rVert$. Ta cũng có $(V(s) x - x)/s \to i C x$, nên $\phi_s x = (S(s) - V(s)) x / s \to 0$ với $x \in D(C)$.

*Bước 2: tổng thu gọn.* Với $\tau = t/n$,
$$ S(\tau)^n - V(\tau)^n = \sum_{k = 0}^{n - 1} S(\tau)^k \big( S(\tau) - V(\tau) \big) V(\tau)^{n - 1 - k} , $$
và $V(\tau)^n = V(t)$. Vì $S(\tau)$ là unita,
$$ \lVert (S(\tau)^n - V(t)) x \rVert \le n \max_{0 \le k < n} \lVert (S(\tau) - V(\tau)) V(k\tau) x \rVert \le |t| \sup_{|r| \le |t|} \lVert \phi_\tau V(r) x \rVert . $$

*Bước 3: tính đều.* Vì $C$ đóng, $D(C)$ với chuẩn đồ thị $\lVert x \rVert_C = \lVert x \rVert + \lVert C x \rVert$ là một không gian Banach, và mỗi $\phi_s$ là một toán tử bị chặn từ đó vào $\mathcal{H}$, với chuẩn không quá $2/|s|$. Theo bước 1, $\phi_{t/n} x \to 0$ với mọi $x \in D(C)$, nên theo định lý Banach-Steinhaus (@thm:omap-banach-steinhaus) các chuẩn của $\phi_{t/n}$ từ $D(C)$ vào $\mathcal{H}$ bị chặn bởi một $M$ nào đó. Cho $x \in D(C)$. Ánh xạ $r \mapsto V(r) x$ liên tục vào $D(C)$ với chuẩn đồ thị, vì $C V(r) x = V(r) C x$ theo phần 3 của @prop:ston-exp, nên tập $Q = \{ V(r) x : |r| \le |t| \}$ compact trong $D(C)$. Phủ $Q$ bằng hữu hạn hình cầu theo chuẩn đồ thị có bán kính $\varepsilon$ quanh $q_1, \dots, q_m$, ta được $\sup_{q \in Q} \lVert \phi_{t/n} q \rVert \le M \varepsilon + \max_j \lVert \phi_{t/n} q_j \rVert$, và giá trị lớn nhất dần tới $0$. Vậy cận của bước 2 dần tới $0$, và @eq:ston-trotter đúng với $x \in D(C)$.

*Bước 4.* Các toán tử $S(t/n)^n - V(t)$ có chuẩn không quá $2$, và chúng dần mạnh tới $0$ trên tập trù mật $D(C)$. Một lập luận $3\varepsilon$ mở rộng điều này cho mọi $x$.
:::

Sai số đến từ hoán tử. Với $A$ và $B$ bị chặn, các chuỗi lũy thừa cho
$$ e^{i\tau A} e^{i\tau B} - e^{i\tau (A + B)} = -\frac{\tau^2}{2} [A, B] + O(\tau^3) , \qquad [A, B] = A B - B A , $$ {#eq:ston-lie-error}
nên $n$ bước của phép tách Lie này có tổng sai số không quá khoảng $\frac{t^2}{2n} \lVert [A, B] \rVert$. Phép tách Strang $e^{i\tau A/2} e^{i\tau B} e^{i\tau A/2}$ trùng với $e^{i\tau(A + B)}$ sai khác $O(\tau^3)$, nên tổng sai số của nó là $O(1/n^2)$ (@exr:ston-strang-order). @fig:ston-trotter cho thấy cả hai tốc độ.

::: figure fig:ston-trotter {fig=n12-ston-trotter width=0.95}
(a) Sai số của các phép tách Lie và Strang với các ma trận Pauli $A = \sigma_x$, $B = \sigma_z$ tại $t = 1$, trên các trục logarit, với $0.70/n$ và $0.27/n^2$ (nét đứt). (b) Tỉ số của sai số tại $n$ và sai số tại $2n$, dần tới $2$ và $4$.
:::

Giả thiết về $A + B$ đúng khi $B$ bị chặn, vì khi đó $(A + B)^* = A^* + B = A + B$ theo phần 3 của @prop:sadj-sum-product, và, theo định lý Kato-Rellich của Chương 7, khi $B$ nhỏ so với $A$. Kato chứng minh một phiên bản cho các nửa nhóm: với $A, B \ge 0$ có tổng dạng $A \dotplus B$ với miền xác định trù mật (Chương 6), $(e^{-tA/n} e^{-tB/n})^n \to e^{-t(A \dotplus B)}$ mạnh. Với $A = -\Delta$ và $B = V$, nó dẫn tới công thức Feynman-Kac của giá sách P.

::: check chk:ston-trotter
1. Cho $A$ và $B$ là các ma trận đường chéo cỡ $2 \times 2$. Kiểm tra rằng $(e^{itA/n} e^{itB/n})^n = e^{it(A + B)}$ với mọi $n$.
2. Chứng minh @eq:ston-lie-error với $A$ và $B$ bị chặn, bằng cách khai triển ba hàm mũ tới các số hạng bậc $\tau^2$.
:::

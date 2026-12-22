---
title: "Một toán tử không thể bị chặn"
source: content/N12-spectral-theory/01-unbounded-operators/01-ubd-opening.md
source_hash: "9cdf23ae"
translator: agent
reviewed_by: ""
---

Một hạt trên đường thẳng có một hàm sóng $f \in L^2(\mathbb{R})$ với $\lVert f \rVert_2 = 1$. Vị trí của nó là toán tử $Q$ và động lượng của nó là toán tử $P$, cho bởi
$$ (Q f)(x) = x f(x) , \qquad (P f)(x) = -i f'(x) . $$ {#eq:ubd-position-momentum}
Không công thức nào có nghĩa với mọi $f \in L^2(\mathbb{R})$. Cả hai có nghĩa trên không gian Schwartz $\mathcal{S}(\mathbb{R})$ (@def:ftr-schwartz), và chúng biến không gian này vào chính nó. Theo @prop:ftr-schwartz-dense, không gian này trù mật trong $L^2(\mathbb{R})$.

Với $f \in \mathcal{S}(\mathbb{R})$, quy tắc tích cho $P Q f = -i (x f)' = -i f - i x f'$ và $Q P f = -i x f'$. Vậy
$$ (PQ - QP) f = -i f \qquad \text{với mọi } f \in \mathcal{S}(\mathbb{R}) . $$ {#eq:ubd-ccr}
Đây là hệ thức giao hoán của Heisenberg, trong đơn vị đo có $\hbar = 1$.

## Trở ngại đầu tiên: vết

Trong số chiều hữu hạn, hệ thức này không thể có vì một lý do đơn giản. Nếu $P$ và $Q$ là các ma trận $m \times m$, thì $\operatorname{tr}(PQ) = \operatorname{tr}(QP)$, nên $\operatorname{tr}(PQ - QP) = 0$, còn $\operatorname{tr}(-iI) = -im$.

::: example ex:ubd-truncation
Cho $B$ là ma trận $m \times m$ với $B_{k+1, k} = \sqrt{k}$ khi $k = 1, \dots, m-1$ và mọi phần tử khác bằng $0$, và đặt
$$ Q_m = \tfrac{1}{\sqrt 2} (B + B^T) , \qquad P_m = \tfrac{i}{\sqrt 2} (B - B^T) . $$
Đây là các ma trận của $Q$ và $P$ trên không gian sinh bởi $m$ hàm Hermite đầu tiên với tỉ lệ $e^{-x^2/2}$, được cắt cụt xuống không gian ấy. Tính trực tiếp cho $B^T B = \operatorname{diag}(1, 2, \dots, m-1, 0)$ và $B B^T = \operatorname{diag}(0, 1, \dots, m-1)$, nên
$$ P_m Q_m - Q_m P_m = i (B B^T - B^T B) = -i \operatorname{diag}(1, \dots, 1, 1 - m) . $$
Hệ thức đúng trừ ở phần tử cuối cùng trên đường chéo, bằng $i(m - 1)$. Phần tử đó là bắt buộc: nó làm cho vết bằng $0$.
:::

Lập luận bằng vết không còn dùng được trong số chiều vô hạn, vì ở đó $I$ không có vết. Chuẩn cho một lập luận dùng được.

## Định lý Wielandt

::: theorem thm:ubd-wielandt (Định lý Wielandt)
Cho $X \ne \{0\}$ là một không gian định chuẩn, và cho $P$ và $Q$ là các toán tử bị chặn trên $X$. Khi đó $PQ - QP \ne c I$ với mọi $c \ne 0$.
:::

::: proof
Giả sử $PQ - QP = cI$ với $c \ne 0$. Ta chứng minh bằng quy nạp rằng
$$ P Q^n - Q^n P = n c \, Q^{n-1} \qquad (n \ge 1) . $$ {#eq:ubd-wielandt-step}
Với $n = 1$ đây là giả thiết. Nếu nó đúng với $n$, thì
$$ P Q^{n+1} - Q^{n+1} P = (P Q^n - Q^n P) Q + Q^n (P Q - Q P) = n c \, Q^n + c \, Q^n = (n + 1) c \, Q^n . $$

Trước hết giả sử $Q^n \ne 0$ với mọi $n$. Theo @eq:ubd-wielandt-step,
$$ n |c| \lVert Q^{n-1} \rVert \le \lVert P \rVert \lVert Q^n \rVert + \lVert Q^n \rVert \lVert P \rVert \le 2 \lVert P \rVert \lVert Q \rVert \lVert Q^{n-1} \rVert . $$
Chia cho $\lVert Q^{n-1} \rVert > 0$. Khi đó $n |c| \le 2 \lVert P \rVert \lVert Q \rVert$ với mọi $n$, điều này sai khi $n$ lớn.

Nếu không, cho $m \ge 1$ là số nguyên nhỏ nhất với $Q^m = 0$. Vì $X \ne \{0\}$, $Q^0 = I \ne 0$. Theo @eq:ubd-wielandt-step, $m c \, Q^{m-1} = P Q^m - Q^m P = 0$, nên $Q^{m-1} = 0$, trái với cách chọn $m$.
:::

Với các ma trận của @ex:ubd-truncation, thương trong chứng minh ở dưới $2 \lVert P_m \rVert \lVert Q_m \rVert$ thay vì tăng như $n$ (@fig:ubd-opening).

## Vì sao các toán tử của vật lý có miền xác định

::: corollary cor:ubd-no-bounded-ccr (Không có vị trí và động lượng bị chặn)
Cho $D$ là một không gian con trù mật của $\mathcal{H}$, và cho $P$ và $Q$ là các ánh xạ tuyến tính từ $D$ vào $D$ với $(PQ - QP) x = -i x$ với mọi $x \in D$. Khi đó $P$ và $Q$ không cùng bị chặn trên $D$. Nếu $P$ và $Q$ xác định trên toàn bộ $\mathcal{H}$, thì chúng không cùng đối xứng.
:::

::: proof
Giả sử cả hai bị chặn trên $D$. Một ánh xạ tuyến tính bị chặn trên một không gian con trù mật có đúng một mở rộng bị chặn lên $\mathcal{H}$, theo tính liên tục đều. Gọi các mở rộng là $\tilde P$ và $\tilde Q$. Khi đó $\tilde P \tilde Q - \tilde Q \tilde P$ và $-iI$ bị chặn và trùng nhau trên $D$, nên chúng trùng nhau trên $\mathcal{H}$, trái với @thm:ubd-wielandt. Nếu $P$ và $Q$ xác định trên $\mathcal{H}$ và đối xứng, thì cả hai bị chặn theo @thm:omap-hellinger-toeplitz, điều mà phần thứ nhất loại trừ.
:::

Các đại lượng quan sát được trong cơ học lượng tử là các toán tử đối xứng: $\langle P f, g \rangle = \langle f, P g \rangle$. Với $P$ và $Q$ trên $\mathcal{S}(\mathbb{R})$, điều này suy ra từ tích phân từng phần. Vậy @cor:ubd-no-bounded-ccr nói rằng ít nhất một trong hai không bị chặn, và chúng không thể được mở rộng thành các toán tử đối xứng trên toàn bộ $L^2(\mathbb{R})$. Thật ra cả hai đều không bị chặn. Với $f \in \mathcal{S}(\mathbb{R})$ và $s > 0$, $f_s(x) = \sqrt{s} f(s x)$ có $\lVert f_s \rVert_2 = \lVert f \rVert_2$, còn $\lVert P f_s \rVert_2 = s \lVert P f \rVert_2$ và $\lVert Q f_s \rVert_2 = s^{-1} \lVert Q f \rVert_2$.

::: check chk:ubd-opening
1. Kiểm tra @eq:ubd-ccr với $f(x) = e^{-x^2/2}$.
2. Chứng minh của @thm:ubd-wielandt dùng ở đâu việc $P$ và $Q$ bị chặn?
3. Cho $m = 2$ trong @ex:ubd-truncation. Viết ra $Q_2$ và $P_2$, và tính $P_2 Q_2 - Q_2 P_2$.
:::

---
title: Các phép quay Givens
source: content/C3-numerical-linear-algebra/04-qr-least-squares/03-qrl-givens.md
source_hash: "0fcdd9ff"
translator: agent
reviewed_by: ""
---

Một phép phản xạ tạo các số 0 trên cả một cột cùng lúc. Đôi khi chỉ một phần tử cần bị khử, vì các phần tử khác đã bằng 0. Khi đó một phép quay trong mặt phẳng của hai tọa độ làm việc này với chi phí không phụ thuộc vào độ dài của cột.

## Các phép quay

::: definition def:qrl-givens (Phép quay Givens)
Cho $1 \le i < k \le m$, và cho $c$ và $s$ là các số thực với $c^{2} + s^{2} = 1$. **Phép quay Givens** $G(i, k)$ là ma trận đơn vị cấp $m$ với các phần tử ở các hàng và cột $i$ và $k$ được thay bằng
$$ \begin{pmatrix} g_{ii} & g_{ik} \\ g_{ki} & g_{kk} \end{pmatrix} = \begin{pmatrix} c & s \\ -s & c \end{pmatrix} . $$
:::

::: lean def:qrl-givens
:::

Tích $G(i, k) A$ chỉ thay đổi các hàng $i$ và $k$ của $A$. Hàng $i$ trở thành $c$ lần hàng $i$ cộng $s$ lần hàng $k$, và hàng $k$ trở thành $-s$ lần hàng $i$ cộng $c$ lần hàng $k$. Việc này tốn $6$ flop mỗi cột. Ma trận này trực giao, vì các cột $i$ và $k$ của nó trực chuẩn và các cột khác là các cột của $I$. Với một cặp số $(a, b) \ne (0, 0)$, lựa chọn
$$ r = \pm \sqrt{a^{2} + b^{2}} , \qquad c = \frac{a}{r} , \qquad s = \frac{b}{r} $$ {#eq:qrl-givens-cs}
cho $\begin{pmatrix} c & s \\ -s & c \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} r \\ 0 \end{pmatrix}$, vì $c a + s b = (a^{2} + b^{2})/r = r$ và $-s a + c b = (-b a + a b)/r = 0$. Với $(a, b) = (3, 4)$, ta có $c = \tfrac35$, $s = \tfrac45$ và $r = 5$.

Một phép quay và một phép phản xạ đều có thể đưa $(3, 4)$ tới $(5, 0)$, nhưng chúng là các ánh xạ khác nhau. Phép phản xạ $\begin{pmatrix} 0.6 & 0.8 \\ 0.8 & -0.6 \end{pmatrix}$, với gương trực giao với $(-1, 2)$, có định thức $-1$ và đảo hướng của mặt phẳng. Phép quay có định thức $c^{2} + s^{2} = 1$ và giữ nguyên hướng.

## Tính c và s mà không bị tràn số

Công thức @eq:qrl-givens-cs bình phương $a$ và $b$. Trong độ chính xác kép, $a^{2}$ bị tràn trên khi $\lvert a \rvert > 1.3 \cdot 10^{154}$ và bị tràn dưới về 0 khi $\lvert a \rvert < 1.5 \cdot 10^{-162}$, ngay cả khi $r$ là một số chuẩn. Cách chữa là chia cho số lớn hơn trước.

::: algorithm alg:qrl-givens (Một phép quay Givens không bị tràn số)
1. nếu $b = 0$: trả về $c = 1$, $s = 0$, $r = a$
2. nếu $\lvert b \rvert > \lvert a \rvert$:
3. | $t \leftarrow a/b$, $\tau \leftarrow \operatorname{sign}(b) \sqrt{1 + t^{2}}$, $s \leftarrow 1/\tau$, $c \leftarrow t/\tau$, $r \leftarrow b \tau$
4. ngược lại:
5. | $t \leftarrow b/a$, $\tau \leftarrow \operatorname{sign}(a) \sqrt{1 + t^{2}}$, $c \leftarrow 1/\tau$, $s \leftarrow t/\tau$, $r \leftarrow a \tau$
:::

::: proposition prop:qrl-givens-safe (Phép quay là an toàn) {lean="none: khẳng định nói về các đại lượng trung gian của một thuật toán bằng mã giả và về tràn số trong dấu phẩy động, mà Mathlib không mô hình hóa"}
Trong số học chính xác, @alg:qrl-givens trả về $c$, $s$ và $r$ với $c^{2} + s^{2} = 1$ và $\begin{pmatrix} c & s \\ -s & c \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} r \\ 0 \end{pmatrix}$, và $\lvert r \rvert = \sqrt{a^{2} + b^{2}}$. Mọi đại lượng trung gian đều bị chặn về giá trị tuyệt đối bởi 2 hoặc bởi $\lvert r \rvert$. Vậy trong dấu phẩy động, không kết quả trung gian nào bị tràn trên trừ khi $r$ bị tràn trên.
:::

::: proof
Xét trường hợp $\lvert b \rvert > \lvert a \rvert$; trường hợp kia giống vậy với $a$ và $b$ đổi chỗ, và trường hợp $b = 0$ là trực tiếp. Khi đó $\lvert t \rvert < 1$, nên $1 \le \lvert \tau \rvert < \sqrt{2}$, các số $s = 1/\tau$ và $c = t/\tau$ có độ lớn không quá 1, và $c^{2} + s^{2} = (t^{2} + 1)/\tau^{2} = 1$. Tiếp theo, $r = b \tau$ có $r^{2} = b^{2} (1 + a^{2}/b^{2}) = a^{2} + b^{2}$. Cuối cùng $c a + s b = (t a + b)/\tau = (a^{2}/b + b)/\tau = b \tau^{2}/\tau = r$, và $-s a + c b = (-a + t b)/\tau = 0$. Các đại lượng trung gian là $t$, $1 + t^{2}$, $\tau$, $s$ và $c$, tất cả có giá trị tuyệt đối không quá 2, và $r$.
:::

Khi $\lvert a \rvert \ll \lvert b \rvert$, thương $t$ có thể bị tràn dưới. Điều này vô hại: khi đó $c$ rất nhỏ, và sai số tuyệt đối của nó nhỏ hơn số chuẩn nhỏ nhất. Hàm `Givens` làm theo thuật toán. Với $(3, 4)$, phép kiểm thử `TestGivens` tìm được $c = 0.6$, $s = 0.8$ và $r = 5$ trong độ chính xác kép. Với $(3 \cdot 10^{200}, 4 \cdot 10^{200})$, công thức @eq:qrl-givens-cs cho $r = +\infty$, trong khi `Givens` trả về $r = 4.9999999999999995 \cdot 10^{200}$, nhỏ hơn $5 \cdot 10^{200}$ một đơn vị ở chữ số cuối. Với $(3 \cdot 10^{-200}, 4 \cdot 10^{-200})$, công thức cho $r = 0$, vì cả hai bình phương đều bị tràn dưới, và `Givens` trả về $5 \cdot 10^{-200}$.

## QR bằng các phép quay

Các phép quay đưa một ma trận đầy $m \times n$ về dạng tam giác với $3 m n^{2} - n^{3}$ flop tính tới bậc cao nhất, nhiều hơn QR Householder một nửa. Chúng có lợi khi phần lớn các phần tử bên dưới đường chéo đã bằng 0, như trong một ma trận Hessenberg, dạng mà thuật toán QR của Chương 7 làm việc trên đó.

Để phân tích một ma trận Hessenberg trên $H$ cấp $n$, phép quay $k$ tác động lên các hàng $k$ và $k + 1$ và làm phần tử $(k + 1, k)$ bằng 0:
$$ G_{n - 1} \cdots G_2 G_1 H = R , \qquad H = G_1^{\mathsf T} G_2^{\mathsf T} \cdots G_{n - 1}^{\mathsf T} R = Q R . $$ {#eq:qrl-hessenberg-qr}
Phép quay $k$ tốn $6 (n - k + 1)$ flop, nên phép phân tích tốn $3 n^{2}$ flop tính tới bậc cao nhất, so với $\tfrac43 n^{3}$ cho QR Householder của một ma trận đầy. Hàm `HessenbergQR` trả về $R$ và các cặp $(c_k, s_k)$. Phép kiểm thử `TestHessenbergQR` phân tích một ma trận Hessenberg ngẫu nhiên cấp 8 bằng 7 phép quay và tìm được $\lVert H - Q R \rVert_F / \lVert H \rVert_F = 1.7 \cdot 10^{-16}$.

Tích $R Q = R G_1^{\mathsf T} \cdots G_{n - 1}^{\mathsf T}$ lại là Hessenberg trên. Phép quay $G_k^{\mathsf T}$ bên phải tổ hợp các cột $k$ và $k + 1$, nên nó chỉ có thể tạo một phần tử khác 0 ở vị trí $(k + 1, k)$. Đây là bước của thuật toán QR của Chương 7, với $O(n^{2})$ flop trên một ma trận Hessenberg.

::: check chk:qrl-givens
1. Tìm $c$, $s$ và $r$ cho $(a, b) = (-1, 1)$ bằng @alg:qrl-givens.
2. Vì sao $G(i, k) A$ tốn $6$ flop mỗi cột, bất kể số hàng?
3. Một phép phản xạ và một phép quay đều đưa $(3, 4)$ tới $(5, 0)$. Định thức của chúng là bao nhiêu?
:::

---
title: "Biến đổi Fourier trên trường hữu hạn"
source: content/D5-coding-theory/05-finite-fields-coding/05-ffc-fourier.md
source_hash: "72a02115"
translator: agent
reviewed_by: ""
---

Trong mục này $F = \mathbb{F}_{q^m}$, độ dài $n$ chia hết $q^m - 1$, và $\alpha \in F$ có cấp $n$. Đặc số không chia hết $q^m - 1$, nên $n$ khả nghịch trong $F$.

## Phép biến đổi và phép biến đổi ngược

::: definition def:ffc-fourier (Biến đổi Fourier trên trường hữu hạn)
Cho $v = (v_0, \dots, v_{n-1}) \in F^n$. **Biến đổi Fourier trên trường hữu hạn** của nó là từ $V = (V_0, \dots, V_{n-1})$ với
$$ V_j = \sum_{i=0}^{n-1} v_i \alpha^{ij} . $$
:::

::: lean def:ffc-fourier
:::

Với $v(x) = v_0 + v_1 x + \dots + v_{n-1} x^{n-1}$, định nghĩa này nói rằng $V_j = v(\alpha^j)$. Vì $\alpha^n = 1$, ta có thể đọc chỉ số $j$ modulo $n$.

::: theorem thm:ffc-fourier-inverse (Phép biến đổi ngược)
Với $i = 0, \dots, n - 1$,
$$ v_i = \frac{1}{n} \sum_{j=0}^{n-1} V_j \alpha^{-ij} . $$
Vậy phép biến đổi là một song ánh từ $F^n$ vào $F^n$.
:::

::: proof
Tổng theo $j$ bằng $\sum_k v_k \sum_j \alpha^{(k-i)j}$. Với $k = i$, tổng bên trong bằng $n$. Với $k \ne i$, đặt $\beta = \alpha^{k-i}$. Khi đó $\beta \ne 1$ và $\beta^n = 1$, nên tổng bên trong là $(\beta^n - 1)/(\beta - 1) = 0$. Vậy tổng kép bằng $n v_i$. Công thức cho thấy phép biến đổi là đơn ánh, và $F^n$ hữu hạn.
:::

::: lean thm:ffc-fourier-inverse
:::

[[discrete-fourier-transform|Biến đổi Fourier rời rạc]] của A2 có $e^{-2\pi i/N}$ thay cho $\alpha$ và có thừa số $1/\sqrt{N}$ ở cả hai phía (@def:cip-dft). Cách chọn đó làm cho phép biến đổi là unita. Trên một trường hữu hạn, toàn bộ thừa số được đưa vào phép biến đổi ngược, và không có sai số làm tròn.

::: algorithm alg:ffc-fourier (Biến đổi Fourier trên trường hữu hạn)
1. đầu vào: $v \in F^n$ và $\alpha \in F$ có cấp $n$
2. với $j = 0, \dots, n - 1$: $V_j \leftarrow v(\alpha^j)$, theo quy tắc Horner
3. trả về $V$
:::

::: lean alg:ffc-fourier
:::

Thuật toán này tốn khoảng $n^2$ phép nhân và $n^2$ phép cộng trong $F$.

## Tích chập

Với $u, v \in F^n$, tích chập $u * v$ là từ có các thành phần $(u * v)_k = \sum u_i v_l$, tổng lấy trên mọi cặp với $i + l \equiv k \pmod n$. Nó chứa các hệ số của $u(x) v(x)$ modulo $x^n - 1$.

::: proposition prop:ffc-convolution (Tích chập trở thành tích)
Cho $U$, $V$ và $W$ là biến đổi của $u$, $v$ và $w = u * v$. Khi đó $W_j = U_j V_j$ với mọi $j$.
:::

::: proof
Vì $\alpha^n = 1$, số $\alpha^{kj}$ chỉ phụ thuộc vào $k$ modulo $n$. Vậy $W_j$ là tổng của $u_i v_l \alpha^{(i + l)j}$ trên mọi cặp $i, l$, và tổng này bằng $U_j V_j$.
:::

::: lean prop:ffc-convolution
:::

## Các từ trên trường nhỏ

Các từ của một mã trên $\mathbb{F}_q$ có biến đổi trên trường lớn hơn $F$.

::: proposition prop:ffc-conjugate-spectrum (Các giá trị liên hợp)
Cho $V$ là biến đổi của $v \in F^n$. Mọi chữ cái của $v$ nằm trong $\mathbb{F}_q$ đúng khi $V_{qj} = V_j^q$ với mọi $j$, chỉ số lấy modulo $n$.
:::

::: proof
Ánh xạ $a \mapsto a^q$ có tính cộng, nên $V_j^q = \sum_i v_i^q \alpha^{qij}$. Đây là biến đổi của từ $v' = (v_0^q, \dots, v_{n-1}^q)$ tại chỉ số $qj$. Nếu mọi $v_i$ nằm trong $\mathbb{F}_q$ thì $v' = v$ và $V_j^q = V_{qj}$. Ngược lại, giả sử $V_j^q = V_{qj}$ với mọi $j$. Vì $\gcd(q, n) = 1$, chỉ số $qj$ chạy qua mọi thặng dư. Vậy $v'$ và $v$ có cùng biến đổi, và $v' = v$ theo @thm:ffc-fourier-inverse. Do đó $v_i^q = v_i$, và $v_i \in \mathbb{F}_q$.
:::

::: lean prop:ffc-conjugate-spectrum
:::

Vậy với một từ trên $\mathbb{F}_q$, giá trị tại một chỉ số xác định các giá trị trên cả lớp kề chia đường tròn chứa nó. Nếu $V_s = 0$ thì $V$ bằng 0 trên toàn bộ $K_s$.

::: example ex:ffc-spectrum (Một từ độ dài 15)
Cho $q = 2$ và $\alpha$ như trong @ex:ffld-f16. Từ $v$ độ dài 15 với $v(x) = 1 + x + x^4$ có các chữ số 1 tại 0, 1 và 4. Vì $v(\alpha) = 0$, ta có $V_j = 0$ với $j = 1, 2, 4, 8$. Chương trình tìm được $V_j = 1$ với $j = 0, 5, 10$, $V_j = \alpha^5$ với $j = 3, 11, 12, 14$, và $V_j = \alpha^{10}$ với $j = 6, 7, 9, 13$. Chẳng hạn $V_6 = V_3^2$ (@fig:ffc-fourier).
:::

::: figure fig:ffc-fourier {fig=d5-ffc-fourier width=1}
Một từ trên $\mathbb{F}_2$ độ dài 15 (trên) và biến đổi của nó trên $\mathbb{F}_{16}$ (dưới). Mỗi đường ở hình dưới nối các chỉ số của một lớp kề chia đường tròn. Giá trị tại $2j$ là bình phương của giá trị tại $j$.
:::

Phép biến đổi còn đo được trọng số. Hãy kéo dài $V$ thành một dãy tuần hoàn với $V_{j+n} = V_j$ với mọi số nguyên $j$. Độ phức tạp tuyến tính của dãy là số $L \ge 0$ nhỏ nhất sao cho có các hằng số $c_1, \dots, c_L \in F$ với $V_j = c_1 V_{j-1} + \dots + c_L V_{j-L}$ với mọi số nguyên $j$.

::: proposition prop:ffc-blahut (Định lý Blahut) {lean="none: chứng minh cần lý thuyết về thanh ghi ngắn nhất của một dãy tuần hoàn, mà môđun không có; chứng minh dài"}
Cho $V$ là biến đổi của $v \in F^n$. Trọng số $\operatorname{wt}(v)$ bằng độ phức tạp tuyến tính của dãy tuần hoàn $V$.
:::

Với $v = 0$, cả hai số đều bằng 0. Chương 8 chứng minh định lý này và dùng nó để giải mã. Từ trong @ex:ffc-spectrum có trọng số 3, nên 15 giá trị của nó thỏa mãn một hệ thức truy hồi có ba số hạng.

::: check chk:ffc-fourier
1. Cho $n = 1$. Biến đổi của $v = (v_0)$ là gì?
2. Tìm biến đổi của từ $(1, 1, \dots, 1)$ độ dài $n$, và biến đổi của $(1, 0, \dots, 0)$.
3. Một từ $v \in \mathbb{F}_2^{15}$ có $V_5 = \alpha$. Vì sao điều này không thể xảy ra?
:::

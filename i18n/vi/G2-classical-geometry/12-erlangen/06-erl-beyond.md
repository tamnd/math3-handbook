---
title: Vượt ra ngoài mặt phẳng
source: content/G2-classical-geometry/12-erlangen/06-erl-beyond.md
source_hash: "a087d2b1"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:erl-three-reflections dùng hai sự kiện về dạng: mỗi vectơ $w \ne e_3$ với $B(w, w) = B(e_3, e_3)$ cho một $w - e_3$ không đẳng hướng, và $B$ xác định trên $e_3^{\perp}$. Cả hai đều sai với các dạng tổng quát. Dạng $x_1 y_1 + x_2 y_2 - x_3 y_3 - x_4 y_4$ có các mặt phẳng đẳng hướng, và một vectơ $w$ có thể có $w - e_4$ đẳng hướng. Dù vậy **định lý Cartan-Dieudonné** vẫn đúng với mọi dạng không suy biến.

::: theorem thm:erl-cartan-dieudonne (Cartan và Dieudonné)
Cho $B$ là một dạng song tuyến tính đối xứng không suy biến trên một không gian vectơ thực $V$ chiều $n$. Mỗi phần tử của $\mathrm{O}(B)$ là tích của nhiều nhất $n$ phép phản xạ của $B$.
:::

::: proof
Ta quy nạp theo $n$. Với $n = 1$, $\mathrm{O}(B) = \{1, -1\}$, ánh xạ đồng nhất là tích rỗng, và $-1 = r_v$ với mỗi $v \ne 0$. Cho $n \ge 2$ và cho $f$ thuộc $\mathrm{O}(B)$. Có ba trường hợp.

(a) $f$ giữ cố định một vectơ không đẳng hướng $x$. Khi đó $V = \mathbb{R} x \oplus x^{\perp}$, và $B$ không suy biến trên $x^{\perp}$. Ánh xạ $f$ giữ $x^{\perp}$, vì $B(f y, x) = B(f y, f x) = B(y, x)$. Theo giả thiết quy nạp, thu hẹp của nó lên $x^{\perp}$ là tích của nhiều nhất $n - 1$ phép phản xạ $r_u$ với $u$ thuộc $x^{\perp}$. Mỗi $r_u$ giữ cố định $x$, nên cùng tích đó bằng $f$ trên toàn bộ $V$.

(b) Có một $x$ không đẳng hướng với $f(x) - x$ không đẳng hướng. Theo @lem:erl-reflection-moves-vector, $g = r_{f(x) - x} f$ giữ cố định $x$. Theo (a), $g$ là tích của nhiều nhất $n - 1$ phép phản xạ, và $f = r_{f(x) - x} g$ là tích của nhiều nhất $n$ phép phản xạ.

(c) Không có (a) cũng không có (b). Khi đó $q(x) = B(f x - x, f x - x)$ bằng không với mỗi $x$ không đẳng hướng. Các vectơ không đẳng hướng là phần bù của tập không điểm của đa thức khác không $B(x, x)$, nên chúng trù mật trong $V$. Đa thức $q$ bằng không trên một tập trù mật, nên nó bằng không trên $V$. Cho $W$ là ảnh của $f - 1$. Khi đó $B(w, w) = 0$ với mỗi $w$ thuộc $W$, và nhờ đồng nhất thức phân cực $B$ bằng không trên $W \times W$. Với mọi $x$ và $y$,
$$B(f x - x, y) = B(f x, y) - B(f x, f y) = -B(f x, f y - y).$$
Vì $f$ là toàn ánh và $B$ không suy biến, $y$ thuộc $W^{\perp}$ khi và chỉ khi $f y = y$. Vậy $W^{\perp}$ là tập các vectơ cố định của $f$. Nó chứa $W$, nên $(f - 1)^2 = 0$, và $\det f = 1$. Theo giả thiết của (c), $W^{\perp}$ không chứa vectơ không đẳng hướng nào, nên $B$ bằng không trên $W^{\perp}$ và $W^{\perp} \subseteq W$. Vậy $W = W^{\perp}$, và $n = \dim W + \dim W^{\perp}$ là số chẵn. Chọn một $v$ không đẳng hướng và đặt $g = r_v f$. Khi đó $\det g = -1$, nên $g$ không thuộc trường hợp (c), và $g$ là tích của nhiều nhất $n$ phép phản xạ. Mỗi phép phản xạ có định thức $-1$, nên số phép phản xạ là lẻ, và vì $n$ chẵn nên nó nhiều nhất là $n - 1$. Vậy $f = r_v g$ là tích của nhiều nhất $n$ phép phản xạ.
:::

Cận $n$ là tốt nhất. Một tích của $k$ phép phản xạ giữ cố định mỗi vectơ của giao của $k$ siêu phẳng $v_i^{\perp}$, một không gian con có chiều ít nhất $n - k$. Ánh xạ $-1$ chỉ giữ cố định $0$, nên nó cần $n$ phép phản xạ. Trên $S^2$ đây là ánh xạ xuyên tâm, tích của các phép phản xạ qua ba mặt phẳng tọa độ. Trong $\mathbb{R}^2$ và $\mathbf{H}^2$ một phép đối xứng trượt cũng cần ba phép phản xạ. Các ma trận có cỡ $3 \times 3$, dù các mặt phẳng có chiều $2$.

Tính không suy biến là cần thiết. Cho $B(x, y) = x_1 y_1$ trên $\mathbb{R}^2$. Mỗi $v$ không đẳng hướng có $v_1 \ne 0$, và $r_v$ giữ cố định $e_2$, vì $B(e_2, v) = 0$. Vậy mỗi tích các phép phản xạ giữ cố định $e_2$. Nhưng $(x_1, x_2) \mapsto (x_1, 2 x_2)$ giữ nguyên $B$ và không giữ cố định $e_2$.

Với các ký số $(n, 0)$ và $(n - 1, 1)$, các bước của @sec:erl-three-reflections cho một chứng minh ngắn hơn. Viết $B = \operatorname{diag}(1, \ldots, 1, \varepsilon)$. Một phép phản xạ đưa $f(e_n)$ trở về $e_n$, như ở bước 1, với bất đẳng thức Cauchy-Schwarz hoặc @thm:hyb-reverse-cauchy-schwarz. Phần còn lại giữ $e_n^{\perp}$, nơi $B$ là tích vô hướng và mỗi vectơ khác không đều không đẳng hướng. Ở đó một phép phản xạ đưa ảnh của $e_{n-1}$ trở về, rồi ảnh của $e_{n-2}$, và cứ thế, tổng cộng nhiều nhất $n$ phép phản xạ. Vậy mỗi phép đẳng cự của mặt cầu $S^{n-1}$ hoặc của không gian hyperbolic $\mathbf{H}^{n-1}$ là tích của nhiều nhất $n$ phép phản xạ qua các mặt cầu lớn hoặc qua các siêu phẳng. Qua bản đồ afin, điều đó cũng đúng với $\mathrm{E}(n-1)$. Trong mỗi trường hợp các ma trận có cỡ $n \times n$, lớn hơn chiều của không gian một đơn vị, và nhóm con ổn định của điểm gốc là $\mathrm{O}(n-1)$, như trong @thm:erl-homogeneous.

## Các hình học Klein trong chiều ba

Một hình học mẫu theo nghĩa của Thurston là một đa tạp đơn liên $X$ cùng với một nhóm Lie $G$ gồm các vi phôi tác động bắc cầu, với các nhóm con ổn định compact. Nhóm $G$ phải cực đại trong các nhóm như vậy, và phải có ít nhất một đa tạp compact được mô phỏng theo $X$. Trong chiều $2$ có ba hình học: $S^2$, $\mathrm{E}^2$ và $\mathbf{H}^2$, ba hình học của chương này. Trong chiều $3$ Thurston tìm thấy tám hình học [@thurston1982]:
$$S^3, \quad \mathrm{E}^3, \quad \mathbf{H}^3, \quad S^2 \times \mathbb{R}, \quad \mathbf{H}^2 \times \mathbb{R}, \quad \mathrm{Nil}, \quad \mathrm{Sol}, \quad \widetilde{\mathrm{SL}_2(\mathbb{R})}.$$
Ba hình học đầu là các không gian có độ cong không đổi, và nhóm đẳng cự của chúng là $\mathrm{O}(4)$, $\mathrm{E}(3)$ và $\mathrm{O}^+(3,1)$. Hai hình học tiếp theo là các tích. Ba hình học cuối là các nhóm Lie tác động lên chính chúng, với thêm các phép quay. Giả thuyết hình học hóa của Thurston, được Perelman chứng minh năm 2003, nói rằng mỗi đa tạp compact chiều $3$ có thể cắt thành các mảnh dọc theo các mặt cầu và các mặt xuyến, và mỗi mảnh mang một trong tám hình học. Như vậy danh sách các không gian thuần nhất của Klein đã trở thành một công cụ cho tô pô của các đa tạp.

Một mặt có độ cong thay đổi không có nhóm đẳng cự bắc cầu nào, và nó không phải là một hình học Klein. Élie Cartan đã kết hợp hai quan điểm. Một hình học Cartan trông giống $G / H$ tới bậc nhất tại mỗi điểm, và độ cong của nó đo nó cách $G / H$ bao xa. Các hình học Klein là các hình học Cartan phẳng, và một mặt với một mêtric Riemann là một hình học Cartan được mô phỏng theo $\mathrm{E}^2$.

::: check chk:erl-beyond
1. Trong $\mathrm{O}(5)$, $-1$ cần bao nhiêu phép phản xạ? Còn ánh xạ đồng nhất thì sao?
2. Với dạng $x_1 y_1 - x_2 y_2$ trên $\mathbb{R}^2$, hãy viết phép phản xạ $r_v$ với $v = (1, 0)$, và kiểm tra rằng nó giữ nguyên $B$.
3. Trong tám hình học của Thurston, những hình học nào có nhóm đẳng cự của độ cong không đổi?
:::

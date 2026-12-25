---
title: "Bài tập"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/exercises.md
source_hash: "21a4cb5b"
translator: agent
reviewed_by: ""
---

::: exercise exr:spbd-diagonal-matrix {level=1}
Cho $D = \operatorname{diag}(d_1, \dots, d_n)$ với các $d_j$ thực, không nhất thiết phân biệt. Chứng minh rằng độ đo phổ của $x$ là $\sum_j |x_j|^2 \delta_{d_j}$. Với $D = \operatorname{diag}(0, 1, 1, 3)$, mô tả mọi vectơ đơn vị $x$ có $\mu_x = \frac12 (\delta_1 + \delta_3)$, và tính $E([1, 2]) x$ cho chúng.
:::

::: exercise exr:spbd-reflection {level=1}
Cho $R$ tự liên hợp với $R^2 = I$, $R \ne \pm I$. Chứng minh rằng $\sigma(R) = \{-1, 1\}$ và $E(\{1\}) = \frac12 (I + R)$. Với $(R u)(t) = u(-t)$ trên $L^2(\mathbb{R})$, tìm độ đo phổ của $u = \chi_{[0, 1]}$.
:::

::: exercise exr:spbd-square-root {level=1}
Cho $A$ tự liên hợp với $\langle x, A x \rangle \ge 0$ với mọi $x$. Định nghĩa $\sqrt A = f(A)$ bằng phép tính Borel với $f(t) = \sqrt t$ trên $\sigma(A)$. Chứng minh rằng $\sqrt A$ tự liên hợp với $\langle x, \sqrt A x \rangle \ge 0$ và $(\sqrt A)^2 = A$, và rằng nó là căn bậc hai của @prop:gelf-square-root. Tìm độ đo phổ của $x$ đối với $\sqrt A$ theo $\mu_x$.
:::

::: exercise exr:spbd-multiplication-measure {level=1}
Cho $g(t) = t^2$ và cho $M_g$ tác động trên $L^2[0, 1]$. Tìm các độ đo phổ của $u = 1$ và của $u(t) = t$ đối với $M_g$, và phép chiếu $E([0, \frac14])$.
:::

::: exercise exr:spbd-pvm-integral {level=2}
Chứng minh @prop:spbd-pvm-integral. Trước hết định nghĩa $\int s \, dE = \sum_j c_j E(\Omega_j)$ với $s$ đơn giản và chứng minh rằng nó không phụ thuộc vào biểu diễn của $s$, rằng nó tuyến tính và nhân tính, và rằng $\lVert (\int s \, dE) x \rVert^2 = \int |s|^2 \, d\mu^E_x$. Sau đó chuyển qua các giới hạn đều.
:::

::: exercise exr:spbd-support {level=2}
Chứng minh @prop:spbd-support. Với phần 1, chứng minh rằng $\lambda \in \sigma(A)$ nằm trong giá bằng gợi ý sau mệnh đề. Sau đó chứng minh rằng một điểm $\lambda$ của giá là một trị riêng xấp xỉ, dùng các vectơ đơn vị trong ảnh của $E((\lambda - \frac1n, \lambda + \frac1n))$.
:::

::: exercise exr:spbd-semicircle {level=2}
Trên $\ell^2(\mathbb{N})$ với $\mathbb{N} = \{1, 2, \dots\}$ cho $(A u)(n) = 2 u(n) - u(n + 1) - u(n - 1)$, với $u(0) = 0$. Chứng minh rằng $(U u)(\theta) = \sum_n u(n) \sqrt 2 \sin n\theta$ là unita từ $\ell^2(\mathbb{N})$ lên $L^2((0, \pi), d\theta / \pi)$ và rằng $U A U^{-1}$ là phép nhân với $2 - 2 \cos \theta$. Suy ra rằng độ đo phổ của $\delta_1$ có mật độ $\frac{1}{2\pi} \sqrt{\lambda (4 - \lambda)}$ trên $[0, 4]$, luật nửa đường tròn, và kiểm tra các mômen $1, 2, 5, 14$ của nó với $k \le 3$ bằng cách so với $\langle \delta_1, A^k \delta_1 \rangle$.
:::

::: exercise exr:spbd-arcsine-moments {level=2}
Chứng minh @eq:spbd-central-binomial bằng cách lấy tích phân: đổi biến $\lambda = 4 \sin^2 \varphi$ và dùng công thức Wallis $\int_0^{\pi/2} \sin^{2k} \varphi \, d\varphi = \frac{\pi}{2} \binom{2k}{k} 4^{-k}$. Cũng kiểm tra rằng mật độ arcsin có khối lượng toàn phần $1$.
:::

::: exercise exr:spbd-multiplicity {level=2}
Chứng minh rằng $M_x$ trên $L^2[0, 1]$ có vectơ cyclic $1$. Chứng minh rằng $M_x \oplus M_x$ trên $L^2[0, 1] \oplus L^2[0, 1]$ không có vectơ cyclic: với $(f, g)$, vectơ $(\overline{g}, -\overline{f})$ trực giao với mọi $p(A)(f, g)$. Suy ra rằng hai toán tử có cùng phổ và cùng kiểu phổ nhưng không tương đương unita.
:::

::: exercise exr:spbd-spectrum-supports {level=3}
Chứng minh rằng $\sigma(A)$ là bao đóng của hợp các giá của các độ đo $\mu_x$, $x \in \mathcal{H}$. Chứng minh rằng nếu $\mathcal{H}$ khả li, thì có một $x$ mà giá là toàn bộ $\sigma(A)$, và cho một ví dụ trong đó không $x$ nào là cyclic.
:::

::: exercise exr:spbd-cantor-singular {level=3}
Cho $\mu_c$ là độ đo Cantor, có hàm phân phối là hàm Cantor $F$. Chứng minh rằng $\mu_c$ không có nguyên tử, vì $F$ liên tục, và rằng $\mu_c$ của tập Cantor bằng $1$, trong khi độ đo Lebesgue của tập này bằng $0$. Suy ra rằng phép nhân với $x$ trên $L^2(\mu_c)$ có phổ thuần túy kỳ dị liên tục, bằng tập Cantor.
:::

::: exercise exr:spbd-rank-one {level=3}
Cho $B_c u = x u + c \langle 1, u \rangle 1$ trên $L^2[0, 1]$ với $c \ne 0$ thực, như trong @ex:spbd-rank-one. Chứng minh rằng $B_c$ tự liên hợp và không có trị riêng trong $[0, 1]$. Chứng minh rằng nó có đúng một trị riêng bên ngoài $[0, 1]$, cho bởi công thức của @ex:spbd-rank-one với cả hai dấu của $c$, và rằng độ đo phổ của $1$ có một nguyên tử với khối lượng $\lambda (\lambda - 1) / c^2$ tại đó.
:::

::: exercise exr:spbd-normal-parts {level=3}
Chứng minh @thm:spbd-normal mà không dùng @thm:gelf-functional-calculus, từ các phần tự liên hợp $B = \frac12 (T + T^*)$ và $C = \frac{1}{2i} (T - T^*)$, vốn giao hoán. Chứng minh rằng mỗi $E_B(\Omega)$ giao hoán với mỗi $E_C(\Omega')$. Phân hoạch $\sigma(B)$ và $\sigma(C)$ thành các tập Borel $\Omega_i$ và $\Omega'_j$ có đường kính nhỏ, chọn $(s_i, t_j) \in \Omega_i \times \Omega'_j$, và chứng minh rằng các tổng $\sum_{i, j} f(s_i, t_j) E_B(\Omega_i) E_C(\Omega'_j)$ hội tụ theo chuẩn với mọi $f \in C(\sigma(B) \times \sigma(C))$. Sau đó áp dụng nhận xét sau @thm:spbd-borel-calculus.
:::

::: exercise exr:spbd-powers {level=3}
Cho $A$ tự liên hợp với $\sigma(A) \subseteq [0, 1]$. Chứng minh rằng $A^n \to E(\{1\})$ mạnh, và rằng sự hội tụ là theo chuẩn khi và chỉ khi $1$ không phải là một điểm giới hạn của $\sigma(A)$. Các giới hạn là gì với $M_x$ trên $L^2[0, 1]$ và với một phép chiếu?
:::

::: exercise exr:spbd-von-neumann {level=4 source=vonneumann1930}
Von Neumann chứng minh định lý phổ cho một toán tử tự liên hợp không bị chặn $A$ qua phép biến đổi Cayley $V = (A - i)(A + i)^{-1}$ của nó. Theo @prop:sadj-cayley, $V$ là unita, $1 - V$ đơn ánh với ảnh $D(A)$, và $A = i (1 + V)(1 - V)^{-1}$. Cho $F$ là độ đo giá trị phép chiếu của $V$, và cho $E(\Omega) = F(\{ z \in \mathbb{T} \setminus \{1\} : i (1 + z)/(1 - z) \in \Omega \})$. Chứng minh rằng $F(\{1\}) = 0$, rằng $E$ là một độ đo giá trị phép chiếu trên $\mathbb{R}$, và rằng với $x \in D(A)$, $\langle x, A x \rangle = \int \lambda \, d\mu^E_x(\lambda)$.
:::

::: exercise exr:spbd-riesz-monotone {level=4 source=riesznagy1955}
Riesz dựng các phép chiếu phổ mà không dùng độ đo. Cho $A$ tự liên hợp. Trước hết chứng minh rằng một dãy giảm các toán tử tự liên hợp $S_1 \ge S_2 \ge \dots \ge 0$ hội tụ mạnh. Với $t \in \mathbb{R}$, chọn các đa thức $p_n$ giảm tới $\chi_{(-\infty, t]}$ trên $\sigma(A)$ và cho $E(t)$ là giới hạn mạnh của $p_n(A)$. Chứng minh rằng $E(t)$ là một phép chiếu không phụ thuộc vào lựa chọn, và rằng nó tăng và liên tục phải theo $t$. Cuối cùng chứng minh rằng $A$ là giới hạn theo chuẩn của các tổng $\sum_j \lambda_j (E(t_j) - E(t_{j-1}))$ khi độ mịn dần tới $0$.
:::

::: exercise exr:spbd-moments-compute {level=2 compute=true}
Tính các vectơ $v_k = A^k\delta_0$ với $k \le 30$, trong đó $A$ là ma trận của $-\Delta$ trên cửa sổ $\{-31, \dots, 31\}$, bằng cách áp dụng $A$ một lần mỗi bước, một lượt bằng số nguyên 64 bit và một lượt bằng dấu phẩy động. Kiểm tra rằng các giá trị nguyên thỏa mãn $v_k(0) = \binom{2k}{k}$. Tìm $k$ đầu tiên mà tại đó một phần tử nào đó của vectơ dấu phẩy động bị sai, và giải thích vì sao $k$ này không phụ thuộc vào thứ tự mà mỗi bước cộng ba số hạng của nó.
:::

::: exercise exr:spbd-lean-real-spectrum {level=2 lean=true}
Trong Mathlib, `IsSelfAdjoint.mem_spectrum_eq_re` nói rằng một điểm $z$ của phổ của một phần tử tự liên hợp của một C*-đại số thỏa mãn $z = \operatorname{Re} z$. Phát biểu điều này trong Lean cho $A$ trong các toán tử bị chặn `H →L[ℂ] H` trên một không gian Hilbert phức, và suy ra rằng phần ảo của mọi điểm của phổ bằng $0$.
:::

## Cùng trao đổi

- Một ma trận là đường chéo trong một cơ sở gồm các vectơ riêng. Giải thích cho một bạn cùng lớp $M_x$ và $-\Delta$ đường chéo theo nghĩa nào, dùng các phép chiếu $E(\Omega)$, dạng nhân và các tổng của @eq:spbd-riemann.
- Thảo luận vì sao phép tính Borel cần hội tụ mạnh trong phần 3 của @thm:spbd-borel-calculus, và điều gì sai nếu dùng chuẩn toán tử.
- Phổ của $M_x \oplus M_x$ bằng phổ của $M_x$. Thảo luận xem những dữ liệu nào, ngoài phổ, xác định một toán tử tự liên hợp sai khác một phép tương đương unita.
- Dự án: chạy quá trình Lanczos cho ma trận của $-\Delta$ trên $\{-n, \dots, n\}$ với một vectơ đơn vị ngẫu nhiên, và quan sát các nút Gauss lấp đầy $[0, 4]$ như thế nào khi $N$ tăng.

---
title: Bài tập
source: content/N10-dynamical-systems/08-symbolic-dynamics/exercises.md
source_hash: "8057df7f"
translator: agent
reviewed_by: ""
---

::: exercise exr:symb-distance {level=1}
Cho $s = \overline{01}$, $t = \overline{0}$ và $r = 0\overline{1}$ trong $\Sigma_2$.

1. Tính $d(s, t)$, $d(t, r)$ và $d(s, r)$ bằng @eq:symb-metric, và kiểm tra bất đẳng thức tam giác cho ba điểm này.
2. Tìm $n$ lớn nhất với $r \in [s_0 \ldots s_{n-1}]$, và so sánh $d(s, r)$ với các cận của @prop:symb-cylinders.
3. Cho $\beta \colon \Sigma_4 \to \Sigma_2$ viết mỗi ký hiệu $j$ thành hai chữ số nhị phân của nó, sao cho $\beta(2\,0\,3\ldots) = 10\,00\,11\ldots$. Chứng minh rằng $\beta$ là một phép đồng phôi.
:::

::: exercise exr:symb-period-three {level=1}
1. Liệt kê tám điểm $s \in \Sigma_2$ với $\sigma^3(s) = s$, và nhóm chúng thành các quỹ đạo của $\sigma$.
2. Qua ánh xạ $\pi(s) = \sum_k s_k 2^{-(k+1)} \bmod 1$ của @sec:symb-markov, tìm các điểm của đường tròn mà chúng cho, và so sánh với các điểm có chu kỳ $3$ của ánh xạ nhân đôi trong @prop:orb-doubling-periodic. Vì sao chỉ có bảy điểm?
3. Phép dịch của $\Sigma_3$ có bao nhiêu điểm có chu kỳ nguyên tố $3$, và chúng tạo thành bao nhiêu quỹ đạo?
:::

::: exercise exr:symb-golden-trace {level=1}
Cho $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ là ma trận của phép dịch tỉ lệ vàng.

1. Tính $A^2$, $A^4$ và $A^5$, và chứng minh rằng $\operatorname{tr} A^5 = 11$.
2. Liệt kê $11$ điểm của phép dịch tỉ lệ vàng với $\sigma^5(s) = s$, dưới dạng các từ độ dài $5$ được lặp lại trong đó $11$ không xuất hiện, kể cả ở chỗ nối cuối với đầu.
3. Chứng minh rằng $\operatorname{tr} A^n = \varphi^n + (-1/\varphi)^n$, và kiểm tra giá trị tại $n = 5$.
:::

::: exercise exr:symb-prime-six {level=2}
1. Dùng @eq:orb-divisor-sum và @thm:symb-shift để tìm số điểm có chu kỳ nguyên tố $6$ của phép dịch của $\Sigma_2$, và số quỹ đạo của chúng.
2. Làm tương tự cho phép dịch tỉ lệ vàng, với @thm:symb-trace.
3. Chứng minh rằng số quỹ đạo có chu kỳ nguyên tố $n$ trong $\Sigma_2$ là $\frac1n \sum_{d \mid n} \mu_M(n/d) 2^d$, với hàm Möbius $\mu_M$. Chứng minh rằng đây là số vòng cổ nhị phân độ dài $n$ không phải là sự lặp lại của một từ ngắn hơn.
:::

::: exercise exr:symb-not-mixing {level=2}
Cho
$$ A = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 0 \\ 1 & 0 & 0 \end{bmatrix} . $$

1. Vẽ đồ thị của $A$, và chứng minh rằng $A$ bất khả quy và không nguyên thủy.
2. Chứng minh rằng $\operatorname{tr} A^n = 0$ với $n$ lẻ và $\operatorname{tr} A^n = 2^{n/2 + 1}$ với $n$ chẵn.
3. Chứng minh rằng phép dịch của $\Sigma_A$ là bắc cầu tô pô và không trộn tô pô, bằng cách tìm các tập mở $U$ và $V$ với $\sigma^n(U) \cap V = \emptyset$ với mọi $n$ lẻ.
4. Chứng minh rằng $\sigma^2$ biến tập $\Sigma_A \cap [0]$ vào chính nó, và trên đó nó liên hợp với phép dịch đầy đủ trên hai ký hiệu.
:::

::: exercise exr:symb-golden-entropy {level=2}
1. Chứng minh rằng số từ độ dài $n$ trong phép dịch tỉ lệ vàng thỏa mãn $W_{n+2} = W_{n+1} + W_n$, bằng cách xét ký hiệu cuối cùng, và suy ra $W_n = F_{n+2}$.
2. Dùng công thức Binet để chứng minh rằng $\frac1n \log W_n \to \log \varphi = 0.4812$, như @thm:symb-growth khẳng định.
3. Cho $X$ là dịch con của $\Sigma_2$ trong đó sau mỗi số $1$ có ít nhất hai số $0$. Viết $X$ dưới dạng $\Sigma_{A'}$ trên một bảng chữ cái thích hợp, và tìm tốc độ tăng của nó.
:::

::: exercise exr:symb-tent-third {level=2}
Cho $T_3(x) = 3x$ với $x \le \frac12$ và $T_3(x) = 3 - 3x$ với $x \ge \frac12$, ánh xạ lều có hệ số góc $3$, và cho $I_0 = [0, \frac13]$ và $I_1 = [\frac23, 1]$.

1. Chứng minh rằng tập $\Lambda$ các điểm có quỹ đạo ở lại trong $[0, 1]$ là tập Cantor $C$.
2. Tìm các hành trình của $\frac13$, $\frac14$ và $\frac34$ dưới $T_3$, với các ký hiệu của $I_0$ và $I_1$.
3. Chứng minh rằng hành trình là một phép liên hợp từ $T_3$ trên $C$ tới phép dịch trên $\Sigma_2$, và tìm điểm có hành trình $\overline{01}$.
:::

::: exercise exr:symb-tent-markov {level=2}
Cho $T$ là ánh xạ lều, và dùng các điểm $0, \frac13, \frac12, \frac23, 1$.

1. Chứng minh rằng chúng cho một phân hoạch Markov của $T$ thành bốn khoảng, và tìm ma trận chuyển $M$ của nó.
2. Chứng minh rằng độ dài của các khoảng tạo thành một vectơ riêng của $M$ ứng với giá trị riêng $2$.
3. Tính $\operatorname{tr} M^n$ với $n = 1, 2, 3$, và so sánh với $2^n$ điểm với $T^n(x) = x$. Những điểm tuần hoàn nào có nhiều hơn một mã, và chúng có những mã nào?
:::

::: exercise exr:symb-invariants {level=2}
1. Cho $h$ là một phép liên hợp từ phép dịch của $\Sigma_A$ tới phép dịch của $\Sigma_{A'}$. Chứng minh rằng $h$ biến các điểm với $\sigma^n(s) = s$ lên các điểm như vậy của $\Sigma_{A'}$, và suy ra $\operatorname{tr} A^n = \operatorname{tr} A'^n$ với mọi $n$.
2. Chứng minh rằng không có hai hệ nào trong số phép dịch đầy đủ trên hai ký hiệu, phép dịch tỉ lệ vàng và phép dịch của ma trận $B$ của @eq:symb-matrix-b liên hợp với nhau.
3. Chứng minh rằng $\Sigma_A$ và $\Sigma_{A^{\mathsf T}}$ có cùng số điểm tuần hoàn. Chứng minh rằng phép đảo ngược các dãy, $R(s)_i = s_{-i}$, là một phép liên hợp từ phép dịch hai phía của $A$ tới nghịch đảo của phép dịch hai phía của $A^{\mathsf T}$.
:::

::: exercise exr:symb-zeta-golden {level=2}
1. Khai triển $1/(1 - t - t^2)$, hàm zeta của phép dịch tỉ lệ vàng, tới $t^6$, và kiểm tra các hệ số với @eq:symb-euler bằng số quỹ đạo lấy từ @thm:symb-trace.
2. Tính $\frac{d}{dt} \log \zeta(t)$ với $\zeta(t) = 1/(1 - t - t^2)$, và tìm lại $\operatorname{tr} A^n$ với $n \le 5$.
3. Một ánh xạ có hàm zeta $1/(1 - 2t - t^2)$. Nó có bao nhiêu điểm bất động, và bao nhiêu điểm có chu kỳ nguyên tố $2$?
:::

::: exercise exr:symb-count-compute {level=2 compute=true}
Dùng các hàm `Words`, `Periodic`, `Search` và `Zeta` của gói `shift` (@alg:symb-count).

1. Với ma trận của @exr:symb-not-mixing và ma trận
$$ C = \begin{bmatrix} 1 & 1 & 0 & 0 \\ 0 & 0 & 1 & 1 \\ 1 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix} , $$
tính $W_n$ và $N_n$ với $n \le 12$ từ các lũy thừa, và kiểm tra chúng bằng `Search`.
2. Ước lượng nghiệm Perron của $C$ từ $W_{n+1}/W_n$, và so sánh với nghiệm lớn nhất của $\det(tI - C)$.
3. Tính các hệ số của $1/\det(I - tC)$ bằng `Zeta`, và kiểm tra chúng với $\exp(\sum N_n t^n/n)$ tới $t^8$.
:::

::: exercise exr:symb-lean {level=2 lean=true}
Trong Lean, hãy định nghĩa ma trận của phép dịch tỉ lệ vàng là `!![1, 1; 1, 0]` có kiểu `Matrix (Fin 2) (Fin 2) ℕ`. Chứng minh rằng vết của lũy thừa bậc năm của nó là $11$, số điểm có chu kỳ $5$ của @exr:symb-golden-trace. Khai triển lũy thừa bằng `pow_succ`, rồi để `simp` với `Matrix.trace_fin_two` tính các phần tử.
:::

::: exercise exr:symb-shift-proof {level=3}
Chứng minh phần 2 và phần 5 của @thm:symb-shift.

1. Chứng minh rằng $\sigma$ biến $[w_0 w_1 \ldots w_{n-1}]$ lên $[w_1 \ldots w_{n-1}]$ với $n \ge 2$ và $[w_0]$ lên $\Sigma_N$, và mọi $s$ có đúng $N$ tạo ảnh $j s$, $0 \le j < N$.
2. Suy ra rằng $\sigma$ biến tập mở thành tập mở.
3. Cho $s \ne t$, khác nhau lần đầu tại vị trí $n$. Chứng minh rằng $d(\sigma^n(s), \sigma^n(t)) \ge 1$.
4. Chứng minh rằng phép dịch hai phía có cùng tính chất với $\sigma^n$ với một $n \in \mathbb{Z}$ nào đó, và rằng với phép dịch một phía không thể thay hằng số $1$ bằng một số lớn hơn nào.
:::

::: exercise exr:symb-edge-shift {level=3}
Cho $M$ là một ma trận cỡ $m \times m$ có các phần tử trong $\{ 0, 1, 2, \ldots \}$, ma trận của một đồ thị $G$ có $M_{ij}$ cạnh từ $i$ tới $j$. Phép dịch cạnh của nó là tập $X_G$ các dãy cạnh $e_0 e_1 \ldots$ trong đó mỗi cạnh kết thúc tại nơi cạnh tiếp theo bắt đầu.

1. Chứng minh rằng $X_G = \Sigma_{A}$ với một ma trận $A$ gồm các số $0$ và $1$ đánh chỉ số bởi các cạnh, và cho biết khi nào $A_{ef} = 1$.
2. Chứng minh rằng số điểm với $\sigma^n(s) = s$ trong $X_G$ là $\operatorname{tr} M^n$, tổng quát hóa @thm:symb-trace.
3. Chứng minh rằng $\det(I - tA) = \det(I - tM)$. (Gợi ý: cả hai đều có hàm zeta của $X_G$.)
4. Áp dụng điều này cho ma trận $M = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ của ánh xạ con mèo trong @sec:symb-markov: tìm ma trận $A$ cỡ $5 \times 5$, và $\operatorname{tr} A^n$.
:::

::: exercise exr:symb-transitive-proof {level=3}
Cho $A$ là một ma trận gồm các số $0$ và $1$ có một số $1$ trong mọi hàng và mọi cột. Chứng minh các chiều ngược lại trong @thm:symb-transitive.

1. Chứng minh rằng mọi tập trụ $[i]$ với một ký hiệu đều gặp $\Sigma_A$.
2. Giả sử phép dịch của $\Sigma_A$ là bắc cầu tô pô. Áp dụng định nghĩa cho $U = [i] \cap \Sigma_A$ và $V = [j] \cap \Sigma_A$, và suy ra rằng $A$ bất khả quy.
3. Giả sử phép dịch là trộn tô pô. Chứng minh rằng với mọi $i, j$ có một $n_{ij}$ với $(A^n)_{ij} > 0$ với mọi $n \ge n_{ij}$, và suy ra rằng $A$ nguyên thủy.
4. Cho $A = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$, có một hàng toàn số $0$. Tìm $\Sigma_A$, và chứng minh rằng phép dịch của nó là trộn tô pô mặc dù $A$ không bất khả quy. Bước nào của phần 1 và phần 2 không còn đúng?
:::

::: exercise exr:symb-logistic-proof {level=3}
Cho $f(x) = 4.1\, x (1 - x)$. Ở đây $\mu < 2 + \sqrt5$, nên chứng minh của @thm:symb-logistic không áp dụng được như nguyên dạng.

1. Tìm $a$ và $|f'(a)|$, và chứng minh rằng $|f'| < 1$ trên một phần của $I_0 \cup I_1$.
2. Kiểm tra bằng số rằng $|(f^2)'(x)| \ge 1.7$ với mọi $x \in \Lambda_2$. (Gợi ý: $(f^2)'(x) = f'(x) f'(f(x))$, và $\Lambda_2$ có bốn khoảng.)
3. Suy ra rằng các khoảng $I_w$ với $w$ độ dài $n$ có độ dài không quá $C \cdot 1.7^{-n/2}$ với một hằng số $C$.
4. Hoàn thành chứng minh của @thm:symb-logistic với $\mu = 4.1$.
:::

::: exercise exr:symb-morse-source {level=4 source=morse1938}
Trong bài báo “Symbolic dynamics” [@morse1938], Morse và Hedlund mã hóa các đường trắc địa của một mặt có độ cong âm bằng các dãy ký hiệu, rồi nghiên cứu các dãy vì chính chúng.

1. Tìm cách một đường trắc địa được biến thành một dãy ký hiệu, và cái gì đóng vai trò của phép dịch.
2. Tìm định nghĩa của họ về một dãy hồi quy, và phần thảo luận của họ về dãy Morse, $0110\,1001\,1001\,0110\ldots$. Chứng minh rằng bao đóng quỹ đạo của nó không phải là toàn bộ $\Sigma_2$.
3. Tìm định lý của họ về số khối độ dài $n$ xuất hiện trong một dãy không tuần hoàn từ một lúc nào đó. So sánh nó với các số $W_n$ của một dịch con kiểu hữu hạn.
:::

::: exercise exr:symb-bowen-source {level=4 source=bowen1970}
Bowen và Lanford chứng minh rằng hàm zeta của các dịch con kiểu hữu hạn là hữu tỉ [@bowen1970].

1. Tìm phát biểu của họ cho @thm:symb-zeta, và lớp các phép dịch mà họ xét.
2. Họ chỉ ra rằng một số dịch con có hàm zeta không hữu tỉ. Tìm lập luận đó.
3. Chứng minh rằng các số $N_n$ của một dịch con kiểu hữu hạn thỏa mãn một hệ thức truy hồi tuyến tính với hệ số hằng, như $N_n = N_{n-1} + N_{n-3}$ đối với ma trận $B$ của @eq:symb-matrix-b. Suy ra lại rằng $\zeta$ hữu tỉ.
:::

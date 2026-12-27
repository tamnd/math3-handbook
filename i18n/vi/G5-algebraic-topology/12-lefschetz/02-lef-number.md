---
title: "Số Lefschetz"
source: content/G5-algebraic-topology/12-lefschetz/02-lef-number.md
source_hash: "02bf86bd"
translator: agent
reviewed_by: ""
---

Các ví dụ của Mục 12.1 gợi ý một con số cho mỗi ánh xạ. Mục này định nghĩa con số đó, chứng tỏ rằng nó chỉ phụ thuộc vào lớp đồng luân, và tính nó từ các ô.

## Định nghĩa

Đồng điều với hệ số trong $\mathbb{Q}$ là đồng điều của Mục 9.2. Nếu $X$ là một phức CW hữu hạn, mỗi $H_k(X; \mathbb{Q})$ là một không gian vectơ hữu hạn chiều, và nó bằng $0$ khi $k > \dim X$. Theo @thm:coh-uct-homology và $\operatorname{Tor}(A, \mathbb{Q}) = 0$, nó bằng $H_k(X) \otimes \mathbb{Q}$, có số chiều là số Betti $b_k(X)$ (@def:shom-betti). Điều tương tự đúng cho một co rút $X$ của một phức CW hữu hạn $Y$. Thật vậy, $r i = \mathrm{id}$ làm cho $H_k(X)$ là một hạng tử trực tiếp của $H_k(Y)$, với phép nhúng $i$ và phép co rút $r$.

::: definition def:lef-number (Số Lefschetz)
Cho $X$ là một không gian có các nhóm đồng điều hữu tỉ $H_k(X; \mathbb{Q})$ hữu hạn chiều và triệt tiêu khi $k$ đủ lớn. Với một ánh xạ $f \colon X \to X$, **số Lefschetz** của nó là
$$ L(f) = \sum_{k \ge 0} (-1)^k \operatorname{tr} \big( f_* \colon H_k(X; \mathbb{Q}) \to H_k(X; \mathbb{Q}) \big) . $$ {#eq:lef-number}
:::

::: lean def:lef-number
:::

Đặt $F_k = H_k(X) / T_k$ với nhóm con xoắn $T_k$; đây là một nhóm tự do hạng $b_k$. Ánh xạ $f_*$ gửi $T_k$ vào $T_k$, nên nó cảm sinh một ánh xạ của $F_k$, với một ma trận nguyên trong một cơ sở của $F_k$. Cơ sở đó cũng là một cơ sở của $H_k(X) \otimes \mathbb{Q}$, nơi $f_*$ có cùng ma trận. Vậy $L(f)$ là tổng đan dấu của các vết của $f_*$ trên các phần tự do của $H_k(X)$, và nó là một số nguyên.

::: proposition prop:lef-homotopy-invariance (Các quy tắc cho số Lefschetz) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $X$ và $Y$ như trong @def:lef-number.

1. Nếu $f \simeq g \colon X \to X$ thì $L(f) = L(g)$.
2. $L(\mathrm{id}_X) = \sum_k (-1)^k b_k(X)$, bằng $\chi(X)$ khi $X$ là một phức CW hữu hạn.
3. Nếu $X$ liên thông đường và $f$ đồng luân với một ánh xạ hằng thì $L(f) = 1$.
4. Với các ánh xạ $h \colon X \to Y$ và $g \colon Y \to X$, ta có $L(g h) = L(h g)$.
:::

::: proof
Phần 1 đúng vì $f_* = g_*$ (@thm:shom-homotopy-invariance), và cùng chứng minh đó vẫn đúng với hệ số $\mathbb{Q}$. Trong phần 2, mỗi vết là $\operatorname{tr} \mathrm{id} = b_k$, và @eq:cell-euler-betti cho $\chi(X)$. Trong phần 3, một ánh xạ hằng $c$ phân tích qua một điểm, nên $c_* = 0$ trên $H_k$ với $k > 0$. Trên $H_0(X; \mathbb{Q}) \cong \mathbb{Q}$, được sinh bởi lớp của một điểm, $c_*$ là ánh xạ đồng nhất. Vậy $L(c) = 1$, và phần 1 cho $L(f) = 1$. Phần 4 là quy tắc 1 của Mục 12.1, $\operatorname{tr}(g_* h_*) = \operatorname{tr}(h_* g_*)$, ở mỗi bậc.
:::

Với các ánh xạ của Mục 12.1, ta có $L(f_d) = 1 - d$, $L(\rho) = 2$, $L(a) = 0$ và $L(\tau) = 0$. Với một ánh xạ $f \colon S^n \to S^n$ có $n \ge 1$,
$$ L(f) = 1 + (-1)^n \deg f . $$ {#eq:lef-sphere}
Với chai Klein $K$, ta có $H_1(K; \mathbb{Q}) \cong \mathbb{Q}$ và $H_2(K; \mathbb{Q}) = 0$, theo @prop:shom-klein. Vậy $L(f) = 1 - t$, trong đó $f$ nhân $H_1(K; \mathbb{Q})$ với $t$, và $L(\mathrm{id}_K) = 0 = \chi(K)$.

## Công thức vết Hopf

Định nghĩa dùng đồng điều. Các nhóm xích thường dễ dùng hơn, vì một ánh xạ tác động lên chúng bằng các ma trận tường minh. Bổ đề sau là đại số tuyến tính.

::: lemma lem:lef-chain-trace (Vết trên một phức xích) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $C$ là một phức xích các không gian vectơ trên $\mathbb{Q}$, với $\dim C_k < \infty$ với mọi $k$ và $C_k = 0$ khi $k < 0$ và khi $k > N$. Cho $\varphi \colon C \to C$ là một ánh xạ xích, và $\varphi_*$ là ánh xạ cảm sinh trên $H_k(C)$. Khi đó
$$ \sum_{k=0}^{N} (-1)^k \operatorname{tr} \varphi_k = \sum_{k=0}^{N} (-1)^k \operatorname{tr} \varphi_* |_{H_k(C)} . $$ {#eq:lef-chain-trace}
:::

::: proof
Đặt $Z_k = \ker \partial_k$ và $B_k = \operatorname{im} \partial_{k+1}$, khi đó $B_k \subseteq Z_k \subseteq C_k$ và $H_k(C) = Z_k / B_k$. Vì $\partial \varphi = \varphi \partial$, ánh xạ $\varphi_k$ gửi $Z_k$ vào $Z_k$ và $B_k$ vào $B_k$. Theo quy tắc 2 của Mục 12.1, áp dụng cho $Z_k \subseteq C_k$ và cho $B_k \subseteq Z_k$,
$$ \operatorname{tr} \varphi_k = \operatorname{tr} \varphi_k |_{B_k} + \operatorname{tr} \varphi_* |_{H_k(C)} + \operatorname{tr} \bar{\varphi}_k , $$
trong đó $\bar{\varphi}_k$ là ánh xạ cảm sinh trên $C_k / Z_k$. Biên $\partial_k$ cảm sinh một đẳng cấu $C_k / Z_k \to B_{k-1}$, và $\partial_k \varphi_k = \varphi_{k-1} \partial_k$. Vậy $\bar{\varphi}_k$ và $\varphi_{k-1}|_{B_{k-1}}$ liên hợp với nhau, và chúng có cùng vết. Viết $\beta_k = \operatorname{tr} \varphi_k |_{B_k}$, với $\beta_{-1} = \beta_N = 0$. Khi đó $\operatorname{tr} \varphi_k = \operatorname{tr} \varphi_* |_{H_k(C)} + \beta_k + \beta_{k-1}$. Trong tổng đan dấu, mỗi $\beta_k$ xuất hiện với các dấu $(-1)^k$ và $(-1)^{k+1}$, nên nó triệt tiêu.
:::

Cho $X$ là một phức CW hữu hạn và $f \colon X \to X$ là một ánh xạ tế bào. Theo @def:cell-cellular-map, $f$ cảm sinh một ánh xạ xích $f_k$ của phức xích tế bào $C^{\mathrm{CW}}(X)$, và các ánh xạ của nó trên đồng điều là $f_*$ qua đẳng cấu của @thm:cell-cellular-singular. Chọn một định hướng cho mỗi ô, sao cho $C^{\mathrm{CW}}_k(X) = \mathbb{Z}^{c_k}$ và $f_k$ là một ma trận nguyên.

::: theorem thm:lef-hopf-trace (Công thức vết Hopf) {lean="none: phát biểu dùng phức xích tế bào, mà thư viện này chưa định nghĩa"}
Cho $X$ là một phức CW hữu hạn có số chiều $N$, và cho $f \colon X \to X$ là một ánh xạ tế bào. Khi đó
$$ L(f) = \sum_{k=0}^{N} (-1)^k \operatorname{tr} \big( f_k \colon C^{\mathrm{CW}}_k(X) \to C^{\mathrm{CW}}_k(X) \big) . $$ {#eq:lef-hopf-trace}
:::

::: proof
Đặt $C = C^{\mathrm{CW}}(X) \otimes \mathbb{Q}$, với ánh xạ xích $f_k \otimes 1$. Các ma trận của nó là các ma trận của $f_k$, nên vế trái của @eq:lef-chain-trace là vế phải của @eq:lef-hopf-trace. Phức $C^{\mathrm{CW}}(X)$ là tự do, nên @thm:coh-uct-homology cho $H_k(C) \cong H_k^{\mathrm{CW}}(X) \otimes \mathbb{Q}$, một cách tự nhiên, vì số hạng Tor triệt tiêu. Cùng với @thm:cell-cellular-singular, nhóm này là $H_k(X) \otimes \mathbb{Q} \cong H_k(X; \mathbb{Q})$, và các ánh xạ tương ứng với $f_*$. Vậy vế phải của @eq:lef-chain-trace là $L(f)$.
:::

Trong ma trận của $f_k$, phần tử đường chéo tại một ô $e$ là bậc mà $f$ ánh xạ $e$ lên chính nó. Vậy $L(f)$ chỉ thấy những ô mà $f$ ánh xạ phủ lên chính chúng. Sau đây là phép tính dưới dạng một thủ tục.

::: algorithm alg:lef-number (Số Lefschetz của một ánh xạ tế bào)
1. đầu vào: các ma trận biên $D_1, \ldots, D_N$ của một phức xích hữu hạn các nhóm tự do, và các ma trận nguyên $F_0, \ldots, F_N$ của một ánh xạ xích $F$
2. kiểm tra rằng $D_k F_k = F_{k-1} D_k$ với $1 \le k \le N$, và dừng nếu có một đẳng thức sai
3. trả về $\sum_{k=0}^{N} (-1)^k \operatorname{tr} F_k$
:::

Hàm `Number` của `examples/G5/lefschetz/lefschetz.go` làm theo @alg:lef-number. Hàm `HomologyTraces` tính cùng tổng đó từ các cơ sở của đồng điều hữu tỉ. Trên phức tế bào của $S^2$ với một ô $0$ chiều và một ô $2$ chiều, ánh xạ đồng nhất có các ma trận $(1)$ và $(1)$, và `Number` trả về $2$.

::: example ex:lef-rp2-cells (Các ánh xạ của mặt phẳng xạ ảnh)
Cho $\mathbb{R}P^2$ các ô $e_0$, $e_1$, $e_2$, với $d_1 = 0$ và $d_2 = 2$ (@prop:cell-rpn). Một ánh xạ tế bào $f$ có $f_0 = (1)$, $f_1 = (m)$ và $f_2 = (n)$ với các số nguyên $m$ và $n$. Hệ thức $d_2 f_2 = f_1 d_2$ trở thành $2 n = 2 m$, nên $m = n$. Khi đó @eq:lef-hopf-trace cho $L(f) = 1 - m + m = 1$, vì $H_k(\mathbb{R}P^2; \mathbb{Q})$ bằng $\mathbb{Q}$ khi $k = 0$ và bằng $0$ trong các trường hợp khác.
:::

::: check chk:lef-number
1. Hãy tính $L(f)$ cho $f \colon S^1 \vee S^1 \to S^1 \vee S^1$ gửi vòng $a$ thành $a b$ và vòng $b$ thành $b$, với điểm gốc cố định.
2. Hãy chứng tỏ rằng $L(f) = 1 - \deg f$ với mỗi ánh xạ $f$ của $S^1$, bằng @eq:lef-sphere.
3. Hãy chứng tỏ rằng $L(f)$ như nhau với mọi ánh xạ của một không gian co rút được $X$.
:::

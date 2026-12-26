---
title: Mặt song song
source: content/G3-curves-and-surfaces/06-gauss-curvature/06-gcv-parallel.md
source_hash: "92d57ac1"
translator: agent
reviewed_by: ""
---

Dời mỗi điểm của một mặt đi cùng một khoảng $t$ dọc theo pháp tuyến của nó. Các điểm tạo thành một mặt mới, song song với mặt ban đầu, giống bề mặt của một lớp sơn dày $t$. Diện tích của nó và thể tích của lớp sơn là các đa thức theo $t$, và các hệ số của chúng là diện tích, độ cong trung bình toàn phần và độ cong Gauss toàn phần. Điều này cho độ cong trung bình một ý nghĩa riêng.

## Các độ cong của một mặt song song

::: definition def:gcv-parallel-surface (Mặt song song)
Cho $S$ là một mặt định hướng với pháp tuyến đơn vị $\mathbf{N}$, và cho $t$ là một số. **Mặt song song** của $S$ ở khoảng cách $t$ là tập $S^t$ gồm các điểm $\mathbf{p} + t\,\mathbf{N}(\mathbf{p})$, $\mathbf{p} \in S$. Một bản đồ $\mathbf{x}$ của $S$ cho ánh xạ $\mathbf{x}^t = \mathbf{x} + t\,\mathbf{N}$.
:::

::: lean def:gcv-parallel-surface
:::

::: proposition prop:gcv-parallel (Các độ cong của một mặt song song) {lean="none: thư viện này chỉ có công thức diện tích tại một điểm, chưa có các độ cong của mặt song song"}
Trong một bản đồ với pháp tuyến bản đồ,
$$ \mathbf{x}^t_u \times \mathbf{x}^t_v = \big( 1 - 2Ht + Kt^2 \big)\, \mathbf{x}_u \times \mathbf{x}_v . $$ {#eq:gcv-parallel-area}
Ở nơi $1 - 2Ht + Kt^2 > 0$, ánh xạ $\mathbf{x}^t$ chính quy, pháp tuyến bản đồ của nó tại $\mathbf{x}^t(u, v)$ là $\mathbf{N}(u, v)$, và các độ cong chính của nó là $k_i/(1 - tk_i)$ theo cùng các phương chính. Vậy
$$ K^t = \frac{K}{1 - 2Ht + Kt^2} , \qquad H^t = \frac{H - Kt}{1 - 2Ht + Kt^2} . $$ {#eq:gcv-parallel}
:::

::: proof
Vì $\mathbf{N}_u = -W\mathbf{x}_u$, ta có $\mathbf{x}^t_u = (I - tW)\,\mathbf{x}_u$ và $\mathbf{x}^t_v = (I - tW)\,\mathbf{x}_v$, với $I$ là ánh xạ đồng nhất của $T_{\mathbf{p}}S$. Như trong chứng minh của @lem:gcv-normal-cross, tích có hướng của chúng là $\det(I - tW)\,\mathbf{x}_u \times \mathbf{x}_v$. Trong một cơ sở gồm các phương chính, $\det(I - tW) = (1 - tk_1)(1 - tk_2) = 1 - 2Ht + Kt^2$.

Ở nơi thừa số này dương, $\mathbf{x}^t_u$ và $\mathbf{x}^t_v$ nằm trong $T_{\mathbf{p}}S$ và tích có hướng của chúng là một bội dương của $\mathbf{N}$. Vậy pháp tuyến bản đồ của $\mathbf{x}^t$ là $\mathbf{N}$, và đạo hàm của nó là $\mathbf{N}_u = -W\mathbf{x}_u = -W(I - tW)^{-1}\mathbf{x}^t_u$, và tương tự với $v$. Vậy toán tử hình dạng của $\mathbf{x}^t$ là $W(I - tW)^{-1}$. Một phương chính $\mathbf{e}_i$ của $W$ là một vectơ riêng của nó với trị riêng $k_i/(1 - tk_i)$. Khi đó $K^t = k_1k_2/((1 - tk_1)(1 - tk_2))$, và
$$ H^t = \frac{1}{2}\Big( \frac{k_1}{1 - tk_1} + \frac{k_2}{1 - tk_2} \Big) = \frac{k_1 + k_2 - 2tk_1k_2}{2(1 - tk_1)(1 - tk_2)} = \frac{H - Kt}{1 - 2Ht + Kt^2} . $$
:::

Với mặt cầu bán kính $r$ và pháp tuyến hướng ra ngoài, $k_i = -1/r$, và mặt song song có $k_i/(1 - tk_i) = -1/(r + t)$. Đó là mặt cầu bán kính $r + t$.

Thừa số $1 - tk_i$ triệt tiêu tại $t = 1/k_i$, tại tâm $\mathbf{p} + \mathbf{N}/k_i$ của độ cong chính. Các tâm này tạo thành [tập tiêu]{.idx} của $S$, và các mặt song song kỳ dị ở nơi chúng gặp tập đó. Điều tương tự xảy ra trong mặt phẳng: một đường cong $\boldsymbol{\alpha}$ với pháp tuyến đơn vị $\mathbf{n}$ và độ cong có dấu $\kappa$ có $(\boldsymbol{\alpha} + t\mathbf{n})' = (1 - t\kappa)\,\boldsymbol{\alpha}'$, và các đường cong song song của nó có điểm lùi trên đường túc bế của nó, như @fig:gcv-parallel cho thấy.

::: figure fig:gcv-parallel {fig=g3-gcv-parallel width=0.62}
Một đường elip với các bán trục $2$ và $1.4$ (nét đậm), các đường cong song song của nó ở các khoảng cách $-0.5$, $0.5$ và $1.7$ dọc theo pháp tuyến hướng vào trong (nét mảnh), và đường túc bế của nó, đường cong gồm các tâm cong của nó (nét đứt). Đường cong ở khoảng cách $1.7$ có bốn điểm lùi trên đường túc bế, nơi $1 - t\kappa = 0$.
:::

## Công thức Steiner

Với một mặt compact, các mặt song song ở khoảng cách nhỏ là chính quy và không tự cắt.

::: lemma lem:gcv-tube (Các mặt song song gần)
Cho $S$ là một mặt compact định hướng. Có một $\varepsilon > 0$ sao cho $1 - 2Hs + Ks^2 > 0$ trên $S$ với $\lvert s \rvert < \varepsilon$, và ánh xạ $(\mathbf{p}, s) \mapsto \mathbf{p} + s\,\mathbf{N}(\mathbf{p})$ là một đối một trên $S \times (-\varepsilon, \varepsilon)$.
:::

::: proof
Các độ cong chính liên tục theo @prop:gcv-principal-from-kh, nên chúng bị chặn trên $S$ bởi một số $k$. Với $\lvert s \rvert < 1/(2k)$ cả hai thừa số $1 - sk_i$ đều dương.

Giả sử không có $\varepsilon$ nào làm cho ánh xạ là một đối một. Khi đó với mỗi $n$ có các cặp $(\mathbf{p}_n, s_n) \ne (\mathbf{q}_n, \sigma_n)$ với $\lvert s_n \rvert, \lvert \sigma_n \rvert < 1/n$ và có cùng ảnh. Theo @thm:bolzano-weierstrass-rn ta có thể giả sử $\mathbf{p}_n \to \mathbf{p}$ và $\mathbf{q}_n \to \mathbf{q}$. Vì $\lVert \mathbf{p}_n - \mathbf{q}_n \rVert \le \lvert s_n \rvert + \lvert \sigma_n \rvert$, nên $\mathbf{p} = \mathbf{q}$. Cho $\mathbf{x}$ là một bản đồ quanh $\mathbf{p} = \mathbf{x}(u_0, v_0)$. Ánh xạ $\mathbf{G}(u, v, s) = \mathbf{x}(u, v) + s\,\mathbf{N}(u, v)$ có các cột $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ trong ma trận Jacobi của nó tại $(u_0, v_0, 0)$, và chúng độc lập tuyến tính. Theo @thm:inverse-function, $\mathbf{G}$ là một đối một gần $(u_0, v_0, 0)$. Với $n$ đủ lớn cả hai cặp đều nằm trong lân cận này, mâu thuẫn.
:::

::: theorem thm:gcv-steiner (Công thức Steiner)
Cho $S$ là một mặt compact định hướng, và cho $\varepsilon$ như trong @lem:gcv-tube. Với $\lvert t \rvert < \varepsilon$ diện tích của $S^t$ là
$$ A(S^t) = A(S) - 2t\iint_S H\,dA + t^2 \iint_S K\,dA , $$ {#eq:gcv-steiner-area}
và với $0 < t < \varepsilon$ thể tích của lớp $\{ \mathbf{p} + s\,\mathbf{N}(\mathbf{p}) : \mathbf{p} \in S, \ 0 \le s \le t \}$ là
$$ V(t) = t\,A(S) - t^2\iint_S H\,dA + \frac{t^3}{3} \iint_S K\,dA . $$ {#eq:gcv-steiner-volume}
:::

::: proof
Cắt $S$ thành các mảnh $\mathbf{x}(Q)$ nằm trong các bản đồ. Trên mỗi mảnh, @eq:gcv-parallel-area với một thừa số dương cho
$$ A(\mathbf{x}^t(Q)) = \iint_Q \big( 1 - 2Ht + Kt^2 \big)\, \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert \, du\,dv . $$
Cộng lại theo các mảnh. Với thể tích, ánh xạ $\mathbf{G}$ của bổ đề là một đối một trên $Q \times [0, t]$. Định thức của ma trận Jacobi của nó là tích hỗn tạp $\langle \mathbf{x}^s_u \times \mathbf{x}^s_v, \mathbf{N} \rangle = (1 - 2Hs + Ks^2)\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert > 0$. Theo @thm:change-of-variables thể tích của $\mathbf{G}(Q \times [0, t])$ là tích phân của biểu thức này trên $Q \times [0, t]$. Lấy tích phân theo $s$ trước rồi cộng lại theo các mảnh.
:::

Các đa thức này là **công thức Steiner**. Với mặt cầu bán kính $r$ và pháp tuyến hướng ra ngoài, $\iint H\,dA = -4\pi r$ và $\iint K\,dA = 4\pi$, và @eq:gcv-steiner-area cho $4\pi r^2 + 8\pi rt + 4\pi t^2 = 4\pi(r + t)^2$. Với mặt xuyến của @eq:gmap-torus, $H\,dA = -\frac12(A + 2R\cos v)\,du\,dv$ theo @eq:gcv-torus, nên $\iint H\,dA = -2\pi^2 A$. Cùng với $\iint K\,dA = 0$ điều này cho $A(S^t) = 4\pi^2 A(R + t)$, là diện tích của mặt xuyến với bán kính ống $R + t$.

Đạo hàm của @eq:gcv-steiner-area tại $t = 0$ là $-2\iint H\,dA$. Vậy độ cong trung bình toàn phần là tốc độ thay đổi của diện tích khi mặt di chuyển dọc theo các pháp tuyến của nó. Chương 11 dời mỗi điểm đi một khoảng riêng của nó và tìm các mặt mà diện tích không thể giảm ở cấp một: đó là các mặt có $H = 0$.

::: check chk:gcv-parallel
1. Tìm $K^t$ và $H^t$ cho các mặt song song của mặt trụ bán kính $r$ với pháp tuyến hướng ra ngoài, và mô tả các mặt đó.
2. Với những $t$ nào thì @eq:gcv-steiner-volume cho thể tích của lớp vỏ giữa các mặt cầu bán kính $r$ và $r + t$? Hãy kiểm tra điều đó.
:::

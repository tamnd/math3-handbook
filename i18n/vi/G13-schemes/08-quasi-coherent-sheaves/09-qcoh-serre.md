---
title: "Đủ lát cắt sau một phép xoắn"
source: content/G13-schemes/08-quasi-coherent-sheaves/09-qcoh-serre.md
source_hash: "fcbfff01"
translator: agent
reviewed_by: ""
---

## Các bó sinh bởi các lát cắt toàn cục

::: definition def:qcoh-globally-generated (Bó sinh bởi các lát cắt toàn cục) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Một $\mathcal{O}_X$-môđun $\mathcal{F}$ là một **bó sinh bởi các lát cắt toàn cục** nếu có các lát cắt $s_i \in \Gamma(X, \mathcal{F})$, $i \in I$, mà các mầm sinh ra thớ $\mathcal{F}_x$ của bó với mỗi $x \in X$. Một cách tương đương, có một cấu xạ toàn ánh $\mathcal{O}_X^{(I)} \to \mathcal{F}$.
:::

Trên một lược đồ afin, mỗi bó tựa mạch lạc đều sinh bởi các lát cắt toàn cục, vì $\Gamma(X, \mathcal{F})$ sinh ra nó. Trên $\mathbb{P}^n_A$, bó $\mathcal{O}(d)$ với $d \ge 0$ sinh bởi các lát cắt toàn cục $x_0^d, \dots, x_n^d$, vì $x_i^d$ là một cơ sở trên $U_i$. Với $n \ge 1$, $d < 0$ và $A \ne 0$ thì không, vì $0$ là lát cắt duy nhất.

Một kéo lùi của một bó sinh bởi các lát cắt toàn cục cũng sinh bởi các lát cắt toàn cục, với các lát cắt $f^\ast s_i$. Một thương của bó như vậy cũng thế.

## Định lý Serre

Cho $A$ là một vành Noether và $i : X \to \mathbb{P}^n_A$ là một lược đồ con đóng. Ta đặt $\mathcal{O}_X(1) = i^\ast\mathcal{O}(1)$. Với một $\mathcal{O}_X$-môđun $\mathcal{F}$ và $m \in \mathbb{Z}$, đặt $\mathcal{F}(m) = \mathcal{F} \otimes i^\ast\mathcal{O}(m)$. Tọa độ $x_j$ cho một lát cắt của $\mathcal{O}_X(1)$, và ta cũng gọi lát cắt này là $x_j$.

::: theorem thm:qcoh-serre (Đủ lát cắt sau một phép xoắn) {lean="none: phát biểu dùng các bó xoắn trên Proj, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành Noether, $X$ là một lược đồ con đóng của $\mathbb{P}^n_A$ với $n \ge 0$, và $\mathcal{F}$ là một bó mạch lạc trên $X$.

1. Có một $m_0$ sao cho với mỗi $m \ge m_0$, bó $\mathcal{F}(m)$ được sinh bởi hữu hạn lát cắt toàn cục.
2. Với mỗi $m \ge m_0$, có một cấu xạ toàn ánh $\mathcal{O}_X(-m)^r \to \mathcal{F}$ với $r$ hữu hạn.
3. Có một môđun phân bậc hữu hạn sinh $M$ trên $S = A[x_0, \dots, x_n]$ với $i_\ast\mathcal{F} \cong \widetilde{M}$.
:::

::: proof
1. Lược đồ $\mathbb{P}^n_A$ được phủ bởi phổ của $n + 1$ vành Noether $A_j$. Vậy nó là Noether, và $X$ cũng vậy. Tập $X_{x_j}$ mà trên đó $x_j$ sinh ra $\mathcal{O}_X(1)$ là $V_j = X \cap U_j$. Nó là một lược đồ con đóng của $U_j$, nên nó là afin. Theo @prop:qcoh-finite-type, môđun $\Gamma(V_j, \mathcal{F})$ có hữu hạn phần tử sinh $t_{j1}, \dots, t_{jq}$, với một $q$ chung cho mọi $j$.

   Theo @lem:qcoh-extend với $\mathcal{L} = \mathcal{O}_X(1)$ và $f = x_j$, có một số $m$ sao cho $t_{jl} \otimes x_j^m$ là thu hẹp của một lát cắt $s_{jl} \in \Gamma(X, \mathcal{F}(m))$. Nếu điều này đúng với $m$ thì nó đúng với mỗi số lớn hơn: nhân $s_{jl}$ với các lũy thừa của $x_j$. Vậy có một $m_0$ sao cho mỗi $m \ge m_0$ dùng được cho tất cả các cặp $(j, l)$, vốn có số lượng hữu hạn. Trên $V_j$, lát cắt $x_j^m$ là một cơ sở của $\mathcal{O}_X(m)$. Vậy các $t_{jl} \otimes x_j^m$ với $l = 1, \dots, q$ sinh ra $\mathcal{F}(m)$ trên $V_j$. Các tập $V_j$ phủ $X$, nên $(n + 1)q$ lát cắt $s_{jl}$ sinh ra $\mathcal{F}(m)$.
2. Lấy tích tensor của một cấu xạ toàn ánh $\mathcal{O}_X^r \to \mathcal{F}(m)$ với $\mathcal{O}_X(-m)$.
3. Đặt $\mathcal{G} = i_\ast\mathcal{F}$. Trên $U_j$ nó là bó của $\Gamma(V_j, \mathcal{F})$ xem như một môđun trên $A_j$, và $A_j \to \mathcal{O}_X(V_j)$ là toàn ánh. Vậy $\mathcal{G}$ là mạch lạc. Theo @thm:qcoh-gamma-star, nó là bó của $N = \Gamma_\ast(\mathcal{G})$, nên $\Gamma(U_j, \mathcal{G}) = N_{(x_j)}$. Chỉ cần hữu hạn phần tử $s/x_j^d$, lấy với mọi $j$ cùng lúc, để sinh ra các môđun này. Gọi $M \subseteq N$ là môđun con phân bậc do hữu hạn tử số $s$ ấy sinh ra. Khi đó $\widetilde{M} \subseteq \widetilde{N} = \mathcal{G}$, và cả hai có cùng các lát cắt trên mỗi $U_j$.
:::

Trong @fig:qcoh-serre bạn thấy một lũy thừa của $x_0$ khử một cực, như trong phần 1.

::: figure fig:qcoh-serre {fig=g13-qcoh-serre width=0.95}
Lát cắt $t = (x_1/x_0)^3$ trên $U_0 \subset \mathbb{P}^1$ và các tích của nó với các lũy thừa của $x_0$, trên đường tròn $x_0 = \cos\theta$, $x_1 = \sin\theta$. Điểm với $x_0 = 0$ ứng với $\theta = \pi/2$. Các tích với $x_0^0$, $x_0$ và $x_0^2$ có một cực ở đó. Tích với $x_0^3$ không có cực nào, và nó là lát cắt $x_1^3$ của $\mathcal{O}(3)$.
:::

Nếu không có kiểu hữu hạn thì phần 1 sai: trên $\mathbb{P}^1_k$ không có một phép xoắn nào của $\bigoplus_{d \ge 1} \mathcal{O}(-d)$ là sinh bởi các lát cắt toàn cục.

::: corollary cor:qcoh-graded-presentation (Các bó mạch lạc cho bởi các ma trận) {lean="none: phát biểu dùng các bó nhất quán, mà thư viện này chưa phát biểu"}
Cho $A$ là Noether và $\mathcal{G}$ là một bó mạch lạc trên $\mathbb{P}^n_A$. Có một dãy khớp
$$ \bigoplus_{j = 1}^{q} \mathcal{O}(-b_j) \xrightarrow{\ \Phi\ } \bigoplus_{i = 1}^{p} \mathcal{O}(-a_i) \longrightarrow \mathcal{G} \longrightarrow 0 , $$ {#eq:qcoh-graded-presentation}
trong đó $\Phi$ là một ma trận mà phần tử tại vị trí $(i, j)$ thuộc $S_{b_j - a_i}$.
:::

::: proof
Theo phần 3, $\mathcal{G}$ là bó của một môđun phân bậc hữu hạn sinh $M$. Các phần tử sinh thuần nhất của $M$ có bậc $a_i$ cho một toàn ánh $\bigoplus_i S(-a_i) \to M$ bảo toàn bậc. Vành $S$ là Noether, nên hạt nhân của ánh xạ này có hữu hạn phần tử sinh thuần nhất, có bậc $b_j$. Mỗi phần tử trong số đó là một vectơ các dạng có bậc $b_j - a_i$. Hàm tử $M \mapsto \widetilde{M}$ là khớp.
:::

Vậy một bó mạch lạc trên không gian xạ ảnh là một ma trận hữu hạn các dạng.

::: example ex:qcoh-ideal-point (Iđêan của một điểm, một lần nữa)
Cho $Z$ là điểm $(1 : 0 : 0)$ của $\mathbb{P}^2_k$. Các hàm $x_1/x_0$ và $x_2/x_0$ sinh ra iđêan của nó trên $U_0$, và đây là iđêan $(x, y)$ của câu hỏi mở đầu. Bó $\mathcal{I}_Z$ không có lát cắt nào ngoài $0$, vì $\mathcal{O}$ chỉ có các lát cắt hằng, và một hằng số triệt tiêu tại điểm này là $0$. Phép xoắn thứ nhất $\mathcal{I}_Z(1)$ được sinh bởi $x_1$ và $x_2$. Vậy $m_0 = 1$ là đủ. Cách trình bày là
$$ \mathcal{O}(-2) \xrightarrow{\ \binom{x_2}{-x_1}\ } \mathcal{O}(-1)^2 \longrightarrow \mathcal{I}_Z \longrightarrow 0 . $$ {#eq:qcoh-koszul}
Trên $U_0$ nó là @eq:qcoh-opening-presentation.
:::

Số $m_0$ phụ thuộc vào $\mathcal{F}$. Với $n \ge 1$, $A \ne 0$ và $\mathcal{F} = \mathcal{O}(-e)$ trên $\mathbb{P}^n_A$, số $m_0$ nhỏ nhất là $e$.

::: check chk:qcoh-serre
1. Với những $m$ nào thì bó iđêan của đường conic $V(x_0x_2 - x_1^2)$ trong $\mathbb{P}^2_k$ là sinh bởi các lát cắt toàn cục sau phép xoắn bậc $m$?
2. Cho $\mathcal{F}$ là bó chọc trời $\kappa(x)$ của một điểm đóng của $\mathbb{P}^n_k$. Những phép xoắn nào của nó là sinh bởi các lát cắt toàn cục?
3. Chứng tỏ rằng một tích tensor của hai bó sinh bởi các lát cắt toàn cục cũng sinh bởi các lát cắt toàn cục.
4. Chứng tỏ rằng $\bigoplus_{d \ge 1}\mathcal{O}(-d)$ trên $\mathbb{P}^1_k$ không có phép xoắn nào sinh bởi các lát cắt toàn cục. Nó có phải là một hợp của các bó mạch lạc có phép xoắn như vậy không?
:::

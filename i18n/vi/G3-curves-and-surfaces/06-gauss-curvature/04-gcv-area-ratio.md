---
title: Định nghĩa của Gauss
source: content/G3-curves-and-surfaces/06-gauss-curvature/04-gcv-area-ratio.md
source_hash: "12e36e32"
translator: agent
reviewed_by: ""
---

Gauss không bắt đầu từ toán tử hình dạng. Ông dời các pháp tuyến của một miền $R$ trên một mặt về tâm của mặt cầu đơn vị, sao cho các đầu mút của chúng lấp đầy một miền $\mathbf{N}(R)$ trên mặt cầu. Ông gọi diện tích của nó là độ cong toàn phần của $R$, và tỉ số của hai diện tích tại một điểm là số đo độ cong. Mục này chứng minh rằng số đo của ông là $\lvert K \rvert$, và dấu của nó đến từ hướng.

## Diện tích của ảnh Gauss

::: lemma lem:gcv-normal-cross (Tích có hướng của các đạo hàm của pháp tuyến)
Trong một bản đồ với pháp tuyến bản đồ, $\mathbf{N}_u \times \mathbf{N}_v = K\,\mathbf{x}_u \times \mathbf{x}_v$.
:::

::: proof
Cho $L$ là một ánh xạ tuyến tính của mặt phẳng $T_{\mathbf{p}}S$, với ma trận $(l_{ij})$ trong một cơ sở trực chuẩn $\mathbf{e}_1$, $\mathbf{e}_2$. Khi đó $L\mathbf{e}_1 \times L\mathbf{e}_2 = (l_{11}l_{22} - l_{21}l_{12})\,\mathbf{e}_1 \times \mathbf{e}_2 = \det L\;\mathbf{e}_1 \times \mathbf{e}_2$. Cả hai vế của $L\mathbf{a} \times L\mathbf{b} = \det L\;\mathbf{a} \times \mathbf{b}$ đều song tuyến tính và thay phiên theo $\mathbf{a}$, $\mathbf{b}$, nên đẳng thức đúng với mọi $\mathbf{a}, \mathbf{b} \in T_{\mathbf{p}}S$. Áp dụng nó với $L = -W$, $\mathbf{a} = \mathbf{x}_u$ và $\mathbf{b} = \mathbf{x}_v$. Khi đó $L\mathbf{x}_u = \mathbf{N}_u$, $L\mathbf{x}_v = \mathbf{N}_v$, và $\det(-W) = \det W = K$ với một ma trận $2 \times 2$.
:::

::: lean lem:gcv-normal-cross
:::

Mặt cầu đơn vị $S^2$ có pháp tuyến hướng ra ngoài $\mathbf{y}$ tại điểm $\mathbf{y}$, nên pháp tuyến của nó tại $\mathbf{N}(\mathbf{p})$ là $\mathbf{N}(\mathbf{p})$. Theo bổ đề, $\langle \mathbf{N}_u \times \mathbf{N}_v, \mathbf{N} \rangle = K\,\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$. Vậy ở nơi $K > 0$ ánh xạ Gauss giữ nguyên hướng, và ở nơi $K < 0$ nó đảo ngược hướng.

::: theorem thm:gcv-area-ratio (Độ cong Gauss như một tỉ số diện tích)
Cho $\mathbf{x} \colon U \to S$ là một bản đồ, cho $\mathbf{p} = \mathbf{x}(u_0, v_0)$ với $K(\mathbf{p}) \ne 0$, và cho $Q_1, Q_2, \ldots$ là các miền trong $U$ chứa $(u_0, v_0)$ và có đường kính dần tới $0$. Đặt $R_n = \mathbf{x}(Q_n)$. Khi đó với $n$ đủ lớn, ánh xạ Gauss là một đối một trên $R_n$, và
$$ \lim_{n \to \infty} \frac{A(\mathbf{N}(R_n))}{A(R_n)} = \lvert K(\mathbf{p}) \rvert . $$
:::

::: proof
Vi phân $d\mathbf{N}_{\mathbf{p}} = -W_{\mathbf{p}}$ có định thức $K(\mathbf{p}) \ne 0$, nên nó là một đẳng cấu. Theo @thm:rsf-inverse-function, $\mathbf{N}$ là một vi phôi từ một lân cận $V$ của $\mathbf{p}$ lên một tập mở của $S^2$. Chọn một đĩa mở $D$ quanh $(u_0, v_0)$ với $\mathbf{x}(D) \subseteq V$. Trên $D$ ánh xạ $\mathbf{y} = \mathbf{N} \circ \mathbf{x}$ là một đối một, và $\mathbf{y}_u \times \mathbf{y}_v = \mathbf{N}_u \times \mathbf{N}_v \ne \mathbf{0}$ theo bổ đề. Theo @prop:rsf-injective-regular nó là một bản đồ của $S^2$.

Với $n$ đủ lớn, $Q_n \subseteq D$. Theo @eq:ffm-area cho bản đồ $\mathbf{y}$ và bổ đề,
$$ A(\mathbf{N}(R_n)) = \iint_{Q_n} \lVert \mathbf{N}_u \times \mathbf{N}_v \rVert \, du\,dv = \iint_{Q_n} \lvert K \rvert \, \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert \, du\,dv . $$
Cho $m_n$ và $M_n$ là giá trị nhỏ nhất và lớn nhất của $\lvert K \circ \mathbf{x} \rvert$ trên $Q_n$. Khi đó $m_n A(R_n) \le A(\mathbf{N}(R_n)) \le M_n A(R_n)$. Hàm $\lvert K \circ \mathbf{x} \rvert$ liên tục và đường kính của các $Q_n$ dần tới $0$, nên $m_n$ và $M_n$ dần tới $\lvert K(\mathbf{p}) \rvert$.
:::

Cùng phép tính đó cho thấy trên một miền mà $\mathbf{N}$ là một đối một, độ cong toàn phần $\iint_R K\,dA$ là diện tích của $\mathbf{N}(R)$ kèm theo một dấu: cộng ở nơi $K > 0$ và trừ ở nơi $K < 0$. Đây là định nghĩa của Gauss [@gauss1827, Article 6]. @fig:gcv-area-ratio cho thấy hai miền nhỏ trên mặt xuyến và ảnh của chúng.

::: figure fig:gcv-area-ratio {fig=g3-gcv-area-ratio width=1.0}
Bên trái: hai miền nhỏ trên mặt xuyến với $A = 2$ và $R = 0.8$, một miền ở nửa ngoài và một miền ở nửa trong. Bên phải: ảnh của chúng qua ánh xạ Gauss trên mặt cầu đơn vị. Mỗi tỉ số diện tích sai khác không quá $3$ phần trăm so với $\lvert K \rvert$ tại tâm của miền. Ảnh của miền ngoài giữ nguyên hướng, còn ảnh của miền trong đảo ngược hướng.
:::

## Độ cong toàn phần như một diện tích

Ánh xạ Gauss của mặt cầu bán kính $r$ với pháp tuyến hướng ra ngoài là $\mathbf{p} \mapsto \mathbf{p}/r$, một ánh xạ một đối một lên $S^2$. Vậy độ cong toàn phần của mỗi mặt cầu là diện tích của $S^2$, tức là $4\pi$. Điều này khớp với $K = 1/r^2$ nhân với diện tích $4\pi r^2$.

Trên mặt xuyến, ánh xạ Gauss $\mathbf{N}(u, v) = (\cos v\cos u, \cos v\sin u, \sin v)$ ánh xạ nửa ngoài một đối một lên $S^2$ bỏ đi hai cực. Ảnh có diện tích $4\pi$, và hướng được giữ nguyên. Nửa trong được ánh xạ lên cùng tập đó, với hướng bị đảo ngược. Điều này giải thích @prop:gcv-torus-total: mặt xuyến phủ mặt cầu hai lần, với hai dấu ngược nhau.

Một mặt trụ hay một mặt nón được ánh xạ lên một đường cong trên $S^2$, có diện tích $0$, và $K = 0$ tại mọi điểm của nó. Tổng quát, ở nơi $K = 0$ bổ đề cho $\mathbf{N}_u \times \mathbf{N}_v = \mathbf{0}$. Ở đó ánh xạ Gauss không là một vi phôi địa phương, và gần một đường tròn parabolic, như trong @fig:gmap-opening, nó gấp mặt lại.

::: check chk:gcv-area-ratio
1. Một miền trên mặt cầu bán kính $2$ có diện tích $0.1$. Tìm diện tích ảnh Gauss của nó.
2. Nửa ngoài của mặt xuyến chứa miền $0 \le v \le \pi/2$. Tìm độ cong toàn phần của miền đó, và mô tả ảnh Gauss của nó.
:::

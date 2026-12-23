---
title: "Đồ thị các nhóm"
source: content/G17-geometric-group-theory/06-bass-serre-theory/04-bsth-graphs.md
source_hash: "4f29471c"
translator: agent
reviewed_by: ""
---

Với một tích hỗn hợp, đồ thị thương của cây là một cạnh, và với một mở rộng HNN, nó là một khuyên. Bây giờ ta lấy một đồ thị bất kỳ, đặt một nhóm tại mỗi đỉnh và tại mỗi cạnh, rồi dán chúng lại.

::: definition def:bsth-graph-of-groups (Đồ thị các nhóm)
Một **đồ thị các nhóm** $(\mathcal{G}, Y)$ là một đồ thị $Y$ cùng với một nhóm $G_v$ cho mỗi đỉnh $v$ và một nhóm $G_e$ cho mỗi cạnh $e$. Mỗi cạnh còn có hai đồng cấu đơn ánh $\alpha_e \colon G_e \to G_{e_-}$ và $\omega_e \colon G_e \to G_{e_+}$.
:::

::: definition def:bsth-fundamental-group (Nhóm cơ bản của một đồ thị các nhóm)
**Nhóm cơ bản của một đồ thị các nhóm** được định nghĩa nhờ một cây tối đại $Y_0$ của $Y$. Nhóm $\pi_1(\mathcal{G}, Y_0)$ được sinh bởi mọi nhóm $G_v$ và một chữ cái $t_e$ cho mỗi cạnh $e$ của $Y$, với các quan hệ
$$ t_e \, \omega_e(c) \, t_e^{-1} = \alpha_e(c) \quad \text{với } c \in G_e , \qquad t_e = 1 \quad \text{với mỗi cạnh } e \text{ của } Y_0 . $$ {#eq:bsth-relations}
:::

Nếu $Y$ là một cạnh có hai đầu mút khác nhau, thì $t_e = 1$, và nhóm này là tích hỗn hợp $G_{e_-} *_{G_e} G_{e_+}$. Nếu $Y$ là một khuyên, thì nhóm này là mở rộng HNN của $G_v$ với $C = \omega_e(G_e)$ và $D = \alpha_e(G_e)$. Nếu mọi nhóm đều tầm thường, thì ta được nhóm cơ bản của đồ thị $Y$, tức là nhóm tự do trên các cạnh nằm ngoài $Y_0$ (@thm:svk-graph-free).

::: example ex:bsth-graph (Ba đỉnh và bốn cạnh)
@fig:bsth-graph cho thấy một đồ thị các nhóm với các nhóm đỉnh $\langle x \rangle \cong \mathbb{Z}/4$, $\langle y \rangle \cong \mathbb{Z}/6$ và $\langle z \rangle \cong \mathbb{Z}/3$. Cây tối đại có các cạnh $e_1$ và $e_2$, và chúng cho các quan hệ $x^2 = y^3$ và $y^2 = z$. Cạnh $e_3$ có nhóm tầm thường và không cho quan hệ nào. Khuyên $e_4$ có nhóm $\mathbb{Z}/2$ và quan hệ $t_4x^2t_4^{-1} = x^2$. Nhóm cơ bản là $\langle x, y, t_3, t_4 \mid x^4, y^6, x^2 = y^3, [t_4, x^2] \rangle$.
:::

::: figure fig:bsth-graph {fig=g17-bsth-graph width=0.75}
Một đồ thị các nhóm. Các cạnh đậm tạo thành cây tối đại, và các cạnh mảnh $e_3$ và $e_4$ cho các chữ cái ổn định $t_3$ và $t_4$.
:::

## Các từ dọc theo đường đi

Để nghiên cứu nhóm này cùng lúc cho mọi đồ thị, kể cả các đồ thị vô hạn, ta dùng bổ đề Britton. Gọi $P$ là tích tự do của mọi $G_v$. *Nhóm đường đi* $F(\mathcal{G})$ được sinh bởi $P$ và mọi chữ cái $t_e$, chỉ với loại quan hệ thứ nhất trong @eq:bsth-relations. Nó là một mở rộng HNN của $P$ với một chữ cái ổn định cho mỗi cạnh, ứng với các đẳng cấu $\omega_e(c) \mapsto \alpha_e(c)$. Vậy @thm:bsth-britton đúng trong nhóm này. Một từ
$$ g_0 \, t_{e_1}^{\varepsilon_1} \, g_1 \cdots t_{e_n}^{\varepsilon_n} \, g_n $$ {#eq:bsth-path-word}
là một *từ theo đường đi* từ $v_0$ đến $v_n$ nếu các cạnh $e_1, \dots, e_n$ với các dấu này là một đường đi trong $Y$ qua các đỉnh $v_0, \dots, v_n$, và $g_k \in G_{v_k}$ với mỗi $k$.

::: lemma lem:bsth-path-group (Các từ theo đường đi) {lean="none: Mathlib has no graphs of groups"}
Cố định một đỉnh $v_0$. Khi đó $\pi_1(\mathcal{G}, Y_0)$ đẳng cấu với nhóm con của $F(\mathcal{G})$ gồm các phần tử được cho bởi các từ theo đường đi từ $v_0$ đến $v_0$. Các nhóm $G_v$ là các nhóm con của $\pi_1(\mathcal{G}, Y_0)$. Nếu một từ theo đường đi từ $v_0$ đến $v_0$ bằng $1$ trong $\pi_1(\mathcal{G}, Y_0)$, thì nó bằng $1$ trong $F(\mathcal{G})$.
:::

::: proof
Với mỗi đỉnh $v$, gọi $p_v$ là tích của các chữ cái $t_e^{\pm 1}$ dọc theo đường đi rút gọn trong $Y_0$ từ $v_0$ đến $v$. Ta định nghĩa $\sigma(g) = p_v g p_v^{-1}$ với $g \in G_v$, và $\sigma(t_e) = p_{e_-} t_e \, p_{e_+}^{-1}$. Với một cạnh $e$ của $Y_0$, điều này cho $\sigma(t_e) = 1$, và các quan hệ loại thứ nhất cũng đúng. Vậy $\sigma$ là một đồng cấu $\pi_1(\mathcal{G}, Y_0) \to F(\mathcal{G})$. Gọi $\rho$ là đồng cấu theo chiều ngược lại, đưa mỗi phần tử sinh đến chính nó. Khi đó $\rho(p_v) = 1$, nên $\rho\sigma$ là ánh xạ đồng nhất, và $\sigma$ là đơn ánh. Trên $G_v$, nó là một phép liên hợp, và $G_v \to P \to F(\mathcal{G})$ là đơn ánh. Vậy $G_v$ là một nhóm con của $\pi_1(\mathcal{G}, Y_0)$.

Mỗi $\sigma(g)$ và mỗi $\sigma(t_e)$ là một từ theo đường đi từ $v_0$ đến $v_0$. Bây giờ đọc một từ theo đường đi $w$ từ $v_0$ đến $v_0$ trong $\pi_1(\mathcal{G}, Y_0)$, và áp dụng $\sigma$. Các nhân tử $p_{v_k}^{-1}p_{v_k}$ giữa hai chữ cái triệt tiêu nhau, và $p_{v_0} = 1$. Kết quả là $w$ trong $F(\mathcal{G})$. Điều này chứng minh hai khẳng định còn lại.
:::

Nhóm con gồm các từ theo đường đi không phụ thuộc vào $Y_0$. Vậy sai khác một đẳng cấu, nhóm cơ bản không phụ thuộc vào cây tối đại, và ta viết $\pi_1(\mathcal{G})$.

## Cây Bass-Serre

::: definition def:bsth-tree (Cây Bass-Serre)
Cho $G = \pi_1(\mathcal{G}, Y_0)$. **Cây Bass-Serre** $T(\mathcal{G})$ là đồ thị sau. Với mỗi đỉnh $v$ của $Y$, các lớp kề $gG_v$ trong $G$ là các đỉnh. Với mỗi cạnh $e$ của $Y$, các lớp kề $g\alpha_e(G_e)$ là các cạnh. Cạnh $g\alpha_e(G_e)$ bắt đầu tại $gG_{e_-}$ và kết thúc tại $gt_eG_{e_+}$.
:::

Điểm cuối được xác định tốt, vì $\alpha_e(c)t_e = t_e\omega_e(c)$. Nhóm $G$ tác động từ bên trái, không đảo cạnh, và đồ thị thương là $Y$. Các nhóm con ổn định là các liên hợp của các nhóm $G_v$ và $\alpha_e(G_e)$. Với một cạnh, ta được các cây của các Mục 6.2 và 6.3.

::: theorem thm:bsth-graph-tree (Cây Bass-Serre là một cây) {lean="none: Mathlib has no graphs of groups"}
Đồ thị $T(\mathcal{G})$ là một cây.
:::

::: proof
*Tính liên thông.* Các đỉnh $G_v$ và các cạnh $\alpha_e(G_e)$ với $e$ trong $Y_0$ tạo thành một bản sao $\tilde{Y}_0$ của $Y_0$, vì $t_e = 1$ với các cạnh này. Với $g \in G_v$, các cây con $\tilde{Y}_0$ và $g\tilde{Y}_0$ có đỉnh chung $G_v$. Có một cạnh nối $\tilde{Y}_0$ với $t_e\tilde{Y}_0$. Vậy với mỗi phần tử sinh $s$ và mỗi $h \in G$, các cây con $h\tilde{Y}_0$ và $hs\tilde{Y}_0$ nằm trong cùng một thành phần liên thông, và chỉ có một thành phần liên thông.

*Không có chu trình.* Lấy một đường đi khép kín rút gọn có độ dài $n \geq 1$. Sau một phép tịnh tiến, nó bắt đầu tại đỉnh $G_{v_0}$. Một cạnh bắt đầu tại $hG_v$ có dạng $hg\alpha_e(G_e)$ với $g \in G_v$, và nó dẫn đến $hgt_eG_{e_+}$. Một cạnh kết thúc tại $hG_v$ dẫn ngược về $hgt_e^{-1}G_{e_-}$ với một $g \in G_v$ nào đó. Vậy các đỉnh của đường đi là $h_kG_{v_k}$ với $h_0 = 1$ và $h_{k+1} = h_kg_kt_{e_{k+1}}^{\varepsilon_{k+1}}$, trong đó $g_k \in G_{v_k}$. Đường đi khép kín, nên $v_n = v_0$ và $h_n \in G_{v_0}$. Với $g_n = h_n^{-1}$, ta được một từ theo đường đi như trong @eq:bsth-path-word bằng $1$ trong $G$. Theo @lem:bsth-path-group, nó bằng $1$ trong $F(\mathcal{G})$, nên nó chứa một chỗ kẹp, chẳng hạn $t_eg_kt_e^{-1}$ với $g_k = \omega_e(c)$. Khi đó đường đi chạy theo chiều xuôi qua cạnh $h_{k-1}g_{k-1}\alpha_e(G_e)$, rồi theo chiều ngược qua cạnh $h_{k-1}g_{k-1}t_eg_kt_e^{-1}\alpha_e(G_e)$. Vì $t_eg_kt_e^{-1} = \alpha_e(c)$, hai cạnh này bằng nhau, và đường đi không rút gọn. Loại chỗ kẹp kia cũng tương tự.
:::

::: check chk:bsth-graphs
1. Cho $Y$ là một cạnh với các nhóm đỉnh $\mathbb{Z}/2$ và $\mathbb{Z}/2$ và nhóm cạnh tầm thường. Bạn được nhóm nào và cây nào?
2. Cho $Y$ là một đường đi $v_1, v_2, v_3$ có hai cạnh, với các nhóm cạnh tầm thường. Nhóm $\pi_1(\mathcal{G})$ là gì?
3. Tính bậc của đỉnh $G_v$ của $T(\mathcal{G})$ từ đồ thị các nhóm.
:::

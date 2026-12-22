---
title: Công thức theo điểm
source: content/F6-category-theory/11-kan-extensions/03-kan-pointwise.md
source_hash: "e19cd460"
translator: agent
reviewed_by: ""
---

Mục này tính các mở rộng Kan như các đối giới hạn trên các phạm trù dấu phẩy, và tìm lại các $G$-tập của @sec:kan-induced.

## Phạm trù dấu phẩy trên một vật

Cho $K \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử, và cho $d$ là một vật của $\mathcal{D}$. Phạm trù dấu phẩy $(K \downarrow d)$ có các vật là các cặp $(c, a)$ gồm một vật $c$ của $\mathcal{C}$ và một cấu xạ $a \colon K(c) \to d$. Một cấu xạ $(c, a) \to (c', a')$ là một cấu xạ $h \colon c \to c'$ của $\mathcal{C}$ với $a' \circ K(h) = a$. Phạm trù dấu phẩy $(d \downarrow K)$ là phạm trù $(X \downarrow G)$ của @def:aft-comma với $X = d$ và $G = K$: các vật của nó là các cặp $(c, a)$ với $a \colon d \to K(c)$.

Phép chiếu $P_d \colon (K \downarrow d) \to \mathcal{C}$ gửi $(c, a)$ tới $c$. Một cấu xạ $g \colon d \to d'$ cho hàm tử $(c, a) \mapsto (c, g \circ a)$ từ $(K \downarrow d)$ tới $(K \downarrow d')$, và hàm tử này giao hoán với các phép chiếu. Ý tưởng của công thức là $(\operatorname{Lan}_K F)(d)$ phải nhận một ánh xạ từ $F(c)$ cho mỗi cách $a$ để đi tới $d$ từ ảnh của $K$, và không gì hơn.

## Công thức

::: definition def:kan-pointwise (Mở rộng Kan theo điểm)
Cho $(L, \eta)$ là một mở rộng Kan trái của $F \colon \mathcal{C} \to \mathcal{E}$ dọc theo $K$. Với mỗi vật $d$ của $\mathcal{D}$, các cấu xạ
$$ \lambda_{(c, a)} = L(a) \circ \eta_c \colon F(c) \to L(d) , \qquad (c, a) \in (K \downarrow d) , $$
tạo thành một đối nón trên $F \circ P_d$. Mở rộng đó là một **mở rộng Kan theo điểm** khi đối nón này là một đối giới hạn với mỗi $d$. Một cách đối ngẫu, một mở rộng Kan phải $(R, \varepsilon)$ là theo điểm khi các cấu xạ $\varepsilon_c \circ R(a) \colon R(d) \to F(c)$, với $(c, a)$ trong $(d \downarrow K)$, tạo thành một giới hạn với mỗi $d$.
:::

::: lean def:kan-pointwise
:::

Các cấu xạ này tạo thành một đối nón: với $h \colon (c, a) \to (c', a')$, tính tự nhiên của $\eta$ cho $L(a') \circ \eta_{c'} \circ F(h) = L(a') \circ L(K(h)) \circ \eta_c = L(a) \circ \eta_c$. Vậy một mở rộng Kan theo điểm thỏa mãn
$$ (\operatorname{Lan}_K F)(d) = \operatorname{colim}_{(c, a) \in (K \downarrow d)} F(c) , \qquad (\operatorname{Ran}_K F)(d) = \lim_{(c, a) \in (d \downarrow K)} F(c) . $$ {#eq:kan-pointwise}

::: theorem thm:kan-pointwise (Công thức theo điểm)
Cho $K \colon \mathcal{C} \to \mathcal{D}$ và $F \colon \mathcal{C} \to \mathcal{E}$ là các hàm tử, với $\mathcal{C}$ nhỏ và $\mathcal{D}$ nhỏ địa phương. Với mỗi vật $d$ của $\mathcal{D}$, cho $(L(d), \lambda^d)$ là một đối giới hạn của $F \circ P_d$. Khi đó có đúng một hàm tử $L$ với các giá trị này sao cho $L(g) \circ \lambda^d_{(c, a)} = \lambda^{d'}_{(c, g \circ a)}$ với mỗi $g \colon d \to d'$. Với $\eta_c = \lambda^{K(c)}_{(c, 1_{K(c)})}$, cặp $(L, \eta)$ là một mở rộng Kan trái theo điểm của $F$ dọc theo $K$. Một cách đối ngẫu, các giới hạn trên các phạm trù $(d \downarrow K)$ cho một mở rộng Kan phải theo điểm.
:::

::: proof
Với $g \colon d \to d'$, các cấu xạ $\lambda^{d'}_{(c, g \circ a)}$ tạo thành một đối nón trên $F \circ P_d$, nên có đúng một $L(g)$ có tính chất đã nêu. Tính duy nhất của các phân tích qua một đối giới hạn cho $L(g' \circ g) = L(g') \circ L(g)$ và $L(1_d) = 1_{L(d)}$. Với $f \colon c \to c'$ trong $\mathcal{C}$, cấu xạ $f$ đi từ $(c, K(f))$ tới $(c', 1_{K(c')})$ trong $(K \downarrow K(c'))$. Vậy $L(K(f)) \circ \eta_c = \lambda^{K(c')}_{(c, K(f))} = \eta_{c'} \circ F(f)$, và $\eta$ là tự nhiên. Ngoài ra $L(a) \circ \eta_c = \lambda^d_{(c, a)}$, nên đối nón của @def:kan-pointwise chính là đối giới hạn $\lambda^d$.

Cho $S \colon \mathcal{D} \to \mathcal{E}$ là một hàm tử, và cho $\alpha \colon F \Rightarrow S \circ K$. Với $h \colon (c, a) \to (c', a')$ ta có $S(a') \circ \alpha_{c'} \circ F(h) = S(a') \circ S(K(h)) \circ \alpha_c = S(a) \circ \alpha_c$. Vậy các cấu xạ $S(a) \circ \alpha_c$ tạo thành một đối nón trên $F \circ P_d$, và chúng phân tích thành $\beta_d \circ \lambda^d_{(c, a)}$ với đúng một $\beta_d \colon L(d) \to S(d)$. Với $g \colon d \to d'$, các cấu xạ $S(g) \circ \beta_d$ và $\beta_{d'} \circ L(g)$ trùng nhau trên mỗi $\lambda^d_{(c, a)}$, vì cả hai đều cho $S(g \circ a) \circ \alpha_c$. Vậy chúng bằng nhau, và $\beta$ là tự nhiên. Tại $(c, 1_{K(c)})$ ta được $\beta_{K(c)} \circ \eta_c = \alpha_c$, đó chính là @eq:kan-left.

Cho $\beta'$ là một phép biến đổi khác với $\beta' K \circ \eta = \alpha$. Khi đó $\beta'_d \circ \lambda^d_{(c, a)} = \beta'_d \circ L(a) \circ \eta_c = S(a) \circ \beta'_{K(c)} \circ \eta_c = S(a) \circ \alpha_c$. Vậy $\beta' = \beta$ theo tính duy nhất của phân tích. Chứng minh cho các mở rộng Kan phải là chứng minh đối ngẫu.
:::

::: lean thm:kan-pointwise
:::

Các phạm trù $(K \downarrow d)$ là nhỏ, vì $\mathcal{C}$ nhỏ và $\mathcal{D}$ nhỏ địa phương. Vậy khi $\mathcal{E}$ đối đầy đủ (@def:lim-complete), mỗi hàm tử $F$ có một mở rộng Kan trái theo điểm dọc theo $K$. Hai mở rộng Kan trái của $F$ đẳng cấu với nhau qua một đẳng cấu tôn trọng các đơn vị, nên trong trường hợp này mọi mở rộng Kan trái của $F$ dọc theo $K$ đều là theo điểm. Trong $\mathsf{Set}$, @prop:lim-set tính đối giới hạn: $(\operatorname{Lan}_K F)(d)$ là tập các cặp $((c, a), x)$ với $x \in F(c)$, lấy thương theo quan hệ tương đương sinh bởi $((c, a), x) \sim ((c', a'), F(h)(x))$ với $h \colon (c, a) \to (c', a')$.

Khi $K$ đầy đủ và trung thành (@def:fnt-full-faithful), vật $(c, 1_{K(c)})$ là vật cuối trong $(K \downarrow K(c))$, vì mỗi $a \colon K(c') \to K(c)$ là $K(h)$ với đúng một $h \colon c' \to c$. Một đối giới hạn trên một phạm trù có vật cuối $t$ là giá trị tại $t$, với phép nhúng $1$. Vậy đơn vị $\eta_c$ của một mở rộng Kan trái theo điểm dọc theo một $K$ đầy đủ và trung thành là một đẳng cấu, và $\operatorname{Lan}_K F$ là một mở rộng của $F$ sai khác một đẳng cấu.

## Ví dụ

@fig:kan-comma tính các phạm trù dấu phẩy cho một hàm tử giữa hai tập sắp thứ tự bộ phận. Trong một tập sắp thứ tự bộ phận có nhiều nhất một cấu xạ $K(c) \to d$, nên $(K \downarrow d)$ là tập sắp thứ tự bộ phận con đầy gồm các phần tử $c$ với $K(c) \le d$.

::: figure fig:kan-comma {fig=f6-kan-comma width=0.95}
Các phạm trù dấu phẩy $(K \downarrow d)$ cho một hàm tử $K$ từ tập sắp thứ tự bộ phận $x \le z \ge y$ tới xích $0 < 1 < 2$. Bên trái: hàm tử $K$ với $K(x) = 0$, $K(y) = 1$ và $K(z) = 2$. Bên phải: các phạm trù dấu phẩy $(K \downarrow 0)$, $(K \downarrow 1)$ và $(K \downarrow 2)$, với các vật của chúng màu mực. Chúng có $1$, $2$ và $3$ vật và $1$, $2$ và $5$ cấu xạ. Phạm trù $(K \downarrow 1)$ là rời rạc, và $(K \downarrow 2)$ có vật cuối $z$, nên $(\operatorname{Lan}_K F)(1) = F(x) \sqcup F(y)$ và $(\operatorname{Lan}_K F)(2) = F(z)$ với mỗi $F$. Chương trình lấy $F$ với $F(x) = \{0\}$ và $F(y) = F(z) = \{0, 1\}$, trong đó $F(x \le z)$ gửi $0$ tới $0$ và $F(y \le z)$ là ánh xạ đồng nhất. Nó tính $\operatorname{Lan}_K F$ và $\operatorname{Ran}_K F$ và tìm được các kích thước $1$, $3$, $2$ và $1$, $2$, $2$.
:::

Ba ví dụ nữa đối chiếu công thức với các kết quả trước đó.

1. *Đối giới hạn.* Dọc theo $! \colon \mathcal{C} \to \mathsf{1}$, phép chiếu $(! \downarrow \ast) \to \mathcal{C}$ là một đẳng cấu, nên @eq:kan-pointwise cho $\operatorname{colim} F$, như trong @prop:kan-limits.
2. *Hàm tử đồng nhất.* Dọc theo $1_{\mathcal{C}}$, công thức cho lại $F$ (@exr:kan-comma-identity).
3. *Các $G$-tập cảm sinh.* Dọc theo $i \colon \mathsf{B}H \to \mathsf{B}G$, các vật của $(i \downarrow \ast)$ là các phần tử $g \in G$, và một cấu xạ $g' \to g$ là một $h \in H$ với $g h = g'$. Vậy đối giới hạn trong $\mathsf{Set}$ là $G \times X$ lấy thương theo $(g h, x) \sim (g, h \cdot x)$, đó chính là @eq:kan-induced, và $g'$ tác động bởi $[g, x] \mapsto [g' g, x]$. Một cách đối ngẫu, $(\ast \downarrow i)$ có một cấu xạ $g \to h g$ với mỗi $h \in H$, và giới hạn của nó là tập các họ $(x_g)$ với $x_{h g} = h \cdot x_g$, đó chính là $\operatorname{Hom}_H(G, X)$.

::: check chk:kan-pointwise
1. Với hàm tử $K$ của @fig:kan-comma, hãy liệt kê các vật và các cấu xạ của $(0 \downarrow K)$. Hãy tính $(\operatorname{Ran}_K F)(0)$ khi $|F(x)| = |F(y)| = |F(z)| = 2$, với cả hai ánh xạ $F(x) \to F(z)$ và $F(y) \to F(z)$ đều bằng ánh xạ đồng nhất.
2. Giả sử không có cấu xạ $K(c) \to d$ nào, với bất kỳ $c$ nào. Hãy tìm $(\operatorname{Lan}_K F)(d)$.
3. Cho $G = \mathbb{Z}/2$ và $H = \{0\}$. Hãy dùng công thức để tìm $|(\operatorname{Lan}_i X)(\ast)|$ và $|(\operatorname{Ran}_i X)(\ast)|$ khi $|X| = 3$.
:::

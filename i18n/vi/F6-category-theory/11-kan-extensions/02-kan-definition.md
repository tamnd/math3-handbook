---
title: Mở rộng Kan trái và phải
source: content/F6-category-theory/11-kan-extensions/02-kan-definition.md
source_hash: "28c8da92"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa mở rộng Kan bằng các tính chất phổ dụng của chúng. Nó chỉ ra rằng chúng là các liên hợp của một phép thu hẹp, và rằng đối giới hạn, giới hạn và các $G$-tập của @sec:kan-induced là các mở rộng Kan.

## Định nghĩa

Cho $K \colon \mathcal{C} \to \mathcal{D}$ và $F \colon \mathcal{C} \to \mathcal{E}$ là các hàm tử. Phép thu hẹp dọc theo $K$ gửi một hàm tử $S \colon \mathcal{D} \to \mathcal{E}$ tới $K^\ast S = S \circ K$, và gửi một phép biến đổi tự nhiên $\beta \colon S \Rightarrow S'$ tới phép ghép râu $K^\ast \beta = \beta K$ của @def:fnt-horizontal, với các thành phần $\beta_{K(c)}$. Ta tìm một hàm tử $L \colon \mathcal{D} \to \mathcal{E}$ sao cho $L \circ K$ gần với $F$.

::: definition def:kan-left (Mở rộng Kan trái)
Một **mở rộng Kan trái** của $F$ dọc theo $K$ là một hàm tử $L \colon \mathcal{D} \to \mathcal{E}$ cùng với một phép biến đổi tự nhiên $\eta \colon F \Rightarrow L \circ K$ có tính chất sau. Với mỗi hàm tử $S \colon \mathcal{D} \to \mathcal{E}$ và mỗi $\alpha \colon F \Rightarrow S \circ K$, có đúng một $\beta \colon L \Rightarrow S$ với
$$ \alpha = \beta K \circ \eta . $$ {#eq:kan-left}
Ta viết $\operatorname{Lan}_K F$ cho $L$, và ta gọi $\eta$ là đơn vị.
:::

::: lean def:kan-left
:::

::: definition def:kan-right (Mở rộng Kan phải)
Một **mở rộng Kan phải** của $F$ dọc theo $K$ là một hàm tử $R \colon \mathcal{D} \to \mathcal{E}$ cùng với một phép biến đổi tự nhiên $\varepsilon \colon R \circ K \Rightarrow F$ sao cho với mỗi hàm tử $S \colon \mathcal{D} \to \mathcal{E}$ và mỗi $\alpha \colon S \circ K \Rightarrow F$, có đúng một $\beta \colon S \Rightarrow R$ với $\alpha = \varepsilon \circ \beta K$. Ta viết $\operatorname{Ran}_K F$ cho $R$, và ta gọi $\varepsilon$ là đối đơn vị.
:::

::: lean def:kan-right
:::

@fig:kan-left vẽ tam giác của một mở rộng Kan trái, và một ví dụ trong đó $\mathcal{D}$ là phạm trù $\mathsf{2}$ với một cấu xạ $0 \to 1$ không phải là cấu xạ đồng nhất.

::: figure fig:kan-left {fig=f6-kan-left width=0.95}
Mở rộng Kan trái của $F$ dọc theo $K$, và một ví dụ với $\mathcal{C} = \mathsf{1}$ và $\mathcal{D} = \mathsf{2}$. Bên trái: hàm tử $F \colon \mathcal{C} \to \mathcal{E}$ mở rộng dọc theo $K \colon \mathcal{C} \to \mathcal{D}$ thành $\operatorname{Lan}_K F \colon \mathcal{D} \to \mathcal{E}$, với phép biến đổi $\eta \colon F \Rightarrow (\operatorname{Lan}_K F) K$, và mỗi $\alpha \colon F \Rightarrow S K$ bằng $(\beta K) \eta$ với đúng một $\beta$. Bên phải: với $K \colon \mathsf{1} \to \mathsf{2}$ chọn vật $0$, và $F$ có giá trị $A = \{a_1, a_2, a_3\}$, mở rộng Kan trái là ánh xạ đồng nhất của $A$ trên cấu xạ $0 \to 1$. Chương trình kiểm tra tính chất phổ dụng với cả $60$ hàm tử $S \colon \mathsf{2} \to \mathsf{Set}$ có các tập với nhiều nhất $3$ phần tử. Trong mỗi trường hợp, cả hai vế có $|S(0)|^3$ phép biến đổi.
:::

Cặp $(L, \eta)$ là một mũi tên phổ dụng từ $F$ tới hàm tử $K^\ast$ (@def:adj-universal-arrow). Vậy hai mở rộng Kan trái $(L, \eta)$ và $(L', \eta')$ của $F$ dọc theo $K$ liên hệ với nhau bởi đúng một đẳng cấu $\beta \colon L \Rightarrow L'$ với $\beta K \circ \eta = \eta'$, và điều tương tự đúng với các mở rộng Kan phải. Đơn vị $\eta$ không nhất thiết là một đẳng cấu, nên $L$ chỉ là xấp xỉ tốt nhất của một phép mở rộng. @sec:kan-pointwise chỉ ra rằng $\eta$ là một đẳng cấu khi $K$ đầy đủ và trung thành và phép mở rộng là theo điểm.

Mở rộng Kan phải trong ví dụ của @fig:kan-right có một tập một điểm tại $1$. Mở rộng Kan trái và mở rộng Kan phải của cùng một hàm tử có thể khác nhau, ngay cả dọc theo một $K$ đầy đủ và trung thành.

::: figure fig:kan-right {fig=f6-kan-right width=0.95}
Mở rộng Kan phải của $F$ dọc theo $K$, và cùng ví dụ đó với $\mathcal{C} = \mathsf{1}$ và $\mathcal{D} = \mathsf{2}$. Bên trái: hàm tử $\operatorname{Ran}_K F \colon \mathcal{D} \to \mathcal{E}$ đi kèm phép biến đổi $\varepsilon \colon (\operatorname{Ran}_K F) K \Rightarrow F$, và mỗi $\alpha \colon S K \Rightarrow F$ bằng $\varepsilon (\beta K)$ với đúng một $\beta$. Bên phải: với $K \colon \mathsf{1} \to \mathsf{2}$ chọn vật $0$, và $F$ có giá trị $A = \{a_1, a_2, a_3\}$, mở rộng Kan phải là ánh xạ từ $A$ tới một tập có một phần tử. Chương trình kiểm tra tính chất phổ dụng với cùng $60$ hàm tử $S$ đó, và trong mỗi trường hợp, cả hai vế có $3^{|S(0)|}$ phép biến đổi.
:::

## Mở rộng Kan như các liên hợp

Khi mọi mở rộng Kan trái dọc theo $K$ đều tồn tại, chúng lập thành một hàm tử.

::: theorem thm:kan-adjoint (Mở rộng Kan liên hợp với phép thu hẹp)
Cho $K \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử giữa các phạm trù nhỏ, và cho $\mathcal{E}$ là một phạm trù sao cho mỗi $F \colon \mathcal{C} \to \mathcal{E}$ có một mở rộng Kan trái $(\operatorname{Lan}_K F, \eta_F)$ dọc theo $K$. Khi đó có đúng một cách biến $F \mapsto \operatorname{Lan}_K F$ thành một hàm tử $\operatorname{Lan}_K \colon [\mathcal{C}, \mathcal{E}] \to [\mathcal{D}, \mathcal{E}]$ sao cho $\eta$ tự nhiên theo $F$. Với hàm tử này,
$$ \operatorname{Lan}_K \dashv K^\ast , $$ {#eq:kan-adjoint}
với đơn vị $\eta$. Một cách đối ngẫu, nếu mỗi $F$ có một mở rộng Kan phải dọc theo $K$, thì $K^\ast \dashv \operatorname{Ran}_K$, với đối đơn vị $\varepsilon$.
:::

::: proof
Với một phép biến đổi $\alpha \colon F \Rightarrow K^\ast S$, một phép biến đổi $\beta \colon \operatorname{Lan}_K F \Rightarrow S$ với $K^\ast \beta \circ \eta_F = \alpha$ chính là $\beta$ của @eq:kan-left. Vậy $(\operatorname{Lan}_K F, \eta_F)$ là một mũi tên phổ dụng từ $F$ tới $K^\ast$ (@def:adj-universal-arrow), và @thm:adj-universal-arrows cho hàm tử và phép liên hợp. Khẳng định về các mở rộng Kan phải là khẳng định đối ngẫu.
:::

::: lean thm:kan-adjoint
:::

Ngược lại, đơn vị của một phép liên hợp là một mũi tên phổ dụng. Vậy nếu $K^\ast$ có một liên hợp trái $L$ với đơn vị $\eta$, thì mỗi $(L(F), \eta_F)$ là một mở rộng Kan trái của $F$ dọc theo $K$.

Với phép bao hàm $i \colon \mathsf{B}H \to \mathsf{B}G$, @thm:kan-induced cho cả hai liên hợp của $i^\ast$. Vậy $\operatorname{Lan}_i X = G \times_H X$, với đơn vị $x \mapsto [e, x]$, và $\operatorname{Ran}_i X = \operatorname{Hom}_H(G, X)$, với đối đơn vị $\varphi \mapsto \varphi(e)$.

## Đối giới hạn và giới hạn

Cho $\mathsf{1}$ là phạm trù có một vật và một cấu xạ, và cho $! \colon \mathcal{C} \to \mathsf{1}$ là hàm tử duy nhất. Một hàm tử $\mathsf{1} \to \mathcal{E}$ là một vật $T$ của $\mathcal{E}$, và thu hẹp $!^\ast T$ là hàm tử hằng $\Delta T$ với giá trị $T$.

::: proposition prop:kan-limits (Đối giới hạn và giới hạn như các mở rộng Kan)
Cho $F \colon \mathcal{C} \to \mathcal{E}$ là một hàm tử. Một cặp $(T, \eta)$ gồm một vật $T$ và một phép biến đổi $\eta \colon F \Rightarrow \Delta T$ là một mở rộng Kan trái của $F$ dọc theo $! \colon \mathcal{C} \to \mathsf{1}$ khi và chỉ khi các cấu xạ $\eta_c \colon F(c) \to T$ lập thành một đối giới hạn của $F$. Một cách đối ngẫu, các mở rộng Kan phải của $F$ dọc theo $!$ là các giới hạn của $F$.
:::

::: proof
Một phép biến đổi $\alpha \colon F \Rightarrow \Delta S$ là một đối nón với đỉnh $S$ (@def:lim-cone). Một phép biến đổi $T \Rightarrow S$ giữa các hàm tử $\mathsf{1} \to \mathcal{E}$ là một cấu xạ $\beta \colon T \to S$, và $\beta ! \circ \eta$ có các thành phần $\beta \circ \eta_c$. Vậy @eq:kan-left nói rằng mỗi đối nón phân tích qua $\eta$ bởi đúng một $\beta$, và đó là định nghĩa của đối giới hạn (@def:lim-limit). Lập luận đối ngẫu cho các giới hạn.
:::

::: lean prop:kan-limits
:::

Cùng với @thm:kan-adjoint, mệnh đề này nói rằng $\operatorname{colim} \dashv \Delta \dashv \lim$ khi mọi đối giới hạn và giới hạn có hình dạng $\mathcal{C}$ tồn tại. Đây là mô tả của Kan về giới hạn trong @exr:lim-kan. Ba hình dạng cho ba ví dụ.

1. *Hai vật.* Với phạm trù rời rạc có hai vật, $\operatorname{Lan}_! F$ là đối tích $F(0) \sqcup F(1)$ và $\operatorname{Ran}_! F$ là tích $F(0) \times F(1)$.
2. *Một cặp song song.* Với phạm trù có hai cấu xạ $u, v \colon 0 \to 1$, $\operatorname{Lan}_! F$ là bộ đối cân bằng của $F(u)$ và $F(v)$, và $\operatorname{Ran}_! F$ là bộ cân bằng.
3. *Không có vật.* Với phạm trù rỗng, $\operatorname{Lan}_! F$ là một vật đầu của $\mathcal{E}$, và $\operatorname{Ran}_! F$ là một vật cuối.

::: check chk:kan-definition
1. Cho $K \colon \mathcal{C} \to \mathcal{D}$ là một đẳng cấu phạm trù. Chứng minh rằng $F \circ K^{-1}$, cùng với phép biến đổi đồng nhất, là một mở rộng Kan trái và một mở rộng Kan phải của $F$ dọc theo $K$.
2. Cho $\mathcal{C}$ là phạm trù rỗng, và cho $\mathcal{E}$ có một vật đầu $0$. Chứng minh rằng hàm tử hằng với giá trị $0$ là một mở rộng Kan trái của hàm tử rỗng dọc theo mỗi $K \colon \mathcal{C} \to \mathcal{D}$.
3. Cho $\mathcal{E}$ là xích $0 < 1 < 2$ xem như một phạm trù, và cho $K \colon \mathsf{1} \to \mathsf{2}$ chọn vật $0$. Tìm $\operatorname{Ran}_K F$ cho hàm tử $F$ có giá trị $1$.
:::

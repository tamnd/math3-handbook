---
title: Các liên hợp như mở rộng Kan
source: content/F6-category-theory/11-kan-extensions/04-kan-adjoints.md
source_hash: "a8225472"
translator: agent
reviewed_by: ""
---

Mục này chỉ ra rằng các hàm tử liên hợp là các mở rộng Kan, và rằng các liên hợp trái bảo toàn các mở rộng Kan trái.

## Các liên hợp

::: theorem thm:kan-adjoints (Các liên hợp là mở rộng Kan)
Cho $F \colon \mathcal{C} \to \mathcal{D}$ là liên hợp trái của $G \colon \mathcal{D} \to \mathcal{C}$, với đơn vị $\eta \colon 1_{\mathcal{C}} \Rightarrow G F$ và đối đơn vị $\varepsilon \colon F G \Rightarrow 1_{\mathcal{D}}$. Với mỗi hàm tử $A \colon \mathcal{C} \to \mathcal{E}$, cặp $(A G, A \eta)$ là một mở rộng Kan trái của $A$ dọc theo $F$. Nói riêng,
$$ G \cong \operatorname{Lan}_F 1_{\mathcal{C}} , \qquad F \cong \operatorname{Ran}_G 1_{\mathcal{D}} , $$ {#eq:kan-adjoints}
với đơn vị $\eta$ và đối đơn vị $\varepsilon$.
:::

::: proof
Cho $S \colon \mathcal{D} \to \mathcal{E}$ là một hàm tử, và cho $\alpha \colon A \Rightarrow S F$. Phép biến đổi $\beta$ với $\beta F \circ A \eta = \alpha$ là $\beta_Y = S(\varepsilon_Y) \circ \alpha_{G(Y)}$. Hai đẳng thức tam giác của @thm:adj-unit-counit chỉ ra rằng nó thỏa mãn @eq:kan-left và rằng nó là phép biến đổi duy nhất như vậy, và @exr:kan-prove-adjoints viết chi tiết điều này. Với $A = 1_{\mathcal{C}}$ đây là nửa thứ nhất của @eq:kan-adjoints. Nửa thứ hai là phát biểu đối ngẫu cho phép liên hợp $G^{\mathrm{op}} \dashv F^{\mathrm{op}}$.
:::

::: lean thm:kan-adjoints
:::

Một mở rộng Kan được mọi hàm tử $A$ bảo toàn, như trong định lý, được gọi là tuyệt đối. Một chiều đảo đúng cho nửa thứ hai của @eq:kan-adjoints. Một hàm tử $G \colon \mathcal{D} \to \mathcal{C}$ có liên hợp trái khi và chỉ khi $\operatorname{Ran}_G 1_{\mathcal{D}}$ tồn tại và $G$ bảo toàn nó, và khi đó liên hợp trái là $\operatorname{Ran}_G 1_{\mathcal{D}}$ [@maclane1998, Section X.7].

Trong một tập sắp thứ tự bộ phận xem như một phạm trù, một đối giới hạn là một cận trên nhỏ nhất. Vậy @eq:kan-pointwise và @eq:kan-adjoints cho công thức $G(y) = \max \{ x : F(x) \le y \}$ cho liên hợp trên của một liên thông Galois (@def:adj-galois). @fig:kan-adjoints tính nó cho một $F$.

::: figure fig:kan-adjoints {fig=f6-kan-adjoints width=0.95}
Một liên hợp phải như một mở rộng Kan trái, cho liên thông Galois $F(x) = \lceil x/3 \rceil$. Bên trái: các xích $P = \{0, 1, 2, 3, 4, 5, 6\}$ và $Q = \{0, 1, 2\}$, với $F \colon P \to Q$ màu mực và liên hợp phải của nó $G(y) = 3 y$ màu nhấn. Bên phải: phạm trù dấu phẩy $(F \downarrow 1) = \{x : F(x) \le 1\} = \{0, 1, 2, 3\}$. Phần tử lớn nhất của nó là $3$, nên đối giới hạn của nó trong $P$ là $3 = G(1)$. Trong $84$ ánh xạ đơn điệu $L \colon Q \to P$, $G$ là ánh xạ nhỏ nhất với $x \le L(F(x))$ với mọi $x$, đó chính là tính chất phổ dụng của $\operatorname{Lan}_F(1_P)$. Trong $36$ ánh xạ đơn điệu $R \colon P \to Q$, $F$ là ánh xạ lớn nhất với $R(G(y)) \le y$ với mọi $y$, nên $F = \operatorname{Ran}_G(1_Q)$.
:::

Hai phép liên hợp nữa cho hai ví dụ nữa.

1. *Vị nhóm tự do.* Cho $F \colon \mathsf{Set} \to \mathsf{Mon}$ gửi một tập tới vị nhóm tự do gồm các từ trên tập đó, và cho $U$ là hàm tử quên. Khi đó $U \cong \operatorname{Lan}_F 1_{\mathsf{Set}}$, và đơn vị $X \to U F(X)$ gửi một chữ cái tới từ có độ dài $1$.
2. *Lũy thừa.* Theo @prop:adj-exponential, $- \times Y \dashv (-)^Y$ trên $\mathsf{Set}$. Vậy $(-)^Y \cong \operatorname{Lan}_{- \times Y} 1_{\mathsf{Set}}$ và $- \times Y \cong \operatorname{Ran}_{(-)^Y} 1_{\mathsf{Set}}$.

## Liên hợp trái bảo toàn mở rộng Kan trái

::: proposition prop:kan-preserve (Liên hợp trái bảo toàn mở rộng Kan trái)
Cho $(L, \eta)$ là một mở rộng Kan trái của $F \colon \mathcal{C} \to \mathcal{E}$ dọc theo $K \colon \mathcal{C} \to \mathcal{D}$, và cho $A \colon \mathcal{E} \to \mathcal{E}'$ là một liên hợp trái. Khi đó $(A L, A \eta)$ là một mở rộng Kan trái của $A F$ dọc theo $K$. Một cách đối ngẫu, các liên hợp phải bảo toàn các mở rộng Kan phải.
:::

::: proof
Cho $B$ là liên hợp phải của $A$, với đơn vị $\nu$ và đối đơn vị $\mu$. Với một hàm tử $S \colon \mathcal{D} \to \mathcal{E}'$, ta hợp thành ba song ánh: $\beta \mapsto B \beta \circ \nu L$ từ $A L \Rightarrow S$ tới $L \Rightarrow B S$, rồi @eq:kan-left cho $(L, \eta)$ tới $F \Rightarrow B S K$, rồi $\gamma \mapsto \mu S K \circ A \gamma$ tới $A F \Rightarrow S K$. Hợp thành này gửi $\beta$ tới
$$ \mu S K \circ A B \beta K \circ A \nu L K \circ A \eta = \beta K \circ \mu A L K \circ A \nu L K \circ A \eta = \beta K \circ A \eta , $$
theo tính tự nhiên của $\mu$ và đẳng thức tam giác $\mu A \circ A \nu = 1$. Vậy $\beta \mapsto \beta K \circ A \eta$ là một song ánh, đó chính là @eq:kan-left cho $(A L, A \eta)$.
:::

::: lean prop:kan-preserve
:::

Sau đây là ba ví dụ.

1. *Đối giới hạn.* Cùng với @prop:kan-limits, mệnh đề nói rằng một liên hợp trái bảo toàn đối giới hạn, như trong @thm:adj-preserves-limits.
2. *Tích trong $\mathsf{Set}$.* Hàm tử $- \times Y$ là một liên hợp trái. Vậy $(\operatorname{Lan}_K F) \times Y$ là một mở rộng Kan trái của $F \times Y$ dọc theo $K$, với mỗi $F \colon \mathcal{C} \to \mathsf{Set}$.
3. *Nhóm abel tự do.* Hàm tử $\mathbb{Z}[-] \colon \mathsf{Set} \to \mathsf{Ab}$ là liên hợp trái của hàm tử quên. Vậy với một $H$-tập $X$, môđun hoán vị $\mathbb{Z}[G \times_H X]$ là mở rộng Kan trái của $\mathbb{Z}[X]$ dọc theo $\mathsf{B}H \to \mathsf{B}G$, và đó chính là biểu diễn cảm sinh.

## Mọi khái niệm đều là mở rộng Kan

Mac Lane đặt tên cho một mục trong cuốn sách của ông là “All concepts are Kan extensions” (Mọi khái niệm đều là mở rộng Kan) [@maclane1998, Section X.7]. Cuốn sách này đã gặp năm ví dụ của điều đó.

1. Đối giới hạn và giới hạn là các mở rộng Kan dọc theo $\mathcal{C} \to \mathsf{1}$ (@prop:kan-limits).
2. Các hàm tử liên hợp là các mở rộng Kan của các hàm tử đồng nhất (@thm:kan-adjoints).
3. Hàm tử biểu diễn được và bổ đề Yoneda. Một vật $c$ của một phạm trù nhỏ địa phương $\mathcal{C}$ là một hàm tử $c \colon \mathsf{1} \to \mathcal{C}$, và $(c \downarrow d)$ là phạm trù rời rạc trên $\mathcal{C}(c, d)$. Vậy @eq:kan-pointwise cho $\operatorname{Lan}_c \{\ast\} = \operatorname{Hom}(c, -)$, và @eq:kan-left nói rằng các phép biến đổi $\operatorname{Hom}(c, -) \Rightarrow S$ tương ứng với các phần tử của $S(c)$, đó chính là bổ đề Yoneda hiệp biến (@cor:yon-covariant).
4. Các $G$-tập cảm sinh và đối cảm sinh là các mở rộng Kan dọc theo $\mathsf{B}H \to \mathsf{B}G$ (@sec:kan-induced).
5. Định lý trù mật của @sec:kan-density nói rằng hàm tử đồng nhất của các tiền bó là một mở rộng Kan của phép nhúng Yoneda dọc theo chính nó.

::: check chk:kan-adjoints
1. Với liên thông Galois của @fig:kan-adjoints, hãy tính $(\operatorname{Ran}_G 1_Q)(4)$ bằng công thức theo điểm, và so sánh nó với $F(4)$.
2. Hàm tử đường chéo $\Delta \colon \mathsf{Set} \to \mathsf{Set} \times \mathsf{Set}$ là liên hợp trái của hàm tử tích. Hãy viết hàm tử tích như một mở rộng Kan trái của $1_{\mathsf{Set}}$ dọc theo $\Delta$, và cho biết đơn vị của nó.
3. Cho $\mathcal{C}$ là tập sắp thứ tự bộ phận $0 < 1$, và cho $c = 1$. Hãy tính $\operatorname{Lan}_c \{\ast\}$ tại cả hai vật.
:::

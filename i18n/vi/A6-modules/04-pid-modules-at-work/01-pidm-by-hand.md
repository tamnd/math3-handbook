---
title: Dạng chuẩn Smith bằng tay
source: content/A6-modules/04-pid-modules-at-work/01-pidm-by-hand.md
source_hash: "95d931b4"
translator: agent
reviewed_by: ""
---

## Các công cụ

Cho $R$ là một miền iđêan chính. Theo @thm:snf-smith, mọi ma trận $A$ cỡ $n \times k$ trên $R$ đều tương đương với một ma trận $D = PAQ$ có dạng chuẩn Smith, với $P$ và $Q$ khả nghịch, và @alg:snf-smith tìm ra $D$, $P$ và $Q$ khi $R$ là $\mathbb{Z}$ hoặc $F[x]$. Các phần tử trên đường chéo $d_1 \mid d_2 \mid \dots$ của $D$ cho ta môđun mà $A$ biểu diễn:
$$ R^n / AR^k \cong R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r} , $$ {#eq:pidm-presented}
trong đó $r$ là hạng của $D$. Một hạng tử $R/(d_i)$ với $d_i$ khả nghịch thì bằng $0$.

Mục này chạy thuật toán bằng tay trên năm ma trận. Ta dùng các phép biến đổi sơ cấp của A4, chúng cho một ma trận tương đương với ma trận ban đầu theo nghĩa của @def:snf-equivalent: đổi chỗ hai hàng hoặc hai cột, cộng một bội của một hàng (hoặc cột) vào một hàng (hoặc cột) khác, và nhân một hàng hoặc một cột với một phần tử khả nghịch. Ta viết $R_i$ cho hàng $i$ và $C_j$ cho cột $j$, nên $R_2 - 4R_1$ nghĩa là “trừ $4$ lần hàng $1$ khỏi hàng $2$”. Tích của các phép biến đổi hàng, áp dụng lên $I_n$ theo cùng thứ tự, là $P$, và tích của các phép biến đổi cột, áp dụng lên $I_k$, là $Q$. Hãy giữ hai danh sách này riêng rẽ, vì phép biến đổi hàng và phép biến đổi cột tác động ở hai phía khác nhau.

Để kiểm tra một kết quả, hãy dùng @prop:snf-minors. Cho $\Delta_j(A)$ là một ước chung lớn nhất của các định thức con cỡ $j \times j$ của $A$. Khi đó $d_1 d_2 \cdots d_j \sim \Delta_j(A)$, nên $d_1 \sim \Delta_1$ và $d_j \sim \Delta_j / \Delta_{j-1}$ chừng nào $\Delta_{j-1} \neq 0$. @fig:pidm-opening cho thấy lần chạy đầu tiên, trên ma trận của @ex:pidm-diag-246.

## Ba ma trận nguyên

::: example ex:pidm-diag-246 (Một ma trận đường chéo chưa có dạng Smith)
Ma trận $A = \operatorname{diag}(2, 4, 6)$ là ma trận đường chéo, nhưng $4 \nmid 6$. Các phép biến đổi của nó là $C_2 + C_3$, rồi $R_3 - R_2$, một phép đổi chỗ $R_2$ và $R_3$, rồi $R_3 - 2R_2$, $C_3 - 3C_2$, và phép đổi dấu $-R_3$:
$$ \begin{pmatrix} 2 & 0 & 0 \\ 0 & 4 & 0 \\ 0 & 6 & 6 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 6 \\ 0 & 4 & 0 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 6 \\ 0 & 0 & -12 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 12 \end{pmatrix} . $$
Các phép biến đổi hàng và các phép biến đổi cột cho
$$ P = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 1 \\ 0 & -3 & 2 \end{pmatrix}, \qquad Q = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & -3 \\ 0 & 1 & -2 \end{pmatrix}, \qquad PAQ = \operatorname{diag}(2, 2, 12) . $$
Các định thức con khớp với kết quả: $\Delta_1 = 2$, các định thức con cỡ $2 \times 2$ là $8$, $12$ và $24$ với ước chung lớn nhất $4 = 2 \cdot 2$, và $\Delta_3 = 48 = 2 \cdot 2 \cdot 12$. Vậy $\mathbb{Z}/2 \oplus \mathbb{Z}/4 \oplus \mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/12$.
:::

Phép biến đổi $C_2 + C_3$ đưa $4$ và $6$ vào cùng một cột, để thuật toán Euclid có thể làm việc trên chúng. Một ma trận đường chéo như $\operatorname{diag}(2, 3)$, có các phần tử không xếp được thành một chuỗi chia hết bằng các phép đổi chỗ và đổi dấu, luôn cần một phép biến đổi như vậy, vì không có phần tử khác không nào khác nằm cùng hàng hoặc cùng cột với một phần tử trên đường chéo.

::: example ex:pidm-unimodular-block (Một ma trận có một phần tử khả nghịch)
Cho $A = \begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{pmatrix}$. Phần tử $1$ ở góc làm sạch hàng và cột của nó: $R_2 - 4R_1$, $R_3 - 7R_1$, $C_2 - 2C_1$, $C_3 - 3C_1$. Phần còn lại là khối $\begin{pmatrix} -3 & -6 \\ -6 & -11 \end{pmatrix}$, và $R_3 - 2R_2$ biến hàng thứ hai của khối thành $(0, 1)$. Đổi chỗ $R_2$ và $R_3$, đổi chỗ $C_2$ và $C_3$, làm sạch bằng $R_3 + 6R_2$, và đổi dấu $R_3$:
$$ \begin{pmatrix} 1 & 0 & 0 \\ 0 & -3 & -6 \\ 0 & 0 & 1 \end{pmatrix} \to \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & -6 & -3 \end{pmatrix} \to \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 3 \end{pmatrix} , $$
$$ P = \begin{pmatrix} 1 & 0 & 0 \\ 1 & -2 & 1 \\ -2 & 11 & -6 \end{pmatrix}, \qquad Q = \begin{pmatrix} 1 & -3 & -2 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} . $$
Ở đây $\det A = -3$, và $\Delta_2 = 1$, vì các định thức con $1 \cdot 5 - 2 \cdot 4 = -3$ và $5 \cdot 10 - 6 \cdot 8 = 2$ nguyên tố cùng nhau. Vậy $\mathbb{Z}^3 / A\mathbb{Z}^3 \cong \mathbb{Z}/3$, một nhóm cyclic.
:::

::: example ex:pidm-circulant (Một ma trận tuần hoàn)
Cho $A = \begin{pmatrix} 4 & 6 & 2 \\ 2 & 4 & 6 \\ 6 & 2 & 4 \end{pmatrix}$, các hàng của nó là các hoán vị vòng của một hàng. Phần tử nhỏ nhất là $2$. Đổi chỗ $C_1$ và $C_3$ để đưa một số $2$ về góc, làm sạch bằng $R_2 - 3R_1$, $R_3 - 2R_1$, $C_2 - 3C_1$, $C_3 - 2C_1$, rồi làm việc trên khối còn lại:
$$ \begin{pmatrix} 2 & 0 & 0 \\ 0 & -14 & -10 \\ 0 & -10 & -2 \end{pmatrix} \xrightarrow{\text{đổi chỗ } R_2, R_3;\ C_2, C_3} \begin{pmatrix} 2 & 0 & 0 \\ 0 & -2 & -10 \\ 0 & -10 & -14 \end{pmatrix} \xrightarrow{R_3 - 5R_2,\ C_3 - 5C_2,\ -R_2} \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 36 \end{pmatrix} , $$
$$ P = \begin{pmatrix} 1 & 0 & 0 \\ 2 & 0 & -1 \\ 7 & 1 & -5 \end{pmatrix}, \qquad Q = \begin{pmatrix} 0 & 1 & -5 \\ 0 & 0 & 1 \\ 1 & -2 & 7 \end{pmatrix} . $$
Mọi phần tử đều chẵn, nên $\Delta_1 = 2$. Các định thức con cỡ $2 \times 2$ nhận các giá trị $\pm 4$, $\pm 20$ và $\pm 28$, với ước chung lớn nhất $4$, và $\det A = 144$. Vậy $d_1 = 2$, $d_2 = 4/2 = 2$, $d_3 = 144/4 = 36$, và $\mathbb{Z}^3 / A\mathbb{Z}^3 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/36$.
:::

Thứ tự của các phép biến đổi không cố định, nên $P$ và $Q$ không duy nhất. Một lần chạy khác trên ma trận tuần hoàn cho các ma trận khác, nhưng cho cùng $D$, theo @prop:snf-minors.

## Hai ma trận đa thức

Trên $F[x]$, cỡ của một phần tử là bậc của nó, và các phần tử khả nghịch là các hằng số khác không.

::: example ex:pidm-poly-crt (Hai nhân tử nguyên tố cùng nhau)
Cho $A = \begin{pmatrix} x & 0 \\ 0 & x - 1 \end{pmatrix}$ trên $\mathbb{Q}[x]$. Phép biến đổi $C_1 + C_2$ rồi $R_1 - R_2$ làm xuất hiện một phần tử khả nghịch, vì $x - (x - 1) = 1$:
$$ \begin{pmatrix} x & 0 \\ x - 1 & x - 1 \end{pmatrix} \to \begin{pmatrix} 1 & 1 - x \\ x - 1 & x - 1 \end{pmatrix} \to \begin{pmatrix} 1 & 1 - x \\ 0 & x(x - 1) \end{pmatrix} \to \begin{pmatrix} 1 & 0 \\ 0 & x(x - 1) \end{pmatrix} , $$
với các phép biến đổi $R_2 - (x - 1)R_1$ và $C_2 + (x - 1)C_1$ ở cuối. Vậy $\mathbb{Q}[x]/(x) \oplus \mathbb{Q}[x]/(x - 1) \cong \mathbb{Q}[x]/(x(x - 1))$. Đây là định lý phần dư Trung Hoa cho hai đa thức nguyên tố cùng nhau $x$ và $x - 1$, được tìm ra bằng các phép biến đổi.
:::

::: example ex:pidm-poly-two (Một nhân tử chung)
Cho $A = \begin{pmatrix} x^2 & x \\ x & x^2 \end{pmatrix}$ trên $\mathbb{Q}[x]$. Phần tử có bậc nhỏ nhất là $x$. Đổi chỗ $C_1$ và $C_2$, rồi làm sạch bằng $R_2 - xR_1$ và $C_2 - xC_1$, và đổi dấu $R_2$:
$$ \begin{pmatrix} x & x^2 \\ x^2 & x \end{pmatrix} \to \begin{pmatrix} x & x^2 \\ 0 & x - x^3 \end{pmatrix} \to \begin{pmatrix} x & 0 \\ 0 & x^3 - x \end{pmatrix} . $$
Kiểm tra: $\Delta_1 = x$ và $\Delta_2 = \det A = x^4 - x^2$, nên $d_2 = x^3 - x = x(x - 1)(x + 1)$.
:::

::: check chk:pidm-by-hand
1. Tìm dạng chuẩn Smith của $\operatorname{diag}(4, 6)$ và các ma trận $P$ và $Q$.
2. Dùng các định thức con để tìm dạng chuẩn Smith của $\begin{pmatrix} 2 & 4 & 4 \\ 2 & 6 & 8 \end{pmatrix}$.
3. Tìm dạng chuẩn Smith của $\begin{pmatrix} x - 1 & 0 \\ 0 & (x - 1)^2 \end{pmatrix}$ trên $\mathbb{Q}[x]$. Ma trận này đã có dạng Smith chưa?
:::

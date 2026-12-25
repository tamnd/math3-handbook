---
title: Sự tồn tại của dạng Jordan
source: content/A2-advanced-linear-algebra/06-jordan-form/04-jor-existence.md
source_hash: "3ee81021"
translator: agent
reviewed_by: ""
---

Một xích của $N = T - \lambda$ là một danh sách $v_1, \dots, v_k$ với $N v_1 = 0$ và $N v_j = v_{j-1}$ với $j \geq 2$. Viết theo $T$, điều này thành
$$ T v_1 = \lambda v_1, \qquad T v_j = \lambda v_j + v_{j-1} \quad (2 \leq j \leq k). $$
Vậy trên bao tuyến tính của xích, ma trận của $T$ có $\lambda$ trên đường chéo và các số một ngay phía trên đường chéo. Những ma trận này là các mảnh ghép của dạng Jordan.

::: definition def:jor-block (Khối Jordan)
Cho $\lambda$ thuộc $F$ và $k \geq 1$. **Khối Jordan** $J_k(\lambda)$ là ma trận cỡ $k \times k$ có $\lambda$ ở mỗi phần tử trên đường chéo, $1$ ở mỗi phần tử $(i, i+1)$, và $0$ ở mọi chỗ khác:
$$ J_k(\lambda) = \begin{bmatrix} \lambda & 1 & & \\ & \lambda & \ddots & \\ & & \ddots & 1 \\ & & & \lambda \end{bmatrix} = \lambda I_k + N_k. $$
Ở đây $N_k = J_k(0)$ là phép dịch lũy linh, với $N_k e_1 = 0$ và $N_k e_j = e_{j-1}$.
:::

::: lean def:jor-block
:::

Với $k = 1$ khối là ma trận cỡ $1 \times 1$ $[\lambda]$. Khối $J_k(\lambda)$ có một trị riêng duy nhất là $\lambda$, đa thức đặc trưng và đa thức tối tiểu của nó đều là $(x - \lambda)^k$, và không gian riêng của nó là đường thẳng của $e_1$. Vậy một khối với $k \geq 2$ không chéo hóa được.

::: definition def:jor-form (Ma trận Jordan, dạng Jordan)
Một **ma trận Jordan** là một ma trận chéo khối
$$ J = \begin{bmatrix} J_{k_1}(\lambda_1) & & \\ & \ddots & \\ & & J_{k_s}(\lambda_s) \end{bmatrix} = J_{k_1}(\lambda_1) \oplus \cdots \oplus J_{k_s}(\lambda_s), $$
trong đó các $\lambda_i$ không nhất thiết phân biệt. Một **dạng Jordan** của một toán tử $T$ là một ma trận Jordan là ma trận của $T$ trong một cơ sở nào đó của $V$. Một cơ sở như vậy là một cơ sở Jordan của $T$. Một dạng Jordan của một ma trận vuông $A$ là một ma trận Jordan đồng dạng với $A$.
:::

::: lean def:jor-form
:::

@fig:jor-block-shape cho thấy khuôn mẫu này. Các phần tử duy nhất ngoài đường chéo là các số một ngay phía trên đường chéo, và chúng dừng lại ở mỗi ranh giới giữa hai khối.

::: figure fig:jor-block-shape {fig=a2-jor-block-shape width=0.65}
Ma trận Jordan $J_3(2) \oplus J_1(2) \oplus J_2(-1) \oplus J_1(-1)$. Đường chéo chứa các trị riêng. Mỗi ô vuông tô màu là một khối, và bên trong một khối các phần tử ngay phía trên đường chéo bằng $1$. Mọi phần tử khác bằng $0$.
:::

::: theorem thm:jor-existence (Sự tồn tại của dạng Jordan)
Cho $T$ là một toán tử trên một không gian hữu hạn chiều $V \neq \{0\}$ trên $F$, và giả sử $\chi_T$ tách thành các nhân tử bậc nhất trên $F$. Khi đó $T$ có một dạng Jordan. Trong mọi dạng Jordan của $T$:

1. các phần tử trên đường chéo là các trị riêng của $T$, và mỗi $\lambda$ xuất hiện số lần bằng bội đại số của nó;
2. số khối có trị riêng $\lambda$ là bội hình học của $\lambda$;
3. cỡ của khối lớn nhất có trị riêng $\lambda$ là số mũ của $x - \lambda$ trong $m_T$.
:::

::: proof
Theo @thm:jor-decomposition, $V = G_{\lambda_1} \oplus \dots \oplus G_{\lambda_k}$, và mỗi $G_{\lambda_i}$ bất biến. Trên $G_{\lambda_i}$ toán tử $N_i = T - \lambda_i$ lũy linh (@prop:jor-generalized-invariant), nên $G_{\lambda_i}$ có một cơ sở xích cho $N_i$ (@thm:jor-nilpotent-structure). Trong cơ sở này, ma trận của $N_i$ là tổng trực tiếp của các phép dịch $N_{k}$, nên ma trận của $T|_{G_{\lambda_i}} = \lambda_i + N_i$ là tổng trực tiếp của các khối $J_k(\lambda_i)$. Hợp của các cơ sở này là một cơ sở của $V$, và trong đó ma trận của $T$ là một ma trận Jordan.

Bây giờ cho $J = J_{k_1}(\mu_1) \oplus \dots \oplus J_{k_s}(\mu_s)$ là một dạng Jordan bất kỳ của $T$. Nó là ma trận tam giác trên, nên $\chi_T = \chi_J = \prod_j (x - \mu_j)^{k_j}$, và suy ra phần 1. Với phần 2, $J - \lambda I$ là chéo khối, với các khối $J_{k_j}(\mu_j - \lambda)$. Một khối với $\mu_j \neq \lambda$ thì khả nghịch, và một khối với $\mu_j = \lambda$ là phép dịch $N_{k_j}$, có hạt nhân số chiều $1$. Vậy $\dim \ker (J - \lambda I)$ là số khối có trị riêng $\lambda$. Với phần 3, một đa thức $p$ triệt tiêu $J$ đúng khi nó triệt tiêu mọi khối. Đa thức tối tiểu của $J_k(\mu)$ là $(x - \mu)^k$, nên $p$ triệt tiêu $J$ đúng khi mỗi $(x - \mu_j)^{k_j}$ chia hết $p$. Đa thức chuẩn hóa $p$ bậc nhỏ nhất có tính chất này có, với mỗi $\lambda$, số mũ bằng cỡ của khối lớn nhất có trị riêng $\lambda$.
:::

::: lean thm:jor-existence
:::

::: example ex:jor-existence (Hai dạng Jordan)
Với $A$ của @ex:jor-four, cơ sở xích của @ex:jor-chains là một cơ sở Jordan. Với $S = [\, s_1 \mid s_2 \mid s_3 \mid s_4 \,]$, trong đó $s_1 = (1, 0, 1, 2)$, $s_2 = (0, -1, 0, -1)$, $s_3 = e_1$ và $s_4 = e_4$,
$$ S^{-1} A S = J_3(2) \oplus J_1(2) = \begin{bmatrix} 2 & 1 & 0 & 0 \\ 0 & 2 & 1 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 2 \end{bmatrix}. $$
Trị riêng $2$ có bội đại số $4$, bội hình học $2$ (hai khối), và số mũ $3$ trong $m_A$ (khối lớn nhất). Với $B$ của @ex:jor-three, xích $(1, 0, 1), e_2$ của $B - 3I$ và vectơ riêng $e_3$ cho $J_2(3) \oplus J_1(2)$.
:::

Định lý đọc ra $\chi_T$ và $m_T$ từ một dạng Jordan. Nó cũng cho lại phép kiểm tra tính chéo hóa được của Chương 5: $T$ chéo hóa được đúng khi mọi khối có cỡ $1$, tức là khi $m_T$ không có nghiệm lặp (@thm:minp-diagonalizable). Trên $\mathbb{C}$ mọi đa thức đặc trưng đều tách thành các nhân tử bậc nhất, nên ta có dạng mà phần lớn các sách phát biểu.

::: corollary cor:jor-complex (Mọi ma trận phức đều có dạng Jordan)
Mọi ma trận phức vuông $A$ đều đồng dạng với một ma trận Jordan: $A = S J S^{-1}$ với một ma trận phức khả nghịch $S$ và một ma trận Jordan $J$.
:::

::: lean cor:jor-complex
:::

Cơ sở Jordan còn xa mới là duy nhất. Trong @ex:jor-chains ta có thể thay $e_1$ bằng $e_1 + e_4$, hoặc bằng $2 e_1$, và được một xích khác có độ dài $3$. Thứ tự các khối cũng tùy ý. Mục 6.5 chứng minh rằng bản thân các khối không thay đổi: không kể thứ tự, chúng chỉ phụ thuộc vào $T$.

::: pitfall pit:jor-ones-position (Số một ở trên hay ở dưới)
Cuốn sách này đặt các số một của $J_k(\lambda)$ ở phía trên đường chéo. Một số sách đặt chúng ở phía dưới. Hai quy ước khác nhau bởi việc đảo ngược cơ sở: nếu $P$ đảo ngược thứ tự của $e_1, \dots, e_k$, thì $P^{-1} J_k(\lambda) P$ có các số một ở phía dưới đường chéo. Một định lý theo quy ước này vẫn đúng theo quy ước kia sau phép đổi cơ sở này.
:::

::: check chk:jor-existence
Hãy viết một ma trận Jordan với $\chi = (x - 1)^3 (x + 2)^2$, $m = (x - 1)^2 (x + 2)$. Nó có duy nhất không, nếu không kể thứ tự các khối?
:::

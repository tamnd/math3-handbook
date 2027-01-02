---
title: "Chiều của βX"
source: content/G27-dimension-and-continua/04-covering-dimension/04-covd-beta.md
source_hash: "9db2a58e"
translator: agent
reviewed_by: ""
---

Với một không gian chuẩn tắc $X$, các bao đóng trong $\beta X$ giữ nguyên các giao rỗng của hữu hạn tập đóng. Do đó các phủ đóng hữu hạn của $X$ và của $\beta X$ tương ứng với nhau, và hai không gian có cùng chiều.

Cho $X$ chuẩn tắc. Theo bổ đề Urysohn, $X$ là một không gian Tychonoff, nên nó có một compact hóa Stone-Čech $\beta X$. Không gian $\beta X$ là Hausdorff compact, nên nó chuẩn tắc (@thm:sax-compact-normal), và $\dim \beta X$ được định nghĩa. Dấu gạch ngang trên chỉ bao đóng trong $\beta X$.

Với các tập đóng $A_1, \dots, A_k$ của $X$, phần 4 của @thm:stch-c-star và quy nạp theo $k$ cho
$$ \overline{A_1 \cap \dots \cap A_k} = \overline{A_1} \cap \dots \cap \overline{A_k} , $$
vì $A_1 \cap \dots \cap A_{k-1}$ lại là một tập đóng trong $X$. Đặc biệt, các tập đóng của $X$ có giao rỗng thì có các bao đóng với giao rỗng.

::: proposition prop:covd-beta (Chiều của $\beta X$) {lean="none: Mathlib has stoneCechExtend but no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Với mỗi không gian chuẩn tắc $X$, ta có $\dim \beta X = \dim X$.
:::

::: proof
Trước hết, $\dim X \le \dim \beta X$. Cho $\dim \beta X \le n$, và cho $(U_1, \dots, U_k)$ là một phủ mở hữu hạn của $X$. Các tập đóng $F_i = X \setminus U_i$ có giao rỗng, nên $\overline{F_1} \cap \dots \cap \overline{F_k} = \varnothing$. Do đó các tập mở $U^*_i = \beta X \setminus \overline{F_i}$ phủ $\beta X$. Ngoài ra $U^*_i \cap X \subseteq U_i$, vì một điểm của $X \setminus U_i = F_i$ nằm trong $\overline{F_i}$. Cho $\mathcal{W}$ là một phủ mịn hơn mở hữu hạn của $(U^*_i)$ có cấp không quá $n$. Các tập $W \cap X$ với $W \in \mathcal{W}$ tạo thành một phủ mịn hơn mở hữu hạn của $(U_i)$, và cấp của chúng không quá $\operatorname{ord}(\mathcal{W}) \le n$. Vậy $\dim X \le n$.

Tiếp theo, $\dim \beta X \le \dim X$. Cho $\dim X \le n$, và cho $(W_1, \dots, W_k)$ là một phủ mở hữu hạn của $\beta X$. Theo @lem:ury-shrinking trong $\beta X$, có một phủ mở $(V_i)$ của $\beta X$ với $\overline{V_i} \subseteq W_i$. Các tập $V_i \cap X$ tạo thành một phủ mở hữu hạn của $X$. Theo phần 4 của @lem:covd-shrink-order, phủ này có một phủ co đóng $(E_i)$ trong $X$ có cấp không quá $n$. Khi đó:

1. $\overline{E_i} \subseteq \overline{V_i} \subseteq W_i$;
2. các tập $\overline{E_i}$ phủ $\beta X$, vì hợp của chúng là bao đóng của $E_1 \cup \dots \cup E_k = X$, và $X$ trù mật trong $\beta X$;
3. nếu $\lvert T \rvert = n + 2$ thì $\bigcap_{i \in T} E_i = \varnothing$, nên $\bigcap_{i \in T} \overline{E_i} = \varnothing$.

Vậy $(\overline{E_i})$ là một phủ mịn hơn đóng hữu hạn của $(W_i)$ có cấp không quá $n$, và phần 5 của @lem:covd-shrink-order cho $\dim \beta X \le n$.
:::

Phép co phủ đầu tiên trong nửa sau của chứng minh là cần thiết. Bao đóng của một tập $E_i \subseteq W_i \cap X$ có thể ra khỏi $W_i$; bao đóng của một tập con của $V_i$ thì không thể ra khỏi $\overline{V_i}$.

::: example ex:covd-beta-n (Các không gian βℕ và βℝ)
Không gian rời rạc $\mathbb{N}$ có chiều $0$: mỗi phủ mở có phủ mịn hơn gồm các tập mở $\{ m \}$, với cấp $0$. Vậy $\dim \beta \mathbb{N} = 0$. Không gian này có $2^{\mathfrak{c}}$ điểm và không mêtric hóa được (Chương 3). Tương tự, $\dim \beta \mathbb{R} = \dim \mathbb{R} = 1$ theo @ex:covd-line.
:::

Ngoài định nghĩa của $\dim X$ và phủ co đóng trong $X$, tính chuẩn tắc còn được dùng qua phần 4 của @thm:stch-c-star. Mệnh đề chỉ ra rằng một lý thuyết về $\dim$ cho các không gian chuẩn tắc đưa nhiều câu hỏi về các không gian Hausdorff compact.

::: check chk:covd-beta
1. Cho $U, V$ là các tập mở của một không gian chuẩn tắc $X$ với $U \cup V = X$. Vì sao các tập mở $\beta X \setminus \overline{X \setminus U}$ và $\beta X \setminus \overline{X \setminus V}$ phủ $\beta X$?
2. Cho $X = (0, 1)$ và $E = (0, \tfrac12]$. Tập $E$ có đóng trong $X$ không? Bao đóng của $E$ trong $\beta X$ có bằng $E$ không?
:::

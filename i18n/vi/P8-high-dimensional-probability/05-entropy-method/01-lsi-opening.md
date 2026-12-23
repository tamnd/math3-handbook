---
title: "Mỗi lần một tọa độ"
source: content/P8-high-dimensional-probability/05-entropy-method/01-lsi-opening.md
source_hash: "236a3752"
translator: agent
reviewed_by: ""
---

Cho $f$ là một hàm thực đo được trên tích $S_1 \times \cdots \times S_n$. Ta cố định mọi tọa độ của $X$ trừ $X_i$. Kỳ vọng và phương sai của $f(X)$ chỉ lấy theo $X_i$ được viết là $\mathbb{E}^{(i)} f(X)$ và $\operatorname{Var}^{(i)} f(X)$. Đó là các hàm của những tọa độ còn lại. Gọi $X^{(i)}$ là vectơ $X$ trong đó $X_i$ được thay bằng một bản sao độc lập.

Trong @fig:lsi-opening, hàm được xét là $\lvert \varepsilon_1 + \varepsilon_2 + \varepsilon_3 \rvert$ trên hình lập phương $\{-1, 1\}^3$. Kỳ vọng theo một hướng là trung bình của các giá trị tại hai đầu của một cạnh.

::: figure fig:lsi-opening {fig=p8-lsi-opening width=0.95 panels=2}
Hàm $\lvert \varepsilon_1 + \varepsilon_2 + \varepsilon_3 \rvert$ trên hình lập phương. Bên trái: các giá trị của hàm tại các đỉnh. Bên phải: các kỳ vọng theo một tọa độ, ghi ở giữa mỗi cạnh. Trên các cạnh đậm, hai giá trị khác nhau, và phương sai theo tọa độ đó bằng $1$. Trên các cạnh mảnh, phương sai này bằng $0$.
:::

::: theorem thm:lsi-efron-stein (Bất đẳng thức Efron-Stein) {lean="none: dự định cho hai biến; dạng tổng quát không có trong Mathlib"}
Cho $Z = f(X)$ là biến bình phương khả tích. Khi đó
$$ \operatorname{Var} Z \le \sum_{i=1}^n \mathbb{E} \operatorname{Var}^{(i)} Z = \frac12 \sum_{i=1}^n \mathbb{E} \big( f(X) - f(X^{(i)}) \big)^2 . $$ {#eq:lsi-efron-stein}
Nếu với mỗi $i$, $Z_i$ là một hàm bình phương khả tích của các tọa độ $X_j$ với $j \ne i$, thì ta cũng có
$$ \operatorname{Var} Z \le \sum_{i=1}^n \mathbb{E} ( Z - Z_i )^2 . $$ {#eq:lsi-leave-out}
:::

Trong chứng minh của **bất đẳng thức Efron-Stein** này, ta lần lượt biết thêm từng tọa độ.

::: proof
Gọi $\mathbb{E}_k$ là kỳ vọng theo $X_{k+1}, \ldots, X_n$, với $X_1, \ldots, X_k$ cố định. Vậy $\mathbb{E}_n Z = Z$ và $\mathbb{E}_0 Z = \mathbb{E}Z$. Đặt $D_k = \mathbb{E}_k Z - \mathbb{E}_{k-1} Z$. Khi đó $Z - \mathbb{E}Z = D_1 + \cdots + D_n$. Kỳ vọng của $D_k$ theo $X_k$ bằng $0$, và $D_j$ không chứa $X_k$ nếu $j < k$. Vậy $\mathbb{E} D_j D_k = 0$ với $j < k$, và $\operatorname{Var} Z = \sum \mathbb{E} D_k^2$.

Theo định lý Fubini, $\mathbb{E}_{k-1} Z = \mathbb{E}_k \mathbb{E}^{(k)} Z$, nên $D_k = \mathbb{E}_k ( Z - \mathbb{E}^{(k)} Z )$. Bình phương của kỳ vọng không vượt quá kỳ vọng của bình phương. Do đó
$$ \mathbb{E} D_k^2 \le \mathbb{E} \big( Z - \mathbb{E}^{(k)} Z \big)^2 = \mathbb{E} \operatorname{Var}^{(k)} Z , $$
và đây là bất đẳng thức trong @eq:lsi-efron-stein. Với $U$ và $U'$ độc lập có cùng phân phối, ta có $\operatorname{Var} U = \frac12 \mathbb{E} (U - U')^2$. Áp dụng điều này khi các $X_j$ với $j \ne i$ cố định, ta được đẳng thức. Cuối cùng, $\operatorname{Var}^{(i)} Z \le \mathbb{E}^{(i)} (Z - z)^2$ với mỗi số $z$. Lấy $z = Z_i$, ta được @eq:lsi-leave-out.
:::

Trong @fig:lsi-opening, phương sai là $\frac34$ còn tổng là $\frac32$. Với một tổng $u_1(X_1) + \cdots + u_n(X_n)$, hai vế bằng nhau (@exr:lsi-sum).

::: example ex:lsi-eigenvalue (Giá trị riêng lớn nhất)
Cho $R$ là một ma trận đối xứng ngẫu nhiên. Các phần tử $r_{ij}$ với $i \le j$ độc lập và nhận giá trị trong $[-K, K]$. Gọi $Z = \lambda_1(R)$ là giá trị riêng lớn nhất, tức là giá trị lớn nhất của $v^{\mathsf T} R v$ theo các vectơ đơn vị $v$ (@thm:spectral-real). Thay $r_{ij}$ bằng một bản sao độc lập $r_{ij}'$, gọi ma trận mới là $R'$, và đặt $Z' = \lambda_1(R')$. Nếu $v$ là một vectơ riêng đơn vị ứng với $\lambda_1(R)$ thì
$$ \lambda_1(R) - \lambda_1(R') \le v^{\mathsf T} (R - R') v = \begin{cases} 2 (r_{ij} - r_{ij}') v_i v_j & (i < j) , \\ (r_{ii} - r_{ii}') v_i^2 & (i = j) . \end{cases} $$
Do tính đối xứng, $\frac12 \mathbb{E} (Z - Z')^2 = \mathbb{E} \big( (Z - Z')^+ \big)^2$, trong đó $a^+ = \max(a, 0)$. Vì $\lvert r_{ij} - r_{ij}' \rvert \le 2K$, với mỗi $R$ tổng của các số $\big( (Z - Z')^+ \big)^2$ lấy theo $i \le j$ không vượt quá
$$ \sum_{i < j} 16 K^2 v_i^2 v_j^2 + \sum_i 4K^2 v_i^4 \le 8K^2 \Big( \sum_i v_i^2 \Big)^2 = 8K^2 . $$
Lấy kỳ vọng. Theo @eq:lsi-efron-stein, $\operatorname{Var} \lambda_1(R) \le 8K^2$ với các ma trận có kích thước bất kỳ.
:::

Bây giờ lấy $n$ điểm độc lập có phân phối đều trong hình vuông đơn vị. Một xích tăng là một tập gồm các điểm này sao cho trong hai điểm bất kỳ của tập, có một điểm mà cả hai tọa độ đều lớn hơn. Gọi $L_n$ là số điểm lớn nhất của một xích tăng, và gọi $Z_i$ là số này khi bỏ điểm thứ $i$. Khi đó $L_n - Z_i$ bằng $0$ hoặc $1$. Lấy một xích dài nhất và giữ nó cố định. Hiệu này chỉ có thể bằng $1$ khi điểm thứ $i$ thuộc xích đó. Vậy
$$ \sum_{i=1}^n (L_n - Z_i) \le L_n , \qquad \operatorname{Var} L_n \le \sum_{i=1}^n \mathbb{E} (L_n - Z_i)^2 \le \mathbb{E} L_n . $$ {#eq:lsi-chain}
Với $n = 10^4$, trung bình của $L_n$ trong $2000$ mẫu là $192$. Vậy độ lệch chuẩn không vượt quá khoảng $14$, còn trong các mẫu nó là $4.0$.

Một cận cho phương sai chỉ cho $\mathbb{P}(\lvert Z - \mathbb{E}Z \rvert \ge t) \le t^{-2} \operatorname{Var} Z$. Để có các đuôi giảm theo hàm mũ, ta cần một cận cho $\mathbb{E} e^{\lambda Z}$. Có đại lượng nào cộng được theo các tọa độ như phương sai và kiểm soát được $\mathbb{E} e^{\lambda Z}$ không?

::: check chk:lsi-opening
1. Cho $f(X) = X_1 X_2$ với $X_1$, $X_2$ là các dấu ngẫu nhiên độc lập. Hãy tính hai vế của @eq:lsi-efron-stein.
2. Vì sao điểm thứ $i$ có thể thuộc một xích dài nhất mặc dù $L_n - Z_i = 0$?
:::

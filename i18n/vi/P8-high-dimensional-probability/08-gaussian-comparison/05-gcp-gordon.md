---
title: "Bất đẳng thức Gordon"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/05-gcp-gordon.md
source_hash: "efbc2189"
translator: agent
reviewed_by: ""
---

Giá trị kỳ dị nhỏ nhất của một ma trận là giá trị nhỏ nhất theo $x$ của giá trị lớn nhất theo $y$ (Mục 8.6). Vì vậy, ta cũng muốn so sánh những số như thế. Cho $X = (X_{ij})$ là một bảng các biến ngẫu nhiên có $m$ hàng và $n$ cột, và giả sử toàn bộ các biến này tạo thành một vectơ Gauss quy tâm trong $\mathbb{R}^{mn}$. Trong mỗi hàng ta lấy giá trị lớn nhất, rồi lấy giá trị nhỏ nhất theo các hàng. Số $\min_i \max_j X_{ij}$ tăng khi các phần tử trong cùng một hàng rời xa nhau, và giảm khi các hàng rời xa nhau. **Bất đẳng thức Gordon** phát biểu điều này một cách chính xác.

::: theorem thm:gcp-gordon (Bất đẳng thức Gordon) {lean="none: không có trong Mathlib"}
Cho $X$ và $Y$ là các bảng Gauss quy tâm có $m$ hàng và $n$ cột sao cho với mọi $i, k \le m$ và $j, l \le n$

1. $\mathbb{E} X_{ij}^2 = \mathbb{E} Y_{ij}^2$;
2. $\lVert X_{ij} - X_{il} \rVert_{L^2} \le \lVert Y_{ij} - Y_{il} \rVert_{L^2}$ trong cùng một hàng;
3. $\lVert X_{ij} - X_{kl} \rVert_{L^2} \ge \lVert Y_{ij} - Y_{kl} \rVert_{L^2}$ với hai hàng $i \ne k$.

Khi đó $\min_i \max_j X_{ij}$ không vượt quá $\min_i \max_j Y_{ij}$ theo phân phối, và
$$ \mathbb{E} \min_i \max_j X_{ij} \le \mathbb{E} \min_i \max_j Y_{ij} . $$ {#eq:gcp-gordon}
:::

::: proof
Ta có thể lấy $X$ và $Y$ độc lập. Cố định $\tau \in \mathbb{R}$, lấy $\chi$ là hàm trong chứng minh của @thm:gcp-slepian, và đặt $\chi_r(s) = \chi(r(s - \tau))$ với $r > 0$. Với một bảng số $x$, đặt
$$ q_i(x) = 1 - \prod_{j=1}^n \chi_r(x_{ij}) , \qquad f(x) = \prod_{i=1}^m q_i(x) . $$
Khi đó $0 \le q_i \le 1$, và $f$ cùng các đạo hàm cấp $1$ và cấp $2$ của $f$ bị chặn. Vì $\chi_r \ge 0$ và $\chi_r' \le 0$, mỗi $\partial_{ij} q_i$ đều không âm, trong đó $\partial_{ij}$ là đạo hàm theo $x_{ij}$. Dấu của các đạo hàm cấp $2$ như sau:

- Trong cùng một hàng, với $j \ne l$, đạo hàm $\partial_{ij} \partial_{il} q_i = - \chi_r'(x_{ij}) \, \chi_r'(x_{il}) \prod_{h \ne j, l} \chi_r(x_{ih})$ không dương. Các nhân tử khác của $f$ không âm, nên $\partial_{ij} \partial_{il} f \le 0$.
- Với hai hàng $i \ne k$, đạo hàm $\partial_{ij} \partial_{kl} f$ là tích của $\partial_{ij} q_i \ge 0$, $\partial_{kl} q_k \ge 0$ và các $q_h \ge 0$ còn lại. Vậy đạo hàm này không âm.

Vì các phương sai bằng nhau, các giả thiết 2 và 3 có nghĩa là $\mathbb{E} X_{ij} X_{il} \ge \mathbb{E} Y_{ij} Y_{il}$, và $\mathbb{E} X_{ij} X_{kl} \le \mathbb{E} Y_{ij} Y_{kl}$ với $i \ne k$. Vậy mỗi số hạng của tổng trong @eq:gcp-interpolation không dương, và các số hạng trong đó một phần tử của bảng xuất hiện hai lần thì bằng $0$. Do đó $\mathbb{E} f(X) \le \mathbb{E} f(Y)$.

Khi $r \to \infty$, tích $\prod_j \chi_r(x_{ij})$ tiến tới $1$ nếu $\max_j x_{ij} \le \tau$, và tiến tới $0$ nếu không. Vậy $f$ tiến tới hàm chỉ của $\{ \min_i \max_j x_{ij} > \tau \}$, và định lý hội tụ bị trội cho
$$ \mathbb{P}\big( \min_i \max_j X_{ij} > \tau \big) \le \mathbb{P}\big( \min_i \max_j Y_{ij} > \tau \big) . $$ {#eq:gcp-gordon-law}
Các kỳ vọng tồn tại, vì giá trị tuyệt đối của vế trái và của vế phải trong @eq:gcp-gordon lần lượt không vượt quá tổng của mọi $\mathbb{E} \lvert X_{ij} \rvert$ và tổng của mọi $\mathbb{E} \lvert Y_{ij} \rvert$.
:::

Với một bảng chỉ có một hàng, giả thiết 3 không đặt ra điều kiện nào, và khi đó định lý là khẳng định của @thm:gcp-slepian về phân phối của giá trị lớn nhất. Với một bảng chỉ có một cột, giả thiết 2 không đặt ra điều kiện thực sự nào. Khi đó giá trị nhỏ nhất càng nhỏ khi các biến càng xa nhau, và đây là bất đẳng thức Slepian cho $-X$ và $-Y$.

::: example ex:gcp-table (Ba bảng có hai hàng và hai cột)
Cho $g_1, \ldots, g_4$ là các biến Gauss chuẩn tắc độc lập. Xét các bảng
$$ X = \begin{pmatrix} g_1 & g_1 \\ g_2 & g_2 \end{pmatrix} , \qquad Y = \begin{pmatrix} g_1 & g_2 \\ g_3 & g_4 \end{pmatrix} , \qquad W = \begin{pmatrix} g_1 & g_2 \\ g_1 & g_2 \end{pmatrix} . $$
Từ $X$ đến $Y$, các phần tử trong cùng một hàng rời xa nhau, còn giữa các hàng không có gì thay đổi. Vậy $X$ và $Y$ thỏa mãn các giả thiết. Từ $Y$ đến $W$, các phần tử trong cùng một cột tiến lại gần nhau, nên $Y$ và $W$ cũng thỏa mãn các giả thiết. Kỳ vọng của $\min_i \max_j$ là $\mathbb{E} \min(g_1, g_2) = -0.564$ với $X$, là $0.099$ với $Y$ theo một phép tính tích phân bằng số, và là $\mathbb{E} \max(g_1, g_2) = 0.564$ với $W$.
:::

::: pitfall pit:gcp-rows (Chiều của các giả thiết)
Chiều của bất đẳng thức trong giả thiết 3 ngược với chiều trong giả thiết 2. Nếu mọi khoảng cách của $X$ không vượt quá khoảng cách tương ứng của $Y$ thì ta không kết luận được gì về giá trị nhỏ nhất của các giá trị lớn nhất. Trong @ex:gcp-table, mọi khoảng cách của $X$ và của $W$ không vượt quá khoảng cách tương ứng của $Y$. Nhưng số ứng với $X$ nhỏ hơn số ứng với $Y$, còn số ứng với $W$ thì lớn hơn.
:::

::: check chk:gcp-gordon
1. Áp dụng @thm:gcp-gordon cho các bảng $-X$ và $-Y$, ta được gì cho $\mathbb{E} \max_i \min_j X_{ij}$?
2. Các bảng chỉ có một phần tử luôn thỏa mãn các giả thiết 2 và 3. Hãy chứng tỏ rằng @eq:gcp-gordon-law không đúng với các bảng này nếu các phương sai khác nhau.
:::

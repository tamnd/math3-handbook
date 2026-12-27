---
title: "Xấp xỉ suy biến tốt nhất"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/03-hske-schmidt.md
source_hash: "67a091c1"
translator: agent
reviewed_by: ""
---

Một nhân suy biến là một tổng hữu hạn các tích, $h(x, y) = \sum_{j=1}^N a_j(x) \overline{b_j(y)}$ với $a_j \in L^2(J)$ và $b_j \in L^2(I)$. Toán tử $H f = \sum_j \langle b_j, f \rangle a_j$ của nó có hạng không vượt quá $N$. Ngược lại, một toán tử bị chặn $H$ có hạng không vượt quá $N$ có một nhân như vậy: lấy một cơ sở trực chuẩn $a_1, \dots, a_r$ của ảnh của $H$, và lấy $b_j = H^* a_j$. Ta nói rằng $h$ có hạng không vượt quá $N$. Với một nhân suy biến, một phương trình tích phân trở thành một hệ gồm $N$ phương trình tuyến tính, như trong @prop:fdet-degenerate. Vậy ta muốn biết các nhân như thế có thể đến gần $k$ đến mức nào.

Tổng của $N$ số hạng đầu trong khai triển theo giá trị kỳ dị là một ứng cử viên. Năm 1907, Erhard Schmidt đã chứng minh rằng không có xấp xỉ nào tốt hơn.

::: theorem thm:hske-schmidt (Định lý xấp xỉ Schmidt) {lean="none: thư viện không có khai triển Schmidt của một toán tử compact"}
Cho $k \in L^2(J \times I)$ có khai triển theo giá trị kỳ dị @eq:hske-expansion, và cho $N \ge 0$. Với mỗi nhân suy biến $h$ có hạng không vượt quá $N$,
$$ \lVert k - h \rVert_{L^2(J \times I)} \ge \Big( \sum_{n > N} s_n^2 \Big)^{1/2} , $$ {#eq:hske-best-error}
và $k_N = \sum_{n \le N} s_n \tilde e_n \overline{e_n}$ cho dấu bằng. Nếu $N \ge 1$ và $s_N > s_{N+1}$, thì $k_N$ là nhân duy nhất cho dấu bằng. Ở đây $s_n = 0$ nếu $K$ có ít hơn $n$ giá trị kỳ dị.
:::

::: proof
Ý tưởng: ta chiếu lên ảnh của $h$, và so sánh xem phép chiếu giữ lại được bao nhiêu phần của mỗi $\tilde e_n$.

Với $k_N$, dấu bằng là một phần của @eq:hske-expansion. Gọi $H$ là toán tử với nhân $h$, gọi $M \subset L^2(J)$ là một không gian con có số chiều $N$ chứa ảnh của $H$, và gọi $P$ là phép chiếu trực giao lên $M$. Ta bổ sung vào $(e_n)$ một cơ sở trực chuẩn $(z_m)$ của hạt nhân của $K$ để được một hệ trực chuẩn đầy đủ của $L^2(I)$. Với mỗi vectơ $v$ của hệ này, $\lVert (K - H) v \rVert \ge \lVert (I - P)(K - H) v \rVert = \lVert (I - P) K v \rVert$, vì $(I - P) H = 0$. Tổng của các bình phương là
$$ \lVert k - h \rVert^2 = \lVert K - H \rVert_{\mathrm{HS}}^2 \ge \sum_n \lVert (I - P) K e_n \rVert^2 = \sum_n s_n^2 \big( 1 - \lVert P \tilde e_n \rVert^2 \big) . $$ {#eq:hske-projected}
Đặt $t_n = \lVert P \tilde e_n \rVert^2$. Khi đó $0 \le t_n \le 1$. Nếu $\varphi_1, \dots, \varphi_N$ là một cơ sở trực chuẩn của $M$, thì $t_n = \sum_j |\langle \tilde e_n, \varphi_j \rangle|^2$, và theo bất đẳng thức Bessel đối với mỗi $\varphi_j$, ta có $\sum_n t_n \le N$. Vậy $\sum_{n > N} t_n \le N - \sum_{n \le N} t_n = \sum_{n \le N} (1 - t_n)$, và
$$ \sum_n s_n^2 t_n \le \sum_{n \le N} s_n^2 t_n + s_{N+1}^2 \sum_{n \le N} (1 - t_n) = \sum_{n \le N} s_n^2 - \sum_{n \le N} \big( s_n^2 - s_{N+1}^2 \big) (1 - t_n) . $$
Tổng cuối cùng không âm. Cùng với @eq:hske-projected, ta được @eq:hske-best-error. Nếu dãy các giá trị kỳ dị kết thúc trước $N$, thì ta đặt $t_n = 1$ và $s_n = 0$ với các chỉ số $n \le N$ còn thiếu, và các dòng trên vẫn đúng.

Bây giờ cho $s_N > s_{N+1}$, và cho $h$ là một nhân cho dấu bằng. Khi đó $K$ có ít nhất $N$ giá trị kỳ dị, và $t_n = 1$ với mọi $n \le N$. Vậy $\tilde e_1, \dots, \tilde e_N$ thuộc $M$, và chúng sinh ra $M$. Ta cũng có $\lVert (K - H) v \rVert = \lVert (I - P)(K - H) v \rVert$ với mọi $v$ của hệ đầy đủ, nên $P (K - H) v = 0$. Do đó $H = PH = PK$, và đây là toán tử với nhân $k_N$.
:::

Nhân $k_N$ là **xấp xỉ suy biến tốt nhất** có hạng $N$. Nếu $s_N = s_{N+1} > 0$, thì có những nhân khác cũng tốt như vậy, vì ta có thể chọn $e_N$ theo nhiều cách.

::: example ex:hske-exp-rank (Nhân $e^{xy}$)
Trên $[0, 1]^2$, nhân $e^{xy}$ có các giá trị kỳ dị $1.35303$, $0.105983$, $0.00356075$, $0.0000763797$ và $1.2 \cdot 10^{-6}$. Một xấp xỉ suy biến khác đến từ chuỗi của hàm mũ: tổng $\sum_{n < N} \frac{(xy)^n}{n!}$ có hạng $N$. Bảng sau so sánh các sai số trong $L^2$ của hình vuông.

| $N$ | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| xấp xỉ tốt nhất | 0.10604 | 0.0035616 | 0.000076389 | 0.0000012129 |
| chuỗi của hàm mũ | 0.45402 | 0.12839 | 0.029218 | 0.0054986 |

Với hai tích, xấp xỉ tốt nhất có sai số nhỏ hơn chuỗi với bốn tích. Toán tử tự liên hợp và dương, vì $e^{xy} = \sum \frac{x^n y^n}{n!}$. Vậy $\tilde e_n = e_n$, và $k_2(x, y) = s_1 e_1(x) e_1(y) + s_2 e_2(x) e_2(y)$ với các giá trị

| $x$ | 0 | 0.25 | 0.5 | 0.75 | 1 |
| --- | --- | --- | --- | --- | --- |
| $e_1(x)$ | 0.7286 | 0.8379 | 0.9685 | 1.1249 | 1.3129 |
| $e_2(x)$ | -1.5819 | -1.0392 | -0.3188 | 0.6269 | 1.8579 |

Chẳng hạn, $k_2(1, 1) = 1.35303 \cdot 1.3129^2 + 0.105983 \cdot 1.8579^2 = 2.698$, còn $e = 2.718$. Góc này có sai số lớn nhất trên cả hình vuông, là $0.0201$. @fig:hske-rank vẽ các xấp xỉ trên đường chéo. Trên đường chéo, sai số là $\sum_{n > N} s_n e_n(x)^2$, một tổng các số hạng không âm.
:::

::: figure fig:hske-rank {fig=n24-hske-rank width=1.0}
(a) Nhân $k = e^{xy}$ trên đường chéo $x = y$ (nét đậm), và các xấp xỉ suy biến tốt nhất có hạng 1 và hạng 2 của nó. (b) Các sai số trên đường chéo ứng với các hạng 1, 2 và 3. Sai số thứ hai được nhân với 20 và sai số thứ ba được nhân với 600.
:::

## Vẫn các số ấy trong chuẩn toán tử

Với các toán tử, ta thường cần sai số theo chuẩn toán tử. Theo chuẩn này, tổng của $N$ số hạng đầu cũng là tốt nhất, và nhờ đó ta mô tả được $s_n$ mà không cần $K^* K$. Đây là công cụ của các mục tiếp theo.

::: definition def:hske-approximation-number (Số xấp xỉ) {lean="none: thư viện không có số xấp xỉ"}
Cho $T \colon H_1 \to H_2$ là một toán tử bị chặn giữa hai không gian Hilbert, và cho $n \ge 1$. Ta định nghĩa **số xấp xỉ của một toán tử** như sau: số xấp xỉ thứ $n$ của $T$ là
$$ a_n(T) = \inf \{ \lVert T - F \rVert : F \in B(H_1, H_2), \ \operatorname{rank} F < n \} . $$
:::

::: lemma lem:hske-approximation-numbers (Các giá trị kỳ dị là các số xấp xỉ) {lean="none: thư viện chỉ có giá trị kỳ dị giữa các không gian có số chiều hữu hạn"}
Cho $A$, $B$ và $T$ là các toán tử compact giữa các không gian Hilbert, và cho $R$ và $Q$ là các toán tử bị chặn. Ta giả sử rằng các tổng và các tích dưới đây được xác định. Đặt $s_n(T) = 0$ nếu $T$ có ít hơn $n$ giá trị kỳ dị. Cho $m, n, N \ge 0$ là các số nguyên.

1. Ta có $s_{N+1}(T) = \min \{ \lVert T - F \rVert : \operatorname{rank} F \le N \}$, và tổng của $N$ số hạng đầu của khai triển Schmidt cho giá trị nhỏ nhất ấy.
2. Ta có $s_{m+n+1}(A + B) \le s_{m+1}(A) + s_{n+1}(B)$.
3. Ta có $s_{m+n+1}(AB) \le s_{m+1}(A) \, s_{n+1}(B)$.
4. Với $j \ge 1$, ta có $s_j(T^*) = s_j(T)$, $s_j(RTQ) \le \lVert R \rVert \, s_j(T) \, \lVert Q \rVert$ và $|s_j(A) - s_j(B)| \le \lVert A - B \rVert$.
:::

::: proof
*Phần 1.* Cho $T = \sum s_n \langle e_n, \cdot \rangle \tilde e_n$, và gọi $T_N$ là tổng của các số hạng với $n \le N$. Theo đẳng thức Parseval, $\lVert (T - T_N) x \rVert^2 = \sum_{n > N} s_n^2 |\langle e_n, x \rangle|^2 \le s_{N+1}^2 \lVert x \rVert^2$. Vậy $\lVert T - T_N \rVert \le s_{N+1}$. Bây giờ cho $\operatorname{rank} F \le N$. Nếu $s_{N+1} = 0$, thì không có gì phải chứng minh. Nếu $s_{N+1} > 0$, thì $F$ không là đơn ánh trên bao tuyến tính của $e_1, \dots, e_{N+1}$. Vậy có một vectơ đơn vị $x = \sum_{n \le N+1} c_n e_n$ với $F x = 0$, và
$$ \lVert T - F \rVert^2 \ge \lVert T x \rVert^2 = \sum_{n \le N+1} s_n^2 |c_n|^2 \ge s_{N+1}^2 . $$

*Phần 2.* Chọn $F$ có hạng không vượt quá $m$ với $\lVert A - F \rVert = s_{m+1}(A)$, và chọn $G$ có hạng không vượt quá $n$ với $\lVert B - G \rVert = s_{n+1}(B)$. Khi đó $F + G$ có hạng không vượt quá $m + n$, và $\lVert A + B - (F + G) \rVert \le s_{m+1}(A) + s_{n+1}(B)$.

*Phần 3.* Với cùng $F$ và $G$ ấy,
$$ (A - F)(B - G) = AB - \big( A G + F (B - G) \big) . $$
Toán tử trong ngoặc lớn có hạng không vượt quá $n + m$. Vậy $s_{m+n+1}(AB) \le \lVert A - F \rVert \lVert B - G \rVert$.

*Phần 4.* Toán tử liên hợp của một toán tử hạng hữu hạn có cùng hạng, và $\lVert T^* - F^* \rVert = \lVert T - F \rVert$. Nếu $\operatorname{rank} F < j$, thì $\operatorname{rank} RFQ < j$ và $\lVert RTQ - RFQ \rVert \le \lVert R \rVert \lVert T - F \rVert \lVert Q \rVert$. Nếu $\operatorname{rank} F < j$ và $\lVert B - F \rVert = s_j(B)$, thì $s_j(A) \le \lVert A - F \rVert \le \lVert A - B \rVert + s_j(B)$, và ta có thể đổi chỗ $A$ và $B$.
:::

Phần 1 nói rằng $a_n(T) = s_n(T)$ với một toán tử compact. Theo chuẩn toán tử, nhiều toán tử có thể cho giá trị nhỏ nhất, kể cả khi $s_N > s_{N+1}$. Lấy ma trận đường chéo với các phần tử 2 và 1, và $N = 1$. Mỗi ma trận đường chéo với các phần tử $c$ và 0, trong đó $1 \le c \le 3$, có khoảng cách 1.

Cận cuối cùng trong phần 4 bổ sung cho nhận xét về công thức trung điểm trong @sec:hske-expansion: các giá trị kỳ dị tính được khác các giá trị đúng một lượng không vượt quá $\lVert K - K_\square \rVert \le \lVert k - k_\square \rVert$. Vậy một giá trị kỳ dị nhỏ có sai số tuyệt đối nhỏ, nhưng sai số tương đối của nó có thể lớn.

::: check chk:hske-schmidt
1. Xấp xỉ tốt nhất của $\min(x, y)$ bằng một tích $a(x) b(y)$ tốt đến mức nào, trong $L^2$ của hình vuông và theo chuẩn toán tử?
2. Cho $T$ compact. Dùng @lem:hske-approximation-numbers, chỉ ra rằng $s_{2n+1}(T^2) \le s_{n+1}(T)^2$.
3. Cho $k = k_1 + k_2$ với một nhân suy biến $k_1$ có hạng 3. So sánh $s_{n+3}(K)$ với $s_n(K_2)$.
:::

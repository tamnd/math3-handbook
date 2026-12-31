---
title: "Trò chơi ngẫu nhiên"
source: content/C21-game-theory/02-zero-sum-games/07-zsum-stochastic.md
source_hash: "db08f751"
translator: agent
reviewed_by: ""
---

Trong một trò chơi ngẫu nhiên, các người chơi gặp nhau hết lần này đến lần khác, và các hành động của họ làm thay đổi trò chơi ma trận mà họ chơi tiếp theo. Ta nghiên cứu trường hợp có chiết khấu, trong đó một lợi ích ở $t$ giai đoạn sau tính từ bây giờ được tính với trọng số $\delta^t$. Shapley định nghĩa các trò chơi này trong một bài báo năm 1953 [@shapley1953a].

::: definition def:zsum-stochastic-game (Trò chơi ngẫu nhiên) {lean="none: không dự định nối với Lean"}
Một **trò chơi ngẫu nhiên** có một tập hữu hạn $S$ các trạng thái và một hệ số chiết khấu $\delta \in (0, 1)$. Mỗi trạng thái $s$ có các tập hữu hạn $I_s$ và $J_s$ các hành động, các lợi ích $r(s, i, j)$ và các xác suất chuyển $p(s' \mid s, i, j) \ge 0$ với $\sum_{s'} p(s' \mid s, i, j) = 1$. Ván chơi bắt đầu ở một trạng thái $s_0$. Ở giai đoạn $t = 0, 1, 2, \dots$, trong trạng thái $s_t$, các người chơi cùng lúc chọn $i_t \in I_{s_t}$ và $j_t \in J_{s_t}$, người chơi 2 trả $r_t = r(s_t, i_t, j_t)$, và trạng thái tiếp theo $s_{t + 1}$ được rút theo phân phối $p(\cdot \mid s_t, i_t, j_t)$. Người chơi 1 nhận $\sum_t \delta^t r_t$. Một chiến lược cho một hành động hỗn hợp với mỗi lịch sử hữu hạn các trạng thái và hành động. Nó là một **chiến lược dừng** nếu hành động hỗn hợp chỉ phụ thuộc vào trạng thái hiện tại.
:::

Một số sách nhân tổng này với $1 - \delta$; ta không làm vậy. Với các chiến lược $\sigma$ và $\tau$, kỳ vọng của tổng $T$ lợi ích đầu tiên là một tổng hữu hạn trên các lịch sử có độ dài $T$. Các tổng này hội tụ khi $T \to \infty$, vì với $R = \max |r|$, các số hạng sau giai đoạn $T$ có tổng không quá $R \delta^T / (1 - \delta)$. Giới hạn là lợi ích $\gamma_s(\sigma, \tau)$ của trò chơi tổng bằng không bắt đầu ở $s$.

Công cụ là sự phụ thuộc của $\mathrm{val}(A)$ vào $A$. Viết $\lVert A \rVert = \max_{i, j} |a_{ij}|$.

::: proposition prop:zsum-value-lipschitz (Giá trị là 1-Lipschitz) {lean="none: không dự định nối với Lean"}
Với các ma trận $A$ và $B$ cỡ $m \times n$, $|\mathrm{val}(A) - \mathrm{val}(B)| \le \lVert A - B \rVert$. Nếu $A \le B$ theo từng thành phần, thì $\mathrm{val}(A) \le \mathrm{val}(B)$.
:::

::: proof
Đặt $c = \lVert A - B \rVert$. Với $x \in \Delta_m$ và $y \in \Delta_n$, $x^{\mathsf T} A y \le x^{\mathsf T} B y + c$, vì $x^{\mathsf T} (A - B) y$ là một trung bình của các thành phần của $A - B$. Lấy giá trị lớn nhất theo $x$ rồi giá trị nhỏ nhất theo $y$: theo @thm:zsum-minimax, $\mathrm{val}(A) \le \mathrm{val}(B) + c$. Đổi chỗ $A$ và $B$. Nếu $A \le B$, cùng lập luận đó đúng với $c = 0$.
:::

Với $w \in \mathbb{R}^S$ và một trạng thái $s$, cho $M_s(w)$ là trò chơi ma trận trong đó sau lợi ích của giai đoạn là giá trị có chiết khấu $w$ của trạng thái tiếp theo:
$$ M_s(w)_{ij} = r(s, i, j) + \delta \sum_{s'} p(s' \mid s, i, j) \, w(s') . $$
**Toán tử Shapley** $\Psi \colon \mathbb{R}^S \to \mathbb{R}^S$ là $(\Psi w)(s) = \mathrm{val}(M_s(w))$.

::: theorem thm:zsum-shapley-stochastic (Trò chơi ngẫu nhiên có chiết khấu) {lean="none: không dự định nối với Lean"}
Trang bị cho $\mathbb{R}^S$ chuẩn $\lVert w \rVert = \max_s |w(s)|$.

1. $\Psi$ là một [[contraction]] với hằng số $\delta$. Vậy nó có đúng một điểm bất động $w^*$, và với mỗi $w_0$, các phép lặp $w_k = \Psi^k w_0$ thỏa $\lVert w_k - w^* \rVert \le \delta^k \lVert w_0 - w^* \rVert$.
2. Với mỗi trạng thái $s$, trò chơi bắt đầu ở $s$ có giá trị $w^*(s)$.
3. Với mỗi $s$, cho $x^*(s)$ và $y^*(s)$ là các chiến lược tối ưu của trò chơi ma trận $M_s(w^*)$. Các chiến lược dừng chơi chúng là tối ưu từ mọi trạng thái.
:::

::: proof
Phần 1. Các thành phần của $M_s(w) - M_s(w')$ là $\delta \sum_{s'} p(s' \mid s, i, j) (w(s') - w'(s'))$, nên giá trị tuyệt đối của chúng không quá $\delta \lVert w - w' \rVert$. Theo @prop:zsum-value-lipschitz, $\lVert \Psi w - \Psi w' \rVert \le \delta \lVert w - w' \rVert$. Không gian $\mathbb{R}^S$ với chuẩn này là đầy đủ, nên @thm:cmap-banach cho $w^*$. Cận suy ra từ $\lVert \Psi w - w^* \rVert = \lVert \Psi w - \Psi w^* \rVert \le \delta \lVert w - w^* \rVert$.

Phần 2 và 3. Cho $\sigma^*$ là chiến lược dừng của $x^*$, và cho $\tau$ là một chiến lược bất kỳ của người chơi 2. Cố định một lịch sử $h_t$ có độ dài $t$ kết thúc ở trạng thái $s_t$, và cho $y_t$ là hành động hỗn hợp của $\tau$ sau lịch sử đó. Khi biết $h_t$, kỳ vọng của $r_t + \delta w^*(s_{t + 1})$ là
$$ x^*(s_t)^{\mathsf T} M_{s_t}(w^*) \, y_t \ge \mathrm{val}(M_{s_t}(w^*)) = w^*(s_t) . $$
Lấy trung bình trên hữu hạn lịch sử có độ dài $t$: $\mathbb{E}[r_t] \ge \mathbb{E}[w^*(s_t)] - \delta \, \mathbb{E}[w^*(s_{t + 1})]$. Nhân với $\delta^t$ và cộng theo $t < T$. Vế phải rút gọn theo kiểu ống lồng:
$$ \mathbb{E} \Big[ \sum_{t < T} \delta^t r_t \Big] \ge w^*(s_0) - \delta^T \, \mathbb{E}[w^*(s_T)] \ge w^*(s_0) - \delta^T \lVert w^* \rVert . $$
Khi $T \to \infty$, $\gamma_{s_0}(\sigma^*, \tau) \ge w^*(s_0)$. Tương tự, chiến lược dừng của $y^*$ cho $\gamma_{s_0}(\sigma, \tau^*) \le w^*(s_0)$ với mọi $\sigma$. Vậy giá trị dưới của trò chơi từ $s_0$ ít nhất bằng $w^*(s_0)$ và giá trị trên không quá $w^*(s_0)$, và cùng với @eq:zsum-lower-upper, giá trị là $w^*(s_0)$ và cả hai chiến lược dừng đều tối ưu.
:::

Vậy một trò chơi ngẫu nhiên có chiết khấu được giải bằng các trò chơi ma trận của nó tại điểm bất động, và phép tính là phép lặp giá trị: bắt đầu với $w_0 = 0$ và áp dụng $\Psi$, mỗi lần giải một trò chơi ma trận cho mỗi trạng thái. Hàm `ValueIteration` làm việc này bằng số học chính xác.

::: example ex:zsum-quitting (Một trò chơi bỏ cuộc)
@fig:zsum-stochastic vẽ ba trạng thái. Trong trạng thái *chơi*, người chơi 1 chọn Bỏ cuộc hoặc Ở lại, và người chơi 2 chọn Trái hoặc Phải. Ở lại với Trái trả $0$ và Ở lại với Phải trả $1$, và ván chơi vẫn ở *chơi*. Bỏ cuộc với Trái trả $1$ và chuyển sang trạng thái *thắng*, trạng thái này trả $1$ ở mỗi giai đoạn sau đó; Bỏ cuộc với Phải trả $0$ và chuyển sang *thua*, trạng thái này trả $0$ mãi mãi. Vậy $w^*(\textit{thắng}) = 1/(1 - \delta)$ và $w^*(\textit{thua}) = 0$. Với $w = w^*(\textit{chơi})$,
$$ M_{\textit{chơi}}(w^*) = \begin{pmatrix} 1/(1 - \delta) & 0 \\ \delta w & 1 + \delta w \end{pmatrix} . $$
Thử $w = 1/(2 (1 - \delta))$. Khi đó $(1 - \delta) M_{\textit{chơi}} = \frac12 \begin{pmatrix} 2 & 0 \\ \delta & 2 - \delta \end{pmatrix}$, và $y = (\frac12, \frac12)$ và $x = \left( \frac{1 - \delta}{2 - \delta}, \frac{1}{2 - \delta} \right)$ là các chiến lược san bằng với thành phần $\frac12$. Theo @prop:zsum-equalizer, $\mathrm{val}(M_{\textit{chơi}}) = w$. Vậy $w$ là điểm bất động, và giá trị của trò chơi từ *chơi* là $1 / (2 (1 - \delta))$, một nửa mức cao nhất mà một ván chơi có thể trả. Ở mỗi giai đoạn, người chơi 1 bỏ cuộc với xác suất $(1 - \delta)/(2 - \delta)$, và xác suất này dần tới $0$ khi $\delta \to 1$. Nhưng chiến lược không bao giờ bỏ cuộc chỉ bảo đảm $0$, vì khi đó người chơi 2 chơi Trái mãi mãi.
:::

::: figure fig:zsum-stochastic {fig=c21-zsum-stochastic width=0.8}
Trò chơi bỏ cuộc của @ex:zsum-quitting. Từ *chơi*, cặp (Bỏ cuộc, Trái) trả $1$ và dẫn đến *thắng*, và cặp (Bỏ cuộc, Phải) trả $0$ và dẫn đến *thua*. Hai cặp có Ở lại trả $0$ hoặc $1$ và vẫn ở *chơi*. Các trạng thái *thắng* và *thua* không bao giờ kết thúc.
:::

Khi không có chiết khấu, câu hỏi khó hơn, như câu cuối của ví dụ gợi ý. Người ta tìm một số mà mỗi người chơi có thể bảo đảm trong mọi trò chơi dài cùng một lúc. Mertens và Neyman chứng minh rằng các trò chơi ngẫu nhiên có giá trị [@mertensneyman1981]. Chương này không đưa ra định nghĩa chính xác của họ cho giá trị đó.

::: check chk:zsum-stochastic
1. Trong một trò chơi ngẫu nhiên có một trạng thái và $p = 1$, $w^*$ là gì?
2. Vì sao phần 1 của định lý cần $\delta < 1$?
:::

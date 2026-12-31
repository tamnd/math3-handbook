---
title: "Bài tập"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/exercises.md
source_hash: "c44eb59c"
translator: agent
reviewed_by: ""
---

::: exercise exr:alll-one-neighbour {level=1}
Cho $\varphi$ là một công thức $3$-CNF trong đó mỗi mệnh đề tuyển có chung biến với nhiều nhất một mệnh đề tuyển khác. Hãy chỉ ra rằng $\varphi$ thỏa được, trước hết bằng @thm:lll-ksat, rồi chứng minh trực tiếp.
:::

::: exercise exr:alll-dependency {level=1}
Hãy vẽ đồ thị phụ thuộc của các mệnh đề tuyển $C_1 = x_1 \vee x_2 \vee x_3$, $C_2 = \neg x_3 \vee x_4 \vee x_5$, $C_3 = x_5 \vee \neg x_6 \vee x_7$, $C_4 = x_1 \vee \neg x_7 \vee x_8$ và $C_5 = \neg x_2 \vee x_6 \vee x_9$. @thm:lll-ksat có áp dụng được không? Những cặp mệnh đề tuyển nào có chung biến mà có thể cùng sai? Thể hiện này có cực biên không?
:::

::: exercise exr:alll-mean-length {level=1}
Cho $E$ là một đơn ánh từ $\{0, 1\}^N$ vào tập các xâu bit hữu hạn, kể cả xâu rỗng. Hãy chỉ ra rằng độ dài trung bình của $E(r)$ với $r$ phân phối đều ít nhất là $N - 2 + (N + 2)/2^N$.
:::

::: exercise exr:alll-sink-independent {level=1}
Cho $u$ và $v$ là hai đỉnh không kề nhau của một đồ thị. Hãy chỉ ra rằng các biến cố “$u$ là một đỉnh hút” và “$v$ là một đỉnh hút” của @sec:alll-sink-free là độc lập, và tìm xác suất để cả hai cùng xảy ra.
:::

::: exercise exr:alll-cycle-orientations {level=1}
Hãy chỉ ra rằng chu trình $C_n$ với $n \ge 3$ có đúng $2$ định hướng không có đỉnh hút, và hình sao $K_{1,3}$ không có định hướng nào như vậy.
:::

::: exercise exr:alll-lean {level=2 lean=true}
Trong Lean, hãy chứng minh rằng có $2^n$ xâu $n$ bit, phép đếm làm nền cho @lem:alll-incompressible.

```lean
import Mathlib

theorem card_bit_strings (n : ℕ) : Fintype.card (Fin n → Bool) = 2 ^ n := by
  sorry
```
:::

::: exercise exr:alll-own-list {level=2}
Hãy sửa @alg:alll-fix sao cho $\Gamma[C]$ không chứa chính $C$. Với thay đổi này, hãy chạy lại lần gọi 3 của @ex:alll-fix-run. Hãy chỉ ra rằng Solve trả về các giá trị tại đó $C_5$ sai, và tìm bước của chứng minh @prop:alll-fix-invariant bị hỏng.
:::

::: exercise exr:alll-general-c {level=2}
Cho $c \ge 3$, và giả sử mỗi danh sách $\Gamma[C]$ có nhiều nhất $2^{k-c}$ mệnh đề tuyển. Chạy Solve với $b = k - c$. Hãy chỉ ra rằng $\mathbb{P}(T \ge t) < 2^{m - (c-2)t}$ với $(c - 2)t \ge m$, và $\mathbb{E}\,T < m/(c - 2) + 2$.
:::

::: exercise exr:alll-hypergraph {level=2}
Mỗi cạnh của một siêu đồ thị $H$ có $k \ge 4$ đỉnh, và mỗi cạnh giao với nhiều nhất $2^{k-4} - 1$ cạnh khác. Tô ngẫu nhiên mỗi đỉnh màu đỏ hoặc màu xanh. Hãy điều chỉnh @alg:alll-fix: khi một cạnh còn đơn sắc, rút lại các màu của nó. Hãy chỉ ra rằng một lần gọi tốn nhiều nhất $k - 1$ bit của mã, và số lần gọi trung bình nhỏ hơn $m + 1$, trong đó $m$ là số cạnh. Từ đó suy ra $H$ có một cách tô màu trong đó không cạnh nào đơn sắc.
:::

::: exercise exr:alll-shearer-c4 {level=2}
Cho $G$ là chu trình $C_4$ với các đỉnh $1, 2, 3, 4$ theo thứ tự và $p_i = p$ với mọi $i$. Hãy tìm mọi $q_I$. Hãy chỉ ra rằng $q_I \ge 0$ với mọi $I$ khi và chỉ khi $p \le 1 - 1/\sqrt{2} \approx 0.2929$. Hãy so sánh hai cận của @thm:alll-kolipaka-szegedy tại $p = 1/10$.
:::

::: exercise exr:alll-not-extremal {level=2}
Cho $X_1, X_2$ là các bit cân đối, $A_1 = \{X_1 = 1\}$ và $A_2 = \{X_1 = 1, X_2 = 1\}$. Hãy chỉ ra rằng phân phối của đầu ra của @alg:alll-prs là $\mathbb{P}(X_1 = 0, X_2 = 0) = 2/3$ và $\mathbb{P}(X_1 = 0, X_2 = 1) = 1/3$, chứ không phải phân phối đều trên các phép gán tốt.
:::

::: exercise exr:alll-sink-compute {level=2 compute=true}
Hãy viết một chương trình liệt kê các định hướng của $K_4$ và của hình lập phương $Q_3$ và tìm $Z_0$ và $Z_1$. Sau đó chạy @alg:alll-sink-popping $10^5$ lần trên mỗi đồ thị với một hạt giống, và so sánh các số đếm, số lượt trung bình và số đỉnh hút được lấy mẫu lại trung bình với @ex:alll-k4 và @ex:alll-cube.
:::

::: exercise exr:alll-cube-exact {level=2}
Hãy chỉ ra rằng $Z_0 = \sum_I (-1)^{|I|} 2^{m - \sum_{v \in I} d(v)}$ với mọi đồ thị, trong đó tổng lấy trên các tập độc lập $I$. Dùng công thức này để tìm $Z_0 = 962$ và $Z_1 = 2232$ cho hình lập phương.
:::

::: exercise exr:alll-tree-free {level=3}
Hãy chỉ ra rằng một đồ thị đơn hữu hạn không có đỉnh cô lập có một định hướng không có đỉnh hút khi và chỉ khi không thành phần liên thông nào của nó là một cây.
:::

::: exercise exr:alll-hard-core {level=3}
Cho $G$ là đường đi $1, 2, 3$, và giả sử mỗi đỉnh bị chiếm với xác suất $\frac{1}{2}$, một cách độc lập. Các biến cố xấu là các cạnh có cả hai đầu mút bị chiếm.

1. Hãy chỉ ra rằng thể hiện này không cực biên.
2. Guo, Jerrum và Liu rút lại, trong mỗi lượt, các thành phần liên thông bị chiếm có ít nhất $2$ đỉnh cùng với các láng giềng của chúng [@guojerrumliu2019]. Hãy chỉ ra rằng đầu ra phân phối đều trên $5$ tập độc lập, với số lượt trung bình là $3/5$.
3. Chỉ rút lại các thành phần liên thông bị chiếm có ít nhất $2$ đỉnh. Hãy chỉ ra rằng đầu ra cho $\emptyset$ xác suất $5/21$.
:::

::: exercise exr:alll-acyclic {level=3}
Một cách tô màu cạnh là không chu trình nếu nó là một cách tô màu đúng và không chu trình nào chỉ có hai màu. Cho $G$ có $m$ cạnh và bậc lớn nhất $\Delta \ge 2$, và đặt $K = 6\Delta - 5$. Hãy làm theo các bước sau, phỏng theo Esperet và Parreau [@esperetparreau2013], những người chỉ cần $4(\Delta - 1)$ màu.

1. Ở mỗi bước, tô cạnh chưa tô đầu tiên $e = uv$ bằng màu thứ $s$, theo thứ tự tăng dần, trong các màu mà không cạnh nào kề $e$ có, trong đó $s$ phân phối đều trên $\{1, \dots, 4\Delta - 3\}$. Hãy chỉ ra rằng có ít nhất $4\Delta - 3$ màu còn trống.
2. Nếu bây giờ $e$ nằm trên một chu trình hai màu, hãy chọn một chu trình như vậy theo một quy tắc cố định, và xóa màu mọi cạnh của nó trừ hai cạnh đi sau $e$ tính từ $v$. Hãy chỉ ra rằng cách tô màu vẫn đúng và không chu trình.
3. Hãy ghi các bước và các lần xóa màu thành một từ gồm $t$ chữ $\mathsf{U}$ và nhiều nhất $t$ chữ $\mathsf{D}$, và ghi mỗi chu trình thành một hành trình xuất phát từ $v$. Hãy chỉ ra rằng các bản ghi cùng với cách tô màu một phần cuối cùng xác định các lựa chọn $s$.
4. Dùng $\binom{2t+1}{t} \le 4^t$ để chỉ ra rằng xác suất có ít nhất $t$ bước không vượt quá $(K + 1)^m \big(4(\Delta - 1)/(4\Delta - 3)\big)^t$. Hãy kết luận.
:::

::: exercise exr:alll-squares {level=4}
Một bình phương là một từ có dạng $xx$ với $x$ khác rỗng. Cho $L_1, \dots, L_n$ là các tập, mỗi tập có $4$ ký hiệu. Grytczuk, Kozik và Micek đã chỉ ra rằng có một từ $a_1 \dots a_n$ với $a_i \in L_i$ không chứa bình phương nào [@grytczukkozikmicek2013]. Hãy chứng minh điều này bằng nén entropy.

1. Giữ một từ không chứa bình phương, có độ dài $\ell$. Ở mỗi bước, rút $a_{\ell+1}$ đều từ $L_{\ell+1}$. Nếu một bình phương xuất hiện, hãy chỉ ra rằng nó là một hậu tố. Lấy hậu tố bình phương ngắn nhất $xx$, và xóa $|x|$ ký hiệu cuối cùng.
2. Ghi một bước là $\mathsf{U}$ và một ký hiệu bị xóa là $\mathsf{D}$. Hãy chỉ ra rằng bản ghi và từ cuối cùng xác định các ký hiệu đã rút.
3. Hãy chỉ ra rằng số bản ghi của $M$ bước kết thúc ở độ dài $\ell$ không vượt quá $\binom{2M - \ell}{M} \le \binom{2M}{M}2^{-\ell}$.
4. Dùng $\binom{2M}{M} \le 4^M/\sqrt{3M + 1}$ để chỉ ra rằng xác suất để từ ngắn hơn $n$ sau $M$ bước nhỏ hơn $2^n/\sqrt{3M + 1}$. Hãy kết luận.
:::

## Cùng trao đổi

- Chứng minh bằng bit của Moser và chứng minh bằng cây chứng kiến của Moser và Tardos đều chỉ ra rằng các lần chạy dài là hiếm. Mỗi chứng minh đếm cái gì, và mỗi chứng minh cho hằng số nào?
- Lấy mẫu loại bỏ từng phần là chính xác trên các thể hiện cực biên và sai trong @exr:alll-not-extremal. Hãy tìm dòng của chứng minh @thm:alll-prs-extremal bị hỏng ở đó.
- *Dạy lại cho người khác.* Hãy giải thích trên bảng, trong mười phút, vì sao bóc đỉnh hút trả về một định hướng không có đỉnh hút phân phối đều, với $C_4$ làm ví dụ.
